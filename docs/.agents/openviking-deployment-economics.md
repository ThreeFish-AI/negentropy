---
title: "OpenViking 部署经济学：本机推理死局与云端选型"
last_update:
  author: Aurelius Huang
  as-of: 2026-11-12
---

# OpenViking 部署经济学：本机推理死局与云端选型

> 本文从 [`docs/research/cognitive-context/014-openviking.md`](../research/cognitive-context/014-openviking.md) 原 §16 拆出，记录无风扇 MacBook Air M4（24GB）本机自托管 OpenViking 时的推理经济性与云端模型选型结论。运营时间线、冻结手术与恢复 SOP 见台账 [I-257/I-259/I-260](./issue.md)；56 万 token 全量调研存于 OpenViking 笔记 `viking://user/default/resources/openviking/notes/2026-11-11-lighter-local-inference-research.md`（服务冻结期间不可读）。价格均为 2026-11-12 实核，随市场与平台更新漂移。

**核心结论**：本机全量语义抽取撞上「到达率 > 服务率」死局，已冻结（`AUTO_CAPTURE=0` + `launchctl bootout`）；云端最优路径为公司 LLM 平台 `gpt-5-nano` 接管 `vlm` 槽（`embedding` 槽保持本地 `qwen3-embedding:0.6b`），Semantic 全量约 \$2.0/天、Keyword 约 \$0.6/天，占 production 个人日额度 \$100 的 2%。

## 1. 本机推理死局：到达率 > 服务率

**根因链（2026-11-11 本机实测）**：

- **负载侧**：插件按 20k pending tokens 触发 commit，auto-commit 空闲兜底；单条抽取 prompt 为 19–33k token（全量日志中位 19.3k，与 I-257 晨间诊断样本同日最高 16,091 属不同统计面），日均数百条。
- **推理瓶颈**：多模态模型在 Ollama 下文本预算仅 `num_ctx/2`（视觉预留，实测 limit=8194，触发 284 次截断）；无风扇 M4 持续 decode 仅 9–15 tok/s（预填 113 tok/s，热墙距标称水位差 3–8 倍）。
- **排队级联**：`NUM_PARALLEL=1` 单车道排队导致超时级联（`vlm` timeout 从 120s 调至 300/420/900s 仍追不上单任务耗时，11-11 当日 797 次超时，产出 12 条/天，远低于云端时代 866 条/天）。
- **系统硬约束**：GPU/WindowServer 争抢无优先级解（`PRIO_DARWIN_GPU` 需私有授权）、macOS 无 per-process GPU cap、M4 无 ANE 路径、MLX 对 4B 档无优势、`ov.conf` 的 `extra_request_body.num_gpu` 为死键（落顶层不在 options）；语义摘要与抽取共用单槽 `vlm` 车道且无优先级，语义导入被饿死 45%。

| 本地候选（Ollama） | 实测表现 | 判决 |
| --- | --- | --- |
| `qwen3:4b-instruct-2507-q4_K_M` | 零失败，但热墙 decode 11–12 t/s，单任务 15–30 分钟，192 条积压需 2–4 天 | 不可用，冻结时观察对象 |
| `qwen3.5:2b-q4_K_M`（1.9GB，线性注意力 KV 仅 0.2GB） | 预填 253–415 tok/s、decode 32 t/s、13–15k prompt 零截断、单任务 65–70s（需输出帽 ≥6144，原 1024 会截断合法抽取） | 速度达标、质量存疑，仍撞到达率死局 |
| `qwen3:1.7b` A/B、CPU-only、换硬件 | 未执行；CPU-only 零卡顿但单请求 15–30 分钟 | 候补 |

**裁决（2026-11-12）**：冻结服务（`AUTO_CAPTURE=0`）；注意 keyword 模式跳过的批次为永久丢失（persona 正则仅命中身份相关对话），恢复全量语义须切回 semantic 模式。

## 2. 云端外部市场比价（2026-11-12 核价）

云端成本须按迭代重发核算：单任务约 80k input（20k × 4–6 轮 ReAct 重发）+ 4.5k output，而非单轮 20k；prompt cache read 约为输入价的 1/10，是核心省钱杠杆。下表按**常规日口径**（keyword 常态 ~100 条 = 8M in / 0.45M out，I-260）折算，Semantic 全量约 3–3.5 倍。

| 供应商 / 模型 | 输入 / 输出（每 1M） | 常规日成本折算 | 备注 |
| --- | --- | --- | --- |
| 阿里 `qwen-flash` | ¥0.15 / ¥1.5 | ≈¥1.9 | 外部市场主推，缓存再省九成 |
| 豆包 `doubao-seed-2.0-mini`（低优先级档） | — | ≈¥1.25 | 次选 |
| `qwen3.7-flash` | \$0.03 / \$0.13 | — | 国际档 |
| Together `Qwen3.5-9B` | \$0.17 / \$0.25 | ≈\$1.5 | 开放权重多模态，视觉恢复档 |
| Anthropic `Haiku 5.5` | \$0.10 / \$0.50（cache read \$0.01） | ≈\$1.0 | 与公司平台 `gpt-6-luna` 同价，无独立优势 |

**免费档逐路否决**：
- `GLM-4.7-Flash`：11 次真实调用 0 成功（1305 现行档瞬拒、1309 老代档绑定已到期 Coding Plan），留 22:00 后错峰复测窗口；
- OpenRouter `ernie-5.5-flash:free`：受 1000 RPD 上限与 \$10 充值门槛限制；
- Gemini API 免费档：flash 仅 20 RPD，Google AI Pro 学生订阅不解锁 API 限额，且非 EEA 地区免费档条款允许训练与人工审阅，公司代码上下文直接否决；更换 Gemini embedding 维度还会触发 `EmbeddingRebuildRequiredError`。

## 3. 公司 LLM 平台实核（`platform-llm.automizely.org`）

平台按 Output 单价分三档（T1 >\$10、T2 \$1–10、T3 <\$1）。额度规则决定环境选择：
- **testing**：个人 \$30/月硬限制；OV 云端时代走 testing，当月 33,948 请求（160.8M in / 15.9M out，\$33.56，112%）已停用，次月 1 日恢复。
- **production**：个人默认 \$100/天、\$3,000/月软限制（超限提醒不停用）。OV 切云必须走 production。
- 实测锚点：`gpt-5.6-luna` 时代 7 日均值 \$4.1、活跃 4 日（11-06–11-09）均值 \$6.1、峰值 \$8.7；`text-embedding-3-small` 迁移前累计 19,166 次调用仅 \$0.43。

### VLM 槽候选（需支持 text + image，T3 经济档）

| 模型 | 输入 / 输出 / 缓存读（每 1M） | Context / MaxOut | 判读 |
| --- | --- | --- | --- |
| `gpt-5-nano` ⭐ | \$0.05 / \$0.40 / \$0.005（Batch 再五折） | 272k / 128k | 可收图候选中三项单价最低；全司仅 ~11 次调用，抽取质量待抽检 |
| `gpt-6-luna` | \$0.10 / \$0.50 / \$0.01 | 922k / 128k | 全司主力（10 万级调用），稳健档 |
| `claude-haiku-5-5` | \$0.10 / \$0.50 / \$0.01 | 1M / 128k | 与 `gpt-6-luna` 同价、ctx 更大，经 Vertex 提供 |
| `gpt-4.1-nano` | \$0.10 / \$0.40 / \$0.025 | 1M / 32k | 缓存读更贵，无优势 |
| `decision-1` | \$0.042 / \$0 | 32k / 纯文本 | 约 80k 迭代重发第二轮即爆 ctx 且不支持图像，否决 |
| `gemini-3.1-flash-lite` | \$0.25 / \$1.50 / \$0.025 | 1M / 65k | 输入 5×、输出 3.75× 于 `gpt-5-nano`，性价比不足 |

### Embedding 槽

云端最便宜为 `text-embedding-3-small`（\$0.022/1M，ctx 8,192）。本机在 I-257 已迁至本地 `qwen3-embedding:0.6b`（1024 维）并完成全量 reindex；若回切 `3-small` 需再走一次 1024→1536 维度迁移与 reindex（I-258 备份流程），且本地 0.6b 推理轻量、并非卡顿根因，因此 **embedding 槽保持本地不动**。

## 4. 双模式日成本与选定组合

基准取平台 My Usage 实测：Semantic 活跃日约 25M 输入（含 21% 缓存读）+ 2.4M 输出；Keyword 模式约 1/3 负载（8M in + 0.45M out）。

| 组合 | Semantic / 天 | Keyword / 天 |
| --- | --- | --- |
| `vlm=gpt-5-nano`，`embedding` 留本地 0.6b（选定） | ≈\$2.0（≈¥14） | ≈\$0.6（≈¥4.3） |
| `vlm=gpt-6-luna` 或 `claude-haiku-5-5`，`embedding` 留本地（稳健档） | ≈\$3.2 | ≈\$1.0 |
| `vlm=gemini-3.1-flash-lite`，`embedding` 留本地 | ≈\$8.6 | — |
| 旧 `gpt-5.6-luna` 全云（testing，已爆停用） | 均值 \$4.1 / 峰值 \$8.7 | — |

**执行方案**：申请 production 个人 key；稳健路径先用 `gpt-6-luna` 跑通并清 192 条积压，抽检质量后再 A/B 切 `gpt-5-nano` 降本（若现坏例回退 `gpt-6-luna`）；`embedding` 保持本地 0.6b、`query_planner` 保持本地 752M。恢复链路：`ov.conf` vlm 槽切云 → 18790 孤儿网关 SOP 拉起服务 → 清积压 → `CAPTURE_MODE` 切回 semantic。
