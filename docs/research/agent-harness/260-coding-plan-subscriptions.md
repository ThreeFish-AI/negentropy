---
sidebar_position: 16
title: "Coding 订阅对比：GLM Coding Max v1/v2/v3 × Google AI Pro/Ultra × 全市场"
description: "Coding agent 订阅选型对比（2026-12-03 官方页取证）：GLM Coding 三代版本脉络与价格年费推导、积分制额度换算与官方参考表复现（9 格误差 ≤0.08%）、Google AI 四档与 Antigravity 额度口径、全市场 20+ 方案对照与按场景选型结论；配套确定性推导原型 coding_plan_lab.py"
last_update:
  author: Aurelius Huang
  as-of: 2026-12-03
---

# Coding 订阅对比：GLM Coding Max v1/v2/v3 × Google AI Pro/Ultra × 全市场

> [1] 智谱开放平台，"GLM Coding Plan 套餐概览/常见问题"（活页，2026-12-03 抓取；v1 口径另据 Wayback 快照 `20260125124650`）。Available: https://docs.bigmodel.cn/cn/coding-plan/overview
> [2] 智谱开放平台，"老用户权益说明"（2026-07-30）、"老套餐迁移与补偿说明"。Available: https://docs.bigmodel.cn/cn/coding-plan/notice/usage-revision
> [3] Z.ai，"GLM Coding Plan Overview / Plan Update Announcement / subscribe"（活页与 Wayback 快照 `20260106002443`）。Available: https://docs.z.ai/devpack/overview 、https://z.ai/subscribe
> [4] Google，"Google AI plans"（美/港区活页）与 I/O 2026 订阅更新博客，2026-12-03 抓取。Available: https://one.google.com/intl/en_us/about/google-ai-plans/
> [5] Google，"Plans"（Antigravity Docs）、"Gemini CLI: Quotas and pricing"、"Purchase Google AI credits"。Available: https://antigravity.google/docs/plans/
> [6] Anthropic/OpenAI/GitHub/xAI/月之暗面/MiniMax/阿里/字节/DeepSeek，各订阅与文档活页（claude.com/pricing、learn.chatgpt.com/docs/pricing、docs.github.com、docs.grok.com、minimax.io/m-plan、kimi.com/code、qoder.com、trae.cn 等，2026-12-03 抓取）。
> [7] 汇率：USD/CNY 6.675、USD/HKD 7.837（open.er-api.com，2026-12-03）。标价均为税前。

**一句话定位**：给 coding agent 买订阅，GLM 三代、Google 两档和全市场同类，各花多少钱、买到多少额度，谁更划算。

**SCQA 导读**：coding agent 的用量上限由订阅决定。GLM Coding Plan 三代并存（v1 停售、v2 仅老客可续、v3 在售）且计量口径换了两次；Google AI 改为四档且不公布数值额度；市面另有 20+ 同类方案。该买哪档？§1 版本与价格，§2 额度换算与核验，§3 Google 四档，§4 全市场对照，§5 选型结论，§6 方法与边界。

## 1. GLM 三代：版本脉络与价格年费

| 版本 | 官方叫法 [2] | 计量口径 | 时间线 [2][3] |
| :--- | :--- | :--- | :--- |
| v1 | 老套餐（无周限额版本） | 每 5 小时 prompts 上限，无周限额 | 2026-04-30 起统一关闭自动续订，停售 |
| v2 | 历史版本 V2 | 5 小时 + 每周 prompts 双窗口 | 2026-02-12 上线；07-30 起新客停售，仅 V1 持有者可购/续 |
| v3 | 新版积分套餐（官方未命名 V3） | token 级积分，5 小时 + 每周双窗口 | 2026-07-30 上线，在售 |

| 档位 | v2 月付 | v2 年费 | v3 月付 | v3 年费 | v3/v2 年费比 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Lite | ¥49 | ¥470.4 | ¥118 | ¥991.2 | 2.11× |
| Pro | ¥149 | ¥1,430.4 | ¥538 | ¥4,519.2 | 3.16× |
| Max | ¥469 | **¥4,502.4** | ¥1,078 | **¥9,055.2** | 2.01× |

推导链 [1][2]：年费 = 年付折合月价 × 12；v2 折扣「包月/包季 9 折/包年 8 折」，v3「月/季 8 折/年 7 折」（订阅页卡片实抓），故 v2 Max 年付折合 ¥375.2/月、v3 Max ¥754.6/月。V1 持有者另有「迁移专享」：包年 8 折 × 迁移专享 ≈ 原价 7 折，Max ¥328.3/月 → 年费 ¥3,939.6，窗口自 2026-04-30 起至老套餐结束后 3 个月内 [2]。国际站 z.ai：v3 Max $168/月，年付 -30% → $117.6/月 = $1,411.2/年 [3]；国内价 ≈ 国际价 × 6.4（≈ 汇率 +4% 溢价）。

## 2. 额度口径、换算与核验

| 版本 | Max 档窗口额度 | 计量说明 [1][2][3]（Lite/Pro 同机制、按档缩放） |
| :--- | :--- | :--- |
| v1 | ~2,400 prompts/5h，无周限 | 每 prompt ≈ 15–20 次模型调用；「仅为 API 价格的 0.1 折」 |
| v2 | 1,600 prompts/5h，8,000/周 | 每 prompt ≈ 15–30 次调用；官方：月度额度按 API 定价换算 ≈ 月订阅费 15–30 倍；模型系数 GLM-5.4 非高峰 0.67×/高峰 2×、GLM-5.3 1×/3×、Flash 0.2×/0.6× |
| v3 | 28,000 积分/5h，140,000/周 | 积分 =（输入×In + 缓存×Cached + 输出×Out）/10000，系数 GLM-5.4=4.6/1.1/16、GLM-5.3=6.9/1.7/24、Flash=1.15/0.28/4（11-24～12-24 再减半）；非高峰（工作日 14:00–18:00 UTC+8 以外）一律 0.5× |

**核验锚点**：官方《可用额度参考》9 格（缓存命中率 95/96/98% × 三模型 × Max 周积分）可用公开公式完全复现，最大相对误差 0.08%；隐含输出占比 GLM-5.4≈0.71%、GLM-5.3≈0.50%、Flash≈0.50%，即官方按「输出 token 占 0.5%–0.7%」的极端读重写轻口径估算。真实负载下自算（缓存命中 95%、输出占 4.8%），v3 Max 每周可用 token：GLM-5.4 约 709 M（全高峰）～1,090 M（七成非高峰）。

**杠杆（额度等值 API 金额 ÷ 订阅费）**：v2 有官方声明 15–30×（Max ≈ ¥7,035–14,070/月等值）；v3 无官方倍数，自算 10.1×（全高峰）至 15.6×（七成非高峰），≈ ¥10,800–16,800/月等值（GLM-5.4，API 标价 8/2/28 元每 M tokens [1]）。积分结算价相对 API 标价：GLM-5.4 为 0.55–0.575×（订阅内用旗舰便宜约 43%）、GLM-5.3 为 0.85×、Flash 为 1.22–1.44×（约为现行促销 API 价的 2.9 倍）：Flash 重度用法走 API 按量更省。

## 3. Google AI 四档

| 档位 | 美区月付 | 美区年费 | 香港月付 | 新加坡月付 | 编码额度 [4][5] |
| :--- | ---: | ---: | ---: | ---: | :--- |
| AI Plus | $4.99 | — | HK$38 | S$6.98 | Antigravity「Limited」+ 周窗口 |
| AI Pro | $19.99 | **$199.99（年付）** | HK$158 | S$28.99 | 5 小时配额 + 周上限（无数值）；Gemini CLI 1,500 请求/日 |
| AI Ultra 5x | $99.99 | $1,199.88 | HK$799 | S$139.99 | Pro 的 5×；Gemini CLI 2,000 请求/日；$40/月 Cloud credits |
| AI Ultra 20x | $199.99 | $2,399.88 | HK$1,588 | S$289.98 | Pro 的 20×；$100/月 Cloud credits |

四点口径 [4][5]：① 2026-05 I/O 起 Ultra 重排（$250→$200 增 20×、新设 $100 的 5×）；年付仅 Pro 有官方明文。② Antigravity 数值额度官方不公布，只有定性档位与「5 小时配额 + 周上限」结构；超额按「standard API pricing」购 AI credits（Plus 不可买）。③ Gemini CLI 已于 2026-06-18 被 Antigravity CLI 取代，其 1,500/2,000 请求/日是唯一公布数值的编码入口。④ Gemini API 标价：Carbon $4/$20、Neon $3/$15、Hydrogen $1.50/$7.50 每百万 tokens。

## 4. 全市场对照

| 方案 | 月付 | 年费 | 额度口径（官方） |
| :--- | ---: | ---: | :--- |
| GLM v3 Max（CN） | ¥1,078 | ¥9,055 | 积分制 28,000/5h、140,000/周；接 Claude Code/Codex 等 20+ 工具 [1] |
| GLM v2 Max（仅 V1 客） | ¥469 | ¥4,502 | prompts 双窗；官方 15–30× [2] |
| Claude Pro / Max / Ultra | $20 / $100 / $200 | $200 / $1,200 / $2,400 | 5 小时 + 周双窗，仅相对倍数（1×/5×/10×周）；Max/Ultra 送 $100/$200 月度 API credits [6] |
| ChatGPT Go / Plus / Pro 100–500 | $8 / $20 / $100–500 | 个人版无年付 | Plus 有官方 5h 消息估算表（随模型 6–50 ～ 350–3,000）；Pro 无 5h 上限，送等额月度 API credits [6] |
| GitHub Copilot Pro / Pro+ / Max | $10 / $39 / $100 | — | AI Credits（1 credit=$0.01）：1,500/7,000/20,000 每月；completions 不计 [6] |
| Grok Build（原 Cursor）Premium→Ultra | $30 / $100 / $200 | $300 / $1,000 / $2,000（=10 个月价） | 周池 4×/15×/50× Plus；第三方模型按 API 价扣预付信用 [6] |
| Kimi Code Plan | ¥99–1,399 | ¥948–13,428（年付折合 ¥79–1,119/月） | 新套餐取消周额度，仅 5 小时滚动窗；数值未公布 [6] |
| MiniMax M Plan Go→Build | $22 / $55 / $132 | $220 / $550 / $1,320（=10 个月价） | 5h+周双窗，仅相对倍率 1×/3×/7.5×；API key 接第三方 agent [6] |
| Qoder 国际版 Lite→Ultra | $10 / $20 / $60 / $200 | — | Credits 月度 1,000–20,000（到期清零）；Agent 模式约 50 Credits/请求 [6] |
| Trae 国内版 Lite→Ultra | ¥49 / ¥99 / ¥239 / ¥699 | 年付 ≈ 10 个月价 | 积分月度 2,000–40,000；国际版年付 $16.67/$50/$166.67 每月 [6] |
| DeepSeek | 无订阅制 | — | 按量 API 峰谷双价（错峰半价）；Anthropic 兼容端点可接 Claude Code [6] |
| AWS Kiro Pro→Power | $20 / $40 / $100 / $200 | — | Credits 月度 1,000–10,000，超额 $0.04/credit；模型按倍率消耗 [6] |
| OpenCode Go / Go Plus | $10 / $40 | — | 按模型月度 $ 等值额度（如 GLM-5.3 $200/月），明文支持 Claude Code/Codex [6] |

## 5. 选型结论

纯单位杠杆：GLM v2 Max 第一（15–30×，迁移专享年付 ¥328.3/月为全市场最低价的 Max），v3 Max 次之（10–20×）。绝对额度上限：v3 Max（≈¥10.8k–16.8k/月 API 等值）为单订阅可买的最大档。低价兜底：Google AI Pro 年付 $199.99，换 Antigravity + Gemini 4 Neon 与存储/YouTube 权益。原生 agent 绑定：Claude Max / ChatGPT Pro 只有在主力用 Claude Code / Codex 时才值回票价；GLM、OpenCode Go 与 Copilot（内置 Claude Code/Codex 集成）是第三方 agent 友好型。与 [177](./177-anthropic-claude-dev-blog.md) 的 Claude 账单模型互参：缓存前缀计价下，订阅杠杆对重缓存负载放大。

## 6. 方法与边界

价格与额度全部为 2026-12-03 官方活页实抓（curl 原文 + 浏览器渲染 JS 页 + Wayback 快照），税前；v2 年付「迁移专享」价为登录态（V1 持有者）个性化折扣，非公开标价。xAI 无独立定价页：x.ai/pricing 已 301 重定向至 grok.com，Grok Build 年付价（Plus $80 / Premium $300 / Super $1,000 / Ultra $2,000 每年，约 -16.7%）以官方 docs 价格表为证，活页 pricing 仅展示月付、无计费周期切换控件。积分→token 换算依赖缓存命中率 × 输出占比假设，官方表对应极端口径（输出 0.5%–0.7%），真实负载按自选假设估算；「API 等值金额」是参照值而非可提现金额。Google Antigravity、Claude 全系、ChatGPT（除 Plus 估算表）、Kimi 等不公布数值额度，对照止于官方相对倍数；腾讯 CodeBuddy 与阿里 Qwen Coding 计划因 JS 渲染/站点不可达未取证。订阅价随促销漂移（当期：GLM Flash 五折至 12-24、OpenAI 预告 12 月起 ChatGPT+Codex 合并为按 tokens 计量的共享上限），引用前请重抓官方页。

**配套原型**：[coding_plan_lab.py](./assets/coding_plan_lab.py)（纯标准库确定性，`--selftest` 秒级自检：年费总计与官方参考表复现断言；`--count` 字数门）。
