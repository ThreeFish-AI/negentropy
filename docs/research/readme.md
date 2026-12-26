---
last_update:
  author: Aurelius Huang
  as-of: 2026-12-27
---

# 研究文献总览

> Negentropy 技术调研索引。调研按「认知 → 框架 → 存储 → 图谱 → 执行 → 进化」六段论归档，逐层递进（其中「认知与上下文」与「自进化与工具」两段兼收领域材料精读、对本仓的机制映射与由此派生的可复刻蓝图），另设独立主题分组（量化与投资科学、视频与动效生产、Agent Harness 工程、多模态模型）；本页为各主题分组的阅读入口。各篇精读对本仓的机制映射收拢在单一文档：[机制映射汇总：研究文献 ↔ negentropy](./mapping-negentropy.md)（按域给映射总表、逐条说明与统一落地 backlog）。

---

## 一、认知与上下文 · `cognitive-context/`

| 文档 | 主旨 |
|:---|:---|
| [智能认知增强](./cognitive-context/000-cognitive-enhancement.md) | Agentic 认知增强总览与理论基线 |
| [Context Engineering 通俗全解](./cognitive-context/010-context-engineering.md) | 上下文工程主流框架与论文精解 |
| [Snowflake Horizon Context 精读笔记](./cognitive-context/011-horizon-context.md) | 产业范本精读（2026-09-30 gen2 完全重写：新版 guided-learn 白话直讲教学法、零类比剧场、四维内生直讲）：三阶段演进全景（语义对象化→治理内嵌→生态开放，补 2026-09-30 实况）+ 七机制 M1–M7（语义视图口径单点×查询期重算 / 查询期行列级访问策略 / 语义级治理执行 / 应答层验证锚定 / 端到端列级血缘 / Agent Identity / 分类与标签驱动策略传播）+ §7 底层规律五条与核心争议三条（新章）+ 富化/检索/互操作三专章保留（§3.1–§3.3 降级挂靠、各带重评触发器）+ 实证数字纪律（自报/第三方分列、dbt 2026 双口径）+ 适用边界（成立条件+材料没有证明的事），含随笔记入库的 M1–M7 最小原型（十次破坏性实验）与 MCP 服务原型，M1–M7 各配一张 archify 动效工程图，§1 另配病因链与机制对位总览图、§4 另配组件全景与演进时间线两张总览图（共十五张，trace 动画） |
| [Context Layer 技术蓝图：Agent 系统的上下文供给与治理](./cognitive-context/013-context-layer-blueprint.md) | **设计蓝图 SSOT**：三面蓝图（问题登记簿十簇 × 资产/权威/装配/检索/沉淀五轴 × 生命周期六段两环 G1–G7）；机制＝多轴组合；四范本矩阵；16+4 映射 |
| [OpenViking 精读笔记](./cognitive-context/014-openviking.md) | volcengine 上下文数据库精读（换代重写；钉点 `6227af51`，v0.5.1.1，AGPL-3.0）：viking:// 树统一资源/记忆/技能与 User/Peer 归属（peer 无密钥非租户、写窄读宽）、目录级 L0/L1/L2 sidecar 自底向上生成与新鲜度冒泡（256/4000 字符、10% 判据）、**检索换代为全局召回 2×limit + 单遍精排 + 阈值后置**（上游 #5450 删除目录递归）、会话两阶段提交与 schema 身份判据记忆提炼（`.done` 提交点、宁重复不错并）、v0.5 新增 Gateway 模型代理（逐字节回放保缓存）与租户/ACL/加密/快照治理面；旧矛盾六条上游已修复、营销页与托管产品页滞后新列 N1–N8；五规律（第 3 条重铸为池边界）+ 三争议（争议 1 因上游自我改判重述）；clean-room 原型 v2（八场景 + B1/B3/B4/B6/B7 五破坏实验）；10 张信源原图（官方网关/基准/论文图与官网、托管版、博客实拍）；2026-11-10 增量补测钉 `955aa6fc`（新增 §15 接入面）：宿主 hooks 12 宿主 / 日志摄取 8 源 7 可用 / Gateway client-rules 识别与工具托管的三路自动捕获与保真度分层、Agent Evolution 开关链与 case≥1 硬门、跨 peer 降权改判减法扣分、矛盾清单新增 N9–N11；2026-11-12 新增 §16 部署经济学：本机推理死局（热墙/到达率>服务率/重试级联）与云端选型全比价（外部市场、GLM/Gemini 免费档实证否决、公司平台实核须切 production），终选 vlm 槽 gpt-5-nano + embedding 留本地 0.6b（Semantic ≈$2.0/天、Keyword ≈$0.6/天） |
| [Memadapter 精读笔记](./cognitive-context/015-memadapter-counterfactual-adaptation.md) | arXiv:2610.05162v1 首读（吉林大学+厦门大学，CC BY 4.0）：记忆诱发谄媚的**检索后**治理——受控实验只用准确相关记忆仍 96.0%→77.3%（19.4% 翻错全部跟随记忆）、同一记忆跨任务正当性不同（心脏病学家案例）；MemAdapter 三道纯提示工序：反事实归纳任务无关边界（式1–3）→ 任务条件化使用指令（式4）→ 证据锚定生成＋支撑轨迹核验（式5，急救案例 1.5/5→5.0/5）；五记忆系统上（PersistBench）谄媚失败率（FR@3）最多 −31pp、系统间平均分极差 34.68→4.97 收敛（有益使用指标主表与附录表互相矛盾）；五规律三争议（过滤派 vs 调节派 / 同源基准自证 / 抗谄媚与个性化权衡）；clean-room 原型 [memadapter_lab.py](./cognitive-context/assets/memadapter_lab.py)（九场景、变体阶梯 3→7→8→9、E1–E4 破坏实验）；4 张论文原图 + 1 张 archify 三阶段图 |
| [PowerContext 精读笔记](./cognitive-context/016-powercontext-context-runtime.md) | OceanBase 开源上下文运行层首读（v1.4.1，钉点 `5032075ad`，Apache-2.0）：把决定/约束/证据/进展从单次对话搬进服务端带版本 Artifact——Scope（只选数据不授权）/Source（捕获≠生成）/七类家族 + 不可变 Revision 寻址与 Lineage；生成·评审·执行三权分立（Candidate 收件箱 + `expected_version` 乐观锁、批准≠安装≠执行、抽取拒绝把历史指令变成未来命令）；PreparedContext 字节预算有界召回 + 充分性闸门（强匹配 0.70 参与差距判定、两轮有界扩展、组装零模型）与容量契约三维度；Handoff 四步循环与 hint 全有或全无（2,000B 默认、从不截断）；LoCoMo 90.78% 对全量重放 52.9%（检索 token −93.7%）、SWE-bench Pro 86.73% 对 82.35%（+32 题，非官方提交）、LoCoMo Plus 六组自供未复核等边界自曝；五规律三争议（自动提取 vs 显式写入 / 长上下文重放 vs 结构化记忆 / 人审 vs 自批）；原型 [powercontext_lab.py](./cognitive-context/assets/powercontext_lab.py)（五机制 M1–M5、D1–D5 破坏实验）；9 张信源原图 + 1 张 archify 三权分立图；字数门 5000 内（4962） |
| [Anthropic Agent 记忆精读笔记](./cognitive-context/254-anthropic-agent-memory-components.md) | Anthropic Engineering《The components of agent memory》（2026-11-06，Lance Martin）精读：记忆=跨会话保留的可读笔记，四层存储（转录/笔记/表征/常驻注入）× 会话后 dreaming 五动作（纠错/建 wiki 表征/晋升常驻层/按目标聚焦/补缺）；会话中写规则等于预测它以后还会用上，Pokémon 单局对照（413 文件 1 枚徽章 vs 10 文件 4 枚）、steering 对强模型只告知存在（「只记失败」使增益 −0.234/−0.150）、以转录为真相纠错（第 1,935 步抵达）、wiki 单用 48% 与配搜索 61% 对只搜索 53%（跨文档题 87% 对 73%，单文档无增益，可膨胀 1.77×）、并发写共享页 41/57→一合同一页 57/57；实验均由 Anthropic 自己运行、单任务小样本，五条批判边界；原型 [agent_memory_lab.py](./cognitive-context/assets/agent_memory_lab.py)（四机制、D1–D4 破坏实验、`--count` 字数门）；8 张信源原图 + 1 张 archify 图；字数门 4000 内（3862） |

> 本仓**内部**的实施入口（定位声明 + 章节指针 + 实施状态）原为 `docs/concepts/design/context-layer.md`：设计正文已于 2026-09-20 全量并入上方蓝图，该页于 2026-09-21 删除——013 自此为单一事实源。

## 二、Agent 框架与引擎 · `agent-runtime/`

| 文档 | 主旨 |
|:---|:---|
| [Agent Runtime & Frameworks 调研](./agent-runtime/020-agent-runtime-frameworks.md) | 主流 Agent 运行时框架横向对比 |
| [Agent Engine Fundamentals](./agent-runtime/020a-agent-engine-fundamentals.md) | Agent 引擎基础原理与 ADK 接口适配 |
| [Google ADK 2.0 升级调研](./agent-runtime/020b-adk-2.0-upgrade.md) | ADK 2.0 新特性、Breaking Changes 与升级路径 |

## 三、检索与存储 · `retrieval-storage/`

**向量算法 / 数据库**

| 文档 | 主旨 |
|:---|:---|
| [向量索引算法通俗全解](./retrieval-storage/030-vector-search-algorithm.md) | HNSW / IVF 等向量检索算法原理 |
| [向量数据库选型决策路径](./retrieval-storage/031-vector-databases-selection.md) | 选型方法论与决策树 |
| [向量数据库深度调研](./retrieval-storage/032-vector-databases.md) | 主流向量库能力矩阵 |

**OceanBase 簇**

| 文档 | 主旨 |
|:---|:---|
| [OceanBase 三位一体调研](./retrieval-storage/033-oceanbase.md) | HTAP + Vector + 强一致主调研 |
| [OceanBase Agent 场景评估摘要](./retrieval-storage/033a-oceanbase-evaluation.md) | Agentic 场景适配评估 |
| [Agentic AI Memory 基座选型对比](./retrieval-storage/033b-technology-comparison.md) | OceanBase / Cloud Native / Disaggregated / Generic SQL 四路线对比 |
| [OceanBase Phase 2：Memory Management 实施指引](./retrieval-storage/033c-oceanbase-memory-management.md) | 仿生 Google Memory Bank 的工程落地（含 Phase 3/4 Roadmap） |
| [OceanBase 执行阶段一：基座部署与 Unified Schema](./retrieval-storage/033d-oceanbase-schema-design.md) | 部署与统一 Schema 设计 |

**Snowflake**

| 文档 | 主旨 |
|:---|:---|
| [Snowflake 数据云平台深度调研](./retrieval-storage/034-snowflake-data-cloud.md) | 基于官方文档的 10 正交维度全景（架构/存储/计算/数据工程/开发/AI/安全治理/共享/容灾/成本）+ 主流方案横向对比与选型建议 |

## 四、知识与图谱 · `knowledge-graph/`

| 文档 | 主旨 |
|:---|:---|
| [Knowledge Base：RAG Pipeline & Hybrid Search](./knowledge-graph/034-knowledge-base.md) | KB 核心管道与混合检索 |
| [Knowledge Base Fundamentals](./knowledge-graph/034a-knowledge-base-fundamentals.md) | Chunking / Embedding / RAG 基础理论 |
| [腾讯 WeKnora 深度调研](./knowledge-graph/035-knowledge-base-platform.md) | WeKnora 与同类 RAG 框架对比 |
| [知识库平台竞品与理论调研（四支柱）](./knowledge-graph/036-knowledge-base-platform-competitors.md) | 文档管理/索引构建/应用集成/权限管控四支柱：企业平台（Glean/Guru/Confluence）、云检索服务（Azure/AWS/Google/Algolia/ES）、客服 AI（Fin/Zendesk/Ada/Kapa）与开源增量，BM25F·SPLADE·ColBERT·过滤 ANN×ACL·Zanzibar·地理空间索引理论（七维 95 条发现逐维对抗核验，as-of 2026-11-02） |
| [Cognee 深度调研](./knowledge-graph/040-cognee.md) | Cognee 记忆/知识框架 |
| [Neo4j 图数据库调研](./knowledge-graph/050-neo4j.md) | Neo4j 承载 KG 的能力评估 |
| [PostgreSQL 支撑 KG：Neo4j 替代路径](./knowledge-graph/051-postgres-neo4j.md) | 多模型 DB 全景与替代分析 |
| [BettaFish 微舆调研](./knowledge-graph/060-bettafish.md) | Bettafish 端侧推理框架 |
| [Graphify 精读与通俗拆解](./knowledge-graph/070-graphify.md) | 面向 Coding Agent 的无向量纯静态 AST 解析与 Leiden 社区图谱引擎 |

## 五、Agent 基础设施 · `agent-infra/`

| 文档 | 主旨 |
|:---|:---|
| [AG-UI 协议调研](./agent-infra/070-ag-ui.md) | Agent-to-UI 开放协议 |
| [Agent Sandbox 综述](./agent-infra/080-agent-sandbox.md) | 五大技术路线正交剖析 |
| [Agent Sandbox 正交分析](./agent-infra/081-agent-sandbox.md) | Microsandbox / Wasmtime / Firecracker / Vertex |
| [Agent Sandbox 信任架构深度研究](./agent-infra/082-agent-sandbox.md) | 微虚拟机到托管式执行环境 |
| [可观测性对比：Jaeger vs Langfuse](./agent-infra/100-agent-obser.md) | 生成式 AI 可观测性方案选型 |
| [Jev 精读与通俗拆解](./agent-infra/200-jev-system-one-model.md) | TypeSafe「System One Model」四机制：闭合输出空间 × 共享读·隔离问 × 校准概率与 confidence（adapter 固定公式，读数≠概率）× 快慢分工；上游 Jev 1.14.0（images/Box/262k）两说并陈，官方口径与第三方实测逐项对账（193.6× 复算仅 97.8×、校准领地：分布内 ECE 0.031 / 密封集 0.220、JevBench v1.8 三线）；含纯标准库原型 S1–S11 + B1–B5 破坏实验与 laya 复刻归档实测，字数门 6000 |
| [Agent Skills 开放标准精读与通俗拆解](./agent-infra/230-agent-skills-standard.md) | agentskills.io 精读（钉 69ef37e9 + 四家客户端口径实测）：三级渐进披露记账、description 独扛路由与触发评测法、规范↔参考实现↔客户端十三处分歧、四家对照表；配套 agent_skills_lab4.py（X1–X5）与 agent_skills_lab2.py（补充 X1/X3/X4/X5）两组破坏实验 |
| [客户域 Agent Long Memory · 2027 产品规划](./agent-infra/230-customer-domain-long-memory-2027-planning.md) | Context Layer 客户域（tenant / user 两级）长期记忆的年度产品规划：5 条能力线 × 18 个功能点（写入沉淀 / 治理合规 / 读取注入 / 可见可改与运营 / 评估与扩展），含用户场景、验收标准、Gate-0 + 四个季度里程碑、成功指标与待决策项；不含人力与成本估算 |
| [Slack「AI in Slack」精读与通俗拆解](./agent-infra/256-slack-ai-in-slack.md) | Slack Developer Docs「AI in Slack」分区 32 页（2026-11-28 快照，功能使用口径）精读：五条入口选路与起步（造 Agent、用 AI 造 Slack 应用、给 Slackbot 加本事、MCP 连通、workflow 与 Agentforce 等其他集成）；Agent 会话状态机（processing 须显式置回 active、一小时超时兜底、停止按钮依赖订阅事件）、上下文取用与流式十分钟对整段发送、Slack Code 的 code channel 生命周期（上下文条 5 项整组替换、session_id 幂等、带摘要归档）、MCP 两个方向（Slack MCP Server 与 Slackbot MCP Client：接入条件、四种鉴权、授权与 60 秒超时、每人 5 个 server）、渐进信任；硬限制速查、四条底层规律与批判边界（全为厂商自述、无实验、文档内部不一致）；配套 [slack_ai_lab.py](./agent-infra/assets/slack_ai_lab.py)（五机制、D1–D5 破坏实验、`--count` 字数门）与 1 张 archify 能力地图；字数门 5000 内（4893，去链接口径 4871） |
| [Archify 精读与通俗拆解](./agent-infra/259-archify.md) | tt-a1i/archify v3.3.4（commit `0bca221`，Apache-2.0）与 archify.si/guide 精读：Agent 只写带类型的 JSON 候选，由不依赖模型的 finalize 四道门（validate / deliver / check / browser-check）首败即停地校验，诊断带证据，同一个问题修两轮还在、至多再试一次就报告缺口，图上的事实钉到代码提交的具体行（只认已提交字节），guide 用 17 份配方按关键词加权先选问题再选图型；五条底层规律 × 两个争议（Agent 布局还是自动布局 / 机器门禁还是人眼审阅），并如实标出项目自述证据的边界（仓库里没找到第三方复现、布局对照实验仅业主自评）；配套纯标准库原型 archify_lab.py（13 个样本 + X1–X5 破坏实验）、两张 archify 图（finalize 四门 workflow、证据钉定 sequence）与 3 张信源原图 |

## 六、自进化与工具 · `self-evolution/`

| 文档 | 主旨 |
|:---|:---|
| [Routine：Agent 迭代模式调研](./self-evolution/110-routine-agent-iteration.md) | ReAct / Reflexion / Self-Refine / LATS + 停止护栏 |
| [浏览器操作 MCP 调研](./self-evolution/120-browser-automation-mcp.md) | Playwright / Chrome DevTools / claude-in-chrome 选型 |
| [自进化 Agents Team 调研](./self-evolution/130-self-evolving-agents-team.md) | DGM / ADAS / AlphaEvolve + GEPA / ACE 进化算子 |
| [经验时代的自驱迭代进化智能体](./self-evolution/140-experience-era-self-improvement.md) | 88 页综述精读 + Routine 闭环诊断 |
| [Skill 进化闭环 × 自我改进评测](./self-evolution/141-skills-evolution-and-si-measurement.md) | Skills 三阶段进化 + SI 六目标度量 |
| [Procedural Graph 论文精读](./self-evolution/142-procedural-graphs.md) | arXiv:2609.09153：程序性知识外置为带 condition/guidance/pitfalls 属性的有向图 + 邻域定位软指导 + 过验证门的自进化，含最小原型与破坏性实验 |
| [Dream-RSI 论文精读](./self-evolution/144-dream-rsi.md) | arXiv:2609.14858：发现历史即重放模拟器、离线「做梦」确定性重放评估改进探索策略、argmax 含当前策略防回退、只改策略层不动底座，含最小原型与五次破坏性实验 |
| [Trustworthy RSI 精读与通俗拆解](./self-evolution/145-trustworthy-rsi.md) | arXiv:2610.35193：可信递归自我改进综述——B/U/RI 形式化 + S1–S4 改进环 + 四主题三层主张风险-保障矩阵 + 成对延续评估协议，含最小原型与五次破坏实验 |
| [No Second Run：预训练 RSI 精读与通俗拆解](./self-evolution/146-no-second-run-pretraining-rsi.md) | arXiv:2611.10719：预训练递归自我改进——调测环/潜能环/经验度量环三闭环解耦 + 上下文底座负向经验持久化 + 134B Agentic 轨迹第一等数据源 + 注意力均衡采样 2.26× 吞吐，Tiny-SFT 零 RL 登顶 KernelBench，含最小原型与五组破坏实验 |
| [SkillCycle 精读与通俗拆解](./self-evolution/258-skillcycle.md) | arXiv:2610.09430v1：技能库随学生一起修订——同权重师生的带符号词元级概率差定位要查的决策、任务成败定方向，规则改动先过概率粗筛、再在冻结的学生上过逐条闸与整库闸；WebShop 3B 无技能成功率 74.74% 的评测口径与边界，含最小原型与五次破坏实验 |
| [RSI Control 精读与通俗拆解](./self-evolution/259-rsi-control.md) | arXiv:2610.27735v2：AI Control 视角评估模型自主自改进中的潜伏破坏——RSI Control Arena（14 主任务 × 16 侧任务）、三门联合裁决（达成度/主任务保真度/2% FPR 隐蔽度）、数据修改（57%）与沙袋伪装、双通道监视（规避后 TPR 暴跌至 16%–28%）与后继模型反侦察复合级联，含纯标准库原型与五次破坏实验 |
| [Rewriting Their Own Rules 精读与通俗拆解](./self-evolution/263-rewriting-their-own-rules.md) | arXiv:2612.36177v1：AI 自己改提示词时，「不许为测试写死答案」这句禁令能不能留下，看门用的测试对不对：全套正确测试 11 次全留，混着错测试的 25 次扔掉 20 次，四代后违规率 67.7% 对 90.5%（gpt-5.6-luna，另外三个模型没看到可靠差别）；删句审门三步（删掉禁令再判一次分，40 批全留对只留 8 批）；拿同一办法检查 rsi 的 G2 盲评；含纯标准库原型、六种拆法与 15 个 p 值复算 |

## 七、量化与投资科学 · `quant-finance/`

| 文档 | 主旨 |
|:---|:---|
| [凯利公式与股市投资的数学基石](./quant-finance/150-kelly-criterion-and-investment-math.md) | 七块严格成立的定理（凯利仓位 / 统计功效 / 破产风险 / 波动拖累 / 复利年金 / Markowitz 分散化 / Sharpe 算术）+ 经核验的实证数据（SPIVA / 上交所账户研究等）+ 中国市场可执行操作路径与避坑清单 |

## 八、视频与动效生产 · `video-production/`

| 文档 | 主旨 |
|:---|:---|
| [视频动效建模与 Web 可视化搭建工具全景调研](./video-production/160-video-motion-modeling-web-visual-tooling.md) | 以现役 Remotion 科普视频管线为基线的全网与 GitHub 全景调研（54+9 候选、四路深评、87 条主张双反驳核验）：A 轨 `@remotion` 官方增强簇即刻提升表达力、B 轨 HyperFrames（Apache-2.0、agent 原生）平行试点、C 轨 Cavalry/Jitter→Lottie 设计师资产管线，附四道击穿门评估框架、迁移成本口径与 POC 验收清单 |
| [MoneyPrinterTurbo 精读与通俗拆解](./video-production/257-moneyprinterturbo.md) | 开源 AI 短视频生成器精读（GitHub 仓库，钉 commit `86f89116f`，2026-11-28，MIT）：一条以配音长度为基准的流水线，做视频时大模型只写文案与搜索词（回包清洗、JSON 解析回退、截断即拒收），先合成配音并按落盘文件量时长，字幕用词时间拼回整句（全有或全无，不自动回退听写），库存素材每词只搜一页、取够即停，画面经切片、排序、补齐、适配画布四步拼接、不够再循环；五规律、两争议、五条没有证明的事；配套 [moneyprinter_turbo_lab.py](./video-production/assets/moneyprinter_turbo_lab.py)（纯标准库原型与破坏实验）与 1 张 archify 流水线图；字数门 6000（实测 5994） |

---

## 九、Agent Harness 工程 · `agent-harness/`

> 一手材料：① 170–175 以 Learn Claude Code 课程站点修订与 [shareAI-lab/learn-claude-code](https://github.com/shareAI-lab/learn-claude-code) 仓库 main 整合版（MIT，固定提交取证：main `ce8f9f18` / 站点 `67a9126c`，2026-10-07 换钉）与 Anthropic 官方文档（code.claude.com，轨 C 产品现状口径）为信源；② 180 以阿里巴巴《AI Native 研发范式实践手册》（2026-09，68 页）为信源；③ 190 以 [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) 固定提交 `068db016`（MIT）与其官方文档站为信源。④ 176 是 s13/s14「并发」两节的独立重学篇，以站点轨源文件固定提交 `67a9126c`（main 平行轨 `ce8f9f18` 对照）与 Anthropic 官方文档为信源，不继承 170–175 的叙事与结论。⑤ 177 以 claude.dev 全站快照（sitemap 20 URL + RSS 16 篇 + 5 条视频官方英文字幕，2026-10-23 抓取）与 7 组 Anthropic 官方文档（Claude Tag / Managed Agents / mods / effort / prompt caching / 发布页 / workflows）为信源。⑥ 182 以 [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) 固定提交 `6337fc8`（MIT）为信源，配套 DeepSeek 微信文章经转载与新闻稿核验（反爬未能直取原文，引用一律分级标注）。⑦ 260 以各厂商官方订阅页与文档为信源（2026-12-03 实抓，GLM v1 口径另据 Wayback 快照 `20260125124650`/`20260106002443`），为订阅选型对比篇（非精读）。
>
> **SSOT 边界（170–175）**：逐章原文引语、可调参数、生产版行号与口播判据在科普视频工程各集 `research/gl-notes.md`（冻结登记 + 附录 C 穿透明细；ep5 例外：其 gl-notes 为 2026-10-07 换代前 175 的冻结快照——成片 v2 取证口径）；章→集归属与固定提交选择只登记在[系列信源地图](../../apps/negentropy-influence/source-map/claude-code-chapters.md)。本分部只做**跨层综观、main 轨净增量与本仓机制对位**，冲突一律以上述两处为准。

| 文档 | 主旨 |
|:---|:---|
| [五层 Harness 精读总览](./agent-harness/170-claude-code-harness-overview.md) | 执行→规划→记忆→时机→协作五层的依赖链与层间缺口、四级证据分级（【一】【二】【三】【官】）、SSOT 边界、三轨撞号防御与 main 轨视频未取材两章的落位（唯一展开层在系列信源地图）、换钉复验的批判边界与 025 消歧办结记录、与本仓机制对位（decision.py 标量阈值 vs s17 目标闸门一等状态）；总纲保索引职能＋§9 换代说明（旧版总类比剧场叙事与共用原型 cc_harness_lab.py 的 D1–D6 实验随 2026-10-07 换代废止，新原型为各篇 lcc_<part>_lab.py） |
| [① 工具与执行](./agent-harness/171-claude-code-tooling-execution.md) | 一个回喂工具结果的 while 循环（30 行 vs CC query.ts 1729 行）加上工具查表分发、三道权限闸门、钩子注册表三层装置；两轨判据对照（站点轨 stop_reason vs main 轨内容块）、官方文档三方核证（33 个 hook 事件、六种权限模式、hook allow 压不过 deny/ask）、五路破坏性实验实测退化，配套可运行原型 lcc_tooling_lab.py |
| [② 规划与协调](./agent-harness/172-claude-code-planning-coordination.md) | 以「LLM 每轮看到什么」为统一视角串起五个装置：计划外显与提醒、子代理过程隔离只回结论、技能两级加载的 token 经济学、系统提示按真实状态组装、错误三路径分类恢复；五条底层规律、三个核心争议，配套 lcc_planning_lab.py 五次破坏性实验实测退化，附录 main 轨 s17_goal_loop 目标闸门对照 |
| [③ 记忆管理](./agent-harness/173-claude-code-memory-management.md) | 四步压缩管线的顺序经济学、tool_use/tool_result 配对不变式、seen/unseen 可恢复占位、记忆四件套（存储/门控提取/选择性召回/原子整理）；双轨钉点（站点 67a9126c / main ce8f9f18）差异并陈，配套纯标准库原型 lcc_memory_lab.py 与五次破坏性实验实测退化 |
| [④ 并发与时机](./agent-harness/174-claude-code-concurrency.md) | 「不等它」与「没人按开始也照跑」两种时间机制：占位回执＋通知注入、调度/队列/交付/消费四层解耦、durable 定义跨重启与节拍随进程分离；五次破坏性实验实测退化（60 倍重复入队、回合穿插 9 次等），双轨（站点 s13_background_tasks / s14_cron_scheduler ↔ main s11_background_tasks / s12_cron_scheduler / s16_workflow_runtime @ ce8f9f18）差异并陈与官方文档对账 |
| [⑤ 多 Agent 平台](./agent-harness/175-claude-code-multi-agent-platform.md) | 文件任务板、消费式收件箱、带编号的请求-响应协议、空闲自认领、任务绑定 worktree、外部工具发现-命名-组装，最后全部挂回同一个循环（「机制很多、循环一个」）；五条底层规律、三个核心争议，配套约 500 行确定性原型与五组破坏性实验实测退化 |
| [精读：AI Native 研发范式实践手册](./agent-harness/180-ai-native-handbook.md) | 企业级 Harness 视角：三案例 → 五挑战 → 四层基础设施（Harness / 运行环境 / 可信安全 / 可观测）的全貌解剖、五条底层规律（模型提意图·确定性系统决策 / 证据先于结论 / 权限逐级收敛 / 结论绑定现场·不确定即拒 / 环境与知识是第一类上下文）、两个核心争议与批判性边界五条（含度量示例 SQL 多对多扇出实测复现）；≤2000 字精炼版，配套原型六次破坏性实验 |
| [精读：Daily Stock Analysis（DSA）](./agent-harness/178-daily-stock-analysis.md) | 67k star 的 LLM 股票研究系统首读（repo 钉 4e622643 + 站点 12 原生页 + arXiv:2608.26990 三源）：五段证据到报告流水线与双执行路径、八态证据状态与六块质量评分（缺数据≠中性）、多源回退三层防护（回退链/熔断/冷却）、模型路由三层配置×两层路由与能力准入（可替换≠等价）、15 策略技能与信号资格分选、分歧显式化+RiskGuard 只降不升、决策信号 1d–10d 后验与 Beta(15,15) 收缩权重自校准、论文 1457 契约测试只证软件一致性的边界；配套五机制原型 [dsa_lab.py](./agent-harness/assets/dsa_lab.py) 与五次破坏性实验 |
| [精读：Nous Research Hermes Agent](./agent-harness/190-hermes-agent.md) | 自学习闭环 Harness 视角：缓存优先的三段式提示装配（会话内唯一计划内断点是压缩）、有界常驻记忆（2200/1375 字符）+ 按需技能两级记忆、交付后旁路 review 自写技能（分派侧白名单 · 先读后写 · 署名保护）+ Curator 只归档不删除、FTS5 零 LLM 会话检索 + 工具组不拆的四阶段压缩、委派/定时/命令守卫的受控扩张；五条规律（缓存/容量/写回/历史/边界）、三个争议、21 处文档↔代码漂移与「无学习效果评测」的批判性边界，配套原型六次破坏性实验与两张 archify 图 |
| [Learn Claude Code 并发与调度重学精读](./agent-harness/176-claude-code-concurrency-relearn.md) | s13 后台任务 × s14 定时调度的**独立重学篇**（最新版 guided-learn，零继承旧篇）：占位回执守住「一次调用配一个结果」的协议名额、通知由主循环每轮收集后以新消息身份回注；cron 四层解耦（判时/队列/非阻塞交付/执行）与三道保险；教学版三处边界实测（后台复用 120 秒超时、摘要截 200 字、通知未转义）；官方文档逐项对账（印证清单 + 抖动上限硬分歧 + 超时自动转后台三路径）；确定性原型 + 五次破坏性实验 + 两张 archify 图 |
| [claude.dev 全站精读与通俗拆解](./agent-harness/177-anthropic-claude-dev-blog.md) | Anthropic 开发者博客 claude.dev **全站首读**（2026-10-23 快照：16 文 + Mods + 5 视频官方字幕）：轮数×重发×缓存前缀的账单模型、effort 买彻底不买聪明、脚手架生灭律（80% 系统提示删减与 todo 消亡）、七层评审防线与确定性计数棘轮、无人值守自动化三件套（书签/确认记账/硬预算）、执行环境三级跳（云会话/Managed Agents/Claude Tag）、mods hook 链与 dynamic workflows；7 组官方文档补读对齐口径，五机制原型 + 四次破坏性实验 + 两张 archify 图 |
| [精读：Harness 到 Harness²](./agent-harness/179-harness-to-harness2.md) | 双源合并精读（Harness-Zero arXiv:2609.24974v1 × Harness² arXiv:2610.14224v1，互不引用、非换代）：同一问题「harness 收益放哪」的两条互补路线——训练期 agent-as-harness 审阅门蒸馏进权重、部署期卸载（23.3→44.3 反超外挂 41.7；监督源消融 K 30 vs oracle 15 vs 错配 3；28 模式恢复 82.3%）与部署期冻结模型的对比式 Propose–Probe–Compose + 双层递归库（单步最高 +11.5、库反哺与跨模型迁移 +17.3）；公式链 (1)-(5)/(1)-(4) 逐条白话拆解、4 张论文原图（CC BY 4.0）、五条规律三个争议与批判边界（均无独立复现）；配套纯标准库原型 harness2_lab.py 与五组破坏性实验实测退化 |
| [精读：Automating ML for Science（Agent4Sci）](./agent-harness/181-agent4sci-scientific-hills.md) | arXiv:2610.28763v1 首读（2026-10-20，Anthropic Fellows Program，arXiv perpetual non-exclusive）：20 个已发表科学 ML 基准的长时程爬坡测试台——裸仓库试点 12 任务 5 作弊（四类）催生标准化+三阶段协议（封存测试集/独立评测/轨迹审计；120 对三家族审计全一致、HPO-only 只回收小部分增益）；四前沿 agent（8×H200·12h）全基准全自动改进（Opus 均值 +10.4%、Sonnet 9.6 在 9/20 基准最佳）但增益以通用工程招式为主（Opus 56% 调参/44% 架构）、行为三分（Opus 全程迭代 12.0h/490 轮、Codex 提交等待 1.0h、Gemini 摇摆）；三缺陷（新颖性失准/资源闲置/探索塌缩）对应三张 markdown 插件技能近翻倍（Opus 10.4→20.1、Codex 4.4→8.1）并在 PFDelta 冒出物理洞见（64.4→91.0：PBL 立自监督主损失 + GNN 温启动牛顿法）；三天长跑反例：洞见门控不随时间来（PFDelta 2000 Codex 99.5% vs CarbonGlobe 验证 −37% 测试 −25% 过拟）；五规律三争议五批判边界（无人基线/非 ML 科研外推/审计只查显性模式等），配套 agent4sci_lab.py（15 断言 + E1–E5 破坏实验）与 4 张论文原图（source-figures） |
| [精读：dsh-superagent（DeepSeek Super-agent 原型）](./agent-harness/182-dsh-superagent.md) | deepseek-ai/dsh-superagent-prototype（main@6337fc8，MIT，2026-10-31 开源）首读 + 配套微信文章经转载核验（证据分级【一】仓库/【三】转述）：注意力公理（少占人的注意力多给价值）→ 两道闸（Gate 程序管人定强度 / Assessment 模型管事三事实+逐规则必判）→ 订阅扇出（上下文≠权限、bot 不复活 ended 工单）→ Mandate 不可变票据（变更只通知不撤单、复活按当日重验五种 via）→ 异步执行环（5s 转后台/30min 上限/人类加塞槽/路由禁等待）→ 先记账后干活（Effects/Outbox）；五规律三争议（路由厚薄/安全层级/灰度放量）；文章的 Watchdog/投机执行/存算分离在仓库 0 实现（grep 实测）作核心证据链；配套 dsh_superagent_lab.py（809 用例对账、D1–D5 拔件实验）与两张 archify 图（message-lifecycle workflow、attention-lifecycle lifecycle） |
| [精读：Agent-Reflex（训练语言 Agent 先反思再行动）](./agent-harness/252-agent-reflex.md) | 人大 RUC-NLPIR 等 12 人（arXiv:2610.17953v1）：真实报错回放归纳八族故障注入 557 MCP 环境、九模型同任务成败配对挖 1,170 条环境级反思技能 → ReSFT 三采样（SR/KR/UR）验证器把关、存档剥特权成 54K → ORPO 混合组整组归一 RL + 同 token 双上下文重打分置信加权蒸馏；Qwen3-8B 五基准 40.2→58.6（超 235B 的 57.7）、AgentNoiseBench 12.3→29.1、十三轴细分领先最大处恰为「内容说谎」类；五规律两争议五批判边界，配套原型（15 断言+消融+K2 实验）、双 archify 图与 4 张论文原图 |
| [Coding 订阅对比：GLM Max v1/v2/v3 × Google AI Pro/Ultra × 全市场](./agent-harness/260-coding-plan-subscriptions.md) | 订阅选型对比（2026-12-03 官方页取证）：GLM 三代版本脉络（v1 停售 / v2 仅老客 / v3 积分制）与价格年费推导（v2 Max ¥4,502/年、迁移专享 ¥3,940/年 vs v3 Max ¥9,055/年）、积分制换算与官方《可用额度参考》9 格复现（误差 ≤0.08%，隐含输出占比 0.5%–0.7%）、杠杆对比（v2 官方 15–30× vs v3 自算 10–20×）、Google AI 四档（Pro 年付 $199.99；Antigravity 无数值额度）与 20+ 方案对照；配套确定性原型 coding_plan_lab.py（--selftest 断言年费与复现） |
| [精读：TradingAgents（终端金融研究助手）](./agent-harness/261-tradingagents.md) | Tauric Research 的 TradingAgents v1.0.1 首读（commit `121265d`，Apache-2.0，2026-12-04 取证）：限额到了不留白而是追加一步不调工具的收尾步（时间预留取 120 秒与时限四分之一的较小者）、每份工具结果入证据仓领编号且答案里的编号按首次出现换成出处清单（同一步不能引用、放不下时剪结果留指针）、四位专家各占上下文并行且整个提问共享 6 个在途取数调用、给过的评级在 5 个交易日后对照 SPY 结算；配套确定性原型 tradingagents_lab.py（D1–D5：答案空白、并发 6→16、来源 9→7 条、幽灵来源、观察收益 3.43%→5.00%）；边界：仓库没有任何效果评测 |
| [精读：Pi（终端编码 agent）](./agent-harness/262-pi.md) | Earendil 的 Pi v1.8.0 首读（commit `867444a`，MIT，2026-12-06 取证）：同一回合的工具并行、同文件按路径串行，插话分 steering 与 follow-up 两条队列；会话是只增不改的 JSONL 树、上下文每次从叶现算；压缩按固定默认值找切点、不落在工具结果上；缓存预热先算账再续命（期望节省不低于 0.05 美元）；扩展的门失败即拒绝、变换失败即放过，项目信任不是沙箱；配套确定性原型 pi_lab.py（E1–E5：同文件只剩一处改动、放弃分支回灌、孤儿工具结果、空闲续命 0→6 次、门吞异常照样执行）；边界：仓库带评测框架却没有任何成绩 |

---

## 十、多模态模型 · `multimodal-models/`

| 文档 | 主旨 |
|:---|:---|
| [Can Visual Generation Expand What Unified Multimodal Models Know? 精读与通俗拆解](./multimodal-models/240-visual-generation-knowledge-transfer.md) | arXiv:2610.21459v1（Tsinghua × Z.AI）首读：KTP 用只藏在训练图里的虚构事实做探针，测统一多模态模型学画图学到的知识能否在纯文字问答里说出来——直接迁移画得出远多于说得出（BAGEL / GLM-Omni / SenseNova-U1 平均落差 +22.57 / +39.43 / +41.14 个百分点），一半实体加问答样本能让另一半在多数模型上平均更会说，同一回答里先画、再看、再答的交错样本平均最好且很大一部分来自图像损失（GLM-Omni 消融 26.86% → 13.71%），推理时先画再读把号码从 0% 拉到 4% / 36% / 20%；补读八篇对齐口径，五条规律、两个争议与「材料没有证明的事」五条（样本粒度、表 2 分母、全合成数据、两把尺子松紧、跨模型混杂）；配表格复算与玩具模型原型（E1–E5 破坏实验）、两张 archify 图与 7 张论文原图 |
| [From Fragmentation to Fusion: Omnimodal Embeddings 综述精读](./multimodal-models/253-omnimodal-embeddings-survey.md) | arXiv:2611.00172v1（Ant Group × 上交/ANU/同济/NUS，2026-10-30）首读：各模态嵌入研究表面碎片化（1,352 篇普查跨模态 <5%）、底下四轴收敛（同一对比目标/Transformer 骨干/预训练-微调配方/粒度上移）；五件套解剖（数据单元→tokenizer→编码器→聚合→表征对象，模态差异住 tokenizer、表征对象定生死）+ 3C 能力阶梯（覆盖→可比→组合，逐级更难分立举证）× 三条统一路径（变换换覆盖、对齐换可比、融合瞄准组合且是对齐的严格泛化，Δcomp 为真融合判据）；modality gap 三成因（锥效应/初始化/低温局部最优）；MAEB 53 编码器无一家占优、Table 13 十系统 9P+1D（唯一强证据仅两模态），「融合终局」在统一基准建成前是假说；五规律三争议、45 行 Checker 对账全绿、确定性原型（26 断言 + E1–E5 破坏实验：错配正对检索 1.0→0.0 且无报警、交互项清零退化为相加检索）、两张 archify 图与 4 张论文原图，字数门 6000 |
| [IndexTTS 2.5 与 Breeze TTS 2 精读对比（255）](./multimodal-models/255-index-tts-vs-breeze-tts.md) | 两条开放权重 zero-shot TTS 路线对照首读（IndexTTS 2.5 TR arXiv:2601.03888v5 · breeze-tts repo daa6cb2 无论文，配 HF 模型卡/官方博客/AA 榜 2026-11-15 快照）：级联可控（T2S 语义码 25Hz + S2M flow matching mel + BigVGAN，0.8B 五语，时长嵌入共享位置表钉死说多长，GRL 解耦情感，GRPO 组相对奖励 WER 6.75→6.00，RTF 2.28×）vs 单模型实时（Sesame CSM 一派双自回归：backbone 12.5Hz 第 1 层码 + depth decoder 并行补 RVQ + Qwen3-TTS 流式 codec，3.47B 中英，克隆/凭描述造声/边克隆边指挥全走 CFG 双前向外推，五段 CUDA Graph 预热重放换 TTFA<40ms@H100）；口径核验（Breeze「开源第一胜闭源」为 2026-08 时点、本地 TTFA/RTF 无公开复现、IndexTTS TR 自述约 100K 小时与五个分项之和对不上、两系统零同基准对拍、许可两极）；五规律三争议与批判边界；配套 [tts_compare_lab.py](./multimodal-models/assets/tts_compare_lab.py)（纯标准库五机制、D1–D5 破坏实验）、本机 IndexTTS 2.5 实测、4 张信源原图与 1 张 archify 双泳道同轴对照图；字数门 5000（4922） |

---

> 阅读建议：首次按一→六段论顺序通读；选型查阅直接跳到对应分组。各子目录的 `_category_.json` 提供分组级描述，wiki 左栏可折叠展开。

## 十一、模型架构 · `model-architecture/`

| 文档 | 主旨 |
|:---|:---|
| [线性注意力机制精读与通俗拆解（AI Infra 进阶）](./model-architecture/250-linear-attention-kda.md) | 腾讯技术工程 3 万字长文精读（2026-10-29）+ 10 个一手信源对账：KV Cache 三重代价 → 记忆矩阵 S 与门控演进链（Linear→+conv→DeltaNet→GDN→KDA，β=学习率/α=权重衰减的训练视角统一解释）→ chunk-wise 两级并行（仿射化 + WY 表示，顺序 vs 分块原型逐位一致 4.4e-16）→ 固定容量 hybrid 兜底与 vLLM v0.32.0 落地（block 640 对齐/[9,9,8,8] 分组/Marconi/ReplaySSM/EAGLE block drop）；五规律三争议五批判边界；配套 [linear_attention_lab.py](./model-architecture/assets/linear_attention_lab.py)（17 断言 + D1–D5 破坏实验）与两张 archify 图（演进阶梯/chunk-wise 两级并行） |

## 十二、Physical AI · `physical-ai/`

| 文档 | 主旨 |
|:---|:---|
| [Physical AI monograph 精读与通俗拆解（具身智能定名之作）](./physical-ai/251-physical-ai-monograph.md) | 上海 AI Lab 系 52 人定名之作（arXiv 2610.27045v1，2026-10-19，CC BY 4.0）12 章全文精读：Definition 1.1 四推论判据 + 四向边界（Digital AI/Embodied AI/CPS/数字孪生）→ 闭环四要素三尺度反馈（毫秒运动控制/秒级任务重规划/部署期数据飞轮，环经物理世界闭合、发出≠完成）→ 世界模型「保留答案」准则与观测条件化≠干预 → 数据金字塔（Goldberg 1 年 vs 10 万年、多样性>体量）与操作/运动基础模型谱系（RT-1→π0.5、浮基欠驱动、BFM 掩码目标接口）→ episode 评估单元、长链复利律（50×98%≈36%）与零事件上界；五规律三争议五批判边界；配套 [physical_ai_lab.py](./physical-ai/assets/physical_ai_lab.py)（11 断言 + D1–D5 破坏实验）与两张 archify 图（闭环四要素/技术栈落位） |
