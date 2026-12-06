#!/usr/bin/env python3
"""Pi v1.8.0 五个机制的确定性原型（纯标准库，无随机数，同一命令永远同一日志）。

只验证机制是否按文档与源码描述自洽，不验证模型聪不聪明：所有「模型」都是脚本化的回复序列，
价格取自 Anthropic 价目表里 Claude Sonnet 4.6 一档的标价（输入 3、输出 15、缓存写 3.75、缓存读 0.30，美元/百万 token；
倍率是缓存写 1.25 倍、缓存读 0.1 倍），这里只拿来演算，消息与回复的长度都是玩具数据。
五个机制各有一个可指认的实现单元：
  M1 agent_loop + run_batch   M2 Session.context   M3 find_cut_point + compact
  M4 evaluate_cache_warming   M5 emit_tool_call / emit_tool_result / resolve_trust
用法：python3 pi_lab.py --selftest      跑全部断言并打印逐项日志
      python3 pi_lab.py --experiments   五次破坏性实验，每次只拆一个零件，单行打印「正常 vs 拆后」
"""
import json, math, os, sys, tempfile

BREAK = set()  # 破坏性实验开关：file_queue / leaf_path / cut_toolresult / idle_p / gate_failopen


# ---------- M1 主循环：两条队列 + 工具批 ----------
def drain(q, mode):  # PendingMessageQueue.drain：one-at-a-time 只取队首，all 全取
    take = q[:] if mode == "all" else q[:1]
    del q[:len(take)]
    return take


def run_batch(calls, tools, fs, log):
    """一批工具调用：准备顺序做，执行并行（任一工具声明 sequential 则整批顺序），结果按调用顺序返回。
    同一文件的改动走「按路径串行」队列；队列被拆掉时并发的读改写会丢更新。"""
    seq = any(tools[n].get("sequential") for _, n, _ in calls)
    t, busy, commits, done = 0, {}, [], []
    for cid, name, args in calls:
        tool, path = tools[name], args.get("path")
        start = t if seq else 0
        if tool.get("mutates") and "file_queue" not in BREAK:
            start = max(start, busy.get(path, 0))
        end = start + tool["dur"]
        view = dict(fs)  # 开始时刻已提交的文件内容
        for e, p, c in sorted(commits, key=lambda x: x[0]):
            if e <= start:
                view[p] = c
        text, new = tool["fn"](args, view)
        if new is not None:
            commits.append((end, path, new))
            busy[path] = end
        done.append((end, cid, name, text))
        t = end if seq else t
    for e, p, c in sorted(commits, key=lambda x: x[0]):
        fs[p] = c
    for end, cid, name, _ in sorted(done, key=lambda x: x[0]):
        log.append(f"  t={end}s tool_execution_end {name}({cid})")
    wall = max(d[0] for d in done)
    return [{"role": "toolResult", "id": cid, "name": name, "content": text} for _, cid, name, text in done_in_order(done, calls)], wall


def done_in_order(done, calls):  # 结果消息按「模型发出调用的顺序」，不按完成顺序
    by = {d[1]: d for d in done}
    return [by[cid] for cid, _, _ in calls]


def agent_loop(script, tools, fs, arrivals=None, mode="one-at-a-time"):
    """外层等 follow-up，内层处理工具与 steering；steering 开头取一次、每轮后再取，follow-up 只在将停时取。"""
    ctx, log, steer, follow, turn = [{"role": "user", "content": script["prompt"]}], [], [], [], 0
    replies, pending = iter(script["replies"]), []
    pending = drain(steer, mode)
    while True:
        more = True
        while more or pending:
            ctx += pending
            pending = []
            turn += 1
            for kind, text in (arrivals or {}).get(turn, []):  # 本轮进行中到达的输入
                (steer if kind == "steer" else follow).append({"role": "user", "content": text})
            reply = next(replies)
            ctx.append(reply)
            log.append(f"turn {turn}: assistant stop={reply['stop']} calls={[c[1] for c in reply.get('calls', [])]}")
            more = False
            if reply.get("calls"):
                if reply["stop"] == "length":  # 输出被 token 上限截断：所有调用都可能缺参数，一律不执行
                    res = [{"role": "toolResult", "id": c[0], "name": c[1], "content": "not executed: output token limit hit, re-issue", "error": True} for c in reply["calls"]]
                    wall = 0
                else:
                    res, wall = run_batch(reply["calls"], tools, fs, log)
                more = not all(r.get("terminate") for r in res)
                log.append(f"  batch wall time {wall}s, next turn needed: {more}")
                ctx += res
            pending = drain(steer, mode)
        pending = drain(follow, mode)
        if not pending:
            break
    return ctx, log


# ---------- M2 会话树：只增不改的条目，上下文沿 leaf→root 重建 ----------
class Session:
    def __init__(self):
        self.entries, self.leaf, self.n, self.file, self.flushed = [], None, 0, None, False

    def add(self, type_, **kw):
        e = {"type": type_, "id": f"e{self.n}", "parentId": self.leaf, **kw}
        self.n += 1
        self.entries.append(e)
        self.leaf = e["id"]
        self._persist(e)
        return e["id"]

    def _persist(self, e):  # 出现 user 或 assistant 消息后才建文件，此后每条一行追加
        if not self.file:
            return
        chat = any(x["type"] == "message" and x["message"]["role"] in ("user", "assistant") for x in self.entries)
        if not self.flushed and chat:
            with open(self.file, "x") as f:
                f.write("".join(json.dumps(x) + "\n" for x in self.entries))
            self.flushed = True
        elif self.flushed:
            with open(self.file, "a") as f:
                f.write(json.dumps(e) + "\n")

    def path(self):
        if "leaf_path" in BREAK:  # 拆：按文件顺序取全部条目
            return list(self.entries)
        by, out, cur = {e["id"]: e for e in self.entries}, [], None
        cur = by.get(self.leaf)
        while cur:
            out.append(cur)
            cur = by.get(cur["parentId"])
        return out[::-1]

    def context(self):  # buildContextEntries：最后一次压缩 + 保留段（跳过 system）+ 压缩之后的条目
        p = self.path()
        comps = [e for e in p if e["type"] == "compaction"]
        if not comps:
            return [e for e in p if e["type"] in ("message", "branch_summary")]
        c = comps[-1]
        i, kept, seen = p.index(c), [], False
        for e in p[:i]:
            seen = seen or e["id"] == c["firstKeptEntryId"]
            if seen and not (e["type"] == "message" and e["message"]["role"] == "system"):
                kept.append(e)
        return [c] + [e for e in kept if e["type"] in ("message", "branch_summary")] + [e for e in p[i + 1:] if e["type"] in ("message", "branch_summary")]


def msg(role, text="", **kw):
    return {"role": role, "content": text, **kw}


# ---------- M3 压缩：切点 ----------
CUT_OK = {"user", "assistant", "bash", "custom", "branchSummary", "compactionSummary"}  # 绝不切在 toolResult
TURN_START = {"user", "bash", "custom", "branchSummary", "compactionSummary"}


def tok(m):  # 每条消息字符数 / 4 向上取整；图片按 4800 字符计
    chars = len(m["content"]) if isinstance(m["content"], str) else sum(4800 if b == "image" else len(b) for b in m["content"])
    return math.ceil(chars / 4)


def find_cut_point(msgs, keep):
    """从最新向前累加估算 token，累计 >= keep 时取「位于该条或之后、最近的可切点」；切点不是一轮的起点即切开了一轮。"""
    ok = CUT_OK | ({"toolResult"} if "cut_toolresult" in BREAK else set())
    cuts = [i for i, m in enumerate(msgs) if m["role"] in ok]
    cut, acc = cuts[0], 0
    for i in range(len(msgs) - 1, -1, -1):
        acc += tok(msgs[i])
        if acc >= keep:
            cut = next((c for c in cuts if c >= i), cuts[-1])
            break
    starts = msgs[cut]["role"] in TURN_START
    ts = -1 if starts else next((j for j in range(cut, -1, -1) if msgs[j]["role"] in TURN_START), -1)
    return {"cut": cut, "turn_start": ts, "split": (not starts) and ts != -1}


def compact(msgs, keep, prev=None):
    """prepareCompaction + compact：历史止于切点（切开一轮时止于这一轮的起点），这一轮的前缀另出一份摘要再合并。"""
    r = find_cut_point(msgs, keep)
    end = r["turn_start"] if r["split"] else r["cut"]
    if end == 0 and not r["split"]:  # 没有可摘要的旧消息：prepareCompaction 返回 undefined，不压缩
        return None
    summary = f"[summary of {end} msgs]" if end else (prev or "No prior history.")
    if r["split"]:
        summary += f"\n---\n**Turn Context (split turn):** [summary of {r['cut'] - r['turn_start']} msgs]"
    kept = msgs[r["cut"]:]
    return {"summary": summary, "kept": kept, "orphans": orphans(kept), "info": r}


def orphans(msgs):  # 没有前置 assistant 调用的 toolResult 数
    seen, n = set(), 0
    for m in msgs:
        seen |= {c[0] for c in m.get("calls", [])}
        n += m["role"] == "toolResult" and m["id"] not in seen
    return n


# ---------- M4 缓存预热：值不值得续命 ----------
PRICE = {"input": 3.0, "output": 15.0, "cacheRead": 0.30, "cacheWrite": 3.75}  # 美元 / 百万 token，取自 Claude Sonnet 4.6 的标价，只拿来演算
MIN_SAVINGS, IDLE_P, MAX_IDLE_S = 0.05, 0.15, 30 * 60


def evaluate_cache_warming(prompt_tokens, phase, price=PRICE):
    cost = lambda **t: sum(price[k] * v / 1e6 for k, v in t.items())
    warm = cost(cacheRead=prompt_tokens, output=1)
    miss = max(0.0, cost(cacheWrite=prompt_tokens) - cost(cacheRead=prompt_tokens))
    p = IDLE_P if phase == "idle" and "idle_p" not in BREAK else 1.0
    savings = p * miss - warm
    return {"warm": warm, "miss": miss, "p": p, "savings": savings, "action": "warm" if savings >= MIN_SAVINGS else "stop"}


def warm_delay_s(ttl):  # 到期前 10% 或至少 10 秒；TTL <= 10 秒不预热
    return None if ttl <= 10 else max(1, math.floor(min(ttl * 0.9, ttl - 10)))


def idle_timeline(prompt_tokens, ttl=300, price=PRICE):
    """空闲期按计划续命：返回 (续命次数, 总花费, 各次时刻)。"""
    d, t, spent, at = warm_delay_s(ttl), 0, 0.0, []
    while d and t + d <= MAX_IDLE_S:
        t += d
        dec = evaluate_cache_warming(prompt_tokens, "idle", price)
        if dec["action"] == "stop":
            break
        spent += dec["warm"]
        at.append(t)
    return len(at), spent, at


# ---------- M5 扩展管线与项目信任 ----------
def emit_tool_call(handlers, ev):  # 门：首个 block 即中止；handler 抛错向上抛，调用方转成错误结果（拒绝）
    for h in handlers:
        try:
            r = h(ev)
        except Exception:
            if "gate_failopen" in BREAK:
                continue  # 拆：像变换器那样吞掉异常
            raise
        if r and r.get("block"):
            return r
    return None


def emit_tool_result(handlers, ev):  # 链式变换：后一个看到前一个的改动，单个 handler 出错记下后继续
    errs = []
    for h in handlers:
        try:
            r = h(ev)
        except Exception as e:
            errs.append(str(e))
            continue
        ev.update(r or {})
    return ev, errs


def call_tool(ev, call_handlers, ran):  # prepareToolCall：门放行才执行
    try:
        r = emit_tool_call(call_handlers, ev)
    except Exception as e:
        return f"error: tool_call handler failed ({e})"
    if r:
        return f"blocked: {r['reason']}"
    ran.append(ev["input"]["command"])
    return "ok"


def permission_gate(ev):  # 对应 examples/extensions/permission-gate.ts 的三条模式，无界面时默认拒绝
    import re
    if re.search(r"\brm\s+(-rf?|--recursive)|\bsudo\b|\b(chmod|chown)\b.*777", ev["input"]["command"]):
        return {"block": True, "reason": "Dangerous command blocked (no UI for confirmation)"}


def resolve_trust(has_protected, override=None, ext=None, saved=None, default="ask", has_ui=True, answer=False):
    """resolveProjectTrusted 的七步顺序，返回 (是否信任, 在第几步定的)。"""
    if override is not None: return override, 1
    if not has_protected: return (True if saved is None else saved), 2
    if ext is not None: return ext == "yes", 3
    if saved is not None: return saved, 4
    if default == "always": return True, 5
    if default == "never": return False, 5
    if not has_ui: return False, 6
    return answer, 7


# ---------- 玩具场景与自测 ----------
def toy_tools():
    def edit(a, view):
        c = view.get(a["path"], "")
        return f"edited {a['path']}", c.replace(a["old"], a["new"])
    rd = lambda a, view: (view.get(a["path"], ""), None)
    return {"edit": {"dur": 2, "fn": edit, "mutates": True}, "read": {"dur": 1, "fn": rd},
            "slow_read": {"dur": 3, "fn": rd}, "ask": {"dur": 1, "fn": rd, "sequential": True}}


def selftest():
    # M1 正常路径：并行批的墙钟是最慢那个，结果按调用顺序
    fs = {"a.py": "x = 1\n"}
    ctx, log = agent_loop({"prompt": "go", "replies": [
        {"role": "assistant", "stop": "toolUse", "calls": [("c1", "slow_read", {"path": "a.py"}), ("c2", "read", {"path": "a.py"})]},
        {"role": "assistant", "stop": "stop"}]}, toy_tools(), fs)
    print("\n".join(log))
    res = [m for m in ctx if m["role"] == "toolResult"]
    assert [r["id"] for r in res] == ["c1", "c2"] and "batch wall time 3s" in "\n".join(log)
    # M1 陷阱：steering 在本轮工具跑完后、下次请求前进入；follow-up 等到将停才进入
    ctx, log = agent_loop({"prompt": "go", "replies": [
        {"role": "assistant", "stop": "toolUse", "calls": [("c1", "read", {"path": "a.py"})]},
        {"role": "assistant", "stop": "stop"}, {"role": "assistant", "stop": "stop"}]}, toy_tools(), fs,
        arrivals={1: [("steer", "S"), ("follow", "F")]})
    order = [m["content"] for m in ctx if m["role"] == "user"]
    assert order == ["go", "S", "F"], order
    print("steer/follow-up 到达顺序:", order)
    # M1 边缘：输出被截断（length）时，所有 tool call 不执行；整批 terminate 才收尾
    fs2 = {"a.py": "x = 1\n"}
    ctx, log = agent_loop({"prompt": "go", "replies": [
        {"role": "assistant", "stop": "length", "calls": [("c1", "edit", {"path": "a.py", "old": "x = 1", "new": "x = 2"})]},
        {"role": "assistant", "stop": "stop"}]}, toy_tools(), fs2)
    assert fs2["a.py"] == "x = 1\n" and [m for m in ctx if m["role"] == "toolResult"][0].get("error")
    print("length 截断：文件未被改动，模型得到错误结果后重发")
    # M1 并发改同一文件：队列串行，两处改动都留下
    fs3 = {"a.py": "x = 1\ny = 1\n"}
    _, w = run_batch([("c1", "edit", {"path": "a.py", "old": "x = 1", "new": "x = 2"}), ("c2", "edit", {"path": "a.py", "old": "y = 1", "new": "y = 2"})], toy_tools(), fs3, [])
    assert fs3["a.py"] == "x = 2\ny = 2\n" and w == 4
    print("同文件两次 edit：串行 %ss，结果 %r" % (w, fs3["a.py"]))
    # M2 会话树：切回早先条目再发言形成分支；上下文只含当前分支；文件只在出现对话后才创建
    s = Session()
    s.file = os.path.join(tempfile.mkdtemp(), "s.jsonl")
    s.add("model_change")
    assert not os.path.exists(s.file)
    u1 = s.add("message", message=msg("user", "fix bug"))
    a1 = s.add("message", message=msg("assistant", "try A"))
    s.add("message", message=msg("user", "A failed"))
    s.leaf = a1  # /tree 回到助手回复 try A，接着发言
    s.add("message", message=msg("user", "switch to B"))
    texts = [e["message"]["content"] for e in s.context()]
    assert texts == ["fix bug", "try A", "switch to B"] and len(open(s.file).read().splitlines()) == len(s.entries)
    print("会话树分支后的上下文:", texts, "；文件行数 =", len(s.entries))
    # M3 压缩：keepRecent=12 的正常切点、切在一轮中间、一轮起点
    m = [msg("user", "u" * 40), msg("assistant", "a" * 40, calls=[("t1", "read", {})]), msg("toolResult", "r" * 400, id="t1"),
         msg("assistant", "b" * 40), msg("user", "v" * 40), msg("assistant", "c" * 40)]
    r = find_cut_point(m, 15)
    assert (r["cut"], r["split"]) == (4, False), r
    r = find_cut_point(m[:3] + [msg("assistant", "d" * 200)], 30)
    assert r["split"] and r["turn_start"] == 0, r
    out = compact(m[:3] + [msg("assistant", "d" * 200)], 30)
    assert out["orphans"] == 0 and "split turn" in out["summary"]
    print("切在一轮中间:", out["info"], "→", out["summary"].replace("\n", " | "))
    trap = [msg("user", "u" * 40), msg("assistant", "a" * 40, calls=[("t1", "read", {})]), msg("toolResult", "r" * 400, id="t1"),
            msg("assistant", "b" * 40), msg("user", "v" * 40)]
    o = compact(trap, 40)
    assert o["info"]["cut"] == 3 and o["orphans"] == 0 and [x["role"] for x in o["kept"]] == ["assistant", "user"]
    print("预算耗在大工具结果上：切点顺延到其后的 assistant，保留", [x["role"] for x in o["kept"]], "，孤儿", o["orphans"])
    # M4 缓存预热：流式中 p=1，空闲时 p=0.15；10 万 token 与 30 万 token 的决定不同
    for toks, ph in [(100_000, "streaming"), (100_000, "idle"), (300_000, "idle")]:
        d = evaluate_cache_warming(toks, ph)
        print(f"  {toks:>7} token {ph:9s} warm=${d['warm']:.4f} miss=${d['miss']:.4f} p={d['p']} savings=${d['savings']:.4f} -> {d['action']}")
    assert evaluate_cache_warming(100_000, "streaming")["action"] == "warm" and evaluate_cache_warming(100_000, "idle")["action"] == "stop"
    assert evaluate_cache_warming(300_000, "idle")["action"] == "warm" and warm_delay_s(300) == 270 and warm_delay_s(10) is None and warm_delay_s(20) == 10
    n, spent, at = idle_timeline(300_000)
    assert n == 6 and at[0] == 270 and idle_timeline(100_000)[0] == 0
    print(f"30 万 token 空闲 30 分钟：续命 {n} 次，时刻 {at}，花费 ${spent:.3f}")
    # M5 门失败即拒绝、变换失败即放过；信任七步
    ran = []
    gates = [permission_gate, lambda ev: 1 / 0]
    assert call_tool({"input": {"command": "ls"}}, gates, ran).startswith("error") and ran == []
    assert call_tool({"input": {"command": "rm -rf build"}}, gates, ran).startswith("blocked")
    ev, errs = emit_tool_result([lambda e: 1 / 0, lambda e: {"content": "redacted"}], {"content": "secret"})
    assert ev["content"] == "redacted" and len(errs) == 1
    cases = [dict(has_protected=True, override=False), dict(has_protected=False), dict(has_protected=True, ext="yes"), dict(has_protected=True, saved=False),
             dict(has_protected=True, default="always"), dict(has_protected=True, has_ui=False), dict(has_protected=True, answer=True)]
    got = [resolve_trust(**c) for c in cases]
    assert [g[1] for g in got] == [1, 2, 3, 4, 5, 6, 7] and [g[0] for g in got] == [False, True, True, False, True, False, True]
    print("信任七步(是否信任, 第几步):", got)
    print("SELFTEST PASSED ✔")


def experiments():
    def show(name, change, normal, broken, lesson):
        print(f"[{name}] 改动: {change}\n    正常: {normal}\n    拆后: {broken}\n    教训: {lesson}")

    def e1():
        fs = {"a.py": "x = 1\ny = 1\n"}
        run_batch([("c1", "edit", {"path": "a.py", "old": "x = 1", "new": "x = 2"}), ("c2", "edit", {"path": "a.py", "old": "y = 1", "new": "y = 2"})], toy_tools(), fs, [])
        return repr(fs["a.py"])
    def e2():
        s = Session()
        s.add("message", message=msg("user", "fix bug"))
        a = s.add("message", message=msg("assistant", "try A"))
        s.add("message", message=msg("user", "A failed"))
        s.leaf = a
        s.add("message", message=msg("user", "switch to B"))
        return [e["message"]["content"] for e in s.context()]
    def e3():
        m = [msg("user", "u" * 40), msg("assistant", "a" * 40, calls=[("t1", "read", {})]), msg("toolResult", "r" * 400, id="t1"),
             msg("assistant", "b" * 40), msg("user", "v" * 40)]
        o = compact(m, 40)
        return f"切点 {o['info']['cut']}，保留段开头是 {o['kept'][0]['role']}，孤儿 toolResult {o['orphans']} 条"
    def e4():
        n, spent, at = idle_timeline(100_000)
        return f"10 万 token 空闲 30 分钟续命 {n} 次，花费 ${spent:.3f}（用户回来的概率按 0.15 算，期望只省 ${0.15 * evaluate_cache_warming(100_000, 'streaming')['miss']:.3f}）"
    def e5():
        ran = []
        r = call_tool({"input": {"command": "rm -rf build"}}, [lambda ev: 1 / 0], ran)  # 唯一的门自己出了错
        return f"{r}；实际执行的命令 {ran}"
    for name, fn, change, lesson in [
        ("E1 拆掉按路径串行的队列", e1, "run_batch 跳过 file_queue", "并行批里同一文件的读改写必须串行，否则后写覆盖先写"),
        ("E2 拆掉沿 leaf 回溯", e2, "Session.path 改按文件顺序取全部", "分支的价值在于上下文只含当前路径，否则放弃的做法会回灌"),
        ("E3 允许切在工具结果上", e3, "find_cut_point 把 toolResult 也算切点", "工具结果必须跟着它的调用，切点只能落在 user、assistant 等消息上"),
        ("E4 空闲时当作一定会继续", e4, "evaluate_cache_warming 空闲 p 取 1", "续命的账要按「用户真回来」的概率算，否则空闲时白烧钱"),
        ("E5 门像变换器一样吞异常", e5, "emit_tool_call 吞掉 handler 异常", "门失败必须当拒绝，变换失败才可以放过")]:
        normal = fn()
        key = {"E1": "file_queue", "E2": "leaf_path", "E3": "cut_toolresult", "E4": "idle_p", "E5": "gate_failopen"}[name[:2]]
        BREAK.add(key)
        try:
            broken = fn()
        finally:
            BREAK.discard(key)
        show(name, change, normal, broken, lesson)


if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest()
    elif "--experiments" in sys.argv: experiments()
    else: print(__doc__)
