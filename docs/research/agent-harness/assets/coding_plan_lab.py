#!/usr/bin/env python3
"""Coding 订阅对比推导原型（260）。

纯标准库、确定性（无随机、无时间依赖）。所有输入为 2026-12-03 官方活页实抓数字，
来源逐条见 docs/research/agent-harness/260-coding-plan-subscriptions.md 的参考文献。

用法：
    python3 coding_plan_lab.py --selftest        # 断言年费总计与官方参考表复现
    python3 coding_plan_lab.py --count <doc.md>  # 字数门（5000 内，含/去链接两个口径）
    python3 coding_plan_lab.py --table           # 打印推导结果 JSON
"""

from __future__ import annotations

import json
import re
import sys

# ---- 汇率（open.er-api.com，2026-12-03）----
FX = {"USD_CNY": 6.674984, "USD_HKD": 7.836662, "USD_SGD": 1.294219}
WEEKS_PER_MONTH = 52 / 12

# ---- 价格（元/月；月付, 季付折合月, 年付折合月）[1][2][3]----
GLM_V2_CN = {"Lite": (49.0, 44.1, 39.2), "Pro": (149.0, 134.1, 119.2), "Max": (469.0, 422.1, 375.2)}
GLM_V2_MIG_YEAR = {"Lite": 34.3, "Pro": 104.3, "Max": 328.3}  # V1 持有者迁移专享年付（登录态）[2]
GLM_V3_CN = {"Lite": (118.0, 94.4, 82.6), "Pro": (538.0, 430.4, 376.6), "Max": (1078.0, 862.4, 754.6)}
GLM_V3_INTL_USD = {"Lite": (18.0, 14.4, 12.6), "Pro": (80.0, 64.0, 56.0), "Max": (168.0, 134.4, 117.6)}

# ---- 额度 [1][2]----
V2_PROMPTS = {"Lite": (80, 400), "Pro": (400, 2000), "Max": (1600, 8000)}          # (每5h, 每周)
V3_CREDITS = {"Lite": (2000, 10000), "Pro": (12000, 60000), "Max": (28000, 140000)}  # (每5h, 每周)
# v3 抵扣系数（输入, 缓存命中, 输出）[1]
MULT = {"GLM-5.4": (4.6, 1.1, 16.0), "GLM-5.3": (6.9, 1.7, 24.0), "GLM-5.3-Flash": (1.15, 0.28, 4.0)}
# API 标价（元/百万 tokens：输入, 缓存命中, 输出）[1]
API_CN = {"GLM-5.4": (8.0, 2.0, 28.0), "GLM-5.3": (8.0, 2.0, 28.0), "GLM-5.3-Flash": (0.8, 0.23, 2.8)}
# 官方《可用额度参考》Max 每周百万 tokens（缓存命中率 → 全高峰低值）[1]
OFFICIAL_MAX_WEEKLY_M = {
    ("GLM-5.4", 0.95): 1014, ("GLM-5.4", 0.96): 1041, ("GLM-5.4", 0.98): 1097,
    ("GLM-5.3", 0.95): 676, ("GLM-5.3", 0.96): 694, ("GLM-5.3", 0.98): 731,
    ("GLM-5.3-Flash", 0.95): 4094, ("GLM-5.3-Flash", 0.96): 4202, ("GLM-5.3-Flash", 0.98): 4434,
}
# 复现用的固定输出占比（由官方表反解拟合，见 selftest C2）
FIT_OUTPUT_SHARE = {"GLM-5.4": 0.0071, "GLM-5.3": 0.0050, "GLM-5.3-Flash": 0.0050}


def annual(p: tuple[float, float, float]) -> float:
    """年费 = 年付折合月价 × 12。"""
    return round(p[2] * 12, 2)


def mix_per_m(model: str, cache_hit: float, out_share: float) -> tuple[float, float]:
    """给定缓存命中率与输出占比，返回（积分系数/百万 token, API 元/百万 token）。"""
    a, b, c = MULT[model]
    ai, bi, ci = API_CN[model]
    inp, out = 1.0 - out_share, out_share
    return inp * ((1 - cache_hit) * a + cache_hit * b) + out * c, \
        inp * ((1 - cache_hit) * ai + cache_hit * bi) + out * ci


def weekly_tokens_m(model: str, weekly_credits: int, cache_hit: float, out_share: float, offpeak_frac: float) -> float:
    """v3：周积分 → 每周百万 tokens；offpeak_frac 份额按 0.5× 结算。

    积分 = tokens × 加权系数 / 10000，故每百万 tokens 消耗积分 = 加权系数 × 100。
    """
    mult_m, _ = mix_per_m(model, cache_hit, out_share)
    credits_per_m = mult_m * 100  # 加权系数(无量纲) → 每百万 token 的积分
    eff = credits_per_m * ((1 - offpeak_frac) + offpeak_frac * 0.5)
    return weekly_credits / eff


def api_equivalent_cny_monthly(model: str, weekly_credits: int, cache_hit: float, out_share: float, offpeak_frac: float) -> float:
    tokens_m = weekly_tokens_m(model, weekly_credits, cache_hit, out_share, offpeak_frac)
    _, api_m = mix_per_m(model, cache_hit, out_share)
    return tokens_m * api_m * WEEKS_PER_MONTH


def selftest() -> None:
    # C1 年费总计
    assert annual(GLM_V2_CN["Max"]) == 4502.4, annual(GLM_V2_CN["Max"])
    assert annual(GLM_V3_CN["Max"]) == 9055.2
    assert annual(GLM_V2_CN["Lite"]) == 470.4 and annual(GLM_V2_CN["Pro"]) == 1430.4
    assert round(GLM_V2_MIG_YEAR["Max"] * 12, 2) == 3939.6
    assert annual(GLM_V3_INTL_USD["Max"]) == 1411.2
    assert round(annual(GLM_V3_CN["Max"]) / annual(GLM_V2_CN["Max"]), 2) == 2.01
    # C2 官方《可用额度参考》9 格复现（全高峰口径，Max 周积分 140,000）
    errs = []
    for (model, hit), official in OFFICIAL_MAX_WEEKLY_M.items():
        pred = weekly_tokens_m(model, V3_CREDITS["Max"][1], hit, FIT_OUTPUT_SHARE[model], 0.0)
        rel = abs(pred - official) / official
        errs.append(rel)
        assert rel <= 0.01, (model, hit, pred, official, rel)
    # C3 积分 tariff 相对 API 标价的倍率区间（GLM-5.4 ≈ 0.55–0.575）
    a, b, c = MULT["GLM-5.4"]
    ai, bi, ci = API_CN["GLM-5.4"]
    assert 0.55 <= a / ai <= 0.575 and 0.55 <= b / bi <= 0.575 and abs(c / ci - 0.571) < 0.01
    # C4 杠杆区间（v3 Max，缓存 95%、输出 4.76%）
    lev_peak = api_equivalent_cny_monthly("GLM-5.4", 140000, 0.95, 1 / 21, 0.0) / 1078.0
    lev_off = api_equivalent_cny_monthly("GLM-5.4", 140000, 0.95, 1 / 21, 0.7) / 1078.0
    assert 9.5 <= lev_peak <= 11.0 and 14.5 <= lev_off <= 16.5, (lev_peak, lev_off)
    print("selftest ok: C1 年费、C2 官方表 9 格复现（max rel_err=%.4f）、C3 tariff、C4 杠杆 %.1f×/%.1f×"
          % (max(errs), lev_peak, lev_off))


def table() -> str:
    out = {
        "annual_cny": {f"v2_{k}": annual(v) for k, v in GLM_V2_CN.items()}
        | {f"v3_{k}": annual(v) for k, v in GLM_V3_CN.items()}
        | {"v2_Max_迁移专享": round(GLM_V2_MIG_YEAR["Max"] * 12, 2)},
        "annual_usd_zai_v3": {k: annual(v) for k, v in GLM_V3_INTL_USD.items()},
        "official_table_reproduction": [
            {"model": m, "cache_hit": h, "official_M": o,
             "predicted_M": round(weekly_tokens_m(m, V3_CREDITS["Max"][1], h, FIT_OUTPUT_SHARE[m], 0.0), 1)}
            for (m, h), o in OFFICIAL_MAX_WEEKLY_M.items()],
        "v3_Max_weekly_tokens_M": [
            {"model": m, "cache_hit": h, "out_share": round(o, 4),
             "all_peak": round(weekly_tokens_m(m, 140000, h, o, 0.0), 1),
             "70pct_offpeak": round(weekly_tokens_m(m, 140000, h, o, 0.7), 1)}
            for m in MULT for h, o in ((0.9, 0.0909), (0.95, 0.0476), (0.98, 0.0196))],
        "leverage_v3_Max": {
            "all_peak": round(api_equivalent_cny_monthly("GLM-5.4", 140000, 0.95, 1 / 21, 0.0) / 1078.0, 1),
            "70pct_offpeak": round(api_equivalent_cny_monthly("GLM-5.4", 140000, 0.95, 1 / 21, 0.7) / 1078.0, 1)},
        "fx": FX,
    }
    return json.dumps(out, ensure_ascii=False, indent=1)


def count_doc(path: str, gate: int = 5000) -> None:
    """字数门：与仓内既有口径一致——剥 frontmatter 与代码围栏，中文字数 + 英文单词数；另给去图片/链接/URL 口径。"""
    text = open(path, encoding="utf-8").read()
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    text = re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)

    def n(x: str) -> int:
        return len(re.findall(r"[一-鿿]", x)) + len(re.findall(r"[A-Za-z0-9][A-Za-z0-9_\-\.'’%/+:]*", re.sub(r"[一-鿿]", " ", x)))

    lite = re.sub(r"https?://\S+", "", re.sub(r"\]\([^)]*\)", "]", re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)))
    full, lite_n = n(text), n(lite)
    print(f"字数（全文件口径）{full}；字数（去图片/链接/URL 口径）{lite_n}；门 {gate} 内：{'PASS' if lite_n <= gate else 'FAIL'}")


def main() -> None:
    if "--selftest" in sys.argv:
        selftest()
    elif "--count" in sys.argv:
        count_doc(sys.argv[sys.argv.index("--count") + 1])
    elif "--table" in sys.argv:
        print(table())
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
