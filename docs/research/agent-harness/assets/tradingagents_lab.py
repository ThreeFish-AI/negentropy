#!/usr/bin/env python3
"""TradingAgents v1.0.1 核心机制的确定性原型（纯标准库）。

验证的是机制是否自洽，不是模型是否聪明：材料里的模型（主 agent 与专家 agent）一律换成固定脚本，
没有随机数、没有真实等待（时间按虚拟毫秒推进），同一命令永远同一日志。控制流照 commit 121265d 缩写：
src/agents/loop.ts（runAgent、capReached、outputLimit）、src/engine/delegation.ts（run_agent、Semaphore、
capsFor）、src/tools/references.ts（同一步的结果不能引用）、src/tools/evidence-store.ts 与
src/contracts/citations.ts（证据 id、按首次出现编号）、src/agents/budget.ts（剪最旧的结果、留指针）、
src/engine/settlement.ts（评级结算）。数据是玩具数字，不复现材料的任何结果。

用法：
  python tradingagents_lab.py --selftest                 # 正常、限额、瘦身、结算四条路径加五次破坏实验
  python tradingagents_lab.py --turn [--steps N] [--time-ms N] [--window N] [--data-limit N] [--break D1..D5]
  python tradingagents_lab.py --settle [--break D5]                                             # 只跑评级结算
"""
import argparse
import json
import os
import re
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from heapq import heappop, heappush

FINAL_GRACE_MS = 120_000  # contracts/limits.ts MODEL.finalGraceMs
AT_ONCE, TURN_DATA_CALLS = 4, 6  # CALLS.atOnce（一个 agent 一步里同时在途的调用）、CALLS.turnDataCalls（整个提问里合计在途的取数调用）
CHARS_PER_TOKEN, MARGIN_TOKENS, OUTPUT_TOKENS, MIN_ELIDED_CHARS = 2, 2048, 200, 400  # CONTEXT.*
AGENT_STEPS = {"equity": 15, "macro": 12, "quant": 12, "risk": 12}  # specs/agents/*.md 的 steps
OBSERVATION_SESSIONS, BENCHMARK = 5, "SPY"  # engine/settlement.ts
THINK_MS = {"deep": 60_000, "quick": 30_000}  # 玩具模型一步的思考时长：主 agent 记 deep，专家记 quick
FINAL_MS, HURRIED_MS = 20_000, 10_000  # 收尾步的用时；被时间限额逼出来的那一步不思考，更快
CALL_MS = {"data": 20_000, "compute": 5_000, "control": 2_000}
AGENT_TOOL, CUT = "run_agent", "[cut to fit the context: evidence shows it again by its id, and references to it still work]"
PRICE = {"NVDA": (100.0, 112.0), "SPY": (500.0, 530.0)}  # 玩具价格：一年里的起点与终点
DAYS = ["2026-11-02", "2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06", "2026-11-09", "2026-11-10"]  # 后两行是玩具收盘价
NVDA = [200.00, 204.00, 203.00, 206.00, 208.00, 210.00, 211.00]
SPY = [600.00, 606.00, 604.00, 608.00, 610.00, 612.00, 613.00]
DATA_TOOLS = {  # 名字 -> (给模型读的正文, 留在证据仓里的数据)
    "quote": ("last 112.00", {"last": 112.0}), "profile": ("market cap 2.7T", {"cap": 2.7}),
    "estimates": ("forward EPS 5.20", {"eps": 5.2}), "comps": ("NVDA forward P/E 30.0x; peer median 35.0x", {"pe": 30.0}),
    "statements": ("FY26 revenue +55% year on year", {"growth": 55.0}), "news": ("8 articles, 6 positive", {"n": 8}),
    "technicals": ("RSI 62", {"rsi": 62.0}), "screen": ("rank 3 of 500 by revenue", {"rank": 3}),
    "ownership": ("2 insider sales in 90 days", {"sales": 2}), "macro_series": ("US CPI 2.9% year on year", {"cpi": 2.9}),
    "markets": ("S&P 500 +0.4%; VIX 14", {"vix": 14.0}), "prediction_markets": ("rate-cut odds 62%", {"odds": 62.0}),
    "filings": ("latest 10-Q filed 2026-08-27", {"form": "10-Q"}), "price_history": ("", {}),
}
CONCLUSION = {"equity": "valuation below peers.", "macro": "backdrop supportive, rates the swing factor.",
              "quant": "uptrend with momentum.", "risk": "drawdown risk moderate, an event ahead."}
AGENT_TOOLS = {  # specs/agents/*.md 各自的 tools
    "equity": ["quote", "profile", "estimates", "comps", "statements", "news"],
    "macro": ["macro_series", "markets", "prediction_markets", "quote", "price_history", "news"],
    "quant": ["price_history", "quote", "technicals", "screen", "news", "ownership"],
    "risk": ["quote", "price_history", "statements", "estimates", "filings", "news"]}
LABEL = {"equity": "Equity Research", "macro": "Macro Strategy", "quant": "Quant Research", "risk": "Risk Analysis"}
WINDOW, BREAK = 4350, set()  # 场景 D 的上下文窗口（token）；BREAK 是本次拆掉的零件

class Refusal(Exception): """工具拒绝执行：原因作为结果交回模型，不抛到循环外。"""

# ---------- 证据仓与引用（evidence-store.ts、citations.ts） ----------
class Store:
    def __init__(self):
        self.rec, self.n = {}, 1  # n 是下一个待发的编号：id 在结果返回时才给
    def publish(self, run, tool, label, body, payload, source, inputs=()):
        rid, self.n = f"e{self.n}", self.n + 1
        self.rec[rid] = dict(id=rid, run=run, step=run.step, tool=tool, label=label, payload=payload,
                             source=source, inputs=list(inputs))
        self.rec[rid]["text"] = f"[{rid}] {tool} {label}\nsource: {source}\n{body}"
        return self.rec[rid]

BRACKET = re.compile(r"\[\s*((?:e[1-9]\d*(?:\s*[,;]\s*e[1-9]\d*)*))\s*\]")

def citations_of(answer, store):
    """答案引用的 id 按首次出现编号；指向不存在记录的 id 不进编号，另列到 missing。"""
    sources, missing = [], []
    for m in BRACKET.finditer(answer):
        for rid in re.split(r"[,;]\s*", m.group(1)):
            rec = store.rec.get(rid)
            if rec is None and "D4" not in BREAK:  # D4：不查记录在不在，照单编号
                missing.append(rid)
                continue
            rec = rec or dict(id=rid, tool="?", label="", source="?")
            if rec["id"] not in [s["id"] for s in sources]:
                sources.append(dict(n=len(sources) + 1, **{k: rec[k] for k in ("id", "tool", "label", "source")}))
    return sources, missing

def number_citations(text, sources):
    """给读者看的版本：e 编号换成 [1], [2]，按来源清单；指向不存在记录的括号整个去掉。"""
    num = {s["id"]: s["n"] for s in sources}
    return BRACKET.sub(lambda m: (lambda ns: f"[{', '.join(map(str, ns))}]" if ns else "")(
        [num[r] for r in re.split(r"[,;]\s*", m.group(1)) if r in num]), text)

def source_line(s):  # 来源清单的一行，如 “[1] price_history NVDA (Tauric)”“[4] Equity Research report”
    return f"[{s['n']}] {s['source']} report" if s["tool"] == AGENT_TOOL else f"[{s['n']}] {s['tool']} {s['label']} ({s['source']})"

# ---------- 上下文瘦身（budget.ts） ----------
def estimate(messages):
    chars = len(json.dumps(messages, ensure_ascii=False))
    return -(-chars // CHARS_PER_TOKEN) + OUTPUT_TOKENS + MARGIN_TOKENS

def elide_oldest(messages):
    """把最旧的一条可剪结果就地换成指向它 id 的指针；最后一条工具消息（模型还没看过）不动。"""
    tool_at = [i for i, m in enumerate(messages) if m[0] == "tool"]
    for i in tool_at[:-1]:
        for r in messages[i][1]:
            if r.get("id") and r["name"] != AGENT_TOOL and not r.get("elided") and len(r["output"]) >= MIN_ELIDED_CHARS:
                full = r["output"]
                r["output"] = "" if "D3" in BREAK else f"[{r['id']}] {r['name']}\n{CUT}"  # D3：剪了不留指针
                r["elided"] = True
                return len(full) - len(r["output"])
    return 0

def fit_to_window(window, messages):
    elided = 0
    while estimate(messages) > window and elide_oldest(messages):
        elided += 1
    return None if estimate(messages) > window else elided  # 剪无可剪仍放不下：这一步失败

# ---------- 工具（references.ts、registry.ts） ----------
def resolve(node, run, inputs):
    """参数里的 {"ref": "eN"} 先换成该结果的数据；本步内才产生的结果拒绝引用。"""
    if isinstance(node, dict) and "ref" in node:
        rec = run.ctx.store.rec.get(node["ref"])
        if rec is None or (rec["run"] is run and rec["step"] == run.step):
            raise Refusal(f'{node["ref"]} comes from a call in this same step, so it was not there yet '
                          "when the calls were made: make this call in the next step.")
        inputs.append(rec["id"])
        return rec["payload"]
    if isinstance(node, dict):
        return {k: resolve(v, run, inputs) for k, v in node.items()}
    return [resolve(v, run, inputs) for v in node] if isinstance(node, list) else node

def calc(expr, **values):
    """calc 的玩具版：只认数字、变量（可取字段 a.last）、加减乘除与括号，值一律取自已记录的结果。"""
    tokens, pos = re.findall(r"\d+\.?\d*|[A-Za-z_]\w*|\.|[()+\-*/]", expr), 0
    def peek():
        return tokens[pos] if pos < len(tokens) else None
    def atom():
        nonlocal pos
        tok, pos = tokens[pos], pos + 1
        if tok == "(":
            v, pos = expr_(), pos + 1
            return v
        if tok == "-":
            return -atom()
        value = values[tok] if tok[0].isalpha() else float(tok)
        while peek() == ".":
            pos += 2
            value = value[tokens[pos - 1]]
        return value
    def term():
        nonlocal pos
        v = atom()
        while peek() in ("*", "/"):
            op, pos = tokens[pos], pos + 1
            v = v * atom() if op == "*" else v / atom()
        return v
    def expr_():
        nonlocal pos
        v = term()
        while peek() in ("+", "-"):
            op, pos = tokens[pos], pos + 1
            v = v + term() if op == "+" else v - term()
        return v
    v = expr_()
    assert pos == len(tokens), f"bad expr {expr}"
    return round(v, 10)

def execute(run, call):
    """一次工具调用：取数结果与计算结果都记进证据仓；control 类不记。"""
    ctx, name = run.ctx, call["tool"]
    if name == "calc":
        inputs = []
        args = resolve({k: v for k, v in call.items() if k not in ("tool", "label")}, run, inputs)
        value = calc(args.pop("expr"), **args)
        rec = ctx.store.publish(run, name, call["label"], f"{value:g}", {"value": value}, "computed", inputs)
    elif name == "record_decision":
        ctx.staged = {k: call[k] for k in ("instrument", "rating", "horizon")}
        return {"name": name, "output": f"Recorded: {call['rating']} on {call['instrument']}, "
                                         "kept when your answer is complete."}
    else:
        if name == "price_history":
            first, last = PRICE[call["symbol"]]
            body = "".join(f"2026-{i:02d} close {first + (last - first) * i / 23:.2f}\n" for i in range(24))
            payload = {"first": first, "last": last}
        else:
            body, payload = DATA_TOOLS[name]
        rec = ctx.store.publish(run, name, f"{call.get('symbol', 'NVDA')}", body, payload, "Tauric")
    return {"id": rec["id"], "name": name, "output": rec["text"]}

# ---------- 脚本化模型：每一步要么发出一批调用，要么写出最终答案 ----------
def seen(run, tool, label=""):
    """模型此刻看得见的结果 id：原文还在，或虽被剪但留着指针（D3 之下指针没了，就等于看不见）。"""
    return [r["id"] for m in run.messages if m[0] == "tool" for r in m[1]
            if r.get("id") and r["name"] == tool and label in run.ctx.store.rec[r["id"]]["label"]
            and not (r.get("elided") and "D3" in BREAK)]

value = lambda run, rid: run.ctx.store.rec[rid]["payload"]["value"]  # noqa: E731

def main_script(run, step):
    if step == 0:
        return [dict(tool="price_history", symbol="NVDA"), dict(tool="price_history", symbol="SPY"),
                dict(tool=AGENT_TOOL, agent="equity", title="NVDA valuation", brief="Research NVDA's valuation and results."),
                dict(tool=AGENT_TOOL, agent="macro", title="Rates and the backdrop", brief="Research the backdrop bearing on NVDA."),
                dict(tool=AGENT_TOOL, agent="quant", title="NVDA one-year trend", brief="Research NVDA's one-year trend against SPY."),
                dict(tool=AGENT_TOOL, agent="risk", title="What makes NVDA lose", brief="Research what could make a NVDA position lose.")]
    nv, sp = seen(run, "price_history", "NVDA"), seen(run, "price_history", "SPY")
    if step == 1:
        guess = run.ctx.store.n  # 模型顺手猜了同一步两个 calc 结果的 id
        return [dict(tool="calc", label="NVDA 1y return %", expr="(a.last / a.first - 1) * 100", a={"ref": nv[0]}),
                dict(tool="calc", label="SPY 1y return %", expr="(a.last / a.first - 1) * 100", a={"ref": sp[0]}),
                dict(tool="calc", label="gap (guessed ids)", expr="a.value - b.value", a={"ref": f"e{guess}"}, b={"ref": f"e{guess + 1}"}),
                dict(tool="record_decision", instrument="NVDA", rating="Buy", horizon="12 months")]
    if step == 2:
        a, b = seen(run, "calc", "NVDA 1y"), seen(run, "calc", "SPY 1y")
        again = [dict(tool="calc", label="NVDA last close", expr="a.last", a={"ref": nv[0]})] if nv else []  # e1 此刻已被剪成指针
        return [dict(tool="calc", label="gap", expr="a.value - b.value", a={"ref": a[0]}, b={"ref": b[0]})] + again
    return main_answer(run)

def main_answer(run):
    parts = []
    a, b, g = seen(run, "calc", "NVDA 1y"), seen(run, "calc", "SPY 1y"), seen(run, "calc", "gap")
    if a and b:
        parts.append(f"NVDA rose {value(run, a[0]):.1f}% over a year [{a[0]}], SPY {value(run, b[0]):.1f}% [{b[0]}]")
    if g:
        parts.append(f"a gap of {value(run, g[0]):.1f} points [{g[0]}]")
    parts += [f"{run.ctx.store.rec[rid]['source']} report [{rid}]" for rid in seen(run, AGENT_TOOL)]
    if seen(run, "price_history"):
        parts.append("prices from " + " ".join(f"[{r}]" for r in seen(run, "price_history")))
    missing = [what for what, got in (("the gap", g), ("the specialist reports", seen(run, AGENT_TOOL)),
                                      ("the return figures", a and b)) if not got]
    text = ". ".join(parts) + ". Rating: Buy. Sentiment is upbeat [e99]."
    return text + (f" Missing: {', '.join(missing)}." if missing else "")

def sub_report(run):
    rec = run.ctx.store.rec
    got = [r["id"] for m in run.messages if m[0] == "tool" for r in m[1] if r.get("id")]
    lines = [f"{rec[r]['tool']}: {rec[r]['text'].splitlines()[-1]} [{r}]" for r in got]
    missing = [t for t in run.tools if t not in {rec[r]["tool"] for r in got}]
    head = "Conclusion: " + CONCLUSION[run.name]
    return head + " Findings: " + "; ".join(lines) + ". Uncertain: analyst estimates may lag. " + (
        f"Missing: {', '.join(missing)}." if missing else "Nothing missing.")

def sub_script(run, step):  # 专家的脚本：先把工具表里的数据各取一次，再写报告
    return [dict(tool=t, symbol="NVDA") for t in run.tools] if step == 0 else sub_report(run)

# ---------- 一次提问的运行时（loop.ts、delegation.ts） ----------
class Sim:
    """虚拟时钟：事件按（时刻, 序号）出队，同一命令永远同一顺序。"""
    def __init__(self):
        self.t, self.h, self.seq, self.log = 0, [], 0, []
    def at(self, dt, fn):
        self.seq += 1  # noqa: B012  序号保证同一时刻的事件按入队顺序出队
        heappush(self.h, (self.t + dt, self.seq, fn))
    def say(self, run, text):
        self.log.append(f"{self.t / 1000:6.1f}s {run.name:7s} {text}")

class Semaphore:
    """至多 limit 个同时进行；做完的名额直接交给下一位排队者（delegation.ts）。"""
    def __init__(self, sim, limit):
        self.sim, self.limit, self.holding, self.waiting, self.peak = sim, limit, 0, [], 0
    def enter(self, start):
        if self.holding < self.limit:
            self.holding, self.peak = self.holding + 1, max(self.peak, self.holding + 1)
            start()
        else:
            self.waiting.append(start)
    def leave(self):
        if self.waiting:
            self.waiting.pop(0)()
        else:
            self.holding -= 1

class Ctx:
    def __init__(self, sim, window=None, data_limit=None):
        self.sim, self.store, self.window, self.staged, self.committed, self.runs = sim, Store(), window, None, None, []
        self.data = Semaphore(sim, 10 ** 9 if "D2" in BREAK else data_limit or TURN_DATA_CALLS)  # D2：不共用取数额度

class Run:
    def __init__(self, ctx, name, tier, script, caps, brief, tools=(), parent=None):
        self.ctx, self.name, self.tier, self.script, self.caps, self.tools = ctx, name, tier, script, caps, tools
        self.parent, self.children = parent, []
        self.messages, self.step, self.gen, self.awaiting, self.results = [("user", brief)], 0, 0, 0, {}
        self.cap, self.done, self.wall = None, None, None
        self.at_once = Semaphore(ctx.sim, AT_ONCE)
        if caps.get("time_ms") is not None:  # 时间限额是一堵墙：只剩收尾预留时停止收集
            self.reserve = min(FINAL_GRACE_MS, caps["time_ms"] // 4)
            self.wall, start = ctx.sim.t + caps["time_ms"], ctx.sim.t
            ctx.sim.at(caps["time_ms"] - self.reserve, lambda: self.reach_cap("time"))
        ctx.runs.append(self)
    def start_step(self):
        final = self.cap is not None
        if final and "D1" in BREAK:  # D1：到限额就结束，不留收尾步
            return self.finish("capped", "")
        if self.cap is None and self.step >= self.caps["steps"]:
            return self.reach_cap("steps")
        if self.ctx.window and fit_to_window(self.ctx.window, self.messages) is None:
            return self.finish("failed", "")
        if self.ctx.window and any(r.get("elided") for m in self.messages if m[0] == "tool" for r in m[1]):
            self.ctx.sim.say(self, "notice: older results set aside (cut to a pointer to their ids)")
        self.gen, g, self.awaiting = self.gen + 1, self.gen + 1, 1
        ms = (HURRIED_MS if self.cap == "time" else FINAL_MS) if final else THINK_MS[self.tier]
        left = None if self.wall is None else self.wall - self.ctx.sim.t
        cut = left is not None and ms > left  # 答案写到墙为止
        after = (lambda: self.finish("capped", "" if cut else self.wrap_up())) if final else self.issue  # 收尾步只写答案
        self.ctx.sim.at(min(ms, left) if cut else ms, lambda: g == self.gen and after())
    def wrap_up(self):
        out = self.script(self, self.step)  # 收尾步不许调工具（toolChoice none）：脚本仍给出调用时，改写成收尾答案
        return out if isinstance(out, str) else (main_answer if self.parent is None else sub_report)(self)
    def reach_cap(self, cap):
        if self.cap or self.done:
            return
        self.cap, self.gen, self.awaiting, self.results = cap, self.gen + 1, 0, {}
        self.ctx.sim.say(self, f"notice: cap_{cap}; one final step without tools")
        for child in self.children:  # 在途的委派随之取消
            if not child.done:
                child.done = ("cancelled", "")
        self.start_step()
    def finish(self, status, text):
        self.done, self.ended = (status, text), self.ctx.sim.t
        self.ctx.sim.say(self, f"{status}: {' '.join(text.split())[:150] or '(empty answer)'}")
        if self.parent is not None:
            self.parent.at_once.leave()
            if self.parent.done is None and self.parent.cap is None:
                rec = self.ctx.store.publish(self.parent, AGENT_TOOL, self.label, text, None, LABEL[self.name])
                self.parent.deliver(self.call, {"id": rec["id"], "name": AGENT_TOOL, "output": rec["text"]})
    def issue(self):
        calls, g = self.script(self, self.step), self.gen
        if isinstance(calls, str):
            return self.finish("completed", calls)
        self.messages.append(("assistant", calls))  # 调用留在对话里，结果跟在后面
        self.awaiting = len(calls)
        for i, call in enumerate(calls):
            self.at_once.enter(lambda call=call, i=i: self.launch(call, i, g))
    def launch(self, call, i, g):
        kind = "agent" if call["tool"] == AGENT_TOOL else "data" if call["tool"] in DATA_TOOLS else (
            "control" if call["tool"] == "record_decision" else "compute")
        if kind == "agent":  # capsFor：专家比主 agent 停手再早四分之一预留，报告才赶得上（delegation.ts）
            left = None if self.wall is None else max(0, self.wall - self.reserve - self.reserve // 4 - self.ctx.sim.t)
            child = Run(self.ctx, call["agent"], "quick", sub_script, {"steps": AGENT_STEPS[call["agent"]], "time_ms": left},
                        call["brief"], AGENT_TOOLS[call["agent"]], parent=self)
            child.label, child.call = call["title"], i
            self.children.append(child)
            self.ctx.sim.say(self, f"briefs {LABEL[child.name]} (own context, own tools)")
            return child.start_step()
        done = lambda: self.complete(call, i, g, kind)  # noqa: E731
        if kind == "data":
            return self.ctx.data.enter(lambda: self.ctx.sim.at(CALL_MS[kind], done))
        self.ctx.sim.at(CALL_MS[kind], done)
    def complete(self, call, i, g, kind):
        if kind == "data":
            self.ctx.data.leave()  # 先还取数名额，再放本 agent 的下一个调用进场
        self.at_once.leave()
        if g != self.gen:
            return
        try:
            result = execute(self, call)
        except Refusal as error:
            result = {"name": call["tool"], "output": str(error), "isError": True}
        self.deliver(i, result)
    def deliver(self, i, result):
        self.results[i], self.awaiting = result, self.awaiting - 1
        if self.awaiting:
            return
        self.messages.append(("tool", [self.results[k] for k in sorted(self.results)]))
        self.results, self.step = {}, self.step + 1
        self.start_step()

def turn(steps=30, time_ms=None, window=None, data_limit=None):
    """一次提问：主 agent 加它委派的专家，返回（上下文、主 agent 的结局、来源清单、落空引用）。"""
    sim = Sim()
    ctx = Ctx(sim, window, data_limit)
    main = Run(ctx, "main", "deep", main_script, {"steps": steps, "time_ms": time_ms}, "Full analysis of NVDA. Is it a Buy?")
    main.start_step()
    while sim.h:
        t, _, fn = heappop(sim.h)
        sim.t = t
        fn()
    for run in ctx.runs:  # 提问结束：没跑完的专家记为 cancelled；评级只在答案写成后才落盘
        if run is not main and not run.done:
            run.done = ("cancelled", "")
    ctx.committed = ctx.staged if ctx.staged and main.done[0] in ("completed", "capped") else None
    return ctx, main, *citations_of(main.done[1], ctx.store)

# ---------- 评级结算（settlement.ts） ----------
NY = timezone(timedelta(hours=-5))  # 玩具日历：收盘固定在纽约 16:00，不算夏令时与提前收盘日

ms = lambda date, hour: int(datetime.strptime(date, "%Y-%m-%d").replace(hour=hour, tzinfo=NY).timestamp()) * 1000  # noqa: E731

def settle(effective, decided_ms, stock, bench, sessions=OBSERVATION_SESSIONS):
    """入场价=做出决定之后基准的第一个收盘，出场=再过 sessions 个交易日；这是对头几天的观察，不是裁决。"""
    after = ms(effective, 0) if "D5" in BREAK else decided_ms  # D5：入场改用决定当日的收盘
    calendar = sorted((b for b in bench if ms(b["date"], 16) > after), key=lambda b: b["date"])
    if len(calendar) < sessions + 1:
        return {"state": "immature", "reason": f"fewer than {sessions + 1} sessions have traded since {effective}"}
    window, by_date = calendar[: sessions + 1], {b["date"]: b for b in stock}
    if any(b["close"] is None or by_date.get(b["date"], {}).get("close") is None for b in window):
        return {"state": "gap", "reason": "no close for a session in the window"}
    first, last = window[0], window[-1]
    entry, exit_ = by_date[first["date"]]["close"], by_date[last["date"]]["close"]
    raw, benchmark_return = exit_ / entry - 1, last["close"] / first["close"] - 1
    return {"state": "settled", "entry": (first["date"], entry), "exit": (last["date"], exit_),
            "raw": raw, "benchmark_return": benchmark_return, "alpha": raw - benchmark_return}

closes = lambda prices: [dict(date=d, close=p, final=True) for d, p in zip(DAYS, prices)]  # noqa: E731
DECIDED = ms("2026-11-02", 18) + 30 * 60_000  # 决定做在 2026-11-02 收盘后（纽约 18:30）

# ---------- 实景：正常、限额、瘦身、结算与五次破坏实验（show 打印逐事件日志） ----------
show = lambda log: print("\n".join("      " + line[:230] for line in log))  # noqa: E731

def selftest():
    out, rows = {}, []
    calcs = lambda run: [value(run, r) for r in seen(run, "calc")]  # noqa: E731
    results = lambda run: [r for m in run.messages if m[0] == "tool" for r in m[1]]  # noqa: E731
    print("== A 正常路径：默认只有步数上限（30 步），没有时间与 token 上限 ==")
    ctx, main, sources, missing = turn()
    assert main.done[0] == "completed" and main.step == 3 and ctx.sim.t == 390_000, main.done
    assert calcs(main) == [12.0, 6.0, 6.0, 112.0], calcs(main)
    assert any("comes from a call in this same step" in r["output"] for r in results(main))  # 猜同一步的 id 被拒
    assert [s["n"] for s in sources] == list(range(1, 10)) and [s["tool"] for s in sources[3:7]] == [AGENT_TOOL] * 4, sources
    assert missing == ["e99"] and ctx.data.peak == 6 and len(ctx.store.rec) == 34, (missing, ctx.data.peak, len(ctx.store.rec))
    assert ctx.committed == {"instrument": "NVDA", "rating": "Buy", "horizon": "12 months"}
    out["A"] = dict(status=main.done[0], seconds=ctx.sim.t / 1000, records=len(ctx.store.rec), peak=ctx.data.peak,
                    sources=[source_line(s) for s in sources], missing=missing, answer=number_citations(main.done[1], sources))
    show(ctx.sim.log)
    print("== B 步数上限设为 1：收集一步后进入收尾步 ==")
    ctx, main, sources, missing = turn(steps=1)
    assert main.done[0] == "capped" and "Missing: the gap, the return figures." in main.done[1], main.done
    out["B"] = dict(status=main.done[0], seconds=ctx.sim.t / 1000, answer=main.done[1])
    print("== C 时间上限 200 秒：预留 min(120 秒, 时限的四分之一) 写答案 ==")
    ctx, main, sources, missing = turn(time_ms=200_000)
    assert main.done[0] == "capped" and main.ended == 160_000 and "Missing: the gap, the return figures." in main.done[1], main.done
    assert all(r.done[0] == "capped" for r in ctx.runs[1:]) and ctx.data.holding == 0 and not ctx.data.waiting
    out["C"] = dict(status=main.done[0], seconds=ctx.sim.t / 1000, answer=main.done[1],
                    reports={r.name: r.done[1].split("Missing:")[-1].strip() if "Missing:" in r.done[1] else "complete" for r in ctx.runs[1:]})
    show(ctx.sim.log)
    print("== D 上下文窗口偏小：放不下就剪最旧的取数结果，报告不剪，按 id 引用照常 ==")
    ctx, main, sources, missing = turn(window=WINDOW)
    cut = [r["id"] for r in results(main) if r.get("elided")]
    assert cut == ["e1", "e2"] and main.done[0] == "completed" and calcs(main) == [12.0, 6.0, 6.0, 112.0], cut
    assert all(CUT not in r["output"] for r in results(main) if r["name"] == AGENT_TOOL) and len(sources) == 9
    out["D"] = dict(cut=cut, sources=len(sources), answer=main.done[1])
    print("== E 评级结算：决定之后 5 个交易日，对照 SPY ==")
    good = settle("2026-11-02", DECIDED, closes(NVDA), closes(SPY))
    assert good["state"] == "settled" and [round(good[k] * 100, 2) for k in ("raw", "benchmark_return", "alpha")] == [3.43, 1.16, 2.28], good
    young = settle("2026-11-02", DECIDED, closes(NVDA), closes(SPY)[:4])
    gap = settle("2026-11-02", DECIDED, closes([200.00, 204.00, None] + NVDA[3:]), closes(SPY))
    assert young["state"] == "immature" and gap["state"] == "gap", (young, gap)
    out["E"] = dict(good=good, young=young["reason"], gap=gap["reason"])
    print("== 破坏实验：每次只拆一个零件 ==")
    for name, what in (("D1", "拔掉收尾步：到限额直接结束"), ("D2", "拔掉共享取数额度：专家各取各的"),
                       ("D3", "剪结果不留指针"), ("D4", "引用不查记录在不在"), ("D5", "入场改用决定当日的收盘")):
        BREAK.clear()
        BREAK.add(name)
        if name == "D5":
            got = dict(raw=round(settle("2026-11-02", DECIDED, closes(NVDA), closes(SPY))["raw"] * 100, 2))
        else:
            ctx, main, sources, missing = turn(**({"window": WINDOW} if name == "D3" else {"steps": 2} if name == "D1" else {}))
            got = {"D1": lambda: dict(answer=main.done[1], status=main.done[0], committed=ctx.committed["rating"]),
                   "D2": lambda: dict(peak=ctx.data.peak, seconds=ctx.sim.t / 1000),
                   "D3": lambda: dict(sources=len(sources), prices_cited="prices from" in main.done[1]),
                   "D4": lambda: dict(sources=len(sources), missing=missing, last=source_line(sources[-1]))}[name]()
        rows.append(got)
        print(f"   {name} {what}: {got}")
    BREAK.clear()
    assert rows[0] == dict(answer="", status="capped", committed="Buy"), rows[0]
    assert rows[1]["peak"] == 16 and rows[1]["seconds"] < out["A"]["seconds"], rows[1]
    assert rows[2] == dict(sources=7, prices_cited=False), rows[2]
    assert rows[3] == dict(sources=10, missing=[], last="[10] ?  (?)"), rows[3]
    assert rows[4]["raw"] == 5.0, rows[4]
    path = os.path.join(tempfile.gettempdir(), "tradingagents-lab.json")
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(out, handle, ensure_ascii=False, indent=1)
    print(f"SELFTEST PASSED \u2714 (产物写入 {path})")

def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for flag in ("selftest", "turn", "settle"):
        parser.add_argument(f"--{flag}", action="store_true")
    parser.add_argument("--steps", type=int, default=30, help="主 agent 的步数上限")
    parser.add_argument("--time-ms", type=int, help="时间上限（毫秒）")
    parser.add_argument("--window", type=int, help="上下文窗口（token）")
    parser.add_argument("--data-limit", type=int, help="整个提问共享的在途取数调用名额（默认 6）")
    parser.add_argument("--break", dest="brk", action="append", default=[], choices=["D1", "D2", "D3", "D4", "D5"])
    args = parser.parse_args()
    BREAK.update(args.brk)
    if args.selftest:
        return selftest()
    if args.turn:
        ctx, main, sources, missing = turn(args.steps, args.time_ms, args.window, args.data_limit)
        show(ctx.sim.log)
        print("   answer:", main.done[1])
        print("   sources:", " | ".join(source_line(s) for s in sources), "| missing:", missing)
    elif args.settle:
        print(settle("2026-11-02", DECIDED, closes(NVDA), closes(SPY)))
    else:
        parser.print_help()

if __name__ == "__main__":
    sys.exit(main())
