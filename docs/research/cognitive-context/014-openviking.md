---
sidebar_position: 7
title: "OpenViking 精读笔记"
description: "volcengine/OpenViking（v0.5.10，AGPL-3.0 核心 / Apache-2.0 外围）架构精读：viking:// 目录树与 User/Peer 归属、目录级 L0/L1/L2 与单遍精排、四路接入与会话两阶段提交、Gateway 代理与生产治理面、DolphinBench/LoCoMo 实证及 clean-room 破坏性实验。"
last_update:
  author: Aurelius Huang
  as-of: 2026-12-22
---

# OpenViking 精读笔记

> [volcengine/OpenViking](https://github.com/volcengine/OpenViking)（"One filesystem for everything an agent knows"）技术精读。核心机制锚定至深度代码走查基线（`6227af51` / `955aa6fc`），并同步对齐至最新稳定版 **v0.5.10**（`99824bb`，2026-12-17）。核心服务端为 **AGPL-3.0**，SDK、插件、框架集成与 CLI 已统一为 **Apache-2.0**（#8783）。配套 clean-room 验证原型见 [`assets/openviking_lab.py`](./assets/openviking_lab.py)，机制映射见 [OpenViking ↔ negentropy 映射汇总](../mapping-negentropy.md)。

**一句话定位**：OpenViking 是一个把 Agent 的**资源（Resources）、记忆（Memories）、技能（Skills）**统一装进一棵 `viking://` 虚拟目录树的开源上下文数据库——入库自底向上生成目录级 L0/L1 摘要，检索采用全局向量召回加单遍可选精排，会话结束后按身份判据将对话提炼回写到 `user/peer` 子树，并通过插件或 Gateway 模型反代零改造接入各类 Agent。

<details><summary>读前须知：证据分级与代码缩写</summary>

- **裁决口径**：文档与代码冲突时以代码为准；营销页或旧文档滞后项收录于 §6.2 矛盾清单。
- **证据分级**：【一】代码实测或仓内原型可复现；【二】官方文档、Release Note 与博客陈述；【三】厂商自报基准与营销表述。
- **常用缩写**：`HR` = `openviking/retrieve/hierarchical_retriever.py`；`SP` = `storage/queuefs/semantic_processor.py`；`SS` = `session/session.py`；`NS` = `openviking/core/namespace.py`；`GW` = `openviking_gateway/*`。

</details>

## 1. 定位与架构全貌

### 1.1 要解决的核心问题

当前 Agent 的记忆、文档与技能分散在不同存储与 prompt 里，跨工具、跨会话即丢失（【二】）。单靠平铺向量检索会随语料膨胀而区分度下降，且重排模型救不回未进入候选池的证据；同时摘要与记忆属于派生物，缺乏保鲜机制与提交点就会迅速腐化。OpenViking 由此提出六条设计规格：

| 设计规格 | 工程含义 | 对应模块 |
| --- | --- | --- |
| **可寻址** | 所有上下文挂入统一路径树，位置即类型 | `viking://` 命名空间（§2） |
| **可归属** | 拆分「数据属主」与「交互对象」两个正交维度 | User / Peer 模型（§2） |
| **可分层** | 先读一句话摘要，再看导览，最后按需读全文 | 目录级 L0/L1/L2 与冒泡（§3.1） |
| **可检索** | 全局向量扩池召回 + 可选单遍精排 + 预算装配 | 单遍精排与六域装配（§3.2） |
| **可回写** | 会话先落事实归档，再异步提炼与身份合并 | 四路接入与两阶段提交（§4） |
| **可治理** | 多人共用场景下的代理接入、权限、加密与回放 | Gateway 与治理面（§5） |

**边界**：OpenViking 不是通用文件系统（上传内容会被解析为 AI-ready 数据，默认不保留原文件）；生态上除自托管开源版外，已有火山引擎与 BytePlus（亚太 Johor）托管云、跨平台 **OpenViking Desktop**（v1.0.47）与 **SuperAgent**（0.5.8 preview），以及应用层 `ov compile`（VikingBot 将树上材料再加工成 wiki/图谱/日报，非核心服务器机制，本篇不展开）。

### 1.2 一树三相三面与因果脉络

换代后的整体架构可收束为**一棵树、三个相、三个面**：`viking://` 树居中；**编目相**（写）、**检索相**（读）、**记忆相**（回写）绕树运行；外围挂载**网关面**（零插件代理接入）、**治理面**（租户/ACL/加密/快照）与**编译面**（VikingBot 应用层）。

![OpenViking 全貌：一棵树、三个相与三个面（暗色）](../../assets/architecture/cognitive-context/openviking--panorama-dark.png)
*图 1 · 架构全貌：`viking://` 三空间居中，编目 / 检索 / 记忆三相构成写、读、回写闭环，外围为网关、治理与编译（虚线）三面。图源：[.mmd](../../assets/mermaid/cognitive-context/openviking--panorama.mmd) · [HTML](../../assets/architecture/cognitive-context/openviking--panorama.html)*

![OpenViking 因果脉络链：观察、归因、六条设计规格、一树五路径机制与三层证据闭环（暗色）](../../assets/architecture/cognitive-context/openviking--causal-chain-dark.png)
*图 2 · 因果脉络链：痛点归因 → 六条设计规格 → 树上五条执行路径 → 三层证据闭环（厂商自报、上游自我修正、本仓破坏性实验）。其中读路径的「递归撤回 #5450」是上游自我修正的关键证据。图源：[.mmd](../../assets/mermaid/cognitive-context/openviking--causal-chain.mmd) · [HTML](../../assets/architecture/cognitive-context/openviking--causal-chain.html)*

## 2. 寻址与归属：`viking://` 树与 User/Peer 模型

### 2.1 三空间与位置推导

`visible_roots()` 恒返回三个可见根（【一】`NS:180`）：`viking://resources`（账户内共享资源）、`viking://agent`（服务侧技能空间，仅认 `skills`）、`viking://user/{uid}`（个人私域空间）。**上下文类型完全由 URI 路径结构推导，而非内容标签或名称子串**：
- `user/{uid}` 下：`memories/**` → memory、`skills/**` → skill、`resources/**` → resource；保留段含 `peers/{peer}/`（内容段只认 `memories|resources`）、`privacy/`（敏感值存储）与 `sessions/`（会话归档，类型属 resource）。
- 两个典型反例：`viking://resources/memories/x` 仍是 resource；`viking://user/{uid}/peers/{peer}/skills/x` 不命中 peer 内容段，同样回落为 resource。（注：仓内遗留的 `Context._derive_category` 仍存在子串匹配，可作反面教具。）
- `~` 仅在请求边界展开为 `viking://user/{uid}`，带着 `~` 进入底层解析器会 fail-closed 报错；`viking://user/<保留段>` 无 uid 简写已被全面拒绝。

![OpenViking 一棵树：viking:// 根、三个空间与 peers 子树（暗色）](../../assets/architecture/cognitive-context/openviking--uri-scope-tree-dark.png)
*图 3 · 三空间与 `peers` 子树：类型由路径结构推导，`peers/{peer}` 为 `user` 空间内的一等子树（无密钥、非租户），遵循写窄读宽。图源：[.mmd](../../assets/mermaid/cognitive-context/openviking--uri-scope-tree.mmd) · [HTML](../../assets/architecture/cognitive-context/openviking--uri-scope-tree.html)*

![OpenViking 三空间命名地图：visible_roots 三个可见根与 user 保留段（暗色）](../../assets/architecture/cognitive-context/openviking--namespace-dark.png)
*图 4 · 三空间命名地图：`visible_roots()` 三个根与 `user` 下 `peers` / `privacy` / `sessions` 保留段的边界。图源：[.mmd](../../assets/mermaid/cognitive-context/openviking--namespace.mmd) · [HTML](../../assets/architecture/cognitive-context/openviking--namespace.html)*

### 2.2 User/Peer 归属模型与写窄读宽

OpenViking 将归属拆为三个正交层：**Account 是租户边界，User 是数据属主，Peer 是 User 空间内的交互对象**（例如客服机器人是 User，每位来访客户是 Peer）。Peer 没有密钥、不参与认证、不是独立租户，避免了早期「为每个客户发独立账号与密钥」或「滥用 `agent_id` 混装客户」两条弯路（【二】）。

![信源原图 1：引入 peer 之前，服务型 Agent 替多个外部对象记忆的两条弯路](../../assets/source-figures/cognitive-context/openviking--src-01-old-model-pain.png)
*信源原图 1 · 引入 Peer 前的两条弯路：左为每客户建 user 发 key 的密钥管理爆炸，右为硬塞 `agent_id` 导致的语义混乱。来源：博客 [5] Figure 2。*

**核心运转纪律**：
- **主键由位置算出**：向量记录 ID 为 `md5("{account_id}:{seed_uri}")`，同一位置的 L0/L1/L2 记录分别追加 `/.abstract.md` 与 `/.overview.md` 后各自哈希共存；因此 `mv` 改路径必然重算主键并同步向量索引。URI 到存储层做纯前缀替换（`/local/{account_id}/{rest}`），单段超 255 字节追加 sha256 前 8 位。
- **写窄读宽**：写入时钉定归属 Peer（插件默认按 git origin 推导 workspace peer，非 git 目录落 user 空间）；读侧默认 `peer_scope=all` 允许跨 Peer 广搜，跨 Peer 命中按类别**减法扣分**（events/entities 扣 0.1、其余扣 0.02，rerank 后保留，【一】）并随行返回来源（provenance），显式指定 `actor_peer` 时对其他 Peer 硬隔离。

| 阶段 | 落位 / 动作（以 `support-bot` 接待 `customer-alice` 为例） | 关键语义 |
| --- | --- | --- |
| 1. 引用与归档 | 制度读 `resources/policies/...`；对话同步写入 `user/support-bot/sessions/{sid}/messages.jsonl` | `sessions` 是保留段，原文归档属 **resource**（事实层） |
| 2. 异步提炼 | 提炼出偏好卡落入 `user/support-bot/peers/customer-alice/memories/preferences/花生过敏.md` | 写窄：钉定归属 Peer，不污染 User 根记忆 |
| 3. 索引与检索 | 按 `md5(account:uri)` 生成 L0/L1/L2 三条向量主键；下次检索以 `actor_peer=customer-alice` 优先命中 | 读宽可跨 Peer 召回，但跨 Peer 扣分且携带来源 |

![信源原图 2：火山引擎托管版架构图，user 空间内共享 resources 与 peer 独享 resources 的隔离](../../assets/source-figures/cognitive-context/openviking--src-02-user-peer-isolation.png)
*信源原图 2 · 托管版视角下的 User/Peer 资源隔离：`user/resources` 团队共享，`peer` 下资源各自独享。来源：火山引擎产品页 [11]。*

![信源原图 3：官方 Agent Hub 上下文目录面板，一个 user 下按 peer 分出多棵记忆子树](../../assets/source-figures/cognitive-context/openviking--src-03-peer-memory-tree.png)
*信源原图 3 · Agent Hub 实拍：同一 User 下按区分大小写的 Peer ID 分出多棵子树，`events` 按年/月/日路径落位（截图早于 #3346，当时 `skills`/`tools` 记忆目录尚未默认关闭）。来源：博客 [10] Figure 3。*

## 3. 编目与检索：目录级 L0/L1/L2 与单遍精排

### 3.1 编目相：目录级 L0/L1/L2 与新鲜度冒泡

为控制读取侧 token 预算，OpenViking 将摘要挂在**目录**而非单文件上，形成三层渐进加载：L0（`.abstract.md`，一句话标签）、L1（`.overview.md`，导览页）、L2（原始全文）。

![OpenViking 编目相：资源入库到目录级 L0/L1 的自底向上流水线（暗色）](../../assets/architecture/cognitive-context/openviking--ingest-phase-dark.png)
*图 5 · 编目相写路径：Parser 切分（无 LLM）→ 写入存储 → 异步语义队列自底向上生成 L1/L0 → 嵌入队列向量化（此后可检）→ 新鲜度冒泡。图源：[.mmd](../../assets/mermaid/cognitive-context/openviking--ingest-phase.mmd) · [HTML](../../assets/architecture/cognitive-context/openviking--ingest-phase.html)*

- **体量与生成成本（【一】）**：上限均为**字符软上限**——L0 `abstract_max_chars=256`、L1 `overview_max_chars=4000`，按句界截断（首句超长则整句保留）。目录 L1 由「直接文件摘要 + 直接子目录 L0」（子项 >32 时确定性等距采样）调 1 次 LLM 汇总；**L0 从 L1 首段零 LLM 裁出**。文件自身的摘要写入该文件 L2 向量记录的 `abstract` 标量（精排的直接输入），v0.5.9 起对文件 URI 调 `abstract()` 直接返回该 L2 标量，不再回退父目录 `.abstract.md`（#9247）。一次入库总成本约 `非代码文件数 + 目录数` 次 LLM 调用。
- **新鲜度冒泡与写保护**：子目录 L0 内容指纹未变则 NOOP；变化时上报父目录——父目录无基线或子项 ≤32 立即刷新，否则累计 `pending/total ≥ 0.10` 触发刷新（祖先刷新会重摘要采样到的兄弟文件，构成深层小改的成本放大点）。公共 API 禁止直接覆写 `.abstract.md`/`.overview.md`；`processing_mode="vectors_only"` 导入跳过语义阶段，陈旧摘要不会自动重生；v0.5.10 起 `parse_mode="none"` 支持直接导入预解析文档 ZIP 并保留原目录结构（#9338）。

![OpenViking 目录级 L0/L1/L2 分层与生成链（暗色）](../../assets/architecture/cognitive-context/openviking--tiering-l0-l1-l2-dark.png)
*图 6 · L0/L1/L2 生成链：叶子文件先摘要 → 汇总目录 L1 → 零 LLM 裁出 L0 → 各自入向量索引。图源：[.mmd](../../assets/mermaid/cognitive-context/openviking--tiering-l0-l1-l2.mmd) · [HTML](../../assets/architecture/cognitive-context/openviking--tiering-l0-l1-l2.html)*

![信源原图 4：火山引擎托管版架构图，代码仓入库后逐文件标注 L0/L1/L2，Coding Agent 按需渐进加载](../../assets/source-figures/cognitive-context/openviking--src-04-l0l1-progressive-loading.png)
*信源原图 4 · 托管版代码仓渐进加载示意（开源钉点 L0 实际为 `.abstract.md` 而非图中 `_overview1.md`）。来源：火山引擎产品页 [11]。*

![OpenViking 新鲜度冒泡漏斗（暗色）](../../assets/architecture/cognitive-context/openviking--freshness-bubbling-dark.png)
*图 7 · 新鲜度冒泡漏斗：L0 digest 变化才上报，子项 >32 时按 10% 变更阈值触发父目录刷新。图源：[.mmd](../../assets/mermaid/cognitive-context/openviking--freshness-bubbling.mmd) · [HTML](../../assets/architecture/cognitive-context/openviking--freshness-bubbling.html)*

### 3.2 检索相：全局召回 + 单遍精排 + 六域装配

v0.5 前 OpenViking 主打「目录递归下钻 + 父分传播 + 收敛刹车」；**#5450 将目录递归整套删除**，目录从「排序导航门」降级为「路径前缀过滤器」（类名 `HierarchicalRetriever` 保留，但已无递归）。热度加权（hotness）亦已移除。

![OpenViking 检索相：全局召回、单遍精排与六域装配（暗色）](../../assets/architecture/cognitive-context/openviking--retrieval-phase-dark.png)
*图 8 · 检索相读路径：`find()` 固定平铺；`search()` 仅在配置了 rerank 时进入 THINKING 档（扩池 2×limit → 去重 → 单遍精排 → 阈值后置），否则退化为平铺向量检索。图源：[.mmd](../../assets/mermaid/cognitive-context/openviking--retrieval-phase.mmd) · [HTML](../../assets/architecture/cognitive-context/openviking--retrieval-phase.html)*

1. **两档真实语义与默认态**：`find()` 恒为 QUICK；`search()` 仅在存在可用 rerank 客户端时自动启用 THINKING。**默认部署不配 rerank，意味着所有检索入口默认都是平铺向量检索**。
2. **意图分析**：`search()` 在有会话上下文时，将「会话摘要 + 最近 5 条消息 + 当前查询」交给 `query_planner`（未配回落 `vlm`）拆分为 `skill` / `resource` / `memory` 三类 typed query，各自独立检索后**直接拼接，不去重也不跨查询归一分数**。
3. **单遍精排四步（`HR:209-267`）**：① 全局向量召回（附 scope/权限/level 过滤），THINKING 档扩池至 `2 × limit`；② 按 URI 去重（同 URI 多层记录留高分者）；③ 单遍 rerank，仅读取候选的 `abstract` 字段；④ **分数阈值后置**（默认 `> 0.1`），避免精排前误杀向量分偏低的正确证据；rerank 异常时回退向量分。
4. **池边界风险**：第 `2×limit+1` 名之外的证据永远无法被精排看到，「早剪不可逆」的风险从旧版的目录入口转移到了候选池边界（见 §6.3 B7 实验）。
5. **扩展检索与配额装配**：支持关键词 BM25 召回（需远程 VikingDB）、图片多模态向量查询（跳过文本 rerank、默认查 L2）、事件记忆时间衰减保护，以及 `find`/`search` 返回索引级文件 `size` 字段（v0.5.10 #9340）。`search(mode="context")` 取代已弃用的 `/recall`，默认预算 1600 token，按六类配额（chat 预设 `events:3 / entities:3 / preferences:1 / experiences:1 / resources:1 / skills:1`，未用满名额由其他类补足，v0.5.10 支持通过账号级 `viking://system/strategy/search/context_quotas.json` 自定义，#9349），遵循「先薄后厚、放不下则降档不截断」与 `.recall_log.json` 跨轮去重。
6. **分数尺度与可追溯性**：本地纯稠密余弦分已映射至 `[0, 1]`，但混合检索/时间衰减/精排会改变尺度，升级部署需重校阈值。`ThinkingTrace` 虽留在 SDK 类型层但主路径不再写入，实际可追溯信息为 `query_plan` + `provenance` + telemetry 日志。

![OpenViking 检索相意图分析：typed query 拆单与拼接（暗色）](../../assets/architecture/cognitive-context/openviking--intent-typed-queries-dark.png)
*图 9 · 意图分析：有会话时拆单为多条 typed query 独立检索并直接拼接。图源：[.mmd](../../assets/mermaid/cognitive-context/openviking--intent-typed-queries.mmd) · [HTML](../../assets/architecture/cognitive-context/openviking--intent-typed-queries.html)*

## 4. 记忆与接入：四路捕获、两阶段提交与身份提炼

### 4.1 接入面：四条推送路径与落点

**OpenViking 不从任何 Agent 侧主动拉取上下文，全部由客户端推送**，共四条路径，保真度逐层分化（【一】）：

| 接入路径 | 触发方式 | 工具调用保真度 | 宿主约束 |
| --- | --- | --- | --- |
| **宿主 Hooks 插件**（共享库单流程 + 薄宿主，覆盖 15+ 编码 Agent） | SessionStart 注入骨架、UserPromptSubmit 调 `search(mode=context)`、Stop 批量捕获；20k tokens / 8 turns 或 PreCompact/SessionEnd 提交 | 多数宿主保留完整 `tool` part；少数宿主（TRAE/ZCode/Kimi/CodeBuddy）仅文本 | 需逐机安装（`install.sh` / Windows `install.ps1`），失败项落本地 pending 队列重放 |
| **日志摄取**（`openviking-server ingest`） | 手动 CLI，约 5s 轮询 | **全丢**：仅留纯文本，tool-only 轮次整条丢弃 | 免改宿主，须跑在日志所在机 |
| **Gateway 反代**（§5.1） | 每个模型请求自动拦截，滞后一轮保存 | 成对保存工具调用与结果 | 任意可改 Base URL 与 Key 的客户端 |
| **显式 API / MCP** | 手动调用 `add_resource` / `add_skill` / `remember` / `ov mcps add` | 自定义 | 通用；知识、Rules 与工具目录走此路径 |

**关键落点与缺口**：
- 服务端对消息追加**不去重**，幂等依赖客户端游标与队列；v0.5.9 起文件读写支持基于毫秒级 `timestamp_version` 的 **CAS 条件写入**（#9075），防并发覆盖。
- 工具注册与实时上下文（Tool Catalog / Live Context）已落地于 `agent/tools` 与 `~/tools`（需 `ov mcps add` 手动同步，读时直调上游 MCP）；Rules（Beta）编排已并入统一 Compile API（#9514）；**Agent 身份层**与**结构化指标口径（Semantic Layer）**仍无一等建模，Excel/CSV 仅转 Markdown 表、`.sqlite/.db` 直接忽略。

### 4.2 会话两阶段提交

会话结束时，系统将「事实归档」与「派生物提炼」彻底解耦，确保提炼失败不污染对话事实，重试不重复产出记忆：

![OpenViking 记忆相：会话两阶段提交状态机（暗色）](../../assets/architecture/cognitive-context/openviking--session-commit-two-phase-dark.png)
*图 10 · 会话两阶段提交：Phase 1 路径锁下同步落 `messages.jsonl`（事实层）→ Phase 2 出队异步提炼记忆 → 成功才最后写 `.done`（提交点）。`.failed.json` 为终态不自动重试。图源：[.mmd](../../assets/mermaid/cognitive-context/openviking--session-commit-two-phase.mmd) · [HTML](../../assets/architecture/cognitive-context/openviking--session-commit-two-phase.html)*

- **Phase 1（同步归档）**：在路径锁下写入 `messages.jsonl`（附 `preparing → ready` 与 `messages_sha256` 快照），锁外发布任务并立即返回 `task_id`。
- **Phase 2（异步提炼与提交点）**：出队执行长期记忆提炼，成功才在最后写 `.done` 作为幂等提交点；`.failed.json` 为终态（不自动重试、不回滚已写记忆，支持 `retry_archive` 人工重投）；前驱归档到达终态（`.done` 或 `.failed.json`）即放行后续批次。
- **默认开关**：Working Memory（归档概览）默认关闭，按次 `enable_working_memory: true` 开启；服务端 auto-commit 默认关闭（开启后默认 150k pending tokens / 100 条消息 / 86,400s 空闲），插件侧普遍按 20k tokens 全量归档（`keep_recent_count: 0`）。

### 4.3 身份判据与记忆演进

提炼协议（v3）一次输出原子写集（`create/set`、字段级补丁或折叠独有事实后的 `delete`），保留「写前必读」护栏。合并决策的核心原则是**相似只提名，身份字段定同一**：

![OpenViking 记忆身份判据：相似提名与字段裁决（暗色）](../../assets/architecture/cognitive-context/openviking--memory-identity-dark.png)
*图 11 · 身份判据：先跨类型向量预取 top-5 提名候选，再由各类型 schema 的 `filename_template` 确定性生成 URI，把「是否同一条记忆」降维为「文件名是否相同」——宁可重复、不可错并。图源：[.mmd](../../assets/mermaid/cognitive-context/openviking--memory-identity.mmd) · [HTML](../../assets/architecture/cognitive-context/openviking--memory-identity.html)*

- **确定性 URI 模板**：`preferences` = `{user}/{topic}.md`、`entities` = `{category}/{name}.md`、`events` = `{年/月/日}/{event_name}.md`、`profile`/`identity`/`soul` 为固定单文件。同一主题的偏好无论改口多少次都落同一张卡，变更记录入 `memory_diff.json`（仅供多批次内部合并，无对外回滚 API）。
- **记忆类型与 Agent Evolution**：内置 11 类中 `tools`/`skills` 默认禁用；`cases` → `trajectories` → `experiences` 构成的 **Agent Evolution 闭环默认关闭**（`agent_evolution.enabled=false` 时仅剔除这三类，普通记忆照常提炼；开启后需主抽取产出 `case ≥ 1` 才触发后续链，且每 commit 增加约 3 段 LLM 调用）；会话自动抽技能（`session_skill_extraction_enabled`）同样默认关闭。
- **原地整合**：`ov compile --skill memory` 直接在服务端框架上对存量记忆做去重/合并/拆分/压缩；注意**部分成功任务仍标 `completed`**，调用方必须检查 `errors` 字段。

## 5. 代理与治理：Gateway 与生产级多租户底座

### 5.1 Gateway：零插件模型代理

对于只能配置 Base URL 与 API Key 的客户端，Gateway（`openviking_gateway/`）作为模型 API 反向代理，原生透传 Anthropic Messages、OpenAI Chat Completions 与 Responses 三种协议（不做协议转换）。若检测到请求已带插件标记（`X-OpenViking-Plugin` 头或插件上下文块），网关自动退让为纯透传，避免双边重复采集。

![OpenViking 网关面：五步一轮的模型代理（暗色）](../../assets/architecture/cognitive-context/openviking--gateway-proxy-dark.png)
*图 12 · Gateway 五步一轮：识别会话 → 逐字节回放记忆 → 新消息召回（超时 2s 放行）→ 转发上游 → 滞后保存（下一轮到达或 10 分钟静默 / 20k tokens 提交）。图源：[.mmd](../../assets/mermaid/cognitive-context/openviking--gateway-proxy.mmd) · [HTML](../../assets/architecture/cognitive-context/openviking--gateway-proxy.html)*

- **逐字节回放保缓存**：召回内容附在最新用户消息尾部，后续轮次将历史注入块**逐字节原样放回原位**，从而保住模型服务商的 prompt cache 与 Claude thinking 签名。默认预算：单消息召回 1600 token、单窗口上限 30k、开场档案 4000、窗口占用达 90% 时由同模型压缩摘要（上限 8000）；默认请求体上限已提升至 **256 MiB**（#8790）。
- **工具代理与安全边界**：网关可在回复中代执行 `openviking_*` MCP 工具，使纯聊天客户端获得 agentic 能力。**代执行绕过客户端权限审批**，因此默认只启用只读工具，写/删类工具须管理员显式勾选；v0.5.10 已将开源版 MCP 工具从 28 个精简为 **18 个**（`rm` 替代 `forget`、新增 `mv`，移除管理与隐私类工具，#9399）。
- **密钥封存与生产加固（v0.5.7–v0.5.10）**：新增 Fail-Closed **密钥封存（`seal_secrets`）**，请求发往上游前将敏感凭据替换为 `{{ov_privacy:...}}`，工具调用返回前还原，无法封存直接拒绝转发；新增可选上游故障转移（#8681）、按次费用估算（#8682）与 `X-OpenViking-Session-Prefix`（#9339）；凭证冲突直接 401，`X-OpenViking-Context` 仅允许调低限制（#9385）。状态层（management + kernel）支持本地 SQLite 或 **Redis 多副本 + 独立 Helm chart**；直连 Claude 订阅 token 恒拒，上游服务商仍可见全部未封存输入。

![信源原图 5：OpenViking 官方图，一轮对话里网关的五步与提示缓存前缀对比](../../assets/source-figures/cognitive-context/openviking--src-05-gateway-one-turn.png)
*信源原图 5 · 网关四泳道与缓存命中对比：逐字节放回时整段前文命中缓存，缺失则从注入点起全价重算。来源：仓库 `docs/images/gateway/one-turn.zh.svg` [1]。*

![信源原图 6：OpenViking 官方图，开启工具后一条回复里的隐藏工具循环](../../assets/source-figures/cognitive-context/openviking--src-06-gateway-tool-loop.png)
*信源原图 6 · 网关隐藏工具循环：红标处即官方明示的安全边界——代执行不经客户端确认，而 Bash 等宿主工具仍交回客户端审批。来源：仓库 `docs/images/gateway/tool-loop.zh.svg` [1]。*

![信源原图 7：OpenViking 官方图，网关的嵌入与独立两种运行形态及数据边界](../../assets/source-figures/cognitive-context/openviking--src-07-gateway-topology.png)
*信源原图 7 · 嵌入（:1933）与独立（:1935）两种部署形态：核心不可用时对话照常无记忆，网关不可用则链路全断。来源：仓库 `docs/images/gateway/architecture.zh.svg` [1]。*

### 5.2 治理面：多租户、加密、快照与统一元数据存储

![OpenViking 治理面：谁能进、谁能看、加密、敏感值、回放与打包六层（暗色）](../../assets/architecture/cognitive-context/openviking--governance-layers-dark.png)
*图 13 · 治理面六层：租户角色 → ACL → 信封加密 → 隐私占位 → Git 快照 → OVPack 备份与多写。图源：[.mmd](../../assets/mermaid/cognitive-context/openviking--governance-layers.mmd) · [HTML](../../assets/architecture/cognitive-context/openviking--governance-layers.html)*

- **租户与认证**：三角色 ROOT（`api_key` 模式下不能读租户业务数据）/ ADMIN / USER；认证支持 `api_key`（推荐）、`trusted`（须配 root key）、`dev`（仅 localhost）。OIDC 已禁用对称签名算法（仅允许 `RS*`/`ES*`/`PS*`/`EdDSA`）。
- **ACL**：面向账户内共享 `viking://resources`，**默认关闭**；权限掩码内嵌向量记录随检索过滤，变更异步生效，不纳入快照版本。
- **静态加密与隐私**：Root/Account/File 三层信封（HKDF-SHA256 派生账户钥，AES-256-GCM 加密文件，魔数 `OVE1`），仅保护新写文件，**不覆盖向量库、日志与导出包**。Skill 入库经 VLM 抽取密钥替换为 `{{ov_privacy:...}}`；会话侧新敏感值自动发现在代码中禁用，仅替换已登记项。
- **快照与统一元数据存储**：每账户在 Rust RAGFS 内嵌逻辑 Git 仓库（`.ovgit`），`restore` 采用**前向提交**（不可改写历史），不含 ACL 与向量索引。v0.5.10 新增统一 **`storage.meta_store`**（支持 `sqlite` / `mysql` / `postgres` / `http`，弃用独立 `*_store` 与 `file` 后端，附 File→SQLite 离线迁移脚本，#9515），并彻底移除目录 TTL 功能（#9473）。
- **备份与多写**：v0.5.10 新增 **ROOT 全量备份/恢复**（`ov backup --full --sudo` / `/api/v1/admin/full-backup`，覆盖全账号数据、向量、ACL 与 MCP 注册，不含 API Key）；账号级 HTTP backup/restore 限单活跃管理员调用。OVPack ZIP **非加密格式**且全量包可含外部服务密钥。多写存储 V2 中 primary 为唯一事实源，异步复制崩溃可能丢单条事件，需从 primary 重建。

## 6. 实证、矛盾与破坏性实验

### 6.1 厂商自报基准与论文关联（【三】）

除 DolphinBench 公开提交待合并排行榜外，其余历史基准均缺乏分模块消融实验。

| 基准 | 关键结果 | 读数限定 |
| --- | --- | --- |
| **DolphinBench**（新头条，2026-12） | **475/600（79.2%）** vs Hermes 内置记忆 394/600（65.7%）；中位耗时 **33.6s** | 统一 Hermes Agent 0.21.0 + GPT 5.6 Luna + 官方 grader（仅替换记忆层）；完整记录已提交官方待合并 |
| **LoCoMo**（历史基准） | OpenClaw 24.20% → 82.08%（token 392.6M → 37.4M，−90.5%）；对比 Mem0 56.62% / SuperMemory 42.99% / 百炼 39.55% | 测于 v0.3.22（删递归前）；单一 doubao judge 判分偏宽；百炼 token（35.2M）低于 OV |
| **tau2-bench** | Retail 70.94% → 77.81%；Airline 54.38% → 66.25% | 经验记忆场景，无消融 |
| **HotpotQA / 单轮 RAG 五集均值** | HotpotQA OV 91.0% vs LightRAG 89.0%；**单轮 RAG 均值 OV 66.87% vs LightRAG 76.00%（−9.13pp）** | **自报中唯一负向结果仍在**：建库便宜、响应快（0.19s vs 9.19s），但单轮均值不敌图 RAG |
| **ClawWork / FinanceBench** | ClawWork 净收入 \$2,270 → \$3,844，token 1,030.3K → 872.4K/h（实为 −15.3%，博客卡片误写 −22.8%）；FinanceBench 轮次 13.5 → 5.6 | ClawWork 无公开脚本；FinanceBench 未报准确率 |

![信源原图 8：OpenViking README 基准图，LoCoMo 三组与 tau2-bench 两组接入前后对比](../../assets/source-figures/cognitive-context/openviking--src-08-readme-benchmark.png)
*信源原图 8 · 历史 README 基准图（v0.3.22，早于 #5450）：展示 LoCoMo 与 tau2-bench 胜项，未列单轮 RAG 负向结果与竞品 token 对比。来源：仓库 `docs/images/benchmark-dark.svg` [1]。*

**三篇关联论文**：VikingMem（VLDB 2026）、TrieHI（ICDE）、VikingRAG（投递中）。官方称核心机制已并入或部分开源，但均无并入前后消融：开源 `DirIndex` 为查询期递归收集位图，不同于 TrieHI 论文的写时物化子树 ID 集合；开源合并策略仅落地 `patch/replace/sum/immutable`，不包含 VikingMem 论文中的 `MAX/AVG/COUNT/TIME_COMPRESS` 与事件→实体聚合表达式。

![信源原图 9：VikingMem 论文的事件/实体 schema 与内置合并算子](../../assets/source-figures/cognitive-context/openviking--src-09-vikingmem-schema.png)
*信源原图 9 · VikingMem 论文的完整事件/实体聚合 schema（商业系统设计，开源版仅落地 YAML `filename_template` 与 4 种基础合并算子）。来源：arXiv:2605.29640v3 [6] Figure 1。*

### 6.2 现存主要口径矛盾

| # | 宣称 / 文档口径 | 实际代码或数据实况 |
| --- | --- | --- |
| N1 | 官网 product 页仍标 L0/L1 为「~100 / ~2k tokens」且保留「层级/递归检索」流程卡 | 代码为 **256 / 4000 字符**；目录递归已于 #5450 删除（同页导语与配图自相矛盾） |
| N6 | 火山引擎托管版产品页仍以「目录递归检索、层层定位」为主卖点 | 开源主干已删除目录递归（托管版闭源实现未核验，仅记口径差异） |
| N7 | 官网首页图表标 Hermes+OV 为 82.26%、称输入 Token「最高下降 63%」 | 博客与 README 为 82.86%；同页 OpenClaw token 从 392.6M 降至 37.4M 已降 90.5%，自相矛盾 |
| N11 | 文档称 pi takeover 默认开、Claude Code 压缩模型为 sonnet、agent-plugins 含 4 个 skill | 代码实况为 takeover 默认关、压缩默认 haiku、skills 实为 7 个 |

![信源原图 10：官网 product 页实拍，三层结构仍写 token 口径，检索节导语已改为全局召回而流程卡仍叫层级检索](../../assets/source-figures/cognitive-context/openviking--src-10-product-retrieval-claims.png)
*信源原图 10 · 官网 product 页实拍（N1 证据）：上半沿用旧 token 口径，下半导语已改为全局召回但流程卡仍标「层级检索与重排」。来源：`openviking.ai/product` [9]。*

<details><summary>已修复或次要矛盾存档（N2/N3/N4/N5/N8/N9/N10）</summary>

- **N3（已修复）**：docs changelog 曾停在 v0.4.9，现已随文档架构重构（#9323）恢复同步至 2026-12。
- **N10（已演进）**：原文档称 22 个 MCP 工具、代码实为 27 个；v0.5.10（#9399）已将开源 MCP 统一精简为 18 个。
- **N2/N4/N5/N8/N9**：AGFS 与 RAGFS 命名混用、教育页集成清单不同步、企业版权限页与开源交付状态差异、`agent/tools` 文档仍标 planned 但代码已实现 Tool Catalog。

</details>

### 6.3 动手实验：clean-room 五次破坏性验证

配套原型 [`assets/openviking_lab.py`](./assets/openviking_lab.py)（纯标准库 clean-room 实现，不含上游 AGPL 代码）复现核心链路并执行五项破坏性实验（正常基线：THINKING `recall@3 = 1.00`，QUICK `0.75`）：

```bash
uv run --no-project python docs/research/cognitive-context/assets/openviking_lab.py --selftest
uv run --no-project python docs/research/cognitive-context/assets/openviking_lab.py --break B7  # 可选 B1,B3,B4,B6,B7
```

| 实验 | 破坏操作 | 实测退化 | 工程教训 |
| --- | --- | --- | --- |
| **B1 拔掉摘要** | 置空 refund 子树 `abstract` | THINKING `recall@3` 1.00 → **0.50**（退款查询空手）；QUICK 不变 | 精排判断力全押在 `abstract` 质量上（上游对空摘要跳过精排保向量分，真实退化为失去甄别力） |
| **B3 关闭身份判据** | 记忆文件名混入 session ID | 偏好卡 1 张 → **3 张矛盾并存** | 没有确定性身份字段，长期记忆必然自相矛盾 |
| **B4 关闭冒泡** | 祖先目录不刷新 L0 | 祖先 L0 过期，**逐层浏览致盲**（全局检索仍可兜底） | 冒泡喂的是目录浏览地图，而非全局向量兜底 |
| **B6 去掉 `.done`** | 重投不查提交点 | 事件卡 1 张 → **2 张重复** | 至少一次投递下缺提交点，`add_only` 记忆必然翻倍 |
| **B7 收缩候选池** | 候选池 `2× → 1×` | THINKING `recall@3` 1.00 → **0.75**（第 6 名正确文档锁死池外） | 池边界是换代后新的「早剪不可逆」天花板 |

![OpenViking 五次破坏性实验矩阵（暗色）](../../assets/architecture/cognitive-context/openviking--lab-break-matrix-dark.png)
*图 14 · 五次破坏性实验矩阵：摘要质量（B1↔B7）、身份与提交点双保险（B3↔B6）、派生物保鲜（B4↔B6）三条工程纪律。图源：[.mmd](../../assets/mermaid/cognitive-context/openviking--lab-break-matrix.mmd) · [HTML](../../assets/architecture/cognitive-context/openviking--lab-break-matrix.html)*

<details><summary>原型 S1–S7 实测日志摘录</summary>

```text
── S1 寻址：viking://resources/memories/x.md → resource；peers/*/skills/x.md → resource；sessions/*/messages.jsonl → resource
── S2 编目：64 份文档、67 个目录，LLM 调用 131 次（文件 1 + 目录 1，L0 零次）；L0≤256、L1≤4000
── S3 检索：QUICK recall@3 = 0.75（误召废弃样板）；THINKING recall@3 = 1.00（池 19 条、精排将第 6 名翻至第 1）
── S4 冒泡：MARK_PENDING 1/40 → 3/40，达 4/40 (0.100) 触发 REFRESH_NOW
── S5 身份：三次偏好变更合并为 1 张卡，memory_diff 记录 before/after
── S6 幂等：重投 s1 → skipped=True，LLM 调用不变，事件卡仍 1 张
── S7 Peer：写窄（alice/bob 各落各树），读宽带 provenance
```

</details>

## 7. 底层规律、适用边界与本仓映射

### 7.1 五条底层规律与三个核心争议

| # | 规律 | 核心命题 | 正反证据 |
| --- | --- | --- | --- |
| 1 | **位置即语义** | 路径决定类型、归属与可见性，减少内容解析歧义 | URI 结构分类 + `peers` 一等子树；反例：遗留 `_derive_category` 子串匹配 |
| 2 | **先付小钱看摘要** | 渐进加载省读取成本，但摘要错旧会误导导航与精排 | 目录 L0/L1 + 降档不截断；反例：B1 精排致盲、B4 浏览致盲 |
| 3 | **精排只能在池内救** | 召回定生死、精排定名次，池外证据不可挽救 | `2×limit` 扩池 + 阈值后置；反例：B7 收缩池后正确文档锁死池外 |
| 4 | **相似不等于同一** | 向量相似只提名，schema 身份字段裁决是否合并 | 确定性 `filename_template` + 宁可重复不可错并；反例：B3 矛盾卡并存 |
| 5 | **派生物须保鲜且有提交点** | 摘要、记忆与快照都是派生视图，须有刷新阈值与幂等提交点 | 10% 冒泡、`.done` 最后写、前向快照；反例：B4/B6 |

**三个未决争议**：
1. **目录在检索中的角色**：#5450 实质上是层级派主动撤回「目录导航门」，回归「目录仅做范围过滤 + 寻址」；但树形组织在单轮 RAG 均值上仍输给 LightRAG（−9.13pp）。
2. **LLM 摘要当索引的 ROI**：写路径放大（每目录 1 次 LLM + 冒泡重摘要兄弟文件）与 10% 阈值下的陈旧窗口，决定了该架构只在**读多写少**场景划算。
3. **基准可信度**：DolphinBench 补齐了统一基线与官方 grader 的短板，但整套架构各组件（分层、精排、记忆提炼、网关）的独立贡献仍无消融数据。

### 7.2 适用边界与「材料未证明的事」

- **适用工况**：面向「跨工具、跨会话记忆中枢」的自托管或团队部署；单服务器单写者最稳，多副本需接受多写 V2 异步复制可能丢事件与 `meta_store` 迁至 SQLite/SQL/HTTP 的运维前提。
- **部署经济学经验（工程边界）**：本机无风扇消费级设备跑全量语义抽取极易撞上「到达率 > 服务率」死局（多模态文本预算折半 + 热墙 + 单车道超时级联）；生产推荐 **VLM 槽走云端经济档（Semantic 全量约 \$2–3/天）+ Embedding 槽留本地轻量模型**。详细本机实测与平台比价已拆出至内部运维笔记 [`openviking-deployment-economics.md`](../../.agents/openviking-deployment-economics.md)。
- **五个关键未证明项**：
  1. **缺消融**：无法拆解分层、精排、记忆与网关各自的真实增益；
  2. **非开箱即头条**：rerank、Working Memory、ACL、auto-commit、Agent Evolution、网关写工具与密钥封存**默认全部关闭**；
  3. **非强一致数据库**：无跨存储原子事务，加密不覆盖向量/日志/导出包，快照不含 ACL 与向量；
  4. **非即时长期记忆**：记忆在 commit 后异步提炼，刚说的话不承诺立即可被长期召回；
  5. **无一等业务指标与结构化数据摄入**：指标口径与数据库表结构仍需外接 MCP Live Context。

### 7.3 与本仓的关联

- 机制对位与增量判定见 [OpenViking ↔ negentropy 机制映射汇总](../mapping-negentropy.md)（OV 域）；
- 架构蓝图参见 [013 Context Layer 蓝图](./013-context-layer-blueprint.md)（其引用的提交点与身份判据对应本文 **§4.2 / §4.3**）；
- 技能规范先例见 [Agent Skills 规范精读](../agent-infra/230-agent-skills-standard.md)；早期科普视频（基于 #5450 删递归前的旧架构）见 [OpenViking 篇](../../../apps/negentropy-influence/episodes/context-layer/openviking/README.md)。

<details><summary>版本演进对账（14a7b81 → 6227af51 → 955aa6fc → v0.5.10）</summary>

- **14a7b81 → 6227af51（v0.5.1.1）**：#5450 删除目录递归与父分传播，检索换代为 `2×limit` 扩池 + 单遍精排；新增 Gateway 模型代理；User/Peer 一等化；Working Memory 默认关闭。
- **6227af51 → 955aa6fc**：跨 Peer 降权实核为减法扣分（0.1/0.02）；Phase 2 前驱放宽至到达终态并增 `retry_archive`；明确 Agent Evolution 开关链与 `case ≥ 1` 硬门；Gateway 支持 Redis/Helm。
- **955aa6fc → v0.5.10（2026-12-17）**：外围 SDK/插件/CLI 统一 Apache-2.0；开源 MCP 精简至 18 工具；Gateway 新增 Fail-Closed `seal_secrets`、256 MiB 限制与上游 failover；新增统一 `storage.meta_store`、ROOT 全量备份、CAS 条件写入、文件级 `abstract()` 直读与账号级 `context_quotas.json`；移除目录 TTL；README 头条基准切换为 DolphinBench；发布 Desktop 与 BytePlus 托管版。

</details>

## 参考

[1] Volcano Engine Viking Team, "OpenViking," GitHub Repository (`v0.5.10`, `99824bb`; 深度走查基线 `6227af51` / `955aa6fc`), Dec. 2026. https://github.com/volcengine/OpenViking
[2] OpenViking Team, "OpenViking Documentation & Changelog," docs.openviking.ai, Dec. 2026. https://docs.openviking.ai/
[3] OpenViking Team, "OpenViking Benchmark Results," blog, May 2026. https://blog.openviking.ai/post/openviking-benchmark-results/
[4] maojia, "The Database Paradigm for Context Engineering" & "Inside the Context Database Architecture," blog, Mar./Oct. 2026. https://blog.openviking.ai/
[5] qin-ctx, "OpenViking User / Peer: Separating Data Owners From Interaction Objects," blog, Jun. 2026. https://blog.openviking.ai/post/openviking-user-peer-model/
[6] J. Fu *et al.*, "VikingMem: A Memory Base Management System for Stateful LLM-based Applications," arXiv:2605.29640 (VLDB 2026).
[7] "Directory-Aware Query and Maintenance in Vector Databases (TrieHI)," arXiv:2606.16903 (ICDE).
[8] "VikingRAG," arXiv:2609.11390, 2026.
[9] OpenViking Team, "OpenViking Product," openviking.ai. https://openviking.ai/product
[10] tosaki & Alice, "Agent Swarms Don't Lack Scale — They Lack Memory," blog, Jul. 2026. https://blog.openviking.ai/post/agent-swarm-memory/
[11] Volcano Engine, "OpenViking Context," Product Page. https://www.volcengine.com/product/openviking-service
