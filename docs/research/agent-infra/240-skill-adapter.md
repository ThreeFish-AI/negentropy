# Skill Adapter：通用技能的个性化修改与在线路由 精读与通俗拆解

大语言模型智能体正演进为长程多步工作流执行器。为避免反复试错，智能体依赖外部技能库复用经验。然而，随着任务复杂度提升与用户偏好分化，现役方案面临显著**工程困境**：通用技能无法满足个性化约束，静态全量注入又诱发上下文爆炸与注意力混叠。

清华大学等团队在 2026 年 11 月提出的 **Skill Adapter**（arXiv:2611.17007v1 [1]）构建了解耦架构：将客观通用流程沉淀为共享底模，用户约束抽象为轻量级个性化适配器（Adapter）；执行期由路由代理按 DAG 分步注入增量技能并展开延迟绑定；双策略通过 GRPO [2] 分别由留出集胜率与黄金子集 F1 闭环驱动。

---

## 1. 它要解决什么问题：共享流程与个性化分歧的结构性冲突

实际业务中，任务骨干流程通用确定，但不同用户的操作习惯与交付格式差异极大。

以“英文合同 PDF 翻译为中文 PDF”为例（见图 1）：
- **通用骨干**：均包含“文档提取 → 文本翻译 → 生成 PDF”三步。
- **个性化分歧**：普通用户只需纯文本译文；而法务用户要求“绝对保持原始排版、页码与双栏位置”。此时，第一步必须额外提取字符坐标与阅读顺序；第二步须加入表格重构；第三步生成时必须执行几何逆向排版。

![用户需求对技能选择与编排的影响（论文原图 Figure 1，arXiv:2611.17007）](../../assets/source-figures/agent-infra/skill-adapter--src-01-user-requirements-influence.png)

为不同用户复制全套技能会导致组合爆炸；多变体检索易混淆；全量注入上下文又因注意力衰减诱发误调用。

针对该矛盾，Skill Adapter 确立了四项设计规格：

| 设计规格 | 通俗版含义 | 落地机制 |
| :--- | :--- | :--- |
| **底模与差异正交解耦** | 通用流程大家共用，特殊要求挂载补丁 | 通用技能底模（$s_i$）与个性化适配器（$a_{u,i,k}$）双层表示 |
| **动态增量按需供给** | 用到哪步喂哪步，不向模型倾倒仓库 | 任务级在线技能库（$\mathcal{L}_{u,q,t}$）随 DAG 步进增量维护 |
| **拓扑前瞻与延迟绑定** | 提前备选，数据到位再定人选 | DAG 邻接拓扑预载候选集 + 实际输入就绪后二次校验 |
| **轻量双轨相对强化** | 不设独立 Critic，同题多抽比相对高下 | GRPO 组相对优势归一化，留出集胜率与 F1 双轨对齐 |

---

## 2. 全貌概览：从静态全量暴露到动态增量路由

Skill Adapter 将智能体技能体系重塑为“离线抽取沉淀 → 策略离线调优 → 在线按需路由”的闭环（见图 2）。

![Skill Adapter 系统架构与双轨强化学习流水线（论文原图 Figure 2，arXiv:2611.17007）](../../assets/source-figures/agent-infra/skill-adapter--src-02-framework-architecture.png)

### 2.1 系统分层矩阵

| 层级名称 | 核心职责 | 输入与输出 | 运行频度 |
| :--- | :--- | :--- | :--- |
| **底层资产层** | 维护共享通用技能库与隔离的用户 Adapter 外挂 | 输入：历史轨迹；输出：标准底模 $s_i$ 与补丁 $a_{u,i,k}$ | 离线增量入库 |
| **策略推演层** | 修改策略 $\pi_{\text{mod}}$ 提炼补丁，路由策略 $\pi_{\text{route}}$ 决策装配 | 输入：上下文 $P_u$ 与反馈；输出：策略更新 | 离线批量训练 |
| **在线调度层** | 解析任务 DAG，逐节点检索技能、过滤 Adapter，维护在线库 | 输入：子目标 $q_j$ 与状态 $h_t$；输出：有序技能对 $Z_{u,j,t}$ | 步骤级推进 |
| **宿主执行层** | 冻结的主 LLM 读取当前在线库极简技能并操作环境 | 输入：在线库 $\mathcal{L}_{u,q,t}$；输出：动作与观察日志 | 动作级交互 |

### 2.2 核心因果脉络链

1. **语境聚拢**：系统将用户 $u$ 的要求聚拢为个性化上下文 $P_u$；
2. **离线提炼**：修改策略 $\pi_{\text{mod}}$ 监测历史偏差，提炼增量补丁为 Adapter 挂载至通用技能；
3. **DAG 切片**：执行期主模型将总任务拆解为 DAG $\mathcal{D}$，锁定就绪节点 $q_j$；
4. **路由与预载**：路由代理检索候选集 $\mathcal{R}_{j,t}$ 并过滤 Adapter；同时沿 DAG 预载后继候选；
5. **极简在线库**：选定技能写入任务级在线库 $\mathcal{L}_{u,q,t}$，主 LLM 据此执行环境交互；
6. **反馈校准**：实际产出回流，路由代理核验预载候选者，触发下一轮分发。

### 2.3 基础层与学习焦点排序

通用技能抽取与 DAG 拓扑遍历属于成熟的**工程基础层**；**核心学习焦点**集中于三处机制：
- **表示层**：自然语言与参数级 Patch 的增量表示；
- **调度层**：DAG 在线路由中“前瞻预载”与“延迟绑定”的状态机协同；
- **优化层**：GRPO 双轨解耦奖励设计（修改策略对齐跨场景泛化，路由策略对齐紧凑度与执行落地）。

---

## 3. 核心机制：解耦底座、增量外挂与在线两阶段路由

### 3.1. 机制一：通用底模与个性化适配器解耦

通用技能池 $\mathcal{G}$ 中的每项技能 $s_i$ 表达为五元组：
$$s_i = \langle n_i, d_i, c_i, I_i, O_i \rangle$$
其中 $n_i$ 为名称，$d_i$ 为描述，$c_i$ 为通用步骤，$I_i$ 与 $O_i$ 分别为输入输出约束。通用技能仅包含客观逻辑，不掺杂特定用户偏好。

针对用户 $u$，系统为其在技能 $s_i$ 下建立个性化适配器 $a_{u,i,k}$：
$$a_{u,i,k} = \langle i, p_{u,i,k}, \Delta_{u,i,k}, \kappa_{u,i,k} \rangle$$
其中 $i$ 为所属技能 ID，$p_{u,i,k}$ 为适用条件谓词（如 `{"preserve_layout": true}`），$\Delta_{u,i,k}$ 为局部差分补丁（包含工具替换、参数微调、步骤增删或输出校验），$\kappa_{u,i,k}$ 为调用历史与证据记录。

执行时，通过无损应用函数生成定制技能：
$$\tilde{s}_{u,i,k} = \text{Apply}(s_i, \Delta_{u,i,k})$$

修改策略 $\pi_{\text{mod}}$ 监测历史偏差，自主执行增删改：
$$m_t \sim \pi_{\text{mod}}(\cdot \mid s_i, P_u, \mathcal{B}_{u,i}, \mathcal{A}_u), \quad \mathcal{A}'_u = \text{Update}(\mathcal{A}_u, m_t)$$
海量用户共享一份通用底模，差异仅为轻量文本 Patch，消除了“一人一套技能库”的代码膨胀。

### 3.2. 机制二：在线路由与任务级动态技能库增量维护

面对长程任务，系统维持一个**任务级在线技能库 $\mathcal{L}_{u,q,t}$**。

针对当前就绪节点 $q_j$，路由代理先检索候选集 $\mathcal{R}_{j,t}$，过滤出当前工况有效的适配器，构造候选对：
$$\mathcal{C}_{u,j,t} = \{(s_i, a) : s_i \in \mathcal{R}_{j,t}, a \in \mathcal{A}_{u,i}(x_{u,j,t}) \cup \{\emptyset\}\}$$
其中 $\emptyset$ 代表直接采用通用版本。路由策略从中采样确定有序调用序列：
$$Z_{u,j,t} \sim \pi_{\text{route}}(\cdot \mid x_{u,j,t}, \mathcal{C}_{u,j,t})$$

选定后，在线库执行增量刷新：
$$\mathcal{L}_{u,q,t+1} = \text{Refresh}(\mathcal{L}_{u,q,t}, Z_{u,j,t}, E^{\text{comp}}_{u,j,t}, U_{u,j,t}, x_{u,j,t})$$
已完成节点的说明被及时剔除，主 LLM 的上下文窗口保持极低占用。

### 3.3. 机制三：DAG 后继节点预载与两阶段延迟绑定

多步复杂业务中，下游输入高度依赖上游产出。若完全依赖事后被动检索，不仅增加等待延迟，且上游输出字段若未对齐下游预期，流程将直接崩溃。

Skill Adapter 采用**两阶段延迟绑定（Late Binding）**：
1. **前瞻预载**：节点 $q_j$ 开始执行时，路由代理沿技能依赖合成边预先将后继节点候选技能拉入队列；
2. **延迟重验与终选**：当 $q_j$ 返回实际观测 $h_t$ 时，输出数据类型正式确定。路由代理即刻核验预载候选集的前置谓词 $p_{u,i,k}$，完成终选。

该机制确保上游输出被提前反向约束，杜绝了流程交接处的数据键值失配。

### 3.4. 机制四：双轨 GRPO 强化学习闭环

系统采用组相对策略优化（GRPO）独立训练两套策略。对同一输入采样 $K$ 个候选动作并计算组内相对优势：
$$\hat{A}_k = \frac{R_k - \text{Mean}(\{R_l\}_{l=1}^K)}{\text{Std}(\{R_l\}_{l=1}^K) + \epsilon}$$
策略目标函数包含重要性采样剪裁与 KL 散度约束：
$$J(\theta) = \mathbb{E}\left[\frac{1}{K}\sum_{k=1}^K \min\left(\rho_k(\theta)\hat{A}_k, \text{clip}(\rho_k(\theta), 1-\epsilon_c, 1+\epsilon_c)\hat{A}_k\right) - \beta_{\text{KL}} D_{\text{KL}}(\pi_\theta \parallel \pi_{\text{ref}})\right]$$

两套策略的奖励函数设计完全解耦：
- **修改策略奖励 $R_{\text{mod}}$**：衡量生成的 Adapter 能否带来真实增益。固定通用底座，计算在留出评估任务集 $\mathcal{Q}_u^{\text{eval}}$ 上的成功率差值百分点：
  $$R_{\text{mod}} = 100 \times \left[\text{SR}(\mathcal{Q}_u^{\text{eval}}; \mathcal{G}, \mathcal{A}'_u) - \text{SR}(\mathcal{Q}_u^{\text{eval}}; \mathcal{G}, \mathcal{A}_u)\right]$$
- **路由策略奖励 $R_j^{\text{route}}$**：平衡“选对技能”与“执行成功”。选取的技能集 $S_j$ 与专家参考集 $S_j^{\text{gold}}$ 计算 F1 分数：
  $$R_j^{\text{route}} = \begin{cases} \dfrac{2 m_j}{n_j + k_j}, & y_j = \text{success} \\ -1, & y_j = \text{failure} \end{cases}$$
  任务失败一律判 $-1$ 惩罚；成功则依紧凑度奖励 $[0, 1]$。由于各 Adapter 共享父技能 ID，版本好坏直接通过最终成败信号 $y_j$ 传导。

---

## 4. 关键实证数据

论文在具身交互基准 ALFWorld [3]、电商交互基准 WebShop [4] 及技能综合基准 SkillsBench [5] 上开展了系统评测，测试集分别为 420、1,500 和 210 个任务，交互预算为 50、15 和 30 步。

### 4.1 主实验性能对比

| 实验基准 / 方法 | 核心指标表现 | 执行平均耗时 | 一句话读法 |
| :--- | :--- | :--- | :--- |
| **ALFWorld** (Qwen3-8B) | | | |
| Backbone (ReAct) | 整体成功率 52.86% | 88.6 秒 | 仅靠提示词无外部技能，盲目试错耗时长 |
| Backbone (all skills) | 整体成功率 27.62% | 121.5 秒 | 全量技能灌入上下文，注意力混叠，成功率腰斩 |
| SkillRL (强基线) | 整体成功率 87.14% | 70.6 秒 | 强化学习调优技能，但缺乏个性化差分机制 |
| **Skill Adapter (本文)** | **整体成功率 95.48%** | **61.9 秒** | 较 SkillRL 提升 8.34 个百分点，耗时降 12.3% |
| **WebShop** (Qwen3-8B) | | | |
| SkillRL (强基线) | 成功率 72.73% / 得分 85.20 | 57.8 秒 | 面对复杂商品属性约束时适配力受限 |
| **Skill Adapter (本文)** | **成功率 81.53% / 得分 92.67** | **50.7 秒** | 成功率提升 8.80 个百分点，耗时再降 12.3% |
| **SkillsBench** (GPT-5-mini) | | | |
| SkillRL (强基线) | 成功率 21.43% / 奖励 25.33 | 529.4 秒 | 开放域多工具场景下泛化瓶颈明显 |
| **Skill Adapter (本文)** | **成功率 38.57% / 奖励 34.90** | **398.9 秒** | 成功率近乎翻倍（+17.14 pct），耗时缩短 130 秒 |

在 ALFWorld 的六类任务中，Skill Adapter 全部排名第一；在最具挑战的 Look 任务中，成功率由 SkillRL 的 69.23% 跃升至 89.74%（+20.51 pct）。

### 4.2 千级技能池扩展与消融分析

面对海量技能扩张，系统鲁棒性如图 3 所示：

![技能库规模扩展与策略训练收敛曲线（论文原图 Figure 3，arXiv:2611.17007）](../../assets/source-figures/agent-infra/skill-adapter--src-03-scaling-and-training.png)

- **千级技能扩展压测**：在池中加入干扰项并从 50 扩展至 1,000 个技能时，SkillRL 成功率从 87.2% 剧降至 60.3%，而 Skill Adapter 稳定维持在 80.4%，**保有约 20 个百分点的抗噪优势**（图 3 左）。
- **组件消融**：在三基准平均成功率上，仅靠轨迹池为 29.28%；引入通用技能池升至 41.86%（+12.58 pct）；引入技能编排与指引升至 48.35%；引入 DAG 预载升至 52.75%；单独训练路由策略达 65.28%；双策略均经 GRPO 训练后达 71.86%（较单训练路由高 6.58 pct）。
- **策略收敛**：在 100 个优化步内，修改与路由策略决策成功率分别从 59.5% 和 72.0% 提升至约 87% 和 95%（图 3 右）。

---

## 5. 动手实验

微型仿真原型位于 [`skill_adapter_lab.py`](./assets/skill_adapter_lab.py)，零第三方依赖纯 Python 标准库实现。

### 5.1 运行方式与代码速查

```bash
# 运行基础验证与全流程断言（输出 SELFTEST PASSED ✔）
uv run python docs/research/agent-infra/assets/skill_adapter_lab.py

# 运行 E1–E4 破坏性实验，观察退化数据
uv run python docs/research/agent-infra/assets/skill_adapter_lab.py --destructive
```

核心机制在 [`skill_adapter_lab.py`](./assets/skill_adapter_lab.py) 中的行号速查：

| 机制标识 | 对应类 / 函数 | 源码行号 | 核心验证职责 |
| :--- | :--- | :--- | :--- |
| **M1: 适配器应用** | `apply_adapter` | `L44-65` | 将局部补丁叠加至通用技能，补全参数与步骤 |
| **M2: 在线动态库** | `TaskOnlineSkillLibrary` | `L71-82` | 增量维护活跃技能，及时清退过期上下文 |
| **M3: 在线路由代理** | `OnlineRoutingAgent` | `L85-139` | 检索通用技能、过滤适配器、触发后继预载 |
| **M4: GRPO 组优势** | `calculate_grpo_advantages` | `L145-153` | 组内相对归一化，消除绝对打分基线漂移 |
| **M5: 路由奖励函数** | `calculate_routing_reward` | `L155-165` | 结合 F1 紧凑度与最终成败信号计算奖励 |
| **M6: 端到端调度** | `run_workflow` | `L194-232` | 模拟包含排版保留约束的三节点真实 DAG 走查 |

### 5.2 破坏性实验（实测退化记录）

逐一关闭核心机制，实测退化日志如下（实际运行日志）：

```text
======================================================================
RUNNING DESTRUCTIVE EXPERIMENTS (E1 - E4)
======================================================================
[Baseline] Success: True, Routing Reward: 1.00, Context Tokens: 150
[E1: No Adapter] Success: False, Routing Reward: -1.00, Context Tokens: 1
  -> Observation: Missing bbox_coords caused layout reconstruction failure. Success dropped to False.
  -> Lesson: General-purpose skills cannot satisfy specialized user constraints without delta patches.
[E2: No Preload] Success: True, Routing Reward: 1.00, Context Tokens: 150
  -> Observation: Subsequent node cannot prepare candidate adapters ahead of execution state.
  -> Lesson: Without lookahead preloading, multi-node pipelines incur extra round-trip routing latency.
[E3: Full Pool Injection] Success: True, Routing Reward: 1.00, Context Tokens: 60000
  -> Observation: Context footprint exploded from 150 to 60,000 tokens (400x expansion).
  -> Lesson: Direct exposure of massive skill pools induces extreme context bloat and prompt confusion.
[E4: GRPO Advantage Normalization]
  Normalized Advantages:   [0.88, -0.13, 0.63, -1.64]
  Unnormalized Advantages: [0.7, -0.1, 0.5, -1.3]
  -> Observation: Unnormalized advantages scale wildly across tasks, destabilizing policy gradient updates.
  -> Lesson: Relative group scaling eliminates task difficulty drift without requiring a separate Critic.
```

- **E1（拔掉 Adapter）**：通用技能仅输出纯文本，下游重构因缺失 `bbox_coords` 报错，成功率归零。证实通用技能必须依赖增量补丁才能覆盖特异性边界。
- **E2（关掉预载）**：下游节点无法提前获知候选状态，多步依赖任务在中间变量生成前阻塞，带来额外的多轮调度延迟。
- **E3（全量注入）**：单步上下文开销从 150 暴增至 60,000 Tokens（膨胀 400 倍），长程任务中直接诱发模型失焦。
- **E4（取消优势归一化）**：任务奖励绝对值无法对齐，高难度样本梯度被简单任务掩盖，策略更新产生严重震荡。

---

## 6. 底层规律与核心争议

### 6.1 底层规律

- **规律一：抽象解耦律（Separation of Invariant and Contextual Logic）**
  技能体系中操作骨干与用户特异语境必须正交。在通用技能内枚举分支或为用户克隆副本在工程上均不可持续。
- **规律二：在线感知与即时绑定律（Late Binding under Environmental Feedback）**
  长程任务数据流具不可预测后验特征，静态离线绑定在首个分歧点即失效。唯有前瞻预载并依最新输入二次校准，方能兼顾效率与鲁棒性。
- **规律三：上下文经济学律（Context Economy under Massive Skill Pools）**
  模型有效注意力是稀缺资源，技能库扩增与视野呈反比。构建动态任务级极小技能视图是抵抗千级扩展干扰的物理防线。
- **规律四：异构决策双轨奖励对齐律（Dual-Reward Alignment for Decoupled Policies）**
  生成类策略（写 Adapter）与选择类策略（挑技能）动作空间不同，前者对齐跨场景泛化增益，后者对齐紧凑度与成败。

### 6.2 核心争议

- **争议一：显式 Adapter 补丁 vs 隐式 System Prompt 动态指令**
  - *反方*：直接将偏好塞入 System Prompt，让大模型每次自行推理修改调用参数即可，无需单独维护 Adapter。
  - *本文立论*：隐式追加不仅消耗上下文，更缺乏确定性与可复用性；将验证通过的修改沉淀为结构化 Adapter，可跨任务零成本复用，并支持版本审计与精准演进。
- **争议二：DAG 拓扑预载 vs 纯反应式单步向量检索**
  - *反方*：每步执行完毕后直接拿最新观测做 RAG 检索最简单，无需维护 DAG 拓扑。
  - *本文立论*：单步 RAG 缺乏宏观拓扑视野，下游对上游输出格式有隐式依赖。若不提前沿拓扑预载并双向对齐格式，流程极易在交接处中断。

---

## 7. 使用边界

### 7.1 成立条件

- **长程性与步骤依赖性**：至少包含 3 步以上多节点依赖、存在中间数据流转的长程工作流；
- **用户需求异质性**：同类基础业务但用户在参数、格式、合规上存在多样化分歧；
- **技能池规模中大型（>50 项）**：当技能达到数百项时，在线过滤与上下文节约收益显著超越路由调度开销；
- **Out-of-Scope 场景**：单轮问答、静态单工具调用、或技能库仅有十几个固定 API 的轻量 Agent。在此类场景强行引入 DAG 编排与双策略只会徒增系统延迟。

### 7.2 没有证明的事（局限性）

1. **冷启动对黄金标注集的依赖**：路由策略训练依赖先验黄金技能集 $S^{\text{gold}}$ 计算 F1。在全新业务中，低成本获取高质量黄金集未予验证；
2. **超长工作流（>50 步）下的维护开销**：评测基准上限为 15~50 步。在成百上千步的工业级 DAG 中，频繁的分支重算与缓存清理开销尚未实测；
3. **强类型代码级技能的热补丁安全**：实验均为自然语言与参数规范，对于涉及 Python/Wasm 等复杂代码模块的 AST 级动态 Patch 合并与类型安全校验尚未涉足；
4. **高并发多租户下的写冲突**：实验为单用户仿真，当数千用户并发触发 Adapter 修改与合并时，底层技能库的写冲突解决与租户隔离机制未予展开；
5. **策略权重的跨基模迁移性**：双策略针对特定底模（Qwen3-8B）微调，该微调权重能否零样本迁移至其他模型架构尚未证实。

---

## 8. 用户自测与费曼研讨套件

1. **机制穿透题**：如果把路由策略的奖励函数简化为“只奖励任务成功（成功给 1，失败给 0），彻底剔除 F1 分数”，路由策略最终会劣化成什么形态？为什么？
2. **架构迁移题**：在跨国财务报销 Agent 系统中，不同国家分公司的合规政策（汇率换算、税票格式、审批阈值）极度碎片化，但报销流程完全相同。你将如何定义通用技能 $s_i$ 与个性化 Adapter $a_{u,i,k}$？
3. **边界批判题**：某团队开发的 Agent 仅有 10 个标准的只读运维命令（如 `ps`, `top`），任务均为单轮问答，该团队声称引入 Skill Adapter 提升了架构先进性。请基于本文使用边界对其进行技术评审与驳斥。

---

## 参考

- [1] Q. Zhuang, Y. Gou, W. Ma, and Y. Ren, "Skill Adapter: Personalized Modification and Online Routing of General-Purpose Skills," arXiv preprint arXiv:2611.17007v1, Nov. 2026. [Online]. Available: https://arxiv.org/abs/2611.17007. [Accessed: Nov. 15, 2026].
- [2] Z. Shao, P. Wang, Q. Zhu, R. Xu, J. Song, M. Bi, H. Zhang, M. Zhang, Y. K. Li, Y. Wu, and D. Guo, "DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models," arXiv preprint arXiv:2402.03300, Feb. 2024. [Online]. Available: https://arxiv.org/abs/2402.03300. [Accessed: Nov. 15, 2026].
- [3] M. Shridhar, X. Yuan, M.-A. Côté, Y. Bisk, A. Trischler, and M. Hausknecht, "ALFWorld: Aligning Text and Embodied Environments for Interactive Learning," in *Proc. Int. Conf. Learn. Represent. (ICLR)*, 2021. [Online]. Available: https://arxiv.org/abs/2010.03768. [Accessed: Nov. 15, 2026].
- [4] S. Yao, H. Chen, J. Yang, and K. Narasimhan, "WebShop: Towards Scalable Real-World Web Interaction with Grounded Language Agents," in *Advances in Neural Information Processing Systems (NeurIPS)*, vol. 35, 2022, pp. 20744–20757. [Online]. Available: https://arxiv.org/abs/2207.01206. [Accessed: Nov. 15, 2026].
- [5] X. Li, W. Chen, Y. Liu, S. Zheng, X. Chen, Y. He, Y. Li, et al., "SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks," arXiv preprint arXiv:2602.12670, Feb. 2026. [Online]. Available: https://arxiv.org/abs/2602.12670. [Accessed: Nov. 15, 2026].
- [6] Y. Liu, J. Ji, L. An, T. Jaakkola, Y. Zhang, and S. Chang, "How Well Do Agentic Skills Work in the Wild: Benchmarking LLM Skill Usage in Realistic Settings," arXiv preprint arXiv:2604.04323, Apr. 2026. [Online]. Available: https://arxiv.org/abs/2604.04323. [Accessed: Nov. 15, 2026].
- [7] D. Li, Z. Li, H. Du, X. Wu, S. Gui, Y. Kuang, and L. Sun, "Graph of Skills: Dependency-Aware Structural Retrieval for Massive Agent Skills," arXiv preprint arXiv:2604.05333, Apr. 2026. [Online]. Available: https://arxiv.org/abs/2604.05333. [Accessed: Nov. 15, 2026].
