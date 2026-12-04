#!/usr/bin/env python3
"""SkillCycle 四机制 · 最小确定性原型（纯标准库、无随机数、同一命令永远同一输出）。

声明：只验证「机制逻辑」，不复现 SkillCycle（arXiv:2610.09430v1）的数字，也不评估模型聪明与否。
学生策略、老师重打分与「提出改动的大模型」全部是确定性 mock：
  - 策略 = 一张「状态 × 动作」的分数表 θ，分数过 softmax 得概率；
  - 老师 = 同一张分数表，加上路由选中的那一条规则带来的加分；
  - 提案器 = 按证据条数触发的脚本化候选。
一个动作记一个词元；解码随机数由（种子, 任务, 步）经整数散列得到。

玩具域（文字家务的极简版，三类任务，选错动作立即判该局失败）：
  pick  : unseen → visible → holding          找 → 拿 → 放
  clean : unseen → visible → dirty → clean    找 → 拿 → 洗 → 放
  pick2 : unseen → visible → holding ×2       找 → 拿 → 放，两件
初始技能库里 K_place 的适用条件写得太宽（「手里拿着东西就去找地方放下」把没洗过的也算进去）：
对搬运任务是对的，对清洗任务是帮倒忙。

机制 → 实现单元：
  M1 同权重师生的带符号概率差     gap 记录在 rollout()，更新在 train_cycle()
  M2 状态感知、关键事件优先的路由  route()
  M3 证据驱动的诊断与筛查       select_records() / influence() / propose() / screen()
  M4 成对验证与两道闸          paired() / gate() / revise()

运行:
  python3 skillcycle_lab.py --selftest        逐机制日志 + assert，末尾 SELFTEST PASSED ✔
  python3 skillcycle_lab.py --break D1..D5    只打开对应破坏开关，末尾一行 BREAK Dn: 正常 vs 破坏
  python3 skillcycle_lab.py --walk            机制一的单步走查（一个决策上的概率、差值与更新）
  python3 skillcycle_lab.py --demo            三种修订安排并排摘要
  python3 skillcycle_lab.py --eps 0.05 | --strength 3 | --pairs 8   预测题的新输入
  python3 skillcycle_lab.py --count <md>      笔记字数门（中文字数 + 英文单词）
"""
import sys
import math

BREAK = set()
OPTS = {"eps": 1e-4, "strength": 5.0, "pairs": 16}
QUIET = False


def say(*a):
    if not QUIET:
        print(*a)


# ══════════════ 玩具域 ══════════════
CHAINS = {"pick": ["unseen", "visible", "holding"],
          "clean": ["unseen", "visible", "dirty", "clean"],
          "pick2": ["unseen", "visible", "holding", "unseen", "visible", "holding"]}
FAMS = ("pick", "clean", "pick2")
CORRECT = {"unseen": "search", "visible": "take", "holding": "place", "dirty": "wash", "clean": "place"}
# 学生初始分数表（按观察标签）：除 dirty（本来就会先洗）外，每一步都偏好一个错误动作
INIT = {"unseen": {"search": 0.0, "take": 1.0, "wait": 0.5},
        "visible": {"take": 0.0, "search": 1.0, "wait": 0.5},
        "holding": {"place": 0.0, "take": 1.0, "wait": 0.5},
        "dirty": {"wash": 2.0, "place": 1.0, "wait": 0.5},
        "clean": {"place": 0.0, "wash": 1.0, "wait": 0.5}}


TRAIN_TASKS = [0, 1, 2, 3, 4, 5, 6, 7, 8]                 # 训练任务：每类 3 个
DEV_TASKS = {f: [100 + i * 3 + FAMS.index(f) for i in range(16)] for f in FAMS}    # 验收面板：每类 16 个
TEST_TASKS = {f: [200 + i * 3 + FAMS.index(f) for i in range(16)] for f in FAMS}   # 最终测试面板：每类 16 个
TASK_FAMILY = {t: FAMS[i % 3] for i, t in enumerate(TRAIN_TASKS)}
TASK_FAMILY.update({t: f for f in FAMS for t in DEV_TASKS[f] + TEST_TASKS[f]})


def family(task):
    return TASK_FAMILY[task]

TRAIN_SEEDS, EVAL_SEEDS = (1, 2, 3, 4), (1, 2, 3)
LR, ETA, CG = 0.3, 0.5, 3.0                               # 学习率、差值注入系数、差值裁剪
N_UPDATES, CYCLES, GAMMA = 4, 3, 0.8                      # 每轮更新次数、轮数、未知记录的分位参数
DIRTY_ADD = 10                                            # dirty 状态「无规则可用」的无效记录达到此数才提出「新增洗的规则」


def initial_bank():
    return [{"id": "G_search", "kind": "general", "tags": {"unseen"}, "families": None, "prio": 0, "spec": 1, "action": "search", "weight": 2.0, "active": True},
            {"id": "K_take", "kind": "critical", "tags": {"visible"}, "families": None, "prio": 1, "spec": 1, "action": "take", "weight": 2.0, "active": True},
            {"id": "K_place", "kind": "critical", "tags": {"holding", "dirty", "clean"}, "families": None, "prio": 2, "spec": 1, "action": "place", "weight": 2.0, "active": True}]


def clone(bank):
    return [dict(r, tags=set(r["tags"])) for r in bank]


def initial_theta():
    return {(f, i, a): v for f in FAMS for i, tag in enumerate(CHAINS[f]) for a, v in INIT[tag].items()}


def u01(seed, task, idx):
    """解码随机数：同（种子, 任务, 步）永远同一个值 ∈ [0,1)。"""
    x = (seed * 2654435761 + task * 40503 + idx * 97 + 1) % 4294967296
    x ^= x >> 13
    x = (x * 1274126177) % 4294967296
    return ((x ^ (x >> 16)) + 0.5) / 4294967296


# ══════════════ M2 路由 ══════════════
def route(tag, bank, fam):
    """先判适用、再排优先级；关键事件文档并列第一则弃权（返回 None）；没有关键事件文档适用才退回通用文档。"""
    def eligible(r):
        if not r["active"]:
            return False
        if "D1" in BREAK:                                   # 破坏 D1：只看优先级、不看适用条件
            return True
        return tag in r["tags"] and (r["families"] is None or fam in r["families"])
    crit = [r for r in bank if r["kind"] == "critical" and eligible(r)]
    gen = [r for r in bank if r["kind"] == "general" and eligible(r)]
    pool = crit or gen
    if not pool:
        return None
    rank = lambda r: (r["prio"], r["spec"])                 # noqa: E731
    top = max(rank(r) for r in pool)
    best = [r for r in pool if rank(r) == top]
    return best[0] if len(best) == 1 else None              # 并列第一：弃权，不硬选


# ══════════════ M1 同权重师生与带符号概率差 ══════════════
def probs(theta, key, tag, rule):
    acts = list(INIT[tag])
    ls = [theta[key + (a,)] + (rule["weight"] if rule and rule["action"] == a else 0.0) for a in acts]
    m = max(ls)
    ex = [math.exp(v - m) for v in ls]
    z = sum(ex)
    return acts, [e / z for e in ex]


def logp(theta, key, tag, rule, action):
    acts, ps = probs(theta, key, tag, rule)
    return math.log(ps[acts.index(action)])


def rollout(theta, bank, task, seed, use_skill):
    """走一局。use_skill=False 为学生视角（不带技能）；记录里的 g = 带技能 − 不带技能 的对数概率。"""
    fam, chain, idx, steps = family(task), CHAINS[family(task)], 0, []
    while True:
        tag, key = chain[idx], (fam, idx)
        rule = route(tag, bank, fam)
        acts, ps = probs(theta, key, tag, rule if use_skill else None)
        c, action = 0.0, acts[-1]
        for a, p in zip(acts, ps):
            c += p
            if u01(seed, task, idx) < c:
                action = a
                break
        ok = action == CORRECT[tag]
        label = -1 if not ok else (1 if idx == len(chain) - 1 else 0)    # 0 表示不给标签
        steps.append({"task": task, "seed": seed, "fam": fam, "idx": idx, "tag": tag, "action": action,
                      "rule": rule["id"] if rule else None, "label": label,
                      "g": logp(theta, key, tag, rule, action) - logp(theta, key, tag, None, action)})
        if not ok or idx == len(chain) - 1:
            return steps, int(ok)
        idx += 1


def train_cycle(theta, bank):
    """N_UPDATES 次更新：同一任务的 4 个种子为一组，环境优势 = 回报 − 组均值；差值注入优势，正负都留。"""
    evidence = []
    for _ in range(N_UPDATES):
        batch = [[rollout(theta, bank, t, s, False) for s in TRAIN_SEEDS] for t in TRAIN_TASKS]
        for group in batch:
            mean = sum(R for _, R in group) / len(group)
            for steps, R in group:
                for r in steps:
                    g = max(r["g"], 0.0) if "D2" in BREAK else r["g"]     # 破坏 D2：丢掉负号
                    theta[(r["fam"], r["idx"], r["action"])] += LR * ((R - mean) + ETA * max(-CG, min(CG, g)))
                    evidence.append(dict(r, A=R - mean))
    return evidence


# ══════════════ M3 证据驱动的诊断与筛查 ══════════════
def select_records(evidence):
    """有标签的全留；无标签的按分歧（|g|）排序后只留后 (1-γ)，并受每局 2 条、每任务 12 条的上限约束。"""
    labeled = [r for r in evidence if r["label"] != 0]
    kept, per_ep, per_task = [], {}, {}
    for fam in FAMS:
        grp = sorted((r for r in evidence if r["label"] == 0 and r["fam"] == fam), key=lambda r: (abs(r["g"]), r["task"], r["seed"], r["idx"]))
        for r in grp[int(GAMMA * len(grp)):]:
            ep, tk = (r["task"], r["seed"]), r["task"]
            per_ep[ep], per_task[tk] = per_ep.get(ep, 0) + 1, per_task.get(tk, 0) + 1
            if per_ep[ep] <= 2 and per_task[tk] <= 12:
                kept.append(r)
    return labeled + kept


def influence(theta, bank, sel):
    """规则移除重打分：用冻结的 θ 重算 d = 带规则 − 不带规则；同时给出训练时缓存的 g 作对照。按（规则, 状态, 成败）聚合。"""
    agg = {}
    for r in sel:
        if not r["rule"]:
            continue
        key, tag = (r["fam"], r["idx"]), r["tag"]
        rule = next(x for x in bank if x["id"] == r["rule"])
        d = logp(theta, key, tag, rule, r["action"]) - logp(theta, key, tag, None, r["action"])
        k = (r["rule"], r["tag"], "成功" if r["label"] == 1 else ("无效" if r["label"] == -1 else "无标签"))
        a = agg.setdefault(k, {"n": 0, "d": 0.0, "g": 0.0})
        a["n"], a["d"], a["g"] = a["n"] + 1, a["d"] + d, a["g"] + r["g"]
    return {k: (v["n"], v["d"] / v["n"], v["g"] / v["n"]) for k, v in sorted(agg.items())}


def propose(work, sel):
    """脚本化提案器：只看当前技能库与本轮入选证据，证据够多才提出（mock 的「大模型」），不记忆上一轮被拒的提案。返回（证据摘要, 提案列表）。"""
    props = []
    w_place = next(r for r in work if r["id"] == "K_place")
    cnt = {"K_place 暴露在成功收尾": sum(1 for r in sel if r["rule"] == "K_place" and r["label"] == 1),
           "K_place 暴露在 dirty 的无效动作": sum(1 for r in sel if r["rule"] == "K_place" and r["tag"] == "dirty" and r["label"] == -1),
           "K_take 暴露在 take 且无标签": sum(1 for r in sel if r["rule"] == "K_take" and r["label"] == 0 and r["action"] == "take"),
           "dirty 上无规则可用的无效动作": sum(1 for r in sel if not r["rule"] and r["tag"] == "dirty" and r["label"] == -1)}
    hold_ok = cnt["K_place 暴露在成功收尾"]
    take_ok = cnt["K_take 暴露在 take 且无标签"]
    dirty_bad = cnt["K_place 暴露在 dirty 的无效动作"]
    if hold_ok >= 2 and w_place["weight"] < OPTS["strength"]:
        props.append({"id": "q1", "op": "Rewrite", "rule": "K_place", "note": "把 K_place 的加分从 %g 加到 %g" % (w_place["weight"], OPTS["strength"]),
                      "families": FAMS, "apply": lambda b: [r.update(weight=OPTS["strength"]) for r in b if r["id"] == "K_place"]})
    if take_ok >= 2:
        props.append({"id": "q4", "op": "Rewrite", "rule": "K_take", "note": "把 K_take 的适用条件从 visible 扩到 unseen、visible，加分从 2 加到 %g" % OPTS["strength"],
                      "families": FAMS, "apply": lambda b: [r.update(tags={"unseen", "visible"}, weight=OPTS["strength"]) for r in b if r["id"] == "K_take"]})
    if dirty_bad >= 1:
        props.append({"id": "q2", "op": "Rewrite(适用条件)", "rule": "K_place", "note": "把 K_place 的适用条件收窄为 holding、clean",
                      "families": FAMS, "apply": lambda b: [r.update(tags={"holding", "clean"}) for r in b if r["id"] == "K_place"]})
    if cnt["dirty 上无规则可用的无效动作"] >= DIRTY_ADD:
        props.append({"id": "q3", "op": "Add", "rule": None, "note": "新增 K_wash：在 dirty 状态给 wash 加 2 分",
                      "families": ("clean",), "apply": lambda b: b.append({"id": "K_wash", "kind": "critical", "tags": {"dirty"}, "families": None, "prio": 1, "spec": 1, "action": "wash", "weight": 2.0, "active": True})})
    return cnt, props


def screen(theta, work, sel, q):
    """改写的概率粗筛：A(q) = 平均 |δ|（全部所选记录），S(q) = 标签×δ 的平均（有标签记录）。"""
    cur = next(r for r in work if r["id"] == q["rule"])
    trial = clone(work)
    q["apply"](trial)
    new = next(r for r in trial if r["id"] == q["rule"])
    ds, sds = [], []
    for r in sel:
        if r["rule"] != q["rule"]:
            continue
        key, tag = (r["fam"], r["idx"]), r["tag"]
        d = logp(theta, key, tag, new, r["action"]) - logp(theta, key, tag, cur, r["action"])
        ds.append(abs(d))
        if r["label"]:
            sds.append(r["label"] * d)
    a = sum(ds) / len(ds) if ds else 0.0
    s = sum(sds) / len(sds) if sds else None
    return a, s, (a > OPTS["eps"] and (s is None or s >= 0))


# ══════════════ M4 成对验证与两道闸 ══════════════
def paired(theta, cur, trial, fams):
    """同一任务、同一种子：带改动与不带改动各跑一局（都带技能），数转成 G 与转败 L。"""
    G, L = {f: 0 for f in fams}, {f: 0 for f in fams}
    for f in fams:
        for t in DEV_TASKS[f][:int(OPTS["pairs"])]:
            for s in EVAL_SEEDS:
                _, rc = rollout(theta, cur, t, s, True)
                _, rt = rollout(theta, trial, t, s, True)
                G[f], L[f] = G[f] + (rc < rt), L[f] + (rc > rt)
    return G, L


def gate(G, L):
    """净增严格大于零，且每个受影响的任务族都不退（破坏 D4：只看总净增）。"""
    net = {f: G[f] - L[f] for f in G}
    ok = sum(net.values()) > 0 and ("D4" in BREAK or all(v >= 0 for v in net.values()))
    return ok, net


def revise(theta, bank, evidence, boundary):
    """冻结 θ：选证据 → 规则影响 → 提案 → 粗筛 → 逐条闸 → 整库闸。"""
    sel, work = select_records(evidence), clone(bank)
    say(f"[boundary {boundary}] 训练记录 {len(evidence)} 条 → 入选 {len(sel)} 条（有标签 {sum(1 for r in sel if r['label'])}，"
        f"无标签 {sum(1 for r in sel if not r['label'])}）")
    for (rule, tag, kind), (n, d, g) in influence(theta, bank, sel).items():
        say(f"[boundary {boundary}] 规则 {rule} @ {tag}（{kind}）{n} 条：冻结重打分 d={d:+.3f}；训练时缓存 g={g:+.3f}")
    cnt, props = propose(work, sel)
    say(f"[boundary {boundary}] 证据摘要：" + "；".join(f"{k} {v} 条" for k, v in cnt.items()))
    for q in props:
        say(f"[boundary {boundary}] 提案 {q['id']} {q['op']}：{q['note']}")
        if q["op"] == "Rewrite":                                   # 文本或加分改动先过概率粗筛；适用条件改动与新增直接进环境验证
            a, s, ok = screen(theta, work, sel, q)
            say(f"[boundary {boundary}]   概率粗筛：A={a:.4f} S={s if s is None else round(s, 4)} → {'通过' if ok else '筛掉'}（下限 ε={OPTS['eps']:g}）")
            if not ok:
                continue
        trial = clone(work)
        q["apply"](trial)
        if "D3" in BREAK:                                   # 破坏 D3：两道环境闸都不跑，粗筛通过（或不需粗筛）即入库
            say(f"[boundary {boundary}]   未经环境验证直接入库")
            work = trial
            continue
        G, L = paired(theta, work, trial, q["families"])
        ok, net = gate(G, L)
        say(f"[boundary {boundary}]   成对验证（每族 {int(OPTS['pairs'])} 任务 × {len(EVAL_SEEDS)} 种子）：转成 {G} 转败 {L} 净增 {dict((f, v) for f, v in net.items())} → {'通过逐条闸' if ok else '拒绝'}")
        if ok:
            work = trial
    if "D3" in BREAK:
        return work
    G, L = paired(theta, bank, work, FAMS)
    ok, net = gate(G, L)
    say(f"[boundary {boundary}] 整库闸：候选库对原库 转成 {G} 转败 {L} 净增 {net} → {'整库入库' if ok else '整库退回原状'}")
    return work if ok else clone(bank)


# ══════════════ 评测与三种修订安排 ══════════════
def evaluate(theta, bank):
    """最终测试面板：每类 16 任务 × 3 种子；返回（无技能学生宏平均成功率，带技能宏平均成功率，逐族无技能成功率）。"""
    per = {u: {f: 100.0 * sum(rollout(theta, bank, t, s, u)[1] for t in TEST_TASKS[f] for s in EVAL_SEEDS) / (len(TEST_TASKS[f]) * len(EVAL_SEEDS)) for f in FAMS} for u in (False, True)}
    macro = lambda u: sum(per[u].values()) / len(FAMS)                 # noqa: E731
    return macro(False), macro(True), per[False]


def run(schedule):
    """schedule ∈ {static, once, cycle}：不改库 / 只在第 1 轮后改一次 / 每轮后都改（最后一轮除外）。"""
    theta, bank, hist = initial_theta(), initial_bank(), []
    for c in range(1, CYCLES + 1):
        evidence = train_cycle(theta, bank)
        s, t, per = evaluate(theta, bank)
        hist.append((s, t, per))
        say(f"[cycle {c} | {schedule}] 训练 {N_UPDATES} 次更新 → 测试面板：无技能学生 {s:.2f}%，带技能 {t:.2f}%（师生差 {t - s:.2f} 个百分点）")
        if c < CYCLES and (schedule == "cycle" or (schedule == "once" and c == 1)):
            bank = revise(theta, bank, evidence, c)
    return hist


def summary(hist):
    fam = hist[-1][2]
    return "无技能学生宏平均成功率 " + " → ".join(f"{s:.2f}%" for s, _, _ in hist) + f"（最终带技能 {hist[-1][1]:.2f}%；逐族 " + " ".join(f"{f} {v:.1f}%" for f, v in fam.items()) + "）"


def walk(task=0, seeds=TRAIN_SEEDS):
    """机制一的单步走查：一个决策上学生与老师的概率、差值、标签与本步更新。"""
    theta, bank = initial_theta(), initial_bank()
    group = [rollout(theta, bank, task, s, False) for s in seeds]
    mean = sum(R for _, R in group) / len(group)
    r = group[0][0][0]
    key, tag, rule = (r["fam"], r["idx"]), r["tag"], route(r["tag"], bank, r["fam"])
    acts, ps_s = probs(theta, key, tag, None)
    _, ps_t = probs(theta, key, tag, rule)
    say(f"[walk] 状态 {r['fam']}/{tag}，路由选中 {rule['id']}（给 {rule['action']} 加 {rule['weight']:g} 分）")
    say("[walk] 学生分数表 θ：" + " ".join(f"{a} {theta[key + (a,)]:.2f}" for a in acts))
    say("[walk] 学生概率：" + " ".join(f"{a} {p:.3f}" for a, p in zip(acts, ps_s)))
    say("[walk] 老师概率：" + " ".join(f"{a} {p:.3f}" for a, p in zip(acts, ps_t)))
    say("[walk] 差值 g（老师−学生的对数概率）：" + " ".join(f"{a} {math.log(q) - math.log(p):+.3f}" for a, p, q in zip(acts, ps_s, ps_t)))
    steps, R = group[0]
    r = steps[0]
    say(f"[walk] 任务 {task}、解码种子 {seeds[0]}：随机数 {u01(seeds[0], task, 0):.3f} → 学生选 {r['action']}，"
        f"{'无效' if r['label'] == -1 else '有效'}，标签 {r['label']}；本局{'成功' if R else '失败'}，{len(seeds)} 个种子的回报 {[x for _, x in group]}，环境优势 {R - mean:+.2f}")
    d = LR * ((R - mean) + ETA * max(-CG, min(CG, r["g"])))
    say(f"[walk] 本步更新：θ({r['action']}) {theta[key + (r['action'],)]:.2f} → {theta[key + (r['action'],)] + d:.3f}"
        f"（{LR} ×（{R - mean:+.2f} + {ETA} × {r['g']:+.3f}）= {d:+.3f}）")


def capture(schedule):
    """静默跑一遍并把日志行收进列表（供断言）。"""
    global QUIET
    lines, orig = [], say
    QUIET = False
    globals()["say"] = lambda *a: lines.append(" ".join(str(x) for x in a))
    try:
        hist = run(schedule)
    finally:
        globals()["say"] = orig
    return hist, lines


def selftest():
    """机制单测 + 场景断言：只读返回值与日志，任何一条不符即 AssertionError。"""
    global QUIET
    n = [0]

    def check(cond, msg):
        n[0] += 1
        assert cond, msg

    # —— 机制单测 ——
    theta, bank = initial_theta(), initial_bank()
    check(route("dirty", bank, "clean")["id"] == "K_place" and route("unseen", bank, "pick")["id"] == "G_search", "路由应先判适用")
    tie = clone(bank) + [{"id": "K_x", "kind": "critical", "tags": {"visible"}, "families": None, "prio": 1, "spec": 1, "action": "search", "weight": 1.0, "active": True}]
    check(route("visible", tie, "pick") is None, "关键事件文档并列第一必须弃权")
    hi = clone(bank) + [{"id": "G_x", "kind": "general", "tags": {"visible"}, "families": None, "prio": 9, "spec": 9, "action": "search", "weight": 9.0, "active": True}]
    check(route("visible", hi, "pick")["id"] == "K_take", "通用文档优先级再高也不能越过适用的关键事件文档")
    r = route("unseen", bank, "pick")
    check(logp(theta, ("pick", 0), "unseen", r, "search") > logp(theta, ("pick", 0), "unseen", None, "search"), "被规则加分的动作差值应为正")
    check(logp(theta, ("pick", 0), "unseen", r, "take") < logp(theta, ("pick", 0), "unseen", None, "take"), "未被加分的动作差值应为负")
    steps, R = rollout(theta, bank, 0, 1, False)
    check(steps[-1]["label"] == (1 if R else -1) and all(x["label"] == 0 for x in steps[:-1]), "只有成功收尾记 +1、无效记 −1、中间步不给标签")
    abstain = clone(bank)
    for x in abstain:
        x["tags"] = set()
    check(all(x["g"] == 0 and x["rule"] is None for x in rollout(theta, abstain, 0, 1, False)[0]), "路由弃权时差值应为 0")
    ev = [{"task": 0, "seed": 1, "fam": "pick", "idx": 0, "tag": "unseen", "action": "take", "rule": "G_search", "label": 0, "g": 0.1 * k + 0.01, "A": 0.0} for k in range(1, 11)]
    ev.append(dict(ev[0], label=-1, g=0.05))
    sel = select_records(ev)
    check(sorted(round(abs(x["g"]), 2) for x in sel if x["label"] == 0) == [0.91, 1.01] and sum(1 for x in sel if x["label"] == -1) == 1, "无标签记录只留分歧最大的后两成，有标签的全留")
    check(gate({"pick": 7, "clean": 0, "pick2": 0}, {"pick": 5, "clean": 0, "pick2": 0})[0], "净增 +2 应通过")
    check(not gate({"pick": 3, "clean": 0, "pick2": 0}, {"pick": 6, "clean": 0, "pick2": 0})[0], "净增 −3 应拒绝")
    check(not gate({"pick": 8, "clean": 0, "pick2": 6}, {"pick": 0, "clean": 5, "pick2": 0})[0], "总净增 +9 但 clean −5 应拒绝")
    check(not gate({"pick": 1, "clean": 0, "pick2": 0}, {"pick": 1, "clean": 0, "pick2": 0})[0], "净增 0 应拒绝（须严格大于零）")
    u = n[0]
    print(f"机制单测通过（{u} 条断言）：路由、差值符号、标签、证据筛选、闸门")
    # —— 场景：cycle 安排完整日志 + 断言 ——
    hist, lines = capture("cycle")
    print("\n".join(lines))
    print(f"[cycle] {summary(hist)}")
    if OPTS == {"eps": 1e-4, "strength": 5.0, "pairs": 16.0}:
        b = lambda k: [l for l in lines if f"boundary {k}" in l]       # noqa: E731
        check(any("净增 {'pick': 8, 'clean': -5, 'pick2': 6} → 拒绝" in l for l in b(1)), "q1：总净增为正但 clean 退，应被分族护栏拒绝")
        check(any("净增 {'pick': -31, 'clean': -5, 'pick2': -7} → 拒绝" in l for l in b(1)), "q4：环境净减，应被拒")
        check(any("净增 {'pick': 0, 'clean': 18, 'pick2': 0} → 通过逐条闸" in l for l in b(1)) and any("净增 {'pick': 0, 'clean': 18, 'pick2': 0} → 整库入库" in l for l in b(1)), "q2 应通过并整库入库")
        check(any("净增 {'pick': 1, 'clean': 0, 'pick2': 9} → 通过逐条闸" in l for l in b(2)) and any("净增 {'clean': 2} → 通过逐条闸" in l for l in b(2)), "第 2 次修订：q1 与 q3 应通过")
        QUIET = True
        final = {name: run(name)[-1][0] for name in ("static", "once", "cycle")}
        QUIET = False
        check(final["static"] < final["once"] < final["cycle"], f"三种安排应递增：{final}")
        print(f"[static] 终值 {final['static']:.2f}%　[once] 终值 {final['once']:.2f}%　[cycle] 终值 {final['cycle']:.2f}%")
        print(f"场景断言通过（{n[0] - u} 条）")
    print("SELFTEST PASSED ✔")


def count_words(path):
    import re
    t = re.sub(r"\A---\n.*?\n---\n", "", open(path, encoding="utf-8").read(), flags=re.S)
    t = re.sub(r"^```.*?^```", "", t, flags=re.S | re.M)

    def n(x):
        return len(re.findall(r"[一-鿿]", x)) + len(re.findall(r"[A-Za-z0-9][A-Za-z0-9_\-\.'’%/+:]*", re.sub(r"[一-鿿]", " ", x)))
    lite = re.sub(r"https?://\S+", "", re.sub(r"\]\([^)]*\)", "]", re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)))
    print(f"字数（全文件口径）{n(t)}；字数（去图片/链接/URL 口径）{n(lite)}")


def parse_opts(argv):
    for k in ("eps", "strength", "pairs"):
        if f"--{k}" in argv:
            OPTS[k] = float(argv[argv.index(f"--{k}") + 1])


def main(argv):
    global QUIET
    parse_opts(argv)
    if "--break" in argv:
        d = argv[argv.index("--break") + 1]
        if d not in ("D1", "D2", "D3", "D4", "D5"):
            sys.exit("用法: --break D1|D2|D3|D4|D5")
        QUIET = True
        normal = run("cycle")
        QUIET = False
        if d == "D5":
            QUIET = True
            broken, lines = run("static"), []
            QUIET = False
        else:
            BREAK.add(d)
            broken, lines = capture("cycle")
            BREAK.clear()
        print(f"BREAK {d}: 正常 {summary(normal)}")
        print(f"BREAK {d}: 破坏 {summary(broken)}")
        for l in [x for x in lines if "boundary 1" in x and ("→ 通过" in x or "→ 拒绝" in x or "→ 整库" in x or "直接入库" in x or "→ 筛掉" in x)]:
            print("  " + l)
    elif "--selftest" in argv:
        selftest()
    elif "--demo" in argv:
        for name in ("static", "once", "cycle"):
            print(f"[{name}] {summary(capture(name)[0])}")
    elif "--walk" in argv:
        walk()
    elif "--count" in argv:
        count_words(argv[argv.index("--count") + 1])
    else:
        QUIET = False
        print(f"参数 eps={OPTS['eps']:g} strength={OPTS['strength']:g} pairs={OPTS['pairs']:g}")
        run("cycle")


if __name__ == "__main__":
    main(sys.argv[1:])
