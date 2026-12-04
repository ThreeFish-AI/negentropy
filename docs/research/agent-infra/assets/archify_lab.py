#!/usr/bin/env python3
"""Archify 最小原型（clean-room，纯标准库，确定性）。

回答「机制是否自洽」，不回答「上游实现是否等价」：布局求解、SVG 渲染与真实浏览器一律换成确定性占位；
配方信号表与常量取自上游 v3.3.4（commit 0bca221）的公开文本，判定逻辑是教学简化，不复刻上游任何实测数字；
配方只收录英文信号。用法：python3 archify_lab.py --selftest | --break X1..X5 | --count 笔记.md
"""
import hashlib
import json
import math
import re
import sys
import unicodedata
from pathlib import Path

FLOOR_PX, LABEL_PX = 6.0, 8.0                                                                      # 投影字号下限 6px（desktop-readability.mjs:5）；关系标签 8px（authoring-defaults.md:27）
READER_W, READER_DIAGRAM_W = 960.0, 930.0                                                          # 阅读器最小宽 960、图区宽 = 960 − 30（desktop-readability.mjs:2-4）
WIDE_MAX_W, WIDE_RATIO, BODY_CHROME, DIAGRAM_CHROME, VIEWPORT = 1920.0, 1.55, 64.0, 30.0, 1440.0   # 宽阅读器预算与可读性视口（同文件 :1、:7-10）
UNIT_PX, MASK_PAD, BREATHE = 6.5, 13.0, 8.0                                                        # 标签占位宽 ≈ 6.5×单位+13，另加 8px 呼吸（authoring-contract.md:218-224）
CLEARANCE = 2.0                                                                                    # 连线穿过无关节点的判定净空（workflow/README.md:313-314）
MAX_REPAIRS, HARD_CAP = 2, 40                                                                      # 同一问题至多两轮聚焦修复（delivery-contract.md:32）；40 是防死循环保险
HIGH, MEDIUM = 14, 7                                                                               # 置信度分档（recipes/scenarios.mjs:492）
TYPES, VARIANTS = ("frontend", "backend", "database", "cloud", "security", "messagebus", "external"), ("default", "emphasis", "security", "dashed")
ID_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9_-]*$")
TOP_KEYS = {"schema_version", "diagram_type", "meta", "components", "boundaries", "connections", "cards"}
META_KEYS = {"title", "output", "viewBox", "quality_profile", "repository"}
NODE_KEYS = {"id", "type", "label", "sublabel", "pos", "size", "tag", "sources"}
EDGE_KEYS = {"id", "from", "to", "label", "variant", "fromSide", "toSide", "via", "labelDy"}

class Switch:  # 破坏性实验只翻一个开关，等价于上游改一个比较符 / 删一个分支
    strict_schema = True         # M1：未登记字段一律拒绝（additionalProperties: false）
    bounded_repair = True        # M2：同一问题两轮修不好就报告缺口
    pinned_evidence = True       # M3：证据只认钉定 commit 的已提交字节
    weighted_routing = True      # M4：信号按权重累加
    check_before_publish = True  # M5：产物检查通过后才替换目标文件

RECIPES = [  # (id, 图型, 英文信号表)，照抄 recipes/scenarios.mjs:9-389
    ("system-overview", "architecture", [("system overview", 12), ("architecture", 10), ("components", 6), ("services", 4), ("repository", 5), ("trust boundary", 8)]),
    ("deployment-ownership", "architecture", [("deployment topology", 14), ("region", 7), ("vpc", 9), ("cluster", 6), ("availability zone", 8), ("ownership", 7), ("cloud deployment", 12)]),
    ("agent-tool-call", "workflow", [("agent tool call", 16), ("tool call", 12), ("approval gate", 10), ("human in the loop", 9), ("mcp", 7), ("planner", 6), ("agent loop", 10)]),
    ("delivery-workflow", "workflow", [("ci/cd", 14), ("release workflow", 14), ("deployment pipeline", 11), ("pull request", 7), ("staging", 7), ("rollback", 8)]),
    ("incident-runbook", "workflow", [("incident response", 15), ("runbook", 12), ("outage", 9), ("triage", 8), ("mitigation", 8), ("escalation", 7)]),
    ("api-request", "sequence", [("api request", 14), ("request response", 12), ("call chain", 11), ("cache miss", 13), ("jwt", 8), ("who calls whom", 12)]),
    ("async-roundtrip", "sequence", [("async roundtrip", 14), ("webhook", 10), ("callback", 10), ("acknowledgement", 8), ("timeout", 7), ("retry message", 8), ("webhook", 10)]),   # webhook 在原文 :143 的中英两组信号里各出现一次，照抄
    ("data-lineage", "dataflow", [("data lineage", 15), ("etl", 12), ("warehouse", 9), ("pii", 11), ("governance", 9), ("analytics pipeline", 12)]),
    ("event-stream", "dataflow", [("event stream", 15), ("kafka topology", 14), ("topic", 8), ("consumer group", 11), ("dead letter", 10), ("dlq", 10)]),
    ("object-lifecycle", "lifecycle", [("state machine", 15), ("object lifecycle", 14), ("status transition", 11), ("terminal state", 9), ("retry state", 8)]),
    ("deployment-lifecycle", "lifecycle", [("deployment lifecycle", 15), ("release state", 10), ("promotion state", 9), ("approval status", 8), ("rollback state", 10)]),
    ("database-schema", "erd", [("entity relationship", 14), ("er diagram", 15), ("database schema", 13), ("table schema", 12), ("foreign key", 11), ("primary key", 9), ("cardinality", 9)]),
    ("payment-modules", "class", [("class diagram", 15), ("implements", 11), ("dependency", 9), ("type relationships", 12)]),
    ("platform-hierarchy", "tree", [("tree diagram", 15), ("hierarchy", 13), ("repository structure", 12), ("module breakdown", 12), ("capability breakdown", 12), ("containment", 9)]),
    ("incident-timeline", "timeline", [("timeline", 14), ("incident timeline", 16), ("release history", 13), ("postmortem", 12), ("when did", 9), ("chronology", 12)]),
    ("checkout-timings", "waterfall", [("waterfall", 14), ("latency breakdown", 15), ("timing", 12), ("duration", 12), ("where time went", 13)]),
    ("layout-repair", "architecture", [("layout repair", 20), ("repair order", 20), ("fix order", 20), ("viewport overflow", 20), ("overflow", 16), ("scrollheight", 16), ("scrollwidth", 16), ("overlap", 16), ("label overlap", 20), ("edge through node", 20), ("crossing", 8), ("via", 7), ("waypoint", 14)]),
]

def diag(code, subject, evidence, fix, severity="error"):
    return {"code": code, "subject": subject, "severity": severity, "evidence": evidence, "supportedFixes": [fix]}

def units(text):
    return sum(2 if ord(ch) > 0x2E7F else 1 for ch in text)

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

# ---------- M4 配方路由 ----------
def nrm(text):
    return re.sub(r"[\s_]+", " ", unicodedata.normalize("NFKC", text).lower()).strip()

def recommend(query):  # 同 recipes/scenarios.mjs:470-505：id 全等 100；否则信号子串命中累加
    text, ranked = nrm(query), []
    for index, recipe in enumerate(RECIPES):
        if text in (recipe[0], recipe[0].replace("-", " ")):
            score = 100
        else:
            score = (sum(w for s, w in recipe[2] if nrm(s) in text) if Switch.weighted_routing
                     else sum(1 for s, _ in recipe[2] if nrm(s) in text))
        ranked.append((score, index, recipe))
    ranked.sort(key=lambda item: (-item[0], item[1]))
    score, _, recipe = ranked[0] if ranked[0][0] > 0 else (0, 0, RECIPES[0])   # 零命中回落到第一条
    level = "high" if score >= HIGH else "medium" if score >= MEDIUM else "low"
    return {"recommendation": recipe[0], "type": recipe[1], "score": score, "confidence": level,
            "alternatives": [item[2][0] for item in ranked if item[2][0] != recipe[0] and item[0] > 0][:2]}

# ---------- M1 typed IR 校验 ----------
def validate_schema(doc):
    out = []

    def unknown(obj, allowed, path):   # additionalProperties: false（schemas/README.md:24-25）
        for key in obj:
            if key not in allowed and Switch.strict_schema:
                out.append(diag("schema/additionalProperties", f"{path}/{key}", {"keyword": "additionalProperties", "additionalProperty": key, "path": f"{path}/{key}"}, f'remove unsupported property "{key}"'))

    unknown(doc, TOP_KEYS, "")
    unknown(doc.get("meta", {}), META_KEYS, "/meta")
    for holder, keys in ((doc, ("schema_version", "diagram_type", "meta", "components", "connections")), (doc.get("meta", {}), ("title", "output"))):
        for key in keys:
            if key not in holder:
                out.append(diag("schema/required", f"/{key}", {"missing": key}, f"add {key}"))
    seen = set()
    for i, node in enumerate(doc.get("components", [])):
        unknown(node, NODE_KEYS, f"/components/{i}")
        if node.get("type") not in TYPES:
            out.append(diag("schema/enum", f"/components/{i}/type", {"type": node.get("type")}, "use a listed component type"))
        if not ID_RE.match(node.get("id", "")) or node.get("id") in seen:
            out.append(diag("schema/duplicate-or-invalid-id", f"/components/{i}/id", {"id": node.get("id")}, "use a unique id"))
        seen.add(node.get("id"))
    for i, edge in enumerate(doc.get("connections", [])):
        unknown(edge, EDGE_KEYS, f"/connections/{i}")
        for end in ("from", "to"):
            if edge.get(end) not in seen:
                out.append(diag("semantic/unknown-endpoint", f"/connections/{i}/{end}", {"id": edge.get(end)}, "point it at a declared component"))
        if edge.get("variant", "default") not in VARIANTS:
            out.append(diag("schema/enum", f"/connections/{i}/variant", {"variant": edge.get("variant")}, "use a listed variant"))
    return out

# ---------- M2 门禁流水线：几何 ----------
def box(node):
    x, y = node["pos"]
    w, h = node["size"]
    return (x, y, x + w, y + h)

def comp(doc, cid):
    return next(node for node in doc["components"] if node["id"] == cid)

def side_toward(a, b):  # 自动端点：行有重叠取水平迎面，否则取上下
    ba, bb = box(a), box(b)
    if min(ba[3], bb[3]) > max(ba[1], bb[1]) and ba[0] != bb[0]:
        return "right" if bb[0] + bb[2] > ba[0] + ba[2] else "left"
    return "bottom" if bb[1] + bb[3] > ba[1] + ba[3] else "top"

def anchor(node, side):
    x0, y0, x1, y1 = box(node)
    return {"left": (x0, (y0 + y1) / 2), "right": (x1, (y0 + y1) / 2), "top": ((x0 + x1) / 2, y0), "bottom": ((x0 + x1) / 2, y1)}[side]

def route(doc, edge):
    src, dst = comp(doc, edge["from"]), comp(doc, edge["to"])
    fs, ts = edge.get("fromSide") or side_toward(src, dst), edge.get("toSide") or side_toward(dst, src)
    return [anchor(src, fs), *map(tuple, edge.get("via", [])), anchor(dst, ts)], fs, ts

def hits_box(p, q, b):  # 线段是否穿过收缩 CLEARANCE 后的矩形开集（Liang-Barsky）
    x0, y0, x1, y1 = b[0] + CLEARANCE, b[1] + CLEARANCE, b[2] - CLEARANCE, b[3] - CLEARANCE
    if x0 >= x1 or y0 >= y1:
        return False
    t0, t1 = 0.0, 1.0
    for delta, start, lo, hi in ((q[0] - p[0], p[0], x0, x1), (q[1] - p[1], p[1], y0, y1)):
        if delta == 0:
            if start <= lo or start >= hi:
                return False
        else:
            ta, tb = sorted(((lo - start) / delta, (hi - start) / delta))
            t0, t1 = max(t0, ta), min(t1, tb)
            if t0 >= t1:
                return False
    return True

def validate_geometry(doc, profile="showcase"):
    out, nodes = [], doc.get("components", [])
    width, height = doc.get("meta", {}).get("viewBox", [0, 0])
    for i, a in enumerate(nodes):
        ba = box(a)
        if width and (ba[0] < 0 or ba[1] < 0 or ba[2] > width or ba[3] > height):
            move = {"move": a["id"], "dx": 0 - ba[0] if ba[0] < 0 else width - ba[2] if ba[2] > width else 0,
                    "dy": 0 - ba[1] if ba[1] < 0 else height - ba[3] if ba[3] > height else 0}
            out.append(diag("layout/node-out-of-canvas", a["id"], move, f"move {a['id']} back inside the {width}x{height} canvas"))
    for edge in doc.get("connections", []):
        pts, fs, ts = route(doc, edge)
        name = f"connection {edge.get('id', edge['from'])}"
        others = [node for node in nodes if node["id"] not in (edge["from"], edge["to"])]
        for p, q in zip(pts, pts[1:]):
            blocker = next((node["id"] for node in others if hits_box(p, q, box(node))), None)
            if blocker:   # 穿过无关节点：与质量档位无关的硬失败（authoring-contract.md:163）
                out.append(diag("clean-flow/edge-through-node", name, {"move": blocker, "dy": 120}, f"move {blocker} off the corridor"))
                break
        if edge.get("label") and not edge.get("via") and fs in ("left", "right") and ts in ("left", "right") and fs != ts:
            left, right = sorted((comp(doc, edge["from"]), comp(doc, edge["to"])), key=box)
            gap, need = box(right)[0] - box(left)[2], UNIT_PX * units(edge["label"]) + MASK_PAD + BREATHE
            if gap <= need:
                out.append(diag("composition/label-gap", name, {"move": right["id"], "dx": math.ceil(need - gap + 1), "clearGapPx": gap, "requiredGapPx": need},
                                f"widen the clear gap to {need}px or move {right['id']} right"))
    px, budget = projected(width, height)   # 静态可读性投影：showcase 记 error，standard 只记 warning（check-render-output.mjs:493）
    if px < FLOOR_PX:
        out.append(diag("composition/desktop-readability", "1440x900", {"projectedFontPx": round(px, 2), "minimumProjectedFontPx": FLOOR_PX, "canvasWidth": width, "budget": budget},
                        f"compact the layout to {budget:.0f}px wide", "error" if profile == "showcase" else "warning"))
    return out

# ---------- M3 仓库证据钉定 ----------
def verify_evidence(doc, repo, repo_root):
    out, meta = [], doc.get("meta", {})
    cited = [node for node in doc.get("components", []) if node.get("sources")]
    if not cited and "repository" not in meta:
        return out, "not-declared"   # 普通图不带证据
    if not repo_root:
        return [diag("repository-evidence/root-required", "finalize", {}, "pass --repo-root")], "not-declared"
    pinned = meta.get("repository") or {}
    if not pinned.get("revision"):
        return [diag("repository-evidence/not-declared", "meta.repository", {}, "pin url and 40-character revision")], "not-declared"
    if pinned.get("url") != repo["origin"]:
        out.append(diag("repository-evidence/origin-mismatch", "meta.repository.url", {"expected": repo["origin"]}, "use the credential-free origin"))
    tree = repo["commits"].get(pinned["revision"])
    if tree is None:
        return out + [diag("repository-evidence/revision-unavailable", "meta.repository.revision", {"revision": pinned["revision"]}, "pin a commit the local clone has")], "not-declared"
    if not Switch.pinned_evidence:
        tree = repo["worktree"]   # 破坏性实验：改读工作树
    for node in cited:
        for src in node["sources"]:
            lines = tree.get(src["path"])
            if lines is None:
                out.append(diag("repository-evidence/file-missing", f"{node['id']} sources", {"path": src["path"]}, "cite a path present at the pinned commit"))
            elif not 1 <= src["line"] <= src.get("end_line", src["line"]) <= lines:
                out.append(diag("repository-evidence/line-out-of-range", f"{node['id']} sources", {"path": src["path"], "line": src["line"],
                                "endLine": src.get("end_line", src["line"]), "linesAtRevision": lines}, f"narrow end_line to {lines}"))
    return out, {"revision": pinned["revision"][:7], "count": sum(len(node["sources"]) for node in cited)}

# ---------- M5 交付与来源回执 ----------
def render(doc):  # 确定性占位渲染：typed IR 摊平成一段类 SVG 文本
    body = "".join(f'<g id="{n["id"]}"><rect w="{n["size"][0]}" h="{n["size"][1]}"/><text>{n.get("label", "")}</text></g>' for n in doc["components"])
    return "<svg>" + body + "".join(f'<path id="{e["from"]}~{e["to"]}" variant="{e.get("variant", "default")}"/>' for e in doc["connections"]) + "</svg>"

def artifact_checks(doc, artifact):  # 占位产物检查；上游实测是九项（docs/gallery/manifest.json）
    return {"single_svg": artifact.startswith("<svg>") and artifact.count("<svg>") == 1,
            "finite_svg": all(math.isfinite(v) for node in doc["components"] for v in node["pos"] + node["size"]),
            "label_fit": all(units(n.get("label", "")) * UNIT_PX + 8 <= n["size"][0] for n in doc["components"])}

def deliver(doc, fs, out="checkout.html", crash=False):
    stem, raw = out[:-5], (json.dumps(doc, indent=2, ensure_ascii=False) + "\n").encode()
    fs[stem + ".delivery-pending.json"] = b'{"status":"in-progress"}'   # 恢复日志先于渲染落盘
    try:
        artifact = render(doc)
        if not Switch.check_before_publish:
            fs[out] = artifact.encode()
        failed = [name for name, ok in artifact_checks(doc, artifact).items() if not ok]
        if failed:
            fs[stem + ".delivery.json"] = json.dumps({"schemaVersion": 1, "status": "failed"}).encode()
            return False, [diag(f"artifact/{name.replace('_', '-')}", out, {}, "repair the candidate") for name in failed]
        if Switch.check_before_publish:
            fs[out] = artifact.encode()   # 产物检查全过才替换目标
        fs[stem + ".delivery.json"] = json.dumps({"schemaVersion": 1, "status": "current", "command": "deliver", "output": out,
                                                  "specificationSha256": sha(raw), "specificationBytes": len(raw),
                                                  "artifactSha256": sha(artifact.encode()), "artifactBytes": len(artifact.encode())}).encode()
        return True, []
    finally:
        if not crash:   # crash=True 模拟进程在换入后、日志收尾前被杀
            fs.pop(stem + ".delivery-pending.json", None)

def check(fs, out="checkout.html"):  # strict check --require-provenance
    stem = out[:-5]
    if stem + ".delivery-pending.json" in fs:   # 恢复日志在场：一律 fail closed（archify.mjs:1943）
        return False, [diag("delivery/provenance-failed", out, {}, "recover the interrupted delivery first")]
    sidecar = fs.get(stem + ".delivery.json")
    if sidecar is None or json.loads(sidecar).get("status") != "current":
        return False, [diag("delivery/provenance-required", out, {}, "run deliver")]
    if json.loads(sidecar)["artifactSha256"] != sha(fs.get(out, b"")):
        return False, [diag("delivery/provenance-mismatch", out, {}, "artifact bytes changed since delivery")]
    return True, []

def projected(width, height):  # desktop-readability.mjs:12-17、:38-83：常规按图区 930 投影；宽高比 ≥ 1.55 走宽阅读器预算
    if width / height >= WIDE_RATIO:
        reader = min(max(READER_W, width * FLOOR_PX / LABEL_PX + DIAGRAM_CHROME), WIDE_MAX_W, VIEWPORT - BODY_CHROME)
        return LABEL_PX * min(1.0, (reader - DIAGRAM_CHROME) / width), (min(WIDE_MAX_W, VIEWPORT - BODY_CHROME) - DIAGRAM_CHROME) / (FLOOR_PX / LABEL_PX)
    return LABEL_PX * min(1.0, READER_DIAGRAM_W / width), READER_DIAGRAM_W * LABEL_PX / FLOOR_PX


def browser_check(doc):  # 占位：只复刻可读性的实测投影（硬下限与档位无关）；上游另在四个视口量容纳、主题与 Viewer 碰撞
    width, height = doc["meta"].get("viewBox", [READER_DIAGRAM_W, READER_DIAGRAM_W])
    px, budget = projected(width, height)
    if px < FLOOR_PX:
        return [diag("viewer/projected-text-readability", "1440x900", {"projectedFontPx": round(px, 2), "minimumProjectedFontPx": FLOOR_PX, "canvasWidth": width, "budget": budget}, f"compact the layout to {budget:.0f}px wide")]
    return []


# ---------- M2 门禁流水线：finalize 与修复循环 ----------
def finalize(doc, fs, out="checkout.html", profile="showcase", repo=None, repo_root=None, crash=False):
    """四道门依次跑，首个不通过即停并保留该门诊断；回执里 ok 与 stoppedAt 总在。"""
    gates, diagnostics, status = [], [], {}

    def done():
        stopped = next((g["name"] for g in gates if g["status"] == "fail"), None)
        return {**receipt, "ok": stopped is None, "stoppedAt": stopped, **({"artifactSha256": sha(fs[out])} if out in fs else {}), **status}

    def gate(name, ok, found):
        gates.append({"name": name, "status": "pass" if ok else "fail"})
        diagnostics.extend(found)
        return ok

    receipt = {"gates": gates, "diagnostics": diagnostics, "visualReview": "not-requested"}
    schema = validate_schema(doc)
    geometry = validate_geometry(doc, profile) if not schema else []   # schema 没过不派生几何诊断
    evidence, status["repositoryReferences"] = verify_evidence(doc, repo, repo_root) if not schema else ([], "not-declared")
    found = schema + geometry + evidence
    blocking = [d for d in found if d["severity"] == "error" or profile == "showcase"]   # showcase 下 warning 也阻断（finalize.mjs:183-193）
    if not gate("validate", not blocking, found):
        return done()
    ok, found = deliver(doc, fs, out, crash)
    if not gate("deliver", ok, found):
        return done()
    ok, found = check(fs, out)
    if not gate("check", ok, found):
        return done()
    found = browser_check(doc)   # 到此才起「浏览器」
    gate("browser-check", not found, found)
    return done()

def apply_fix(doc, d):  # 脚本化 Agent 只照 supportedFixes 改一处
    ev = d["evidence"]
    if d["code"] == "schema/additionalProperties":
        parent, key = ev["path"].rsplit("/", 1)
        holder = doc["components" if parent.startswith("/components") else "connections"][int(parent.rsplit("/", 1)[1])] if parent.count("/") == 2 else doc
        holder.pop(key, None)
    elif "move" in ev:
        node = comp(doc, ev["move"])
        node["pos"] = [node["pos"][0] + ev.get("dx", 0), node["pos"][1] + ev.get("dy", 0)]
    elif d["code"] == "repository-evidence/line-out-of-range":
        for src in comp(doc, d["subject"].split(" ")[0])["sources"]:
            src["end_line"] = min(src["end_line"], ev["linesAtRevision"])
    elif d["code"] == "viewer/projected-text-readability":
        for node in doc["components"]:
            node["pos"][0] = round(node["pos"][0] * ev["budget"] / ev["canvasWidth"])
        doc["meta"]["viewBox"][0] = ev["budget"]

def repair_loop(doc, fs, **kw):
    """脚本化 Agent：每轮 finalize，不过就按第一条诊断的 supportedFixes 改一处；同一 (code, subject) 经 MAX_REPAIRS 轮仍在就报告缺口（delivery-contract.md:32）。"""
    spent, log, rcpt = {}, [], None
    for rnd in range(1, HARD_CAP + 1):
        rcpt = finalize(doc, fs, **kw)
        if rcpt["ok"]:
            return rcpt, rnd, log
        d = rcpt["diagnostics"][0]
        key = (d["code"], d["subject"])
        if Switch.bounded_repair and spent.get(key, 0) >= MAX_REPAIRS:
            log.append(f"round {rnd}: {d['code']} 经 {MAX_REPAIRS} 轮聚焦修复仍在 → 报告缺口停止（累计修改 {sum(spent.values())} 次）")
            return rcpt, rnd, log
        spent[key] = spent.get(key, 0) + 1
        apply_fix(doc, d)
        log.append(f"round {rnd}: {d['code']} → {d['supportedFixes'][0]}")
    log.append(f"{HARD_CAP} 轮仍未收敛")
    return rcpt, HARD_CAP, log

# ---------- 样本与自测 ----------
REPO = {"origin": "https://github.com/example/checkout",
        "commits": {"a" * 40: {"src/api.py": 120, "src/cache.py": 80}},
        "worktree": {"src/api.py": 120, "src/cache.py": 95}}   # 工作树比钉定 commit 多 15 行未提交内容

def base_doc():
    return {"schema_version": 1, "diagram_type": "architecture",
            "meta": {"title": "Checkout", "output": "checkout.html", "quality_profile": "showcase", "viewBox": [1240, 900]},
            "components": [
                {"id": "users", "type": "external", "label": "Users", "pos": [40, 300], "size": [120, 60]},
                {"id": "api", "type": "backend", "label": "API Server", "sublabel": "FastAPI :8000", "pos": [300, 300], "size": [130, 60]},
                {"id": "cache", "type": "database", "label": "Redis", "pos": [560, 300], "size": [130, 60]},
                {"id": "db", "type": "database", "label": "PostgreSQL", "pos": [820, 300], "size": [130, 60]}],
            "connections": [
                {"id": "users-to-api", "from": "users", "to": "api", "label": "HTTPS"},
                {"id": "api-to-cache", "from": "api", "to": "cache", "label": "read-through"},
                {"id": "cache-to-db", "from": "cache", "to": "db", "label": "SQL", "variant": "dashed"}],
            "cards": []}

def with_evidence(doc, line, end):
    doc["meta"]["repository"] = {"url": REPO["origin"], "revision": "a" * 40}
    doc["components"][1]["sources"] = [{"path": "src/api.py", "line": 10, "end_line": 20}, {"path": "src/cache.py", "line": line, "end_line": end}]
    return doc

def with_typo(doc):
    doc["connections"][0]["varient"] = "security"   # 把 variant 拼错：本意是给这条连线标安全语义
    return doc

def with_blocker(doc):
    doc["components"].append({"id": "worker", "type": "backend", "label": "Worker", "pos": [700, 310], "size": [60, 40]})
    return doc

def too_wide(doc):
    doc["meta"]["viewBox"] = [2000, 1000]
    doc["components"][-1]["pos"] = [1800, 300]
    return doc

def unfittable(doc):  # 标签挤不进画布右侧剩余空间：移右即越界、移回即不够宽
    doc["meta"]["viewBox"] = [1240, 720]
    doc["components"] = [{"id": "ledger", "type": "database", "label": "Ledger", "pos": [950, 100], "size": [120, 60]},
                         {"id": "provider", "type": "external", "label": "Provider", "pos": [1080, 100], "size": [130, 60]}]
    doc["connections"] = [{"id": "ledger-to-provider", "from": "ledger", "to": "provider", "label": "synchronise with payment provider ledger"}]
    return doc

def stop_code(doc, **kw):
    rcpt = finalize(doc, {}, **kw)   # 取最后一条诊断：standard 档下 validate 的 warning 会排在浏览器门的诊断之前
    return rcpt["stoppedAt"] or "-", rcpt["diagnostics"][-1]["code"] if rcpt["diagnostics"] else "-"

def run_all():
    """三类样本：正常 / 陷阱 / 边缘；分数 = 三类成功率均值。"""
    rows, fs = [], {}
    rcpt = finalize(base_doc(), {})
    rows.append(("normal", "N1 干净候选四门全过", rcpt["ok"] and len(rcpt["gates"]) == 4, [g["name"] + ":" + g["status"] for g in rcpt["gates"]]))
    for tag, query, want in (("N2 场景推荐", "Show an API request with Redis cache miss", "api-request"),   # README.md:378 的官方示例
                             ("N4 加权路由压过命中条数", "agent tool call in each region and cluster", "agent-tool-call")):
        rec = recommend(query)
        rows.append(("normal", tag, rec["recommendation"] == want, f"{rec['recommendation']}({rec['type']}, {rec['score']} 分, {rec['confidence']})"))
    deliver(base_doc(), fs)
    rows.append(("normal", "N3 交付后来源回执 current", check(fs)[0] and json.loads(fs["checkout.delivery.json"])["status"] == "current", "current"))
    for tag, doc, kw, code in (
            ("T1 拼错字段", with_typo(base_doc()), {}, "schema/additionalProperties"),
            ("T2 连线穿过无关节点", with_blocker(base_doc()), {}, "clean-flow/edge-through-node"),
            ("T3 证据行号越界", with_evidence(base_doc(), 70, 95), {"repo": REPO, "repo_root": True}, "repository-evidence/line-out-of-range"),
            ("E1 工作树多出的 15 行", with_evidence(base_doc(), 90, 95), {"repo": REPO, "repo_root": True}, "repository-evidence/line-out-of-range"),
            ("E3 画布过宽（showcase）", too_wide(base_doc()), {}, "composition/desktop-readability"),
            ("E5 画布过宽（standard）", too_wide(base_doc()), {"profile": "standard"}, "viewer/projected-text-readability")):
        gate, found = stop_code(doc, **kw)
        want = "browser-check" if "standard" in tag else "validate"   # standard 档只把可读性记成 warning，放到浏览器门才被硬下限拦下
        rows.append(("edge" if tag[0] == "E" else "trap", f"{tag}被拦下", gate == want and found == code, f"{gate}/{found}"))
    good, doc = fs["checkout.html"], base_doc()
    doc["components"][-1]["size"] = [40, 60]   # 标签放不进节点：过了校验门，倒在产物检查
    rcpt = finalize(doc, fs)
    rows.append(("trap", "T4 产物检查不过时上一版好文件原样不动", rcpt["stoppedAt"] == "deliver" and fs["checkout.html"] == good, f"{rcpt['stoppedAt']}/{rcpt['diagnostics'][0]['code']}"))
    deliver(base_doc(), fs, crash=True)
    ok, found = check(fs)
    rows.append(("edge", "E2 恢复日志在场时 check 拒绝背书", not ok and found[0]["code"] == "delivery/provenance-failed", found[0]["code"]))
    rcpt, rounds, log = repair_loop(unfittable(base_doc()), {})
    rows.append(("edge", "E4 标签挤不下时两轮后报告缺口", not rcpt["ok"] and rounds == MAX_REPAIRS * 2 + 1 and "报告缺口" in log[-1], f"{rounds} 轮"))
    return rows

def scores(rows, verbose=False):
    score = {}
    for cls in ("normal", "trap", "edge"):
        mine = [row for row in rows if row[0] == cls]
        score[cls] = sum(1 for row in mine if row[2]) / len(mine)
        if verbose:
            print("\n".join(f"[{'PASS' if row[2] else 'FAIL'}] {row[1]}: {row[3]}" for row in mine))
    if verbose:
        print(f"SCORE normal {score['normal']:.2f} / trap {score['trap']:.2f} / edge {score['edge']:.2f} = {sum(score.values()) / 3:.2f}")
    return score

def headline(tag):  # 每项实验取一句正常与破坏后可比的读数
    doc, fs = base_doc(), {}
    if tag == "X1":
        rcpt = finalize(with_typo(doc), fs)
        found = re.search(rb'users~api" variant="([a-z]+)"', fs.get("checkout.html", b""))
        return f"停在 {rcpt['stoppedAt'] or '四门全过'}；诊断 {len(rcpt['diagnostics'])} 条；产物里该连线 variant={found.group(1).decode() if found else '-'}"
    if tag == "X2":
        _, rounds, log = repair_loop(unfittable(doc), fs)
        return f"{rounds} 轮结束：{log[-1]}"
    if tag == "X3":
        rcpt = finalize(with_evidence(doc, 90, 95), {}, repo=REPO, repo_root=True)
        return f"停在 {rcpt['stoppedAt'] or '四门全过'}；诊断 {[d['code'] for d in rcpt['diagnostics']] or '无'}"
    if tag == "X4":
        return "；".join(f"「{q}」→ {r['recommendation']}({r['type']}, {r['score']} 分, {r['confidence']})" for q, r in ((q, recommend(q)) for q in ("agent tool call in each region and cluster", "architecture of the data lineage pipeline")))
    deliver(base_doc(), fs)
    before = sha(fs["checkout.html"])
    doc["components"][-1]["size"] = [40, 60]   # 标签放不进节点：过了校验门，倒在产物检查
    finalize(doc, fs)
    return f"目标文件{'未变' if sha(fs['checkout.html']) == before else '被坏产物覆盖'}；sidecar={json.loads(fs['checkout.delivery.json'])['status']}"

BREAKS = {"X1": "strict_schema", "X2": "bounded_repair", "X3": "pinned_evidence", "X4": "weighted_routing", "X5": "check_before_publish"}
LESSONS = {"X1": "typed IR 的价值在拒绝：没登记的字段静默丢弃，等于语义悄悄丢了还全门通过",
           "X2": "修复必须有界：移右越界、移回不够宽，不打上限就一直打转",
           "X3": "证据只认已提交字节，否则没提交的改动会冒充钉定 commit 的证据",
           "X4": "权重区分得出信号的主次，只数命中条数会把图型判错", "X5": "先检查后替换，才守得住上一版好文件"}


def run_break(tag):  # 破坏性实验：只翻一个开关，真跑，记录退化
    normal, good = headline(tag), scores(run_all())
    setattr(Switch, BREAKS[tag], False)
    broken, bad = headline(tag), scores(run_all())
    setattr(Switch, BREAKS[tag], True)
    print(f"[BREAK {tag}] 只翻开关键 {BREAKS[tag]}（改成 False）\n  正常：{normal}\n  破坏后：{broken}")
    print(f"  得分 {sum(good.values()) / 3:.2f} → {sum(bad.values()) / 3:.2f}\n  教训：{LESSONS[tag]}")


def count_words(path):  # 字数门：剥 frontmatter 与代码围栏，中文字数 + 英文单词
    text = re.sub(r"\A---\n.*?\n---\n", "", open(path, encoding="utf-8").read(), flags=re.S)
    text = re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)
    n = lambda x: len(re.findall(r"[\u4e00-\u9fff]", x)) + len(re.findall(r"[A-Za-z0-9][A-Za-z0-9_\-\.'’%/+:]*", re.sub(r"[\u4e00-\u9fff]", " ", x)))
    lite = re.sub(r"https?://\S+", "", re.sub(r"\]\([^)]*\)", "]", re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)))
    print(f"字数（全文件口径）{n(text)}；字数（去图片/链接/URL 口径）{n(lite)}")


def main(argv):
    if "--break" in argv:
        tag = argv[argv.index("--break") + 1]
        tag in BREAKS or sys.exit("用法: --break X1|X2|X3|X4|X5")
        return run_break(tag)
    if "--count" in argv:
        return count_words(argv[argv.index("--count") + 1])
    if "--selftest" in argv:
        score = scores(run_all(), verbose=True)
        rcpt, rounds, log = repair_loop(with_blocker(with_typo(with_evidence(base_doc(), 70, 95))), {}, repo=REPO, repo_root=True)
        print("\n=== 多缺陷候选的修复循环（脚本化 Agent，每轮只改一处）===\n" + "\n".join(log))
        print(f"结果：{'通过' if rcpt['ok'] else '未通过'}，{rounds} 轮收敛，证据 {rcpt.get('repositoryReferences')}")
        for tag in BREAKS:
            run_break(tag)
        out = {"score": score, "repairRounds": rounds, "finalReceipt": rcpt}
        target = Path(__file__).parent / ".lab_out"
        target.mkdir(exist_ok=True)
        (target / "archify_lab_out.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
        if sum(score.values()) == 3.0 and rcpt["ok"]:
            print("SELFTEST PASSED ✔")
            return
        sys.exit("SELFTEST FAILED")


if __name__ == "__main__":
    main(sys.argv[1:])
