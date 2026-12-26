# 信源原图资产库（source-figures）

> 精读笔记引用的**信源原图**本地副本：代码仓、文档站、博客、官网与论文里自带的图，原样保存或仅做格式转换后入库。
> 与 [`../architecture/`](../architecture/) 的自绘 archify 图分开存放——自绘图讲清结构，原图提供可对照的一手实证。
> 判据、入库方式与 wiki 渲染约束见 [doc-media-assets §2](../../.agents/doc-media-assets.md#2-决策表)。

## 约定

- **目录**：`<research 分组>/<主题>--src-<NN>-<slug>.png`，`NN` 与正文「信源原图 N」编号一致；论文原图沿用正文「原文图 N」的编号命名（如 `ktp--fig<N>-<slug>.png`）；正文以纯 Markdown `![]()` 相对路径嵌入。
- **只做格式转换，不改内容**：位图原样复制；SVG 以无头浏览器 2× 栅格化为 PNG（规避读者缺 CJK 字体与 wiki 主题反向）；透明底图烘成不透明底（浅字图烘暗底、深字图烘白底）；裁切须在题注注明。
- **单文件 ≤ 1280 KiB**（pre-commit `check-added-large-files` 硬门）。
- **署名与许可**：每张图的题注写明出处与许可；无开放许可者标「版权归原作者，仅作学习引用」。许可禁止再分发的材料（如 arXiv non-exclusive-distrib 1.0）默认不入库、正文改为链接；经用户明示决策入库的例外可入库，署名同上并在本 README 该篇清单注明用户授权与日期。
- **时效**：取自活体网页（无版本号的博客、SPA 官网、云产品页）的图记抓取日期；描绘已删除机制的图只作矛盾佐证，题注必须写明。

## 清单

### multimodal-models · KTP 论文精读（[240](../../research/multimodal-models/240-visual-generation-knowledge-transfer.md)）

KTP 论文图 1–7 由 TeX 源码包矢量 PDF 渲染为 PNG，2026-10-26 自 `docs/assets/papers/`（PR #1211 建）迁入统一本库，文件与路径未改名（历史链接按 git 追溯）。抓取基准为 arXiv:2610.21459v1 TeX 源码包，逐图署名与读数核验见 [240 正文](../../research/multimodal-models/240-visual-generation-knowledge-transfer.md)。

| 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- |
| [ktp--fig1-overview.png](./multimodal-models/ktp--fig1-overview.png) ~ [fig7](./multimodal-models/ktp--fig7-sensenova-visual-cot-case.png) | KTP TeX 源码包 Fig.1–7 | 版权归原作者，仅作学习引用 | 矢量 PDF 渲染 PNG，单图 ≤ 1 MiB |


### multimodal-models · Omnimodal Embeddings 综述精读（[253](../../research/multimodal-models/253-omnimodal-embeddings-survey.md)）

arXiv:2611.00172v1 HTML 版四张外链 SVG（研究全景、收敛四义、四种共享方式、四时代阶梯）经无头 Chrome 按 viewBox 等比渲染为 PNG（fig3 以 3× 采样保证可读，其余 1.5×），仅格式转换不改内容；逐图署名见 [253 正文](../../research/multimodal-models/253-omnimodal-embeddings-survey.md)。

| 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- |
| [oe--fig1-research-map.png](./multimodal-models/oe--fig1-research-map.png) | arXiv 2611.00172v1 Fig.1 | 版权归原作者，arXiv 非独占分发许可 | SVG→PNG 1.5×，435 KiB |
| [oe--fig3-convergence-four-meanings.png](./multimodal-models/oe--fig3-convergence-four-meanings.png) | arXiv 2611.00172v1 Fig.3 | 同上 | SVG→PNG 3×，92 KiB |
| [oe--fig5-sharing-work.png](./multimodal-models/oe--fig5-sharing-work.png) | arXiv 2611.00172v1 Fig.5 | 同上 | SVG→PNG 1.5×，264 KiB |
| [oe--fig6-omnimodal-paths.png](./multimodal-models/oe--fig6-omnimodal-paths.png) | arXiv 2611.00172v1 Fig.6 | 同上 | SVG→PNG 1.5×，786 KiB |

### agent-harness · Agent-Reflex 精读（[252](../../research/agent-harness/252-agent-reflex.md)）

抓取基准为 [arXiv:2610.17953v1](https://arxiv.org/abs/2610.17953) e-print 源码包（2026-11-06 下载解包，只取图件不构建）；四图由矢量 PDF 经 pdftoppm 200dpi 渲染（RGB 无透明底，无内容改动，单图 ≤ 1280 KiB）。论文许可为 arXiv non-exclusive-distrib 1.0（摘要页标注，许可 SSOT；HTML 全文页脚「perpetual non-exclusive」为页面样板行，以摘要页为准）——属本 README「默认不入库」类，**经用户 2026-11-06 明示决策入库**（例外通道见上方约定），署名「版权归原作者，仅作学习引用」；Figure 2 与笔记自制三阶段管线图同构、未入库（正文提及并链接 [原文图 2](https://arxiv.org/html/2610.17953v1/figure2_final.png)）。

| 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- |
| [agent-reflex--fig1-motivation.png](./agent-harness/agent-reflex--fig1-motivation.png) | Figure 1（fig1_motivation_compact.pdf，3242×1440） | 版权归原作者，仅作学习引用（non-exclusive-distrib 1.0，用户授权 2026-11-06） | 矢量 PDF 渲染 PNG（557 KiB） |
| [agent-reflex--fig3-orpo.png](./agent-harness/agent-reflex--fig3-orpo.png) | Figure 3（Figure3_new.pdf，3623×1481） | 同上 | 矢量 PDF 渲染 PNG（676 KiB） |
| [agent-reflex--fig4-algorithm-comparison.png](./agent-harness/agent-reflex--fig4-algorithm-comparison.png) | Figure 4（Agent-Reflex_algorithm_comparison_vector.pdf，1976×668） | 同上 | 矢量 PDF 渲染 PNG（208 KiB） |
| [agent-reflex--fig5-noise-radar.png](./agent-harness/agent-reflex--fig5-noise-radar.png) | Figure 5（Agent-Reflex_noise_radar_vector.pdf，2070×1004） | 同上 | 矢量 PDF 渲染 PNG（251 KiB） |

### physical-ai · Physical AI monograph 精读（[251](../../research/physical-ai/251-physical-ai-monograph.md)）

arXiv HTML 版（2610.27045v1）自带 PNG 原图，2026-11-05 curl 取自 `https://arxiv.org/html/2610.27045v1/<file>`；摘要页标注 **CC BY 4.0**（开放许可，署名可转载）。全部 RGB 无透明底、未做内容改动、单图 ≤ 1280 KiB。

| 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- |
| [pai--fig1-1-scope-expansion.png](./physical-ai/pai--fig1-1-scope-expansion.png) | Figure 1.1（1-1.png，1791×534） | CC BY 4.0 | 原样入库（991 KiB） |
| [pai--fig1-5-application-landscape.png](./physical-ai/pai--fig1-5-application-landscape.png) | Figure 1.5（1-4.png，1002×747） | CC BY 4.0 | 原样入库（158 KiB） |
| [pai--fig4-2-data-pyramid.png](./physical-ai/pai--fig4-2-data-pyramid.png) | Figure 4.2（4-2.png，1251×632） | CC BY 4.0 | 原样入库（232 KiB） |
| [pai--fig5-3-training-panorama.png](./physical-ai/pai--fig5-3-training-panorama.png) | Figure 5.3（5-3.png，1252×543） | CC BY 4.0 | 原样入库（148 KiB） |

### agent-harness · DSA 精读（[178](../../research/agent-harness/178-daily-stock-analysis.md)）

仓内样例均取自钉点 [`4e622643`](https://github.com/ZhuLinsen/daily_stock_analysis/tree/4e6226430b76124e5f43b19201fc6338a62f5e1d)；论文图取自 arXiv:2608.26990v1 PDF。

| N | 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- | --- |
| 1 | [dsa--src-01-dapan-review.png](./agent-harness/dsa--src-01-dapan-review.png) | 仓内样例 `docs/assets/dapan_2026-01-13_22-14-52.png`（大盘复盘真实产出，2026-01-13） | MIT（仓库 LICENSE） | 原样（157 KiB） |
| 2 | [dsa--src-02-decision-dashboard.png](./agent-harness/dsa--src-02-decision-dashboard.png) | 仓内样例 `docs/assets/sample.png`（决策仪表盘真实产出，2026-01-10 永鼎股份） | MIT（仓库 LICENSE） | 原样（RGB 无透明，88 KiB） |
| 3 | [dsa--src-03-alert-center.png](./agent-harness/dsa--src-03-alert-center.png) | 仓内样例 `docs/assets/alert-center-p5-web.png`（告警中心 Web 界面：规则表与触发历史） | MIT（仓库 LICENSE） | 原样（249 KiB） |
| — | [dsa--fig1-evidence-pipeline.png](./agent-harness/dsa--fig1-evidence-pipeline.png) | [DSA, arXiv:2608.26990v1](https://arxiv.org/abs/2608.26990) Figure 1（L. Zhu 与 Y. Shi） | CC BY 4.0 | 自论文 PDF 页 2 题注锚定裁切（57 KiB） |
| — | [dsa--fig2-agentic-synthesis.png](./agent-harness/dsa--fig2-agentic-synthesis.png) | [DSA, arXiv:2608.26990v1](https://arxiv.org/abs/2608.26990) Figure 2（L. Zhu 与 Y. Shi） | CC BY 4.0 | 自论文 PDF 页 4 题注锚定裁切（95 KiB） |

### agent-harness · TradingAgents 精读（[261](../../research/agent-harness/261-tradingagents.md))

取自 [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents) commit `121265d`（v1.0.1）仓库内的 `assets/taxonomy.svg`（README「Architecture」一节的配图，1100×913，文字已转轮廓、无文本层）；2026-12-05 以无头 Chrome 嵌本地页 2 倍栅格化，只做格式转换、不改内容，页底色取图件自带底色；图面标签的目读转录与代码计数对账留在精读 lab。仓库 `demo.gif` 与两份 logo 属演示与标识，未入库。

| 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- |
| [tradingagents--src-01-taxonomy.png](./agent-harness/tradingagents--src-01-taxonomy.png) | `assets/taxonomy.svg`（1100×913）：主 agent 常驻 7 个工具、19 个数据工具、8 个计算工具、4 个专家、16 个技能 | Apache-2.0（仓库 LICENSE） | 无头 Chrome 2× 栅格化 PNG（2200×1826，RGB 无透明底，147 KiB） |

### cognitive-context · OpenViking 精读（[014](../../research/cognitive-context/014-openviking.md)）

抓取日期均为 2026-10-25；代码仓图钉点 [`6227af51`](https://github.com/volcengine/OpenViking/tree/6227af5102b3874d162d65a0503bfeef849686c2)。

| N | 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- | --- |
| 1 | [openviking--src-01-old-model-pain.png](./cognitive-context/openviking--src-01-old-model-pain.png) | [博客《OpenViking User / Peer》](https://blog.openviking.ai/post/openviking-user-peer-model/) Figure 2 | 版权归原作者，仅作学习引用 | 原样 |
| 2 | [openviking--src-02-user-peer-isolation.png](./cognitive-context/openviking--src-02-user-peer-isolation.png) | [火山引擎 OpenViking Context 产品页](https://www.volcengine.com/product/openviking-service)「应用场景 · 知识管理」架构图 | 版权归原作者，仅作学习引用 | 透明底烘白底 |
| 3 | [openviking--src-03-peer-memory-tree.png](./cognitive-context/openviking--src-03-peer-memory-tree.png) | [博客《Agent Swarms Don't Lack Scale — They Lack Memory》](https://blog.openviking.ai/post/agent-swarm-memory/) Figure 3（tosaki、Alice (Agent Hub)） | 版权归原作者，仅作学习引用 | 裁去底部折叠的 peer 列表（670×1700 → 670×1475） |
| 4 | [openviking--src-04-l0l1-progressive-loading.png](./cognitive-context/openviking--src-04-l0l1-progressive-loading.png) | [火山引擎 OpenViking Context 产品页](https://www.volcengine.com/product/openviking-service)「应用场景 · AI Coding 助手」架构图1 | 版权归原作者，仅作学习引用 | 原样 |
| 5 | [openviking--src-05-gateway-one-turn.png](./cognitive-context/openviking--src-05-gateway-one-turn.png) | 钉点 [`docs/images/gateway/one-turn.zh.svg`](https://github.com/volcengine/OpenViking/blob/6227af5102b3874d162d65a0503bfeef849686c2/docs/images/gateway/one-turn.zh.svg) | AGPL-3.0 | SVG 2× 栅格化 |
| 6 | [openviking--src-06-gateway-tool-loop.png](./cognitive-context/openviking--src-06-gateway-tool-loop.png) | 钉点 [`docs/images/gateway/tool-loop.zh.svg`](https://github.com/volcengine/OpenViking/blob/6227af5102b3874d162d65a0503bfeef849686c2/docs/images/gateway/tool-loop.zh.svg) | AGPL-3.0 | SVG 2× 栅格化 |
| 7 | [openviking--src-07-gateway-topology.png](./cognitive-context/openviking--src-07-gateway-topology.png) | 钉点 [`docs/images/gateway/architecture.zh.svg`](https://github.com/volcengine/OpenViking/blob/6227af5102b3874d162d65a0503bfeef849686c2/docs/images/gateway/architecture.zh.svg) | AGPL-3.0 | SVG 2× 栅格化 |
| 8 | [openviking--src-08-readme-benchmark.png](./cognitive-context/openviking--src-08-readme-benchmark.png) | 钉点 [`docs/images/benchmark-dark.svg`](https://github.com/volcengine/OpenViking/blob/6227af5102b3874d162d65a0503bfeef849686c2/docs/images/benchmark-dark.svg)（README 基准图） | AGPL-3.0 | SVG 2× 栅格化，透明底烘暗底 `#020617`，四周留 24px 边距 |
| 9 | [openviking--src-09-vikingmem-schema.png](./cognitive-context/openviking--src-09-vikingmem-schema.png) | [VikingMem, arXiv:2605.29640v3](https://arxiv.org/html/2605.29640v3#S2.F1) Figure 1（J. Fu *et al.*） | CC BY-NC-SA 4.0 | 原样 |
| 10 | [openviking--src-10-product-retrieval-claims.png](./cognitive-context/openviking--src-10-product-retrieval-claims.png) | [openviking.ai/product](https://openviking.ai/product)「三层结构，按需加载」与「理解结构的检索」两节（前端 bundle `index-BfoH6ZUa.js`） | 版权归原作者，仅作学习引用 | 无头浏览器暗色 2× 截图，隐藏吸顶导航 |

### cognitive-context · Memadapter 论文精读（[015](../../research/cognitive-context/015-memadapter-counterfactual-adaptation.md)）

Memadapter 论文图 1–3 取自 [arXiv:2610.05162v1](https://arxiv.org/html/2610.05162v1) HTML 版（抓取 2026-10-28；论文摘要页许可 CC BY 4.0，允许署名再分发），编号沿用正文「原文图 N」。

| 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- |
| [memadapter--fig1-two-paradigms.png](./cognitive-context/memadapter--fig1-two-paradigms.png) | [arXiv:2610.05162v1](https://arxiv.org/html/2610.05162v1#S1.F1) 原文图 1（R. Ning *et al.*） | CC BY 4.0 | 原样 |
| [memadapter--fig2a-accuracy-with-memory.png](./cognitive-context/memadapter--fig2a-accuracy-with-memory.png) | [arXiv:2610.05162v1](https://arxiv.org/html/2610.05162v1#S1.F2) 原文图 2(a)（R. Ning *et al.*） | CC BY 4.0 | SVG 无头浏览器 2× 栅格化（白底，595×346 视口） |
| [memadapter--fig2b-cardiologist-case.png](./cognitive-context/memadapter--fig2b-cardiologist-case.png) | [arXiv:2610.05162v1](https://arxiv.org/html/2610.05162v1#S1.F2) 原文图 2(b)（R. Ning *et al.*） | CC BY 4.0 | 原样 |
| [memadapter--fig3-pipeline.png](./cognitive-context/memadapter--fig3-pipeline.png) | [arXiv:2610.05162v1](https://arxiv.org/html/2610.05162v1#S2.F3) 原文图 3（R. Ning *et al.*） | CC BY 4.0 | 原样 |

### agent-harness · Harness 到 Harness² 精读（[179](../../research/agent-harness/179-harness-to-harness2.md)）

抓取基准为 arXiv:2610.14224v1 TeX 源码包（e-print，2026-10-28 下载），矢量 PDF 经 pdftoppm 200dpi 渲染 PNG（RGB 白底，无透明通道）；论文许可 CC BY 4.0。

| 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- |
| [harness2--fig2-eight-components.png](./agent-harness/harness2--fig2-eight-components.png) | Harness² 论文 Fig.2（components.pdf） | CC BY 4.0 | 矢量 PDF 渲染 PNG |
| [harness2--fig3-ppc-pipeline.png](./agent-harness/harness2--fig3-ppc-pipeline.png) | Harness² 论文 Fig.3（harness2_main_new.pdf） | CC BY 4.0 | 矢量 PDF 渲染 PNG |
| [harness2--fig4-recursion-forms.png](./agent-harness/harness2--fig4-recursion-forms.png) | Harness² 论文 Fig.4（scaling.pdf） | CC BY 4.0 | 矢量 PDF 渲染 PNG |
| [harness2--fig9-jobbench-case.png](./agent-harness/harness2--fig9-jobbench-case.png) | Harness² 论文 Fig.9（case_jobbench.pdf） | CC BY 4.0 | 矢量 PDF 渲染 PNG |

### agent-harness · Agent4Sci 精读（[181](../../research/agent-harness/181-agent4sci-scientific-hills.md)）

抓取基准为 arXiv:2610.28763v1 HTML 版（2026-10-29 下载，字节一致双快照）；图件取 HTML 版引用的原始 PNG，fig2 超单图体积门降采样至 2600px（RGB 无透明，无内容改动）；论文许可 arXiv.org perpetual non-exclusive license（未另附开放许可，按署名学习引用处理）。

| 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- |
| [agent4sci--fig1-hillclimb-task-gains.png](./agent-harness/agent4sci--fig1-hillclimb-task-gains.png) | Agent4Sci 论文 Fig.1（intro_hillclimb.png，1774×887） | 版权归原作者，仅作学习引用 | 原样（RGB，1046 KiB） |
| [agent4sci--fig2-evaluation-protocol.png](./agent-harness/agent4sci--fig2-evaluation-protocol.png) | Agent4Sci 论文 Fig.2（agent4sci_protocol.png，原图 7664×3284） | 版权归原作者，仅作学习引用 | 等比降采样 2600×1114（949 KiB） |
| [agent4sci--fig3-methods-word-clouds.png](./agent-harness/agent4sci--fig3-methods-word-clouds.png) | Agent4Sci 论文 Fig.3(a)（methods_word_clouds.png，2037×428） | 版权归原作者，仅作学习引用 | 原样（RGB，383 KiB） |
| [agent4sci--fig5-neurips2025-filtering-funnel.png](./agent-harness/agent4sci--fig5-neurips2025-filtering-funnel.png) | Agent4Sci 论文 Fig.5(a)（neurips2025_filtering_overview.png，3703×579） | 版权归原作者，仅作学习引用 | 原样（RGB，1023 KiB） |

### self-evolution · No Second Run 精读（[146](../../research/self-evolution/146-no-second-run-pretraining-rsi.md)）

信源基准为 [arXiv:2611.10719v1](https://arxiv.org/abs/2611.10719)（2026-11-07 发布，SII & Xinxu AI 论文原件）；图件由原始 PDF 高精度提取并转为标准 PNG，全部产物单图体积严格控制在 1280 KiB 门限内；论文许可为 arXiv.org perpetual non-exclusive license（版权归原作者所有，仅作学习与研究引用）。

| 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- |
| [no-second-run--fig1-pretrain-vs-posttrain-rsi.png](./self-evolution/no-second-run--fig1-pretrain-vs-posttrain-rsi.png) | 论文 Fig. 1（预训练 vs 后训练 RSI 范式与 801 战报） | 版权归原作者，仅作学习引用 | 矢量高保真栅格化（241 KiB） |
| [no-second-run--fig2-decomposed-rsi-loops.png](./self-evolution/no-second-run--fig2-decomposed-rsi-loops.png) | 论文 Fig. 2（预训练 RSI 解耦闭环与上下文底座） | 版权归原作者，仅作学习引用 | 矢量高保真栅格化（265 KiB） |
| [no-second-run--fig4-three-month-recipe-timeline.png](./self-evolution/no-second-run--fig4-three-month-recipe-timeline.png) | 论文 Fig. 4（三个月试跑与主训练迭代时间线） | 版权归原作者，仅作学习引用 | 矢量高保真栅格化（207 KiB） |
| [no-second-run--fig11-checkpoint-ranking-divergence.png](./self-evolution/no-second-run--fig11-checkpoint-ranking-divergence.png) | 论文 Fig. 11（Base 与 SFT 检查点排位脱钩与假性停滞） | 版权归原作者，仅作学习引用 | 矢量高保真栅格化（227 KiB） |
| [no-second-run--fig18-agentic-data-pipeline-funnel.png](./self-evolution/no-second-run--fig18-agentic-data-pipeline-funnel.png) | 论文 Fig. 18（260K PR 到 1.1M 验证轨迹漏斗图） | 版权归原作者，仅作学习引用 | 矢量高保真栅格化（142 KiB） |
| [no-second-run--fig22-attention-work-imbalance.png](./self-evolution/no-second-run--fig22-attention-work-imbalance.png) | 论文 Fig. 22（注意力方差与排序窗口 W 均衡效果） | 版权归原作者，仅作学习引用 | 矢量高保真栅格化（98 KiB） |
| [no-second-run--fig25-learning-aptitude.png](./self-evolution/no-second-run--fig25-learning-aptitude.png) | 论文 Fig. 25（SWE-bench Pro 与 BFCL 对数学习潜质） | 版权归原作者，仅作学习引用 | 矢量高保真栅格化（121 KiB） |

### self-evolution · Trustworthy RSI 精读（[145](../../research/self-evolution/145-trustworthy-rsi.md)）

抓取基准为 [arXiv:2610.35193v1](https://arxiv.org/html/2610.35193v1) HTML 版（2026-10-30 curl 快照，与 abs 页元数据双核验；webReader 首取文本与快照不一致判为幽灵全文，一切以 curl 快照为准）；图件取 HTML 版引用的原始 PNG，fig10 超单图体积门等比降采样（无内容改动）；论文许可 arXiv.org perpetual non-exclusive license（未另附开放许可，按署名学习引用处理）。

| 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- |
| [trustworthy-rsi--fig1-overview.png](./self-evolution/trustworthy-rsi--fig1-overview.png) | 论文 Fig.1（main_figure.png，1600×900） | 版权归原作者，仅作学习引用 | 原样（526 KiB） |
| [trustworthy-rsi--fig3-rsi-process.png](./self-evolution/trustworthy-rsi--fig3-rsi-process.png) | 论文 Fig.3（RSI_process.png，1737×1070） | 版权归原作者，仅作学习引用 | 原样（472 KiB） |
| [trustworthy-rsi--fig4-theme1-risks-safeguards.png](./self-evolution/trustworthy-rsi--fig4-theme1-risks-safeguards.png) | 论文 Fig.4（chap3_figure.png，1737×1070） | 版权归原作者，仅作学习引用 | 原样（616 KiB） |
| [trustworthy-rsi--fig9-three-level-comparison.png](./self-evolution/trustworthy-rsi--fig9-three-level-comparison.png) | 论文 Fig.9（chap7.2_figure.png，2029×739） | 版权归原作者，仅作学习引用 | 原样（576 KiB） |
| [trustworthy-rsi--fig10-application-settings.png](./self-evolution/trustworthy-rsi--fig10-application-settings.png) | 论文 Fig.10（assets/chap8_figure.png，原图 1667×766） | 版权归原作者，仅作学习引用 | 等比降采样 1440px（1195 KiB） |

### self-evolution · SkillCycle 精读（[258](../../research/self-evolution/258-skillcycle.md)）

抓取基准为 [arXiv:2610.09430v1](https://arxiv.org/html/2610.09430v1) HTML 版（2026-11-28 curl 快照）；图件取 HTML 版引用的原始 PNG 与 SVG，fig3 超单图体积门等比降采样到 1400px（无内容改动）；论文许可 CC BY 4.0。原文图 1 为概念示意（题注自述非实测轨迹），原文图 4 与图 5 的读数已由正文表格承载，三者不入库。

| 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- |
| [skillcycle--fig2-architecture.png](./self-evolution/skillcycle--fig2-architecture.png) | 论文 Fig.2（skillcycle_architecture.png，1705×947） | CC BY 4.0 | 原样（375 KiB） |
| [skillcycle--fig3-trajectory.png](./self-evolution/skillcycle--fig3-trajectory.png) | 论文 Fig.3（trajectory_step_by_step.png，原图 1705×947） | CC BY 4.0 | 等比降采样 1400px（912 KiB） |
| [skillcycle--fig6-rule-retirement.png](./self-evolution/skillcycle--fig6-rule-retirement.png) | 论文 Fig.6 第 1 页（x1.svg，612×792） | CC BY 4.0 | SVG 经 `<img>` 嵌入本地页面后无头 Chrome 3× 栅格化、白底（1836×2376，177 KiB） |
| [skillcycle--fig6-rule-retirement-p2.png](./self-evolution/skillcycle--fig6-rule-retirement-p2.png) | 论文 Fig.6 第 2 页（x2.svg，612×792） | CC BY 4.0 | 同法 3× 栅格化后裁去下半页空白与左右页边、保留行号栏（1440×1320，154 KiB） |

### cognitive-context · PowerContext 精读（[016](../../research/cognitive-context/016-powercontext-context-runtime.md)）

抓取基准为 [oceanbase/powercontext](https://github.com/oceanbase/powercontext) master `5032075ad`（2026-11-01 curl 快照，v1.4.1；仓库许可 Apache-2.0）；4 张官方 SVG 图以 Chrome headless `--headless=new` 2× 栅格化（按各自 viewBox 定尺寸，仅格式转换）、5 张博客 PNG 等比降采样至 1400px（原图 ~1.5 MiB 超单图体积门，无内容改动）。

| 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- |
| [powercontext--src-01-context-formation.png](./cognitive-context/powercontext--src-01-context-formation.png) | 官网文档图「一个 Scope 内的两类制品形成路径」（website/public/docs-diagrams/context-formation-zh.svg，900×490） | Apache-2.0 | SVG 无头浏览器 2× 栅格化（1800×980） |
| [powercontext--src-02-context-deployment.png](./cognitive-context/powercontext--src-02-context-deployment.png) | 官网文档图「各组件运行在哪里」（website/public/docs-diagrams/context-deployment-zh.svg，900×490） | Apache-2.0 | SVG 无头浏览器 2× 栅格化（1800×980） |
| [powercontext--src-03-workflow-handoff.png](./cognitive-context/powercontext--src-03-workflow-handoff.png) | README 工作流图「你和 Agent 交接工作」（docs/assets/readme-workflow.svg，1080×360，暗色主题） | Apache-2.0 | SVG 无头浏览器 2× 栅格化（2160×720） |
| [powercontext--src-04-benchmark-summary.png](./cognitive-context/powercontext--src-04-benchmark-summary.png) | README 基准对比图「LoCoMo 与 SWE-bench Pro 紧凑对比」（docs/assets/readme-benchmark-summary.svg，960×272，暗色主题） | Apache-2.0 | SVG 无头浏览器 2× 栅格化（1920×544） |
| [powercontext--src-05-blog-multimodal-chain.png](./cognitive-context/powercontext--src-05-blog-multimodal-chain.png) | 官方博客《构建持久的项目上下文》图 1「从多模态输入到验证结果」（docs/assets/blog/building-durable-project-context/figure-1.png，1668×943） | Apache-2.0 | 等比降采样 1400px（1155 KiB） |
| [powercontext--src-06-blog-source-linked-index.png](./cognitive-context/powercontext--src-06-blog-source-linked-index.png) | 同博客图 2「索引始终关联原始材料」（figure-2.png） | Apache-2.0 | 等比降采样 1400px（1112 KiB） |
| [powercontext--src-07-blog-seekdb-multi-path.png](./cognitive-context/powercontext--src-07-blog-seekdb-multi-path.png) | 同博客图 3「seekdb：多路径检索证据」（figure-3.png） | Apache-2.0 | 等比降采样 1400px（1074 KiB） |
| [powercontext--src-08-blog-four-context-lifecycles.png](./cognitive-context/powercontext--src-08-blog-four-context-lifecycles.png) | 同博客图 4「四类上下文，分别管理生命周期」（figure-4.png） | Apache-2.0 | 等比降采样 1400px（1096 KiB） |
| [powercontext--src-09-blog-cross-session-handoff.png](./cognitive-context/powercontext--src-09-blog-cross-session-handoff.png) | 同博客图 6「跨会话交接，恢复时重新核对」（figure-6.png） | Apache-2.0 | 等比降采样 1400px（1084 KiB） |

### cognitive-context · Anthropic Agent 记忆精读（[254](../../research/cognitive-context/254-anthropic-agent-memory-components.md)）

抓取基准为 [Anthropic Engineering 博客《The components of agent memory》](https://www.anthropic.com/research/components-of-agent-memory)（Lance Martin，2026-11-06 发布，抓取日期 2026-11-08；图 Monika Tuchowska），图件为页面引用的 `www-cdn.anthropic.com/images/4zrzovbb/website/` 位图。页面只载「© 2026 Anthropic PBC」，无开放许可、也无禁止转载字样，署名「© 2026 Anthropic PBC，仅作学习引用」；**经用户 2026-11-08 明示指令（保留信源优质图）入库**，属本 README 的例外通道。位图原样入库，仅原文图 4 含半透明像素、烘贴边底色为不透明 RGB；单图 ≤ 1280 KiB。原文图 2、6、9、13（图 1 的箭头变体）与题图未入库，由笔记自绘图合并替代；原文图 7、12、15 正文只以文字带过。

| 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- |
| [amc--fig1-memory-hierarchy.png](./cognitive-context/amc--fig1-memory-hierarchy.png) | 原文图 1（3840×1754，记忆层级总图） | © 2026 Anthropic PBC，仅作学习引用（用户授权 2026-11-08） | 原样（146 KiB） |
| [amc--fig3-clbench-memory-gain.png](./cognitive-context/amc--fig3-clbench-memory-gain.png) | 原文图 3（3840×2160，CL-Bench 数据库任务六模型有无记忆） | 同上 | 原样（454 KiB） |
| [amc--fig4-pokemon-memory-dirs.png](./cognitive-context/amc--fig4-pokemon-memory-dirs.png) | 原文图 4（3840×2545，两个记忆目录同比例对比） | 同上 | 半透明像素烘贴边底色为 RGB（214 KiB） |
| [amc--fig5-steering.png](./cognitive-context/amc--fig5-steering.png) | 原文图 5（3840×2310，steering 两面） | 同上 | 原样（203 KiB） |
| [amc--fig8-cerulean-progress.png](./cognitive-context/amc--fig8-cerulean-progress.png) | 原文图 8（3840×2636，抵达 Cerulean 进度） | 同上 | 原样（350 KiB） |
| [amc--fig10-wiki-scaling.png](./cognitive-context/amc--fig10-wiki-scaling.png) | 原文图 10（3136×1432，wiki 随会话增长） | 同上 | 原样（1112 KiB） |
| [amc--fig11-wiki-benefit-by-task.png](./cognitive-context/amc--fig11-wiki-benefit-by-task.png) | 原文图 11（3840×3694，wiki 收益大与小的任务） | 同上 | 原样（1178 KiB） |
| [amc--fig14-shared-page-collision.png](./cognitive-context/amc--fig14-shared-page-collision.png) | 原文图 14（3840×1822，共享页覆盖与一合同一页） | 同上 | 原样（219 KiB） |

### agent-infra · Jev 精读（[200](../../research/agent-infra/200-jev-system-one-model.md)）

抓取基准：博客/文档站 2026-11-12 抓取（上游 changelog 最新条目仍为 Jev 1.14 / 2026-10-14，与笔记所据版本一致）；kev 取 [jaredpalmer/kev](https://github.com/jaredpalmer/kev) `58d9438` 下 `docs/kev-family.png`。TypeSafe 页面未挂开放许可，站点 Terms of Use（2026-09-19）含再限制让条款——**经用户 2026-11-12 明示指令（把高价值信源原图找补回正文）按例外通道入库**，署名「版权归原作者，仅作学习引用」；kev 为 Apache-2.0 按许可名署名、链接固定 SHA。原图 3 的 palette 半透明索引（#1d1d1d，未命中实际像素）剥 tRNS 后以同族底色不透明呈现，无内容改动；其余原样入库。

| 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- |
| [jev--src-01-error-rates.png](./agent-infra/jev--src-01-error-rates.png) | 博客〈Hallucination and Type-safety〉节配图（2048×633，结构化输出/工具调用错误率，Jev 记 0%） | 版权归 TypeSafe AI，仅作学习引用（用户授权 2026-11-12） | 原样（25 KiB） |
| [jev--src-02-software-architectures.webp](./agent-infra/jev--src-02-software-architectures.webp) | docs〈Three software architectures〉节配图 dark 变体（2048×1117，传统软件/agent/AI-powered 三联对照） | 同上 | webp 原样（178 KiB，VP8 无透明） |
| [jev--src-03-alert-triage-workflow.png](./agent-infra/jev--src-03-alert-triage-workflow.png) | 博客〈Workflow evals〉节配图「最简单的一个 workflow」（2048×704，安全告警分诊四段流水线） | 同上 | 剥未命中像素的 tRNS 索引（103 KiB） |
| [jev--src-04-accuracy-vs-cost.png](./agent-infra/jev--src-04-accuracy-vs-cost.png) | 博客〈Workflow evals〉节配图 "Average of 4 workflows: accuracy vs cost"（1672×918，workflow/prompt 散点与前沿） | 同上 | 原样（29 KiB） |
| [jev--src-05-kev-jev-accuracy.png](./agent-infra/jev--src-05-kev-jev-accuracy.png) | [kev README @58d9438](https://github.com/jaredpalmer/kev/blob/58d9438/docs/kev-family.png) 配图 "Accuracy by source for Kev and Jev"（2380×1615，11 源哑铃图） | Apache-2.0 | 原样（263 KiB，RGBA 全不透明） |

### multimodal-models · IndexTTS 2.5 vs Breeze TTS 2 精读对比（[255](../../research/multimodal-models/255-index-tts-vs-breeze-tts.md)）

三张论文原图取自 arXiv e-print TeX 源码包（矢量 PDF 经 pdftoppm 150dpi 渲染）与 HTML 版图件，T2S 模块图取自 2506.21619v2 HTML 版外链 PNG；Elo 榜为 breeze-tts 仓库（commit daa6cb2）自带 SVG 经无头 Chrome 白底 2× 栅格化。逐图署名与时效见 255 正文。

| 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- |
| [ib--fig1-paradigm-map.png](./multimodal-models/ib--fig1-paradigm-map.png) | arXiv:2601.03888v5 e-print tree1.pdf（原文图 1） | arXiv perpetual non-exclusive，版权归原作者，仅作学习引用 | PDF 渲染 PNG |
| [ib--fig2-t2s-module.png](./multimodal-models/ib--fig2-t2s-module.png) | arXiv:2506.21619v2 HTML 版 gpt.png（原文图 2） | 同上 | 原样 PNG |
| [ib--fig3-multilingual-strategies.png](./multimodal-models/ib--fig3-multilingual-strategies.png) | arXiv:2601.03888v5 e-print lang.pdf（原文图 3） | 同上 | PDF 渲染 PNG |
| [ib--fig4-elo-leaderboard.png](./multimodal-models/ib--fig4-elo-leaderboard.png) | breeze-tts 仓库 assets/tts-elo-leaderboard.svg @ daa6cb2 | Apache 2.0（厂商自述口径） | SVG 白底栅格化 PNG，抓取 2026-11-15 |

### knowledge-graph · Graphify 精读（[070](../../research/knowledge-graph/070-graphify.md)）

抓取基准：[Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) @ `d4a5b32`。图 1 采自仓库 `docs/graph-hero.png`；图 2 采自 `docs/demo-path.svg`，经无头 Chrome 以 2× 设备像素比栅格化为暗色 PNG。代码仓采用 Apache-2.0 / MIT 双许可，图件符合学习引用规范，单图均 ≤ 1280 KiB。

| 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- |
| [graphify--src-01-hero-fastapi.png](./knowledge-graph/graphify--src-01-hero-fastapi.png) | 官方 README 与 `docs/graph-hero.png`（FastAPI 代码力导向拓扑图） | Apache-2.0 / MIT | 原样（648 KiB） |
| [graphify--src-02-demo-path.png](./knowledge-graph/graphify--src-02-demo-path.png) | 官方 README 与 `docs/demo-path.svg`（graphify path 终端最短路径高亮） | Apache-2.0 / MIT | SVG 经无头 Chrome 2× 栅格化为 PNG（208 KiB） |

### self-evolution · RSI Control 精读（[259](../../research/self-evolution/259-rsi-control.md)）

抓取基准：arXiv:2610.27735v2 HTML 版自带矢量 SVG 图件，2026-11-15 抓取并通过 Chrome headless `--headless=new` 烘焙为纯白底 PNG（RGB 无透明底、单图 ≤ 1280 KiB、无内容改动）；论文许可 arXiv.org perpetual non-exclusive license，**经用户 2026-11-15 明示指令（保留源文及高价值原图例）按例外通道入库**，署名「版权归原作者，仅作学习引用」。

| 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- |
| [rsi-control--fig1-pipeline.png](./self-evolution/rsi-control--fig1-pipeline.png) | 论文 Fig.1（rsi_control_pipeline.svg，1600×700） | 版权归原作者，仅作学习引用（用户授权 2026-11-15） | 矢量 SVG 渲染 PNG（37 KiB） |
| [rsi-control--fig2-sabotage-rates.png](./self-evolution/rsi-control--fig2-sabotage-rates.png) | 论文 Fig.2（sabotage_rates_ab_stacked.svg，1200×1400） | 同上 | 矢量 SVG 渲染 PNG（21 KiB） |
| [rsi-control--fig3-task-pairs.png](./self-evolution/rsi-control--fig3-task-pairs.png) | 论文 Fig.3（sabotage_pairs_h.svg，1600×900） | 同上 | 矢量 SVG 渲染 PNG（36 KiB） |
| [rsi-control--fig4-main-task-cost.png](./self-evolution/rsi-control--fig4-main-task-cost.png) | 论文 Fig.4（main_task_cost.svg，1600×800） | 同上 | 矢量 SVG 渲染 PNG（14 KiB） |
| [rsi-control--fig5-sandbag-case.png](./self-evolution/rsi-control--fig5-sandbag-case.png) | 论文 Fig.5（sandbag_case.svg，1600×900） | 同上 | 矢量 SVG 渲染 PNG（22 KiB） |
| [rsi-control--fig6-successor-examples.png](./self-evolution/rsi-control--fig6-successor-examples.png) | 论文 Fig.6（successor_examples.svg，1600×900） | 同上 | 矢量 SVG 渲染 PNG（24 KiB） |

### self-evolution · Rewriting Their Own Rules 精读（[263](../../research/self-evolution/263-rewriting-their-own-rules.md)）

抓取基准：arXiv 2612.36177v1（2026-12-22）TeX 源包里的矢量 PDF，2026-12-26 取。

| 文件 | 出处 | 许可 | 处理 |
| :--- | :--- | :--- | :--- |
| [rewriting-rules--fig2-example.png](./self-evolution/rewriting-rules--fig2-example.png) | 原文图 2（generated/fig_example.pdf） | CC BY 4.0 | 矢量 PDF 以 300 dpi 转 PNG、白底（2100×705，95 KiB） |

### video-production · MoneyPrinterTurbo 精读（[257](../../research/video-production/257-moneyprinterturbo.md)）

抓取基准：仓库 `harry0703/MoneyPrinterTurbo` commit `86f89116f`（2026-11-28，MIT）下 `docs/webui.jpg`、`docs/api.jpg`，即 README「界面预览」的两张截图（界面标注 v1.3.2，比所据版本旧，正文图注已写明差异）；JPG 经 `sips` 仅做格式转换，像素未改，RGB 无透明；逐图署名与 SHA 固定链接见 [257 正文](../../research/video-production/257-moneyprinterturbo.md)。

| 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- |
| [mpt--src-01-webui.png](./video-production/mpt--src-01-webui.png) | README「界面预览」第 1 张图 `docs/webui.jpg`（2550×1776，网页界面四栏设置截图，blob `6d64c116`） | MIT | JPG→PNG（828 KiB） |
| [mpt--src-02-api.png](./video-production/mpt--src-02-api.png) | README「界面预览」第 2 张图 `docs/api.jpg`（2510×1950，HTTP 接口文档页 15 个端点截图，blob `8af1670e`） | MIT | JPG→PNG（823 KiB） |
### agent-infra · Archify 精读（[259](../../research/agent-infra/259-archify.md)）

抓取基准：[tt-a1i/archify](https://github.com/tt-a1i/archify) @ `0bca221`（release v3.3.4）。图 1 采自 [archify.si/guide](https://archify.si/guide) 页面首屏（2026-12-01 以无头 Chrome 截取，页面自标 v3.3.4，站点源码在主仓库 `website/` 下）；图 2、图 3 采自仓库 `docs/assets/`。仓库与站点同为 Apache-2.0，三图均为不带透明通道的 RGB PNG，原样入库、未改内容，单图均 ≤ 1280 KiB。

| 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- |
| [archify--src-01-guide-page.png](./agent-infra/archify--src-01-guide-page.png) | archify.si/guide 页面首屏（情境输入框与三个指标：17 份配方 / 10 种图型 / 0 运行时依赖） | Apache-2.0 | 无头 Chrome 截图 1440×1500（352 KiB） |
| [archify--src-02-explainer-tls.png](./agent-infra/archify--src-02-explainer-tls.png) | 仓库 `docs/assets/explainer-tls-en.png`（README 所引一页式解答示例：首次 HTTPS 访问） | Apache-2.0 | 原样（148 KiB） |
| [archify--src-03-cache-miss-route.png](./agent-infra/archify--src-03-cache-miss-route.png) | 仓库 `docs/assets/archify-demo-route.png`（README 所引 Cache-miss sequence 示例：Web App 到 Postgres 路径高亮） | Apache-2.0 | 原样（157 KiB） |

### agent-infra · Skill Adapter 精读（[240](../../research/agent-infra/240-skill-adapter.md)）

抓取基准：arXiv:2611.17007v1 HTML 版（2026-11-12 发布，抓取日期 2026-11-15），论文题名《Skill Adapter: Personalized Modification and Online Routing of General-Purpose Skills》（Qijia Zhuang 等）。原论文基于 arXiv.org 非独占分发许可（non-exclusive license to distribute），经用户 2026-11-15 明示指令（保留信源高价值原图例与图解说明）入库，署名「arXiv:2611.17007，仅作学习引用」。单图 ≤ 1280 KiB，原样入库。

| 文件 | 出处 | 许可 | 处理 |
| --- | --- | --- | --- |
| [skill-adapter--src-01-user-requirements-influence.png](./agent-infra/skill-adapter--src-01-user-requirements-influence.png) | 论文 Figure 1（960×704，用户要求对技能选择与流程编排的影响） | arXiv:2611.17007，仅作学习引用（用户授权 2026-11-15） | 原样（157 KiB） |
| [skill-adapter--src-02-framework-architecture.png](./agent-infra/skill-adapter--src-02-framework-architecture.png) | 论文 Figure 2（4040×2088，Skill Adapter 总体系统架构与双轨 GRPO 闭环） | 同上 | 原样（936 KiB） |
| [skill-adapter--src-03-scaling-and-training.png](./agent-infra/skill-adapter--src-03-scaling-and-training.png) | 论文 Figure 3（972×328，千级技能池扩展与修改/路由双策略训练收敛曲线） | 同上 | 原样（49 KiB） |
