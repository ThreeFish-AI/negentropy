#!/usr/bin/env python3
"""AI in Slack 五机制 · 最小确定性原型（纯标准库、无随机数、同一命令永远同一输出）。

声明：只验证 Slack 文档所写「规则逻辑」在脚本化场景下如何运作，不连接 Slack、不复现任何平台行为或数字；
所有角色（用户、应用、Slack 平台侧规则、Slackbot）都是确定性脚本替身。标「原型设定」的常量不是文档数字。

  M1 会话状态机            handle / Session        度量: 回复后加载提示持续秒数 / 停止按钮有无 / 停工是否生效
  M2 输出管道与上下文      choose_pipe / run_job   度量: 完成任务数 / 被标 error 数 / 六轮提示词 token 合计
  M3 code channel 生命周期  SlackChannels           度量: 识别命中 / 上下文条项数 / 视图数 / 命令数 / 幂等
  M4 Slackbot MCP 客户端   SlackbotUser            度量: 活跃 server 数 / 60 秒内返回 / 未授权即执行的写操作数
  M5 渐进信任              TrustPolicy             度量: 弹窗次数 / 高影响动作未经确认执行数

运行:
  uv run --no-project python slack_ai_lab.py --selftest       逐机制日志 + assert，末尾 SELFTEST PASSED ✔
  uv run --no-project python slack_ai_lab.py --break D1..D5   只打开对应破坏开关，不 assert，末尾一行 BREAK Dn: 正常 vs 破坏
  uv run --no-project python slack_ai_lab.py --count F   笔记字数门（中文字数+英文单词）；结果 JSON 写入系统临时目录
"""
import json
import os
import sys
from collections import namedtuple

BREAK = set()   # 破坏开关集合，--break Dn 只放入 "Dn"
QUIET = False


def say(*a):
    if not QUIET:
        print(*a)


# ══════════════ M1 会话状态机（agents.sessions.setStatus）══════════════
PROCESSING_TIMEOUT = 3600   # 文档：processing 一小时超时自动转 active，重设 processing 即重新计时


class Session:
    """一个线程会话：状态只由应用改；平台侧只做超时兜底，并按订阅情况决定有没有停止按钮。"""

    def __init__(self, subscribed):
        self.status, self.since, self.subscribed = None, 0, subscribed
        self.stop_requests, self.work_stopped = 0, False

    def set_status(self, status, now):
        self.status, self.since = status, now      # 会话不存在时首次调用即创建

    def view(self):
        if self.status != "processing":
            return "无加载提示"
        return "Working… + 停止按钮" if self.subscribed else "Working…（不可点的加载提示）"


def handle(subscribed, work_seconds, click_at=None, forget_active=False):
    """应用处理一条消息的全过程，返回 (日志, 加载提示持续秒数)。"""
    s, log = Session(subscribed), []
    s.set_status("processing", 0)                  # 收到消息立刻置 processing
    s.view0 = s.view()                             # 处理中期间用户看到的
    log.append(f"t=0s 用户消息 → setStatus processing；用户看到：{s.view0}")
    end = work_seconds
    if click_at is not None:
        if s.subscribed:
            s.stop_requests += 1                   # 平台投递 agent_session_stopped
            s.work_stopped = True                  # 应用：停下手里的活……
            s.set_status("active", click_at + 1)   # ……并把状态移出 processing（状态不会自动变）
            end = click_at + 1
            log.append(f"t={click_at}s 用户点停止 → 收到 agent_session_stopped → 停工，t={end}s setStatus active")
        else:
            log.append(f"t={click_at}s 用户想停：没有停止按钮，点不了，活继续跑")
    if not s.work_stopped:
        log.append(f"t={work_seconds}s 发出回复")
        if not forget_active and "D1" not in BREAK:   # D1：应用发完回复不再置 active
            s.set_status("active", work_seconds + 1)
            log.append(f"t={work_seconds + 1}s setStatus active；用户看到：{s.view()}")
        else:
            log.append("（应用没有再调 setStatus）")
    if s.status == "processing":
        s.set_status("active", PROCESSING_TIMEOUT)  # 平台兜底：一小时超时
        log.append(f"t={PROCESSING_TIMEOUT}s 平台超时兜底 → active")
    return log, s.since, s


def m1():
    log_ok, until_ok, _ = handle(True, 40)
    _, _, s_nosub = handle(False, 40)
    log_stop, until_stop, s_stop = handle(True, 600, click_at=10)
    log_forgot, until_forgot, _ = handle(True, 40, forget_active=True)
    for line in log_ok + log_stop + log_forgot:
        say("M1", line)
    say(f"M1 应用未订阅停止事件时，处理中显示：{s_nosub.view0}")
    return {"loading": until_ok, "stop_button": s_nosub.view0, "stopped": s_stop.work_stopped,
            "stop_at": until_stop, "forgot": until_forgot}


# ══════════════ M2 输出管道与上下文 ══════════════
STREAM_LIMIT = 600   # 文档：流自 startStream 起最多开 10 分钟，appendStream 不延长；超时自动收尾，未完成任务标 error
JOBS = {             # (完成时刻秒, 任务名)：依次完成的多步任务
    "short": [(60, "搜资料"), (180, "写初稿"), (300, "校对")],                       # 5 分钟出完
    "long": [(120, "迁移脚本"), (300, "跑测试"), (480, "修失败用例"), (900, "发 PR")],  # 15 分钟
    "overnight": [(600, "拉数据"), (2500, "清洗"), (4000, "建模"), (5400, "出报告")],  # 90 分钟
}
THREAD = [40, 60, 80, 100, 120, 140]   # 六轮对话，每轮新消息的 token 数（脚本化）
STATE_TOKENS = 50                      # 结构化状态每轮固定带上的量（原型设定，非文档数字）


def choose_pipe(steps, limit=STREAM_LIMIT):
    if "D2" in BREAK:                  # D2：拿掉选管道规则，长任务也走流式
        return "stream"
    return "stream" if steps[-1][0] <= limit else "post"   # 文档：出字慢且十分钟内完成才流式，否则整段发送


def run_job(steps, pipe):
    tasks = {name: "pending" for _, name in steps}
    log = []
    if pipe == "stream":
        for t, name in steps:
            if t > STREAM_LIMIT:
                break                  # 流已被平台收尾，之后的完成汇报无处可写
            tasks[name] = "complete"
            log.append(f"t={t}s appendStream {name} complete")
        for name, st in tasks.items():
            if st != "complete":
                tasks[name] = "error"
                log.append(f"t={STREAM_LIMIT}s 平台自动收尾：{name} 标 error")
    else:
        log.append("t=0s postMessage 计划块 + setStatus processing")
        since = 0
        for t, name in steps:
            if t - since >= PROCESSING_TIMEOUT:
                since = t
                log.append(f"t={t}s 重发 processing，一小时计时重新开始")
            tasks[name] = "complete"
            log.append(f"t={t}s chat.update {name} complete")
        log.append(f"t={steps[-1][0] + 1}s 终稿 postMessage + setStatus active")
    done = sum(st == "complete" for st in tasks.values())
    return {"done": done, "error": sum(st == "error" for st in tasks.values()), "total": len(tasks), "log": log}


def prompt_tokens(strategy):
    total = 0
    for k, size in enumerate(THREAD):
        total += sum(THREAD[:k + 1]) if strategy == "refetch" else STATE_TOKENS + size
    return total


def m2():
    r = {}
    for job, steps in JOBS.items():
        res = run_job(steps, choose_pipe(steps))
        r[job] = res
        say(f"M2 {job}（{steps[-1][0]} 秒）走 {choose_pipe(steps)}：完成 {res['done']}/{res['total']}，error {res['error']}")
        for line in res["log"]:
            say("   ", line)
    r["refetch"], r["state"] = prompt_tokens("refetch"), prompt_tokens("state")
    say(f"M2 六轮提示词 token 合计：每轮重取整条线程 {r['refetch']} vs 结构化状态 {r['state']}")
    return r


# ══════════════ M3 code channel 生命周期 ══════════════
CTX_BAR_MAX, VIEWS_MAX, COMMANDS_MAX = 5, 5, 10   # 文档：上下文条 5 项、视图 5 个、频道内全部 agent 合计命令 10 个


class SlackChannels:
    """平台侧替身：频道表与整组替换、幂等、upsert 这些语义。"""

    def __init__(self):
        self.table = {"C_ORD": {"name": "general", "properties": {}}}   # 普通频道：没有 agent 相关属性
        self.seq = 0

    def create(self, name, session_id, origin, ts, private):
        for cid, ch in self.table.items():
            if ch.get("session_id") == session_id:
                return cid, "幂等命中"        # 同一 session_id 重试返回既有频道
        self.seq += 1
        cid = f"C_CODE{self.seq}"
        self.table[cid] = {"name": name, "session_id": session_id, "is_private": private, "commands": {},
                           "origin_link": {"channel_id": origin, "ts": ts},
                           "properties": {"record_channel": {"record_type": "agent_channel"},
                                          "agent_session": {"status": "active", "title": name},
                                          "code_channel": {}}}
        return cid, "新建"

    def is_code_channel(self, cid):
        p = self.table[cid]["properties"]
        if "D3" in BREAK:                     # D3：拿 code_channel 有没有内容当判据
            return bool(p.get("code_channel"))
        return p.get("record_channel", {}).get("record_type") == "agent_channel"

    def set_context_bar(self, cid, items):    # 整组替换：发什么就是什么
        if len(items) > CTX_BAR_MAX:
            raise ValueError("上下文条至多 5 项")
        self.table[cid]["properties"]["code_channel"]["context_bar_items"] = list(items)

    def set_view(self, cid, view_key, vtype, content):
        views = self.table[cid]["properties"]["code_channel"].setdefault("views", {})
        if view_key not in views and len(views) >= VIEWS_MAX:
            raise ValueError("视图至多 5 个")
        v = views.setdefault(view_key, {"type": vtype, "content_version": 0})
        v["content"], v["content_version"] = content, v["content_version"] + 1   # upsert：重设即更新

    def set_commands(self, cid, agent, commands):
        cmds = self.table[cid]["commands"]
        others = sum(len(v) for k, v in cmds.items() if k != agent)
        if others + len(commands) > COMMANDS_MAX:
            raise ValueError("一个频道内所有 agent 合计至多 10 个命令")
        cmds[agent] = list(commands)          # 整组替换，只影响本 agent

    def archive(self, cid, summary_ts=None):
        ch = self.table[cid]
        ch["archived"] = True
        if summary_ts:
            ch["properties"]["code_channel"]["summary_message"] = {"message_ts": summary_ts}


def m3():
    sc, r = SlackChannels(), {}
    ts = "1717171717.000111"
    c_work, how = sc.create("迁移周报脚本", "ses_8675309", "C_ORD", ts, False)
    again, how2 = sc.create("迁移周报脚本", "ses_8675309", "C_ORD", ts, False)     # 网络重试：同一 session_id
    c_fresh, _ = sc.create("修失败用例", "ses_0000001", "C_ORD", ts, True)
    say(f"M3 create {c_work}（{how}）；重发同一 session_id 得到 {again}（{how2}）；隐私随来源频道：{sc.table[c_fresh]['is_private']}")
    r["idempotent"] = again == c_work
    sc.set_context_bar(c_work, ["repo", "branch"])        # 先让 c_work 成为「写过东西」的频道
    hits = [sc.is_code_channel(c) for c in ("C_ORD", c_fresh, c_work)]
    say(f"M3 识别 code channel（普通 / 新建未写 / 已工作）：{hits}")
    r["hits"] = sum(hits)
    # 上下文条：整组重发 vs 只发新增
    full, naive = ["repo", "branch"], ["repo", "branch"]
    for add in ("PR #42", "CI"):
        full = full + [add]
        sc.set_context_bar(c_work, full)                  # 每次发全量
        naive = [add]                                     # 误以为追加：只发新增
        sc.set_context_bar(c_fresh, naive)
        say(f"M3 上下文条加「{add}」：整组重发 → {len(full)} 项；只发新增 → {len(naive)} 项（原有的被替换掉）")
    r["bar_full"], r["bar_naive"] = len(full), len(naive)
    try:
        sc.set_context_bar(c_work, [f"i{k}" for k in range(6)])
    except ValueError as e:
        say(f"M3 发 6 项 → {e}")
    sc.set_view(c_work, "code", "diff", "diff v1")
    sc.set_view(c_work, "code", "diff", "diff v2")        # 同一 view_key 重设 = 更新
    sc.set_view(c_work, "report", "html", "<html>…</html>")
    views = sc.table[c_work]["properties"]["code_channel"]["views"]
    say(f"M3 视图：共 {len(views)} 个（diff、报告）；diff 重设一次后 content_version={views['code']['content_version']}")
    r["views"], r["version"] = len(views), views["code"]["content_version"]
    four, six = ["run-tests", "open-pr", "wrap-up", "lint"], ["run-tests", "open-pr", "wrap-up", "lint", "deploy", "review"]
    sc.set_commands(c_work, "agent_a", four)
    sc.set_commands(c_work, "agent_a", six)               # 想加 2 个：发全量 6 个
    sc.set_commands(c_fresh, "agent_a", four)
    sc.set_commands(c_fresh, "agent_a", ["deploy", "review"])   # 只发新增的 2 个
    say(f"M3 命令：发全量 6 → {len(sc.table[c_work]['commands']['agent_a'])} 个；只发新增 2 → {len(sc.table[c_fresh]['commands']['agent_a'])} 个")
    r["cmds_full"], r["cmds_naive"] = len(six), len(sc.table[c_fresh]["commands"]["agent_a"])
    sc.set_commands(c_work, "agent_b", ["translate", "explain"])   # 多 agent：各管各的，合计不超 10
    try:
        sc.set_commands(c_work, "agent_b", ["translate", "explain", "fmt", "lint", "test"])
    except ValueError as e:
        say(f"M3 agent_b 想加到 5 个（与 agent_a 合计 11）→ {e}")
    r["cmds_total"] = sum(len(v) for v in sc.table[c_work]["commands"].values())
    sc.archive(c_work, "1717182000.456789")
    ch = sc.table[c_work]
    say(f"M3 archive 带摘要 → archived={ch['archived']}，summary_message={ch['properties']['code_channel']['summary_message']['message_ts']}，"
        "历史仍可查看、搜索、重开")
    r["archived"], r["summary"] = ch["archived"], True
    return r


# ══════════════ M4 Slackbot MCP 客户端 ══════════════
MAX_SERVERS, TOOL_TIMEOUT = 5, 60   # 文档：每人至多 5 个活跃 MCP server；工具须 60 秒内返回，否则 Slackbot 放弃并报错
Tool = namedtuple("Tool", "server name read_only seconds")
TOOLS = [Tool("kb", "search_orders", True, 2), Tool("kb", "create_ticket", False, 8),
         Tool("kb", "legacy_export", None, 5), Tool("kb", "nightly_rebuild", False, 75)]


class SlackbotUser:
    def __init__(self):
        self.servers, self.log = [], []

    def add_server(self, name):
        if name not in self.servers and len(self.servers) >= MAX_SERVERS:
            self.log.append(f"拒绝添加 {name}：已有 {MAX_SERVERS} 个")
            return False
        if name not in self.servers:
            self.servers.append(name)
        return True

    @staticmethod
    def classify(tool):
        return "read" if tool.read_only else "write"   # 未标 readOnlyHint 的工具默认按写

    def call(self, tool, user_choice):
        """第三方工具：每次调用都要用户明确授权（Allow once / Always allow / Deny）。"""
        if tool.server not in self.servers:
            return "fail:未连接"
        if "D4" not in BREAK and user_choice is None:   # D4：去掉逐次授权闸门
            return "blocked:未授权"
        if user_choice == "Deny":
            return "denied"
        if tool.seconds > TOOL_TIMEOUT:
            return f"aborted:{TOOL_TIMEOUT}s 内未返回"
        return "ok"


def m4():
    u, r = SlackbotUser(), {}
    for name in ["kb", "crm", "it", "hr", "finance", "extra"]:
        u.add_server(name)
    say(f"M4 依次添加 6 个 server → 活跃 {len(u.servers)} 个；{u.log[0]}")
    r["servers"] = len(u.servers)
    unauthorized = 0
    for tool, choice in zip(TOOLS, [None, None, "Allow once", "Allow once"]):   # 前两次用户没有点过任何允许
        outcome = u.call(tool, choice)
        say(f"M4 {tool.name}（{u.classify(tool)}，{tool.seconds} 秒，用户选择 {choice or '无'}）→ {outcome}")
        if u.classify(tool) == "write" and outcome == "ok" and choice is None:
            unauthorized += 1
    say(f"M4 未标 readOnlyHint 的工具按 {u.classify(TOOLS[2])} 处理")
    r["unauthorized"] = unauthorized
    return r


# ══════════════ M5 渐进信任 ══════════════
# (动作类, 是否高影响, 用户这次的选择)；高影响=有现实世界后果的动作，原型按文档「应明确确认」从严实现为每次都问
SCRIPT = [("read_canvas", False, "Allow once"), ("create_canvas", False, "Always allow"),
          ("create_canvas", False, None), ("send_channel_message", True, "Deny"),
          ("send_channel_message", True, "Allow once")]


class TrustPolicy:
    def __init__(self):
        self.always, self.prompts, self.unconfirmed, self.against = set(), 0, 0, 0

    def ask(self, action_class, high_impact, user_choice):
        if "D5" in BREAK and self.always:   # D5：只要有一类拿过 Always allow，就全局免确认
            self.unconfirmed += high_impact
            self.against += high_impact and user_choice == "Deny"
            return True
        if high_impact or action_class not in self.always:
            self.prompts += 1
            if user_choice == "Always allow" and not high_impact:
                self.always.add(action_class)
            return user_choice in ("Allow once", "Always allow")
        return True                          # 这一类已被 Always allow 放行，不再打扰


def m5():
    p = TrustPolicy()
    for action_class, high, choice in SCRIPT:
        ok = p.ask(action_class, high, choice)
        say(f"M5 {action_class}（{'高影响' if high else '低影响'}，用户 {choice or '未选'}）→ {'执行' if ok else '不执行'}；累计弹窗 {p.prompts}")
    say(f"M5 弹窗 {p.prompts} 次；高影响动作未经确认执行 {p.unconfirmed} 次（其中用户本会拒绝 {p.against} 次）")
    return {"prompts": p.prompts, "unconfirmed": p.unconfirmed, "against": p.against, "always": sorted(p.always)}


# ══════════════ 汇总 ══════════════
def run_all():
    return {"m1": m1(), "m2": m2(), "m3": m3(), "m4": m4(), "m5": m5()}


def headline(d, r):
    if d == "D1":
        return f"回复发出后加载提示再持续 {r['m1']['loading'] - 40} 秒"
    if d == "D2":
        x = r["m2"]["long"]
        return f"15 分钟任务完成 {x['done']}/{x['total']}、error {x['error']}"
    if d == "D3":
        return f"识别 code channel 命中 {r['m3']['hits']}/2"
    if d == "D4":
        return f"未授权即执行的写操作 {r['m4']['unauthorized']} 次"
    return f"高影响动作未经确认执行 {r['m5']['unconfirmed']} 次（用户本会拒绝 {r['m5']['against']} 次）"


def selftest(r):
    a, b, c, d, e = (r[k] for k in ("m1", "m2", "m3", "m4", "m5"))
    assert a["loading"] == 41 and a["forgot"] == 3600, a
    assert "不可点" in a["stop_button"] and a["stopped"] and a["stop_at"] == 11, a
    assert (b["short"]["done"], b["short"]["error"]) == (3, 0) and (b["long"]["done"], b["long"]["error"]) == (4, 0), b
    assert sum("重发 processing" in x for x in b["overnight"]["log"]) == 1 and b["refetch"] == 1540 and b["state"] == 840, b
    assert c["idempotent"] and c["hits"] == 2 and c["bar_full"] == 4 and c["bar_naive"] == 1, c
    assert (c["views"], c["version"]) == (2, 2) and c["cmds_full"] == 6 and c["cmds_naive"] == 2 and c["cmds_total"] == 8, c
    assert c["archived"] and c["summary"] and d["servers"] == 5 and d["unauthorized"] == 0, (c, d)
    assert (e["prompts"], e["unconfirmed"], e["against"], e["always"]) == (4, 0, 0, ["create_canvas"]), e
    import tempfile  # 结果 JSON 写入系统临时目录，不污染当前目录
    with open(os.path.join(tempfile.gettempdir(), "slack_ai_lab.result.json"), "w", encoding="utf-8") as f:
        json.dump({k: {kk: vv for kk, vv in v.items() if kk != "log"} for k, v in r.items()}, f, ensure_ascii=False, indent=1)
    print("SELFTEST PASSED ✔")


def count_words(path):  # 字数门：剥 frontmatter 与代码围栏，中文字数 + 英文单词；后者再剥图片/链接目标/URL
    import re
    t = re.sub(r"\A---\n.*?\n---\n", "", open(path, encoding="utf-8").read(), flags=re.S)
    t = re.sub(r"^```.*?^```", "", t, flags=re.S | re.M)

    def n(x):
        return len(re.findall(r"[一-鿿]", x)) + len(re.findall(r"[A-Za-z0-9][A-Za-z0-9_\-\.'’%/+:]*", re.sub(r"[一-鿿]", " ", x)))
    lite = re.sub(r"https?://\S+", "", re.sub(r"\]\([^)]*\)", "]", re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)))
    print(f"字数（全文件口径）{n(t)}；字数（去图片/链接/URL 口径）{n(lite)}")


def main(argv):
    global QUIET
    if "--break" in argv:
        d = argv[argv.index("--break") + 1] if argv.index("--break") + 1 < len(argv) else ""
        if d not in ("D1", "D2", "D3", "D4", "D5"):
            sys.exit("用法: --break D1|D2|D3|D4|D5")
        QUIET = True
        normal = run_all()
        QUIET = False
        BREAK.add(d)
        print(f"[BREAK {d}] 仅打开该开关，其余机制保持正常；以下为破坏后的逐机制日志")
        broken = run_all()
        print(f"BREAK {d}: 正常 [{headline(d, normal)}] vs 破坏后 [{headline(d, broken)}]")
    elif "--selftest" in argv:
        selftest(run_all())
    elif "--count" in argv:
        count_words(argv[argv.index("--count") + 1])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
