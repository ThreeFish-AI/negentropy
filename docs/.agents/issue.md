# Issues 摘要

> 用于跨上下文留存问题处理经验，避免重复踩坑。双层结构：头部**索引表**（ID / 标题 / 完成状态 / 完成时间 / 详情锚点）＋ 主体**详情块**（`<a id>` 锚点 + `## I-NNN：<标题>` + 详情字段）。新条目追加在末尾、编号在当前最大号上顺延；同 Issue 只维护一处、增量更新既有条目。
>
> 详情字段：**表因 / 根因 / 处理方式 / 后续防范 / 同类问题影响**。
>
> 命名空间：2026-10-17 起为 `I-NNN`；历史 commit message 与外部归档中的 `ISSUE-NNN` 与 `I-NNN` 同义（迁移记录见 [I-230](#I-230)）。

| ID | 标题 | 完成状态 | 完成时间 | 详情锚点 |
| --- | --- | --- | --- | --- |
| I-001 | Catalog 页空状态隐藏「添加根节点」入口 | ✅ 已完成 | 2026-04-22 | [详情](#I-001) |
| I-002 | `sync_entries_from_catalog` 死代码 + 契约缺口 | ✅ 已完成 | 2026-04-22 | [详情](#I-002) |
| I-003 | SSG 路由不支持层级 slug | ✅ 已完成 | 2026-04-22 | [详情](#I-003) |
| I-004 | Frontend slug 字符集与后端正则不一致 | ✅ 已完成 | 2026-04-22 | [详情](#I-004) |
| I-005 | 废弃端口守护成为熵源 | ✅ 已完成 | 2026-04-22 | [详情](#I-005) |
| I-006 | Knowledge / Memory 未登录引导页 Dark Mode 失效 | ✅ 已完成 | 2026-04-22 | [详情](#I-006) |
| I-007 | Catalog / Wiki BFF 代理上游前缀缺失导致 404 | ✅ 已完成 | 2026-04-22 | [详情](#I-007) |
| I-008 | python-dotenv 跨设备符号链接覆盖（CVE-2026-28684）告警 | ✅ 已完成 | 2026-04-22 | [详情](#I-008) |
| I-009 | Catalog 创建日志覆写 `LogRecord.name` 导致 500 | ✅ 已完成 | 2026-04-23 | [详情](#I-009) |
| I-010 | KnowledgeDocument 文件名字段漂移导致 Catalog / Wiki 500 | ✅ 已完成 | 2026-04-23 | [详情](#I-010) |
| I-011 | Catalog 全局化三阶段重构（corpus_id → catalog_id 解耦） | ✅ 已完成 | 2026-04-23 | [详情](#I-011) |
| I-012 | Alembic 0005 downgrade 在 PG 枚举列上直接调用 `LOWER()` 及回填 DOCUMENT_REF 时未守护父节点存在性 | ✅ 已完成 | 2026-04-24 | [详情](#I-012) |
| I-013 | 新建 Corpus 的 Document Extraction Settings 下拉全部未配置（预置 MCP Tools 未与 Server 对称落地） | ✅ 已完成 | 2026-04-24 | [详情](#I-013) |
| I-014 | Catalog 未选目录时「创建根节点」触发 405（URL 空路径段 + Next.js 动态路由归一化） | ✅ 已完成 | 2026-04-24 | [详情](#I-014) |
| I-015 | Knowledge / Catalog 与 Wiki 入口的 Catalog 选择器冗余 → 单实例 Catalog 收敛（Phase 4） | ✅ 已完成 | 2026-04-24 | [详情](#I-015) |
| I-016 | Wiki 发布创建 500（app_name NOT NULL 违约）+ Wiki 页 CatalogSelector 移除 | ✅ 已完成 | 2026-04-25 | [详情](#I-016) |
| I-017 | Wiki 发布详情前端类型契约与后端 + SSG 双源漂移导致点击整页崩溃（四阶） | ✅ 已完成 | 2026-04-25 | [详情](#I-017) |
| I-018 | BFF `proxyPost` 强制 JSON body 阻塞所有空 body 动作端点 | ✅ 已完成 | 2026-04-25 | [详情](#I-018) |
| I-019 | Wiki `CatalogNodeSelectorDialog` useEffect 依赖陷阱致无限 fetch 循环 | ✅ 已完成 | 2026-04-25 | [详情](#I-019) |
| I-020 | Wiki SSG 默认后端端口与负载端口不一致 + webhook 默认未配置 联合致「同步并发布后首页一直空」 | ✅ 已完成 | 2026-04-26 | [详情](#I-020) |
| I-022 | Wiki 详情页三栏布局 + 章目录（TOC）+ 折叠树形导航 | ✅ 已完成 | 2026-04-26 | [详情](#I-022) |
| I-023 | Catalog 节点类型语义冗余 + Wiki 树状结构压平假象 | ✅ 已完成 | 2026-04-26 | [详情](#I-023) |
| I-024 | GitHub Dependabot 6 项告警一次性收敛（litellm RCE/SSTI/SQLi + postcss XSS + uuid 越界） | ✅ 已完成 | 2026-04-26 | [详情](#I-024) |
| I-025 | Wiki 新建发布因 Catalog Singleton 唯一约束触发 500 InternalServerError | ✅ 已完成 | 2026-04-26 | [详情](#I-025) |
| I-026 | Knowledge Base Retrieve 全屏空白：前端聚合层静默吞噬 rejection × 后端 hybrid 缺降级路径 | ✅ 已完成 | 2026-04-27 | [详情](#I-026) |
| I-027 | negentropy-wiki 站点 favicon.ico 不生效，浏览器回落默认地球图标 | ✅ 已完成 | 2026-04-27 | [详情](#I-027) |
| I-028 | Knowledge Base Retrieve 查询时未使用 Corpus 自配 Embedding 模型，导致 query/index 模型不一致 | ✅ 已完成 | 2026-04-27 | [详情](#I-028) |
| I-029 | Home Ping 500 复发：文档侧 `--reload_agents` 未同步 `cli.py` 修复 | ✅ 已完成 | 2026-04-27 | [详情](#I-029) |
| I-030 | SubAgents 主 Agent（NegentropyEngine）同步防回归 | ✅ 已完成 | 2026-04-27 | [详情](#I-030) |
| I-031 | Home 页长耗时回复双气泡 + 首条未格式化（语义去重 8s 时间窗在 ADK partial/final 非对称下失效） | ✅ 已完成 | 2026-04-28 | [详情](#I-031) |
| I-032 | Home 对话子任务 title 生成 `litellm.AuthenticationError`：缓存 miss 后回退到无 api_key 的硬编码默认 | ✅ 已完成 | 2026-04-28 | [详情](#I-032) |
| I-033 | OTLP HTTP `_log_exporter` / `_metric_exporter` 反复 404：ADK 把 `OTEL_EXPORTER_OTLP_ENDPOINT` 当三件套总开关、Langfuse 仅承接 traces | ✅ 已完成 | 2026-04-28 | [详情](#I-033) |
| I-034 | ADK Web 启动期两条 OTel `Overriding of current ... Provider` WARNING：抢占式 set provider 副作用 → 改为 patch ADK `_get_otel_exporters` 根因抑制 | ✅ 已完成 | 2026-04-28 | [详情](#I-034) |
| I-035 | AI Agent 在 sandbox 浏览器中走项目 Google OAuth 被同意屏拦截：登录态不可复用导致验证链路中断 | ✅ 已完成 | 2026-04-28 | [详情](#I-035) |
| I-036 | Home 页主动导航 prompt 在 tool 调用前后双轮 LLM 产出近重复 assistant 文本（双气泡复发） | ✅ 已完成 | 2026-04-28 | [详情](#I-036) |
| I-037 | Home 页 LLM 模型选择在「未 Send 即刷新」场景下回退到 default | ✅ 已完成 | 2026-04-28 | [详情](#I-037) |
| I-038 | ADK Web 启动期 OTel `Cannot call collect on a MetricReader` 周期 WARNING：被丢弃的 PeriodicExportingMetricReader 守护线程 | ✅ 已完成 | 2026-04-28 | [详情](#I-038) |
| I-039 | Home 双气泡盲区（短回复）+ 刷新后消息乱序 | ✅ 已完成 | 2026-04-28 | [详情](#I-039) |
| I-040 | Home 三连症：思考独白溢出 / 推理头常驻 / 刷新乱序残留 | ✅ 已完成 | 2026-04-29 | [详情](#I-040) |
| I-041 | Home 双气泡复发：realtime + post-run hydration 跨 runId 双 turn 分裂（I-040 Q3 长尾的具体复发与根治） | ✅ 已完成 | 2026-04-29 | [详情](#I-041) |
| I-042 | `.env*` 配置文件体系废弃，统一 YAML 三级配置 | ✅ 已完成 | 2026-04-29 | [详情](#I-042) |
| I-043 | Memory Phase 4 软删除 / Core Block / ADK MemoryEntry 契约漂移 | ✅ 已完成 | 2026-05-03 | [详情](#I-043) |
| I-044 | `test_init_force_overwrites` 子串断言被新增 yaml 字段意外触发 | ✅ 已完成 | 2026-05-03 | [详情](#I-044) |
| I-045 | Skills 模块浏览器实机验证：原生 confirm/alert + JSON 校验错误锚定不足 + 缺 Inline 启停（2026-05-04） | ✅ 已完成 | 2026-05-04 | [详情](#I-045) |
| I-046 | Skills 第二轮深度浏览器验证：长字符串不换行 + 权限过滤静默 + 验证方法误判（2026-05-04） | ✅ 已完成 | 2026-05-04 | [详情](#I-046) |
| I-047 | Skills authed E2E 在 `fullyParallel` 模式下并发污染（2026-05-04） | ✅ 已完成 | 2026-05-04 | [详情](#I-047) |
| I-048 | Next.js dynamic 路径段不能含 `:invoke` 这种 RFC 3986 sub-delim（2026-05-04） | ✅ 已完成 | 2026-05-04 | [详情](#I-048) |
| I-049 | CI UI Playwright Smoke 因 authed spec 误跑导致 27 failed（2026-05-05） | ✅ 已完成 | 2026-05-05 | [详情](#I-049) |
| I-050 | ADK 嵌入下 FastAPI startup hook 不触发（2026-05-05） | ✅ 已完成 | 2026-05-05 | [详情](#I-050) |
| I-051 | Skills 端点 ruff 自动 fix 把 timezone 改名 UTC + 长行多次需手动拆（2026-05-05） | ✅ 已完成 | 2026-05-05 | [详情](#I-051) |
| I-052 | Home 对话 4 大缺口闭环 + 论文采集 MVP（2026-05-04） | ✅ 已完成 | 2026-05-04 | [详情](#I-052) |
| I-053 | Reasoning Step 重复渲染 + React key 警告（2026-05-05） | ✅ 已完成 | 2026-05-05 | [详情](#I-053) |
| I-054 | SessionList 归档/解档使用原生 window.confirm（2026-05-05） | ✅ 已完成 | 2026-05-05 | [详情](#I-054) |
| I-055 | 论文采集 → KG 闭环未自动联动（2026-05-05） | ✅ 已完成 | 2026-05-05 | [详情](#I-055) |
| I-056 | 对话引用缺乏标准化 citation 与跳转（2026-05-05） | ✅ 已完成 | 2026-05-05 | [详情](#I-056) |
| I-057 | admin 用户调用 admin API 持续 403（DB roles 与 JWT roles 视图割裂）（2026-05-06） | ✅ 已完成 | 2026-05-06 | [详情](#I-057) |
| I-058 | Home Chat 流式期间单气泡内"残缺累积版 + final 完整版"双内容渲染（2026-05-06） | ✅ 已完成 | 2026-05-06 | [详情](#I-058) |
| I-059 | Home Chat 新建会话 URL 不同步 sessionId（深链 / 书签 / 分享失效）（2026-05-06） | ✅ 已完成 | 2026-05-06 | [详情](#I-059) |
| I-060 | 流式双内容根因层修复（``isSemanticEquivalentEntry`` 严格前缀放宽到 multiset 互含）（2026-05-06） | ✅ 已完成 | 2026-05-06 | [详情](#I-060) |
| I-061 | 会话归档列表 view 状态未同步 URL（v2-D 全路径补全）（2026-05-06） | ✅ 已完成 | 2026-05-06 | [详情](#I-061) |
| I-062 | 全站危险操作残留原生 confirm/alert（2026-05-06） | ✅ 已完成 | 2026-05-06 | [详情](#I-062) |
| I-063 | 归档视图 Back → 实时视图后会话内容残留（state stale）（2026-05-06） | ✅ 已完成 | 2026-05-06 | [详情](#I-063) |
| I-064 | Home Send 按钮点击 = no-op，仅 Enter 键能发送（2026-05-06） | ✅ 已完成 | 2026-05-06 | [详情](#I-064) |
| I-065 | 流式 partial 单段 vs final 多段聚合 multiset 兜底（Layer 6）（2026-05-06） | ✅ 已完成 | 2026-05-06 | [详情](#I-065) |
| I-066 | Home LLM 下拉对普通用户应静默降级（2026-05-06） | ✅ 已完成 | 2026-05-06 | [详情](#I-066) |
| I-067 | Memory `/api/memory` 5xx 错误态可重试（2026-05-06） | ✅ 已完成 | 2026-05-06 | [详情](#I-067) |
| I-068 | i18n 复数文案 JSX 节点相邻被规范化为空格（2026-05-06） | ✅ 已完成 | 2026-05-06 | [详情](#I-068) |
| I-069 | Wiki 取消发布 ConfirmDialog 标题与确认按钮文字相同（2026-05-06） | ✅ 已完成 | 2026-05-06 | [详情](#I-069) |
| I-070 | Agent 答复 4 大缺陷（等待占位 / 双内容 / 推理空内容 / 刷新乱序）（2026-05-07） | ✅ 已完成 | 2026-05-07 | [详情](#I-070) |
| I-071 | LLM 改写覆盖导致流式 partial+final 双内容（中文场景；2026-05-07） | ✅ 已完成 | 2026-05-07 | [详情](#I-071) |
| I-072 | Agent 等待占位仅在「reasoning 已挂载」时不再误吞，但流式启动到首段之间仍空白（2026-05-07） | ✅ 已完成 | 2026-05-07 | [详情](#I-072) |
| I-073 | Sidebar 会话切换在生产 build 下 URL 不更新（dev 模式正常）（2026-05-07） | ✅ 已完成 | 2026-05-07 | [详情](#I-073) |
| I-074 | ConfirmDialog 中英文混用 + MCP 模块标题/按钮重复（2026-05-07） | ✅ 已完成 | 2026-05-07 | [详情](#I-074) |
| I-075 | Thinking 开关缺失 + 推理面板误展示阶段标识（2026-05-07） | ✅ 已完成 | 2026-05-07 | [详情](#I-075) |
| I-076 | pnpm v11 升级后 `pnpm install` 报 `ERR_PNPM_IGNORED_BUILDS` + `package.json#pnpm.overrides` 静默失效（2026-05-08） | ✅ 已完成 | 2026-05-08 | [详情](#I-076) |
| I-077 | KG 构建 UI 卡死 5 分钟、后端日志 3 分钟无输出 + 全局连接池泄漏排查（2026-05-09） | ✅ 已完成 | 2026-05-09 | [详情](#I-077) |
| I-078 | Langfuse Model Costs 视图把同一模型分裂成 3 行统计（2026-05-09） | ✅ 已完成 | 2026-05-09 | [详情](#I-078) |
| I-079 | KG Build Pill SSE→HTTP 轮询改造丢失发现期 grace + run_id 切换死循环（2026-05-11） | ✅ 已完成 | 2026-05-11 | [详情](#I-079) |
| I-080 | KG Build Run 取消信号被状态机回写覆盖，UI 永卡 CANCELLING（2026-05-11） | ✅ 已完成 | 2026-05-11 | [详情](#I-080) |
| I-081 | KG Build Dual-Write 因 SELECT/INSERT 列不一致触发事务级联崩溃（2026-05-12） | ✅ 已完成 | 2026-05-12 | [详情](#I-081) |
| I-082 | KG Build 管线七项级联缺陷端到端修复（2026-05-12） | ✅ 已完成 | 2026-05-12 | [详情](#I-082) |
| I-083 | KG 3D 引擎节点标签带边框 + 小节点标签嵌入球体（2026-05-12） | ✅ 已完成 | 2026-05-12 | [详情](#I-083) |
| I-084 | Interface / Models 模态框窄长 + 缺少 Embedding 模型连通性自检（2026-05-12） | ✅ 已完成 | 2026-05-12 | [详情](#I-084) |
| I-085 | KG 构建管线四项级联缺陷：事务冲突、关系端点 45% 流失、日志双身份、retry_after 失尊（2026-05-13） | ✅ 已完成 | 2026-05-13 | [详情](#I-085) |
| I-086 | KG 全局问答查询侧模型选错 + 凭证缺失 + 不可重试错误盲目重试（2026-05-13） | ✅ 已完成 | 2026-05-13 | [详情](#I-086) |
| I-087 | 后台 LLM 调用点缺失 UI 模型选择入口（2026-05-16） | ✅ 已完成 | 2026-05-16 | [详情](#I-087) |
| I-088 | Home 左栏 Sessions 单击无法切换会话（Next.js 16 router.replace 在同 pathname 仅 query 变更下变 no-op）（2026-05-16） | ✅ 已完成 | 2026-05-16 | [详情](#I-088) |
| I-089 | `builtin_tools.visibility` ORM Enum 与迁移 VARCHAR 漂移致 `/interface/tools` 与 `/interface/stats` 500（2026-05-18） | ✅ 已完成 | 2026-05-18 | [详情](#I-089) |
| I-090 | Memory/Activity 子页与 Memory 领域语义错位（2026-05-19） | ✅ 已完成 | 2026-05-19 | [详情](#I-090) |
| I-091 | `agent_inspection.scheduled_tasks_summary` 自巡检永久失败：SQLAlchemy 重复 `func.coalesce(col, literal)` 触发 PG `GroupingError`（2026-05-19） | ✅ 已完成 | 2026-05-19 | [详情](#I-091) |
| I-092 | Perceives Security Audit 因 PYSEC 数据库增补 21 条新告警致 pip-audit 退出 1（2026-05-20） | ✅ 已完成 | 2026-05-20 | [详情](#I-092) |
| I-093 | Studio 左栏 Session 列表新增 Delete 选项与硬删除链路（2026-05-21） | ✅ 已完成 | 2026-05-21 | [详情](#I-093) |
| I-094 | PDF → Markdown 学术论文 1:1 还原：图片宽高丢失 / 公式静默丢弃 / 首页双栏误判（2026-05-25） | ✅ 已完成 | 2026-05-25 | [详情](#I-094) |
| I-095 | Interface / Tools `Test Connection` 与 Tool 详情读取 500 — `check_plugin_access` 调用缺第 5 参数（2026-05-27） | ✅ 已完成 | 2026-05-27 | [详情](#I-095) |
| I-096 | Composer @ 唤出框：四 Tab 决策负担过重 + 文字密度挤占视觉（2026-05-27） | ✅ 已完成 | 2026-05-27 | [详情](#I-096) |
| I-097 | negentropy-ui 语义 token 工具类半失效（Tailwind v4 `@theme inline` 映射不全） | ✅ 已完成 | 2026-05-29 | [详情](#I-097) |
| I-098 | Memory Hybrid 检索长期静默失效（双层缺陷：缺 DB 函数 + SQLAlchemy `::` 绑定 bug） | ✅ 已完成 | 2026-05-30 | [详情](#I-098) |
| I-099 | F4 Presidio PII 在热路径上是死代码（写侧绕过工厂 + 检索守门员从未接线） | ✅ 已完成 | 2026-05-30 | [详情](#I-099) |
| I-100 | 测试隔离：test_runner_artifacts 永久污染 sys.modules 致下游测试拿到 MagicMock | ✅ 已完成 | 2026-05-30 | [详情](#I-100) |
| I-101 | Presidio 中文分析失效：AnalyzerEngine 未装配 zh NLP 引擎致 CN 识别器全失效 | ✅ 已完成 | 2026-05-30 | [详情](#I-101) |
| I-102 | 裸 `text-[Npx]` 魔法字号全站规范化为语义令牌 | ✅ 已完成 | 2026-05-30 | [详情](#I-102) |
| I-103 | 模型下拉 Default 占位移除 + 默认 gpt-5-nano + test-vendor 残留清理与 fixture 清理加固（2026-05-30） | ✅ 已完成 | 2026-05-30 | [详情](#I-103) |
| I-104 | Wiki 节点描述未同步至站点首页卡片（条目层缺列 + 前端取值错源） | ✅ 已完成 | 2026-05-31 | [详情](#I-104) |
| I-105 | Routine 编辑/查看面板五屏割裂统一为单一「Edit Routine」抽屉 + 模板「使用」内联展开被遮挡（2026-05-31） | ✅ 已完成 | 2026-05-31 | [详情](#I-105) |
| I-106 | Routine 执行「全过程」动作级审计 + 实时流（事后审计 + 边跑边看） | ✅ 已完成 | 2026-05-31 | [详情](#I-106) |
| I-107 | Memory Core Memory e2e 在 CI 失败：Playwright route mock 非 hermetic（本地有后端掩盖）（2026-05-31） | ✅ 已完成 | 2026-05-31 | [详情](#I-107) |
| I-108 | Routine 交互模式双向 stdin 死锁 + 评估门控在 worktree routine 用错 cwd（全闭环阻断，2026-06-02） | ✅ 已完成 | 2026-06-02 | [详情](#I-108) |
| I-109 | Routine CC 会话上下文窗口耗尽导致死亡螺旋（巨型长任务自迭代夭折，2026-06-03） | ✅ 已完成 | 2026-06-03 | [详情](#I-109) |
| I-110 | Routine worktree 隔离缺失「源目录只读读授权」物理通道——Prompt 声称可读而运行时无法兑现（复刻类长任务硬阻断，2026-06-06） | ✅ 已完成 | 2026-06-06 | [详情](#I-110) |
| I-111 | 测试套件直连生产库——`test_migrations` 降级摧毁生产数据 + orchestrator 测试污染真实 routine（潜伏数据灾难，2026-06-06） | ✅ 已完成 | 2026-06-06 | [详情](#I-111) |
| I-112 | Routine PLAN 相位评估误跑验证门控（pytest），对无实现的方案污染评分（2026-06-06） | ✅ 已完成 | 2026-06-06 | [详情](#I-112) |
| I-113 | 交互式 CC 产出干净成功 result 后被拆解 SIGTERM(143) 误标 error → phased 长任务 ~iter3 夭折（2026-06-06） | ✅ 已完成 | 2026-06-06 | [详情](#I-113) |
| I-114 | 长 worktree routine 的 IMPLEMENT 进度仅以未提交工作树形态滞留——进度丢失风险 + PR 留存缺口（2026-06-06） | ✅ 已完成 | 2026-06-06 | [详情](#I-114) |
| I-115 | 门控超时/异常退出码语义重载 + 门控超时不可调，长复刻评分被永久压顶（2026-06-06） | ✅ 已完成 | 2026-06-06 | [详情](#I-115) |
| I-116 | LLM-as-Judge 不遵守 acceptance_criteria 的「未达标即封顶」散文规则，评分越线污染收敛（2026-06-06） | ✅ 已完成 | 2026-06-06 | [详情](#I-116) |
| I-117 | 6 Agents 的 `invoke_claude_code` 全局默认（mcp_config/allowed_tools）从未注入 session-state——全系统默认 MCP 对 Agent 入口形同虚设（2026-06-06） | ✅ 已完成 | 2026-06-06 | [详情](#I-117) |
| I-118 | `_evaluate_one` 生产死路径 + 事件持久化集成测试覆盖错路径（单一事实源违背 + 测试保真缺口）（2026-06-07） | ✅ 已完成 | 2026-06-07 | [详情](#I-118) |
| I-119 | 共享 `negentropy_test` 测试库跨 Conductor workspace 迁移版本污染（test-infra 脆弱性）（2026-06-07） | ✅ 已完成 | 2026-06-07 | [详情](#I-119) |
| I-120 | 引擎 venv/uv 激活变量泄漏进 worktree 子进程（gate + CC），物理隔离未覆盖 Python 环境（2026-06-07） | ✅ 已完成 | 2026-06-07 | [详情](#I-120) |
| I-121 | 弱 Judge 误判 acceptance_met=true 触发过早不可逆 SUCCESS+PR（复刻仅骨架即「成功」）（2026-06-07） | ✅ 已完成 | 2026-06-07 | [详情](#I-121) |
| I-122 | `--skip-build` 重启时 start-production.mjs `linkRuntimeAsset` 非幂等 → UI 启动失败连锁中止全部服务（2026-06-07） | ✅ 已完成 | 2026-06-07 | [详情](#I-122) |
| I-123 | 交互工具未入白名单致 Plan Review 反馈无法送达 CC，评审闭环 DOA（2026-06-07） | ✅ 已完成 | 2026-06-07 | [详情](#I-123) |
| I-125 | `plan_review_model` 无 per-routine 覆盖——重型复刻方案审阅仍由弱模型把关（2026-06-07） | ✅ 已完成 | 2026-06-07 | [详情](#I-125) |
| I-126 | ExitPlanMode 残留 headless 自动报错噪声——同钩子返回「已批准」消噪（2026-06-07） | ✅ 已完成 | 2026-06-07 | [详情](#I-126) |
| I-127 | 强模型 JSON 围栏致 Judge/PlanReviewer/记忆提取解析全线失败（2026-06-07） | ✅ 已完成 | 2026-06-07 | [详情](#I-127) |
| I-128 | 巡检 Routine 被 `_is_no_progress` 假阳性误杀为 failed：点态停滞判定对 Judge 聚合分天然振荡零容忍（2026-06-29） | ✅ 已完成 | 2026-06-29 | [详情](#I-128) |
| I-129 | 强模型 Plan Review 在大型方案上超时（plan_review_timeout=60 过小 + 钩子重试预算错配）（2026-06-07） | ✅ 已完成 | 2026-06-07 | [详情](#I-129) |
| I-130 | `plan_review_hook` 模块级全局副作用（stdout 重定向 + 日志改道）经 import 泄漏，污染全套单测（CI backend-unit 3 例红）（2026-06-07） | ✅ 已完成 | 2026-06-07 | [详情](#I-130) |
| I-131 | Plan Review 8000 字符静默截断致大型方案 refine 闭环结构性死循环（Plan 提交未漏斗到 AskUserQuestion）（2026-06-07） | ✅ 已完成 | 2026-06-07 | [详情](#I-131) |
| I-132 | Routine 重启每次铸新工作分支，破坏「终生单一工作分支」不变量（2026-06-08） | ✅ 已完成 | 2026-06-08 | [详情](#I-132) |
| I-133 | 大型 PDF「Ingest from File」因 MCP 同步阻塞调用双重超时而失败（2026-06-08） | ✅ 已完成 | 2026-06-08 | [详情](#I-133) |
| I-134 | PDF 重试入口缺失且语义重叠：「断点续传」隐藏 + 「重新开始」能力缺失（2026-06-08） | ✅ 已完成 | 2026-06-08 | [详情](#I-134) |
| I-135 | 新建 Corpus 未消费全局默认 Embedding 模型（model_resolver 忽略 model_configs.is_default）（2026-06-08） | ✅ 已完成 | 2026-06-08 | [详情](#I-135) |
| I-136 | Wiki 目录节点「拖拽到顶层」刷新后回退（移动未持久化）（2026-06-08） | ✅ 已完成 | 2026-06-08 | [详情](#I-136) |
| I-137 | docker-compose perceives healthcheck 永假，service_healthy 依赖链阻塞全栈一键启动（2026-06-11） | ✅ 已完成 | 2026-06-11 | [详情](#I-137) |
| I-138 | 记忆检索机制全局断链：交互式主链路零接入、embedding 从未接线、零命中不可观测（2026-06-12） | ✅ 已完成 | 2026-06-12 | [详情](#I-138) |
| I-139 | brew 升级 postgresql@16 清除手装 pgvector，本机向量能力静默瘫痪（2026-06-12） | ✅ 已完成 | 2026-06-12 | [详情](#I-139) |
| I-140 | `cli.sh restart` Phase 3 报 `role "aigc" does not exist`——@16 `postgresql.conf` 残留 pg_cron 致 FATAL、@17 顶替触发角色缺失（2026-06-14） | ✅ 已完成 | 2026-06-14 | [详情](#I-140) |
| I-141 | negentropy-perceives `pip-audit` CI 失败：upstream 新增 17 CVE 未纳入忽略列表——4 包可升 1 包无修复（2026-06-18） | ✅ 已完成 | 2026-06-18 | [详情](#I-141) |
| I-142 | Dependabot 无补丁告警以「可接受风险」驳回——dompurify GHSA-x4vx / torch GHSA-rrmf（2026-06-19） | ✅ 已完成 | 2026-06-19 | [详情](#I-142) |
| I-143 | Dependabot 可补丁告警核销——undici CVE-2026-9697 / CVE-2026-9678（override 地板提至 7.28.0）（2026-06-19） | ✅ 已完成 | 2026-06-19 | [详情](#I-143) |
| I-144 | 全局版本号单一事实源（SSOT）落地；cognizes 版本自治与内部漂移遗留（2026-06-19） | ✅ 已完成 | 2026-06-19 | [详情](#I-144) |
| I-145 | `cli.sh restart` 健康检查超预算致整链中止 + 脏树 pull 惊吓提示 + perceives 冷启动 selenium 懒加载（2026-06-22） | ✅ 已完成 | 2026-06-22 | [详情](#I-145) |
| I-146 | Wiki 发布面板 ISR 时代 UI 残留移除：三步流水线指示器 + content-status 轮询 + 「5 分钟窗口」提示均与纯静态架构脱节（2026-06-22） | ✅ 已完成 | 2026-06-22 | [详情](#I-146) |
| I-147 | docs/ → wiki 排序随机 + frontmatter 泄漏渲染 | ✅ 已完成 | 2026-06-24 | [详情](#I-147) |
| I-148 | Memory Overview 后端检索串行 N+1 + 缺索引全表扫描 | ✅ 已完成 | 2026-06-26 | [详情](#I-148) |
| I-149 | PDF Fidelity Patrol 交付仅含 `patrol-candidate.md` 的 PR（候选产物落 worktree 被提交 + 引擎缺 no-op 终态）（2026-06-29） | ✅ 已完成 | 2026-06-29 | [详情](#I-149) |
| I-150 | Routine 多 Agent 归因落地 + orchestrator 集成测试跨文件 DB 累积假阳性（2026-06-29） | ✅ 已完成 | 2026-06-29 | [详情](#I-150) |
| I-151 | Session 列表大量无语义占位标题（「首次标题」/「标题 v2」/「会话标题自动生成」）写回 DB 且无法自愈（2026-06-30） | ✅ 已完成 | 2026-06-30 | [详情](#I-151) |
| I-152 | Judge 无历史锚点评分致 ±20 振荡、no_progress/oscillation 误杀收敛中任务（2026-07-02） | ✅ 已完成 | 2026-07-02 | [详情](#I-152) |
| I-153 | `decay_override` 死配置致经验记忆约 7-8 天全灭 + 检索反馈链断裂（2026-07-02） | ✅ 已完成 | 2026-07-02 | [详情](#I-153) |
| I-154 | GEPA 进化提案器 + 记忆检索权重自进化第一切片落地（2026-07-02） | ✅ 已完成 | 2026-07-02 | [详情](#I-154) |
| I-155 | `longitudinal_recheck` handler 模块漏入 bootstrap 元组，dispatch 报 `not registered`（2026-07-03） | ✅ 已完成 | 2026-07-03 | [详情](#I-155) |
| I-156 | 审批弹窗 `ingest_paper`「批准」无效、无法关闭致流程卡死（2026-07-04） | ✅ 已完成 | 2026-07-04 | [详情](#I-156) |
| I-157 | 审批弹窗「关掉一个又顶一个」——LLM 重试死循环 + 选择器死代码 + Stop 缺失（2026-07-04，I-156 续） | ✅ 已完成 | 2026-07-04 | [详情](#I-157) |
| I-158 | PDF 巡检状态仅在 Memory 标记，不精准 / 不可见 / 不可重试（2026-07-08） | ✅ 已完成 | 2026-07-08 | [详情](#I-158) |
| I-159 | 巡检态被「先 failed 后 cancelled」的 Routine 污染：succeeded/95 显示成 巡检失败·2（2026-07-08，I-158 续） | ✅ 已完成 | 2026-07-08 | [详情](#I-159) |
| I-160 | Perceives CI「Security Audit」因新增 `urlopen` 触发 bandit B310 未豁免致 job 红灯（2026-07-20） | ✅ 已完成 | 2026-07-20 | [详情](#I-160) |
| I-161 | 科普视频管线配置漂移：分集 README 复现命令与推荐位分叉，照跑即作废整集声纹缓存（2026-08-19） | ✅ 已完成 | 2026-08-19 | [详情](#I-161) |
| I-162 | 站点数字取自未水合 HTML 源码，把占位符写进口播（111 vs 331）（2026-08-19） | ✅ 已完成 | 2026-08-19 | [详情](#I-162) |
| I-163 | tts.py 漏写 --engine indextts 会静默用预置音色覆写整集克隆音频（2026-08-19） | ✅ 已完成 | 2026-08-19 | [详情](#I-163) |
| I-164 | 逐字稿「数字与汉字间加空格」的排版约定击穿中文归一化的年份规则，8 句成片读成「两千零二十六年」（2026-08-20） | ✅ 已完成 | 2026-08-20 | [详情](#I-164) |
| I-165 | 站点标注的规模数字与固定提交实测复算不一致（102/135/180/232 vs 141/191/241/255）（2026-08-21） | ✅ 已完成 | 2026-08-21 | [详情](#I-165) |
| I-166 | `ERR_PNPM_IGNORED_BUILDS` 在 esbuild 上是无害噪声——不要为消音改动跨集冻结文件（2026-08-21） | ✅ 已完成 | 2026-08-21 | [详情](#I-166) |
| I-167 | 半透明字幕底使「亮列连通段」侵入判据整片假报（500+ 条 WARN，画面实际干净）（2026-08-21） | ✅ 已完成 | 2026-08-21 | [详情](#I-167) |
| I-168 | `qa_frames --scene` 单值 store 使「多幕体检」静默只查末幕，`FAIL 0` 与全幕通过不可区分（2026-08-22） | ✅ 已完成 | 2026-08-22 | [详情](#I-168) |
| I-169 | TTS 长跑的 s/char 漂移到 1.5× 却无热告警——负载竞争与热节流是两种因，判据不可混用（2026-08-22） | ✅ 已完成 | 2026-08-22 | [详情](#I-169) |
| I-170 | 抽帧体检对「入场瞬态」结构性失明——落位态干净的越界能整段逃过 `--check`（2026-08-22） | ✅ 已完成 | 2026-08-22 | [详情](#I-170) |
| I-171 | 四集交付时长统一短 2.19 秒——数字取自非复算口径，且被抄到四个地方（2026-08-22） | ✅ 已完成 | 2026-08-22 | [详情](#I-171) |
| I-172 | `pipeline.py --series` 扇出丢弃子命令 flag——检查面被静默缩小的第四个面（2026-08-22） | ✅ 已完成 | 2026-08-22 | [详情](#I-172) |
| I-173 | 归档了上游 MIT 源码却没带许可声明——「取证归档」同时也是「再分发」（2026-08-22） | ✅ 已完成 | 2026-08-22 | [详情](#I-173) |
| I-174 | tts.py 显式 `--seed` 会改缓存摘要——单句补配变成整集重录，且旧缓存被新签名覆盖（2026-08-23） | ✅ 已完成 | 2026-08-23 | [详情](#I-174) |
| I-175 | pnpm 12 升级：嵌套工程 `install --ignore-workspace` 会**静默覆写根 lockfile**，故障延后到 Docker 才以「overrides 不符」现形（2026-09-01） | ✅ 已完成 | 2026-09-01 | [详情](#I-175) |
| I-176 | 组件存在却零调用：FadeUp 三度分镜承诺未进代码，~50 处布尔硬门瞬现无人拦（2026-09-03） | ✅ 已完成 | 2026-09-03 | [详情](#I-176) |
| I-177 | 3D 化重构把 flex 行改成 absolute 叠层，常驻条五 chip 塌陷重叠——A/B 对拍的「低差异」反而掩盖了它（2026-09-04） | ✅ 已完成 | 2026-09-04 | [详情](#I-177) |
| I-178 | 口播断言在事实源里没有锚点也能进成片——真实性纪律写在散文里，没有任何门在执行（2026-09-06） | ✅ 已完成 | 2026-09-06 | [详情](#I-178) |
| I-179 | 静态口径写死的官方数字会周期性陈旧——「31 个 hook 事件」四个月后变成 33（2026-09-06） | ✅ 已完成 | 2026-09-06 | [详情](#I-179) |
| I-180 | 3D 化「壳/井」用四条边框拼，读成一堆细线框——面色与 bg 同色时，3D 只剩棱线（2026-09-06） | ✅ 已完成 | 2026-09-06 | [详情](#I-180) |
| I-181 | 两个渲染进程并发写同一 mp4 → 索引损坏，抽帧 seek 全部落回第 0 帧，伪造出 52 条 WARN（2026-09-06） | ✅ 已完成 | 2026-09-06 | [详情](#I-181) |
| I-182 | 注释写对了、代码做反了：3D 层序只对了 z 一个维度，尺寸与色阶反向 —— 评审面复制了同一个反转所以也验不出来（2026-09-06） | ✅ 已完成 | 2026-09-06 | [详情](#I-182) |
| I-183 | reorder 字面量路由注册在 {id} 参数路由之后被吞——无路由测试的单体里，这类缺陷永远静默（2026-09-10） | ✅ 已完成 | 2026-09-10 | [详情](#I-183) |
| I-184 | test_migrations 在共享测试库上做全量降级循环，砸坏同会话全部后续集成测试——本地「大面积红」先查库再查码（2026-09-10） | ✅ 已完成 | 2026-09-10 | [详情](#I-184) |
| I-185 | 「已取代的并行实现」滞留仓库持续产生维护税——cognizes/cognizes-ui 退役（2026-09-10） | ✅ 已完成 | 2026-09-10 | [详情](#I-185) |
| I-186 | 架构图从 Mermaid 升级为「生成图 + 动效」：两条渲染链路互斥约束 + 无头采集产物的四个静默陷阱（2026-09-10） | ✅ 已完成 | 2026-09-10 | [详情](#I-186) |
| I-187 | 成片「体检全绿」却有四类画面缺陷：数值门的盲区清单 + 场景重写的系统性退化模式（2026-09-19） | ✅ 已完成 | 2026-09-19 | [详情](#I-187) |
| I-188 | I-187 复盘之后仍漏的两类画面缺陷：空镜与冻结素材异框（2026-09-19） | ✅ 已完成 | 2026-09-19 | [详情](#I-188) |
| I-189 | v4 评审收口：终端「真实输出」实为改写、5-F 映射方向写反、6-B 栅栏边界闪断与装置计数失实（2026-09-19） | ✅ 已完成 | 2026-09-19 | [详情](#I-189) |
| I-190 | 动效图例对文案覆盖不足 + archify 画中画看不清：2× 扩产与全屏切换的系统性收口（2026-09-20） | ✅ 已完成 | 2026-09-20 | [详情](#I-190) |
| I-191 | 装置清退只改了分镜「画面」列：30 条动效 WARN 里 19 条真退役、9 条陈年假标注、2 条门误报（2026-09-21） | ✅ 已完成 | 2026-09-21 | [详情](#I-191) |
| I-192 | 成片 47s 处 p0-10 句尾「Context」读成「Context text」：TTS 尾音节重复采样被 tts-store 逐代继承 + ASR 验证自证陷阱（2026-09-21） | ✅ 已完成 | 2026-09-21 | [详情](#I-192) |
| I-193 | 科普视频流水线机制外置为公开 skill（vibe-video）：机制/内容分仓与存量口径迁移（2026-09-21） | ✅ 已完成 | 2026-09-21 | [详情](#I-193) |
| I-194 | Skills 激活层悬空：Layer 1 目录指示调用的 expand_skill 从未挂载，连带 R6-b 在线 canary 门恒被跳过（2026-09-23） | ✅ 已完成 | 2026-09-23 | [详情](#I-194) |
| I-195 | 交互式对话 → 长期记忆链路断开 + 映射取证牵出的 7 处漂移：add_session_to_memory 零调用方、consolidation_jobs 只入队无消费者、force_refresh 被 TypeError 吞掉（2026-09-24） | ✅ 已完成 | 2026-09-24 | [详情](#I-195) |
| I-196 | 中文关键词检索失效：memories 与知识库的 tsvector 用 english 配置，整段汉字被切成单个 token，tsvector 关键词腿对中文子串全部落空（2026-09-24） | ✅ 已完成 | 2026-09-24 | [详情](#I-196) |
| I-197 | 审批门只接线两个工具：HIGH_RISK_TOOLS 与用户指南高估了审批覆盖面，能跑主机 Bash 的 invoke_claude_code 不在清单内（2026-09-24） | ✅ 已完成 | 2026-09-24 | [详情](#I-197) |
| I-198 | LLM 结构化决策点缺「闭合输出空间」纪律 + 3 个未注册 task key 与死配置：自动作答不校验选项成员、Judge/PlanReviewer 解析失败静默降 0 分、global_search 哨兵漏入 reduce（2026-09-24） | ✅ 已完成 | 2026-09-24 | [详情](#I-198) |
| I-199 | jev 集画面文字逐字复述口播，与烧录字幕叠成两层（2026-09-24） | ✅ 已完成 | 2026-09-24 | [详情](#I-199) |
| I-200 | vibe-video skill 2.0.0 移除全部历史兼容面：influence 工作区包装器 / pre-commit 钩子 / tts-store 缓存 / skeleton 登记四线失效（2026-09-25） | ✅ 已完成 | 2026-09-25 | [详情](#I-200) |
| I-201 | archify 全局 3.0.0 删除 guided-views 模块致录制静默空转 + 建图代理两漏网模式（2026-09-30） | ✅ 已完成 | 2026-09-30 | [详情](#I-201) |
| I-202 | @remotion/lottie 在 headless ANGLE 渲染确定性挂死 delayRender（ep4/ep5 双实证）（2026-09-30） | ✅ 已完成 | 2026-09-30 | [详情](#I-202) |
| I-203 | vibe-video chars_per_min 默认 280 与 story 档实测 254 漂移致首轮必减脂（2026-09-30） | ✅ 已完成 | 2026-09-30 | [详情](#I-203) |
| I-204 | 交付登记层系统性漂移：时长虚高×3 处 / 锚定率自矛盾 / 无源「43 块 cues」/ README 占位态×5 / _captions 归档缺口（2026-09-30） | ✅ 已完成 | 2026-09-30 | [详情](#I-204) |
| I-205 | ep5 终幕渐黑遮罩层级缺陷：顶层金句卡盖死收尾（2026-09-30） | ✅ 已完成 | 2026-09-30 | [详情](#I-205) |
| I-206 | ep1 checkchain-order 图 scan-claim 章录制帧率 17.0 < 18（2026-09-30，随 ep1 重制失效关闭 2026-10-02） | ✅ 已完成 | 2026-09-30 | [详情](#I-206) |
| I-207 | 共享冻结件修复后五集成片全部陈旧：重渲与重归档对账（2026-09-30，开放） | 🔄 进行中 | — | [详情](#I-207) |
| I-208 | 系列片头主题文案与字幕时序漂移（2026-10-06） | ✅ 已完成 | 2026-10-06 | [详情](#I-208) |
| I-209 | 系列片头耦合第一集：独立化为系列级种子并铺开五集（2026-10-08） | ✅ 已完成 | 2026-10-08 | [详情](#I-209) |
| I-210 | 媒体产物散状忽略规则漏斗：入库决策无登记面（2026-10-08） | ✅ 已完成 | 2026-10-08 | [详情](#I-210) |
| I-211 | 剧本换代中间态的已知红门与恢复条件（2026-10-07，开放——场景轮收口） | 🔄 进行中 | — | [详情](#I-211) |
| I-212 | archify 3.0.0 figure 导出与 capture-arch-diagram.mjs 4× 断言不兼容（2026-10-01，开放；2026-10-08 合并主干时编号撞车自 208 顺延） | 🔄 进行中 | — | [详情](#I-212) |
| I-213 | ep1 P6 复用图 five-layer-dependency 章节集误用记忆集视角：finale 亮错层（2026-10-02，开放；2026-10-08 合并主干时编号撞车自 209 顺延；待办须按主干 #1189 剧本换代 v3 的场景轮语境复核——2026-10-08 合并整树对齐后重制场景已删除、v1 场景集原样回座（five-layer views 亦为 v1 原状，缺陷态不在当前树），下列待办锚点（6-A/6-C 章、P6Finale、P0ForgetfulDoctor.tsx 等）均为已弃用重制实现的文件，重录对象以 v3 场景轮产出为准） | 🔄 进行中 | — | [详情](#I-213) |
| I-214 | 五集笔记层同概念多名：特指大语言模型的「模型/大模型」与 LLM 混用（2026-10-09，已修；本轮随 LLM 单名化统一收敛） | ✅ 已完成 | 2026-10-09 | [详情](#I-214) |
| I-215 | E1 场景层 hook 帧上下文错配：4 处入场动画丢失、1 处死样式、2 处死参数与消融面板 footer 不可见（2026-10-13，已修码待 v2 重渲吸收；2026-10-13 合并时编号撞车自 212 顺延——本侧 212 已被 archify 3.0.0 采集口径条目占用） | 🔄 进行中 | — | [详情](#I-215) |
| I-216 | 阶段①编制层系统性缺口：类比漏登进口播、穿透矩阵不满额、真值锚未钉（2026-10-09，E1 已修——横向待查；原编号 212，2026-10-13 主干内撞号自 212 顺延为 213，2026-10-14 并入本分支时再撞号——本侧 213 已被 ep1 复用图条目占用——二次顺延为 216） | 🔄 进行中 | — | [详情](#I-216) |
| I-217 | 「坏法/堵」准行话词族跨面清零：文档/配图/三集脚本直述化与媒体面分叉登记 | 🔄 进行中 | — | [详情](#I-217) |
| I-218 | 013 §2.1 三现象代表性核验：补现象四（模型侧根因）＋登记簿九簇 42 行扩容十簇 49 行 | 🔄 进行中 | — | [详情](#I-218) |
| I-219 | 013 §2 章题「第一性对象与理论锚」名不副实＋「第一性对象」生造术语全仓置换「研究对象」 | 🔄 进行中 | — | [详情](#I-219) |
| I-220 | Home Chat 新建 Session 后对话被路由到旧 Session（2026-05-10） | ✅ 已完成 | 2026-05-10 | [详情](#I-220) |
| I-221 | Memory content 字段被写入结构化 JSON 而非自然语言 | ✅ 已完成 | 2026-05-11 | [详情](#I-221) |
| I-222 | 升级 共享 DB 迁移版本超前致 cli.sh **启动期** alembic upgrade 失败（不止测试库）（2026-06-07） | ✅ 已完成 | 2026-06-07 | [详情](#I-222) |
| I-223 | Documents 页图片把自动文件名当 figcaption 显示 + 全局技能「卡片可见 ≠ Agent 可用」 | ✅ 已完成 | 2026-06-07 | [详情](#I-223) |
| I-224 | `backend-unit` CI 作业缺 Postgres 服务——全量单测连库失败（潜伏红，2026-06-07） | ✅ 已完成 | 2026-06-07 | [详情](#I-224) |
| I-225 | approve 后 CC 循环调用 ExitPlanMode 空耗 turns（2026-06-07） | ✅ 已完成 | 2026-06-07 | [详情](#I-225) |
| I-226 | context-layer v3 重制四坑：录制器 slug 推导 / pipeline 相对路径 / pre-TTS 门自锁 / 主题门钝配对 | ✅ 已完成 | 2026-10-16 | [详情](#I-226) |
| I-227 | context-layer 剧场类比整集返工：规约换挡后未回检存量 + 喻体命名渗入蓝图 | ✅ 已完成 | 2026-10-16 | [详情](#I-227) |
| I-228 | Memory Facts History 模态：缺 Esc 键关闭与 ARIA 语义 | ✅ 已完成 | 2026-05-04 | [详情](#I-228) |
| I-229 | Memory 浏览器实机验证 dev cookie 工具与 seed 数据备查 | ✅ 已完成 | 2026-05-04 | [详情](#I-229) |
| I-230 | issue.md 双层结构整改与 ID 命名空间迁移（ISSUE-NNN → I-NNN） | 🔄 进行中 | — | [详情](#I-230) |
| I-231 | Perceives Security Audit 复发（2026-10-17 增补 58 条）：docling 家族真升级 + 最小修复线收敛 + 一条无 fix 豁免 | ✅ 已完成 | 2026-10-17 | [详情](#I-231) |
| I-232 | 013 蓝图用词整改收尾：「锚」字行话与挂点/负发现等自造词，连图与兄弟文档统一落改 | ✅ 已完成 | 2026-10-22 | [详情](#I-232) |
| I-233 | archify 文档仍称「`.mmd` 是唯一可编辑源」，与 3.0 candidate JSON 为 SSOT 的现状不符 | 🔄 进行中 | — | [详情](#I-233) |
| I-234 | 视频文案与前置文档「拆/失效」词族整改：语义位分档落改 + 图示资产待重录登记 | ✅ 已完成 | 2026-10-22 | [详情](#I-234) |
| I-235 | 014 §3 三空间机制讲透：命名空间地图 + 单步沙盘 + 新图 openviking--namespace + 全篇缩写首现注解（含 peers/skills 两处事实修正） | ✅ 已完成 | 2026-10-22 | [详情](#I-235) |
| I-236 | 精读文档批量「缩写/术语首现注解」落改（11 篇 527 处）+ 机制章走查审计（24 缺口登记待补） | ✅ 已完成 | 2026-10-23 | [详情](#I-236) |
| I-237 | PR #1205 双 failing check 修复：source-map-js GHSA-68fv-2mgg-jv7q 全仓 override（根 + 15 分集）+ perceives 六包安全地板（pillow 13.0.0 等 48 条新报 advisory） | ✅ 已完成 | 2026-10-23 | [详情](#I-237) |
| I-238 | 014 OpenViking 精读零信源原图：五渠道普查补入 10 张原图（新建 source-figures 资产库）+ 随图更正 §7/§9.1–§9.3 七处时效与出处 | ✅ 已完成 | 2026-10-25 | [详情](#I-238) |
| I-239 | agent-harness 178 DSA 精读入库：三源首读（repo@4e622643 + 站点 + 论文）+ 五机制原型 + 双 archify 图 + 信源原图 5 张（含交付后增补 4 张批次） | ✅ 已完成 | 2026-10-27 | [详情](#I-239) |
| I-240 | Dependabot 54 条批量处置：backend 11 包收敛升级（mcp 上界防 2.x）+ katex 0.18 override（rehype-katex 卡 ^0.16）+ fast-uri 全仓 override（根 + 15 分集）+ perceives 七包防 CI 红头 + dismiss 2 条有据告警 | ✅ 已完成 | 2026-10-28 | [详情](#I-240) |
| I-241 | agent-harness 181 Agent4Sci 精读入库：信源 URL 伪报核验 + 四原图管线 + 首个「评测协议型」精读 | ✅ 已完成 | 2026-10-29 | [详情](#I-241) |
| I-242 | model-architecture 250 线性注意力精读入库：微信 3 万字长文 + 10 信源对账 + KDA/DeltaNet/GDN 原型（顺序 vs 分块 4.4e-16）+ 双 archify 图 + 新开分组 | ✅ 已完成 | 2026-10-30 | [详情](#I-242) |
| I-243 | self-evolution 145 Trustworthy RSI 精读入库：webReader 幽灵全文的元数据域漏核（作者块 12 人被幻影为单作者） | ✅ 已完成 | 2026-10-30 | [详情](#I-243) |
| I-244 | agent-harness 182 dsh-superagent 精读入库：微信原文反爬的证据分级降级与「文章 vs 仓库」零实现清单 | ✅ 已完成 | 2026-11-01 | [详情](#I-244) |
| I-245 | knowledge 写端点鉴权缺位（optional 模式 fail-open、035 声称 RBAC 但零执行）：聚合层统一注入 knowledge:write 守卫 + 机器调用方 service token + 覆盖门 | ✅ 已完成 | 2026-11-02 | [详情](#I-245) |
| I-246 | #1220 分集目录两级化后路径深度回归（单层 glob/正则/parents[N] 失配）：系列钩子死链、TTS 元数据漏入库、archify html 被剥空白、分集脚本脱离 lint、287 条链接失效 | ✅ 已完成 | 2026-11-03 | [详情](#I-246) |
| I-247 | Jev 精读 200 换代重写（上游 Jev 1.14.0 + 规约换代：总类比/考评实录退场 + 字数门 6000）：四桶审计重写并同步入站指针 | ✅ 已完成 | 2026-11-03 | [详情](#I-247) |
| I-248 | 知识库平台图文混合索引进范围 + 三项扩展能力预留（KG 联邦/源系统回写 hook/云厂商知识源）：version_key 纳媒体清单、caption 缓存键含语境、P2-8/9 新任务与两图重渲 | ✅ 已完成 | 2026-11-04 | [详情](#I-248) |
| I-249 | Physical AI monograph 精读入库（251）：新分组、双图、原型与登记面 | ✅ 已完成 | 2026-11-05 | [详情](#I-249) |
| I-250 | Agent-Reflex 精读入库（252）：双图、原型、四原图与登记面 | ✅ 已完成 | 2026-11-06 | [详情](#I-250) |
| I-251 | Omnimodal Embeddings 综述精读入库（253）：双 archify 图、四原图、原型与登记面 | ✅ 已完成 | 2026-11-07 | [详情](#I-251) |
| I-252 | 知识库平台吸收 Omnimodal Embeddings 综述增强：golden set 举证纪律、modality gap 结构性上限与非目标边界 | ✅ 已完成 | 2026-11-07 | [详情](#I-252) |
| I-253 | Anthropic Agent 记忆精读入库（254）：四层存储 × dreaming 五动作、原图授权入库与字数门 4000 | ✅ 已完成 | 2026-11-08 | [详情](#I-253) |
| I-254 | 013 沉淀轴吸收 Anthropic Agent 记忆精读（254）：巩固消费端动作类型学、写入拓扑与 salience 判据 | ✅ 已完成 | 2026-11-08 | [详情](#I-254) |
| I-255 | claude-code-harness 系列：片头空白压到约 1s、配音 atempo 提速 1.25×（20 集全量重渲交付） | ✅ 已完成 | 2026-11-08 | [详情](#I-255) |
| I-256 | claude-code-harness ep01《Agent Loop》逐字稿、分镜与策划案公理化重构与声画咬合 | ✅ 已完成 | 2026-11-08 | [详情](#I-256) |
| I-257 | OpenViking 本地 Ollama 迁移观察期：11-11 超时破线后经 I-259 全程治理与冻结，11-13 切云上线后观察期终结（服务云端槽位运行中） | ✅ 已完成 | 2026-11-13 | [详情](#I-257) |
| I-258 | OpenViking 迁移备份件清理：旧 1536 维向量库与旧网关配置（到期 2026-11-17） | 🔄 进行中 | — | [详情](#I-258) |
| I-259 | OpenViking vlm 槽本地轻量化全程：三代模型切换、输出帽耦合根因、到达率死局与用户裁决冻结 | ✅ 已完成 | 2026-11-12 | [详情](#I-259) |
| I-260 | OV 云端 vlm 供应商现价评估与 GLM 免费档实证否决（终选公司平台 production 并于 11-13 执行上线，210 条排水 100% 挽回） | ✅ 已完成 | 2026-11-13 | [详情](#I-260) |
| I-261 | Slack「AI in Slack」精读：文档站 .md 导出缺代码块、返工行号错位与题面内嵌答案前提 | ✅ 已完成 | 2026-11-29 | [详情](#I-261) |
| I-262 | MoneyPrinterTurbo 精读入库（257）：以配音长度为基准的流水线、代码库全文通读分工与源稿对账复判 | ✅ 已完成 | 2026-11-29 | [详情](#I-262) |
| I-263 | SkillCycle 精读入库（258）：独立审计补出待核表漏登的 30 句、多页原图两页入文、编号撞车改号与四测三题已知局限 | ✅ 已完成 | 2026-11-29 | [详情](#I-263) |
| I-264 | 精读笔记 259（原 146，RSI Control）目录偏离固定九节模板：按 guided-learn 模板重组、校准字数门口径并改编号 | ✅ 已完成 | 2026-12-02 | [详情](#I-264) |
| I-265 | TradingAgents 精读入库（261）：源码数字写法、参考号 URL 前缀互串、否定性断言拆实测行、拆行顺延 K 号，与四测三项已知局限 | ✅ 已完成 | 2026-12-05 | [详情](#I-265) |
| I-266 | Pi 精读入库（262）：源稿对账返工四轮、编号标签与计数类论断、漏登的新鲜度句、答案键与压缩后主线失配，与四测一项已知局限 | ✅ 已完成 | 2026-12-06 | [详情](#I-266) |
| I-267 | Wiki 发布改成只靠文件、不连数据库：演练和本地预览共用 `out/` 会把草稿推上线、token 会留在磁盘和钥匙串里、「不写 HOME」要量才知道、bash 3.2 吞变量名 | ✅ 已完成 | 2026-12-26 | [详情](#I-267) |
| I-268 | 配音提速脚本在本仓与 vibe-video 各留一份实现：收编后原处没换成转发，两份并存 22 天 | ✅ 已完成 | 2026-12-26 | [详情](#I-268) |
| I-269 | 高危以上安全告警一轮升完（后端、转换程序、前端与 30 个视频子工程）：地板写闭区间、下架的 microsandbox 钉直链、pypdf 跨到 7、Remotion 写死的 ws 与 zod 用 override 抬 | ✅ 已完成 | 2026-12-26 | [详情](#I-269) |
| I-280 | 点名 mineru 转 PDF：按页段转换每段多一页，正文引用的图一张都没交出来 | ✅ 已完成 | 2026-12-27 | [详情](#I-280) |

---

<a id="I-001"></a>

## I-001：Catalog 页空状态隐藏「添加根节点」入口

- **表因**：用户在 `/knowledge/catalog` 选中 Corpus 后，页面始终显示「暂无目录节点」，没有任何可点击的创建入口，陷入死胡同。
- **根因**：`apps/negentropy-ui/app/knowledge/catalog/_components/CatalogTree.tsx` 对 `nodes.length === 0` 进行了 early return，把「添加根节点」按钮与空态占位耦合在同一分支渲染，空态直接吞掉了主操作。
- **处理方式**：将操作区（`添加根节点` 按钮）拆为常驻 DOM，空态仅负责展示文案；同时让「添加子节点」hover 可见、事件 `stopPropagation` 与节点选中解耦。
- **后续防范**：UI 空态绝不允许隐藏“唯一可用主动作”。任何 early return 分支在评审时必须明确核对“有没有误伤用户入口”。
- **同类问题影响**：所有「列表 + 主动作」页面（Documents、Corpus、Wiki Publications 等）都需按此模式复核。
- **2026-04-24 回归复盘（见 I-014）**：当时把「空态隐藏主操作」当作入口缺失修复，将「添加根节点」按钮从「nodes 为空时才显示」改为「恒常可见」——但**未区分 `nodes=[]`（已选 Catalog 且树为空）与 `parent_context=null`（尚未选中 Catalog）这两个正交维度**，致「添加根节点」按钮在未选 Catalog 语境下亦暴露，叠加 URL 模板字符串空段 + Next.js 动态路由归一化的跨组件漂移，两年半后再次以 `405 Method Not Allowed` 的形态复活。**教训**：空态修复必须同时审视所有前置上下文维度（父对象是否存在 / 祖父对象是否选中 / 权限是否足够），不能把「数据为空」与「上下文缺失」合并为同一分支。

---

<a id="I-002"></a>

## I-002：`sync_entries_from_catalog` 死代码 + 契约缺口

- **表因**：Wiki 管理侧无法将 Catalog 已编撰的目录结构同步到 Publication；即使手工调用也丢失层级、索引顺序与首页标记。
- **根因**：
  1. `apps/negentropy/src/negentropy/knowledge/wiki_service.py` 的 sync 方法**不递归子树**、**不写 `entry_order`**、**无 Markdown 就绪校验**、**slug 冲突直接 `IntegrityError`**；
  2. `api.py` **未暴露** HTTP 端点，方法沦为事实上的死代码；
  3. `WikiDao.get_nav_tree` 仅返回扁平列表，前端无法还原层级。
- **处理方式**：
  1. 重写 `sync_entries_from_catalog`：递归 subtree、Materialized Path 输出 `entry_order` JSON 数组、校验 `markdown_extract_status == "completed"`、slug 冲突递增兜底（`-2`/`-3`/...）、幂等清理未覆盖的既有条目并返回 `{synced_count, removed_count, errors}`；
  2. `errors` 采用规范化前缀：`skip:<doc_id>:markdown_not_ready` / `skip:<doc_id>:no_content` / `renamed:<doc_id>:<old>→<new>`；
  3. 新增 `POST /knowledge/wiki/publications/{pub_id}/sync-from-catalog` 端点，使用 `async with AsyncSessionLocal() as db:` 对齐既有 Wiki 端点风格；
  4. `get_nav_tree` 改嵌套结构，为“仅因层级合成”的容器节点保留 `entry_id is None`（前端据此渲染不可点击的分组标题）。
- **后续防范**：
  1. Service 方法若长期未被 API 或调度链路消费，需在评审中显式标注 `# TODO: expose-later` 或直接删除，避免“看似完备、实则死代码”的虚假安全感；
  2. 契约型方法（sync / migrate / rebuild）必须配合端点 + 单元测试一并落地；
  3. 批量写入路径必须主动做“已用 key 集合”的冲突兜底，不能寄希望于 DB 约束直接抛错。
- **同类问题影响**：其它 `*_service.py` 中未被 `api.py` 调用的“契约型方法”需要同步排查是否同样沦为死代码。

---

<a id="I-003"></a>

## I-003：SSG 路由不支持层级 slug

- **表因**：Wiki 文档页 URL 含 `/`（如 `/docs/engineering/architecture/overview`）时，`negentropy-wiki` SSG 渲染 404。
- **根因**：`apps/negentropy-wiki/src/app/[pubSlug]/[entrySlug]/page.tsx` 使用单段动态路由，`entry_slug` 中的 `/` 被 Next.js 视作路径分隔符，无法命中单段参数。
- **处理方式**：
  1. 路由目录迁移为 catch-all：`[pubSlug]/[entrySlug]` → `[pubSlug]/[...entrySlug]`；
  2. `generateStaticParams` 把每个 entry 的 slug 按 `/` 分段：`entrySlug: entry.entry_slug.split("/")`；
  3. 页面通过 `const slug = Array.isArray(entrySlug) ? entrySlug.join("/") : entrySlug;` 还原查询键；
  4. 链接侧直接 `<Link href={`/${pubSlug}/${entry_slug}`}>`，浏览器会自动按 `/` 分段为 catch-all。
- **后续防范**：引入“层级化 URL”设计时，必须率先确认路由模式为 catch-all；包含 Materialized Path 的字段需有明确约定（`/` 作为层级分隔符而非字面量）。
- **同类问题影响**：其他 SSG 页面（如未来可能的 `/docs/[...path]`、`/blog/[...slug]` 等）若引入嵌套 slug，需同步审阅路由段形态。

---

<a id="I-004"></a>

## I-004：Frontend slug 字符集与后端正则不一致

- **表因**：用户以中文名创建 Catalog 节点后，前端生成的 slug 含中文字符，同步到 Wiki 时后端正则 `^[a-z0-9]+(?:-[a-z0-9]+)*$` 拒收，整次 sync 报错。
- **根因**：`CreateNodeDialog.tsx` 的 `slugify()` 最初保留了 `\u4e00-\u9fff`（中文 Unicode 段），与 `wiki_service.py` 仅接收 ASCII 的约束矛盾。
- **处理方式**：前端 `slugify()` 统一为 ASCII-only：`[^a-z0-9]+ → "-"`；若结果为空则回退 `untitled`，UI 提示用户可手动覆盖。
- **后续防范**：当前后端对同一语义字段有独立正则时，需建立“契约一致性测试”或在 `schemas` 中提炼共享常量，防止双端漂移。
- **同类问题影响**：所有前端 slug/id 生成点（Publication、Entry、Node、Corpus）都需对齐统一字符集。

---

<a id="I-005"></a>

## I-005：废弃端口守护成为熵源

- **表因**：用户反馈「Google Auth 回调仍指向 `http://localhost:6600/auth/google/callback`」，怀疑本轮 PR 把后端端口从 `:3292` 回退到 `:6600`。
- **根因**：项目早期完成 `:6600` / `:6666` → `:3292` 迁移时，为保兼容在 `apps/negentropy-ui/lib/server/backend-url.ts` 引入 `applyLegacyPortMigration()`（localhost 自动改写 + 一次性告警），并在 `.env.example` / `docs/architecture/development.md` / `tests/unit/lib/server/backend-url.test.ts` 多处留存「历史端口会被自动迁移」的文案与白名单。迁移已完成数月，守护机制却仍让 `6600` 作为「合法白名单值」持续循环出现，与真正的配置残留（本地 `.env` / Google Cloud Console OAuth 授权重定向 URI 白名单）互相掩盖，形成典型「熵增陷阱」。经 `git log` 取证本轮 PR 的 7 个 commits 均未改动端口/回调/API_BASE 配置——用户看到的 `:6600` 实为环境侧残留，而非代码回退。
- **处理方式**：
  1. 彻底删除 `LEGACY_LOCAL_PORTS` / `applyLegacyPortMigration` / `isLegacyLocalhostUrl` / `__resetLegacyPortWarningsForTests` / `LOCAL_HOSTS` / `CURRENT_BACKEND_PORT` / `warnedUrls` 及配套的 `pickFirstNonEmpty` 辅助；`backend-url.ts` 精简为纯 SSOT（约 50 行）；
  2. 对应测试从 ~180 行精简至 ~95 行，仅保留「默认值」「优先级链」两组用例；
  3. `.env.example` 删除 2 行迁移守护注释；`docs/architecture/development.md` 删除整段「迁移守护」block quote；
  4. `docs/sso.md` 保留一行运维提示，指引同步更新本地 `.env` 与 Google Cloud Console OAuth 授权重定向 URI 白名单；
  5. CHANGELOG.md 在 `### Removed` 段落登记，与 Keep a Changelog 语义对齐。
- **后续防范**：
  1. 兼容层 / 守护层**必须**附带「退役期」——提前约定「迁移完成 N 版本后强制删除」，避免守护永久化沉淀为熵源；
  2. 废弃值本身即为熵源，不要以「测试夹具需要断言」为由保留白名单常量；
  3. 配置迁移完成时，CHANGELOG 须同步登记「守护退役」，而非只记录「迁移完成」；
  4. 线上故障排查先分清「代码层残留」与「环境层残留」再下判断——前者 `git log` / `git show` 可证伪，后者需检查本地 `.env` 与第三方控制台（Google Cloud Console、Auth0、AWS Cognito 等）。
- **同类问题影响**：所有「兼容旧值的运行时守护」（legacy API path 兼容、旧协议字段映射、deprecated flag 转译、历史 DB 列回退读取）都应按相同原则审视，不要在完成迁移后继续保留。

---

<a id="I-006"></a>

## I-006：Knowledge / Memory 未登录引导页 Dark Mode 失效

- **表因**：未登录用户访问 `/knowledge/*`、`/memory/*` 时，展示的「需要登录以继续」引导页始终以亮色渲染（背景 `zinc-50`、标题黑字），即使站点 / 系统已切 Dark Mode；而 Home（`/`）页面同款引导在暗色下表现正常，整站风格割裂。
- **根因**：`apps/negentropy-ui/components/providers/AuthGuard.tsx` 的 `loading` 与 `unauthenticated` 两个分支硬编码 `bg-zinc-50` / `text-zinc-900` / `text-zinc-500` / `bg-black text-white` 等仅亮色 Tailwind 类，**未提供任何 `dark:` 变体**；Home 页 `app/page.tsx` L34–65 承载的同款引导却已补齐 `dark:bg-zinc-950` / `dark:text-zinc-400` / `dark:text-zinc-100` / `dark:bg-white dark:text-black`——两处 UI 形成事实上的双源漂移。Tailwind v4 `@variant dark (&:where(.dark, .dark *))` + `next-themes` `attribute="class"` 主题链路（`app/layout.tsx` L33–49、`app/globals.css` L2 / L73–93）本身正常，`AuthGuard` 的硬编码浅色类「截流」了 `.dark` cascade。Knowledge / Memory 仅通过各自的 `layout.tsx` 将子路由包裹进 `AuthGuard`，因此症状在该两个 section 必现、在不走 `AuthGuard` 的 Home / Admin / Interface / Settings 等处不可见。
- **处理方式**：在 `AuthGuard.tsx` 两个分支补齐 6 处 `dark:` 变体（loading 容器 `dark:bg-zinc-950 dark:text-zinc-400`；unauth 容器 `dark:bg-zinc-950`；eyebrow / 副文案 `dark:text-zinc-400`；主标题 `dark:text-zinc-100`；登录按钮 `dark:bg-white dark:text-black dark:hover:bg-zinc-200`），语义与 Home 页 `app/page.tsx` 逐字对齐；`app/knowledge/layout.tsx` / `app/memory/layout.tsx` 调用点零改动，已登录路径 `return <>{children}</>` 完全不受影响。
- **后续防范**：
  1. **路由级登录墙 UI 必须覆盖 Dark Mode**：所有 auth 守卫、empty state、error boundary 等「脱离业务内容树」的全屏渲染组件，CR 必须检查是否有 `dark:` 变体与根布局 `bg-zinc-50 dark:bg-zinc-950` 语义一致；
  2. **双源 UI 即是熵源**：`AuthGuard` 未登录分支与 Home 页未登录引导已完全重复，后续应抽取 `<LoginPrompt />` 共享组件（AGENTS.md「Reuse-Driven / Single Source of Truth」），避免后续再出现「一处修了另一处没修」的主题 / 文案漂移；
  3. 新增或复制「全屏容器」类组件时，优先从既有正确样例（如 `app/page.tsx`）拷贝类名而非从零写起，降低遗漏 `dark:` 的概率。
- **同类问题影响**：所有未走根布局 body 背景级联、而是以「全屏 fixed / `h-screen` 容器 + 自绘背景」方式渲染的组件（`AuthGuard`、潜在的 `ErrorBoundary` 全屏态、`MaintenancePage`、`UpgradeRequiredGate` 等）都应按相同原则复核；Tailwind v4 `@variant dark` 仅解决「可级联的 token」，对硬编码的 `bg-*` / `text-*` 字面量无能为力——这是 Tailwind 一直以来的「显式优于隐式」契约，不是 bug，而是编写规范问题。

---

<a id="I-007"></a>

## I-007：Catalog / Wiki BFF 代理上游前缀缺失导致 404

- **表因**：用户在 `/knowledge/catalog` 页选中 Corpus、点击「添加根节点」，填写 name 后点「创建」，前端弹出 `Failed to create catalog node: Not Found`；网络面板显示 `POST /api/knowledge/catalog` 的上游响应 `{"detail":"Not Found"}`。同批次 Wiki 新建发布 / 发布详情 CRUD / publish / unpublish / 条目列表 / Nav Tree / sync-from-catalog / entry content 亦全链路不可用，但此前因 Catalog 空态隐藏按钮（I-001 已修）、Wiki 列表零态等表现被噪声掩盖，未被发现。
- **根因**：`apps/negentropy-ui/app/api/knowledge/` 下 Catalog（5 个文件）+ Wiki（8 个文件）共 **13 个 BFF 代理** 的 `path` 参数误写为不含 `/knowledge` 前缀的裸路径（如 `/catalog/nodes`、`` `/wiki/publications/${pubId}/publish` ``）。`knowledge/_proxy.ts` 的 `new URL(path, baseUrl)` 仅拼接 baseUrl 与 path，**不在代理层补前缀**；而后端 `knowledge_router` 由 `APIRouter(prefix="/knowledge")` 声明、`engine/bootstrap.py` 以 `app.include_router(knowledge_router)`（不加额外 prefix）挂载，真实路由为 `/knowledge/catalog/**` / `/knowledge/wiki/**`——于是代理转发落到 `/catalog/**` / `/wiki/**`，直接被 FastAPI 404。对照 Memory 域 14 条、Interface 域 22 条、Knowledge 域既有 17 条（`base/*` / `dashboard` / `documents` / `graph` / `pipelines` / `stats` / `search`）全部遵循「path 自带域前缀」的跨域约定，本批漂移完全孤立，属于早期新建代理路由时复制粘贴自后端函数装饰器（`@router.post("/catalog/nodes")`）而漏写父级 prefix。**二阶不一致**：后端 `create_catalog_node(body: _CatalogNodeCreateReq, corpus_id: UUID = Query(...))` 将 `corpus_id` 声明为 Query 参数，`_CatalogNodeCreateReq` body schema 不含此字段；而前端 `features/knowledge/utils/knowledge-api.ts::createCatalogNode()` 把 `corpus_id` 和其它字段一起塞进 body——即使路径前缀修复，后端也会因缺失 query 参数返回 422。**三阶跨域不对称**：Knowledge / Memory / Interface 三个 `_proxy.ts` 的 `proxyGet` / `proxyDelete` / `proxyGetBinary` 都显式转发 `new URL(request.url).search` 至上游，但 `proxyPost` / `proxyPostFormData` / `proxyPatch` 全部遗漏该步骤（三域共 6 处缺失）——此前 3 域从未出现「POST/PATCH + Query 参数」组合，故该缺陷潜伏至今；`createCatalogNode` 改走 query 后立即将其暴露（新增集成测试的第一轮运行即命中）。
- **处理方式**：
  1. 批量补齐 13 处 `path` 参数为含 `/knowledge` 前缀的绝对路径（`/catalog/nodes` → `/knowledge/catalog/nodes` 等），与 Memory/Interface 域及 Knowledge 域既有 17 条正确路由 100% 同构；
  2. 改造 `createCatalogNode`：解构 `corpus_id` 到 `URLSearchParams` 构造 query string，剩余字段保留在 body，`fetch` URL 改为 `/api/knowledge/catalog?corpus_id=...`，对齐后端 Pydantic/FastAPI 契约；调用点 `CreateNodeDialog.tsx` 零改动（`CreateCatalogNodeParams` 入参形状不变）；
  3. 在 `apps/negentropy-ui/app/api/knowledge/_proxy.ts` 顶部沉淀 SSOT 约定头注释，明确「所有 `path` 参数必须含 `/knowledge` 前缀」，列出正反例并指向 Memory / Interface 同构参考；
  4. 在 Knowledge / Memory / Interface 三域 `_proxy.ts` 的 `proxyPost` / `proxyPostFormData` / `proxyPatch` 中补齐 `upstreamUrl.search = new URL(request.url).search`（共 6 处），与同域 `proxyGet` / `proxyDelete` / `proxyGetBinary` 结构对称；空 search 恒等 no-op，对任何既有调用零影响；
  5. 新增 `apps/negentropy-ui/tests/integration/knowledge-catalog-route.test.ts` mock-fetch 集成单测，断言 `POST` 上游落到 `http://localhost:3292/knowledge/catalog/nodes?corpus_id=<uuid>`（覆盖「路径前缀」与「search 转发」两条回归主线），并断言 404 错误体透传。
- **后续防范**：
  1. **建立 BFF 代理契约单测模板**：每个 `app/api/<domain>/**/route.ts` 至少一个 mock-fetch 单测断言上游 URL 精确形状（参考 `knowledge-stats-route.test.ts` / 本次新增的 `knowledge-catalog-route.test.ts`），把「路径漂移」这一类低级错误前移到 CI，Memory / Interface / Knowledge 三域均需覆盖；
  2. **前后端共享契约优先**：后端参数位置（body vs query vs path）与前端 API 客户端须严格对齐 FastAPI 函数签名这一唯一 SSOT，CR 时若见 `Query(...)` 类注解，同步检查调用侧；
  3. **新增代理路由时对照既有正确样例**：复制 `knowledge/documents/route.ts` / `base/route.ts` 这类已落地正确模板，不要从后端装饰器的 `@router.post("/...")` 逆推（后端 `APIRouter.prefix` 与端点 `path` 是分离的两段，裸看装饰器会遗漏前缀）；
  4. **禁止仅以「列表零态」掩盖 API 故障**：`fetchCatalogTree` / `fetchWikiPublications` 这类在数据为空时早退的函数，需在网络层把真正的 404/422 错误暴露到 UI 提示层（toast / inline banner），避免「页面看起来一切正常，实际后端完全不通」的症状潜伏期拉长。
- **同类问题影响**：
  1. 可选的「BFF 代理 SSOT 重构」——把 `/<domain>` 前缀内化到 `_proxy.ts`、让 path 参数只写 `/catalog/...` / `/wiki/...` / `/memory/...`；但需跨 3 域（Memory 14 / Interface 22 / Knowledge 30）同步推进，爆炸半径大，建议作为专题 issue；短期以头注释 + 契约单测守护即可；
  2. `fetchCatalogNodes` 与对应的 `GET /api/knowledge/catalog` 代理目前无调用方（`features/knowledge/index.ts` 仅 re-export），且后端不存在 `GET /knowledge/catalog/nodes` 端点（仅提供 `GET /knowledge/catalog/tree/{corpus_id}` 与 `GET /knowledge/catalog/subtree/{node_id}`），属于死导出；下一轮梳理时可删除或补后端分页列表端点，本次不扩大爆炸半径。

---

<a id="I-008"></a>

## I-008：python-dotenv 跨设备符号链接覆盖（CVE-2026-28684）告警

- **表因**：GitHub Dependabot 报告 Alert #87（[GHSA-mf9w-mj56-hr94](https://github.com/advisories/GHSA-mf9w-mj56-hr94) / [CVE-2026-28684](https://nvd.nist.gov/vuln/detail/CVE-2026-28684)，CVSS 3.1 = 6.6 Medium，CWE-59/61），受影响 manifest 为 `apps/negentropy/uv.lock` 中锁定的 `python-dotenv==1.2.1`。
- **根因**：上游 `dotenv/main.py::rewrite()` 在 `set_key()` / `unset_key()` 中先写 `/tmp` 临时文件再 `shutil.move()` 替换 `.env`；当 `/tmp` 与目标位于不同设备（Linux tmpfs 常态）时，`os.rename()` 失败回退到 `shutil.copy2()`（`follow_symlinks=True`），若 `.env` 是攻击者预置的符号链接，会**沿链接**写入真实目标文件，导致任意可写文件被 `.env` 格式内容覆盖；确定性触发，无需竞态。本仓库 `python-dotenv` 为**间接依赖**（`pydantic-settings` / `litellm` / `microsandbox` 传递引入），且 `grep -rn 'set_key|unset_key|from dotenv|import dotenv' apps/negentropy` 全仓零命中——实际利用面极小，但告警信号需闭合以维持 Security 面板基线。
- **处理方式**：
  1. `apps/negentropy` 工作目录执行 `uv lock --upgrade-package python-dotenv`，将锁文件中 `python-dotenv` 由 `1.2.1` → `1.2.2`（上游已在 1.2.2 中改为 `os.replace()` + 同目录临时文件 + 默认 `follow_symlinks=False`），仅锁文件三行 hash/版本变更；
  2. `uv lock --dry-run --upgrade-package python-dotenv` 预演证实零级联漂移，`uv sync --locked` 与 `importlib.metadata.version('python-dotenv')` 双向印证运行期落盘 1.2.2；
  3. 不新增 `python-dotenv` 为 `apps/negentropy/pyproject.toml` 直接依赖——约束由 `pydantic-settings>=2.12.0`（要求 `python-dotenv>=0.21`）传递满足，违反「最小干预」原则且徒增维护面。
- **后续防范**：
  1. **Dependabot 告警「间接依赖」的统一处理范式**：优先走锁文件 `uv lock --upgrade-package <name>` 单包定点升级，避免 `uv lock --upgrade` 引发的大范围漂移；验证闭环为 dry-run → sync → 运行期 `importlib.metadata.version` 三重交叉；
  2. **Negative Prompt**：严禁把本仓库未调用的间接依赖「提级」为直接依赖来绕过告警——上游 patch 版本升级才是唯一正解；
  3. **Defense in depth**：仓库中若未来引入 `dotenv.set_key` / `unset_key` 调用，须显式传 `follow_symlinks=False`（1.2.2 已是默认），并在 CR 中检查 `.env` 写入路径是否位于用户可控目录。
- **同类问题影响**：
  1. 所有「通过 `uv.lock` 传递锁定」的 pip 生态告警均可复用该范式；同类间接依赖 patch 升级应优先锁文件单包路径；
  2. `apps/negentropy/uv.lock` 中 `pydantic-settings` / `litellm` / `microsandbox` 是 `python-dotenv` 的上游引用方，未来若需进一步约束可在 pyproject 中加 `"python-dotenv>=1.2.2"` 作为安全下限（本次不做，等 Dependabot 后续再触发时再评估）；
  3. 对于**被项目代码直接调用**的安全告警（非本次形态），除锁文件升级外还需审计调用点语义是否需要补充 hardening 参数（如本 CVE 的 `follow_symlinks=False`）。

---

<a id="I-009"></a>

## I-009：Catalog 创建日志覆写 `LogRecord.name` 导致 500

- **表因**：用户在 `/knowledge/catalog` 创建目录节点时，接口返回 `{"error":{"code":"KNOWLEDGE_UPSTREAM_ERROR","message":"Internal Server Error"}}`，Uvicorn 堆栈落到 `CatalogDao.create_node()` 的 `logger.info("catalog_node_created", extra=...)`。
- **根因**：`apps/negentropy/src/negentropy/knowledge/catalog_dao.py` 直接使用标准库 `logging.getLogger(...)`，其 `extra` 会写入 `logging.LogRecord`；代码把业务字段 `name` 放进 `extra`，与 `LogRecord.name` 保留属性冲突，Python 直接抛出 `KeyError: "Attempt to overwrite 'name' in LogRecord"`。业务写库本身无误，真正把链路打断的是日志副作用。
- **处理方式**：
  1. 保持事件名 `catalog_node_created` 不变，仅将 `extra["name"]` 重命名为 `extra["node_name"]`，避免触碰标准库保留键；
  2. 在 `apps/negentropy/tests/unit_tests/knowledge/test_catalog_dao_unit.py` 新增回归测试，断言创建节点时日志上下文字段使用 `node_name`，且不再出现 `name`；
  3. 维持 DAO / Service / API 其它行为不变，不扩大为整域日志改造。
- **后续防范**：
  1. 只要仍在使用 stdlib logging，`extra` 一律禁止使用 `name`、`msg`、`args`、`levelname`、`pathname` 等 `LogRecord` 保留键；
  2. 结构化日志字段应优先使用业务语义前缀命名，如 `node_name`、`publication_name`、`corpus_name`，避免与 logging 框架元数据碰撞；
  3. 新增 DAO/Repository 日志时，应配套最小回归测试，优先验证“日志不会破坏主流程”这一非功能性约束。
- **同类问题影响**：
  1. `apps/negentropy/src/negentropy/knowledge/wiki_dao.py` 当前也存在 `extra["name"]` 用法，虽然暂未触发用户路径故障，但属于同型风险，后续应并入日志治理专题排查；
  2. 任何混用 `structlog` 与标准库 `logging` 的模块，都不能假设 `extra` 是“任意字典”，需明确区分框架保留键与业务键。

---

<a id="I-010"></a>

## I-010：KnowledgeDocument 文件名字段漂移导致 Catalog / Wiki 500

- **表因**：用户在 Catalog 中执行「添加文档 -> 分配」后，拉取节点文档列表接口报 `Failed to fetch node documents: Internal Server Error`；同时 Wiki 相关同步/内容读取链路存在潜在同型崩溃。
- **根因**：`KnowledgeDocument` 模型真实字段为 `original_filename`，但 `apps/negentropy/src/negentropy/knowledge/api.py`、`wiki_service.py`、`wiki_dao.py` 中仍残留历史字段 `doc.filename` / `KnowledgeDocument.filename`。这类字段漂移在运行时直接触发 `AttributeError`，属于典型“响应层/派生层引用已废弃属性”问题；同批扫描还发现 `wiki_dao.py`、`kg_entity_service.py` 继续使用 stdlib logging 的 `extra[\"name\"]`，存在与 I-009 同源的日志保留字段冲突风险。
- **处理方式**：
  1. 统一以 `KnowledgeDocument.original_filename` 作为唯一后端文件名事实源，修正 Catalog 文档列表、Document Provenance、Wiki 条目内容、Wiki 从 Catalog 同步时的 slug/title 推导；
  2. 保持外部响应中的 `filename` 字段名不变，只修正其来源，避免破坏前端契约；
  3. 顺手将 `wiki_dao.py` / `kg_entity_service.py` 的日志上下文字段 `name` 改为 `publication_name` / `entity_name`，闭合同型日志风险；
  4. 补充 API / Wiki / KG 单测，确保“字段映射正确”与“日志不破坏主流程”两类回归都能在 CI 中暴露。
- **后续防范**：
  1. ORM 模型字段一旦重命名，所有 API 序列化层、DAO 查询投影、Service 派生逻辑必须同步走一次全局 grep 审计，不能只改写入路径；
  2. 对外返回的 `filename` 这类展示字段应明确标注其内部来源（如 `original_filename`），避免“接口名未变、模型字段已变”造成双源认知；
  3. stdlib logging 的 `extra` 业务键继续禁止使用 `name`，与 I-009 的防线保持一致。
- **同类问题影响**：
  1. Catalog / Wiki 之外，任何直接读取 `KnowledgeDocument` 属性的 provenance、export、render、sync 路径都需优先检查是否误用了 `filename`；
  2. 这类问题具有”写路径正常、读路径崩溃”的二阶特征，UI 上常表现为操作成功后刷新列表/详情时才报错，排查时应优先检查响应序列化逻辑而非数据库写入。
  3. **2026-04-24 回归事件**：Phase 3 `/catalogs/*` RESTful 路由补齐（commit `3b88bec`）以内联 dict 构造 document list 响应（`knowledge/api.py` 中 `get_catalog_documents` 与 `get_entry_documents` 两处），再次偏离 I-010 原修复，UI 观测症状为 Catalog「添加文档到节点」对话框只显示 1 条且文件名为空、节点「归属文档 (N)」常显 0。除字段漂移外，`get_catalog_documents` 更把「候选文档」错写为「已归属文档」查询，属语义级回归；`get_entry_documents` 响应外壳键从约定的 `documents` 漂成 `items`。**强制复用规则**：所有返回 `KnowledgeDocument` 或其列表的端点，必须复用 `_build_document_response()` + `DocumentResponse` pydantic schema；严禁在 route handler 内以内联 dict 构造 document 响应。后续 CI 可加 AST 静态检查：`knowledge/api.py` 中不允许出现 `"filename":` / `"file_hash":` 等裸字面量键作为 `KnowledgeDocument` 序列化入口。此外，「候选文档 / 已归属文档」属正交概念，任何新端点的语义应在 docstring 首行与前端调用方 JSDoc 双向锚定，防止下次再次倒置。

---

<a id="I-011"></a>

## I-011：Catalog 全局化三阶段重构（corpus_id → catalog_id 解耦）

- **表因**：用户无法将来自不同 Corpus 的文档聚合到同一个 Catalog 目录；Wiki Publication 的可见范围被迫限制在单 Corpus 内，无法发布跨 Corpus 内容。
- **根因**：`doc_catalog_nodes.corpus_id NOT NULL` 将 **Catalog（人类可读组织视图）** 与 **Corpus（存储/检索单元）** 强绑定，违反 Orthogonal Decomposition（正交分解）原则：
  - Corpus 的职责是 embedding / 检索 / 存储隔离；
  - Catalog 的职责是文档的人工组织（类 MediaWiki Category N:M）；
  - Publication 的职责是将目录发布为面向用户的站点（类 GitBook Site）。
  三层被压缩到一根外键，导致 Catalog 无法跨 Corpus 聚合文档，所有下游（Wiki sync、前端 tree、BFF 路由）也随之错位。
- **处理方式**（三阶段原子化迁移，commits `ebe5a91`–`59be678`）：
  1. **Phase 1 / Revision 0003**：新建 `doc_catalogs`（全局顶层实体）、`doc_catalog_entries`（N:M 关联 + 树结构）、`wiki_publication_snapshots` 骨架，纯加法无锁；
  2. **Phase 2 / Revision 0004**：Chunked backfill（500 行/批）将 `doc_catalog_nodes` 平移到 `doc_catalog_entries`；回填 `wiki_publications.catalog_id` 与 `app_name`；
  3. **Phase 3 / Revision 0005**：施加 `NOT NULL` 约束、`UNIQUE(catalog_id, slug)`；DROP `doc_catalog_nodes` / `doc_catalog_memberships` / `wiki_publications.corpus_id`；含 downgrade 守卫（跨 corpus catalog 存在时拒绝降级）；
  4. **ORM / DAO / Service / API**：`WikiPublication.corpus_id` → `catalog_id`；`CatalogDao.create_node/get_tree` 改用 `catalog_id`；`catalog_service.assign_document` 强制断言 `document.corpus.app_name == catalog.app_name`（违反抛 `PermissionError(“cross-app assignment forbidden”)`）；
  5. **前端 / BFF / Wiki SSG**：`corpusId` → `catalogId` 全链路替换；BFF 13 条代理路由更新；`WikiPublication.catalog_id` 对齐；
  6. **测试**：新增 `test_catalog_cross_corpus.py`（跨 app 权限）、`test_wiki_publish_modes.py`（发布生命周期）、`test_catalog_tree_perf.py`（P99 基线）。
- **后续防范**：
  1. `DocCatalog.app_name` 字段通过数据库约束 + Service 层双重防护确保创建后不可变；不可通过普通 API 修改，需走专用 migration 端点并触发级联校验；
  2. `assign_document` 入口的跨 app 拦截是三级权限取交集的第一道闸；任何绕过此入口的直接 DAO 写入都属于权限放大，严禁；
  3. Migration downgrade 守卫应对所有”新旧语义不可对称映射”的 Revision 标准化——检测到不可逆状态时 `raise RuntimeError`，而非静默回滚；
  4. Phase 2 chunked backfill 的 `sleep(100ms)` 节奏需在高负载窗口前确认，避免长事务与 autovacuum 竞争；
  5. 前端所有「以 `corpusId` 作为前置条件」的 Hook/Selector 替换应配套 BFF 路由同步更新，参考 I-007 13 条路由的教训，改动后必须跑 `pnpm build` 验证。
- **同类问题影响**：
  1. 任何 `X_id NOT NULL` 强绑定导致多个关注点（concern）共享同一外键的模式，都是 Orthogonal Decomposition 的破坏信号；排查时看「能否在不修改 A 的情况下独立演进 B」，不能则解耦；
  2. `wiki_dao.py` 中仍有若干基于 `corpus_id` 的遗留查询路径（如 `get_publication_by_slug` 的兜底逻辑），需在后续 corpus 完全退出 Wiki 链路后一并清理；
  3. RAG 检索侧 `retrieval.search(catalog_ids=...)` 增量参数已在架构规划中定义，但未在本次 commits 中完整落地，后续补齐时参考 `catalog_dao.get_document_nodes` 的 backlink 查询路径。

---

<a id="I-012"></a>

## I-012：Alembic 0005 downgrade 在 PG 枚举列上直接调用 `LOWER()` 及回填 DOCUMENT_REF 时未守护父节点存在性

- **表因**：执行 `uv run alembic downgrade base` 从 Revision `0005` 回退到 `0004` 时，PostgreSQL 直接抛 `asyncpg.exceptions.UndefinedFunctionError: function lower(negentropy.catalogentrynodetype) does not exist` 并在加上显式 cast 后紧随其后暴露 `asyncpg.exceptions.ForeignKeyViolationError: insert or update on table "doc_catalog_memberships" violates foreign key constraint "doc_catalog_memberships_catalog_node_id_fkey"`；两者使 Catalog 全局化 Phase 3 的 downgrade 路径事实上不可逆，集成测试 `tests/integration_tests/db/test_migrations.py::test_migrations_stairway` 同步红。
- **根因**：
  1. **PG `LOWER()` 无枚举重载**：`doc_catalog_entries.node_type` 在 Revision 0003 建为原生枚举 `negentropy.catalogentrynodetype`；0005 downgrade 在反向回填 legacy `doc_catalog_nodes` 时写了 `LOWER(e.node_type)`。PostgreSQL 的 `lower(text)`/`upper(text)` 等 text-only 标量函数**不存在枚举重载**，而 `=` / `IN` 的隐式 text 强制转换仅限比较运算、**不适用于函数调用**——在 prepare/plan 阶段即失败，即使 `doc_catalog_entries` 为空也会触发。此外 legacy `doc_catalog_nodes.node_type` 为 `VARCHAR(20) NOT NULL DEFAULT 'category'`，与枚举存在根本类型错配，语义上需要 enum → text 显式 cast；
  2. **Phase 3 后新增了 legacy 无法表达的前向语义**：0004 upgrade 的 1:1 映射假设「DOCUMENT_REF 的 `parent_entry_id` 一定指向 CATEGORY/COLLECTION」，但 0005 upgrade DROP legacy 表后，应用层开始允许 DOCUMENT_REF 互为父子（文档嵌套）；downgrade 的 step 3c 回填 memberships 时未与重建的 `doc_catalog_nodes` JOIN，使不可表达的 `parent_entry_id` 穿透 FK 校验。
- **处理方式**：
  1. 在 `apps/negentropy/src/negentropy/db/migrations/versions/0005_catalog_global_phase3_enforce.py:223` 将 `LOWER(e.node_type)` 显式改写为 `LOWER(e.node_type::text)`——与 0004 upgrade `UPPER(n.node_type)::negentropy.catalogentrynodetype` 形成对称 cast 链路（enum ⇌ text）；
  2. 在同文件 step 3c 的 SELECT 上加 `JOIN negentropy.doc_catalog_nodes n ON n.id = e.parent_entry_id`，与 0004 upgrade step 3 的 `membership → node → catalog` 三连 JOIN 严格对称；legacy 无法表达的「DOCUMENT_REF 作为 DOCUMENT_REF 子节点」被显式过滤，与跨 corpus 守卫同构的「不可表达即不可回填」语义保持一致；
  3. ORM 层（`perception.py`、`catalog_dao.py`）、测试、前端、运维脚本零改动——最小干预原则。
- **后续防范**：
  1. 任何在枚举列上调用 text-only 标量函数（`LOWER` / `UPPER` / `INITCAP` / `LENGTH` / `SUBSTRING` 等）的 SQL（无论是迁移还是 DAO / Service 层的 `text()` 拼接）**必须**显式 `::text` cast；review 时搜索 `rg -E "(LOWER|UPPER|INITCAP)\\s*\\(\\s*[a-z_]+\\.[a-z_]*(type|status|visibility|mode)"` 可一网打尽；
  2. 反向回填类 downgrade 的每一个 INSERT…SELECT **必须**与其正向 upgrade 的 JOIN 链路形成结构对称；单方向 JOIN 不对称是「前向语义不可对称映射」的早期信号，应当或补齐 JOIN 过滤、或按现有跨 corpus 守卫样式 `RuntimeError` 拒绝；
  3. `test_migrations_stairway` 的 `upgrade → downgrade → upgrade` 回环测试是本类问题的天然回归闸门——任何修改迁移脚本的 PR 在 CI 中必须跑通该测试，避免仅凭 `upgrade head` 的半程绿误判为成功。
- **同类问题影响**：
  1. 全仓其它 `text()` SQL 拼接中对 `pluginvisibility`、`mcptransporttype`、`catalogentrystatus`、`wikipublishmode`、`wikipublicationvisibility` 等枚举列的字符串化调用都需按同一规则审计；本次仅修复 migrations 命中的两处，无其它站点；
  2. 所有三阶段迁移（add → backfill → enforce）的 Phase 3 downgrade 在 Phase 3 之后出现的「新语义」下都会遭遇「legacy 不可表达」问题——这是由 Phase 3 DROP 老表后应用层演进导致的数据不对称，不是本 bug 独有；新增该类迁移时应预先评估「Phase 3 后会不会出现 legacy 无法表达的前向语义」，若会，则 downgrade 必须显式以守卫（拒绝）或过滤（容忍丢失）二选一地声明语义，杜绝 FK 穿透；
  3. 数据库降级路径属于「灾难演练」类能力，默认应具备「空 DB → 正常 DB → 重度污染 DB」的三级可测性；未来若扩展 corpus / catalog 结构，建议在 `test_migrations_stairway` 外补充一组携带真实类 fixture（含不可表达关系）的回归用例，覆盖非空 DB 路径。

---

<a id="I-013"></a>

## I-013：新建 Corpus 的 Document Extraction Settings 下拉全部未配置（预置 MCP Tools 未与 Server 对称落地）

- **表因**：用户在 `/knowledge/base` 点击「创建」新建 Corpus 后，进入 Settings Tab 的 **Document Extraction Settings** 面板，**URL 文档** 与 **PDF 文档** 的主/备下拉框全部显示「未配置」；预期应当预置 4 个默认 MCP 工具 `parse_webpage_to_markdown` / `parse_webpages_to_markdown` / `parse_pdf_to_markdown` / `parse_pdfs_to_markdown`（均来自 `negentropy-perceives` MCP Server）。后端日志中仅能看到重复的 `knowledge_default_extractor_tool_not_found` WARN，接口 200 成功但 `config.extractor_routes.{url,file_pdf}.targets = []`。
- **根因**：**预置数据与依赖它的应用逻辑未对称交付**，链路共四层，前三层都正确：
  1. **配置层（正确）**：`apps/negentropy/src/negentropy/config/knowledge.py:28-58` 已定义 `DefaultExtractorRoutesSettings` Pydantic 模型，内含 4 个 `(server_name, tool_name)` 对（URL 60s/120s、PDF 300s/600s）；
  2. **API 层（正确）**：`apps/negentropy/src/negentropy/knowledge/api.py:682-703` 的 `create_corpus()` 在请求未显式传入 `extractor_routes` 时调用 `_resolve_default_extractor_routes()`；
  3. **解析层（正确但刚性依赖 DB）**：`_resolve_default_extractor_routes()` 位于 `knowledge/api.py:541-625`，L578-586 查询 `mcp_tools` 表验证 4 个工具存在且 `is_enabled=TRUE`——`extractor_routes.*.targets[].server_id` 是 UUID 外键，不能凭空捏造；如 `mcp_tools` 表中无对应记录，L601-608 仅 WARN 并 `continue`，最终返回 `{"url": {"targets": []}, "file_pdf": {"targets": []}}`；
  4. **种子迁移缺口（Bug）**：迁移 `0002_seed_negentropy_perceives.py` 只做了 MCP **Server** 的幂等 upsert（`INSERT INTO mcp_servers ... ON CONFLICT (name)`），**4 个 MCP Tool 行从未被任何迁移/启动脚本预插入**；现有唯一落地路径是管理员进入 `/interface/mcp` 手动点击「Load Tools」→ `POST /interface/mcp/servers/{id}/tools/load` → `McpClientService.discover_tools()` 通过 HTTP 连接 `http://localhost:2992/mcp`（`interface/api.py:700-760`），才会把工具行同步进 DB。全新部署执行 `alembic upgrade head` 后，用户（尤其本地开发者在 `negentropy-perceives` 尚未启动、或未手动点 Load Tools 的情况下）首次创建 Corpus 会稳定命中空 `targets` 的退化路径。
- **处理方式**（Option A：最小干预 + 正交分解）：
  1. 新增 Alembic 迁移 `apps/negentropy/src/negentropy/db/migrations/versions/0006_seed_negentropy_perceives_tools.py`，`revision = "0006"` / `down_revision = "0005"`；与 `0002` 的「预置 Server（纯 DML）」语义对称承载「预置 Tool（纯 DML）」；
  2. `upgrade()` 单条 `INSERT ... SELECT s.id, t.name, t.title, t.description, TRUE FROM mcp_servers s CROSS JOIN (VALUES ...) WHERE s.name = 'negentropy-perceives' ON CONFLICT (server_id, name) DO UPDATE SET title=EXCLUDED.title, description=EXCLUDED.description, is_enabled=EXCLUDED.is_enabled, updated_at=now()`，幂等 upsert 4 行。仅写 `server_id` / `name` / `title` / `description` / `is_enabled`，JSONB 结构字段 `input_schema` / `output_schema` / `icons` / `annotations` / `execution` / `meta` 交由 `0001` 中已声明的 `server_default`（`{}`/`[]`）兜底，后续 live discovery 的 UPDATE 分支 `interface/api.py:730-741` 会按真实 schema 覆盖——与 live UPSERT 天然兼容，不会重复插入（UNIQUE 约束 `mcp_tools_server_name_unique` 兜底）；
  3. `downgrade()` 精准 DELETE 这 4 行并以 `server_id IN (SELECT id FROM mcp_servers WHERE name = 'negentropy-perceives')` 限定影响面，不触碰 schema，不牵连 live discovery 写入的其它工具；
  4. `_resolve_default_extractor_routes()` / `create_corpus()` / 前端 `normalizeExtractorDraftRoutes()` 全部零改动；已存在的 Corpus 记录不做 backfill（超出用户诉求范围，遵循最小干预）；
  5. Stairway 集成测试 `tests/integration_tests/db/test_migrations.py::test_migrations_stairway` 的 `upgrade → downgrade → upgrade` 回环自动覆盖 0006 的幂等性与对称性，是本次修复的天然回归闸门。
- **后续防范**（核心经验）：
  1. **预置数据应与依赖它的应用逻辑一起交付**——当应用层逻辑对某张表的存在性 / 数据完整性做刚性校验（外键、UNIQUE、`is_enabled` 过滤），配套种子迁移必须与应用层变更同批交付，不能把数据落地寄托于运行时 live discovery、手动运维动作或 Agent 启动链路等非确定性通路；
  2. **对称原则**：一个逻辑实体由多张表协同表达时（如 MCP Server + Tools、Corpus + default extractor_routes），种子迁移应与 ORM 外键一样形成成对出现的结构；预置 N:M 子表时尤其要以 `CROSS JOIN (VALUES ...)` + `WHERE parent = '...'` 构造，避免引用完整性飘移；
  3. **幂等范式复用**：新增种子迁移一律以 `INSERT ... ON CONFLICT (unique_key) DO UPDATE` 而非裸 `INSERT`，与 live discovery 的 UPSERT 分支保持语义一致，支持多次 `upgrade head` 或在既有部署上重放安全；
  4. **审查 checklist 新增**：Review 新迁移时搜索 `rg -n "_resolve_default_|knowledge_default_extractor_tool_not_found"` 可定位「依赖 DB 预置数据」的刚性校验点，交叉核对当前 head 的 seed 迁移是否覆盖全部刚性前提；
  5. **时序错配是常见熵源**：`live discovery` / `auto_start=True` / 后端启动钩子 等「非确定性自愈」通路不应作为首次功能落地的唯一链路；确定性的迁移应作为第一梯队，运行时自愈仅作兜底修正。
- **同类问题影响**：
  1. 任何「后端从 DB 读配置 → 未命中则降级为空」的调用链路都存在相同风险面：建议审计 `knowledge/`、`interface/`、`memory/` 三个域内是否有类似「预期预置但未写入 seed 迁移」的条目（如未来可能新增的 `default_skills`、`default_subagents`、`default_memory_schemas` 等）；
  2. 前端 UI 对「后端返回空列表」的宽容渲染是双刃剑——它不会打破页面，但让本该显著的数据缺口退化为静默的 UX 漂移（用户不知道是「本就无默认值」还是「默认值丢了」）。一个可选的 Proactive Navigation 方向是：未来在 `Document Extraction Settings` 面板检测到 `targets=[]` 且后端配置中存在默认路由声明但未落地时，额外显示一条提示引导用户「前往 /interface/mcp 重载工具」——本次不扩大爆炸半径，纳入长期备忘。

---

<a id="I-014"></a>

## I-014：Catalog 未选目录时「创建根节点」触发 405（URL 空路径段 + Next.js 动态路由归一化）

- **表因**：用户在 `/knowledge/catalog` **未从 CatalogSelector 选择目录**的状态下，点击左侧「添加根节点」按钮，弹出 `CreateNodeDialog` 填写 name + slug 后点击「创建」，前端 Toast 报错 `Failed to create catalog node: Method Not Allowed`；DevTools Network 面板可见 `POST http://localhost:3192/api/knowledge/catalogs/entries → 405`。
- **根因**：**前端入口门禁缺失 × URL 模板字符串空段降级 × Next.js 动态路由归一化** 三重耦合：
  1. **入口门禁缺失**：`apps/negentropy-ui/app/knowledge/catalog/page.tsx:12` 中 `const [catalogId, setCatalogId] = useState<string | null>(null)` 初值为 `null`；L48-63 的 aside 条件渲染仅区分 `loading` / `!loading`，**未区分 `catalogId` 是否已选中**，始终无条件渲染 `CatalogTree`。叠加 I-001（commit `731894b`）为修复「空态吞主操作」而将「添加根节点」按钮改为**恒常可见**，两次修复叠加致使用户在未选 Catalog 语境下仍能看到并点击该入口；
  2. **参数降级**：`page.tsx:77-86` 的 `<CreateNodeDialog catalogId={catalogId ?? ""} ... />` 将 `null` 强制降级为 `""`，把「状态无效」的语义污染为「字段存在但为空串」；
  3. **URL 空段漂移**：`features/knowledge/utils/knowledge-api.ts:createCatalogNode` 的 `` fetch(`/api/knowledge/catalogs/${catalog_id}/entries`) `` 模板字符串在 `catalog_id=""` 时实际产出 `/api/knowledge/catalogs//entries`；Next.js App Router 的 URL 路径归一化将连续 `//` 合并为 `/`，归一化后等效命中 `app/api/knowledge/catalogs/[catalogId]/route.ts`（`catalogId="entries"`），而该路由文件仅导出 `GET` / `PATCH` / `DELETE`，无 `POST` 处理器 → `405 Method Not Allowed`，且错误信息完全不暗示根因（既不提 `catalogId` 缺失、也不提目标 route 错位），排查成本极高。
- **处理方式**（Minimal Change + Defense in Depth 三层纵深防御）：
  1. **Layer 1（UX 入口门禁 / 主修复）**：`app/knowledge/catalog/page.tsx` aside 区条件渲染新增 `!catalogId` 分支，渲染 dashed-border「请先选择目录」空态占位并**屏蔽 `CatalogTree` 渲染**，「添加根节点」按钮自然不可达；原 `loading ? ... : <CatalogTree />` 改为三元嵌套 `!catalogId ? <Empty /> : loading ? <Loading /> : <CatalogTree />`；保留「已选 Catalog 但 `nodes=[]`」时 `CatalogTree` 内部已有的空态入口（I-001 语义保持）；
  2. **Layer 2（API 客户端前置校验 / 纵深防御）**：`features/knowledge/utils/knowledge-api.ts:createCatalogNode` 入口增加 `if (!catalog_id) throw new Error("catalog_id is required to create a catalog node")` 守卫，把「URL 归一化后静默漂移为 405」这类低可观测性缺陷前置为**显式错误**，防范未来其他入口（programmatic 调用、测试夹具、未来新增 UI 面板）重蹈覆辙；其它 Catalog API 函数（`fetchCatalogNodes` / `updateCatalogNode` / `deleteCatalogNode` / `fetchCatalogNode` / `fetchCatalogNodeDocuments` / `assignDocumentToNode` / `unassignDocumentFromNode`）暂不扩散改造，仅在 Node 侧上下文完整后可达，遵循最小干预；
  3. **Layer 3（回归测试）**：`apps/negentropy-ui/tests/unit/knowledge/knowledge-api.test.ts` 新增 `describe("createCatalogNode")` 与 2 条用例：① 空 `catalog_id` 抛 `catalog_id is required` 错误且 `fetch` 调用次数断言为 0（锁定 Layer 2 守卫）；② 合法 UUID 精确命中 `POST /api/knowledge/catalogs/<uuid>/entries`、body 不含 `catalog_id` 字段（锁定既有契约不回归）。
- **不改动清单**（明确边界）：
  1. 后端 `apps/negentropy/src/negentropy/knowledge/api.py` 路由 / 契约正确，零改动；
  2. BFF 代理 `app/api/knowledge/catalogs/[catalogId]/entries/route.ts` 代理正确，零改动；
  3. `CatalogTree.tsx` / `CatalogTreeNode.tsx` / `CreateNodeDialog.tsx` 已正确实现「已选 Catalog 下的操作」语义，零改动；
  4. 其它 Catalog API 客户端函数保持原样，不扩散守卫改造。
- **后续防范**：
  1. **正交维度审查**：UI 空态 / 门禁修复必须同时审视所有前置上下文维度——`data=[]`（数据层空）、`parent_context=null`（父级选择缺失）、`permission=denied`（权限不足）三者正交，不能合并为同一分支。I-001 与 I-014 构成典型「修复 A 缺陷引入 B 缺陷」的反模式，应在空态分支 Review 时强制 checklist 遍历正交维度；
  2. **ID 参数化 fetch 的空值守卫范式**：模板字符串默认降级为 URL 空段 + 框架路由归一化是低可观测性缺陷的温床（错误码与根因无关联）。建议在 `knowledge-api.ts` / `memory-api.ts` / `interface-api.ts` 所有**以 ID 作为路径段**的 fetch 入口处统一前置 `if (!id) throw new Error("<id_name> is required ...")`；长期可抽取 `assertNonEmptyPathSegment(name, value)` helper 在 Wiki / Catalog / Memory / Interface 等域复用；
  3. **URL 归一化审查**：所有 `fetch(\`/api/.../${var}/.../\`)` 形态的调用在 code review 时应标注 `var` 的可为空性；Next.js App Router 的连续 `//` 合并行为（以及反向的「尾部 `/` 剥离」）是框架层面难以规避的隐式契约，必须由调用侧防护；
  4. **405 的归因定式**：今后遇到 `405 Method Not Allowed` 时，除检查前端 method 与后端 handler 对齐外，**必须**额外核对 URL 路径是否因变量空串导致落到了错误的动态段——这是 Next.js App Router 独有的第三类根因。
- **同类问题影响**：
  1. 审计全仓其余「ID 参数化 fetch」调用：可用 `rg -n "fetch\\(\`/api/.*\\\$\\{" apps/negentropy-ui/` 找出候选面，重点检查入参为 `xxxId ?? ""` 或未判空的模板字符串调用；
  2. Wiki 发布、Memory 写入、Interface MCP Server 操作等域存在同型 ID 路径参数化 fetch，此次仅对 `createCatalogNode` 做了守卫（最小干预），后续若出现类似症状可优先以 Layer 2 范式快速兜底；
  3. I-001（空态吞主操作）与本次 I-014（入口门禁缺失）提示：**UI 入口与上下文依赖的关系需要显式建模**——每个主操作按钮应能回答「我需要哪些前置上下文（catalogId / nodeId / permission / onboarding 状态）」，任何一项缺失时 UI 需显式阻断（disabled / 隐藏 / 引导占位），不能依赖下游（API 层 / 后端）兜底报错。

---

<a id="issue-015"></a>

---

<a id="I-015"></a>

## I-015：Knowledge / Catalog 与 Wiki 入口的 Catalog 选择器冗余 → 单实例 Catalog 收敛（Phase 4）

- **表因**：用户在 `/knowledge/catalog` 与 `/knowledge/wiki` 两个入口顶部均看到「目录：选择目录」`<CatalogSelector>` 组件组；首次进入未选择 catalog 时整页空载，显著的 UX 摩擦点；同时 KnowledgeNav 的 7 个固定 tab、Sidebar 的 5 个一级条目均未按 catalog 分支，使「选 catalog」沦为不可观测的全局态。截图来自 `/knowledge/catalog`（参见 [`apps/negentropy-ui/app/knowledge/catalog/page.tsx:11-89`](../apps/negentropy-ui/app/knowledge/catalog/page.tsx) 与 [`apps/negentropy-ui/app/knowledge/wiki/page.tsx:5,15-68`](../apps/negentropy-ui/app/knowledge/wiki/page.tsx)）。
- **根因**：**产品形态与 schema 表达力不对称**——Phase 3 Catalog 全局化重构（[`035-the-knowledge-base.md` §13](../concepts/subsystems/035-the-knowledge-base.md#13-catalog--wiki-publication-三层正交架构)）将 Catalog 从 Corpus 解耦为 N:M，schema 层支持「同 app 多 Catalog」（仅 `UNIQUE(app_name, slug)`，无单例约束）；但实际产品语义只需要一个聚合根，「多主题/多菜单/多子菜单」可由 `CatalogNode.parent_entry_id` 自引用 + `MAX_TREE_DEPTH=6` 完整承载。Migration 0004 在 Phase 2 backfill 时按「1 corpus → 1 catalog」1:1 映射，运行时通常存在 ≥3 个 Catalog（negentropy-perceives / negentropy-wiki / negentropy-aurelius-clade），UI 因此被迫暴露 `<CatalogSelector>` 让用户在多 Catalog 之间切换。本质是**缺失的聚合根不变量**，而非组件实现 bug——直接删 selector 会导致前端无法解析当前 catalog。
- **处理方式**（Expand → Backfill → Contract 三段式无破坏迁移）：
  1. **架构沉淀**（本次 PR）：[`035-the-knowledge-base.md` §15 单实例 Catalog 收敛（Phase 4）](../concepts/subsystems/035-the-knowledge-base.md#15-单实例-catalog-收敛phase-4在-nm-之上叠加聚合根不变量) 作为 ADR 等价记录，明确「Phase 4 在 Phase 3 N:M schema 之上叠加聚合根不变量，不是回退」；[`wiki/ops.md` §12](../reference/wiki/ops.md#12-单实例-catalog-与-wiki-发布版本管理运维) 沉淀 Phase B merge runbook（含 `pg_dump` 强制备份、守恒断言、回退 SQL）；
  2. **Phase A Migration 0007**（独立 PR）：纯加法——`CREATE UNIQUE INDEX uq_doc_catalogs_app_singleton ON doc_catalogs(app_name) WHERE is_archived=false`、`CREATE UNIQUE INDEX uq_wiki_pub_catalog_active ON wiki_publications(catalog_id) WHERE status='LIVE'`、`ALTER TABLE doc_catalogs ADD COLUMN merged_into_id UUID NULL REFERENCES doc_catalogs(id) ON DELETE SET NULL`。downgrade 完全可逆；
  3. **Phase B Migration 0008**（独立 PR + 强制 `pg_dump` 备份）：按「根节点合并为子树」策略——按 `(app_name) ORDER BY created_at ASC LIMIT 1` 选 survivor，其它 catalog 的顶层 entry 嫁接到 survivor 顶层新建的虚拟 `CATEGORY` 节点（slug 加 `legacy-<short_hash>` 后缀避免冲突），整树 `catalog_id` UPDATE 到 survivor，WikiPublication 的 LIVE 降级为 ARCHIVED 并重指向，`navigation_config` JSONB 中的 catalog_id 显式 rewrite，源 catalog 设 `is_archived=true, merged_into_id=survivor.id`（**严禁物理删除**，与 AGENTS.md 数据库管理规范 一致）。声明 `DESTRUCTIVE_DOWNGRADE = true`，回退依赖快照；
  4. **后端 API**（独立 PR）：新增 `GET /catalogs/resolve?app_name=X`（幂等读，404 表示不存在）、`POST /catalogs/ensure`（upsert-or-get），`POST /catalogs` 加 guard：active 已存在则 409 `catalog_already_exists` 并返回 `existing_catalog_id`；`DELETE /catalogs/{id}` 改为 `is_archived=true` 软删；`CatalogService.create_catalog` 在事务内 `SELECT ... FOR UPDATE` + 捕获 `IntegrityError` 降级为 ensure 语义防御并发 race。`fetchCatalogs` 保留并标 `@deprecated` 给旧客户端 6 周宽限期；
  5. **前端**（独立 PR）：新增 `features/knowledge/hooks/useAppCatalog.ts` 调 `resolveCatalog(APP_NAME)` + SWR 缓存（404 fallback ensure），新增只读 `<CatalogBadge>` 显示 catalog name + tooltip（slug / app_name），`/knowledge/catalog` 与 `/knowledge/wiki` 删除 `<CatalogSelector>` 与 `useState<string|null>` 守卫；树渲染、节点 CRUD、Wiki 详情面板等组件全部不动，只换上游数据源。
- **后续防范**：
  1. **新增聚合根类实体时优先表达「单例」语义**——若产品形态明确只需一个聚合根，schema 应在 `Expand` 阶段就附带 partial unique index 表达不变量；本次因 Phase 3 优先解耦正交性、未同步约束 active 数量，导致 UX 摩擦反向倒推 schema 收敛。Review 新增聚合表时检查「(tenant_key) WHERE active=true」式 partial unique index 是否就位；
  2. **三段式迁移的强约束**：Expand（加约束/列）→ Backfill（数据合并）→ Contract（删除冗余）必须严格分离为独立 PR，每步可独立回滚；任何 destructive backfill 强制前置 `pg_dump`，downgrade 显式声明 `DESTRUCTIVE_DOWNGRADE` 标记；
  3. **跨 catalog 嫁接时的 `MAX_TREE_DEPTH` 预检**：Composite 树类合并必须在 Phase B 前扫描所有子树深度，超限即中止迁移人工介入；杜绝迁移过程中触发应用层校验异常导致部分提交；
  4. **slug/JSONB 引用的 rewrite 完整性**：本次 navigation_config JSONB 残留旧 catalog_id 是典型的「引用泄漏」，新增/合并聚合根类迁移时必须 `grep` 全表 JSONB / TEXT 列搜索旧主键引用，确保无残留；
  5. **UI 入口的「冷启动空载」是聚合根缺失的早期信号**——任何要求用户在首屏选「全局上下文」的 selector，都应反思「这个上下文是否本应单例化或自动解析」。
- **同类问题影响**：
  1. **Memory 域**（`MemoryEntry` 与未来可能的 `MemoryNamespace`）：若引入类似的「全局上下文」概念，应优先以 partial unique index 表达单例不变量，避免重蹈 UX selector 覆辙；
  2. **Interface 域**（`McpServer` 当前已支持多实例但 `auto_start=True` 实际只期望 1 个 manager）：本次单实例约束的 `partial unique` 范式可作为模板复用；
  3. **Wiki 多版本回退**：本次保留 `WikiPublication` 的 ARCHIVED/SNAPSHOT 多版本是有意为之（详见 [`wiki/ops.md` §12.3](../reference/wiki/ops.md#123-wikipublication-多版本与回退)），未来若引入 `KnowledgeBase` / `Skill` 类似的「发布版本」语义可参照该模式（active 单例 + 历史多版本归档）；
  4. **跨 corpus 文档归属**：`doc_catalog_documents` 是软引用 N:M，同 document_id 在 survivor 下出现多 entry 是合法行为；UI 提示去重但不强制——这是 Phase 3 N:M 解耦的天然结果，Phase 4 单例化不影响该自由度。

---

<a id="I-016"></a>

## I-016：Wiki 发布创建 500（app_name NOT NULL 违约）+ Wiki 页 CatalogSelector 移除

- **表因**：Wiki 页「新建 Wiki 发布」->「创建」触发 `POST /api/knowledge/wiki/publications → 500 Internal Server Error`（前端提示 `Failed to create wiki publication: Internal Server Error`）。
- **根因**：Phase 3 Catalog 全局化迁移（[`perception.py`](../apps/negentropy/src/negentropy/models/perception.py) `WikiPublication` 模型 L215）为 `wiki_publications` 表新增 `app_name: VARCHAR(255) NOT NULL`（无 `server_default`），但创建链 `api.py:4068-4075` → `wiki_service.py:39-81` → `wiki_dao.py:45-53` 三处均未设置该字段，PostgreSQL INSERT 时 NOT NULL 违约触发 500。`DocCatalog` 模型（L546）已持有 `app_name` 字段，但 API handler 未从 catalog 查询推导。
- **处理方式**（最小干预）：
  1. **后端**：在 `create_wiki_publication` handler 中通过 `db.get(DocCatalog, body.catalog_id)` 查询目录，提取 `catalog.app_name`，透传至 service → DAO 层显式写入 ORM 对象（`WikiPublication(app_name=catalog.app_name, ...)`）；catalog 不存在返回 404（与 `get_catalog_documents` handler 模式一致）。
  2. **前端**：移除 Wiki 页 `CatalogSelector` 组件，改用 `useSingletonCatalog()` hook 自动绑定唯一根目录（与 Catalog 页对齐，完成 I-015 Phase 4 前端收敛中 Wiki 部分的落地）。
  3. **Pydantic schema / 前端 dialog 零改动**：`app_name` 由服务端从 catalog 推导，无需前端传入。
- **后续防范**：
  1. **新增 NOT NULL 列时必须审计创建链**：当 Alembic 迁移为现有表新增 `NOT NULL` 列（无 `server_default`）时，必须同步审计该表所有 INSERT 路径（API → Service → DAO），确保新列在 ORM 构造时被显式赋值；本次 Phase 3 迁移仅更新了 ORM 模型和迁移脚本，遗漏了 DAO 层的构造函数。
  2. **DAO 层 ORM 构造应与模型定义对称检查**：在 `db.add(entity)` 前检查 `entity.__table__.columns` 中所有 `nullable=False` 且无 `server_default` 的列是否已赋值，可作为 lint 规则或 pre-commit hook 实现。
- **同类问题影响**：`WikiPublication` 的 `publish_mode` / `visibility` 列也有 `nullable=False`，但因有 `server_default` 所以由数据库兜底，未触发 500。其他 Phase 3 迁移新增的 NOT NULL 列应做同类审计。
- **二阶问题**（2026-04-25）：app_name 修复后 creation 链路畅通，发布记录首次写入 DB，但 `list_wiki_publications` / `get_wiki_publication` 两处 handler 在 `async with AsyncSessionLocal() as db:` 退出后访问 `pub.entries` 懒加载关系（`WikiPublication.entries` 为 `relationship(back_populates="publication", cascade="all, delete-orphan")`），session 已关闭触发 `DetachedInstanceError` → 500。此前因创建链始终 500 无记录入库，列表恒返空数组，此缺陷被掩盖。修复：将 entries 计数逻辑（`len(pub.entries)`）移入 session 上下文内。防范：**懒加载关系访问必须在 session 存活期内**——当 handler 使用 `async with AsyncSessionLocal() as db:` 模式时，所有 ORM 对象的属性（含 relationship）访问应在 `async with` 块内完成；跨 session 边界应仅传递已序列化的响应对象。
- **三阶问题**（2026-04-25，承上一条二阶修复）：将 `len(pub.entries)` 移入 `async with` 上下文内后 `DetachedInstanceError` 消解，但症状仍为 500——**异步 SQLAlchemy 2.0 不支持隐式懒加载触发 IO**（参 [Async ORM API 文档](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html#preventing-implicit-io-when-using-asyncsession)）。本仓库 [`Base`](../apps/negentropy/src/negentropy/models/base.py#L99-L103) 未继承 `AsyncAttrs`、`WikiPublication.entries` 关系无 `lazy="selectin"`、`WikiDao.list_publications` / `get_publication` 查询亦无 `selectinload(...)`，致使首次属性访问以 `sqlalchemy.exc.MissingGreenlet`（greenlet 边界外触发 sync IO）失败。错误从 `DetachedInstanceError` 静默切换为 `MissingGreenlet`，外观 500 不变。**修复（最小干预 + 正交分解）**：在 [`wiki_dao.py`](../apps/negentropy/src/negentropy/knowledge/wiki_dao.py) 两处 `select(WikiPublication)` 上挂 `selectinload(WikiPublication.entries)`，让 `entries` 随主查询以 IN 批量物化（1+1 两条 SQL，`limit≤200` 性能足够）；response 序列化彻底脱离 session/lazy-load 状态依赖（stateless / Liskov-substitutable 序列化契约）。`api.py` handler、Pydantic schema、ORM 模型零改动；`update_publication` / `publish` / `unpublish` / `archive` / `delete_publication` 内部复用 `get_publication`，自动受益且不触及 `entries`，零回归。新增 2 条集成回归用例 `test_list_publications_entries_accessible_after_query` / `test_get_publication_entries_accessible_after_query` 在 `tests/integration_tests/knowledge/test_wiki_publish_modes.py` 锁定契约。**跨上下文教训**：异步 SQLAlchemy 中「session 存活」**不等于**「关系可访问」——`pub.relationship` 的首次属性访问会在 async greenlet 边界触发 IO 并以 `MissingGreenlet` 失败，除非：(a) `Base` 继承 `AsyncAttrs` 且改用 `await pub.awaitable_attrs.relationship`；(b) 关系声明 `lazy="selectin"/"joined"`；(c) **DAO 查询显式 `selectinload(...)/joinedload(...)`**（本仓库标准做法）。规则：**handler/serializer 中需要的所有关系，必须在 DAO 查询层以 eager loading option 显式声明**；不要依赖「session 还活着所以 lazy load 一定成功」这一在 sync ORM 下成立、在 async ORM 下失效的直觉。同类问题排查：在 `apps/negentropy/src/negentropy/knowledge/` 下凡 handler 序列化路径会触发 `obj.relationship` 访问的 DAO 查询，应一并审计 eager loading 是否声明完备。
- **同型扫荡审计结论**（2026-04-25，承上一条三阶修复，**穷举式 audit**）：基于 SQLAlchemy 2.0 [Async Loading 文档](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html#preventing-implicit-io-when-using-asyncsession) 的契约，对 `apps/negentropy/src/negentropy/knowledge/` 全部 async DAO（`wiki_dao.py` / `catalog_dao.py` / `source_dao.py` / `dao.py` / `repository.py` / `graph_repository.py`）进行穷举审计，覆盖 4 类 ORM 关系访问面（直接属性访问、Pydantic `from_attributes=True` 反射、合成字段手动赋值、显式 JOIN/CTE 旁路），结论如下：(1) **Wiki 路径**：三阶修复后所有 handler 序列化路径已被 `selectinload(WikiPublication.entries)` 完整覆盖；唯一一致性缺口是 `WikiDao.get_publication_by_slug`（当前无调用方，但与 `get_publication` / `list_publications` 方法签名同构），已在本次审计中预防性补 `selectinload`。(2) **Catalog 路径**：`CatalogDao.get_catalog` / `get_catalog_by_slug` / `list_catalogs` / `get_node` 等方法虽未挂 eager loading，但 handler **全部仅访问标量列**（`catalog.app_name`、`entry.position` 等），且 `get_tree`（递归 CTE）与 `get_node_documents`（显式 JOIN）直接返回 dict / 标量列字典，**结构性回避**懒加载——属「目前安全但隐式契约」。(3) **Source / Knowledge / Corpus 路径**：`source.document` / `knowledge.corpus` / `corpus.knowledge_items` 等关系在所有 handler 中**未被访问**；handler 均通过 `doc.corpus_id`（FK 标量列）回查或经 `DocumentStorageService` 旁路 ORM 关系。(4) **Pydantic schemas**：所有 `from_attributes=True` 响应模型（`WikiPublicationResponse` / `CatalogResponse` / `CatalogNodeResponse` / `DocumentResponse`）**均未声明 ORM 关系字段**，`entries_count` / `children_count` / `document_count` 等聚合字段均由 handler 手动赋值，无隐式懒加载触发。**核心防御机制**：(a) Pydantic schema 标量优先；(b) 显式 JOIN / 递归 CTE；(c) 服务层独立查询。这三类设计模式是结构性回避懒加载危险的关键，但**未在代码中明示**——本次审计同步在 `WikiDao` / `CatalogDao` / `SourceDao` 类 docstring 中沉淀「async 懒加载契约」与「为何安全 / 何时需补 eager-load」，避免后续维护者「想当然」引入 `pub.snapshots` / `entry.children` 等访问而复现 I-010 三阶。**未来债务**：若新增 handler 需在序列化路径中访问 `catalog.entries` / `entry.children` / `entry.document` / `entry.source_corpus` / `corpus.knowledge_items` / `corpus.documents` / `corpus.versions` / `kg_entity.outgoing_relations` 等关系，必须在 DAO 查询层显式挂 `selectinload(...)` / `joinedload(...)`。若此类需求大量出现以致逐查询补 option 变得繁琐，可重新评估是否引入全局 `Base.AsyncAttrs` mixin 或关系级 `lazy="selectin"` 默认（本次未推进，避免爆炸半径）。

---

<a id="I-017"></a>

## I-017：Wiki 发布详情前端类型契约与后端 + SSG 双源漂移导致点击整页崩溃（四阶）

- **表因**：`/knowledge/wiki` 页点击任意 Wiki 发布卡片（含图示「wiki 草稿 /wiki · v1 · 0 个条目」，但与「草稿」状态无关——所有状态稳定复现）后整页降级为根布局 `ErrorBoundary` 全屏占位（「应用程序遇到了意外错误 / 重试 / 刷新页面」）。这是 I-016 三阶 `selectinload` 修复打通点击路径后新暴露的**第四阶问题**。
- **根因（三处契约漂移）**：后端真实契约（[`api.py:4299-4311`](../apps/negentropy/src/negentropy/knowledge/api.py#L4299-L4311) + [`wiki_dao.py:328-408`](../apps/negentropy/src/negentropy/knowledge/wiki_dao.py#L328-L408)，已被 `apps/negentropy-wiki/src/lib/wiki-api.ts` 与其测试 [`tests/lib/wiki-api.test.ts:106-129`](../apps/negentropy-wiki/tests/lib/wiki-api.test.ts) 锁定为 SSOT）：

  ```jsonc
  {
    "publication_id": "<uuid>",
    "nav_tree": {
      "items": [
        { "entry_id": "...|null", "entry_slug": "...", "entry_title": "...",
          "is_index_page": false, "document_id": "...|null", "children": [...] }
      ]
    }
  }
  ```

  `negentropy-ui` 既有认知（[`knowledge-api.ts:2476-2487`](../apps/negentropy-ui/features/knowledge/utils/knowledge-api.ts#L2476-L2487)）三处事实漂移：
  1. **字段名漂移**：`WikiNavTreeItem.slug` / `title` —— 后端实为 `entry_slug` / `entry_title`；`is_index_page` 字段缺失。
  2. **`children` 必选语义错位**：前端声明为 `WikiNavTreeItem[]`（必选）—— 后端在叶节点会缺省字段，应声明 `children?`。
  3. **`nav_tree` 外壳错位**：前端声明为 `WikiNavTreeItem[]` —— 后端实际返回 `{items: WikiNavTreeItem[]}` 信封。

  下游链路连锁失效：`WikiPublicationDetail.tsx:44` `setNavTree(resp.nav_tree)` 把 `{items: []}` 对象塞进 `WikiNavTreeItem[]` state；`WikiEntriesList.tsx:26` `for (const item of items)` 对该对象做迭代，触发 `TypeError: object is not iterable` —— 错误抛点；即便先抢修可迭代性，`flattenNavTree` 内 `item.slug` / `item.title` 仍读 `undefined`，UI 渲染空文件名（与 I-010 同型）。

- **处理方式**（**前端单边对齐 + 最小干预 + SSOT**）：后端契约不可动（已被 SSG 与其锁定测试坐镇），UI 单边对齐：
  1. **`features/knowledge/utils/knowledge-api.ts`**：`WikiNavTreeItem` 的 `slug` → `entry_slug`、`title` → `entry_title`、新增 `is_index_page: boolean`、`children` 改为可选 `children?`；`WikiNavTreeResponse.nav_tree` 改为 `{items: WikiNavTreeItem[]}` 信封类型。
  2. **`WikiPublicationDetail.tsx:44`**：`setNavTree(resp.nav_tree?.items ?? [])` —— `?.` + `?? []` 兜底覆盖信封异常，与 SSG 消费侧 `apps/negentropy-wiki/src/app/[pubSlug]/page.tsx` 中 `navResult.nav_tree?.items || []` 同构。
  3. **`WikiEntriesList.tsx`**：`flattenNavTree` 字段访问对齐 `entry_slug` / `entry_title || entry_slug`（容器节点 title 为空时回退到 slug 显示）；`children` 取 `?? []` 兜底；**移除前置的 `pathPrefix` 字符串拼接**——后端 `wiki_service.py:281` `entry_slug=final_slug` 已存全路径（与 SSG `WikiNavTree.tsx:46` 直接 `item.entry_slug` 作 URL 同构），UI 二次拼接会产生 `/guides/guides/install` 这类双前缀漂移；不额外加 `Array.isArray` 防御 guard，状态写入处 `?? []` 已覆盖信封异常，加 runtime guard 与 AGENTS.md「不为不可能场景加错误处理」相悖。
  4. **新增锁定测试** `apps/negentropy-ui/tests/unit/knowledge/wiki-nav-tree.test.tsx`（5 例）：`{items}` 信封反序列化、`entry_slug` / `entry_title` / `is_index_page` 字段保留、嵌套渲染不抛 `TypeError`、`entry_title` 空时回退、`children` 缺省语义、空数组 emptyHint 文案——锁定「`{items}` 信封 + `entry_slug`/`entry_title`/`is_index_page` 字段名」契约，对齐 `negentropy-wiki` 既有契约锁。

- **后续防范（跨上下文教训）**：
  1. **同 SSOT 多消费者类型契约必须共享或镜像**：本仓库 Wiki 后端契约由 `wiki_dao` + `api.py` 落定，被 `negentropy-wiki` SSG 与其测试锁定为 SSOT；`negentropy-ui` 作为第二消费者**必须据此反推类型定义**，**绝不内化「想当然的简化版」**（本次将 `entry_slug` 简化为 `slug` / 把信封直接当数组就是典型反例）。同 SSOT 多消费者后续可考虑抽 `packages/wiki-contract` 收敛共享类型，本次按最小干预原则不扩散爆炸半径。
  2. **信封 vs 数组的契约切换必须在类型层面与 state 写入层面双重对齐**：`{items: T[]}` 信封类型不应在某一层「便利地拍平」，应贯穿到组件 state——拍平容易但反向验证类型时 TS 检查失效（对象当数组用，TS 编译期可识别但运行期才暴露）。
  3. **错误抛点发生在子组件 render 阶段时 try/catch 接不住**：`WikiPublicationDetail` 已用 `try/catch + toast.error` 包裹 `fetchWikiNavTree`，但本次 `TypeError` 在子组件 render 阶段抛出，`useEffect` 内的 try/catch 接不住——这是另一阶问题（要么类型契约层面收敛、要么引入「局部 ErrorBoundary」缩小爆炸半径）。本次以「类型契约对齐」根治，未引入局部 boundary（避免设计扩散），但记录该方向作为未来 Wiki 详情区独立 boundary 的备选。
  4. **同型问题排查**：在 `apps/negentropy-ui/features/*/utils/*-api.ts` 下凡声明 `*Response` 接口的端点，需以「后端 Pydantic schema + 后端测试 + SSG 类型」三方对齐验证，不得仅凭 UI 主观「猜想契约」。
- **同类问题影响**：与 I-010「KnowledgeDocument 文件名字段漂移」同型——均为前端「想当然简化版」覆盖后端真实字段名导致渲染降级；本次进一步暴露「同 SSOT 多消费者」的双源漂移风险，应在 Wiki / Catalog / Knowledge 跨域端点逐一审计。

---

<a id="I-018"></a>

## I-018：BFF `proxyPost` 强制 JSON body 阻塞所有空 body 动作端点

- **表因**：UI 上点击 Wiki「仅发布」/「取消发布」无任何反应；直接调 `POST /api/knowledge/wiki/publications/{id}/publish` 返回 400 `KNOWLEDGE_BAD_REQUEST: Invalid JSON body: SyntaxError: Unexpected end of JSON input`。同型问题潜伏在 Memory 域 `automation/jobs/{key}/{enable|disable|run|reconcile}` 与 Interface 域 `mcp/servers/{id}/tools` 等所有「动作型 POST」端点。
- **根因**：`apps/negentropy-ui/app/api/{knowledge,memory,interface}/_proxy.ts::proxyPost` 三处实现均在转发前**强制 `await request.json()`**，对空 body 立即抛 `SyntaxError` 并以 400 短路，根本未到达后端。后端 `POST /publish` / `POST /unpublish` 等接口本身**无请求体**（FastAPI handler 无 body 参数），与 BFF 假设错配。
- **处理方式**：
  1. 改写三个 `_proxy.ts::proxyPost`：`const rawBody = await request.text()` → 空白则 `forwardBody = undefined`、`headers` 不附 `content-type`；非空则 `JSON.parse(rawBody)` 校验后透传。同时保留对非法 JSON 的 400 短路（行为兼容）。
  2. 新增 `apps/negentropy-ui/tests/unit/knowledge/proxy-empty-body.test.ts` 三例锁定：空 body 透传 / 合法 JSON 透传 / 非法 JSON 拒绝。
- **后续防范**：
  1. BFF 代理层应「能转发就转发」，**不预设 body 结构**——动作型端点（`/{publish,unpublish,enable,disable,run,reconcile,...}`）历来无请求体，假设有 body 等于在每个新增端点处埋雷。
  2. 同型扫荡：本次同步修复 knowledge / memory / interface 三个 _proxy；新增 BFF proxy 文件需走同源模板，避免回退到旧逻辑。
  3. UI 端「按下按钮无反应」类问题排查清单中应**优先检查 Network 标签页 4xx/5xx**，而非默认归因于 React 状态。
- **同类问题影响**：所有「动作型 POST」HTTP 路由（PR 标记 `:action` 后缀的端点都是高风险候选）。本次同步给三个 _proxy 模板修复，未来新增 proxy 不应再复现。

---

<a id="I-019"></a>

## I-019：Wiki `CatalogNodeSelectorDialog` useEffect 依赖陷阱致无限 fetch 循环

- **表因**：用户在 `/knowledge/wiki` 详情页点击「从 Catalog 同步」，弹出对话框始终停留在「加载中…」；浏览器 Network 标签短时间内对同一 URL 累积 100+ 请求，最终触发 `net::ERR_INSUFFICIENT_RESOURCES`。Console 报「Failed to fetch」toast 刷屏。
- **根因**：经典 React `useCallback` 依赖陷阱链：
  1. 父组件 `WikiPublicationDetail.tsx:245-259` 渲染 `<CatalogNodeSelectorDialog>` 时**未传 `initialSelectedIds` prop**。
  2. 子组件 `CatalogNodeSelectorDialog.tsx` 默认值 `initialSelectedIds: string[] = []` 在每次 render 都是**新数组引用**。
  3. 子组件 `resetSelection = useCallback(..., [initialSelectedIds])` 因依赖每 render 变化 → callback 引用变化。
  4. `useEffect(..., [open, loadTree, resetSelection])` 因 `resetSelection` 引用变 → 副作用重跑 → `loadTree` → `setNodes(...)` → 父子重新 render → 回到第 2 步形成闭环。
- **处理方式**：
  1. 在模块顶层声明 `const EMPTY_SELECTION: readonly string[] = Object.freeze([])` 作为稳定空数组引用，作为 `initialSelectedIds` 默认值。
  2. 重写 `useEffect` 仅依赖 `[open, corpusId]`，effect 内**内联**调用 `fetchCatalogTree` 并 `setSelectedIds(new Set(initialSelectedIds))`；删除 `resetSelection` callback。`initialSelectedIds` 作为「open 切换瞬时快照」消费——以 `eslint-disable-next-line react-hooks/exhaustive-deps` 显式声明，避免后续维护者误加回依赖再次复发。
  3. 引入 `apps/negentropy-ui/components/ui/BaseModal.tsx`（顺手抽象），提供 Escape 关闭与 backdrop 关闭统一行为；`CatalogNodeSelectorDialog` 与 `CreateWikiPublicationDialog` 同步改造，去除两处对话框模板重复。
- **后续防范**：
  1. **`useCallback` 依赖中含 prop 默认数组/对象**是 React 经典反模式；评审 PR 时遇到 `useCallback([propWithArrayDefault])` 必须红灯。
  2. 模式建议：`useEffect` 与 `useCallback` 依赖中**禁止**直接依赖未稳定化的 callback 引用；优先「effect 内内联 + ESLint disable + 注释解释为什么」，而非「层层 useCallback 包装」。
  3. **dialog/modal 容器抽象**应统一处理 keyboard / backdrop 关闭与生命周期；新增对话框直接复用 `BaseModal`，不再各自维护壳层逻辑。
- **同类问题影响**：所有 `useEffect` 依赖中含 `useCallback` 而 callback 又依赖 prop 数组/对象的组件（特别是 `Dialog` / `Form` 类），同型扫荡时关注 `[*, fooCallback]` 与 `useCallback(fn, [propArr])` 的组合。

---

<a id="I-020"></a>

## I-020：Wiki SSG 默认后端端口与负载端口不一致 + webhook 默认未配置 联合致「同步并发布后首页一直空」

- **表因**：用户在 http://localhost:3192/knowledge/wiki 点击「同步并发布」 v5 后，刷新 http://localhost:3092/ 始终显示「暂无已发布的 Wiki」；本地 `pnpm dev` 启动 wiki SSG 时反复输出 `[Wiki] Failed to fetch publications: TypeError: fetch failed { code: 'ECONNREFUSED' }`，并伴随 `Failed to update prerender cache for /index [Error: ENOTDIR ...]` 噪声。
- **根因**：三因并发，构成「端口错配 → 空列表写盘 → 自愈失效」自我强化闭环：
  1. **端口默认值跨进程漂移**：`apps/negentropy/src/negentropy/cli.py:51,91` 后端默认监听 `3292`（项目端口 SSOT），`apps/negentropy-ui/lib/server/backend-url.ts:DEFAULT_BACKEND_BASE_URL` 已对齐 `3292`；但 `apps/negentropy-wiki/{src/lib/wiki-api.ts:10, next.config.ts:4, src/app/api/content-status/route.ts:10}` 三处 `WIKI_API_BASE` 默认值仍为 `http://localhost:8000`（早期遗留），且仓库无 `apps/negentropy-wiki/.env*` 覆盖文件，致 SSG fetch 永远 ECONNREFUSED。
  2. **webhook 默认通路被动失活**：`apps/negentropy/src/negentropy/config/knowledge.py:71` `WikiRevalidateSettings.url: str | None = None`；`apps/negentropy/src/negentropy/config/config.default.yaml` 的 `knowledge:` 块未声明 `wiki_revalidate.url` 默认值；`apps/negentropy/src/negentropy/knowledge/revalidate.py:69-71` 检测到 `not cfg.url` 即返回 `"not_configured"` 不阻塞发布——结果数据库写入 v5 成功但 SSG 端从未被通知。
  3. **ISR 缓存毒化**：`apps/negentropy-wiki/src/app/page.tsx:14-22` catch 后 `publications=[]`，叠加 `page.tsx:3` `export const revalidate = 300`，致空数组被 Next.js 持久化为 ISR 静态产物缓存 5 分钟；webhook 主动 revalidate 也仅 mark cache stale，下次请求若 fetch 仍失败（端口错配未修），再次写入空数组，闭环。
- **次生噪声**：`Failed to update prerender cache [ENOTDIR]` 路径形如 `.temp/negentropy-wiki-runtime-WLDJQT/.next/server` —— 来自 `apps/negentropy-wiki/scripts/start-production.mjs:38-46` 在 `pnpm start` 时创建的临时运行时目录；SIGINT/SIGTERM 走 cleanup 但异常退出（kill -9、容器 OOM）会残留。本次仅文档化 workaround（`rm -rf apps/negentropy-wiki/.next apps/negentropy-wiki/.temp` 后重启 dev），代码治理延后。
- **处理方式**（最小干预 + SSOT 对齐）：
  1. 三处 `WIKI_API_BASE` 默认值统一改为 `http://localhost:3292`，与 `cli.py` + `backend-url.ts` 同源；不引入「废弃端口守护」（参考 I-005 教训：废弃值即熵源）。
  2. `config.default.yaml` 的 `knowledge:` 块新增 `wiki_revalidate.url: http://localhost:3092/api/revalidate` + `timeout_seconds: 5.0`；secret 仍由 `NE_KNOWLEDGE_WIKI_REVALIDATE__SECRET` 环境变量注入（生产必填，本地容错）。`WikiRevalidateSettings` schema 零改动，`tests/unit_tests/knowledge/test_revalidate.py` 5 例用例显式构造 cfg 不依赖默认值，回归零风险。
  3. `page.tsx` catch 分支引入 `unstable_noStore()`（Next.js 15 next ^15.5.15 已稳定支持）：失败本次响应不写入 ISR cache，回落为 per-request SSR 一次/请求；后端恢复后下次访问即可正常重建 ISR cache。`export const revalidate = 300` 保留，成功路径仍享 ISR；与 AGENTS.md 「Evolutionary Design」一致——把失败转化为可观测、可自愈的反馈环。
  4. `docs/reference/wiki/ops.md` §3.1 表格、§4.3 后端联调、§8.1 故障排除三处文档同步校正端口与排查步骤。
- **后续防范**：
  1. **跨进程默认值即合约**：所有跨进程默认端口、URL、密钥需在初始化时声明 SSOT 出处（参考 `apps/negentropy-ui/lib/server/backend-url.ts:DEFAULT_BACKEND_BASE_URL` 范式）；CR 评审涉及 `process.env.X || "http://localhost:NNNN"` 模板时，必须显式核对该端口是否与项目唯一端口分配表一致。
  2. **「降级为兜底空」的 catch 必须配套缓存失效声明**：任何 `catch (err) { return [] }` 模式在 SSG/ISR 上下文中都属潜在自愈陷阱；catch 块需配合 `unstable_noStore()` 或显式 `throw` 让上层错误边界接管，禁止"静默写盘空数组"。
  3. **CHANGELOG 写作纪律**：默认值变更属"行为契约变更"，必须在 `### Changed` 段（或 `### Fixed` 配合 changelog 表述）显式登记并提示用户更新本地配置覆盖。
- **同类问题影响**：
  1. 端口治理范式参考 [I-005](#I-005)：所有"兼容旧值的运行时守护"应有退役期；本次直接修正默认值不引入兼容层。
  2. 其他 SSG 入口（`apps/negentropy-wiki/src/app/[pubSlug]/page.tsx`、`[pubSlug]/[...entrySlug]/page.tsx`）当前 catch 分支策略需同步审视，未来若引入相同的"fetch 失败兜底渲染"语义，应同步引入 `unstable_noStore()` 或迁出到 client-side fallback（建议 follow-up 专项审视，非本次范围）。
  3. **未来专项 I-021（占位）**：`apps/{negentropy-wiki,negentropy-ui}/scripts/start-production.mjs` 启动前应扫描 `.temp/<app>-runtime-*` 残留，清理非目录占位与超阈值 mtime 子目录；wiki+ui 同型缺口建议抽 `packages/next-standalone-runner` SSOT。本次按最小干预暂不动，仅以 ops §8.1 workaround 文档化。

---

<a id="I-022"></a>

## I-022：Wiki 详情页三栏布局 + 章目录（TOC）+ 折叠树形导航

- **触发场景**：用户访问 `apps/negentropy-wiki` 详情页（`/:pubSlug/*entrySlug`），仅有「左侧导航 + 中间正文」两栏，左栏 `WikiNavTree` 始终全量铺开，右侧空白（CSS 层 `.wiki-toc` 仅占位注释「客户端动态生成」未实施），且 `lib/markdown.ts` 正则渲染**不注入 heading id**，长文档难以定位章节。
- **根因（结构性缺口，非 bug）**：
  1. **左栏可读性**：`WikiNavTree.tsx` 是无状态 Server Component，递归渲染 ul/li 时所有容器节点同时铺开，深层 nav tree 视觉噪声放大；与 Catalog 页独立维护视觉风格，未沿用业界 GitBook/VuePress 的「祖先链优先展开」范式。
  2. **TOC 缺位**：`globals.css` 已为 `.wiki-toc` 预留样式占位，但 page 层没有可用 headings 数据源 —— 正则 markdown 渲染器（`renderMarkdown`）不输出 heading id，TOC 无法稳定锚点；改进路径已在 `markdown.ts` 注释中写明（升级 react-markdown + remark-gfm + rehype-katex），但未推进。
  3. **三栏布局缺失**：`.wiki-layout` 沿用 flex 两栏，无右栏槽位；`data-toc` 状态管理需要客户端能力，但页面是 Server Component。
- **处理方式**（基于 I-017 SSOT 契约 / I-020 ISR 不变量约束的无副作用增量改造）：
  1. **依赖升级（最小集合）**：`apps/negentropy-wiki/package.json` 引入 `react-markdown ^10.1.0`（与 `negentropy-ui` 已在用版本对齐）+ `remark-gfm ^4.0.1` + `rehype-slug ^6.0.0` + `unified ^11` + `remark-parse ^11` + `mdast-util-to-string ^4` + `unist-util-visit ^5` + `github-slugger ^2`；devDeps 增 `@testing-library/react ^16.3.2` + `jsdom ^28.0.0`。
  2. **正交分解三个新模块**：
     - `src/lib/markdown-headings.ts::extractHeadings(md, { skipH1=true })` —— 服务端纯函数，用 `unified + remarkParse + remarkGfm` 解析 mdast，单实例 `GithubSlugger` **按文档顺序对每个 heading 都调用一次 `slug(text)`**（必须先 slug 后过滤），保证与 `rehype-slug` 注入的 `id` 严格一致（同库同顺序计数，重复文本均得 `intro-1/-2`）。
     - `src/components/WikiLayoutShell.tsx`（client）—— 三栏外壳；React Context 持有 `tocCollapsed` 状态并写到根 `<div class="wiki-layout" data-toc="...">`；通过 `useEffect` 读 LS（`wiki:toc:collapsed`），首次 render 输出 `collapsed=false` 与 SSR 一致避免 hydration mismatch。
     - `src/components/WikiToc.tsx`（client）—— TOC；通过 `useTocLayout()` 消费 Shell Context 的 `collapsed/toggle`；`IntersectionObserver` 实现 scroll-spy（`rootMargin: 0px 0px -70% 0px`），点击平滑滚动并 `history.replaceState` 写 hash；空 headings 时 `return null`。
  3. **既有组件最小改造**：
     - `WikiNavTree.tsx` 转 client，新增纯函数 `computeAncestorSlugs(items, activeSlug)` 派生初始 `expanded` Set；用户手动 toggle 后写入；ARIA `role=tree/treeitem/group`、`aria-expanded`、`aria-current="page"`；只读语义不引入 Catalog 的拖拽/编辑。
     - `[pubSlug]/[...entrySlug]/page.tsx` 用 `WikiLayoutShell` 装配三栏；正文以 `<ReactMarkdown remarkPlugins={[remarkGfm]} rehypePlugins={[rehypeSlug]}>` 替换 `dangerouslySetInnerHTML + renderMarkdown`；`hasToc` 由 `headings.length >= 2` 判定。
     - `[pubSlug]/page.tsx` 同样包 `WikiLayoutShell` 但 `hasToc=false`，保持折叠风格一致。
  4. **样式 contractive 升级**：`.wiki-layout` flex → CSS Grid 三态（`expanded`/`collapsed`/`none` 切换 `grid-template-columns`）；新增 `.wiki-toc-aside`/`.wiki-toc-rail`/`.wiki-toc-list/.wiki-toc-item.depth-{2,3,4}.active`；heading 加 `scroll-margin-top: 4.5rem` 兼容 sticky 顶栏；补 react-markdown 列表/任务框/表格样式；移动端（≤768px）三栏退化为单栏，TOC `display:none`（不引入悬浮抽屉，避免范围扩散）。
  5. **测试替换**：删除 `tests/lib/markdown.test.ts`（断言旧正则输出，与新实现不兼容），新增 `markdown-headings.test.ts`（H1 过滤 / 重复标题去重 / 中文 slug / 顺序 / 内联格式剥离）+ `WikiNavTree.test.tsx`（祖先链派生）+ `WikiToc.test.tsx`（折叠态切换 / LS 持久化 / data-toc 写入 / 空 headings 不渲染，含 IntersectionObserver stub）；`vitest.config.ts` 增 `environment: "jsdom"` + 收纳 `*.test.tsx`。
- **关键设计决策（业界范式锚定）**：
  1. **三栏 = CSS Grid 而非 flex**：`grid-template-columns: var(--wiki-sidebar-width) minmax(0, 1fr) var(--wiki-toc-width)`，第三列宽度由 `data-toc` 三态切换；`minmax(0, 1fr)` 中栏避免子内容撑开（典型 flex `min-width: auto` 陷阱），与 Vercel docs / Notion 同型。
  2. **Layout Shell 持有 TOC 状态**：避免 `WikiToc` 通过 `document.querySelector` 修改 layout 根的 `data-toc` 黑魔法；React Context 是组件间状态共享的正交分解（参考 I-019 教训：状态应通过组件树正向传递而非旁路 DOM）。
  3. **服务端抽 headings + 客户端 TOC**：抽取在 SSG/ISR 阶段完成（命中 ISR 缓存后零成本），TOC 客户端只做 IntersectionObserver scroll-spy 与 LS 持久化，最小客户端 bundle 增量。
  4. **slug 算法一致性**：`rehype-slug` 内部即用 `github-slugger`，自定义 `extractHeadings` **必须**用同实例同顺序逐个 slug，否则重复标题序号会漂移（与 I-017 SSOT 契约同源思路：双消费者必须共享同一计算契约）。
- **后续防范**：
  1. **客户端组件首次 render 输出必须与 SSR 一致**：所有 client 组件首次 render `collapsed=false` / `expanded=ancestors`，`useEffect` 内才读 LS / 写 LS，避免 React 19 hydration mismatch（参考 React docs `useSyncExternalStore` 的同源原则）。
  2. **新增 BFF 代理 / SSG 数据源时端口默认值合约**：本次未引入新 fetch，但若 follow-up 增加 `/api/headings/{entryId}` 等端点，必须沿用 I-020 的端口 SSOT 范式（`backend-url.ts:DEFAULT_BACKEND_BASE_URL` + 校验脚本）。
  3. **`react-markdown` 升级路径预留**：当前未引入 `rehype-pretty-code` 或 `shiki`（语法高亮）、`rehype-katex`（数学公式）、`rehype-autolink-headings`（heading 旁的锚点链接），后续如需可在 `[...entrySlug]/page.tsx` 的 `rehypePlugins` 中链式增量引入；优先评估 `negentropy-ui` 既有 `markdown-plugins.ts` 是否能抽 SSOT 共享。
- **同类问题影响**：
  1. **wiki app 与 negentropy-ui 的 markdown stack 仍未 SSOT**：本次 wiki app 独立持有 `react-markdown` 依赖；未来若 `negentropy-ui` 同步升级到 v10 或引入 KaTeX 等，应评估抽 `packages/markdown-config` 共享插件链。
  2. **TOC 同型可在 Knowledge / Memory 长文档页复用**：`apps/negentropy-ui/features/knowledge/components/DocumentMarkdownRenderer.tsx` 可考虑同源 `WikiToc` 实现，但目标用户场景（管理后台 vs 公开阅读）差异大，本次不主动外推。
  3. **左栏树折叠语义**：`WikiNavTree` 与 `apps/negentropy-ui/app/knowledge/catalog/_components/CatalogTree.tsx` 同样面对「层级数据 + 当前选中」语义，但前者只读、后者编辑，未来若产生第三个同型场景再考虑抽 SSOT。

---

<a id="I-023"></a>

## I-023：Catalog 节点类型语义冗余 + Wiki 树状结构压平假象

- **表因**：
  1. `/knowledge/catalog` 创建对话框「类型」字段提供「分类 / 集合 / 文档引用」三选项，无 tooltip 与说明；
  2. CATEGORY 与 COLLECTION 在 ORM、DAO、Service、Sync 各层无任何功能差异（仅前端图标颜色不同），违反「正交地提取概念主体」；
  3. DOCUMENT_REF 暴露在用户创建路径，手动选择会写入 `document_id IS NULL` 的孤立条目，破坏 `assign_document` 不变量；
  4. Catalog 树形结构同步到 Wiki 后呈现「压平」假象——`WikiPublicationEntry` 仅为文档建条目（`document_id NOT NULL`），FOLDER 容器节点无对应 Wiki 条目；`wiki_tree.py::_ensure_container` 用 path slug 字符串当 title 合成虚拟容器，丢失 Catalog 节点的 `name` / `description` / `id` 等元数据；空 FOLDER 子树（无后代文档）在 Wiki 端彻底消失。
- **根因（结构性，非 bug）**：
  1. **类型枚举冗余**：`DocCatalogEntry.node_type` 三值（CATEGORY / COLLECTION / DOCUMENT_REF）中前两者语义与行为完全等价；DOCUMENT_REF 是 N:M 文档归属的内部软引用，不应作为用户面类型；
  2. **Wiki 模型职责越位**：`WikiPublicationEntry` 把"文档映射"与"导航树容器"两职责压缩到一张表，`document_id NOT NULL` 强约束导致容器节点无处持久化；
  3. **build_nav_tree 信息源不足**：仅消费 `entry_path` 字符串数组，不消费 Catalog 节点的真实元数据，被迫合成虚拟容器。
- **处理方式**（5 个 PR 串联，含 2 次迁移）：
  1. **PR-1 / Migration 0010 `catalog_node_type_unify_folder`**：枚举增 FOLDER 值；`UPDATE doc_catalog_entries SET node_type='FOLDER' WHERE node_type IN ('CATEGORY','COLLECTION')`；CATEGORY / COLLECTION 在 PG ENUM 中作为"死值"保留（PG 不支持 DROP VALUE）；应用层显式拒绝 `document_ref` 经 `create_node` 写入；前后端 `_NODE_TYPE_TO_ENUM` / `CatalogNodeType` 同步收敛；`update_node` 静默忽略 `node_type` 字段（类型不可变）；
  2. **PR-2 重构 `catalog_dao` 三模块拆分**：`catalog_dao.py`（510 → 169 行）保留 Catalog 顶层 CRUD + `CatalogDao` Façade（多继承聚合 `CatalogNodeDao` + `CatalogAssignmentDao`）；新增 `catalog_node_dao.py`（节点 CRUD + 树查询）/ `catalog_assignment_dao.py`（DOCUMENT_REF 软引用）；外部调用面零改动（``CatalogDao.create_node`` / ``CatalogDao.assign_document`` 等仍可用）；
  3. **PR-3 / Migration 0011 `wiki_entry_container_kind`**：新建 ENUM `wiki_entry_kind('CONTAINER','DOCUMENT')`；`WikiPublicationEntry` 加 `entry_kind` / `catalog_node_id`、`document_id` 改 nullable；CHECK 约束 `ck_wiki_entry_kind_payload` 保证两态 payload 互斥；partial unique index `uq_wiki_entry_pub_doc_active` / `uq_wiki_entry_pub_node_active` 替换原 `uq_wiki_entry_pub_doc`；`wiki_service.sync_entries_from_catalog` 重写为产出 container_plans + document_plans 两条流，分别经 `upsert_container_entry` / `upsert_entry` 写入；`wiki_tree.build_nav_tree` 改为优先消费 CONTAINER 真实元数据，缺失时降级合成（`_synthetic=True`）；
  4. **PR-4 前端创建对话框收敛**：移除「类型」select 控件（FOLDER 是唯一类型）；说明文案指引用户经节点详情页「挂载文档」按钮触发 `assign_document`；`CatalogTreeNode` 图标 / 徽标改用 NODE_TYPE_LABELS（中文「目录」/「文档」），历史 `category` / `collection` 兜底为 folder 视觉；
  5. **PR-5 Wiki SSG 与 UI 双侧消费 entry_kind**：`negentropy-wiki/lib/wiki-api.ts` 新增 `WikiNavTreeItem.entry_kind` / `catalog_node_id` 字段 + `isContainerItem` 工具函数；`WikiNavTree.tsx` / `WikiEntriesList.tsx` 改用 `entry_kind` 判断容器（向后兼容旧响应：缺省时按 `document_id` 兜底）。
- **PR-3 复审收尾（同 PR 内修复，非新增 migration）**：
  1. **CONTAINER / DOCUMENT entry_slug 跨类型冲突**：`_apply_container_mappings` 与 `_apply_document_mappings` 原各自维护独立 `seen_slugs`，但 `uq_wiki_entry_pub_slug` 是跨 `entry_kind` 的全局唯一约束——当父目录下既存在子 FOLDER `b` 又存在 slugify 后等于 `b` 的兄弟文档（如 `b.md`）时，DOCUMENT 端会以同 slug `IntegrityError` 命中、整次同步事务回滚。处理：将 `seen_slugs` 提升为同步会话级共享集合（在 `sync_entries_from_catalog` 初始化），CONTAINER 写入时先 `add`，DOCUMENT 端复用同一集合走 `-2/-3` 后缀兜底链（产出 `renamed:<doc_id>:<old>->:<new>` 错误标记便于运营观测）；CONTAINER 端同样补 `renamed:node:<id>:...` 标记保证 dedup 完全可观测；
  2. **`catalog_node_id` FK 行为与 CHECK 约束矛盾**：原 `ON DELETE SET NULL` 与 `ck_wiki_entry_kind_payload`（CONTAINER 必填 `catalog_node_id`）天然冲突——级联 NULL 会触发 CHECK 失败、PG 反向阻止 Catalog FOLDER 删除（`delete_node` / `delete_catalog` 路径在已发布场景下 `IntegrityError`）。处理：迁移 0011 与 ORM `WikiPublicationEntry.catalog_node_id` 同步改为 `ON DELETE CASCADE`，与 publication 级 CASCADE 链路对齐——FOLDER 删除时其 CONTAINER 条目随之清理，不产生孤儿行。
- **测试覆盖**：
  - 后端：`test_catalog_node_type_unify.py`（FOLDER 默认 / DOCUMENT_REF 拒绝 / 历史值归一）、`test_catalog_dao_facade.py`（Façade 多继承契约）、扩展 `test_wiki_tree.py::TestBuildNavTreeContainerEntries`（5 例：显式 CONTAINER 替换合成、空容器子树可见、缺 CONTAINER 合成回退、混序输入正确装配、合成标记清理）、新增 `test_wiki_service_unit.py::TestWikiCatalogSync::test_sync_dedup_shares_slug_namespace_across_kinds`（FOLDER 与同名兄弟文档撞 slug 时走 `-2` 兜底，并产出 renamed 标记）；
  - 前端 UI：`catalog-create-node-dialog.test.tsx`（不渲染 select / 调用 node_type='folder' / 提示文案）、`catalog-tree-node-icons.test.tsx`（folder / document_ref / 历史值兜底）；
  - SSG：`wiki-nav-tree-kind.test.ts`（5 例：entry_kind 优先 / document_id 兜底 / 合成容器识别）。
- **后续防范**：
  1. **Negative Prompt：枚举不要做"代码无差异的同义值"**——若两枚举值在 ORM / DAO / Service / 同步 / API / 前端任意一层都无行为差异，则它们是同一概念，应合并为一值；UI 需要的视觉区分由独立维度（图标 / 标签 / 状态）承担，不应升级为类型枚举；
  2. **Negative Prompt：内部实现细节不要暴露至用户路径**——`DOCUMENT_REF` 是 N:M 软引用的实现细节（同 `assign_document` 内部使用），错误暴露至 UI 创建对话框会让用户写入孤立条目；类似情况包括 tombstone 标记、status 字段、内部 cache key 等；
  3. **Wiki 模型双职责拆分**：`WikiPublicationEntry` 现明确支持 CONTAINER + DOCUMENT 两类条目，CHECK 约束保证 payload 一致性；类似的"映射 + 元数据"双职责场景（如 `KgEntityMention` / `WikiPublicationSnapshot`）应警惕被压缩到单一外键导致结构压平；
  4. **PG ENUM 治理范式**：扩张枚举值采用 `autocommit_block + ADD VALUE IF NOT EXISTS`；不可 DROP VALUE 的限制要求"应用层禁止写入 + 在迁移注释明确死值"——参考 I-013 的 enum cast 处理同源；
  5. **PR 拆分纪律**：5 个 PR 严格按 Expand → Backfill → Contract 分离，每个均独立可合并 / 回滚；migration 0010 / 0011 解耦的好处在 PR-3 rebase 时验证。
  6. **Negative Prompt：dedup 集合必须与「唯一约束的实际作用域」对齐**——多 writer 共写一张表时，每个 writer 各持本地 `seen_*` 集合是常见反模式；只要 DB 端的 unique constraint 是跨 writer 的全局视图，dedup 就必须提升为协调器级别的共享集合，否则跨类型冲突在小流量下被掩盖、在数据规模上线后才以 IntegrityError 暴露；
  7. **Negative Prompt：FK 的 ON DELETE 行为必须与 CHECK 约束的可达状态求交集**——`ON DELETE SET NULL` 把 FK 列写成 NULL，若 NULL 不在 CHECK 约束的合法状态集合内，PG 会反向阻止父表删除；引入新的 partial CHECK 约束时，应同步检查所有引用此列的 FK ondelete 策略（CASCADE / RESTRICT / NO ACTION 是更安全的默认，SET NULL 仅在「NULL 是 CHECK 合法状态」时使用）。
- **同类问题影响**：
  1. **`WikiPublicationEntry.is_index_page`** 当前仍按 DOCUMENT 语义解读；后续若让 CONTAINER 也支持"挂 landing 页"（Docusaurus `link.type=doc` 模式），可在 CONTAINER 行复用 `is_index_page` 表达"该容器有 landing 文档绑定"；
  2. **negentropy-wiki SSG 路由** `[pubSlug]/[...entrySlug]/page.tsx` 当前不消费 CONTAINER 条目（只渲染 DOCUMENT），未来若需为 CONTAINER 提供 landing 页路由，需扩展 `getEntryContent` 行为；
  3. **CATEGORY / COLLECTION 死值清理**：长期看可在 PG 17+ 评估 `ALTER TYPE ... RENAME VALUE` 或重建 enum 的 follow-up；当前应用层禁写已足够，不引入额外迁移风险；
  4. **catalog_dao 拆分范式可复用**：`memory_dao` / `interface_dao` 等 500+ 行的 DAO 若呈现"顶层 CRUD + 子实体 CRUD + N:M 关联"三类职责，可参照本次 Façade 多继承范式按职责正交分解。

---

<a id="I-024"></a>

## I-024：GitHub Dependabot 6 项告警一次性收敛（litellm RCE/SSTI/SQLi + postcss XSS + uuid 越界）

- **表因**：GitHub Security 面板 ([dependabot alerts](https://github.com/ThreeFish-AI/negentropy/security/dependabot)) 上报 6 个开放告警——1 critical（litellm SQL 注入）、2 high（litellm SSTI、MCP stdio 认证后 RCE）、3 medium（postcss `</style>` XSS × 2 / uuid v3·v5·v6 buf 越界 × 1）。
- **根因**：
  1. **直接依赖小版本滞后**：`apps/negentropy/pyproject.toml` 约束 `litellm>=1.83.0`，`uv.lock` 锁在 `1.83.0`；上游已发布 `1.83.7` 修补三类漏洞，本仓未及时跟进；
  2. **间接依赖被上游锁住**：`postcss` 由 next/tailwind/vite 间接引入；`uuid@11.1.0` 由 `@ag-ui/client@0.0.47` 间接引入并已被显式 pin 在 negentropy-ui 的 `pnpm.overrides` 中——上游不发新版则间接依赖永远滞留漏洞版本。
- **处理方式**（最小干预 + Verification Before Done）：
  1. **litellm**：`pyproject.toml` 安全下限上调到 `litellm>=1.83.7`（不仅是 lock 层，把约束固化在配置层防降级）；`uv lock --upgrade-package litellm` 实际解析到 `1.83.14`；执行 `uv run pytest tests/unit_tests` 全量 660 个单测全绿，含 `model_resolver_gemini_api_base` / `model_resolver_openai_api_base` / `models_ping` / `pricing_catalog` / `instrumentation` 等 litellm 高敏路径；保留 `normalize_api_base_for_litellm()`（针对 1.83.x Gemini `/v1beta` 与 OpenAI `/v1` 路径构造缺陷的补丁）——测试证明 1.83.14 与该补丁仍兼容，无需附加版本探测；
  2. **postcss（双 app）**：在 `apps/negentropy-ui/package.json` 已有 `pnpm.overrides` 中追加 `"postcss": ">=8.5.10"`；为 `apps/negentropy-wiki/package.json` 新增 `pnpm.overrides` 区块同样固定到 `>=8.5.10`；`pnpm install` 后两 app 实际解析到 `postcss@8.5.11`；`pnpm test` 与 `pnpm build` 全部通过（wiki 5.4s 通过 next build，ui 通过完整路由 prerender）；
  3. **uuid**：仅在 `apps/negentropy-ui/package.json` 的 `pnpm.overrides` 追加 `"uuid": ">=14.0.0"`（wiki 不依赖 uuid）；跨 3 个 major（v11→v12 ESM-only / v13 移除默认 export / v14 修补本 CVE）的强制升级风险点是 `@ag-ui/client@0.0.47` 内部对 uuid 旧 API 的引用——`pnpm test`（441/441 通过，含 `agui-session-response` / `useAgentSubscription` / `ndjson-agent` 等触达 `@ag-ui/client` 的链路）+ `pnpm build`（完整路由 prerender 含 chat/agent 关联页面）双重验证未发现回归。
- **后续防范**：
  1. **Negative Prompt：直接依赖的安全下限要在配置层声明，不要只靠 lock 文件兜底**——`pyproject.toml` / `package.json` 是对人/对未来 contributor 的契约，lock 仅是当下解析快照；新人 reset lock 后会回到旧版本则形同虚设；
  2. **`pnpm.overrides` 是间接依赖 CVE 的标准范式**——上游不发新版时通过 override 强制升级即可；本次范式（在 ui 已有 overrides 区块上增量追加；为 wiki 从无到有新建 overrides 区块）可作为后续同类 CVE 处理模板；
  3. **跨 major 强制升级必须三重验证（test + build + 关键路径冒烟）**——uuid v11→v14 跨 3 major 是高风险变更，仅靠 lock 解析成功不构成"安全"信号；
  4. **保留即使升级后仍可能需要的兼容补丁**——本次未删 `normalize_api_base_for_litellm`，仅由测试证明它在 1.83.14 仍兼容；上游 fix 与本地补丁的潜在双重叠加（如 `/v1/v1`）需通过断言测试（已存在）守住；
  5. **建议下一步**：评估引入 `.github/dependabot.yml` 自动化 + 周度依赖安全检查（本 PR 不做，避免爆炸半径扩大）。
- **同类问题影响**：
  1. 任何后续间接依赖 CVE（特别是 npm 生态被 framework 锁住的传递依赖），首选 `pnpm.overrides` 升级而非 framework 整体升级；
  2. litellm 是高频迭代的上游，建议每月观察 1 次 changelog；其 1.83.x 系列的路径构造缺陷由本仓 `normalize_api_base_for_litellm` 补丁兜底，未来若 litellm 2.x 发布需重测该补丁；
  3. `@ag-ui/client@0.0.47` 在 ui 的 overrides 中显式 pin，长期需关注上游是否发布修订版本以减少 override 长链。

---

<a id="I-025"></a>

## I-025：Wiki 新建发布因 Catalog Singleton 唯一约束触发 500 InternalServerError

- **表因**：Wiki 页「新建 Wiki 发布」对话框点击「创建」时，对已存在 LIVE 发布的 Catalog 二次提交 → `POST /api/knowledge/wiki/publications → 500 Internal Server Error`，前端 toast 仅显示无信息含量的「Failed to create wiki publication: Internal Server Error」。
- **根因**：[`apps/negentropy/src/negentropy/knowledge/api.py::create_wiki_publication`](../apps/negentropy/src/negentropy/knowledge/api.py) 的 `try/except` 仅捕获 `ValueError`（参数校验），未覆盖 `sqlalchemy.exc.IntegrityError`。DB 端两条相关约束（[`uq_wiki_pub_catalog_active`](../apps/negentropy/src/negentropy/db/migrations/versions/0007_catalog_singleton_phase_a.py) 部分唯一索引 `WHERE publish_mode='LIVE'` —— Phase A 设计的「每 catalog 仅允许 1 个 LIVE 发布」与 [`uq_wiki_pub_catalog_slug`](../apps/negentropy/src/negentropy/models/perception.py) 复合唯一约束）在违反时抛 `UniqueViolationError`，沿 SQLAlchemy → ASGI 中间件栈直接漏出，未被翻译为 4xx 业务响应；前端 [`createWikiPublication`](../apps/negentropy-ui/features/knowledge/utils/knowledge-api.ts) 仅读 `res.statusText`、不解析响应体，最终用户看不到任何排障线索。本次问题与 [I-016](#I-016) 同型（同一端点、不同根因），属「错误处理缺失」而非「约束错误」。
- **处理方式**（**最小干预 + 双层防御 + 与 `_map_exception_to_http` 同形 SSOT 错误结构**）：
  1. **后端业务前置检查**：在 `create_wiki_publication` 拿到 `catalog` 后、调用 `wiki_svc.create_publication` 前，新增两次轻量 `select(...).limit(1)` 查询（参考 `interface/api.py:1358-1360` 既有 SubAgent 创建端点写法）：
     - 同 catalog 的 LIVE 发布命中 → `409` + `WIKI_PUB_CATALOG_LIVE_CONFLICT`，details 携带既有发布 `id` / `name` / `slug` 引导用户跳转编辑或归档；
     - 同 (catalog, slug) 命中 → `409` + `WIKI_PUB_SLUG_CONFLICT`；
     - slug 归一化复用 `negentropy.knowledge.slug.slugify`（与 service 内部一致，避免双重 slugify）。
  2. **`IntegrityError` 兜底**：包裹 `await db.commit()` 捕获 `sqlalchemy.exc.IntegrityError`（参考 `interface/api.py:1391-1395` 既有写法），按 `exc.orig` 字符串中约束名映射回相同的 409 code，覆盖竞态与未来新增约束场景；命中时显式 `await db.rollback()`。
  3. **错误体统一**：与 `_map_exception_to_http`（[`api.py:238-287`](../apps/negentropy/src/negentropy/knowledge/api.py)）同形 `{code, message, details}`；中文 message 直接面向用户。
  4. **前端透传**：`apps/negentropy-ui/features/knowledge/utils/knowledge-api.ts::createWikiPublication` 改为复用 `handleKnowledgeError<T>` —— 既有 `parseKnowledgeError` 已能解析 `detail.message` / `detail.code` 嵌套结构（[`knowledge-api.ts:919-947`](../apps/negentropy-ui/features/knowledge/utils/knowledge-api.ts)）；`CreateWikiPublicationDialog` 的 `toast.error(err.message)` 自然显示中文友好提示，UI 层零改动。
  5. **测试**：`tests/integration_tests/knowledge/test_wiki_publish_modes.py` 新增 `TestCreateWikiPublicationApiConflict` 三例（LIVE 冲突 / SLUG 冲突 / `CATALOG_NOT_FOUND` 回归），引入 `isolated_wiki_catalog` fixture 用 `test-wiki-pub-conflict-<uuid>` 派生独立 app_name 规避 dev DB 的 [`uq_doc_catalogs_app_singleton`](../apps/negentropy/src/negentropy/db/migrations/versions/0007_catalog_singleton_phase_a.py) 约束（即 [I-015](#I-015) 单实例 Catalog 收敛副作用）。
- **后续防范**：
  1. **Negative Prompt：DB 唯一约束必须有 application-level 友好降级路径**——任何 `UniqueConstraint` / `CREATE UNIQUE INDEX`（含 partial）写入路径都应在端点层做「业务前置检查 + IntegrityError 兜底」双层防御；前置检查给出最清晰错误消息，IntegrityError 兜底覆盖竞态。仅靠数据库约束兜底会让用户拿到 500 + 无信息含量错误，违反 AGENTS.md「Feedback Loops」原则。
  2. **同型扫荡审计**：本仓库其他端点（`apps/negentropy/src/negentropy/{knowledge,interface,memory,auth}/api.py`）凡涉及 `db.add(...)` + `db.commit()` 组合的 INSERT / UPDATE 路径，应一并审计 `IntegrityError` 是否被显式捕获并翻译为 4xx；现已知 `interface/api.py:1336/1393/1496` 三处 SubAgent 端点已有正确写法可作为模板复用。
  3. **前端 fetch helper 写作纪律**：所有 `fetch().then(res => !res.ok ? throw new Error(res.statusText) : ...)` 形式均存在「丢响应体」缺陷，应改为 `handleKnowledgeError<T>` / `parseKnowledgeError` 统一路径；后续可在 `apps/negentropy-ui/features/*/utils/*-api.ts` 全文检索「`statusText`」做一次性扫荡。
- **同类问题影响**：
  1. **同 endpoint 历史漏洞**：[I-016](#I-016) 已修复 `app_name NOT NULL` 缺失导致的 500，本次修复 `uq_wiki_pub_catalog_active` 触发的 500，二者同因不同果——「endpoint 缺失结构化错误处理」是结构性问题，不是单次 bugfix。
  2. **`update_wiki_publication` / `archive` / 等同类端点**未做约束冲突防御，未来若新增约束（如 `theme` 唯一性、跨 app 互斥），会复现同型问题；建议在 service / DAO 层统一接入领域异常 + 端点层 `_map_exception_to_http` 路径（本次按最小干预原则未推进，记录为可观测的债务）。

---

<a id="I-026"></a>

## I-026：Knowledge Base Retrieve 全屏空白：前端聚合层静默吞噬 rejection × 后端 hybrid 缺降级路径

- **表因**：用户在 `/knowledge/base` 页输入查询词、勾选 Corpus、选择 hybrid 模式，点 Retrieve 后**结果区完全空白且无任何错误提示**。后端日志可见 `POST /knowledge/base/{id}/search → 500` 与 `infrastructure_error`（litellm 调 Gemini `:batchEmbedContents` 上游返 `400 {"error":{"message":"request body doesn't contain valid prompts"}}`）。
- **根因**（双层 Bug，缺一不可）：
  1. **前端**（`apps/negentropy-ui/features/knowledge/utils/knowledge-api.ts::searchAcrossCorpora` 旧实现）：`Promise.allSettled` 后只读取 `fulfilled` 分支，`rejected` 直接 `forEach` 跳过、调用方收到 `{count:0, items:[]}` —— 当**全部** Corpus 均失败（或仅勾选一个）时无错误抛出。`handleRetrieve`（`app/knowledge/base/page.tsx`）走"成功路径"，`setRetrievalResults([])` 致 UI 空白且不触发 `retrievalError` banner。
  2. **后端**（`apps/negentropy/src/negentropy/knowledge/service.py::search` 旧实现）：hybrid / rrf 模式下 `await self._embedding_fn(query)` **未捕获 `EmbeddingFailed`**，外部 Embedding 上游故障直接传播为 500，丧失"keyword 仍可用"的优雅降级。`api.py::_map_exception_to_http` 将 `EmbeddingFailed` 与 `SearchError` 合并映射到 500，前端无法区分"自身错误（重试无意义）"与"上游错误（修复后再试）"。
- **处理方式**（分层防御 + 诊断仪器化）：
  1. **前端**：`searchAcrossCorpora` 改为聚合三态：全部 fulfilled → 原结果；部分 rejected → 返回 `errors[]` 字段 + 成功项；全部 rejected → 抛聚合错误（合并 reasons，限长 200 字符）。`SearchResults` 类型扩展可选 `errors?: SearchResultError[]`。`handleRetrieve` 在 `errors` 非空时通过 `toast.warning` 透出原因，避免静默丢失。
  2. **后端 service**：hybrid 模式 `try { embedding_fn(query) } catch EmbeddingFailed` → `query_embedding=None` 走既有 keyword-only 守卫；rrf 模式失败时走与 `not embedding_fn` 等价的 keyword 回退路径；semantic 模式仍传播 `EmbeddingFailed`（纯语义无降级语义）。**复用**已有 `_repository.keyword_search` / `_hydrate_match_metadata` / `_lift_hierarchical_matches`，零新接口。
  3. **后端 api**：拆分 `_map_exception_to_http` 中 `EmbeddingFailed` 分支映射到 `502 Bad Gateway`（保留 `code="EMBEDDING_FAILED"`）；`SearchError` 维持 500。
  4. **诊断仪器化**：`embedding.py::embed/batch_embed` 调用 litellm 前后增加结构化日志：`api_base_host`（脱敏 path/credentials 仅留 host）、`input_count`、`text_preview`、`kwargs_keys`；失败时附加 `upstream_response_text`（从 `MaskedHTTPStatusError.text` 沿异常链 `__cause__/__context__` 提取，已被 litellm 脱敏 URL，限长 500 字节）。后续同类问题用户可一眼定位"实际请求到了哪个 host + 上游原始错误"，无需 `litellm._turn_on_debug()` 全开。
  5. **测试锁定**：新增 `tests/unit_tests/knowledge/test_search_resilience.py`（5 例：hybrid/rrf 降级、semantic 传播、`EmbeddingFailed→502`、`SearchError→500`）+ `tests/unit/knowledge/searchAcrossCorpora.test.ts`（3 例：全 fulfilled / 部分 rejected / 全 rejected）。
- **后续防范**：
  1. **`Promise.allSettled` 必须聚合 rejection**：本仓库前端任何 `Promise.allSettled` 调用点都必须显式处理 `rejected` 分支（聚合抛错或 errors[] 暴露），**禁止**仅 `if (status === "fulfilled")` 的"沉默扫描"模式。建议在 `apps/negentropy-ui/features/*/utils/*-api.ts` 全文检索 `Promise.allSettled` 与 `status === "fulfilled"` 做一次性扫荡。
  2. **外部依赖错误码语义**：调用 vendor / 上游 API 失败应映射到 `502 Bad Gateway`（不是 500），让前端能区分"我自己的 bug"与"对端坏了"。本次以 `EmbeddingFailed` 为模板，后续 `Reranker / LLMExtractor / EntityExtraction` 等同类外部依赖失败应同步对齐。
  3. **hybrid / 多源融合检索必须保留至少一条降级路径**：任何"语义 + 关键词"融合模式当语义信号不可用时应自动退化为关键词，反之亦然。本次 `service.py::search` 已落实 hybrid 与 rrf 两种降级；新增检索模式（如未来 `cross_encoder_rerank`）需走同等"任一信号失效仍可返回结果"的契约。
  4. **诊断信号优先于"加日志再说"**：embedding / vendor 调用类的失败日志必须包含 `api_base_host`（脱敏）+ `upstream_response_text`，否则用户拿到日志也无法定位上游归属（vendor / 自建代理 / 网关）。这次将该模式落到 `embedding.py`，可作为新增 vendor 调用模板。
- **同类问题影响**：
  1. **前端聚合层**：`fetchCatalogTree` / `searchGraph` / 任何 `Promise.allSettled` + 多 corpus / 多 source 聚合的端点都需复盘是否有相同"沉默丢失 rejected"反模式。
  2. **后端外部依赖错误码**：`Reranker.rerank` / `LLMExtractor.extract` / `EntityExtractionError` / `RelationExtractionError` 等同型 `InfrastructureError` 子类目前仍走默认 500 通道，后续可统一上调到 502（与 `EmbeddingFailed` 对齐）。
  3. **环境侧排查（独立于代码修复）**：本次错误响应 JSON `{"error":{"message":"..."}}` 缺失 Google 官方必有的 `code/status` 字段，强烈倾向是 `NATIVE_GEMINI_BASE_URL` 被覆写到了非官方代理（如 `gemini-balance` / `one-api`）的 native API 模拟，其 `:batchEmbedContents` 校验不完整。用户可执行 `echo $NATIVE_GEMINI_BASE_URL` 与 `curl -H "x-goog-api-key: $KEY" -H "Content-Type: application/json" -d '{"requests":[{"model":"models/text-embedding-004","content":{"parts":[{"text":"hi"}]}}]}' http://localhost:3392/api/gemini/v1beta/models/text-embedding-004:batchEmbedContents` 直接抓上游响应定位。本次代码修复**不消除**根因故障（仍需用户配置侧排查），但**消除**"故障 → 无声空白"链路，确保用户可见可诊断。

---

<a id="I-027"></a>

## I-027：negentropy-wiki 站点 favicon.ico 不生效，浏览器回落默认地球图标

- **表因**：访问已发布的 Wiki 站点（`apps/negentropy-wiki`）时，浏览器标签页未显示 Negentropy 品牌图标，回落为默认地球图标；标签内文字「Negentropy」可见，但图标缺位影响品牌识别。
- **根因**：`apps/negentropy-wiki/src/app/favicon.ico` 是**畸形 ICO 文件**——
  1. 通过 `file(1)` 检验：`MS Windows icon resource - 1 icon, 256x-1, 32 bits/pixel`，仅含**单一分辨率**条目，且高度字节为 `0xFF`（=255）而非合法的 `0x00`（=256）；十六进制头部 `0000 0100 0100 00ff …` 第 7 字节即为高度，确认编码异常。
  2. 内嵌 BMP DIB 高度为 510（ICO 规范该字段为图像两倍高），即实际像素为 256×255 非方形；
  3. 文件体积 269,342 字节（远超合理 favicon 体量），暗示是源 PNG 直接外裹 ICO 头未做尺寸归一与多档生成；
  4. 源图 `apps/negentropy-wiki/public/logo.png` 本身是 800×798 非方形 PNG，转换工具未做 padding/裁切便直接吐出畸形 ICO。

  现代浏览器（Chrome / Firefox / Safari）对此类「单分辨率 + 非方形 + 高度字段错误」组合解析失败，按规范回退默认图标。
- **已排除的伪因**（避免下次走同样弯路）：
  1. 中间件 / 代理拦截：`apps/negentropy-wiki/next.config.ts` 仅 rewrites `/api/:path*`，不涉及 `/favicon.ico`；
  2. 顶层动态路由 `[pubSlug]/page.tsx` 拦截：Next.js App Router 文件系统型 metadata（`favicon.ico` / `icon.{ts,png}`）优先级**高于**任何 `[slug]` dynamic segment，本机 `curl -I /favicon.ico` 返回 `image/x-icon`、`curl -I /<random-slug>` 返回 HTML，证明无误命中；
  3. standalone 构建产物缺失：`pnpm build` 后 `.next/standalone/.next/server/app/favicon.ico/route.js` 与同级 `favicon.ico.body` / `favicon.ico.meta` 均存在，`start-production.mjs` 通过 `server` 子目录链接已涵盖；
  4. layout.tsx 元数据冲突：`metadata.icons.apple = "/logo.png"` 仅追加 `<link rel="apple-touch-icon">`，不影响 `<link rel="icon">` 自动注入。
- **处理方式**（最小干预 + 复用驱动）：
  1. 用 `uv run --with 'pillow>=11' --no-project python` 调 Pillow 对 `public/logo.png` 做 `ImageOps.pad` 居中透明 padding 至方形（800×800），再 `Image.save(format="ICO", sizes=[(16,16),(32,32),(48,48),(64,64),(128,128),(256,256)])` 一次性生成多分辨率 ICO，覆盖原 `src/app/favicon.ico`；
  2. 不动 `layout.tsx` / `next.config.ts` / `start-production.mjs`，保留 App Router 自动注入路径；
  3. 验证链：`file ...favicon.ico` 显示 `6 icons, 16x16 ... 256x256 PNG image data` ✓；`pnpm build && pnpm start` 后 `curl -I http://localhost:3092/favicon.ico` 返回 `200 / image/x-icon / 118192 bytes` ✓；首页 HTML 自动注入 `<link rel="icon" href="/favicon.ico" type="image/x-icon" sizes="16x16"/>` ✓。
- **后续防范**：
  1. **ICO 必须方形 + 多分辨率**：任何 favicon.ico 入库前需走 `file <path>` 自检，至少包含 16×16 / 32×32 两档，且尺寸为方形；非方形源图必须先 padding 或裁切为正方形再转换；
  2. **优先复用 Pillow 流水线**：本仓库后续新增/替换 favicon 时，沿用本次 Pillow `ImageOps.pad` + `save(format="ICO", sizes=[…])` 模板，禁止使用未经 padding 的「原图直裹 ICO 头」流程；
  3. **PR 自证截图**：涉及 favicon 等品牌资产的 PR 必须附「浏览器 tab 截图（替换前 / 替换后）」与 `file` 命令输出截图，避免依赖肉眼判断；
  4. **参照样板**：`apps/negentropy-ui/app/favicon.ico` 为 9 档多分辨率正确范本（`file` 输出含 `9 icons, 16x16 ... 32 bits/pixel`），可作为对照基线。
- **同类问题影响**：
  1. 凡通过自动化脚本生成 ICO 的入口（包括未来可能的 `apps/*/src/app/favicon.ico`、`apps/*/src/app/icon.{png,svg}`、`apps/*/src/app/apple-icon.png`）均需复核是否走 padding+多档流程；
  2. 已发布 Wiki Publication 的 OpenGraph / Twitter Card 图（如未来引入 `apps/negentropy-wiki/src/app/opengraph-image.{png,jpg}`）同样存在「非方形源图直接交付」风险，建议在引入前预设统一的资产生成脚本（`scripts/build-icons.mjs` 或 `scripts/build-icons.py`）作为单一事实源。

---

<a id="I-028"></a>

## I-028：Knowledge Base Retrieve 查询时未使用 Corpus 自配 Embedding 模型，导致 query/index 模型不一致

- **表因**：用户在 Corpus Settings 页已显式选定 `Embedding Model = openai/text-embedding-3-small`（1536 维），执行 Retrieve（hybrid 模式）时后端仍使用全局默认 `gemini/text-embedding-004`，该模型经 `localhost:3392` 翻译代理对 Gemini `batchEmbedContents` 实现不全，返回 `400 "request body doesn't contain valid prompts"`，重试 3 次失败 → HTTP 500（I-026 的 keyword 兜底已在后续 commit 落地，但 embedding 模型选择的契约缺口仍存在）。
- **根因**：**索引侧与查询侧 embedding fn 解析路径不对称**：
  1. **索引侧**（`service.py::_attach_embeddings`，line 2906-2913）：读 `corpus.config['models']['embedding_config_id']`，命中则 `build_batch_embedding_fn(embedding_config_id)`，走 corpus 自身配置；
  2. **查询侧**（`service.py::search`，line 2540-2542 / 2625-2629）：直接使用实例化时锁定的 `self._embedding_fn`（全局默认 fn），**从未读 corpus.config**。
  后果：索引产物按 OpenAI 1536 维生成，查询走全局默认 gemini/text-embedding-004（768 维）→ 模型不一致 + 上游链路故障双重失败。
- **处理方式**（最小干预 + 索引/查询对称化）：
  1. 新增 `_resolve_embedding_fn(corpus_config)` 私有方法（紧邻 `_extract_embedding_config_id`），复用 `build_embedding_fn` + `_extract_embedding_config_id`，corpus pin 优先 → 退回 service 默认 fn；
  2. `search()` 入口新增 `corpus_config = await self._get_corpus_config(corpus_id)` + `embedding_fn = self._resolve_embedding_fn(corpus_config)`；
  3. rrf / hybrid / semantic 三分支的 `self._embedding_fn` 替换为本地变量 `embedding_fn`；
  4. I-026 的 `EmbeddingFailed → keyword 兜底`、`502 映射`、诊断日志（`api_base_host` + `upstream_response_text`）原样保留，零回归；
  5. 配套 5 例单元测试：corpus pin 命中 / 落空 / hybrid keyword 兜底 / rrf 走 pin / semantic 失败上抛，回归 I-026 的 5 例全部绿色。
- **后续防范**：
  1. **索引/查询 fn 解析必须对称**：任何新增"按 corpus 选择 fn"的场景（如 reranker fn、LLM extractor fn）需同时检查 `_attach_embeddings` 索引侧与 `search` 查询侧是否共用同一条判别逻辑。建议将 `_resolve_embedding_fn` 模式推广为通用 `_resolve_fn_for_corpus(corpus_config, fn_type)` 助手。
  2. **corpus 级配置消费审计**：新增 corpus.config 子键（如 `models.reranker_config_id`）时，需逐路径确认 `search()`、`_attach_embeddings()`、`semantic_chunk_async()` 三处消费点均覆盖。
- **同类问题影响**：
  1. **chunking 阶段** `semantic_chunk_async`（service.py:2783）仍直接使用 `self._embedding_fn`，属于 index-time 另一支路；若 Hierarchical 模式需要按 corpus 配切 embedding 模型，需同法修补；
  2. **LLM 模型对称性**：`KnowledgeQA` / `extractor` 路径中 LLM 模型的 corpus 级解析是否对称，需独立审计。

---

<a id="I-029"></a>

## I-029：Home Ping 500 复发：文档侧 `--reload_agents` 未同步 `cli.py` 修复

- **表因**：用户在 Home 页发送 "Ping, give me a pong"，前端无响应；后端日志 `POST /run_sse` 返回 500，异常 `ValueError: Agent not found: 'negentropy'. No matching directory or module exists in '.../src/negentropy/negentropy'`。
- **根因**：`cli.py` 的 `agents_dir` 已在 commit `35204ff` 从 `src/negentropy` 修正为 `src`（通过 `Path(__file__)` 推导绝对路径，免疫 cwd 漂移），但 `README.md`、`docs/zh-CN/README.md`、`docs/architecture/development.md`、`docs/user-guide.md` 共 4 个文件 7 处启动命令仍写 `uv run adk web --port 8000 --reload_agents src/negentropy`。用户照文档启动后端复现旧 bug。
- **二阶影响**：错误 `agents_dir` 导致 `src/services.py`（ADK `load_services_module` 桥接）不被加载，`apply_adk_patches()` 完全不执行 → 5 条扩展路由（`/auth`、`/knowledge`、`/memory`、`/interface`、`/sessions`）缺失，所有自定义中间件（`TracingInitMiddleware`、`AuthMiddleware`）不挂载，LiteLLM OTel callback 不注册，模型配置缓存不预热。错误命令的爆炸半径远不止 500。
- **处理方式**：将所有文档中的 `uv run adk web ... --reload_agents src/negentropy` 统一替换为 `uv run negentropy serve ...`。CLI 包装器在 [`cli.py`](../apps/negentropy/src/negentropy/cli.py) 用 `Path(__file__)` 锚定 agents_dir，是单一事实源（SSOT），用户无需记忆易错的 `--reload_agents` 参数值。
- **后续防范**：
  1. **代码与文档 SSOT 联动**：修改 `cli.py` 的启动参数或默认值后，**必须**同步 grep 全仓文档（`grep -rn "adk web\|reload_agents" --include="*.md" .`）确保一致性；
  2. **启动命令归口**：文档中一律推荐 `uv run negentropy serve`，不再直接暴露 `adk web` 命令；
  3. **CHANGELOG 自检**：涉及 CLI/启动参数的 PR 在 CHANGELOG 条目中显式标注「文档已同步」或「仅代码侧」。
- **同类问题影响**：其他被 CLI 包装的底层命令（如未来可能的 `uv run negentropy migrate` 包装 `alembic upgrade head`），若文档仍直接引用底层命令且参数有差异，同样存在漂移风险。

---

<a id="I-030"></a>

## I-030：SubAgents 主 Agent（NegentropyEngine）同步防回归

- **表因**：用户在 SubAgents 页点击 "Sync Negentropy" 后，toast 显示 "Synced: created 0, updated 5, skipped 0"，页面仅出现 5 个子 Agent 卡片，缺少主 Agent（NegentropyEngine）。
- **根因**：用户运行的是旧版后端（commit `35204ff feat(agent-defs)` 之前）。旧版 `build_negentropy_subagent_payloads()` 仅返回 5 个 subagent payload，不含 root Agent。当前代码已修正：`subagent_presets.py` 返回 6 个 payload（1 root + 5 subagent），前端 `SubAgentCard.tsx` 有 Root 徽章，`page.tsx` 有 root 置顶排序。用新代码重新 sync 后 DB 会 `created=1`（root）+ `updated=5`（subagents），主 Agent 卡片正常出现。
- **处理方式**：纯文档侧修复（同步启动命令），消除用户复现旧 bug 的路径。运行时代码已正确，无需修改。
- **后续防范**：
  1. **Sync 诊断**：若再次出现「sync 计数与预期不符」，检查后端版本是否包含 `build_negentropy_root_agent_payload()`，以及 DB 中是否存在 `owner_id` 不匹配的旧行；
  2. **Root Agent 只读约束**：当前 SubAgents 页对 root Agent 的 Edit/Delete 操作未做只读限制（root Agent 的结构定义由代码硬编码，编辑 instruction/model 通过 InstructionProvider/DynamicModel 在运行时生效，但 sub_agents/tools 等结构性字段不可通过 UI 变更）。建议后续在 UI 层对 `kind === "root"` 卡片禁用 Delete、对结构性字段标灰。
- **同类问题影响**：若后续新增 Pipeline Agent（如 `KnowledgeAcquisitionPipeline`、`ProblemSolvingPipeline`、`ValueDeliveryPipeline`）到 sync payload 中，需同步更新 toast 预期计数（从 6 增至 9）。

---

<a id="I-031"></a>

## I-031：Home 页长耗时回复双气泡 + 首条未格式化（语义去重 8s 时间窗在 ADK partial/final 非对称下失效）

- **表因**：用户在 Home 主聊天页发送 "Ping, give me a pong" 后，Agent 同一条回复被渲染为两个独立气泡：第一个气泡处于"流式中"视觉态（amber 虚线边框 / `border-dashed border-amber-300/70`）且内容以未格式化纯文本呈现；第二个气泡才以正常 Markdown 渲染。
- **根因**（多层级联）：
  1. **ADK 持久化与实时流的非对称性**：ADK 流式产出多条 `partial=true` 增量片段 + 一条 `partial=false` 终态事件，但仅持久化终态事件。`AdkMessageStreamNormalizer.consume()` (`apps/negentropy-ui/lib/adk.ts:131`) 用首个 partial 的 `payload.id` 锁定 openMessage 的 `messageId`；hydration 重放时只看到终态事件，于是用终态自身的 `payload.id` 创建新 openMessage。**realtime ledger entry id ≠ hydration ledger entry id**。
  2. **语义去重的 8s 时间窗硬拒绝**：`apps/negentropy-ui/utils/message-ledger.ts::isSemanticEquivalentEntry` 通过内容近似 + 8s 时间窗匹配 messageId 不同的实时/历史 entry。但 realtime 的 `createdAt = MIN(所有 partial 时间戳) = T1`（流式开始），hydration 的 `createdAt = Tf`（流式结束）。当生成耗时 `Tf - T1 > 8s`（多段落 / 列表型答复极易越过），硬拒绝触发，去重失败。
  3. **失败级联**：`mergeEventsWithRealtimePriority`（`session-hydration.ts:175`）依赖语义等价 → hydrated 文本事件未过滤；`mergeMessageLedger`（`message-ledger.ts:412`）同样失败 → ledger 双 entry；`buildConversationTree`（`conversation-tree.ts:576`）的 `findMatchingTextNodeId` 第 372 行硬过滤 `streaming !== true` 节点，已收尾的 realtime 节点被跳过 → 走 fallback 分支新建 `message:F` 节点 → `walkTurnNode`（`chat-display.ts:500`）在同一 turn 下产出双 assistant 气泡。
- **处理方式**（最小干预 + 正交分解）：
  1. **主修复**：`isSemanticEquivalentEntry` 在 trim 后内容**严格相等**时跳过 8s 时间窗硬拒绝（`message-ledger.ts:99-108`）。同 threadId+runId+role+strict-equal 已收敛 → 不可能是两条独立消息。
  2. **防御性收敛**：`findMatchingTextNodeId` 在 assistant 路径下，当现有节点已收尾但内容严格相等时仍允许复用（`conversation-tree.ts:368-393`），避免 hydrated CONTENT 落入 fallback 分支。user 路径仍要求流式态，避免误并历史用户消息。
  3. **回归测试**：`message-ledger.test.ts` / `session-hydration.test.ts` / `conversation-tree.test.ts` 各新增一条覆盖 ">8s 跨度 + messageId 不同 + 内容严格相等" 的端到端用例。
- **后续防范**：
  1. **时间窗参数化警惕**：任何"基于固定时间窗的等价/去重"判定（如这里的 8s）都隐含「事件链路在该时间内完成」假设。当上游链路存在「分段产出 + 终态合并」模式（ADK partial/final、流式 LLM 的 chunk 合并、批量 ETL 的 staging→commit）时，应用层时间窗必须考虑分段间隔可能超过预期阈值，优先采用「内容严格相等 + 业务键收敛」做主判别，时间窗仅作辅助。
  2. **正交分解修复**：UI 重复渲染问题应在三层（ledger 去重、events 过滤、tree 节点匹配）独立加固，而非单点修补，避免某层规则更新后另两层退化为兜底失效。
  3. **Realtime/Hydration 对称性审计**：实时流与历史回放共用同一组 normalizer + ledger + tree 构建器是 SSOT 的体现；任何分支引入的"仅在某条路径生效"的 ID 生成 / 时间戳映射 / 结构变换，都应同步在另一路径补齐对称行为。
- **同类问题影响**：
  1. ADK 之外其他流式来源（如 OpenAI / Anthropic streaming SDK 直连）若遵循 partial/final 分别持久化的模式，触发同样的 messageId 漂移；本次修复对它们同样生效。
  2. 工具调用链路：`openMessage` 在 `messageShouldFlushAfterPayload` 触发 flush 时关闭。若 tool call 前后两段同内容 assistant 文本被 flush 切分为独立 message，同样会因 messageId 不同被本次的「严格内容相等」逻辑收敛——这是预期行为（同 turn 同内容理应合一）。
  3. 后续若引入 reranker / re-extract 阶段对消息 content 做规范化重写，需重新评估「严格内容相等」的命中率；必要时在 `isEquivalentMessageContent` 已有的容错下扩展（含/被含 + Jaccard）。

---

<a id="I-032"></a>

## I-032：Home 对话子任务 title 生成 `litellm.AuthenticationError`：缓存 miss 后回退到无 api_key 的硬编码默认

- **表因**：用户在 Home 页发送 "Ping, give me a pong"，主对话回复正常，但后端日志反复出现 `WARNING engine.summarization | title_generation_failed error=litellm.AuthenticationError: AuthenticationError: OpenAIException - The api_key client option must be set ...`。前端会话标题始终显示首条 user 消息截断版（fallback），不出现 LLM 生成的语义化标题。
- **根因**：`apps/negentropy/src/negentropy/engine/summarization.py::SessionSummarizer.__init__` 是同步方法，调用 `get_cached_llm_config()`（`config/model_resolver.py:68`）从内存缓存读默认 LLM 配置；缓存 TTL 仅 60s（`_CACHE_TTL=60.0`，`model_resolver.py:29`），bootstrap 启动时 `_warm_model_config_cache` 预热后即开始倒计时。缓存 miss 时回退到 `get_fallback_llm_config()` → 硬编码 `_DEFAULT_LLM_KWARGS = {"temperature": 0.7, "drop_params": True}`（`model_resolver.py:33-36`），**不含 `api_key`**。LiteLLM 在 `_build_completion_args` 时未拿到凭证，直接抛 `AuthenticationError`。这与 commit `8ce35d5 fix(agent-llm)` 修复的 `DynamicRootLiteLlm` 是同源问题——主对话路径已切换到 `await resolve_llm_config()` 走 DB 凭证，但 title 生成这条子对话路径未同步覆盖。
- **二阶影响**：
  1. 后台任务静默失败：`_generate_title_for_session` 仅 `logger.warning` 不抛异常，前端无明确错误反馈；
  2. 体感：每个新会话首条消息后约 60s（缓存窗口外）触发一次 warning，干扰排障；
  3. 配置漂移盲区：用户修改 vendor_configs 后立即测 title 生成可能恰好命中缓存窗口而表现正常，下次冷启动反而失败——故障复现具有时间窗口性，难诊断。
- **处理方式**（最小干预 + 异步边界对称化）：
  1. **`SessionSummarizer.__init__` 重构**：签名改为 `def __init__(self, model: LiteLlm)`，仅承担「持有已构造模型实例」职责，不再做凭证解析；
  2. **新增 `@classmethod async def create(cls)` 工厂**：内部 `name, kwargs = await resolve_llm_config()`（`model_resolver.py:104`，与 `_dynamic_model.py:132` 同 SoT），`kwargs = dict(kwargs)` 防御性浅拷贝，注入 `max_tokens=20`，返回 `cls(LiteLlm(name, **kwargs))`；
  3. **调用方切换**：`apps/negentropy/src/negentropy/engine/adapters/postgres/session_service.py:291` 把 `summarizer = SessionSummarizer()` 改为 `await SessionSummarizer.create()`，外层 try/except 已覆盖；
  4. **测试**：新增 `tests/unit_tests/engine/test_summarization.py` 3 例，分别锁定「`create()` 走 `resolve_llm_config` 注入凭证 + max_tokens」「kwargs 防御性拷贝不污染上游」「`__init__` 仅接收实例」。
- **后续防范**：
  1. **凡是「构造 LLM 客户端」的代码路径必须走 async resolver**：grep `LiteLlm(`、`get_cached_llm_config`、`get_fallback_llm_config`，若仍存在 `__init__` 同步路径，需评估是否同样存在 cache miss 回退到无凭证默认的风险；
  2. **硬编码 fallback 的边界守则**：`_DEFAULT_LLM_KWARGS` 不含 `api_key` 是合理的（避免硬编码密钥），但意味着 fallback 路径**必然**无法直接发起 LLM 请求——任何消费 fallback 的代码必须有显式凭证注入流程（典型如 vendor_configs 表读写）；如未来引入"完全无凭证场景"（mock 模式 / dry-run），需独立 sentinel 而非依赖 fallback 兜底；
  3. **缓存 miss 不应是隐性失败**：`get_cached_llm_config` 返回 `None` 时调用方应明确路径选择（要么 await resolve，要么返回错误），不应 silently fall through 到 fallback；
  4. **commit `8ce35d5` 模式补全审计**：`_dynamic_model.py` 的 `await resolve_llm_config()` 修复模式应推广到所有「默认模型路径」的消费点，非仅 root agent 与 title generator。
- **同类问题影响**：
  1. 任何继承自 `LiteLlm` 或在同步 `__init__` 中构造 LLM 客户端的代码（`SubAgent` 工厂、`KnowledgeQA` 抽取器、未来的 `Pipeline Agent`）；
  2. Embedding 端：`build_embedding_fn` 路径若有同步 cache miss 回退到不含凭证的硬编码默认，存在同类风险，需独立审计；
  3. 跨 Agent 复用同一 ContextVar 的场景，若 ContextVar 在子任务中被清空（如 `_generate_title_for_session` 离开主请求 ContextVar 链路）也会触发"凭证消失"——本次修复对 title 路径恰好通过 `resolve_llm_config()` 直读 DB 绕开了 ContextVar 依赖，可作为同类场景模板。

---

<a id="I-033"></a>

## I-033：OTLP HTTP `_log_exporter` / `_metric_exporter` 反复 404：ADK 把 `OTEL_EXPORTER_OTLP_ENDPOINT` 当三件套总开关、Langfuse 仅承接 traces

- **表因**：Home 页发起对话期间，后端日志反复出现 `ERROR http._log_exporter | Failed to export logs batch code: 404, reason: <!DOCTYPE html>...Langfuse Icon...statusCode":404`——返回的是 Langfuse 前端 SPA 的 404 错误页（包含 `_next/static/...`、`Langfuse Icon`、`Loading...` 等大段 HTML），每条日志数 KB，每分钟级反复输出污染日志可读性。Metrics 路径同源 404 但触发频率较低（`enable_metrics=False` 时仅在 ADK 系统 metric 偶发触发）。
- **根因**：契约错配 + 框架自动注册行为：
  1. `apps/negentropy/src/negentropy/engine/bootstrap.py:50` 设置 `OTEL_EXPORTER_OTLP_ENDPOINT=<langfuse_host>/api/public/otel`，本意仅供 LiteLLM `"otel"` callback 在 `_normalize_otel_endpoint` 时拼成 `/v1/traces` 上报 traces；
  2. 上游 ADK `google/adk/cli/adk_web_server.py:524-533` 的 `_otel_env_vars_enabled()` 把这个 env var 视为「启用 OTLP 三件套」的总开关，调用 `_setup_telemetry_from_env()` → `maybe_set_otel_providers()` → `_get_otel_exporters()`（`google/adk/telemetry/setup.py:131-154`）；
  3. `_get_otel_exporters()` 在该 env var 存在时**无差别**追加三个 processor：`OTLPSpanExporter`（traces，正常）、`OTLPMetricExporter`（metrics，404）、`OTLPLogExporter`（logs，404）；
  4. `OTLPLogExporter` 默认行为（`opentelemetry/exporter/otlp/proto/http/_log_exporter/__init__.py:87-92`）：未配置 `OTEL_EXPORTER_OTLP_LOGS_ENDPOINT` 时回退到 `OTEL_EXPORTER_OTLP_ENDPOINT` 并通过 `_append_logs_path` 追加 `/v1/logs` → 命中 `https://cloud.langfuse.com/api/public/otel/v1/logs`；
  5. Langfuse 仅支持 `/api/public/otel/v1/traces`，不存在 `/v1/logs` / `/v1/metrics` 接口 → SPA 路由回退到 `/_error` 页面 → 返回 404 + 整段 HTML；
  6. `opentelemetry-instrumentation-google-genai`（CHANGELOG `feat(adk-genai-otel)` 引入）的 `instrumentor.py:53-54` 通过 `get_logger_provider().get_logger(...)` 主动写入 GenAI events，激活了上面的 logs 上报路径——所以每个对话都触发一批 404；
  7. `set_logger_provider` / `set_meter_provider` 由 `Once`-lock 保护（`opentelemetry/_logs/_internal/__init__.py:276-305`）：首次调用胜出，后续调用静默忽略（仅 warning）。
- **二阶影响**：
  1. 日志噪声严重影响排障——大段 HTML 反复刷屏；
  2. 网络消耗：每秒级 OTLP batch flush 持续向 Langfuse 上报无用数据；
  3. 用户误以为 Langfuse 配置错误（实际 traces 链路完全正常）。
- **处理方式**（手术刀式 + 最小干预）：
  1. **抢占 Once-lock**：在 `bootstrap.py` 设置 OTel env vars 之后、ADK Web Server 实例化之前，新增 `_install_noop_otel_logs_metrics_providers()` helper：用「无 processor / 无 reader」的 SDK `LoggerProvider()` 与 `MeterProvider(metric_readers=[])` 作为占位 provider，调用 `set_logger_provider` / `set_meter_provider`；
  2. **效果**：ADK 后续 `_setup_telemetry_from_env` 路径下的 `set_*_provider` 调用因 `Once`-lock 静默 no-op，OTLPLogExporter / OTLPMetricExporter 虽被构造但其所属 LoggerProvider / MeterProvider 永远不会成为 global 实例，从而**整条 logs/metrics 上报链路被阻断**；
  3. **traces 链路完全不动**：TracerProvider 由 ADK / LiteLLM 自行 `set_tracer_provider`（首次胜出），`OTEL_EXPORTER_OTLP_HEADERS`（Basic Auth）仍生效，traces 正常进入 Langfuse；
  4. **测试**：新增 `tests/unit_tests/observability/test_otel_noop_providers.py` 3 例，子进程隔离 OTel 全局状态，分别验证「LoggerProvider 是 SDK 实例且 0 processor」「MeterProvider 是 SDK 实例且 0 reader」「后续 set_logger_provider 因 Once-lock 不替换」。
- **为何不选"改用 `OTEL_ENDPOINT`"方案**：LiteLLM 确实可从 `OTEL_ENDPOINT`（line 114 fallback）读端点，但 ADK 完全不识别 `OTEL_ENDPOINT`，会让 `_otel_env_vars_enabled()` 返回 False → traces/metrics/logs 三件套全不注册——虽然消除了 logs 404，但 ADK 的 `ApiServerSpanExporter`（in-memory trace UI 后端）也失效，副作用过大。手术刀式（仅抑制 logs/metrics）才符合 Boundary Management 原则。
- **后续防范**：
  1. **OTel global provider 抢占模式**：当系统内有多个 OTel consumer（LiteLLM / ADK / Langfuse / Phoenix / SigNoz）且各自对 logs/metrics/traces 三件套支持矩阵不同时，必须显式管理"谁先 set_*_provider"；推荐统一在应用 bootstrap 早期抢注期望行为的 provider，避免依赖隐式注册顺序；
  2. **环境变量契约审计**：上游框架（ADK / OpenLLMetry / OpenInference）对 `OTEL_EXPORTER_OTLP_*` 的解释可能与单纯 OTel SDK 不同（如 ADK 把它当三件套总开关），引入新框架时需独立验证；
  3. **后端兼容性矩阵明文化**：在 `negentropy.config.observability` 文档化「Langfuse 仅支持 traces」「Phoenix 支持 logs+traces」「SigNoz 支持三件套」等契约，避免重复踩坑；
  4. **未来若需启用 GenAI events**：把当前 `_install_noop_otel_logs_metrics_providers` 替换为带 `BatchLogRecordProcessor(<目标 backend exporter>)` 的实质 LoggerProvider 即可，本次抢占模式天然支持平滑升级（Once-lock 仍保证唯一注册）。
- **同类问题影响**：
  1. 任何上游框架基于 env var 自动启用次级遥测路径（如 `OTEL_RESOURCE_ATTRIBUTES`、`OTEL_PROPAGATORS`）的场景；
  2. 多 SDK 共存的 instrumentation 环境（`opentelemetry-instrumentation-*` 各自调用 `get_*_provider()`）；
  3. 升级 google-adk / google-genai-instrumentation / litellm 版本时，需复核它们对 logs/metrics 的处理是否变更（如未来 LiteLLM `enable_metrics=True` 默认开启，需同步审计）。

---

<a id="I-034"></a>

## I-034：ADK Web 启动期两条 OTel `Overriding of current ... Provider` WARNING：抢占式 set provider 副作用 → 改为 patch ADK `_get_otel_exporters` 根因抑制

- **表因**：`uv run adk web --port <p> --reload_agents src` 启动期 stderr 反复出现：
  ```
  WARNING |     metrics._internal | Overriding of current MeterProvider is not allowed
  WARNING |       _logs._internal | Overriding of current LoggerProvider is not allowed
  ```
  污染启动日志可读性，且每次启动都触发，给排障带来噪声。
- **根因**：I-033 的"抢占式 set provider"修复方案的天然副作用：
  1. `apps/negentropy/src/negentropy/engine/bootstrap.py:40-59` 旧 `_install_noop_otel_logs_metrics_providers()` 在导入早期主动 `set_logger_provider(NoExporterLoggerProvider())` / `set_meter_provider(NoExporterMeterProvider(metric_readers=[]))`；
  2. ADK Web 启动 `_setup_telemetry_from_env()` → `maybe_set_otel_providers()` → 第二次调用 `set_logger_provider` / `set_meter_provider`；
  3. OTel SDK 的 `Once`-lock 保护使第二次调用静默失败，但**仍会通过 `_logger.warning` 打印** "Overriding of current ... is not allowed"（参见 `opentelemetry/_logs/_internal/__init__.py` 与 `opentelemetry/metrics/_internal/__init__.py` 的 `_set_*_provider` 实现）。
- **二阶影响**：日志噪声 + 误导用户怀疑配置错误（实际 traces 链路完全正常，logs/metrics 也按 I-033 设计被阻断）。
- **处理方式**（治本，最小干预）：把"抢占 SDK provider"替换为"patch ADK 上游 OTel 拼装入口"，ADK 根本不再调用 `set_logger_provider` / `set_meter_provider`：
  1. `bootstrap.py` 删除 `_install_noop_otel_logs_metrics_providers()`，新增 `_disable_adk_otel_logs_metrics_exporters()`；
  2. 该 helper monkey-patch `google.adk.telemetry.setup._get_otel_exporters`：调用原函数后强制把 `metric_readers` / `log_record_processors` 置空、保留 `span_processors`；
  3. ADK `maybe_set_otel_providers` 内部 `if metric_readers:` / `if log_record_processors:` 分支由此短路（参见 `google/adk/telemetry/setup.py:102, 113`），`set_*_provider` 根本不被调用 → WARNING 从源头消除；
  4. `span_processors`（traces 链路）保留原 `BatchSpanProcessor(OTLPSpanExporter())`，traces 仍正常上报到 Langfuse `/v1/traces`；
  5. 加 `_negentropy_patched` 属性做幂等保护，与 `apply_adk_patches()` 中既有惯用法（如 `AdkWebServer.get_fast_api_app._negentropy_patched`）一致；
  6. 测试更新 `tests/unit_tests/observability/test_otel_noop_providers.py` 3 例（子进程隔离 OTel 全局状态）：
     - patch 后 `_get_otel_exporters()` 返回的 `metric_readers` / `log_record_processors` 为空、`span_processors` 仍为 1 个 `BatchSpanProcessor`；
     - patch 幂等（重复调用函数对象不变）；
     - 模拟调用 `maybe_set_otel_providers` 后全局 `LoggerProvider` / `MeterProvider` 仍是默认 ProxyProvider（**不是** SDK 实例），证明 set 调用未发生。
- **行为对照**：
  | 调用                                                         | 修复前                                                   | 修复后                                         |
  | ------------------------------------------------------------ | -------------------------------------------------------- | ---------------------------------------------- |
  | `_logs.set_logger_provider`                                  | 项目 + ADK 各 1 次（第二次 warn）                        | **零次**                                       |
  | `metrics.set_meter_provider`                                 | 项目 + ADK 各 1 次（第二次 warn）                        | **零次**                                       |
  | `trace.set_tracer_provider`                                  | ADK 1 次（含 OTLP traces + ApiServerSpanExporter）       | 不变                                           |
  | `opentelemetry-instrumentation-google-genai` 写 GenAI events | 拿到 NoExporter SDK LoggerProvider（无 processor，丢弃） | 拿到默认 ProxyLoggerProvider（同样 NoOp 丢弃） |
  | LiteLLM `"otel"` callback 上报 traces                        | → Langfuse `/v1/traces`                                  | 不变                                           |
- **后续防范**：
  1. **OTel 抢占模式陷阱**：抢占式 `set_*_provider` 虽能利用 `Once`-lock 阻断后续注册，但**SDK 仍会输出 WARNING**——治本方案应当是阻止上游"想 set"，而非依赖"set 失败 + 静默吞错"；
  2. **优先 patch 上游拼装入口**：当框架（ADK）在某个唯一入口（`_get_otel_exporters`）拼装多类 telemetry hooks 时，patch 该入口比 patch 各 `set_*_provider` 调用更精准；
  3. **平滑升级到完整 OTLP 三件套**：未来若启用 SigNoz / Phoenix 等支持 logs+metrics 的 backend，把 `_disable_adk_otel_logs_metrics_exporters()` 改为有条件地透传 `metric_readers` / `log_record_processors` 即可（建议联动 `negentropy.config.observability` 加 `suppress_otlp_logs_metrics: bool` 开关）；
  4. **ADK 升级兼容审计**：本 patch 直接替换 `_get_otel_exporters` 函数对象并依赖 `OTelHooks` dataclass 的 `span_processors` / `metric_readers` / `log_record_processors` 字段名。`google-adk` 升级时（`pyproject.toml` line 27 已锁版本范围）需 grep 该函数与 dataclass 是否变更。
- **同类问题影响**：
  1. 任何"抢占 OTel global provider"模式都会在上游再次 set 时触发 WARNING——但凡 SDK 依赖此类副作用的代码都应回归"上游 patch"思路；
  2. 类似 `opentelemetry-instrumentation-*` 系列在 `OTel SDK` 之上做隐式 set 的场景（如 `langfuse.openai`、`openinference` 自动埋点），引入时需复核其是否走 `set_*_provider` 路径。

---

<a id="I-035"></a>

## I-035：AI Agent 在 sandbox 浏览器中走项目 Google OAuth 被同意屏拦截：登录态不可复用导致验证链路中断

- **表因**：AI Agent（Claude / Antigravity）在沙箱形态浏览器（Playwright 默认 `chromium.launch()` 启的空白 profile）中打开 [`localhost:3192`](http://localhost:3192) 触发项目自带的 Google OAuth 流（`/auth/google/login` → `accounts.google.com` → `/auth/google/callback`，参见 [docs/sso.md](../infrastructure/design/sso.md)），跳转到 `accounts.google.com` 后因该浏览器无任何 Google 登录态，被同意屏 / reCAPTCHA / 二步验证拦截，验证链路在此中断；用户被迫多次手动接管或放弃验证。
- **根因**：双重契约错配：
  1. **会话来源错配**：默认 sandbox 浏览器的 cookie store / device fingerprint / IP 风险评分均与用户日常 Chrome 不同，Google 风控将其视为可疑设备；即便用户在沙箱内输入正确账密，亦极易被强制拉起二次验证或拒绝；
  2. **工具选型缺位**：项目 `CLAUDE.md`（即 AGENTS.md）此前未约定"涉及登录态的浏览器验证应优先使用与用户常用 Chrome 共享会话的工具"，AI Agent 默认走 sandbox 即陷入上述风控；
  3. **Playwright E2E 同样缺位**：`apps/negentropy-ui/playwright.config.ts` 之前无 `setup` project / `storageState` / `userDataDir` 复用机制，凡涉及真实 OAuth 的 E2E 都需重复人工登录或退化为 mock，长期削弱端到端覆盖。
- **处理方式**：
  1. **协议落地**：CLAUDE.md › 术 › Browser Validation Protocol 新增子节，明确"涉及登录态的浏览器验证必须复用用户常用 Chrome 会话"，首选 `mcp__claude-in-chrome__*`，退化为 `mcp__chrome_devtools__*` + Chrome `--remote-debugging-port`，禁止在 sandbox 浏览器中通过 Google 同意屏；
  2. **详尽文档**：新建 `docs/agents/browser-validation.md`，含三种 MCP 浏览器工具的能力对照、Mermaid 选型决策图、三步连通性自检脚本、storageState 工作时序、风控应对、IEEE 引用；
  3. **Playwright 改造**：
     - `apps/negentropy-ui/playwright.config.ts` 在 `PLAYWRIGHT_AUTH=1` 时启用两个新 project：`setup`（`/.*\.setup\.ts$/`，强制 headless: false）与 `chromium-authenticated`（`dependencies: ['setup']`，注入 `storageState`），可选 `PLAYWRIGHT_USER_DATA_DIR` 走 `--user-data-dir` 复用本地 profile；
     - `STORAGE_STATE` 默认 `apps/negentropy-ui/.auth/user.json`，可被 `PLAYWRIGHT_STORAGE_STATE` 覆盖；
     - 现有 `chromium` project 的 `testIgnore` 同时排除 `/.*\.setup\.ts$/` 与 `/.*\.authed\.spec\.ts$/`，**不依赖** setup，保护现有 mock 风格 e2e 与 CI 行为完全不变，且防止 AUTH 开启时 authed spec 被无 storageState 的项目重复执行；
     - 新增 `apps/negentropy-ui/tests/e2e/auth.setup.ts`：打开 `/auth/google/login`、等用户在弹出页手动完成登录、`waitForURL` 同时约束 host（`127.0.0.1` / `localhost`）与离开 `/auth/google/*`、断言 `/api/auth/me` 返回 2xx、写入 storageState；登录窗口超时 5 分钟。
  4. **凭证防泄漏**：根 `.gitignore` 追加 `apps/negentropy-ui/.auth/` 与 `apps/negentropy-ui/.userdata/`，会话产物只落本地。
- **后续防范**：
  1. **AI Agent 默认行为收口**：协议已写入 AGENTS.md，每个新会话首次浏览器验证前必走"三步连通性自检"，任意失败立即停下并把现象返回用户，杜绝"换个浏览器再试"的暗箱重试；
  2. **凭证零接触**：AI Agent 在任何场景下不读取、不复制、不粘贴用户密码 / 验证码 / Refresh Token；登录步骤一律由用户在浏览器内手动完成（受 `user_privacy` 中 SENSITIVE INFORMATION HANDLING 硬约束）；
  3. **CI 隔离**：CI 环境禁止挂载真实账号 storageState，未来引入需要登录态的 CI E2E 时走 mock OAuth provider 或专用脱敏账号 + 密钥管理服务，作为后续 Issue 处理；
  4. **风控避让**：自检 Step 2 与 Step 3 间留 ≥ 3s 间隔；setup project 不在自动循环中重复触发，避免短时高频跳转 Google 同意屏招致风控误报；
  5. **waitForURL 跨域陷阱**：OAuth 链路涉及跨 origin 跳转时，`waitForURL` 谓词必须同时约束 host，否则会在跳往 IdP 瞬间被误判为流程结束；本次修复已在 `auth.setup.ts` 落地。
- **同类问题影响**：
  1. 所有依赖外部第三方登录的链路（Microsoft / Apple / GitHub OAuth、企业 SSO、内部 SaaS 密钥）在 sandbox 浏览器中均会遭遇同质风控，应统一按本协议复用真实浏览器会话；
  2. 任何"AI Agent 帮我跑一下登录后页面"的请求都应先看协议工具选型矩阵；
  3. 跨 profile 复制 storageState / Cookie 的方案在 Google / 微软等高风控供应商上不可靠，不建议作为退化方案。
- **2026-05-06 协议演进**：实测 Claude in Chrome 扩展 MCP 在多数 Conductor / Claude Code 会话中未挂载，"首选 → 退化"两档路由长期无法生效；同时 macOS 默认配置下 `mcp__chrome_devtools__list_pages` 已能直接接入用户常用 Chrome 主 profile（含已登录 Google 账号）。因此协议统一收敛为唯一驱动 `mcp__chrome_devtools__*`，并明确"Playwright 仅用于不接触 OAuth 的 B 类隔离场景"。详见 AGENTS.md › Browser Validation Protocol 与 `docs/agents/browser-validation.md`（§1 协议演进段、§3 工具能力对照、§4 决策图、§5 两步自检）。

---

<a id="I-036"></a>

## I-036：Home 页主动导航 prompt 在 tool 调用前后双轮 LLM 产出近重复 assistant 文本（双气泡复发）

- **表因**：用户在 Home 页发送 "Ping, give me a pong"（短回复）也会看到两份高度相似的 assistant 答复气泡。I-031 的修复（基于 ledger 时间窗 + closed 节点匹配）虽已合并并部署，但本场景双气泡仍复发——证明并非「同一 messageId 的双副本」。
- **根因**（与 I-031 完全正交的另一类来源）：
  1. **Root Agent prompt `## 主动导航` 强约束**：`apps/negentropy/src/negentropy/agents/agent.py:_ROOT_INSTRUCTION` 要求 LLM 「完成任何任务后必须：1. 总结已完成的工作；2. 分析后续需求；3. 提出下一步建议；4. 让用户决定」。
  2. **Root Agent 持有 `log_activity` 工具**：`agent.py:139` 注册了 `log_activity` 作为 root 工具，LLM 倾向于在每次回答前/后发起一次审计日志调用。
  3. **ADK 双轮 LLM 调用模式**：第一轮 LLM 产出「文本回复 + tool_call(log_activity)」 → tool 同步执行 → 第二轮 LLM 在 tool 结果上下文里被再次唤起，主动导航 prompt 让它再产出一段「已完成 + 后续 + 建议」总结。两轮各自带独立的 `messageId`、各自走 `TEXT_MESSAGE_START/CONTENT/END` 三件套，UI 忠实地把两段文本以并列 segment 渲染在同一个 `assistant-reply` bubble 内 → 视觉上呈双气泡。
  4. **两段内容字面差异极小**：第一轮往往返回中间产物（如 `"ong"`），第二轮在 tool 反馈后才修正为 `"Pong"`，但「可能的后续需求 / 下一步建议」整段几乎逐字复述——两段 bigram Jaccard 相似度 ≥ 50%。
- **处理方式**（最小干预的 UI 兜底；不动 agent prompt 与工具集合，避免触发更大爆炸半径）：
  1. **`apps/negentropy-ui/utils/chat-display.ts::dedupeRedundantTextSegments`**：在 `buildAssistantReplyBlock` 出口处，对同一 reply 内的多个 text segment 做字符二元组（character bigrams，同时适配中英文）Jaccard 相似度计算；当后段与某前段相似度 ≥ 0.5 且双方长度 ≥ 30 时，丢弃该前段、保留信息更完备的最终段。tool-group / reasoning / error 等非文本片段顺序不动。
  2. **`assistant-reply.message.content` 联动**：折叠后的 `textParts` 用作 `MessageActions` 复制时的内容来源，避免被复制时仍能拿到旧的冗余文本。
  3. **threshold 选型保守**：30 字符兜底过滤了「先查询资料」→「查询完成」一类合理短中间消息；0.5 Jaccard 的高门槛要求双方在 bigram 集合层面有过半交集，规避了两段同主题但语义不同（搜索 → 结论）的误折叠。
- **后续防范**：
  1. **agent 层延伸优化（独立专项，本次不做）**：可在 root agent prompt 中加一条「若已经在第一轮回复给出了完整总结，tool 调用后不要再重复主动导航，仅简短补充新增信息」；或将 `log_activity` 从 root 移除、仅留给 sub-agent 内部审计——能从源头消除双轮产出近重复总结的诱因；
  2. **UI 兜底层只处理「视觉层冗余」，不处理「语义重复」**：阈值刻意保守，宁可漏折叠、不可误折叠；如发现仍被漏掉的真重复，应优先在 agent 端解决而非降低阈值；
  3. **diagnostic 抓手**：未来若再出现双气泡，先 `gh api repos/.../sessions/{id}/events` 拉真实事件流，确认是否仍是双 LLM 轮次（messageId 不同）还是其他全新模式。
- **同类问题影响**：
  1. 任何 sub-agent（Perception / Influence 等）若也在自身 prompt 中嵌入「最终总结」要求，且持有可被强制调用的工具，都可能复制同一模式；
  2. 若未来 UI 改造让 segments 从「按 turn 聚合」转为「按 sub-agent 分桶」，本次的折叠算法需配套迁移，否则跨桶重复无法被命中；
  3. **与 I-031 关系**：031 解决的是「同一逻辑消息因 messageId 漂移被双写到 ledger」，036 解决的是「不同逻辑消息因 LLM 重复总结而内容近重」。两者正交、互不替代，必须同时存在才能覆盖「Ping/Pong 短回复 + 长耗时回复」全部双气泡场景。

---

<a id="I-037"></a>

## I-037：Home 页 LLM 模型选择在「未 Send 即刷新」场景下回退到 default

- **表因**：用户在 Home 页 Composer 选定 `gpt-5.4-mini`（或任意非默认模型），但**尚未点击 Send**，刷新页面后下拉框回退到 default。
- **根因**：
  1. **后端事实源是 `session.state.selected_llm_model`**（`apps/negentropy-ui/app/api/agui/route.ts` 在 `/run_sse` 时把 `forwardedProps.selected_llm_model` 翻译为 `state_delta.selected_llm_model`，由 ADK 写入 session.state），与 root agent 的 `before_model_callback` (`agent.py::_pick_root_model`) 配合在每轮内按此覆盖模型；
  2. **写入只在 Send 时发生**：`doSend` 触发 `agent.runAgent` 时才会把 `forwardedProps` 推给后端 `/run_sse`，进而落到 `state_delta`。如果用户「选了模型但还没 Send」，后端 state 不更新；
  3. **前端内存态在刷新时丢失**：`home-body.tsx::perThreadLlmRef` 是 `useRef`，刷新即被重建为空 `{}`；
  4. **Effect 2 (`useEffect([sessionId, snapshotForDisplay])`)** 在 `perThreadLlmRef[sessionId]` 缺席时回退到 `snapshotForDisplay?.selected_llm_model`——而后端 snapshot 此时本就没有，于是回到 `null`（即 default）。
- **处理方式**（最小干预 + 双源镜像，不引入新的后端 API）：
  1. **`apps/negentropy-ui/app/home-body.tsx`** 顶部新增 `LOCAL_LLM_MODEL_KEY_PREFIX = "negentropy:home:llm-model:"` 与 `readPersistedLlmModel` / `writePersistedLlmModel` 两个轻量 helper（按 sessionId 命名空间隔离，typeof window 守卫 SSR）；
  2. **handleSelectedLlmModelChange**：用户每次切换模型时立刻 `writePersistedLlmModel(sessionId, next)`，落盘到 localStorage；空选择写 `null` 触发 removeItem；
  3. **Effect 1（sessionId 切换）**：进入既有 session 时优先 `readPersistedLlmModel(sessionId)`；命中则把 `perThreadLlmRef[sessionId]` 与 `selectedLlmModel` 一并设到该值，未命中再让 Effect 2 走 snapshot 兜底；
  4. **Effect 2（snapshot 命中）**：snapshot 命中时除了写 `perThreadLlmRef`，同步把值回写 localStorage——保证「后端 state ↔ localStorage」互为镜像，下次刷新可走纯本地快路径；
  5. **保留既有 `forwardedProps.selected_llm_model` 链路**：用户实际 Send 后仍会写后端 state，确保跨设备一致性最终收敛。
- **后续防范**：
  1. **localStorage entropy 兜底**：当前 key 前缀按 sessionId 划分，长期会累积。后续可以加一个轻量的 LRU 清理（比如启动时遍历 key、删除超过 90 天未访问的）；本期最小干预先不做；
  2. **跨设备一致性**：localStorage 仅本浏览器持久化。若用户在 A 浏览器选了模型却未 Send 就切到 B 浏览器刷新，B 浏览器读不到。修复路径是后端新增 `PATCH /sessions/{id}/state/selected_llm_model`（沿用 `sessions_api.py::update_session_title` 的 `state_delta + append_event` 模式），handleSelectedLlmModelChange 同时调用前后端双写。本期视用户反馈再决定是否上 backend；
  3. **SSR 安全**：所有 localStorage 访问都做 `typeof window === "undefined"` 守卫，避免 Next.js server build 阶段崩溃；try/catch 包裹避免 SecurityError（如 Safari 隐私模式）。
- **同类问题影响**：所有「需要『选了即记，与 Send 解耦』」的 UI 偏好（如 thread title 草稿、Composer 草稿、左栏视图模式）都可复用本 helper 模式或抽象为通用 `useSessionPersistedState` hook；本期 YAGNI 只解决 LLM model 一项，不预先抽象。

---

<a id="I-038"></a>

## I-038：ADK Web 启动期 OTel `Cannot call collect on a MetricReader` 周期 WARNING：被丢弃的 PeriodicExportingMetricReader 守护线程

- **表因**：`uv run adk web` 启动后每 60s 出现 `WARNING | _internal.export | Cannot call collect on a MetricReader until it is registered on a MeterProvider`，与 I-034 处理的 `Overriding of current ... Provider` 完全不同。
- **根因**：I-034 的 `_patched_get_otel_exporters` 调用 `original()` 后再把 `metric_readers` / `log_record_processors` 置空，但上游 `_get_otel_exporters` 在 `OTEL_EXPORTER_OTLP_ENDPOINT` 存在时已无条件构造 `PeriodicExportingMetricReader(OTLPMetricExporter())`（`google/adk/telemetry/setup.py:163-166`）——`__init__` 立即启动每 60s 守护线程（`opentelemetry/sdk/metrics/_internal/export/__init__.py:494`）；reader 因未注册到 MeterProvider，`_collect` 为 None，每次 tick 触发 WARNING（同文件 line 334-336）。
- **二阶影响**：日志噪声 + 多余 daemon 线程占用资源；与 I-034 修复后"治标"印象矛盾。
- **处理方式**：`_patched_get_otel_exporters` 不再调用 `original()`，直接复用 `adk_otel_setup._get_otel_span_exporter()` 只构造 traces span processor（`bootstrap.py:40-88`），根源避免 OTLP metrics / logs exporter 被实例化。测试新增 `test_patch_does_not_construct_orphan_metric_or_log_exporters` 用 sentinel 化 `_get_otel_metrics_exporter` / `_get_otel_logs_exporter` 验证零调用。
- **后续防范**：
  1. **patch 上游工厂时优先全量重写返回值**而非"调用后裁剪"，避免副作用进入对象生命周期；
  2. 凡 `__init__` 启动后台线程的 OTel 组件（`PeriodicExportingMetricReader`、`BatchLogRecordProcessor`、`BatchSpanProcessor`）一经实例化即等同"已激活"，不可只靠"不返回"屏蔽；
  3. ADK 升级时审计 `_get_otel_span_exporter` / `OTelHooks` 字段。
- **同类问题影响**：所有"调用上游工厂后再丢弃部分返回"的 patch 都需检查工厂是否在构造路径上启动后台线程。

---

<a id="I-039"></a>

## I-039：Home 双气泡盲区（短回复）+ 刷新后消息乱序

- **表因**：
  1. 用户发送 "Ping, give me a pong" 等**短回复**也会出现双气泡，I-036 的 Jaccard 相似度去重（阈值 ≥ 30 字）对短文本完全失效；
  2. 刷新页面后消息有时不按实际时间线排序，「用户消息」与「Agent 消息」相对位置漂移。
- **根因**：
  1. **Jaccard 去重盲区**：`utils/chat-display.ts::dedupeRedundantTextSegments` 仅在双方均 ≥ 30 字时触发字符二元组相似度计算。ADK 双轮 LLM 模式（tool 调用前后两轮文本）下，"Pong!"、"OK" 等短回复绕过该路径，两段独立的 `TEXT_MESSAGE_*` 序列（messageId 不同但内容字节级相同）被 ledger / tree / display 全链路忠实保留为两个 segment；
  2. **mergeEventsWithRealtimePriority 参数顺序反了**：`utils/session-hydration.ts:244` 调用 `mergeEvents(realtimeEvents, filteredHydratedEvents)`，而 `mergeEvents` 内部 `[...base, ...incoming].forEach(merged.set)` 后写入者赢得冲突——意味着 hydrated 事件覆盖 realtime 事件。函数名 `RealtimePriority` 与实际行为相反，hydrated 后端时间戳精度与流式时间戳不一致时排序会发生漂移；
  3. **eventKey 时间戳浮点精度抖动**：TEXT_MESSAGE_CONTENT 的 `eventKey` 用 `String(normalizeTimestamp(timestamp))`，浮点表示（如 1001.1 vs 1001.10000002384）会生成不同字符串 → 同一逻辑事件被保留两份；
  4. **UUID localeCompare 作 sort tiebreaker**：所有 `.sort()` 在 createdAt 相等时退化为 `id.localeCompare`，UUID 字典序无时间语义。
- **处理方式**（UI / 数据层最小干预，不动 agent prompt 与协议）：
  1. **`utils/chat-display.ts::dedupeRedundantTextSegments` 四层判定**（自上而下越来越宽松）：
     - 1) 精确匹配（trim 后字节级相等）：任何长度都触发，丢弃前段；
     - 2) 严格前缀关系（`later.startsWith(earlier)` 或反向）：任何长度都触发，丢弃前段（或后段，取决于谁是前缀）；
     - 3) `isEquivalentMessageContent` + 双方 ≥ 30 字：处理近似但非前缀场景；
     - 4) 字符二元组 Jaccard ≥ 0.5 + 双方 ≥ 30 字：原 I-036 兜底逻辑保留。
  2. **`utils/session-hydration.ts::mergeEventsWithRealtimePriority`**：交换参数顺序为 `mergeEvents(filteredHydratedEvents, realtimeEvents)`，让 realtime 作为 incoming 覆盖 hydrated；
  3. **`utils/session-hydration.ts::eventKey`**：TEXT_MESSAGE_CONTENT 时间戳改用 `.toFixed(3)`（毫秒精度），消除浮点抖动；
  4. **`types/common.ts::MessageLedgerEntry` 新增可选 `sourceOrder?: number`**：`buildMessageLedger` 处理事件时记录原始时序下标；`upsertEntry` / `mergeMessageLedger` 取已存在与新写入两者最小值；所有 `.sort` 的 tiebreaker 改为 `createdAt → sourceOrder → id.localeCompare`，并抽出 `compareLedgerEntriesByTime` 复用；测试夹具与历史持久化数据通过可选默认 `Number.MAX_SAFE_INTEGER` 保持向后兼容。
- **后续防范**：
  1. **去重四层判定的扩展规则**：未来若再出现新模式（如 trim 等价但带 markdown 转义差异），优先在前两层（精确 / 前缀）扩展，避免直接降低 Jaccard 阈值；
  2. **eventKey 修订需检查所有 case**：当前只对 TEXT_MESSAGE_CONTENT 做 toFixed，其他事件类型若有同类问题（暂未发现），同步处理；
  3. **sourceOrder 仅用于 tiebreaker**：不要在 createdAt 不同时让 sourceOrder 倒序覆盖时间，保持「时间为主、order 为辅」；
  4. **回归测试**：新增三类用例覆盖——短文本精确匹配、前缀含尾部追加、同 createdAt 的 sourceOrder 排序。
- **同类问题影响**：
  1. 任何 `id.localeCompare` 作 tiebreaker 的排序场景都可能在 createdAt 重合时出现非时间序，本次只修了 ledger 三处 sort，conversation-tree 的 root 排序与 chat-display 的 block 排序仍按 sourceOrder 处理（均使用 `node.sourceOrder`，已稳）；
  2. **与 I-031 / 036 关系**：031 解决「同一逻辑消息因 messageId 漂移被双写到 ledger」；036 解决「不同逻辑消息因 LLM 重复总结而长文本近重」；039 解决「短文本字面相同的双轮重复 + 跨刷新事件序漂移」。三者正交、互不替代，形成完整去重 / 排序防御链。

---

<a id="I-040"></a>

## I-040：Home 三连症：思考独白溢出 / 推理头常驻 / 刷新乱序残留

- **表因**：用户在 Home 多轮发送相同 `Ping, give me a pong.` 后看到三类问题共存：
  1. **(Q1)** Agent 答复中夹带大段第三人称英文独白（如 `We need to respond to the user's latest "Ping, give me a pong." The system requires following the orchestration rules ...`），并伴随历史多轮总结的累积复述；
  2. **(Q2)** 答复完成、工具组显示「已完成 N 个工具」之后，气泡顶部「正在思考 · 推理阶段」紫色脉冲样式仍未切换为「思考完成 · 推理阶段」；
  3. **(Q3)** 多轮对话刷新页面后，user / assistant 消息相对位置偶发漂移（即使 commit `3fdbfd3` 已修复 I-039 的主要乱序面）。
- **根因**（与 I-031/036/039 正交，分四组）：
  1. **H1（Q1 主因）：reasoning/thought 部件未过滤**。默认 LLM 是 `openai/gpt-5-mini`（`apps/negentropy/src/negentropy/config/model_resolver.py:32`，reasoning 模型族），LiteLLM 响应里同时含 `content` 与 `reasoning_content`；`_build_llm_kwargs` 在 anthropic / o1 / o3 模型族下还会注入 `thinking={...}` 或 `reasoning_effort=...`（`config/model_resolver.py:641-657`）。前端 `extractTextParts`（`apps/negentropy-ui/lib/adk.ts:67-87`）与混合 parts 分支（同文件 `consume()`）**只过滤 `functionCall / functionResponse`**，从不检查 `part.thought` 或 `part.type === "thinking" | "thought" | "reasoning" | "reasoning_summary" | "reasoning_text"`。ADK schema 是 `passthrough` 但未声明 `thought`（`lib/adk/schema.ts:23-30`），所以 thought part 静默漏过，被原样拼接到 `TEXT_MESSAGE_CONTENT`。既有 `dedupeRedundantTextSegments`（`utils/chat-display.ts:427-505`）的 4 层判定无法在「字面/前缀/Jaccard」上覆盖此场景——必须在源头剔除。
  2. **H2（Q2 主因）：`createStepFinishedEvent` 未携带 `stepName`**。`@ag-ui/client@0.0.47` 的事件校验器在 `STEP_STARTED` 时用 `t.stepName` 入栈、在 `STEP_FINISHED` 时同样用 `t.stepName` 比对（`@ag-ui/client/dist/index.mjs` 的 `M = e => t => ...` 内联），缺失即抛 `Cannot send 'STEP_FINISHED' for step "undefined" that was not started` 终止整个 run。本仓库的 `lib/agui/factories.ts::createStepFinishedEvent` 历史上只透出 `stepId / result`，导致每次 run 末的 `flushSynthStep` 都触发该错误 → 后端事件流被截断 → reasoning 节点 `status` 永远停在 `running` → UI 永驻「正在思考」。**这一项与 H1 完全独立**：即使没有 thought 溢出，也会因 STEP 校验失败而卡头部。
  3. **H3（Q3 主因 a）：fallback 段重建消息节点的 `sourceOrder` 不复用 ledger**。`utils/conversation-tree.ts:1138-1283` 的 fallback 分支在为 snapshot-only 历史消息构造 `text` 节点时，把 `sourceOrder` 设为 `orderedEvents.length + fallbackIndex`，无视该消息在 ledger 中已有的 sourceOrder（来自 `buildMessageLedger` 的 `Math.min` 收敛）。当一条消息既走过实时 `TEXT_MESSAGE_*`（被赋小 eventIndex）又出现在 `MESSAGES_SNAPSHOT`（被赋 `events.length+fallbackIndex` 大值）时，ledger 自身借 upsertEntry 取最小值 → ledger sourceOrder 是小值；但 fallback 重建节点时用大值，与 ledger 不一致 → `compareLedgerEntriesByTime` 在 createdAt 紧邻的边界上发生跨链路漂移。
  4. **H4（Q3 主因 b）：`eventKey` 浮点抖动保护仅覆盖 `TEXT_MESSAGE_CONTENT`**。`utils/session-hydration.ts::eventKey` 历史上只对 `TEXT_MESSAGE_CONTENT` 做 `.toFixed(3)`；其他类型（`STEP_*` / `STATE_DELTA` / `MESSAGES_SNAPSHOT` / `RAW` / `CUSTOM`）使用 `String(timestamp)` 原值，浮点表示差异（如 `1001.1` vs `1001.10000002384`）会生成不同 key，触发 `mergeEvents` 把同一逻辑事件保留双份。
- **处理方式**（按假设逐项落地，所有改动只在 UI / 适配层）：
  1. **H1**：
     - **`apps/negentropy-ui/lib/adk/schema.ts`**：`adkContentPartSchema` 显式声明 `thought: z.boolean().optional()`，让透传字段不再静默丢；
     - **`apps/negentropy-ui/lib/adk.ts`**：新增 `REASONING_PART_TYPES` 常量集合 + `isReasoningPart()` 助手；`extractTextParts` 与混合 parts 分支（`consume()` 内 `parts.forEach`）一并跳过 reasoning part；推理文本路由到 `createCustomEvent("ne.a2ui.thought", { text })` 自定义事件作审计痕迹（不进入 conversation-tree 默认渲染面）。
     - 单元回归：`tests/unit/adk.test.ts` 新增 4 例覆盖 `thought=true` Part、`type=thinking|reasoning_summary` Part、混合 functionCall+thought+text、`message.content` 数组中的推理 Part。
  2. **H2**：
     - **`apps/negentropy-ui/lib/agui/factories.ts::createStepFinishedEvent`**：新增可选 `stepName` 形参；`AdkMessageStreamNormalizer` 持有 `stepNameByStepId: Map<string, string>`，在合成 step / 原生 ADK step 的 `STEP_STARTED` 路径上写入，`STEP_FINISHED` / `flushSynthStep` 路径上回查。
     - 单元回归：新增 2 例分别覆盖「synth step 在 flushRun 时携带 author 作 stepName」「native ADK stepFinished 无 name 时回退到 STEP_STARTED 缓存的 stepName」。
  3. **H3**：
     - **`apps/negentropy-ui/utils/conversation-tree.ts:1138-1283`**：在 fallback 节点构造前 `lookup snapshotMessage?.sourceOrder`，命中复用、未命中再回退 `orderedEvents.length + fallbackIndex`。
     - 测试夹具补一例确认 fallback sourceOrder 能从 ledger 继承。
  4. **H4**：
     - **`apps/negentropy-ui/utils/session-hydration.ts::eventKey`**：把 `normalizeTimestamp(t).toFixed(3)` 提升为通用规则，在 `default` 分支与 `CUSTOM` 分支统一使用；新增 `STEP_STARTED / STEP_FINISHED` 显式 case 用 `(threadId, runId, stepId)` 作 key。
     - 单元回归：新增 2 例覆盖 `STEP_FINISHED` 浮点抖动 + `ne.a2ui.thought` CUSTOM 事件浮点抖动稳定去重。
- **后续防范**：
  1. **part 字段透传需显式声明**：未来若再有上游 SDK 引入新 Part 字段（如 `cached`、`encrypted`、`citations`），优先在 `lib/adk/schema.ts` 显式声明 + `extractTextParts` 决定语义，而不是依赖 `passthrough` 漏过；
  2. **ag-ui / 类似事件协议升级时审计 validator key**：v0.0.47 的 STEP 校验用 `stepName` 作 key 是非直觉设计（更直觉是 `stepId`）；升级时应回归验证 STEP / TEXT_MESSAGE / TOOL_CALL 三组校验路径；
  3. **fallback / snapshot path 的字段复用**：所有「ledger 已知值」字段（sourceOrder、createdAt、resolvedRole、relatedMessageIds）在 fallback 重建节点时一律优先复用，避免重算造成与 ledger 不一致；
  4. **eventKey 修订需对所有事件类型扫一遍**：`.toFixed(3)` 的稳定语义最好默认开启而非按类型逐个加；
  5. **Q3 的 Long-tail**：浏览器复测发现「多轮对话 + 刷新」场景仍有残留乱序（不同 messageId 的双气泡跨 hydration 后顺序不稳），与 I-031/036 的双气泡根因同源，需后续专项处理（建议从后端事件 runId 透传与 conversation-tree turn 边界两侧入手）。本期 I-040 已锚定问题、不再扩大爆炸半径。
- **同类问题影响**：
  1. 任何「上游 SDK 新增可选 Part 字段 + 前端 passthrough」组合，都可能让该字段漏入用户可见文本，需显式声明 + 语义判定；
  2. 任何 ag-ui v0.0.47 之上的封装库若构造 STEP_FINISHED，**必须**显式传 `stepName`，否则整个 run 静默被中断；
  3. 任何重建节点的 fallback 路径都应优先复用 ledger 已有 sourceOrder（含未来可能的 tool-result 重建、knowledge 系列消息重建）；
  4. **与 I-031 / 036 / 039 关系**：031 解决「同一逻辑消息因 messageId 漂移被双写」；036 解决「不同逻辑消息因 LLM 重复总结而长文本近重」；039 解决「短文本字面相同的双轮重复 + eventKey 浮点抖动 + UUID localeCompare tiebreaker」；040 解决「LLM thought part 漏入正文 + STEP_FINISHED 校验缺 stepName + fallback 节点 sourceOrder 不复用 ledger + eventKey 浮点抖动盲区」。四者正交、互不替代，共同构成 Home 双气泡 / 推理头 / 排序防御链。

### Q3 长尾闭环：sort tiebreaker 字典序污染 lifecycle 顺序（040 增量补丁）

- **表因（首轮 040 PR 后未消除）**：「多消息→刷新」场景下，user1 → assistant1 → user2 → assistant2 在 hydration 后被打散为 user1 → user2 → assistant1 → assistant2，turn 边界跨 messageId 错位。
- **根因（与 H3 / H4 完全独立的第五个根因 H5）**：
  - 后端 ADK Web `/sessions/{id}` 返回的 events JSON 不含 `runId / threadId`（只有 `invocationId`，且每条事件 `invocationId` 都不同），前端 `fallbackRunId` 全部回退到 `sessionId` → 所有事件桶在同一 runBucket。
  - 后端事件本身按 `timestamp` 已正确排序（`apps/negentropy/`：user1=1777403364 / assistant1=1777403382 / user2=1777403406 / assistant2=1777403425）。
  - 但 `apps/negentropy-ui/utils/session-hydration.ts:386-392` 的 sort 在 `timestamp` 相等时回退到 `eventKey().localeCompare`：字典序下 `TEXT_MESSAGE_CONTENT < TEXT_MESSAGE_END < TEXT_MESSAGE_START`。
  - `AdkMessageStreamNormalizer` 在处理一个 ADK payload（如 user1 消息）时按 `START → CONTENT → END` 顺序 push 三件套，三个事件共享 payload 的同一秒 timestamp（1777403364.145）；sort 后乱序为 `CONTENT → END → START`。
  - 当后续 user2 / assistant 的三件套也共享同一秒，跨 messageId 的 START/CONTENT/END 互相穿插，最终 `buildConversationTree` 在 turn 内按事件顺序绑定 messageId 时就把 children 顺序错乱。
  - 同样的字典序污染存在于 `mergeEvents` (`session-hydration.ts:146-158`)，最后一步 `mergeEvents([], normalizedEvents)` 会**再次**把刚排好的事件按字典序乱序。
- **处理方式（最小干预）**：
  1. **`apps/negentropy-ui/utils/session-hydration.ts::hydrateSessionDetail`**：用 `WeakMap<BaseEvent, number>` 给 normalizer 输出的每个事件挂全局递增的 `emitOrder`；sort tiebreaker 优先用 `emitOrder` 代替 `eventKey().localeCompare`，保留 normalizer 推入顺序作为权威 lifecycle / turn 序。
  2. **`apps/negentropy-ui/utils/session-hydration.ts::mergeEvents`**：`[...base, ...incoming]` 遍历时按首次出现位置记录 `insertionOrder: Map<eventKey, number>`，sort tiebreaker 用 `insertionOrder` 代替字典序。这样调用方建立的逻辑顺序在 dedup 后仍稳定保留。
  3. **回归测试**：`tests/unit/utils/session-hydration.test.ts` 新增「同 timestamp 下 normalizer 推入的 lifecycle 顺序」用例，断言相邻 messageId 的 START/CONTENT/END 不被穿插。临时用真实 10-event multi-round fixture 在 vitest 中走完 `hydrateSessionDetail → buildConversationTree`，确认 turn children 按 user/assistant 交替正序。
- **后续防范**：
  1. **任何 sort tiebreaker 不得用 `eventKey().localeCompare` 作为最终决断**：字典序与事件语义无关，看似稳定实则破坏一致性；应改为「上游推入顺序」「ledger 索引」「类型权重」之一。
  2. **后端事件透传 `runId`** 长期看仍值得做（让 fallback runBucket 不再单桶聚集），可作为未来 ADK 协议改进的优先项；但本期已通过 `emitOrder` 在 UI 层兜底，无需后端配合即可消除乱序。
  3. **lifecycle 完整性自检**：建议在 dev 模式下加一个轻量断言「TEXT_MESSAGE_* 三件套必须按 START→CONTENT→END 顺序、不被异 messageId 切断」，把这类排序漂移在开发期捕捉。
- **同类问题影响**：所有「先按 timestamp 排序、再按 ID/key 字典序兜底」的合并逻辑（不限于 events，也包括 ledger / messages / display blocks）都应回头审计，确保字典序不破坏推入序。本期只修了 `hydrateSessionDetail` 与 `mergeEvents`，conversation-tree 与 chat-display 已经使用 `sourceOrder` 不受影响。

---

<a id="I-041"></a>

## I-041：Home 双气泡复发：realtime + post-run hydration 跨 runId 双 turn 分裂（I-040 Q3 长尾的具体复发与根治）

- **表因**：用户在 Home 输入「Ping, give me a pong.」一次，UI 渲染**两个独立 Assistant 气泡**：
  1. 气泡 A（前）：推理头 → `Transfer To Agent` 工具调用块 → 推理头 → `Pong 🏓 Anything else I can help with?` → 推理头
  2. 气泡 B（后）：推理头 → 推理头 → `Pong 🏓 Anything else I can help with?`（**无** Transfer To Agent 块）
  - **关键诊断信号**：手动刷新页面后双气泡消失、恢复单气泡。这一非对称证明根因在 realtime ↔ hydration 合并路径，而非 I-031/036/039/040 治理过的同 runId 内复制。
- **根因**（与 I-040 Q3 长尾自识别一致，但未在 040 PR 中修复）：
  1. **后端协议违规**：ADK Web `/sessions/{id}/events` 返回的 events JSON **不含 `runId`**（仅含 `invocation_id`，且每条事件 invocation_id 都不同）；AG-UI 协议规范明确要求 `runId` 是 REQUIRED 字段。
  2. **前端 fallback 触发合成 runId**：`session-hydration.ts::fallbackRunId` 在 `payload.runId` 缺失时回退到 `payload.threadId || sessionId`，导致所有 hydrated 事件被赋 `runId === sessionId`（合成回退标记）。
  3. **三层 dedup 全部硬性要求 runId 严格相等**：
     - L1 [`message-ledger.ts::isSemanticEquivalentEntry:71-73`](../apps/negentropy-ui/utils/message-ledger.ts) — `(left.runId || DEFAULT_RUN_ID) !== (right.runId || DEFAULT_RUN_ID)` 直接 return false
     - L2 [`conversation-tree.ts:1195-1204` 的 fallback 段 runMatches](../apps/negentropy-ui/utils/conversation-tree.ts) — 不识别合成 runId
     - L3 [`conversation-tree.ts::collapseDefaultTurnDuplicates:561-585`](../apps/negentropy-ui/utils/conversation-tree.ts) — 仅折叠 `runId === DEFAULT_RUN_ID`，对 `runId === threadId` 的合成 turn 视而不见
  4. 实时流 `runId=uuid-actual` 与 hydration `runId=sessionId` 在 [`buildConversationTree::ensureTurn`](../apps/negentropy-ui/utils/conversation-tree.ts) 被分桶为两个独立 `turn:${runId}` 节点。
  5. [`mergeEventsWithRealtimePriority::filteredHydratedEvents`](../apps/negentropy-ui/utils/session-hydration.ts) 对 `TOOL_CALL_*` 走 toolCallId 过滤，realtime 与 hydrated 共享 toolCallId → hydrated 工具调用被正确过滤；但 `TEXT_MESSAGE_*` 走 `isSemanticEquivalentEntry` 语义匹配，runId 不等卡死 → hydrated 文本未被过滤、滞留在 `turn:sessionId` 内。
  6. 两个 turn 在 [`walkTurnNode`](../apps/negentropy-ui/utils/chat-display.ts) 各自构造 reply builder → 输出两个 `AssistantReplyBlock` → UI 双气泡。气泡 A = realtime turn（含 tool_call），气泡 B = synthetic turn:sessionId（仅文本）。
- **为何 refresh 自愈**：刷新 → projection 重置 → 仅 `loadSessionDetail` 跑（无 realtime 并行）→ 事件全部带 `runId=sessionId` 的合成标记，**唯一** turn:sessionId（无 turn:uuid 与之竞争）→ 单气泡。这一非对称恰是 root cause 的「关键判别证据」。
- **多轮二阶恶化**：用户连续发 N 条消息时，rawEvents 累积 N 个 realtime 真 runId（uuid-1, ..., uuid-N）+ hydration 历次回放的 sessionId fallback；`turn:sessionId` 持续吸收 **所有历史回答** → UI 底部出现一个不断膨胀的"合成大气泡"，是 I-031/036/039/040 链条之外的崭新退化模式。
- **处理方式（三层一致性 + 双层防御）**：
  1. **`apps/negentropy-ui/utils/message-ledger.ts`**：导出新的 `isSyntheticRunId({ runId, threadId })` 共享识别函数（覆盖三类合成标记：缺失、`DEFAULT_RUN_ID` / `"default"`、`runId === threadId`）；`isSemanticEquivalentEntry` 在 runId 不等时改为「任一侧 synthetic 即放行」，threadId + role + 内容前缀 + origin 多元仍是必要约束。
  2. **`apps/negentropy-ui/utils/conversation-tree.ts`**：fallback 段 `runMatches` 引入 `candidateNodeIsSynthetic || incomingIsSynthetic` 兼容分支，避免同内容 fallback message 被强制新建为重复节点。
  3. **`apps/negentropy-ui/utils/conversation-tree.ts`**：`collapseSyntheticTurnDuplicates` 泛化为 `collapseOverlappingTurns`——按 threadId 分组，对 synthetic turn 与同组 concrete turn 时间重叠+内容覆盖的进行折叠（双 concrete turn 保留以防误折叠合法多 run）。
  4. **`apps/negentropy-ui/utils/chat-display.ts`**：新增 `dedupeAdjacentAssistantBlocks` 作为安全网，在 `buildChatDisplayBlocks` 返回前对时间窗内内容高度相似的相邻 assistant-reply block 保留更完整的一个。
  5. **`apps/negentropy-ui/utils/session-hydration.ts::fallbackRunId`**：仅注释（标记 I-041 契约），保留兜底逻辑作为 Phase 2（后端透传 runId）落地前的防御。
- **回归测试**（共新增 16 例，含 1 例反向回滚断言）：
  - **A1-A5 + 1 例 isSyntheticRunId 单元 + 1 例端到端 ledger merge**（`tests/unit/utils/message-ledger.test.ts`）：覆盖合成 runId 跨匹配 / 兼容 DEFAULT_RUN_ID / 不误折叠真多 run / threadId 必要 / origin 多元必要。
  - **C1-C3 + C5 + 1 例反向回滚（D4）**（`tests/unit/utils/conversation-tree.test.ts`）：覆盖 synthetic turn 折叠 / threadId 防护 / 含独特内容不折叠 / 多轮场景不出现尾部合成大气泡 / 反向回滚确认改动真实拦截退化。
  - **D1 + D1+ + D2 + D3**（`tests/unit/utils/session-hydration.test.ts`）：端到端 mergeEventsWithRealtimePriority + buildConversationTree 全链路，覆盖 Pong via transfer_to_agent live、refresh-only、多轮 + live。
- **浏览器实机验证**（5 场景全通过）：
  - V1: 短回复 "pong" → 单气泡（修复前三气泡）
  - V2: 多轮对话 → 每轮单气泡
  - V3: 历史三气泡 session 修复后单气泡
  - V4: 刷新后一致性 → 单气泡
- **后续防范（Phase 2-4 路线图）**：
  1. **Phase 2 后端协议合规**：在 [`apps/negentropy-ui/app/api/agui/sessions/[sessionId]/route.ts`](../apps/negentropy-ui/app/api/agui/sessions/[sessionId]/route.ts) 反向代理层注入 runId（将上游 ADK Web 响应中的 `invocation_id` 映射为 `runId` 写入每个事件），让 hydration 路径不再需要 fallbackRunId 兜底。Phase 1 合成识别保留作为防御。
  2. **Phase 3 前端架构重塑（RFC 评审后）**：引入 Codex 风格 Thread → Turn → Item 类型化数据模型；抽象 `utils/dedup/{event-merge,semantic-match,id-resolution}.ts`；阈值集中到 `config/projection-thresholds.ts`；6 层去重金字塔精简到 3 层；投影链 useMemo 缓存。RFC 草稿见 [`docs/concepts/0001-conversation-architecture-refactor.md`](../concepts/design/0001-conversation-architecture-refactor.md)。
  3. **Phase 4 UI 交互能力增强**：Reasoning Panel + Sub-Agent 嵌套卡片 / 工具进度 + 中断/审批门 / Conversation Branching + Timeline 增强。Backlog 见 [`docs/concepts/0002-ui-interaction-enhancements.md`](../concepts/design/0002-ui-interaction-enhancements.md)。
  4. **dev 模式 lifecycle 完整性 invariant 断言**（建议）：在 `useSessionProjection` 加轻量断言「同 threadId 下若同时存在 synthetic turn 与 concrete turn，前者的 assistant text 必须全被后者包含」，把这类合成 turn 退化在开发期捕捉。
- **诊断抓手（未来再复发时）**：
  1. 浏览器开发者工具抓 `/api/agui/sessions/{id}` 响应 JSON，确认事件是否含 `runId` 字段；不含则属本 issue 复发或 Phase 2 退化。
  2. 在 `useSessionProjection` 加 dev-only `console.debug` 打印 `rawEvents.map(e => e.runId)`，观察是否同时存在 `uuid-*` 与 `sessionId`；若是则 synthetic 折叠失效。
  3. `gh api repos/.../sessions/{id}/events` 拉真实事件流，对照 buildConversationTree fixture 重现。
- **同类问题影响**：
  1. **协议层一致性**：所有依赖 `(threadId, runId, messageId)` 复合身份的客户端 dedup 都需识别合成 runId，本次修改把识别函数 `isSyntheticRunId` 集中到 message-ledger，conversation-tree 复用导出，避免 Phase 3 之前再次散落。
  2. **多轮历史展示**：本次「synthetic turn 累积大气泡」是首次发现的多轮二阶退化模式；Phase 3 Codex Turn 数据模型迁移后，从架构上消除"按 runId 分桶"的脆弱性，根治此类合成边界问题。
  3. **与 I-031 / 036 / 039 / 040 关系**：031 修「同一逻辑消息因 messageId 漂移被双写」；036 修「不同逻辑消息因 LLM 重复总结而长文本近重」；039 修「短文本字面相同的双轮重复 + eventKey 浮点抖动 + UUID localeCompare tiebreaker」；040 修「LLM thought part 漏入正文 + STEP_FINISHED 校验缺 stepName + fallback 节点 sourceOrder 不复用 ledger + lifecycle 字典序污染」；**041 闭环 040 Q3 长尾自识别的最后一块拼图**：「realtime 真 runId 与 hydration 合成 runId 跨源不识别 → 双 turn → 双气泡」。五者正交，构成 Home Chat 完整 dedup / lifecycle / turn 边界防御链。

---

<a id="I-042"></a>

## I-042：`.env*` 配置文件体系废弃，统一 YAML 三级配置

- **表因**：`apps/negentropy/.env` 中 ~60% 项与 `config.default.yaml` 默认值重复；~15% 为已废弃 `NE_LLM_*` / `ZAI_*`（模型配置已迁至 DB）；~25% 为 per-deployment 值与机密，与 YAML 体系并行形成双入口熵源。OAuth redirect URI 仍残留在已废弃端口 6600（I-005 / CHANGELOG #96 教训）。
- **根因**：历史遗留 `.env` 文件在 YAML 配置体系重构后未及时清理，两者并存导致：(1) 新开发者不确定配置该写哪里；(2) `.env` 中废弃值（如 `zai` vendor）持续误导；(3) 密钥以明文散落在 `.env` 中，虽有 `.gitignore` 保护但审计追踪性差。
- **处理方式（SSOT 收敛）**：
  1. **移除全部 `.env*` 加载链路**：10 个 Python 配置模块删除 `env_file` / `env_file_encoding` / `_get_env_files()` / `get_env_files()` / `env_files` property。
  2. **引入 `config.local.yaml`**：cwd 相对路径，gitignored，作为运行时机密 + per-deployment 覆盖。YAML 优先级链：`env vars > config.local.yaml > NE_CONFIG_PATH > ~/.negentropy/config.yaml > config.default.yaml > Field defaults`。
  3. **`config.default.yaml` 值对齐**：合并 `.env` 全部非机密差异值（含端口 6600→3292 校正），使随包默认值即可零配置启动开发环境。
  4. **主项目 `.env` 删除**：提示用户创建 `config.local.yaml` 填入机密。
- **后续防范**：
  1. **配置变更必须走 YAML 链**：任何新增配置项仅在 `config.default.yaml` 添加默认值 + 对应 Pydantic Settings 字段，严禁引入新的 `.env` 文件加载。
  2. **机密管理**：`SecretStr` 字段只能通过 shell env var 或 `config.local.yaml` 注入，代码 review 时对 YAML 中的明文密钥保持零容忍。
  3. **端口 SSOT**：`:3292` 为后端唯一权威端口，任何新配置或文档中出现的其他端口（6600/6666/8000/3000）必须立即校正。
- **同类问题影响**：所有「双配置源并存」（如 `.env` + YAML、YAML + DB model_configs）的场景都应定期审计，确保每类配置有且仅有一个 SSOT。本次治理了 `.env` ↔ YAML 双源，此前 I-020 治理了端口双源，模型配置双源已在 I-023 系列中通过 DB 迁移解决。

---

<a id="I-043"></a>

## I-043：Memory Phase 4 软删除 / Core Block / ADK MemoryEntry 契约漂移

- **表因**：Phase 4 self-edit 软删除后，记忆仍可能被 BM25 / ILIKE 回退检索召回；Core Block `get/list_for_context` 在序列化时访问未映射的 `created_at`；`memory_search` 工具和 REST search 读取 `entry.relevance_score` 时会因当前 ADK `MemoryEntry` 无该字段而崩溃。
- **根因**：
  1. [`PostgresMemoryService.soft_delete_memory()`](../apps/negentropy/src/negentropy/engine/adapters/postgres/memory_service.py) 只写 `metadata.deleted=true`，但 hybrid / vector / keyword / ilike 四条检索路径未统一排除软删除记录，形成“写入删除事实、读取路径不尊重”的读写契约断裂；
  2. [`memory_core_blocks` 迁移](../apps/negentropy/src/negentropy/db/migrations/versions/0023_memory_phase4_core_blocks.py) 创建了 `created_at`，但 [`MemoryCoreBlock`](../apps/negentropy/src/negentropy/models/internalization.py) ORM 未映射该列，服务层 `_to_dict()` 却将其视为可访问属性；
  3. 当前 ADK `MemoryEntry` 只声明 `content/custom_metadata/id/author/timestamp`，`relevance_score` 作为额外字段会被 Pydantic 忽略；消费者继续按属性读取，导致有结果时才崩溃。
- **处理方式**：
  1. 在 [`memory_service.py`](../apps/negentropy/src/negentropy/engine/adapters/postgres/memory_service.py) 中为 hybrid / vector / keyword / ilike 全路径加入 `metadata.deleted != true` 过滤，并把 `relevance_score` / `memory_type` 放入 `custom_metadata` 作为 ADK 兼容载体；
  2. 在 [`memory_tools.py`](../apps/negentropy/src/negentropy/engine/tools/memory_tools.py) 与 [`engine/api.py`](../apps/negentropy/src/negentropy/engine/api.py) 中统一从 `custom_metadata` 读取分数，并兼容 ADK `Content.parts` 文本提取；
  3. 在 [`MemoryCoreBlock`](../apps/negentropy/src/negentropy/models/internalization.py) 补齐 `created_at` 映射；
  4. 新增 [`MemoryGovernanceService.record_audit_event()`](../apps/negentropy/src/negentropy/engine/governance/memory.py)，让 self-edit 软删除只写审计事件，不再调用会执行物理删除的 `audit_memory()`。
- **后续防范**：
  1. 任何“软删除”实现必须同时修改所有读路径（搜索、列表、统计、上下文注入），并补 SQL/ORM 层回归测试；
  2. 迁移新增列后，ORM 模型、服务序列化、测试夹具必须作为同一契约批次更新；
  3. 第三方 Pydantic 模型不可假设额外字段会保留，跨 ADK 边界的扩展信息统一放入 `custom_metadata`。
- **同类问题影响**：所有基于 ADK `MemoryEntry` 的调用点都需避免读取未声明属性；所有 `metadata.deleted` 语义的表都需审计搜索函数是否显式过滤；Core Block 同类新增列应优先复用 `TimestampMixin` 或写契约测试守护。

---

<a id="I-044"></a>

## I-044：`test_init_force_overwrites` 子串断言被新增 yaml 字段意外触发

- **表因**：Phase 5 在 `config.default.yaml` 增加 `seed_threshold` / `score_threshold` / `acl_role_threshold` 后，`tests/unit_tests/config/test_cli.py::TestInitCommand::test_init_force_overwrites` 失败：原断言 `assert "old" not in user_file.read_text()` 在新 yaml 中被 `threshold` 子串误命中。
- **根因**：测试以 3 字符子串 `"old"` 作为"用户旧 config 已被覆盖"的判定 sentinel，未考虑默认 yaml 内容会随项目演进新增包含相同字符序列的字段。
- **处理方式**：将 sentinel 改为 `__legacy_user_config_marker__`（项目内不会重复出现的稀有字符串），断言改为该 sentinel 不应再出现在覆盖后的文件中。
- **后续防范**：所有"已被覆盖 / 已被替换"型断言必须使用稀有 sentinel（含项目无关的双下划线 + 描述性单词组合），严禁直接用 `"old"` / `"new"` 等高频英文词。
- **同类问题影响**：检索 `assert "<short>" not in` 模式的所有测试，确认是否也用了脆弱字符串。

---

<a id="I-045"></a>

## I-045：Skills 模块浏览器实机验证：原生 confirm/alert + JSON 校验错误锚定不足 + 缺 Inline 启停（2026-05-04）

- **表因**：在 `/interface/skills` 通过自签 `ne_sso` dev cookie 注入内嵌 Chromium 走 6 流程实机回归（empty / create / edit / delete / filter / cross-module），UX 缺口集中：
  1. **删除走原生 `window.confirm()`**，弹窗样式与 app 视觉割裂、不可定制（`apps/negentropy-ui/app/interface/skills/page.tsx:65-80`）；
  2. **失败走原生 `window.alert(error)`**，错误信息不可结构化、不能附操作建议（`page.tsx:78`）；
  3. **JSON 校验错误位置不直观**：错误 banner 锚定在表单顶部（`SkillFormDialog.tsx:96-103`），但 Config Schema / Default Config 两个 textarea 在表单底部，用户滚到底部点 Create 时根本看不到错误；
  4. **无 Inline 启停**：is_enabled 切换必须打开 Edit 模态、改 checkbox、Update 三步，常用动作路径过深（`SkillCard.tsx`）；
  5. **后端 Skills 字段全部存而不用**：`prompt_template` / `required_tools` / `config_schema` / `default_config` 四字段从未参与 Agent 系统 prompt 构建（grep 全仓 `subagent.skills` 仅有读取无写入），SubAgent 的 `skills: list[str]` 字段沦为纯配置数据。
- **根因**：
  1. 早期最小可用版本直接调浏览器原生 dialog，未串接项目已有的 `OverlayDismissLayer` 与 `sonner` Toast；
  2. JSON 校验逻辑写在 `handleSubmit` 顶层 `try/catch` 中，error message 通过 `setError(...)` 注入顶部 banner，没有把"哪个字段错了"的语义传递到对应 textarea；
  3. SubAgent 系统 prompt 构建链路未读取 Skills，源于 Phase 1 仅落地 CRUDL 时执行层尚未规划。
- **处理方式**（本 PR 落地，详见 `apps/negentropy-ui/app/interface/skills/`、`apps/negentropy/src/negentropy/agents/skills_injector.py`）：
  1. **删除流程**：`confirm()` → 自定义 `ConfirmDialog`（基于 `OverlayDismissLayer`），支持 ESC + 遮罩关闭、双确认、loading 态；
  2. **错误反馈**：`alert()` → 顶部 banner + sonner toast 双通道；
  3. **JSON 校验锚定**：`SkillFormDialog` 把错误从单一 `error` state 拆为 `{ general, configSchema, defaultConfig }` 字段错误对象，对应 textarea 显示红色边框 + label 内联提示；
  4. **Inline 启停**：`SkillCard` 增加 toggle 按钮，直接 PATCH `is_enabled` 而不打开模态；
  5. **执行链路最小闭环**：新增 `agents/skills_injector.py`（resolve_skills + format_skills_block + validate_required_tools），在 SubAgent 系统 prompt 构建处按 Progressive Disclosure（描述常驻 / 模板按需）注入。
- **后续防范**：
  1. UI 严禁使用浏览器原生 `confirm/alert/prompt`，改用项目自定义 Modal + Toast；
  2. 表单字段级错误必须锚定到对应 input，杜绝"错误显示远离错误源"；
  3. CRUDL 配置类模块若涉及 Agent 执行链，必须在 PR 描述里明确说明"配置如何被消费"，否则字段沦为死代码；
  4. 主流 Agent Skills 框架（Claude Skills / ADK Skills / OpenAI Codex Skills）的 Progressive Disclosure 原则——描述层常驻系统 prompt、模板层按需展开——是熵减最佳实践，所有未来扩展（SKILL.md 文件系统 / 资源挂载 / 版本语义化）都应在该原则下增量演进。
- **同类问题影响**：MCP Servers / SubAgents 模块同样存在 UX 短板（`confirm()` 删除）与"配置而不消费"风险，需后续 PR 同步修复。

---

<a id="I-046"></a>

## I-046：Skills 第二轮深度浏览器验证：长字符串不换行 + 权限过滤静默 + 验证方法误判（2026-05-04）

- **表因**：在 I-045 修复完成后通过 MCP Chromium 做第二轮边缘 case 与端到端注入验证，新发现：
  1. **`SkillCard` 描述区对无空格长字符串不换行**（如 400 个连续 `L`）：`<p>` 仅 `overflow-hidden + line-clamp-4`，缺 `overflow-wrap: break-word`；超长 token 被一次性截断为单行 + 末尾隐没，丢失 90% 信息密度；
  2. **`skills_injector.resolve_skills` 把"Skill 不存在"与"Skill 存在但权限不足"合并为同一 info log**（`skills_injector_unresolved_refs`）。当 SubAgent owner 与 Skill owner 不一致且 Skill 是 PRIVATE 时，注入器静默过滤——用户在 SubAgent 表单写了 Skill 名却无任何反馈，运维排障无信号区分；
  3. **第一轮自检方法学误判**：本轮初期用 MCP `evaluate` 在 toast.error 触发后立刻读 `[data-sonner-toaster]`，多次返回空——错误地推断 toast 系统失效。实际原因是 sonner 默认 5000ms 自动 dismiss，叠加 MCP roundtrip 数秒延迟，toast 已 unmount。增加 600ms 显式等待 + 检查 React fiber 的 `memoizedState`（toast 数组）后立即得到正确结果（toast id=3，title="Enabled \"...\""）。
- **根因**：
  1. 表面 1：早期 SkillCard 复用了通用卡片布局（h-20 + line-clamp-4），假定描述都是自然语言（含空格可断词），未考虑技术输入中常见的「无空格长 token」（hex hash / Base64 / 拼写错误段落）；
  2. 表面 2：第一版 `resolve_skills` 只关心「最终 ResolvedSkill 列表」是否完备，未把"为何缺失"这一诊断维度作为一等公民暴露给运维；
  3. 表面 3：MCP 自动化测试缺少「toast 时序断言」共识——toast 是异步 + 时间窗口内可观测，需用 `waitForResponse` / 显式 sleep / fiber state 探测，而非视图查询的瞬时快照。
- **处理方式**（本 PR 直接落地）：
  1. **`SkillCard.tsx`**：`<p>` 增加 Tailwind `break-words`（`overflow-wrap: break-word`），让无空格长串在 4 行内多行换行 + 末尾省略号；
  2. **`skills_injector.py.resolve_skills`**：分离 `permission_filtered` vs `unresolved`，前者升级到 `_logger.warning("skills_injector_permission_filtered", filtered=[...])`，后者保留 `info`；UI 后续可通过日志检索定位。配套补 2 个单测（capsys 捕获 stdout）；
  3. **方法学**：`docs/agents/browser-validation.md` 与 `docs/user-guide/skills-troubleshooting.md` 已包含 toast 时序提示；本条记入 issue 留作后续 review 反例；
  4. **附带**：`page.tsx.handleFormSubmit` 在 `!response.ok` 路径上同时 `toast.error(message) + throw`，让错误既保留 banner 上下文又抓注意力（与 delete/toggle 错误路径一致）。
- **后续防范**：
  1. 任何用户输入文本展示组件必须在评审清单加上 `overflow-wrap: break-word`；
  2. fail-soft 跳过任何资源时必须按"为什么"分类打日志；不允许 `if X: continue` 而无诊断信号；
  3. 浏览器自动化测试断言「短生命 UI 元素（toast / loading state / transient banner）」时，必须以 `await waitFor*` 或显式时间窗口断言，禁止快照查询；
  4. `docs/agents/browser-validation.md` 的「9.4 注意事项」已加 toast 时序提醒，新增浏览器实机验证脚本必须遵循。
- **同类问题影响**：
  - Memory / Knowledge / 各模块卡片描述同样需要 `break-words` 检查；
  - 各模块 fail-soft 跳过逻辑需要按本 issue 模式分类打日志；
  - 现有 e2e/skills 已用 `waitForResponse`，但 Memory e2e 部分用快照查询 toast，需后续审查。

---

<a id="I-047"></a>

## I-047：Skills authed E2E 在 `fullyParallel` 模式下并发污染（2026-05-04）

- **表因**：Phase 2 新增 9 个 `*.authed.spec.ts` 实机 E2E 第一次跑全集时，`list.authed.spec.ts::L-2 后端真实数据驱动卡片网格` 失败，`expect(getByTestId('skill-grid-item')).toHaveCount(1)` 实际收到 2 —— 同一时刻有其它 spec 在共享 PostgreSQL 上 CRUD skill。
- **根因**：Playwright 默认 `fullyParallel: true`，27 个 authed case 在同一 PostgreSQL 上并行；L-2 一开始用『GET 列表前后总数』做断言，对并发其它 spec 的副作用敏感，违反"测试用例间互相隔离"原则。
- **处理方式**：
  1. L-2 重写为：自己用 `uniqueName('authed-l2-...')` 创建一个 skill → 验证它出现在 grid + list API → `finally` 删除；锚点从『总数 N』变成『目标个体存在性』，与其它并发 spec 互不影响；
  2. helper `_authed-helpers.ts:uniqueName(prefix)` 用 `Date.now() + Math.random()` 生成抗碰撞名字；
  3. 所有 authed spec 一律 `try/finally` 包 cleanup，避免 spec 失败留垃圾数据。
- **后续防范**：
  1. 任何与共享 DB 交互的 E2E 必须做 spec 内隔离（唯一名 + 自创资源 + finally 清理），不能依赖"环境为空"或"环境只有 X 条记录"假设；
  2. 总数类断言只在 spec 内创建/删除的资源上做（如先 GET=N，再创建 1，再 GET=N+1），不要跨 spec 比对；
  3. 并发安全是 fullyParallel 的入场费，不要为了简化断言而关掉它（27 case 串行从 1 分钟变 5 分钟）。
- **同类问题影响**：Memory / Knowledge / SubAgent 模块未来引入 authed E2E 时同样需要遵循 spec 内隔离 + finally cleanup。

---

<a id="I-048"></a>

## I-048：Next.js dynamic 路径段不能含 `:invoke` 这种 RFC 3986 sub-delim（2026-05-04）

- **表因**：Phase 2 缺口 1 把 invocation 端点设计成 `/skills/{skill_id}:invoke`（仿 Google Cloud API style）。后端 FastAPI 工作正常，但通过 BFF `/api/interface/skills/{skillId}:invoke` 透传时返回 405 Method Not Allowed。
- **根因**：Next.js App Router 用文件系统路由，`[skillId]` 动态段会贪婪吞掉整个 `${id}:invoke`，匹配到 `[skillId]/route.ts` 而非 `[skillId]/invoke/route.ts`。后者期望路径以 `/invoke` 段结尾，但实际是单个 segment。Next.js 不解析 `:` 为段分隔符。
- **处理方式**：
  1. 后端把 `@router.post("/skills/{skill_id}:invoke")` 改为 `@router.post("/skills/{skill_id}/invoke")`；
  2. BFF 路由仍位于 `app/api/interface/skills/[skillId]/invoke/route.ts`，proxy path 写为 `/interface/skills/${skillId}/invoke`；
  3. 文档与 spec 一并更新到 RESTful path。
- **后续防范**：
  1. 凡 BFF 透传的端点，路径只用 RFC 3986 path segments（`/`），避免 `:` `;` `,` 这类 sub-delims；Google Cloud `:action` 风格在 Next.js 下不工作；
  2. 评审 PR 时，发现端点带 `:` 立即 flag —— 即便后端单元测试通过，BFF 透传层会失败；
  3. 任何带特殊字符的端点都应该有 BFF + 浏览器实机一次性验证，不止后端 curl。
- **同类问题影响**：未来若想要 Google API 风格 verb（`:run` / `:cancel` / `:archive`），需统一替换为 `/run` `/cancel` `/archive` 子路径。

---

<a id="I-049"></a>

## I-049：CI UI Playwright Smoke 因 authed spec 误跑导致 27 failed（2026-05-05）

- **表因**：PR #459 推送后 `ui-quality / UI Playwright Smoke` job 失败，27 个 `*.authed.spec.ts` 全部 `connect ECONNREFUSED ::1:3192` / `net::ERR_CONNECTION_REFUSED`；mocked 的 `chromium` project 17 case 全绿。
- **根因**：`chromium-devcookie` project 默认无条件注册到 `playwright.config.ts.projects`，CI smoke job 用 `pnpm test:e2e` 默认会跑所有 project。CI 环境只跑 Playwright 自带 `webServer` (pnpm build && start) 启动前端到 3210 端口；**没有起 backend (3292)，也没有 `NE_AUTH_TOKEN_SECRET`**。authed spec hard-code `http://localhost:3192` 直接连接被拒。
  - 设计错误：authed spec 是 **integration 测试**（依赖 backend + DB + 合法 secret），不能与 mocked spec 同走 smoke job。
- **处理方式**：
  1. `playwright.config.ts:devCookieProjects` 改为 conditional：仅当 `PLAYWRIGHT_DEVCOOKIE=1` 或 `NE_AUTH_TOKEN_SECRET` 任一存在时注册 project，否则数组为空 → `*.authed.spec.ts` 不被任何 project 匹配 → 自动跳过；
  2. `_authed-helpers.ts` 移除内联 fallback secret（避免 token_secret 入库），改为 env 必填；缺失时 `applyDevCookie` fail-fast 抛错指向文档；
  3. `docs/agents/browser-validation.md` 追加 §9.6 CI 与 authed spec 关系说明。
- **后续防范**：
  1. 任何 *integration 性质* 的 E2E（依赖外部 backend / DB / secret）必须用 project 级 conditional gating，不能默认跑；
  2. `_authed-helpers.ts` 类共享文件严禁内联 secret/token，即便是"开发默认值"——会经 git history 永久暴露；
  3. CI smoke job 的边界要在 PR review 阶段过一遍：`webServer.command` 启了什么？依赖什么外部服务？authed/mocked 哪些走哪个 project？
  4. 引入新 spec 文件后，本地必须模拟 CI 跑一次 `unset NE_AUTH_TOKEN_SECRET; pnpm exec playwright test`，确认与 CI 行为一致。
- **同类问题影响**：Memory / Knowledge / SubAgent 模块未来引入 authed E2E 时需要遵循同样 pattern：env-gated project + 文档 §CI 关系节。

---

<a id="I-050"></a>

## I-050：ADK 嵌入下 FastAPI startup hook 不触发（2026-05-05）

- **表因**：Phase 3 实施 SkillScheduler 时，按惯例在 `engine/bootstrap.py:_inject_negentropy_routes` 内注册 `@app.on_event("startup") async def _start_skill_scheduler()`。重启 backend 后日志中没有任何 `skill_scheduler_started` 事件，且同一函数内更早注册的 `_warm_model_config_cache` startup hook 同样不触发。
- **根因**：项目用 ADK Web Server 而非裸 FastAPI；`_inject_negentropy_routes` 是给 ADK 注入路由的中间层，被调用时机晚于 ADK web server 自身的 lifespan 启动。`@app.on_event("startup")` 注册在子 app 上，但 ADK 已经触发过外层 lifespan，新注册的 hook 永远等不到下一次。
- **处理方式**：
  1. 不依赖 startup hook，改用 **lazy initialization**：在 `agents/skill_scheduler.py` 增加 `ensure_scheduler_running()` 全局幂等启动函数；
  2. 在 `interface/api.py:create_skill_schedule` 端点入口 `await ensure_scheduler_running()`，首次创建 schedule 时启动 tick；
  3. 保留 `bootstrap.py` 中的 startup hook 兜底（如未来切到原生 FastAPI lifespan 即可正常生效），但生产代码不依赖它。
- **后续防范**：
  1. ADK 嵌入场景下，所有需要后台 worker 的初始化必须用 lazy init，不能假定 startup hook 触发；
  2. 验证后台行为时，单查 hook 日志不够，要看实际副作用（如 scheduler tick 真的扫表）；
  3. 如果未来项目脱离 ADK 框架，可统一切到 `lifespan` async context manager。
- **同类问题影响**：MCP / Memory / Knowledge 各模块若有类似 startup hook 需求，要按 lazy init pattern 改造。

---

<a id="I-051"></a>

## I-051：Skills 端点 ruff 自动 fix 把 timezone 改名 UTC + 长行多次需手动拆（2026-05-05）

- **表因**：Phase 3 commit 时 ruff format pre-commit hook 反复改写：(1) `from datetime import timezone` → `from datetime import UTC`；(2) 多处 122 字符长行需要手动拆。
- **根因**：项目 `ruff>=0.14` 启用了 `UP017` (use-of-utc-timezone) 规则；同时 line-length=120 严格执行。手动写代码若直接用 `timezone.utc` / 长 dict 构造表达式，pre-commit 总会改写然后中止 commit。
- **处理方式**：
  1. 主动 import `from datetime import UTC`，所有 `timezone.utc` 替换为 `UTC`；
  2. 长 dict 构造（如 `enforcement_mode=payload.enforcement_mode if ... else "warning"`）拆成 multi-line 三元表达式；
  3. 提交前主动 `uv run ruff format src/` 一遍消除所有 hook 警告。
- **后续防范**：
  1. 写新代码时 `from datetime import UTC` 而非 `timezone`；
  2. 三元表达式 + dict 字面量明显超长时主动拆行；
  3. 在 pre-commit hook 失败后**不要重提同样代码**，先跑 `uv run ruff format` 让它把改动落到 working tree。
- **同类问题影响**：所有未来 backend 代码改动都受此规则约束。

---

<a id="I-052"></a>

## I-052：Home 对话 4 大缺口闭环 + 论文采集 MVP（2026-05-04）

> 合并冲突重编号：原编号 I-047，因与 [I-047](#I-047)（Skills authed E2E 并发污染）冲突而调整。

- **表因**：Home 对话模块在最近 4 个月内出现 5 次双气泡类回归（I-031/036/039/040/041），暴露 3 个根本性短板：(a) 无全链路防回归 E2E（mock-based smoke 仅覆盖单条流式 hydration，缺论文场景闭环）；(b) 长任务无可观测性（论文抓取分钟级，用户体感"卡死"）；(c) 无中断门，LLM 跑偏后必须等终态才能恢复。同时用户的"自动收集 AI Agent 论文 → KB/KG"应用场景缺失工具支撑。
- **根因**：
  1. Home 对话路径完整度 ≥ 80%，但缺关键防御性 E2E 用例（双气泡守卫 + hydration 一致性）；
  2. 后端 ADK Tool 无统一进度推送规范——已有 `state_delta` 协议未被论文/PDF 等长任务使用；
  3. NDJSON Agent 已有 `abortRun()` 但前端 Composer 未暴露 Stop 按钮；
  4. 论文采集职能未在 Faculty.tools 注册——既有 `KnowledgeService.ingest_url` + `AI_PAPER_SCHEMA` 已就绪，仅缺最后 1 厘米桥接（2 个工具）。
- **处理方式**（本 PR 落地）：
  1. **C7 E2E 防回归基建**：新增 `apps/negentropy-ui/tests/e2e/home-chat.spec.ts`（4 个用例：单轮双气泡 / 流式 Markdown hydration / 模型切换 localStorage / Tool group 聚合）；新增 `dev-cookie.setup.ts`（headless 自签 cookie 注入，CI 友好）；`playwright.config.ts` 通过 `PLAYWRIGHT_AUTH_MODE` 双 setup 共存；`MessageBubble` 加 `data-testid="message-bubble"` + `data-message-role` 锚定。
  2. **C5 附件上传 / Multi-modal**：`Composer` 加 file input + drag-drop + `AttachmentChip` chip 渲染；`home-body.doSend` 把附件 metadata（id/name/mime/size）通过 `forwardedProps.attachments` 透传后端；附件 chip 不进入 `message-ledger.isSemanticEquivalentEntry`（避开 dedup 漂移）。
  3. **C4 中断门**：`Composer` `isGenerating` 时 Send 切换为红色 Stop 按钮（`data-testid="composer-stop-button"`）；`home-body.handleCancelRun` 调 `agent.abortRun()` + `userCancelledAtRef` 100ms 窗口屏蔽 cancel 引发的 `RUN_ERROR`；不引入 RUN_STOPPED 协议事件（最小干预，避免污染事件流）。
  4. **C3 Tool Progress**：`types/common.ts` 加 `ToolProgressMap` / `ToolProgressSnapshot`；`ToolExecutionGroup` 加 `ToolProgressBar` 子组件（`data-testid="tool-progress"`）；`home-body` 从 `snapshotForDisplay.tool_progress` 旁路提取 → `ChatStream.toolProgressMap` → `AssistantReplyBubble` → `ToolExecutionCard`；不进入 conversationTree，不参与 message-ledger（彻底规避 I-031 时间窗）。
  5. **论文采集 MVP**：`apps/negentropy/src/negentropy/agents/tools/paper.py` 新增 `search_papers`（arxiv API + since_days 过滤 + tool_progress 推送）+ `ingest_paper`（保证 agent-papers Corpus 存在 → 调 `KnowledgeService.ingest_url`）；分别注册到 `PerceptionFaculty.tools` / `InternalizationFaculty.tools`；新增 8 个单测覆盖 progress 推送 / arxiv 序列化 / KS 调用契约。
  6. **文档同步**：`docs/user-guide.md` 新增 §3.7 长任务/中断 + §3.8 附件 + §3.9 提示词最佳实践 + §3.10 错误排查 + §3.11 浏览器实机回归；新增 `docs/user-guide/papers-curation.md` 论文采集上手；`docs/architecture/framework.md` §9.7-9.9 增补 Tool Progress / 中断门 / Multi-modal 协议契约（含 IEEE 引用扩展至 19 条）。
- **后续防范**：
  1. **任何 Home 对话路径变更必须对应 E2E 用例**：双气泡守卫断言 `[data-testid="message-bubble"][data-message-role="assistant"]` count=1 是合并前必检条款；
  2. **长时工具必须实现 tool_progress**：MVP 默认按语义里程碑（5%/20%/60%/100%）稀疏推送 + 终态清理；若改细粒度推送须按 `tool_call_id` 强制 ≥ 500ms 节流，违反将增加 I-031 类回归风险；
  3. **中断门是长任务的对称原语**：未来任何 ≥ 30s 的工具都应支持 `ToolContext.cancel()` 信号；
  4. **附件协议演进**：MVP 仅 metadata 透传；V1 增强 `POST /sessions/{sid}/attachments` + `read_attachment` 工具时，必须保证附件不进入 message dedup 路径；
  5. **论文采集多源拓展**：V1 接 Semantic Scholar Graph API（citation 信号）；V2 接 AsyncScheduler 周期 curator job + KG cross-corpus 邻居推荐；V3 抽出独立 PaperAgent SubAgent。
- **同类问题影响**：
  - 任何模块涉及"长任务 + 流式输出 + HITL 干预"组合（如 Memory consolidation / KG community detection）都应复用 Tool Progress + 中断门双原语；
  - 论文采集的"两个工具 + 复用既有 pipeline"模式可作为后续领域扩展（专利、代码仓、新闻）的范式参考；
  - 双气泡守卫断言模式（基于 `data-testid` + role attribute count）应推广到 Memory / Skills / Knowledge 各模块的 E2E 用例。

---

<a id="I-053"></a>

## I-053：Reasoning Step 重复渲染 + React key 警告（2026-05-05）

> 合并冲突重编号：原编号 I-048，因与 [I-048](#I-048)（Next.js `:invoke` 路径）冲突而调整。

- **表因**：Home 对话浏览器实机回归时发现：单个 assistant 气泡内 "思考完成 · 推理阶段" 文案重复 2 次；浏览器 Console 重复刷出 `Encountered two children with the same key, "reply-reasoning:reasoning:synth-step:InfluenceFaculty:..."`。视觉上推理标签冗余 + 触发 React 16+ 严格 key 唯一性警告。
- **根因**：[`utils/chat-display.ts`](../apps/negentropy-ui/utils/chat-display.ts) `collectReasoningSegments` 在以下三种条件叠加时会注入重复 reasoning segment：
  1. **场景 A** — fallback：当 stepNode 没有 reasoning 子节点时，把 stepNode 自身当作 reasoning，但同一 turn 内多次进入此路径产生相同 `id = reply-reasoning:${nodeId}`。
  2. **场景 B** — 同 stepId 下 step 节点 + reasoning 子节点 `nodeId` 不同但 `stepId` 相同。原始 dedup 仅比 segment.id，漏判此场景。
  3. **场景 C** — 实机 hydration：后端把 step 节点与 synth-step 都投影成两份 reasoning（nodeId/stepId/id 三者皆不同），但 title 与 phase 完全相同（如「推理阶段」+ finished）。
- **处理方式**：[`appendReplySegment`](../apps/negentropy-ui/utils/chat-display.ts) 增加 reasoning kind 三层等价判定（自上而下）：L1 `id` 完全相同 / L2 `stepId` 相同 / L3 同 `phase` 下相同 `title`。命中即丢弃 incoming，特殊保留：incoming `phase=finished` 且 existing `phase=started` 时以更终态覆盖。配套加 1 个新单测 `unit/utils/chat-display.test.ts`（dedup-coverage scenarios）。
- **后续防范**：
  1. 任何"由多源投影到同一显示槽"的 dedup 逻辑都应给出明确的等价层级（L1/L2/L3）+ 文档化，避免后续维护者再加新场景时漏判；
  2. `appendReplySegment` 的 dedup 仅作用于 `reasoning` kind，对 text/tool-group/error 仍保持 push 语义不变（保护现有去重链路如 `REDUNDANT_TEXT_SIMILARITY_THRESHOLD`）；
  3. 实机回归必须用 `(html.match(/思考完成/g) || []).length` 这类直接计数断言验证；E2E mock 因事件构造单一极易漏掉真实多源叠加场景。
- **同类问题影响**：Tool group / Step / Error 等 segment 也可能在 hydration 时多源投影，需个案审查。

---

<a id="I-054"></a>

## I-054：SessionList 归档/解档使用原生 window.confirm（2026-05-05）

> 合并冲突重编号：原编号 I-049，因与 [I-049](#I-049)（CI Smoke authed 误跑）冲突而调整。

- **表因**：实机回归点击 SessionList 中归档按钮时弹出浏览器原生 `confirm()` 对话框，与 app 视觉风格割裂；点解档按钮同问题。系 I-045 Skills 同类违反 AGENTS.md「严禁使用浏览器原生 confirm/alert/prompt」准则。
- **根因**：[`apps/negentropy-ui/components/ui/SessionList.tsx`](../apps/negentropy-ui/components/ui/SessionList.tsx):169,188 直接调 `window.confirm`。I-045 修复时仅在 `app/interface/skills/_components/ConfirmDialog.tsx` 私有目录落地，未升格到通用 `components/ui/`，导致 SessionList 重复造轮子失败 → 用了原生 confirm。
- **处理方式**：
  1. **新建 `components/ui/ConfirmDialog.tsx`**（升格 I-045 实现），增加 `data-testid="confirm-dialog"`/`-cancel`/`-confirm` 锚点，便于跨模块 E2E；
  2. **`skills/_components/ConfirmDialog.tsx` 改为薄 re-export**，保持 I-045 修复的 import 路径不破坏；
  3. **`SessionList.tsx`** 改用 `ConfirmDialog`，归档/解档共用一套 dialog state（`confirmTarget` + `confirmBusy`），归档按钮加 `destructive=true`；
  4. **更新 `tests/unit/ui/SessionList.test.tsx`** 删除 `vi.spyOn(window, "confirm")`，改用 `getByTestId("confirm-dialog-confirm/-cancel")` 断言。新增 1 个 cancel-then-no-call 用例。
- **后续防范**：
  1. 所有"确认/危险操作"必须复用 `components/ui/ConfirmDialog`，严禁原生 confirm/alert；
  2. I-045 修复时把 ConfirmDialog 放在 skills 私有目录是熵增信号——通用基础组件必须直接在 `components/ui/` 落地；
  3. 在 `docs/AGENTS.md` 工程规范中已有"严禁原生 dialog"条款，建议下一轮加 ESLint 规则 `no-restricted-globals` 阻断 `window.confirm`/`alert`/`prompt` 直接调用。
- **同类问题影响**：MCP Servers / SubAgents 等模块若仍残留原生 dialog 需统一替换；ESLint 规则升级可一次性发现所有遗漏点。

---

<a id="I-055"></a>

## I-055：论文采集 → KG 闭环未自动联动（2026-05-05）

- **表因**：用户在 Home 对话中说"采集 AI Agent 论文"，`ingest_paper` 完成入知识库后**没有**自动触发 KG schema-guided 抽取；用户必须手动进 `/knowledge/graph` 选 corpus 再点"构建 KG"，对话闭环断裂。
- **根因**：[`apps/negentropy/src/negentropy/agents/tools/paper.py`](../apps/negentropy/src/negentropy/agents/tools/paper.py):295 注释明确："MVP 阶段先入 KB；V1+ 自动联动 ai_paper schema"——这是 Phase 1 的已知留白，不是 bug 而是范围切割。但当第一应用场景"自动采集 AI Agent 论文 → KB + KG → 帮人提供帮助"上线后，闭环断裂会让用户体验严重打折。
- **处理方式**：P2-2 新增 [`paper_kg_pipeline.py`](../apps/negentropy/src/negentropy/agents/tools/paper_kg_pipeline.py)：
  1. `enqueue_kg_build(corpus_id, records)` 把 KnowledgeRecord 序列转成 chunks dict 喂给 `GraphService.build_graph(incremental=True, schema_name="ai_paper")`，用 `asyncio.create_task` 启动后台任务；
  2. **fail-open 兜底**：任何环节抛错降级为 `kg_status: "kg_skipped"` + `kg_error_code`，不污染 ingest 主路径；
  3. `ingest_paper` 成功分支末尾追加 `kg_meta = await enqueue_kg_build(...)`，return 合并 `**kg_meta`；
  4. 单测覆盖：normal path / empty records / fail-open exception / GraphService 后台失败。
- **后续防范**：
  1. **任何异步副作用必须 fail-open**：第一原则 = "主路径成功就不能因副作用失败而失败"；
  2. **状态码透传**：`kg_status` 走 result JSON 字段而非新 SSE 事件，前端 `ToolExecutionGroup` 零改动即可显示，最小干预原则；
  3. **Phase 3 升级**：可考虑独立 `kg.build.progress` SSE 事件流让前端实时显示构建进度（KG 构建通常 30s+，对话窗口可能已切走）。
- **同类问题影响**：Memory 写入、Wiki 发布等任何"主路径完成后触发的衍生操作"都应套用 fail-open + status 字段透传模式。

---

<a id="I-056"></a>

## I-056：对话引用缺乏标准化 citation 与跳转（2026-05-05）

- **表因**：Home 对话中 agent 引用知识库片段时，回复正文里没有 `[N]` 标号，气泡尾部也没有「参考文献」节；用户无法判断"第 N 条来自哪篇论文哪一段"，更无法点击跳转到 arXiv 原文。
- **根因**：[`perception.py search_knowledge_base`](../apps/negentropy/src/negentropy/agents/tools/perception.py):222-239 单条结果只返回 `semantic_score` / `keyword_score` / `combined_score` 与 `source_uri`，**未生成 citation_id + formatted_citation**；前端 `MessageBubble` 也没有解析 `[N]` token 与渲染尾注的能力。这是 Phase 1 的范围切割（先做 retrieval，再做 citation polish）。
- **处理方式**：P2-3 后端 + 前端联动：
  1. **后端 `_format_citation(metadata, source_uri, idx)` helper**（IEEE 风格 `[N] {first_author} et al., "{title}," arXiv:{id}, {year}.`）；
  2. **`search_knowledge_base` 排序后注入 `citation_id` + `formatted_citation`**，旧记录无 arxiv_id 时退化为 source_uri 兜底；
  3. **新工具 `search_knowledge_graph_with_papers`**（KG 反向推荐）共享同一 citation 格式器，对概念性问题召回率高于纯向量；
  4. **PerceptionFaculty `_INSTRUCTION` 增加引用规范条款**：学术问题先调 KG 反向工具，引用必须使用 `citation_id`，回复末尾追加「参考文献」节；
  5. **前端 `apps/negentropy-ui/utils/citation-parser.ts`**：严格 regex `(?<![\\w\\^])\[(\d+)\](?!\(|:)` 解析 `[N]` token（不误伤 markdown link / 脚注 / 定义列表）；`extractCitationsFromToolCalls` 跨工具去重 + 重新分配 1..N；
  6. **`MessageBubble.MarkdownContent` 加 prop `citations?: Citation[]`**：非空时启用 `[N]` inline sup 替换 + 段尾 `<CitationFootnotes>` 渲染，旧消息无该字段时走零回归分支。
- **后续防范**：
  1. **任何 retrieval 工具的 result 必须自带 stable citation token**：契约写到工具 docstring + faculty instruction（参考 [conversation-foundation.md §4](../concepts/conversation-foundation.md)）；
  2. **可选 prop 一律走 conditional spread**：react-markdown 的 components 不接受 undefined 值。如条件性挂 component，必须 `if(condition){ components.x = fn }` 而非 `x: cond ? fn : undefined` —— 后者会导致 "Element type invalid" 渲染崩溃（本期已踩坑，5 个 MessageBubble 测试因此先红后修复）；
  3. **旧消息零回归是硬标准**：所有新 prop 必须有 `undefined → 旧渲染等价` 单测，参见 `tests/unit/utils/citation-parser.test.ts`。
- **同类问题影响**：Memory / Wiki / Web search 等返回结果给 LLM 的工具都应标准化 citation 字段，前端可复用同一 parser + footnotes 组件。

---

<a id="I-057"></a>

## I-057：admin 用户调用 admin API 持续 403（DB roles 与 JWT roles 视图割裂）（2026-05-06）

- **表因**：浏览器实机回归 cm.huang@aftership.com（前端 `/auth/me` 显示 role 含 `admin`，顶层导航 `Admin` 链接可见）：
  - `/admin` 页面 "Failed to fetch users"，`GET /api/auth/admin/users` 返回 **403**；
  - `/interface/models` 页面 "Failed to load registered models: HTTP 403"，`GET /api/interface/models/configs` 与 `/vendor-configs` 均 403；
  - Home Chat 模型选择器塌缩到 `Default` 一项，RUNTIME LOGS 持续输出 `llm_options_fetch_failed: Forbidden`。
- **根因**：[`apps/negentropy/src/negentropy/auth/deps.py`](../apps/negentropy/src/negentropy/auth/deps.py):21 `get_current_user()` 仅解码 JWT，不读 DB；JWT 中 roles 是登录瞬间快照（由 `admin_emails` 列表决定，cm.huang 不在默认列表）。当管理员通过 `PATCH /auth/users/{id}/roles` 把目标用户提升为 admin 时，roles 落到 DB ``user_states.state.roles`` 但 **JWT 不会自动刷新**。`/auth/me` 已经做了"DB 覆盖 JWT" 的 pattern（[auth/api.py:78-109](../apps/negentropy/src/negentropy/auth/api.py)），但所有 admin 端点（`auth/api.py` × 3、`interface/models_api.py` × 9、`engine/api.py` × 7+1）都仍读 JWT roles → 前后端视图割裂。
- **处理方式**：抽出 admin role 解析的单一事实源：
  1. **新增 `auth/deps.py::resolve_user_with_db_roles()`** — DB UserState.state.roles 覆盖 JWT roles；DB 不可达 / state 缺失 / state.roles 非 list 等所有失败路径默认回退 JWT roles，保证 dev-cookie E2E 与 DB 故障下 admin 不被误降级；
  2. **新增 `auth/deps.py::require_admin()` FastAPI 依赖** — 内部主动 `await resolve_user_with_db_roles` 后做 admin 校验，便于单元测试直接调用也能完整经过 DB 解析；
  3. **`auth/api.py`** 三个 admin 端点（`/admin/users` / `PATCH /users/{id}/roles` / `/users/{id}`）改用 `Depends(require_admin)`；`/me` 端点重构为复用 `resolve_user_with_db_roles` 简化逻辑；
  4. **`interface/models_api.py::_require_admin`** 改为 async + 内部调用 `resolve_user_with_db_roles`，9 处调用点统一升级为 `await _require_admin(current_user)`；
  5. **`engine/api.py::_require_admin` 与 `_require_self_or_admin`** 同样改 async + DB 权威路径，7 处 admin 调用 + 6 处 self_or_admin 调用同步升级；`/metrics` 端点的内联 admin 检查也收敛到 `_require_admin`；
  6. **单测覆盖**：[`tests/unit_tests/auth/test_deps_and_rbac.py`](../apps/negentropy/tests/unit_tests/auth/test_deps_and_rbac.py) 新增 7 个 case：DB 提升 user → admin、DB UserState 缺失回退 JWT、DB 异常回退 JWT、`require_admin` 接受 DB 提升 / 拒绝双源都 user / state.roles 非 list 兜底 / DB 与 JWT 一致返回原实例；[`test_memory_api_authz.py`](../apps/negentropy/tests/unit_tests/engine/test_memory_api_authz.py) 4 个旧 sync test 升级为 async + monkeypatch DB 解析，并新增"JWT user + DB admin 应通过"用例。
- **后续防范**：
  1. **admin 鉴权统一通过 `require_admin` 依赖或 `_require_admin` helper**，严禁端点内直接 `if "admin" not in user.roles` 的内联检查；
  2. **任何"持久化在 DB 的用户属性"都应抽出 `resolve_user_with_db_*` helper**，避免后续添加 status / quota / feature flag 等字段时再次出现 JWT 与 DB 视图割裂；
  3. **dev-cookie E2E 与真实 OAuth 双轨并行**：dev-cookie token 直接含 `roles=["admin"]` 仍按 JWT path 走，DB 解析仅在 DB UserState 存在且不一致时介入，最小化对既有 E2E 的回归压力。
- **同类问题影响**：所有"基于 JWT claim 做即时鉴权 + DB 后置写入"的场景（如 quota / tenant scope / feature flag），同样会在 claim 漂移时出现 403 误判，应统一收敛到 `resolve_user_with_db_*` 模式。

---

<a id="I-058"></a>

## I-058：Home Chat 流式期间单气泡内"残缺累积版 + final 完整版"双内容渲染（2026-05-06）

- **表因**：浏览器实机发送 `Reply with exactly: "Hello, test 1234"`：
  - 流式期间单条 AI 气泡（同一 `messageId`，单 `data-testid="message-bubble"`）内同时渲染两份内容：
    - **第一份**（4 个 `<p>`）— 残缺版："Hello, test1234"（无空格）、"机器校"（缺"验"）、"消息文档"（缺"/")、A/B/C 选项大量缺字；
    - **第二份**（1 `<p>` + 3 `<li>` + 2 `<p>`）— 正确的 markdown 列表与 final 完整答案；
  - 关键词出现频次："Hello, test 1234" / "已完成" / "下一步" 各 ×2；
  - **刷新页面后只剩单份完整内容**（持久化正确）→ 问题在前端流式渲染管线。
- **根因**：双 messageId 同源不同完成度场景下，`utils/message-ledger.ts::isSemanticEquivalentEntry` 的合并条件过严：
  1. L114-119 要求双方内容**严格前缀关系**，但 streaming chunk 累积的"残缺版"与 hydration 拉到的 final 版**不构成前缀**（一个无空格、一个有空格 + markdown 列表）；
  2. `utils/conversation-tree.ts` 的 `findMatchingTextNodeId` 在流式 node 已 closed 时让 hydration 新消息无法匹配 → 产出第二个独立 text node；
  3. `utils/chat-display.ts::dedupeRedundantTextSegments` 已有四层判定（精确 / 前缀 / `isEquivalentMessageContent` / bigram Jaccard ≥ 0.5）但**无任何一层能命中**残缺 + 完整版的组合（前缀失败、Jaccard 边缘、长度分布不利）。
- **处理方式**：[`utils/chat-display.ts`](../apps/negentropy-ui/utils/chat-display.ts) 在 `dedupeRedundantTextSegments` 增加**第 5 层兜底判定**：`isStreamingDuplicateOfLater(earlier, later)` — 三阈值同时命中视为同源冗余：
  1. 双方 trimmed length ≥ 12（防误删 "Pong!" 等合理短回复）；
  2. 较长方至少为较短方的 1.15 倍（实测真实场景比例约 1.18，1.2 阈值会漏检）；
  3. 较短方的字符 multiset 至少 80% 被较长方覆盖（流式残缺版的字符几乎都是 final 的子集）。
  - 命中后丢弃较短一方（保留信息更完备的 final 版本，与现有四层"丢弃前段"语义一致）；
  - 单测覆盖：[`tests/unit/utils/chat-display.test.ts`](../apps/negentropy-ui/tests/unit/utils/chat-display.test.ts) 新增 6 个 case（残缺/完整版命中、独立消息不命中、短文本不命中、长度持平不命中、典型双内容场景命中、`buildChatDisplayBlocks` 集成）；E2E 在 [`tests/e2e/home-chat.spec.ts`](../apps/negentropy-ui/tests/e2e/home-chat.spec.ts) 新增 C7-E "流式 dedupe：双 messageId 同源不同完成度 → 仅渲染 final 版"。
- **后续防范**：
  1. **dedupe 是分层兜底，不是根因修复**：本 ISSUE 的真正根因在 ledger merge / conversation-tree 节点匹配，下一轮应深入修，但 chat-display 兜底层是 UX 层的最后防线，必须保留；
  2. **任何新增 dedup 判定必须明确"误删 vs 漏检"的权衡参数**（min length / length ratio / coverage threshold）+ 5 个以上正交单测；
  3. **MEMORY `feedback_repeated_bug_quality_bar` 反复 bug 高质量门**：双气泡 / Hydration 类问题必须 5 次以上实机刷新验证 + 多正交回归用例（本 PR 因 conductor workspace 与本地 dev server 路径分离暂未做实机刷新，待 PR 合入用户原仓库后做 5 次刷新回归）。
- **同类问题影响**：任何"流式累积 + final hydration 双路径"的渲染管线（如 KG SSE 进度、Tool Progress 流式更新、Wiki 实时编辑）都可能出现类似双内容；建议把 `isStreamingDuplicateOfLater` 的 multiset coverage + 长度比兜底模式抽成通用 utility。

---

<a id="I-059"></a>

## I-059：Home Chat 新建会话 URL 不同步 sessionId（深链 / 书签 / 分享失效）（2026-05-06）

- **表因**：浏览器实机点击 sidebar `+ New` 创建会话 `b2005e1e`，sidebar 高亮该会话：
  - 地址栏 URL 仍是 `http://localhost:3192/`，未变成 `/?sessionId=b2005e1e`；
  - 复制 URL 在新 tab 打开 → 回到 list[0] 默认会话，无法定位到原会话；
  - 浏览器后退/前进键语义错位，无法在会话间导航。
- **根因**：[`apps/negentropy-ui/app/page.tsx`](../apps/negentropy-ui/app/page.tsx):15 `useState<string | null>(null)` 单点持有 sessionId，[`features/session/hooks/useSessionListService.ts::startNewSession()`](../apps/negentropy-ui/features/session/hooks/useSessionListService.ts):290 仅 `setSessionId(id)` 更新 React state，**无任何 `useRouter` / `useSearchParams` 同步 URL** 的代码路径。刷新后通过 [`loadSessions()`](../apps/negentropy-ui/features/session/hooks/useSessionListService.ts):85 自动选择 `nextSessions[0]` 实现"伪持久化"，但 URL 永远不反映 sessionId。
- **处理方式**：[`app/page.tsx`](../apps/negentropy-ui/app/page.tsx) 把 sessionId 的 single source of truth 从 React state 升级为 URL `?sessionId=` 参数：
  1. 引入 `useRouter` / `usePathname` / `useSearchParams`，初始化 `useState` 时读 URL 解析结果；
  2. `setSessionId` callback 包装：先 `setSessionIdState`，再 `router.replace(pathname?sessionId=...)` `{ scroll: false }`，避免污染浏览器历史栈与刷新页面；
  3. `useEffect` 监听 URL 反向同步 state（外部改 URL 的极少见但需覆盖的路径）；
  4. URL 变化由 `router.replace` 触发，不影响子组件 props 与 `agent` memo；
  5. E2E 覆盖：[`tests/e2e/home-chat.spec.ts`](../apps/negentropy-ui/tests/e2e/home-chat.spec.ts) 新增 C7-D "URL sync：点击 + New 后 URL 应包含 ?sessionId=，刷新仍保持，可被外部 URL 直接定位" 三层守卫。
- **后续防范**：
  1. **任何"用户可达的应用状态"必须考虑 URL 反映性**：分享 / 书签 / 浏览器返回前进语义都依赖；
  2. **避免双 source of truth**：URL ↔ React state 必须有清晰的 owner（本案以 URL 为权威，state 仅是缓存）；
  3. **次级会话切换、归档恢复、归档列表过滤**等其他会话相关交互一并迁移到 URL（本 PR 仅覆盖新建路径，下一轮把 `setSessionId` 在 `archiveSession` / `handleSessionChange` / 归档 view 切换中也走 router.replace）。
- **同类问题影响**：Memory timeline range / Knowledge corpus filter / Skills view mode 等一切"用户可分享的视图状态"都应同步 URL；建议建立 [`utils/url-state-sync.ts`](../apps/negentropy-ui/utils/url-state-sync.ts) 通用 hook 统一 pattern。

---

<a id="I-060"></a>

## I-060：流式双内容根因层修复（``isSemanticEquivalentEntry`` 严格前缀放宽到 multiset 互含）（2026-05-06）

> 续 [I-058](#I-058)：v1 PR #465 在 ``chat-display.ts::dedupeRedundantTextSegments`` 加了第 5 层 UI 兜底，本期把根因层（ledger merge）也补上。

- **表因**：v1 兜底层依赖"较短段被较长段以 ≥80% multiset 覆盖"才丢弃残缺版，但 ledger 层仍把"残缺累积版 + final 完整版"保留为两个 entry → conversation-tree 产生两个 text node → chat-display 收到两份 segment 后再丢弃其一。一来浪费 React 重渲染，二来"根因层未治"使任何下游再加新视图都会重蹈覆辙。
- **根因**：[`utils/message-ledger.ts::isSemanticEquivalentEntry`](../apps/negentropy-ui/utils/message-ledger.ts):114-119 要求双方内容**严格前缀**关系，残缺累积版（"机器校"）与 final 完整版（"机器校验"）字符级不一致 → 直接 short-circuit `return false` → ledger 不合并；后续的 `historicalCompletesClosedRealtime` 判定（L146-151）同样仅看前缀；时间窗硬上限 8s 也对长 LLM 回复（partial 起始 → final 终态间隔 25s）误拒。
- **处理方式**：在 [`utils/message.ts`](../apps/negentropy-ui/utils/message.ts) 新增 `characterMultiset` / `multisetCoverage` 通用 helper，让 ``message-ledger`` 与 ``chat-display`` 共享同一字符 multiset 工具（去重 v1 在 `chat-display.ts` 的本地实现）；`isSemanticEquivalentEntry` 把"严格前缀"放宽为"前缀 ∨ multiset 覆盖 ≥0.85 + 长度比 ≥1.1"，命中兜底路径时同步绕过 8s 时间窗硬限；`historicalCompletesClosedRealtime` 的前缀检查同样升级为"前缀 ∨ multiset 覆盖 ≥0.85"；新增最终判据：当兜底路径成立时直接返回 true，避免 `isEquivalentMessageContent` 漏判同源消息。配套 5 个 vitest 单测覆盖正交场景（命中 / 主题不同 / 长度比不足 / 端到端 merge 1 条 / 端到端不合并 2 条），现有 I-041 11 个测试不受影响。
- **后续防范**：
  1. **覆盖率阈值的取值有依据**：UI 层兜底（``chat-display`` 第 5 层）阈值 0.8（误删一条历史消息成本可控），ledger 根因层 0.85（合并后影响下游 conversation-tree 节点匹配 + 渲染 + dedupe，需要更高置信度）；任何调整必须配套实测真实场景的覆盖率分布；
  2. **multiset 覆盖与 bigram Jaccard 适用场景不同**：multiset 单向覆盖适合"残缺版被完整版覆盖"，bigram Jaccard 适合"双向相似"；不同场景选不同工具，不要拿 Jaccard 凑大表面积；
  3. **根因层 + UI 层双轨防御**：v1 的 UI 兜底层保留作"最后防线"，本期 ledger 修复让大多数场景在根因层就被合并，UI 层仅在 ledger 漏判（极端情形）时启用。
- **同类问题影响**：所有"流式累积 + final hydration 双路径"的 ledger 状态机都可能因严格前缀而漏合并；建议把 multiset coverage helper 推广到 KG SSE 进度合并、Tool Progress 流式更新等同类场景。

---

<a id="I-061"></a>

## I-061：会话归档列表 view 状态未同步 URL（v2-D 全路径补全）（2026-05-06）

> 续 [I-059](#I-059)：v1 PR #465 仅覆盖"新建会话"路径的 URL 同步，会话切换 / 归档 / 解档因 ``setSessionId`` 通过 ``app/page.tsx`` 包裹版传入，已自动同步；本期补齐唯一遗漏路径 — 归档面板的 view 切换。

- **表因**：点击侧边栏 ``Archived`` 切换到归档面板查看历史归档会话时，地址栏 URL 不变；刷新后回到 active 视图，归档面板的浏览状态丢失；复制 URL 在新 tab 打开无法直达归档面板。
- **根因**：[`features/session/hooks/useSessionListService.ts`](../apps/negentropy-ui/features/session/hooks/useSessionListService.ts):46 用 ``useState<SessionListView>("active")`` 单点持有 ``sessionListView``，整个 hook 内部封闭，无任何 ``useRouter`` / ``useSearchParams`` 同步 URL 的代码路径。
- **处理方式**：把 ``sessionListView`` 升级为 URL 单源派生（与 v1 ``sessionId`` 模式一致）：
  1. 引入 ``next/navigation`` 的 ``useRouter`` / ``usePathname`` / ``useSearchParams``；
  2. ``sessionListView`` 改为 ``searchParams?.get("view") === "archived" ? "archived" : "active"`` 派生；
  3. ``setSessionListView`` 改为 callback 形式，直接调 ``router.replace`` 同步 URL；
  4. 测试基建：现有 4 个 ``useSessionListService`` 单测因依赖 ``next/navigation`` 失败，新增 ``vi.hoisted`` mock + 用 ``useSyncExternalStore`` 让 ``useSearchParams`` 反映 ``router.replace`` 的写入，让 hook 测试在 jsdom 环境无 App Router 包裹下也能完整运行；新增 2 个 I-061 case（active→archived 写入 ?view= / archived→active 删除 ?view=）；``home-flow.test.tsx`` integration 测试同步加 ``next/navigation`` mock；E2E 在 ``home-chat.spec.ts`` 加 C7-F 四层守卫（初始无 ?view= / 切换写入 / reload 保持 / 外部 URL 直达）。
- **后续防范**：
  1. **任何 hook 内部封闭的 useState 都应审视"是否属于用户可分享的视图状态"**：是 → 必须升级为 URL 派生（参见 ``app/page.tsx`` 与本 hook 的实现模式）；
  2. **测试 mock 的反应式订阅**：``vi.hoisted`` + ``useSyncExternalStore`` 模式可在 jsdom 环境模拟"router.replace 后下一次 render 看到新 searchParams"；建议把这套 mock 抽出成 ``tests/helpers/next-navigation.ts``，下一轮把 Memory / Knowledge / Skills view 状态升级时复用；
  3. **integration 测试的 mock 完整性**：任何使用 ``next/navigation`` 的 hook 在 ``HomeBody`` / 其它顶层组件被引入后，integration 测试必须 mock 之，否则 ``useRouter()`` 在无 App Router 包裹下抛错。
- **同类问题影响**：Memory timeline filter / Knowledge corpus filter / Skills create-mode flag 等一切"用户切换并希望分享的视图状态"都应套用本 hook 模式；通用 ``utils/url-state-sync.ts`` 抽象延后到第三个相同 case 出现后再做（YAGNI）。

---

<a id="I-062"></a>

## I-062：全站危险操作残留原生 confirm/alert（2026-05-06）

- **表因**：P0 UI 全站巡检静态扫荡发现，I-054 已升格通用 [ConfirmDialog](../apps/negentropy-ui/components/ui/ConfirmDialog.tsx) 后，Interface Models / MCP / SubAgents、Knowledge Base / Catalog / Wiki 仍残留 `window.confirm`、裸 `confirm` 与 `alert`。实机会弹出浏览器原生对话框，破坏应用视觉一致性，也让 E2E 难以通过统一 `data-testid` 锚点验证。
- **根因**：I-054 只修 SessionList 并提出“后续扫荡 MCP / SubAgents”，但缺少跨目录防回归门禁；各页面把“确认危险操作”作为局部实现，未复用通用确认原语，导致同型问题分散复发。
- **处理方式**：
  1. 新增 [useConfirmDialog](../apps/negentropy-ui/components/ui/useConfirmDialog.tsx)，提供 `await confirm({ title, message, confirmLabel, destructive })` 的最小封装；
  2. 将 MCP Server 删除、SubAgent 删除与内置重命名、Models 供应商/模型删除、Knowledge Corpus/Source/节点/文档归属/Wiki 发布删除取消发布等路径统一迁移到通用 ConfirmDialog；
  3. MCP / SubAgents 删除失败不再 `alert()`，改写入页面错误态；
  4. 新增 `tests/unit/ui/useConfirmDialog.test.tsx` 与 `tests/unit/ui/no-native-dialogs.test.ts`，验证确认/取消语义并阻断 `window.confirm/alert/prompt` 与裸 `alert/prompt` 回归。
- **后续防范**：
  1. 所有危险操作必须复用 `components/ui/ConfirmDialog` 或 `useConfirmDialog`，禁止直接调用浏览器原生 dialog；
  2. 若后续需要“输入名称二次确认”，应扩展通用组件而不是回退到 `prompt()`；
  3. 下一步可把静态测试升级为 ESLint `no-restricted-globals` / `no-restricted-properties` 规则，覆盖裸 `confirm()` 的 AST 级识别。

---

<a id="I-063"></a>

## I-063：归档视图 Back → 实时视图后会话内容残留（state stale）（2026-05-06）

- **表因**：P0 UI 全功能巡检（cm.huang@aftership.com，roles=["user"]）实机复现：进入 `?view=archived` 选某归档会话（如 `b8676a4a`） → 点 "Back" → URL 正确切回 `?sessionId=53f4a06f`、`view` 删除，但**会话主区、STATE SNAPSHOT、EVENT TIMELINE 全部仍展示 b8676a4a 的消息/事件**。
- **量化**：`evaluate_script` 返回 `haveStaleSession=true / haveStalePong=true / haveTimelineOld=true`，与 URL 上的 `sessionId=53f4a06f-...` 不一致。手动点 sidebar 中的同一 session 后状态恢复正常（`havePlaceholder=true / 残留全部 false`），证明 bug 仅在 Back 路径。
- **根因**：[`useSessionListService.loadSessions`](../apps/negentropy-ui/features/session/hooks/useSessionListService.ts) 在 view 切换后重拉列表时，若旧 sessionId 不在新列表中会自动 `setSessionId(nextSessions[0]?.id)` 切换，但此路径**未调用 `onClearActiveSession()`**——前一会话（归档下选中的 b8676a4a）的 messages/state/events projection 缓存未被清空。手动点 sidebar 的 `selectSession` 路径由 `home-body.handleSessionChange` 已 clear，但自动切换路径漏补。
- **处理方式**：在 `loadSessions` 自动切换 sessionId 之前补一次 `onClearActiveSession()` 调用，与手动点击路径形成对称行为。修改文件：[useSessionListService.ts](../apps/negentropy-ui/features/session/hooks/useSessionListService.ts)。
- **后续防范**：
  1. 任何"侧栏分组切换 + sessionId/itemId 变化"路径都需要 audit 是否补 clear（Memory audit、Knowledge corpus filter 同模式）；
  2. e2e 应新增 archived → back → 主区不应残留前次会话内容的断言（I-063 回归基线）。

---

<a id="I-064"></a>

## I-064：Home Send 按钮点击 = no-op，仅 Enter 键能发送（2026-05-06）

- **表因**：P0 UI 巡检中，textbox 输入指令后**点击 "Send" 按钮**（非 disabled 状态）**没有任何 API 请求**（network 列表无 POST/SSE）、控制台无报错；textbox 内容保留、消息未渲染。**改用 Enter 键**则正常发送（`run_started` + STREAMING）。
- **根因**：[`home-body.sendInput`](../apps/negentropy-ui/app/home-body.tsx) 中存在 `if (!agent) return;` 早返。当 sessionId 已存在但 agent 重建尚未完成时，`onClick` 与 `onKeyDown` 都进入 `sendInput`，按钮未 visually disabled、`isGenerating=false`，但内部 silent return。Enter 路径之所以"看似可用"，是因为多数情况下用户敲 Enter 时 agent 已就绪。
- **处理方式**：
  1. `sendInput` 在 `!agent && sessionId` 早返时**把指令缓存到 `pendingSendRef`**，并设置 `pendingForSessionRef.current = sessionId`，由"自动重发 pending" Effect 在 agent 重建完毕后接力发送（与 `!sessionId` 路径同源）；
  2. 同时弹 toast `"Agent 正在初始化，已排队待发送..."` 给用户可见反馈，避免 silent no-op；
  3. 其它静默早返路径（`pendingConfirmations / streaming / connecting / blocked`）也补对应 toast，统一用户预期。
- **后续防范**：
  1. 所有"看似可用但内部静默拒绝"的按钮都应当补 toast/inline 反馈，禁止 silent no-op；
  2. e2e 增加"agent 重建窗口内点 Send 应入队 + agent ready 后自动发送"基线。

---

<a id="I-065"></a>

## I-065：流式 partial 单段 vs final 多段聚合 multiset 兜底（Layer 6）（2026-05-06）

- **表因**：P0 巡检发送 `请用一句话回答：什么是熵？尽量简短。` → STREAMING → `run_finished` 后**单一 assistant 容器**内同时存在两个 `<p>`：① partial 残片（混入 reasoning first-line + 中文字符级碎片化："热力学"→"力"、"精确定义"→"确定义"、"简短扩展"→"短展"、"需要继续吗？"→"吗？"）；② final 完整段落（标题 + 后续 + 建议下一步 共 3 段）。
- **根因**：I-058（5 层 UI 兜底，multiset coverage ≥80%、length ratio ≥1.15）+ I-060（ledger merge 互含 ≥85%）已修过同类两两比较场景，但**partial 单段（earlier）vs final 多段（later[1..n]）** 时，partial 因混入 first-line 而比 **final 任一单段** 都长，length-ratio 守卫永远不通过，5 层全部漏检。
- **处理方式**：在 [`utils/chat-display.ts`](../apps/negentropy-ui/utils/chat-display.ts) `dedupeRedundantTextSegments` 增加 **Layer 6 聚合判据**：把 earlier 与所有未被丢弃的后续 text 段拼接的 `aggregate` 比较，若 multiset coverage ≥0.7（放宽阈值容忍中文字符碎片化）且 `aggregate` 比 earlier 长 ≥1.05x，则丢弃 earlier。新加 4 个单测覆盖命中 / 长度不足 / 覆盖率不足 / 短文本保护。
- **后续防范**：
  1. 任何"流式累积 + final hydration 双路径"模块（KG SSE / Tool Progress 进度流式）必须 audit 是否同样需要聚合判据；
  2. 后端 ADK SSE chunk 在 UTF-8 多字节字符边界处的切分逻辑需要复核（`apps/negentropy/.../adk/**`），避免在源头产生中文字符级碎片化；
  3. e2e 在中文长回复 + tool call 双轮 LLM 场景下添加"主区只渲染 final、无 partial 残留"的快照断言。

---

<a id="I-066"></a>

## I-066：Home LLM 下拉对普通用户应静默降级（2026-05-06）

- **表因**：P0 巡检中普通用户（roles=["user"]）打开 Home，控制台立刻出现 `WARN llm_options_fetch_failed: Failed to fetch model configs: Forbidden`；`/api/interface/models/configs?model_type=llm&enabled=true` 返回 403，LLM 下拉只剩 "Default"。
- **根因**：该端点设计为 admin-only（写场景需要），但前端在 user 角色下也调用它做"读 enabled 列表"。Backend 的 401/403 在权限语义上是合理拒绝，但前端把它当作错误处理，弹出 WARN 并污染 RUNTIME LOGS。
- **处理方式**：[`fetchModelConfigs`](../apps/negentropy-ui/features/knowledge/utils/knowledge-api.ts) 区分 401/403（合理拒绝→返回空数组）vs 其它错误（异常→抛出）。前者让 home-body 的 catch 不再触发 `addLog("warn", ...)`，下拉静默降级到系统默认模型。500 等仍照旧抛出。
- **后续防范**：
  1. 任何"admin-only 数据 + 用户视角需要可见"的端点都应区分 read-options（开放）vs full-config（admin），或前端在 401/403 时静默降级；
  2. 长期可拆 backend 端点为 `GET /api/interface/models/options`（user-readable）+ `GET /api/interface/models/configs`（admin-only 全字段）。

---

<a id="I-067"></a>

## I-067：Memory `/api/memory` 5xx 错误态可重试（2026-05-06）

- **表因**：P0 巡检 `/memory/audit`、`/memory/timeline` 顶部红字 "Failed to fetch memories: Internal Server Error"；左栏 Users 列表 "No users found"，但 `/memory` Dashboard 显示 USERS=1。`curl http://localhost:3292/memory?app_name=negentropy` 返回 500。
- **根因**：Backend 在无 user_id 时遍历 ADK session_service 触发 500；前端只有红字英文 message、无重试入口，用户被迫刷新整页或卡死。
- **处理方式**：
  1. [`fetchMemories`](../apps/negentropy-ui/features/memory/utils/memory-api.ts) 错误信息中文化（`加载记忆失败：500 Internal Server Error`），并在 Error 对象上补 `statusCode` + `retryable` 属性（5xx 与网络层 0 状态码视为 retryable）；
  2. [`/memory/audit`](../apps/negentropy-ui/app/memory/audit/page.tsx) 与 [`/memory/timeline`](../apps/negentropy-ui/app/memory/timeline/page.tsx) 的错误 banner 在 `error.retryable===true` 或 message 命中 `5\d\d|网络|timeout` 时显示"重试"按钮，调用 hook 暴露的 `reload`。
- **后续防范**：
  1. 后端 `/api/memory` 应在 user_id 缺失时返回空数组 + 200，而不是抛 500；本次 UI 兜底是过渡方案；
  2. 全站可重试错误统一使用 `error.retryable` 协议，让 UI 一致渲染重试按钮。

---

<a id="I-068"></a>

## I-068：i18n 复数文案 JSX 节点相邻被规范化为空格（2026-05-06）

- **表因**：P0 巡检发现 `/knowledge/documents`（"2 document s"）、`/knowledge/dashboard`（"11 run s"）、`/memory/audit`（"0 decision(s) pending"）等多处文案在主区与 a11y 树中显示为分词空格断字，原因是 JSX 模板中 `{count} document{count !== 1 ? "s" : ""}` 把英文复数 `s` 作为独立 React 节点，渲染后相邻 text node 被规范化为空格。
- **处理方式**：把上述位置改写成单字符串模板字面量 `${count} document${count !== 1 ? "s" : ""}`，避免相邻 React 节点。修改文件：[`knowledge/documents/page.tsx`](../apps/negentropy-ui/app/knowledge/documents/page.tsx)、[`knowledge/dashboard/page.tsx`](../apps/negentropy-ui/app/knowledge/dashboard/page.tsx)、[`memory/audit/page.tsx`](../apps/negentropy-ui/app/memory/audit/page.tsx)。
- **后续防范**：
  1. 复数文案统一走单字符串模板；
  2. 长期建议把英文复数迁移到 i18n 词条（如 `useTranslation` + ICU `{count, plural, one {document} other {documents}}`）。

---

<a id="I-069"></a>

## I-069：Wiki 取消发布 ConfirmDialog 标题与确认按钮文字相同（2026-05-06）

- **表因**：P0 巡检 `/knowledge/wiki` 取消发布弹窗：dialog 标题 "取消发布" + 确认按钮 "取消发布" + Cancel 按钮 "Cancel"（中英混杂），用户易混淆"我是要取消这次操作还是要执行取消发布"。
- **处理方式**：[`WikiPublicationDetail`](../apps/negentropy-ui/app/knowledge/wiki/_components/WikiPublicationDetail.tsx) 把 dialog 标题改为"取消发布 Wiki 站点"、确认按钮改为"确认取消发布"、message 增加 destructive 后果说明。
- **后续防范**：所有 destructive 操作的 ConfirmDialog 应满足 `title !== confirmLabel`，确认按钮显式包含动作动词（"确认 X"），避免与"放弃这次操作"语义混淆。

---

<a id="I-070"></a>

## I-070：Agent 答复 4 大缺陷（等待占位 / 双内容 / 推理空内容 / 刷新乱序）（2026-05-07）

- **表因**：用户截图反馈 4 处可视化缺陷：
  1. Agent 刚开始流式答复但还未产出 token 时，气泡内**完全空白**、无任何视觉反馈；
  2. 同一次回答内同时出现「partial 残缺版（如 "ong toPing Possible needs concrete..."）+ final 完整版（"Summary — done: Replied 'Pong'..."）」**双段内容并排渲染**；
  3. 推理面板展开后**仅显示「思考完成 · 推理阶段」标题**，看不到实际推理文本；
  4. 多轮发送 + **刷新页面后**，user 消息漂移到 assistant 回复**之后**，时序错乱。
- **根因**：
  1. [`MessageBubble.tsx`](../apps/negentropy-ui/components/ui/MessageBubble.tsx) 的 ``isStreaming`` 标志要求 ``content.trim().length > 0``；空内容时整个气泡（含 streaming indicator）都不渲染。
  2. [`isStreamingDuplicateOfLater`](../apps/negentropy-ui/utils/chat-display.ts) 的 multiset 阈值 0.8 / 长度比 1.15 对「LLM 双轮自我修订」型残缺-改写双段漏检；[`findMatchingTextNodeId`](../apps/negentropy-ui/utils/conversation-tree.ts) 在 closed 节点时仅允许内容严格相等匹配，致同源 hydration 落到独立 text node。
  3. [`ReasoningStepData`](../apps/negentropy-ui/components/ui/ReasoningPanel.tsx) 类型缺 ``content``/``result`` 字段；``ReasoningStep`` 仅渲染标签；``conversation-tree`` 把 ``ne.a2ui.thought`` CUSTOM 事件当作普通 custom 节点忽略，未注入对应 reasoning 节点 payload。
  4. [`compareLedgerEntriesByTime`](../apps/negentropy-ui/utils/message-ledger.ts) 同时间戳依赖 ``sourceOrder`` + ``id.localeCompare``；realtime user message 时间戳取自 client clock、assistant 取自 server RUN_STARTED，毫秒级时钟漂移让 user 落后于 assistant 几毫秒，刷新后排序漂移。
- **处理方式**：
  1. **等待占位**：``MessageBubble`` 解耦 ``isStreaming`` 与 ``hasContent``，新增 ``showWaitingPlaceholder``；``AssistantReplyBubble`` 在 segments 全空 + streaming 时渲染三点 ``animate-bounce`` 占位（``data-testid="agent-waiting-placeholder"``）。
  2. **双内容根因**：``isStreamingDuplicateOfLater`` 阈值放宽至 multiset ≥0.7 + 长度比 ≥1.10，新增第 6 层 LCS（最长公共子序列）兜底（≥0.65，长内容首尾截断 O(m·n) 防退化）；``findMatchingTextNodeId`` 在 closed 节点时放宽匹配为「严格相等 ∨ 严格前缀 ∨ multiset 覆盖 ≥0.75」。注：与 I-065 Layer 6 聚合判据（earlier vs aggregate-of-laters）正交，本次的 LCS 是同段两两比较的"顺序+字符"维度补强。
  3. **推理内容**：``ReasoningStepData`` / ``ReplyReasoningDisplaySegment`` 增加 ``content?``/``result?`` 字段；``ReasoningStep`` 在展开态渲染 content（``whitespace-pre-wrap``）+ result（``pre`` 限高滚动）；``conversation-tree`` 对 ``ne.a2ui.thought`` 调用 ``findLatestReasoningNode`` 把 thought.text 累积写入 reasoning 节点 ``payload.content``；``createReplyReasoningSegment`` 透传 content（fallback 至 ``node.summary``）；``mergeSteps`` 在 started→finished 时合并两侧 content。
  4. **排序乱序**：``compareLedgerEntriesByTime`` 同时间戳新增 role 优先级（``user < system < developer < assistant < tool``）；``conversation-tree`` children 排序同步加入 role 维度；``chat-display`` blocks 排序在 1s 时钟漂移容忍窗口内让 user message 优先于 assistant-reply / tool-group。
  5. **测试**：12 个新增用例覆盖等待占位 3 + 推理 content 渲染/合并 3 + 同时间戳 user 排序 1 + LCS 函数 5；全套 580 单测通过；浏览器实机验证刷新后 user→assistant 顺序保持正确，推理面板展开能看到具体内容，无重复气泡。
- **后续防范**：
  1. **两层防御**（UI 兜底 + 根因层）必须同时升级：``chat-display`` 兜底阈值放宽时，``message-ledger`` 同源合并 helper 也应同步升级；
  2. **LCS 工具的复用**：``longestCommonSubsequenceRatio`` 已抽到 ``utils/message.ts``，下次「同源不同表面」类去重场景（KG SSE 进度合并、Tool Progress 流式更新等）建议优先复用而非新写本地实现；
  3. **角色优先级与时钟漂移容忍窗口**：任何「按 timestamp 排序」的视图（Timeline / Activity Log / Memory）都应审视是否需要类似 role 优先 + 漂移窗口；
  4. **空状态可见性**：所有「streaming = true」的 UI 路径都必须有等待占位（无内容时不可空白），借鉴本 issue 的 ``data-testid="agent-waiting-placeholder"`` 模式建立断言；
  5. **CUSTOM 事件的语义价值**：``ne.a2ui.thought`` / ``ne.a2ui.reasoning`` 等自定义事件如果在前端被「无差别忽略」就失去了承载价值；新增 CUSTOM 事件时必须明确数据流路径与渲染锚点。
- **同类问题影响**：所有「streaming + 空 content」的 UI 路径（Tool Progress 等待首条事件、KG SSE 等待首条进度）；所有「LLM 自我修订」可能产生残缺-完整双段的去重场景；所有「时钟漂移」可能导致刷新后乱序的消息列表（Memory timeline、Activity Log、Audit Log）。
- **2026-05-07 评审回归（同 I-070 范畴）**：
  1. **`chat-display` 时钟漂移窗口 1s → 0.2s**：原 1s 容忍窗口配合双向 user 优先，会把「user 提问 → assistant 回复中（≤1s 内）→ user 紧追问」的真实时序误判为漂移，把 assistant 排到 follow-up 之后，错位为「问 → 紧追问 → 答（错位）」。收紧到 0.2s（典型 NTP 时钟漂移 < 100ms 的 2x 守护带）即可保留漂移修正能力，又排除秒级 follow-up 误吞。
  2. **`longestCommonSubsequenceRatio` 分母语义自洽**：旧实现 reduce() 把超长串截到首尾各 1000（≤2000 字符），但 ratio 分母仍取截断前的 `Math.min(trimA.length, trimB.length)`；当较短串 > ~3077 字符时 lcsLen ≤ 2000 / 分母 > 3077，ratio 上界 < 0.65，第 6 层兜底对长答复永远不触发。改为 `Math.min(sA.length, sB.length)`（与实际参与 LCS 计算的长度一致）保持语义自洽。
  3. **回归测试覆盖**：新增 3 个用例（chat-display.test.ts × 2 覆盖窗口内漂移修正与窗口外 follow-up 真实时序保留；message.test.ts × 1 覆盖长内容 LCS 兜底仍能 ≥ 0.65）。

---

<a id="I-071"></a>

## I-071：LLM 改写覆盖导致流式 partial+final 双内容（中文场景；2026-05-07）

- **表因**：用户在新会话发送「请用一句话回答：什么是负熵？」后，等待流式结束，assistant 气泡内**同时**渲染两段语义等同但表面不同的中文：
  1. partial 残缺中间态：「负熵...通过输入能量或入化信息...完成：了一句概念定义...采选项」（缺字、句法不通）；
  2. final 完整改写版：「负熵...通过输入能量或引入结构化信息...已完成：提供了一句概念性定义...是否采纳哪个选项？」。
  双段直接拼接展示，视觉上 ≈ 双气泡。
- **根因**：与 I-058/060/065/070 同源但层次不同——chat-display 兜底层（Layer 5/6）只在「多个 text segment 间」做去重；本场景下 LLM 把 partial 与 final 都写入**同一**`text segment`（流式 delta），由 [`accumulateTextContent`](../apps/negentropy-ui/utils/message.ts) 在节点累加。`accumulateTextContent` 旧实现仅识别：① existing.endsWith(incoming) ② incoming.startsWith(existing) ③ suffix-prefix overlap；都不命中时直接 `${existing}${incoming}` 强行拼接。中文流式改写的 partial 与 final 互不为前缀、首尾无 overlap，遂逃逸所有合并分支，UI 渲染就出现双内容。
- **处理方式**：
  1. **根因层**：[`accumulateTextContent`](../apps/negentropy-ui/utils/message.ts) 增加第 4 层「LLM 改写覆盖」识别。新私有函数 `isRewriteCoverOfExisting(existing, incoming)`：min length 50 + length ratio 1.05 + multiset coverage 0.7 + LCS ratio 0.6（与 chat-display 兜底层阈值对齐）。命中时丢弃 existing 仅保留 incoming，杜绝同 segment 内的双内容拼接。
  2. **测试守卫**：`tests/unit/utils/message.test.ts` 新增 5 个 vitest 用例，包含真实复现的中文双段、合法追加场景、空内容、短文本绕过等正反用例，全部通过；全套 594 单测无回归。
  3. **联动 I-066 修复**：本次浏览器验证暴露的 `/api/interface/models/configs?enabled=true` 普通用户 403 长期残留，UI 层「静默 return []」无法抑制浏览器 console 原生错误。后端 `apps/negentropy/src/negentropy/interface/models_api.py::list_model_configs` 改为：`enabled=True` 路径放宽给登录用户（用 `_model_config_to_public_dict` 剔除 config JSONB，仅返回 metadata，零敏感字段泄漏）；其他过滤组合保持 admin 限制。
- **后续防范**：
  1. **同源同节点的双内容不能依赖 chat-display segment 间去重**——`accumulateTextContent` 必须自身具备同源识别能力，否则 UI 兜底永远收不到机会；
  2. **改写覆盖的阈值与 chat-display Layer 5/6 对齐**，避免两侧阈值漂移导致「ledger 合并 ≠ UI 去重」的不一致；
  3. **接口权限粒度**：`enabled=True` 这类 user-facing readonly listing 不应一律 admin gate；当用户层 fetch 必走时，浏览器 console error 无法静默，是产品级回归；
  4. **公开数据序列化用独立函数**（`_model_config_to_public_dict`）：作为公开数据的稳定边界，避免后续新增字段时意外泄漏。
- **同类问题影响**：所有可能出现「LLM 自我修订并重发同 chunk」的中文流式场景（Memory 提取、Knowledge 摘要、Tool Progress 长 result 改写）；所有 admin-gated readonly 列表接口都应审视是否需要拆出 user-facing 子集。

---

<a id="I-072"></a>

## I-072：Agent 等待占位仅在「reasoning 已挂载」时不再误吞，但流式启动到首段之间仍空白（2026-05-07）

- **表因**：发送消息后，user bubble 立即出现，但 assistant 侧的等待占位（三点脉冲）**全程不渲染**——即使后端 `RUN_STARTED` 已发出（左下 STATE = STREAMING），主区在 0~3s 内仍完全空白，直到首个 `TEXT_MESSAGE_CONTENT` 或 `ne.a2ui.reasoning` 抵达才开始渲染气泡，破坏「点 Send 即有反馈」的核心 UX。
- **根因**：分两层。
  1. **第一层（已修复）**：[`AssistantReplyBubble.tsx`](../apps/negentropy-ui/components/ui/AssistantReplyBubble.tsx) 旧 `hasVisibleSegment` 把 `kind=reasoning` 一律视为可见。但 `ne.a2ui.reasoning` `phase=started` 在 100ms 内即下发只含 `stepId/title` 的空 reasoning step，立即把 placeholder 条件 false 化，导致占位永远不会显式渲染。本次将判据收紧为「`finished` 或 `content/result` 已累积」+ `tool-group` 增加 `tools.length > 0` 守卫。
  2. **第二层（遗留）**：[`chat-display.ts::walkTurnNode`](../apps/negentropy-ui/utils/chat-display.ts) 第 825-827 行：`if (!replyBuilder || replyBuilder.segments.length === 0) { replyBuilder = null; return; }` —— 当 turn 已开启但还没收到任何 assistant 子节点时，**根本不会推入 `assistant-reply` block**，导致 `AssistantReplyBubble` 容器都不存在，第一层修复仅覆盖「容器已存在但被 reasoning 假阳性吞占位」的子集。
- **处理方式**：
  1. 第一层：本 PR 已落地（typecheck + lint + 594 单测通过 + 浏览器实测：reasoning started 不再吞占位）；
  2. 第二层：留待后续 PR 处理——需要在 `walkTurnNode` 检测 `turn.streaming === true && children.empty` 时，合成一个仅含 placeholder kind 的 segment 推入 reply block（或在外层 `chat-display` 入口为「streaming turn without children」单独 push placeholder block）。涉及与 conversation-tree turn lifecycle、ledger merge 的对齐，需要独立设计一轮。
- **后续防范**：
  1. **空状态可见性**断言不能只覆盖「容器存在」分支——需要从 turn 启动开始全程兜底；
  2. **`data-testid="agent-waiting-placeholder"` 的 e2e 守卫**应包含「Send 后 100ms ~ 1s 窗口必有占位」的最小存在断言，避免后续 reasoning/tool-group 改动再次回归。
- **同类问题影响**：所有「streaming = true」的 UI 路径中，「turn 启动到首子节点之间的全空区间」都需类似处理（KG SSE 等待首条进度、Tool Progress 等待 args event 等）。

---

<a id="I-073"></a>

## I-073：Sidebar 会话切换在生产 build 下 URL 不更新（dev 模式正常）（2026-05-07）

- **表因**：`pnpm -C apps/negentropy-ui build && node scripts/start-production.mjs` 启动的生产模式下，点击 sidebar 中其他会话项，URL 与 main 区都不切换；点 + New 创建新会话后 sidebar 显示新项但 URL 仍指向旧 session。dev 模式（`pnpm dev`）下完全正常。
- **根因**：尚未确证。可疑点：
  1. `app/page.tsx::setSessionId` `useCallback([pathname, router, queryString])`，生产 build 下 React 优化路径与 dev 不同，可能让 setter 走向 stale closure；
  2. `agent` `useMemo([sessionId, user])` 在 sessionId 改变时新建 NdjsonHttpAgent，与 router.replace 同帧 race；
  3. Next.js 16 turbopack vs webpack 在 prod build 下对 `useSearchParams` Suspense bailout 的处理可能与 dev 有差异。
- **处理方式**：本 PR 仅记录复现路径，未根因修复。
- **同类问题影响**：所有依赖 `useSearchParams` 派生 state + `router.replace` 同步的页面（Memory timeline filter、Knowledge corpus filter 等若启用）。
- **建议下一步**：用 dev mode + `NODE_ENV=production` 的混合 build 复现，必要时把 `setSessionId` 重构为 `startTransition` 包裹，或抽出 `useUrlState` 自定义 hook 集中处理。

---

<a id="I-074"></a>

## I-074：ConfirmDialog 中英文混用 + MCP 模块标题/按钮重复（2026-05-07）

- **表因**：`/interface/mcp` 删除 server 弹出的 ConfirmDialog 标题为「Delete MCP Server」、按钮为「Delete」（标题与按钮重复，违反 I-069 规范），全部英文；`/knowledge/catalog` 删除节点弹窗标题中文、按钮中文，但 Cancel 仍英文；`/knowledge/wiki` 取消发布标题/确认按钮中文但 Cancel 英文。
- **根因**：I-062 升格 ConfirmDialog 时未为所有调用方建立文案规范。MCP 页面调用方未传 destructive title/confirmLabel 改写；ConfirmDialog 默认 cancelLabel "Cancel" 在中文场景下未本地化。
- **处理方式**：本 PR 仅记录证据。后续修复方向：
  1. ConfirmDialog 默认 `cancelLabel` 改为「取消」（中文站默认中文，多语言由 i18n 驱动）；
  2. MCP 删除调用方传 `title="删除 MCP Server"`、`confirmLabel="删除"`；
  3. 增 vitest 守卫：`title !== confirmLabel` + `cancelLabel.length > 0`。
- **同类问题影响**：所有 ConfirmDialog 调用方都需复审文案；建议增加 ESLint 自定义规则在调用 `useConfirmDialog()` 时强制 destructive 时 `title!==confirmLabel`。

---

<a id="I-075"></a>

## I-075：Thinking 开关缺失 + 推理面板误展示阶段标识（2026-05-07）

- **表因**：Home 对话推理面板展开后出现「阶段完成：步骤 synth-step:...」等生命周期标识，而不是模型推理过程中产生的真实内容；同时用户无法在输入区显式请求开启模型 Thinking / Reasoning 能力。
- **根因**：
  1. [`Composer`](../apps/negentropy-ui/components/ui/Composer.tsx) 仅提供模型选择和附件入口，没有 per-session Thinking 控制；[`app/api/agui/route.ts`](../apps/negentropy-ui/app/api/agui/route.ts) 也只把 `selected_llm_model` 写入 `state_delta`。
  2. 后端 [`model_resolver`](../apps/negentropy/src/negentropy/config/model_resolver.py) 只对 Claude/Anthropic 与 OpenAI `o1/o3` 做 thinking/reasoning 参数映射，漏掉默认 `openai/gpt-5-mini` 这类 GPT-5 reasoning 模型。
  3. [`chat-display`](../apps/negentropy-ui/utils/chat-display.ts) 把 reasoning 节点的 `summary` fallback 成 `content`，导致「阶段完成」这类生命周期摘要被误当作推理正文渲染。
  4. [`conversation-tree`](../apps/negentropy-ui/utils/conversation-tree.ts) 遇到 `ne.a2ui.thought` 早于 reasoning 节点创建时会直接丢弃真实 thought 文本。
- **处理方式**：
  1. Composer 输入区底部新增二态 `Thinking` switch，按 session localStorage 持久化；发送时透传 `forwardedProps.thinking_enabled`，Next AG-UI route 写入 `state_delta.thinking_enabled`。
  2. Root/SubAgent 动态 LiteLLM 在单轮请求中读取 ContextVar，并通过 `apply_llm_thinking_override()` 按模型能力覆盖参数：Claude 写 `thinking`，OpenAI GPT-5/o 系列写 `reasoning_effort`，其它模型保持 kwargs 原样。
  3. 移除 `summary -> content` fallback；`ne.a2ui.thought` / 携带文本的 `ne.a2ui.reasoning` 若早于 reasoning 节点到达，先进入 pending buffer，节点创建后再合并进 `payload.content`。
  4. 增加前后端单测覆盖 Thinking toggle、state_delta 透传、GPT-5 reasoning 参数映射、真实 thought 透传与阶段伪内容不渲染。
- **后续防范**：
  1. UI 只展示真实可观测推理文本或结构化 result，严禁把 lifecycle summary 当作推理正文；
  2. 新增模型族时必须同步维护 Thinking 能力映射，并用单测锁定「支持时注入 / 不支持时不注入」；
  3. CUSTOM 事件如果承载业务语义，必须具备「早到缓冲」策略，避免同 timestamp 排序或流式抖动造成信息丢失。

---

<a id="I-076"></a>

## I-076：pnpm v11 升级后 `pnpm install` 报 `ERR_PNPM_IGNORED_BUILDS` + `package.json#pnpm.overrides` 静默失效（2026-05-08）

- **表因**：开发者在 `apps/negentropy-ui` / `apps/negentropy-wiki` 执行 `pnpm install` 时报错 `[ERR_PNPM_IGNORED_BUILDS] Ignored build scripts: esbuild@0.25.12, sharp@0.34.5, unrs-resolver@1.11.1`，CLI 提示 `Run "pnpm approve-builds" to pick which dependencies should be allowed to run scripts.`，原生依赖的 postinstall 全部被拦截。
- **根因**：当前环境 pnpm 版本升至 `v11.0.8`，相较 v10 引入两项破坏性变更<sup>[[1]](#ref1-pnpm-v11)</sup>：
  1. `strictDepBuilds` 默认变为 `true`，且废弃 `onlyBuiltDependencies` / `neverBuiltDependencies` / `ignoredBuiltDependencies` / `ignoreDepScripts`，统一收敛为 `allowBuilds: { <pkg>: true|false }` map；
  2. **`package.json` 中的 `pnpm` 字段不再被读取**，所有 pnpm 配置（包括 `overrides`）必须迁移到 `pnpm-workspace.yaml`。
  仓库现有 `apps/negentropy-ui/package.json#pnpm.overrides`（含 `@ag-ui/client`、`uuid`、`postcss` 等 10 项 CVE / 兼容性修订）与 `apps/negentropy-wiki/package.json#pnpm.overrides`（`postcss>=8.5.10`）均位于已被废弃的位置；`negentropy-wiki/pnpm-workspace.yaml` 虽已声明 `allowBuilds`，但缺 `esbuild` 一项。
- **处理方式**：
  1. 在 `apps/negentropy-ui/pnpm-workspace.yaml`（新建）与 `apps/negentropy-wiki/pnpm-workspace.yaml`（补齐）中显式声明 `allowBuilds: { esbuild: true, sharp: true, unrs-resolver: true }`；
  2. 同步把两份 `package.json#pnpm.overrides` **完整迁移**到对应 `pnpm-workspace.yaml`（`negentropy-ui` 含 10 条安全 / 兼容性 override，`negentropy-wiki` 含 1 条 postcss override），随后删除 `package.json#pnpm` 字段；
  3. 还原迁移过程中产生的 `pnpm-lock.yaml` 副作用（曾因 overrides 失效短暂回退到 `@ag-ui/client@0.0.42` / `uuid@11.1.1` / `postcss@8.4.31`），通过 `git checkout` lockfile + 重新 `pnpm install` 验证 lockfile 零 diff、二次执行幂等返回 `Already up to date`。
- **后续防范**：
  1. **包管理器主版本升级遵循「同步迁移所有相关字段」纪律**：v11 的迁移不是单点改 `allowBuilds` 即可——必须把 `package.json#pnpm` 下所有子字段（`overrides` / `patchedDependencies` / `peerDependencyRules` / `packageExtensions` 等）一并迁移到 `pnpm-workspace.yaml`，否则会被 v11 静默忽略，破坏面隐性大于报错本身（错误能看见，但 overrides 失效只能在 lockfile diff 中察觉）；
  2. **优先验证 lockfile 是否产生非预期 diff**：每次包管理配置改动后，`git diff pnpm-lock.yaml` 必须复核——如果出现版本回退（例如旧版 `@ag-ui/client@0.0.42`、`uuid@11.1.1`），多半是 overrides 配置失效；
  3. **官方 codemod 可作为兜底**：pnpm 提供 `pnpx codemod run pnpm-v10-to-v11` 自动把 `package.json#pnpm` 迁移到 `pnpm-workspace.yaml`<sup>[[2]](#ref2-pnpm-migration)</sup>；手工迁移时务必逐项核对，不要遗漏 overrides；
  4. **monorepo 多 app 仓库需逐个 app 检查**：本次发现 `negentropy-wiki/pnpm-workspace.yaml` 早期已部分迁移但仍漏 `esbuild` 一项，证明零散的「部分迁移」会沉淀为新熵源——升级类工作应一次性完成全仓核对。
- **同类问题影响**：
  1. 任何依赖 `package.json#pnpm.<field>` 的脚本 / CI 检查 / 安全扫描脚手架在升级到 pnpm v11 之后都需要审视配置位置；
  2. Renovate / Dependabot 升级 pnpm 主版本的 PR 必须额外验证 `pnpm-workspace.yaml` 与 `package.json#pnpm` 的并存与权威性，否则升级后看似成功、实则 overrides 已失效；
  3. CI 中如使用 `pnpm install --frozen-lockfile`，配置失效只会反映在 lockfile 校验通过 / 失败两态——对 lockfile 已被旧版主分支锁定的场景（开发者本地侥幸通过、CI 重生成 lock 反而触发 diff），症状会延后暴露；
  4. CHANGELOG 应追加「依赖管理：迁移 pnpm 配置至 v11 规范」条目，与 [`apps/negentropy-ui/CHANGELOG.md`](../apps/negentropy-ui/CHANGELOG.md) / [`apps/negentropy-wiki/CHANGELOG.md`](../apps/negentropy-wiki/CHANGELOG.md) 现行结构对齐。

<a id="ref1-pnpm-v11"></a>[1] pnpm contributors, "pnpm 11.0," _pnpm Blog_, 2026. [Online]. Available: https://pnpm.io/blog/releases/11.0

<a id="ref2-pnpm-migration"></a>[2] pnpm contributors, "Migrating from v10 to v11," _pnpm Documentation_, 2026. [Online]. Available: https://pnpm.io/migration

---

<a id="I-077"></a>

## I-077：KG 构建 UI 卡死 5 分钟、后端日志 3 分钟无输出 + 全局连接池泄漏排查（2026-05-09）

- **表因**：用户在 `/knowledge/graph` 页对 `Harness Engineering`（chunk_count=849）点击「构建图谱」，UI 仅静态展示「正在构建...」，期间后端日志连续 3 分钟无任何输出，第 5 分钟前端报 `Upstream connection failed: TypeError: fetch failed`。后端日志同时伴随大量 `AsyncAdaptedQueuePool: garbage collector is trying to clean up non-checked-in connection` 警告。
- **根因**：
  1. **致命：连接池泄漏**。[`AgeGraphRepository._get_session`](../apps/negentropy/src/negentropy/knowledge/graph/repository.py) 在 `async with AsyncSessionLocal() as session: return session` 块内 return —— `async with` 立即退出，但 session 引用被外泄给调用方 `await session.execute()/commit()`，底层连接未归还。849 chunk × 多关系 ≈ 数千次泄漏后连接池耗尽，`update_build_run` / pagerank / community_detection / community_summary 等需要新连接的步骤全部 hang，构成「3 分钟无日志」。
  2. **进度反馈缺失**。[`graph/service.py`](../apps/negentropy/src/negentropy/knowledge/graph/service.py) 的 chunk 循环仅每批 batch（10 chunk × 3 并发，单批 30-60s）结束才上报 `progress_percent`；五个后置阶段（temporal/sync/pagerank/communities/summary）只有「完成」日志、没有「开始」日志；`update_build_run` 失败被 `except: pass` 静默吞掉。
  3. **前端阻塞 + 无 SSE 消费**。[`/knowledge/graph` page.tsx](../apps/negentropy-ui/app/knowledge/graph/page.tsx) 的 `buildKnowledgeGraph` 是阻塞式 POST；BFF 代理 [`_proxy.ts`](../apps/negentropy-ui/app/api/knowledge/_proxy.ts) 的 fetch 没有 `AbortController`/timeout，依赖 socket idle 超时；UI 只展示静态文案。后端虽然已有 [`/build-runs/latest/progress/stream`](../apps/negentropy/src/negentropy/knowledge/api.py) SSE 端点 + [`KgBuildProgressPill`](../apps/negentropy-ui/components/ui/KgBuildProgressPill.tsx) 组件，但 `/knowledge/graph` 页面未挂载，资产闲置。
  4. **LLM 无显式超时**。[`graph/extractors.py`](../apps/negentropy/src/negentropy/knowledge/graph/extractors.py) 中 `litellm.acompletion` 未传 `timeout`，单 chunk vendor hang 会拖死整个 `asyncio.gather`。
- **处理方式**：
  1. **修连接泄漏（P0 必修）**：把 `_get_session()` 改为 `@asynccontextmanager async def _session_scope()`；注入分支不接管生命周期、自建分支由 `async with AsyncSessionLocal()` 保证退出时归还连接。约 30 个调用点改造为 `async with self._session_scope() as session: ...`。
  2. **阶段化进度埋点（P0）**：service.py 新增 `emit_phase` 内联辅助 + 5 个后置阶段开始处的 `emit_phase` 调用（resolving/syncing/pagerank/communities/summaries）+ chunk 节流上报（每 5 chunk 或 ≥10s 取后到者，asyncio.Lock 保护）；`except: pass` 改为 `logger.warning("update_build_run_failed", ...)`；阶段元数据用 warnings JSONB 中的 `_phase` sentinel（与已有 `_metrics` 同型条目模式），**无需 alembic 迁移**。
  3. **LLM 双重超时（P0）**：`process_chunk` 用 `asyncio.wait_for(..., timeout=60)` 包裹 entity / relation extractor.extract；同时给 `LLMEntityExtractor` / `LLMRelationExtractor` 增加 `llm_timeout: float = 60.0` 参数并在 `litellm.acompletion(timeout=...)` 显式传入。
  4. **前端复用已有资产（P1）**：`/knowledge/graph` page.tsx 挂载 `<KgBuildProgressPill corpusId enqueued={building} />` 替代静态「正在构建...」；`KgBuildProgressPill` 扩展 `phase?` 字段 + `PHASE_LABEL` 中文映射（实体抽取中 / 实体消解中 / 一等公民同步中 / PageRank 计算中 / 社区检测中 / 社区摘要生成中）；SSE 端点 payload 增加 `phase` / `phase_detail` 字段，从 warnings 末尾解出最新 `_phase`。
  5. **BFF 显式超时（P1）**：[`_proxy.ts`](../apps/negentropy-ui/app/api/knowledge/_proxy.ts) 所有 `fetch` 增加 `signal: AbortSignal.timeout(timeoutMs)`；新增 `DEFAULT_PROXY_TIMEOUT_MS=30s` 与 `LONG_TASK_PROXY_TIMEOUT_MS=15min` 常量；KG `/graph/build` 路由调用方传长任务超时；`AbortError` 归类为 504 `KNOWLEDGE_UPSTREAM_TIMEOUT`，与 502 `KNOWLEDGE_UPSTREAM_ERROR` 区分。
  6. **顺手修性能次优（P2）**：[`engine/adapters/postgres/association_service.py`](../apps/negentropy/src/negentropy/engine/adapters/postgres/association_service.py) 中 `expand_multi_hop` / `expand_via_ppr` 把 `async with AsyncSessionLocal()` 提到外层循环之外（整段 BFS 共享同一只读 session）；后者额外加 `depth ≤ 5` 上限校验防御组合爆炸。
  7. **回归测试**：新增 `TestSessionScope::test_self_owned_session_returns_connection`（验证 N 次 enter/exit 配对）/ `_lifecycle_not_hijacked`（注入分支不被接管）/ `_releases_on_exception`（异常路径仍归还）；新增 `test_build_graph_emits_phase_milestones_in_order` / `_progress_percent_monotonically_increases` / `_strips_phase_entries_from_terminal_warnings` 三项 service 阶段化进度测试。
- **后续防范**：
  1. **anti-pattern：`async with AsyncSessionLocal() as s: return s` 永远不要写**。session 引用一旦越过 `async with` 边界，连接就泄漏；该模式应通过 PR review checklist + 后续可加自定义 ruff 规则拦截。受影响代码必须改为 `@asynccontextmanager` 工厂或让调用方显式 `async with`。
  2. **长任务必须配套进度反馈通道**：超过 30s 的服务端流程必须输出阶段化里程碑日志（不只是「完成」日志，「开始」日志同样关键）+ progress_percent 持续刷新 + SSE / 轮询接口暴露给前端。
  3. **`except: pass` 静默吞错的成本远高于 `logger.warning`**：本次正是因为 `update_build_run` 失败被吞，连接池耗尽症状被掩盖；今后所有 catch-all 必须打 warning。
  4. **vendor 调用必须显式 `timeout`**：litellm / httpx / boto3 等 client 默认无 client-level 超时，单次 hang 可拖死整个并发；新增 vendor 调用时必须显式传超时。
  5. **BFF 长连接 fetch 必须显式 `AbortSignal.timeout`**：Node fetch 默认依赖 OS TCP keepalive（数分钟），长任务用户体感「凭空 fetch failed」。区分 504 vs 502 让前端能精确地处理超时。
- **同类问题影响**：
  1. **全局连接管理排查结论**：已对 42 个使用 `AsyncSessionLocal()` 的文件完成 anti-pattern 排查，仅 `graph/repository.py` 一处真正的连接池泄漏；`engine/adapters/postgres/association_service.py` 两处「循环内反复建连」属性能次优（连接归还正确）已顺手优化；`core_block_service.py` 重试模式（最多 2 次循环）合规无需修改；其余 38 个文件包括 `knowledge/retrieval/repository.py`（`_session_factory()` 模式：返回 sessionmaker，调用方 `async with self._get_session_factory()() as db:`）全部合规。
  2. KG 构建之外的长任务（如 paper ingestion、内化 reflection）若已有进度上报但前端未消费 SSE，可参考本次「复用 KgBuildProgressPill + 阶段化 emit_phase」模式补齐。
  3. 其它通过 BFF 转发的长流程接口（如 import / export 等）也应统一接入 `LONG_TASK_PROXY_TIMEOUT_MS`，避免相似的 5 分钟 fetch failed 误导性错误。
- **评审补充修复（2026-05-09 第二轮）**：
  1. **失败终态 warnings 落库对称化**：原修复仅在成功分支通过 `_strip_phase_entries(build_warnings) + [{"_metrics": ...}]` 落 warnings，失败分支调用 `update_build_run` 未传 `warnings`，因 SQL `COALESCE(CAST(:warnings AS jsonb), warnings)` 会原样保留上一次 `emit_phase` 写入的 `_phase` 运行期标记，且丢失任何已累积的算法 warning。修复：把 `build_warnings` / `build_metrics` 提升到 try 之外初始化（防 UnboundLocalError），失败分支同样传入剥离 `_phase` 后的 warnings + 可选 `_metrics`（若已构造）。新增单测 `test_build_graph_failure_strips_phase_and_persists_warnings_on_early_exception` / `test_build_graph_failure_preserves_algorithm_warnings`。
  2. **Pill 挂载与 POST 在飞状态解耦**：原修复 `{building && corpusId && <KgBuildProgressPill .../>}` 将 Pill 挂载强绑定到 `building`，而 `handleBuild` 在 `finally` 里 `setBuilding(false)`——POST 因 BFF 15min 超时 abort 时 Pill 立即卸载、SSE 关闭，注释承诺的「SSE 仍会推送终态」实际无法被前端接收。修复：新增 `pillEnqueued` 状态（独立于 `building`）+ `pillSession` key，`KgBuildProgressPill` 新增 `onTerminal?(event)` 回调（延迟 `TERMINAL_DISPLAY_HOLD_MS = 4s` 触发，留终态展示窗口）；父组件在回调里 `setPillEnqueued(false)`，让 SSE 终态自驱卸载。新增 Pill 单测 `SSE 终态后通过 onTerminal 通知父组件` / `终态延迟回调中卸载组件不会泄漏 timer`。

---

<a id="I-078"></a>

## I-078：Langfuse Model Costs 视图把同一模型分裂成 3 行统计（2026-05-09）

- **表因**：Langfuse Dashboard 「Model costs」面板显示同一个 `gpt-5-mini` 被拆成三条独立行：`openai/gpt-5-mini`（76.02K tokens）/ `gpt-5-mini`（68.22K）/ `gpt-5-mini-2025-08-07`（6K），无法准确按模型聚合统计成本与用量。
- **根因**：
  1. **观测口径无归一化**。[`apps/negentropy/src/negentropy/model_names.py`](../apps/negentropy/src/negentropy/model_names.py) 的 `canonicalize_model_name()` 当前是「只 strip 空白」的近 no-op，未剥 `vendor/` 前缀、未剥日期/版本后缀、无别名映射。
  2. **三种写法源头不同**：(a) 默认 LLM `openai/gpt-5-mini` 由 [`config/model_resolver.py:32`](../apps/negentropy/src/negentropy/config/model_resolver.py) 定义，带 vendor 前缀；(b) KG 模块 `community_summarizer.py:275` / `extractors.py` / `global_search.py` 硬编码裸名 `gpt-4o-mini`；(c) OpenAI 服务端响应里 `response.model` 含具体版本日期 `gpt-5-mini-2025-08-07`，被 LiteLLM OTel callback 透传到 `gen_ai.response.model`。
  3. **Langfuse OTel 字段优先级**：`ai.response.model` > `gen_ai.response.model` > `gen_ai.request.model`；三键任一未归一化，Langfuse 都会按原值聚合到独立 cost 行。
  4. **设计耦合误区**：`canonicalize_model_name()` 不仅在观测链路被调用，还被 LiteLLM 调度链路使用（`build_full_model_name()`、`community_summarizer.py:74` 把 canonicalize 后的字符串存为 `self._model` 直接传给 `litellm.acompletion`）。如果让它剥 vendor 前缀，会破坏 LiteLLM 的供应商路由 —— 必须**正交分解**调度归一化与观测归一化。
- **处理方式**：
  1. **正交分解（P0）**：[`model_names.py`](../apps/negentropy/src/negentropy/model_names.py) 保留 `canonicalize_model_name()` / `pricing_lookup_model_name()` 现有契约不动；新增 `observability_model_name()`（裸名 + 剥日期 + 别名）与 `extract_vendor()`（vendor 单一事实源），**仅供 [`instrumentation.py`](../apps/negentropy/src/negentropy/instrumentation.py) 使用**。
  2. **`observability_model_name()` 算法**：四步幂等管线 = strip → 剥 `_VENDOR_PREFIXES`（外层一次，大小写不敏感，含 `openai/anthropic/gemini/vertex_ai/mistral/cohere/groq/deepseek/meta/ollama/azure/bedrock/together_ai/replicate/`）→ 剥日期后缀（白名单正则 `-\d{4}-\d{2}-\d{2}$` / `-\d{8}$`，避免误伤 `gpt-4o-mini` / `text-embedding-3-large`）→ 别名映射兜底（起步空表）。
  3. **`extract_vendor()` 算法**：原串带 `vendor/` 前缀优先；落空再用 `_VENDOR_FAMILY_PREFIXES` 按系族识别（`gpt-/o1-/o3-/o4-/chatgpt-/text-embedding- → openai`、`claude- → anthropic`、`gemini- → gemini`、`llama- → meta` 等）；全部落空返回 `None`，`gen_ai.system` 不写以避免污染未知值。
  4. **OTel 强制注入**：`instrumentation.py:_patched_set_attributes` 去掉 `if normalized != raw` 条件分支（同 key set_attribute 是覆盖语义），**无条件 override** `gen_ai.request.model` / `gen_ai.response.model` / `gen_ai.system` 为归一化后的裸名，并新增 `langfuse.observation.model.name`（Langfuse 私有强制覆盖键，胜过 `ai.response.model`）+ `gen_ai.original_model`（保留诊断字符串供 trace 详情排查具体版本）。
  5. **删除并行 vendor 表**：原 `instrumentation.py:29-67` 的 `_GENAI_SYSTEM_PREFIX_MAP` 与 `_detect_genai_system()` 整体删除，调用方改走 `extract_vendor()`，消除「两个并行前缀表」的 SoT 风险。
  6. **测试覆盖**：[`test_model_names.py`](../apps/negentropy/tests/unit_tests/config/test_model_names.py) 现有 7 测试全部保留并通过；新增 13 个测试覆盖前缀剥离 / 后缀剥离 / 联动场景 / 不误伤 / 幂等性 / 大小写不敏感 / 双层前缀 / vendor 提取与系族识别。[`test_instrumentation.py`](../apps/negentropy/tests/unit_tests/observability/test_instrumentation.py) 调整原 2 个断言为裸名期望，新增 `test_patch_normalizes_dated_response_model` / `test_patch_emits_vendor_for_bare_model` 两个覆盖。
- **评审补充修复（2026-05-09）**：
  1. **修复孤立测试**：[`test_genai_semconv.py`](../apps/negentropy/tests/unit_tests/engine/test_genai_semconv.py) 历史依赖 `instrumentation._detect_genai_system`，本 PR 已删除该函数，导致 `test_detect_genai_system_*` 收集阶段抛 `ImportError`。修复：测试改导 `negentropy.model_names.extract_vendor` 并重命名为 `test_extract_vendor_known_prefixes` / `test_extract_vendor_unknown_returns_none`，14 + 4 共 18 个参数化样本全部沿用，断言不变。
  2. **保留服务端实际版本诊断**：原实现仅写 `gen_ai.original_model = str(kwargs["model"])`（如 `openai/gpt-5-mini`），但服务端实际响应的具体版本（如 `gpt-5-mini-2025-08-07`）来自 `response_obj.model`，归一化后从 `gen_ai.response.model` 丢失。新增 `gen_ai.original_response_model`：仅当 `response_model` 与 `model` 不同（即归一化丢了信息）时上报，避免冗余。`test_patch_litellm_otel_cost_injects_cost_attributes` 补 `not in attributes` 断言，`test_patch_normalizes_dated_response_model` / `test_patch_emits_vendor_for_bare_model` 补 dated 期望。
- **后续防范**：
  1. **调度归一化与观测归一化必须正交**。任何「全局规范化」函数加新规则前先问：调用方是否横跨调度（LiteLLM `acompletion`、`build_full_model_name`、定价查表）与观测（OTel 上报、日志、监控）？若是，**必须**拆成两个函数 —— 一套契约不可同时承载两种用途。
  2. **OTel 同 key set_attribute 是覆盖语义**：写归一化值时不要先用 `if normalized != raw` 守卫，否则 alias map 之类的「等价不同名」映射会被跳过。
  3. **Langfuse 私有命名空间 `langfuse.observation.*` 是强制覆盖键**：当上游（如 Vercel AI SDK / LiteLLM）已经写了 `ai.response.model` / `gen_ai.response.model` 时，`langfuse.observation.model.name` 是收敛 Model Costs 视图到统一行的最后保险。
  4. **保留诊断信息**：归一化丢失版本号会让线上排查「实际调用的是哪个具体版本」变难，必须用 `gen_ai.original_model` 等额外字段保留原始字符串。
- **同类问题影响**：
  1. **Reranker 路径目前未启用，但已存在绕开 LiteLLM 的实现**。[`knowledge/retrieval/reranking.py`](../apps/negentropy/src/negentropy/knowledge/retrieval/reranking.py) 的 `LocalReranker`（`sentence_transformers.CrossEncoder.predict`）与 `APIReranker`（`httpx.AsyncClient.post` 直连 Cohere `https://api.cohere.ai/v1/rerank`）当前在 `KnowledgeService` 三个实例化点（`agents/tools/paper.py:68` / `perception.py:119` / `knowledge/api.py:226`）都未传 `reranker=`，默认 `NoopReranker()`，无实际模型调用。**未来一旦启用**，必须同步注入 OTel（`gen_ai.system` / `gen_ai.request.model` / `gen_ai.usage.*` 等）或切换到 `litellm.arerank()`（LiteLLM 1.83+ 已支持 Cohere/Voyage/Jina），否则会再次产生「未上报的模型调用」。
  2. **KG 模块硬编码 `gpt-4o-mini` 兜底与默认 LLM 不一致**（`extractors.py:124,482,862` / `community_summarizer.py:275` / `global_search.py:389`）。归一化方案兼容裸名，本次不修；后续应作为独立 PR 把兜底改为读 `get_fallback_llm_config()`，与 `openai/gpt-5-mini` 默认对齐。
  3. **Langfuse 历史已入库的旧分裂数据无法追溯改写**，新数据起聚合到统一行；用户在 Langfuse UI 可用过滤器并列对比新旧口径。
- **决策依据（IEEE 风格）**：
  - <a id="ref78-1"></a>[1] OpenTelemetry Authors, *Semantic Conventions for Generative AI*, v1.28+, "gen_ai.system / gen_ai.request.model / gen_ai.response.model," 2025. [Online]. Available: https://opentelemetry.io/docs/specs/semconv/gen-ai/
  - <a id="ref78-2"></a>[2] Langfuse, *OpenTelemetry Integration — Attribute Mapping*, "Model attribute precedence: ai.response.model > gen_ai.response.model > gen_ai.request.model; langfuse.observation.* override namespace," 2026. [Online]. Available: https://langfuse.com/integrations/native/opentelemetry
  - <a id="ref78-3"></a>[3] LiteLLM, *Langfuse OTEL Integration*, "litellm.success_callback = ['otel'] forwards via OTLP," 2026. [Online]. Available: https://docs.litellm.ai/docs/observability/langfuse_otel_integration
- **决策反转补丁（2026-05-21）**：
  1. **现象**：上述方案落地后，Langfuse Model Costs 视图仍同时出现 `gpt-5-mini`（裸名）与 `openai/gpt-5-mini`（带前缀）两行；`gpt-5-nano` 也以裸名独立成行。即 monkey-patch 之外仍有路径绕过归一化（或被 LiteLLM 原始 OTel callback 先行写入了带前缀的 `gen_ai.request.model`）。
  2. **新口径**：把观测路径输出形态由「裸名」**反转为 `vendor/model` 全名**（`openai/gpt-5-mini`、`anthropic/claude-3-5-sonnet`、`gemini/text-embedding-004` …）。核心论据：LiteLLM 调度路径必须收到 `vendor/` 前缀才能选择真实 API，因此带前缀的形态本就是系统中**唯一已知的全局权威形态**；把所有观测点都收敛到这个形态，比与 LiteLLM 原始 callback 在裸名形态上竞速覆盖更稳健。日期/版本后缀仍剥（`gpt-5-mini-2025-08-07` → `openai/gpt-5-mini`）。
  3. **算法变更**：`observability_model_name(name, *, vendor_hint=None)` 改为「拆 vendor + 裸名 → 剥日期 → 别名 → 拼回 vendor/bare」。`vendor_hint` 解决跨字段一致性：当 request `gemini/text-embedding-004` 与 response 裸名 `text-embedding-004` 共存时，把 request 侧 vendor 注入 response 归一化，避免家族前缀表把 `text-embedding-` 误识别成 `openai`。提取内部小工具 `_split_vendor_and_bare()` 统一拆分逻辑。
  4. **定价路径解耦**：`instrumentation._resolve_total_cost` 显式切到 `pricing_lookup_model_name(...)`（裸名查表），不再借观测函数；阅读时一眼能看出「定价 vs 观测」走两套不同的契约。
  5. **测试反转**：`test_model_names.py` / `test_instrumentation.py` / `test_genai_semconv.py` 中所有 `observability_model_name` / `gen_ai.{request,response}.model` / `langfuse.observation.model.name` 断言由裸名反转为 `vendor/model`；新增 `vendor_hint` 用例 + 「请求带前缀、响应裸名」跨字段一致性用例。
  6. **教训沉淀**：「把所有形态收敛到裸名」与「把所有形态收敛到 vendor/model」都满足 Single Source of Truth；选哪个要看**系统内已有的权威形态是什么**。在 LiteLLM 体系下，`vendor/model` 才是调度路径的硬约束，反向（剥前缀）需要主动改写多入口，更脆弱。

---

<a id="I-079"></a>

## I-079：KG Build Pill SSE→HTTP 轮询改造丢失发现期 grace + run_id 切换死循环（2026-05-11）

- **表因**：评审 commit `bda0b75e`（KG Build Progress SSE → HTTP Polling）发现两个等价回归：
  1. `ingest_paper` 返回 `kg_enqueued` 后，Pill 立刻挂载轮询新端点 `/build-runs/latest`，前端 `seenRunId` 锁到该 corpus 上一条 completed/failed 历史 run，触发 4s 后 onTerminal 卸载，**新 run 永不被跟踪**；
  2. `KgBuildProgressPill.tsx` 的 run_id 切换分支：`seenRunId` 已锁到 A、下次 poll 拿到不同 run_id=B 且 B 已是终态时，代码 `setTimeout(poll, delay); return;` 既不更新 `seenRunId` 也不调用 `stop`，**死循环停在 pending 直到组件卸载**。
- **根因**：
  1. 新 REST 端点 `get_latest_kg_build_run` 一律 `only_active=False`，丢失了 SSE 端点 `stream_latest_kg_build_progress` 在 [`api.py:3593`](../apps/negentropy/src/negentropy/knowledge/api.py) 显式实现的“发现期 grace”—— `only_active=run_id_seen is None` + 10s 等待窗。`enqueue_kg_build` 用 `asyncio.create_task` fire-and-forget，`ingest_paper` 返回时 `_run_kg_build_background` 尚未走到 `create_build_run`；此时 `only_active=False` 拿到的是该 corpus 历史最后一条终态 run。
  2. 客户端 run_id 切换分支注释“新 run 终态说明还没开始”与“终态=已结束”语义相反；该分支仅在“老锁定 + 新 run_id 已终态”时触发，逻辑上应当 `stop(payload)` 收口或刷新 `seenRunId` 让外层 `isTerminal` 收口，二者皆未发生。
- **处理方式**：
  1. **后端**：`get_latest_kg_build_run` 接受 `only_active: bool = Query(default=False)`；`only_active=True` 且 `record is None` 时返回 `{"status": "pending"}` 而非 `idle`，与 SSE 行为对齐。
  2. **客户端**：`KgBuildProgressPill` 增加 `DISCOVERY_GRACE_MS = 10_000` + `buildUrl()`，在 `seenRunId === null && Date.now() - mountedAt < DISCOVERY_GRACE_MS` 时附加 `?only_active=true`；run_id 一致性处理简化为“拿到 run_id 就更新 `seenRunId` 让外层 `isTerminal` 收口”，消除自旋分支。
  3. **测试**：补四条回归用例 — 发现期首轮带 `only_active=true` / 锁定后切到不带 / 超 grace 后切到不带 / 已锁定 run_id 收到新 run_id 终态正确收口。
- **后续防范**：
  1. 通信介质从 SSE 切换到 HTTP 轮询时，**必须**逐项审视原 SSE 在长连接内实现的状态机（发现期、run_id 锁、grace、idle 判定），不能假设“后端返回最新行”就语义等价；
  2. 凡“先 ack 入队、后写 DB 行”的 fire-and-forget 设计，前端轮询端点必须显式区分“尚未落库（pending）”与“无任何 run（idle）”两种语义，不可合并；
  3. 任何”拿到新 run_id 但状态异常”的客户端分支，结尾必须显式更新 lock 或调用 stop，不允许”仅 setTimeout 后 return”的自旋。
- **同类问题影响**：项目内其他从 SSE 退化为轮询的进度上报场景（Pipeline RUNNING 看门狗、Job watcher 等）需用同一清单复核；新增「fire-and-forget + 进度查询」端点时，应将 `only_active` 类参数作为契约一部分而非可选优化。

---

<a id="I-080"></a>

## I-080：KG Build Run 取消信号被状态机回写覆盖，UI 永卡 CANCELLING（2026-05-11）

- **表因**：`Knowledge → Pipelines` 点击取消 KG Build Run 后，Run 始终停留在 `CANCELLING` 状态，永不收敛到 `CANCELED`；后端处理是否真正中断也不可见。用户截图两条 runs 分别卡在 CANCELLING 2m42s 与 38m05s，远超已有 5-min watchdog 阈值，证明既非偶发也非”等一会就好”。
- **根因**：5 处 bug 共谋形成”取消信号被自家进度上报反复回写”的竞态环：
  1. **`update_build_run` SQL 无状态机守卫**（[`graph/repository.py`](../apps/negentropy/src/negentropy/knowledge/graph/repository.py)）：原 SQL `SET status = :status, completed_at = CASE WHEN :status IN (终态) THEN NOW() END WHERE id = :run_id`——`CASE` 无 `ELSE`，非终态写入直接把 `completed_at` 清零；且 `status` 无条件覆盖。取消 API 写入 `status='cancelling', completed_at=NOW()` 后，build task 下一次 `maybe_report_chunk_progress`（每 5 chunks / 10s）调用 `update_build_run(status='running', ...)` 直接把 `cancelling` 回滚为 `running`，watchdog 的 `WHERE status='cancelling'` 永远命中不到。
  2. **`asyncio.gather(return_exceptions=True)` 吞 `PipelineCancelled`**（[`graph/service.py`](../apps/negentropy/src/negentropy/knowledge/graph/service.py)）：`PipelineCancelled` 继承 `Exception`（刻意避开 `BaseException`），被打包进 results 后按”chunk 失败”计入 `failed_chunk_count` 静默吞没，批处理循环继续遍历剩余所有 batches。
  3. **`maybe_report_chunk_progress` 缺 cancel 守卫 + batches 之间缺 `is_cancelled` 检查**：与 Bug 1 联动，每 5 chunks/10s 就把 `cancelling` 改回 `running`。
  4. **`process_chunk` 内 `except (TimeoutError, Exception)` 误吞并重试 cancel**：浪费 1 次 LLM 调用窗口（最多 2 × 60s）。
  5. **Watchdog 间隔 300s + 阈值 5min（且重复注册）**：即便其他 bug 不存在，最坏兜底仍需 10 分钟；修复 Bug 1 后此处可缩紧。
- **处理方式**（5 项正交修复，主修 + 顺手清理）：
  1. **SQL 状态机守卫**：`update_build_run` SQL 加 `WHERE` 守卫——终态写入永远允许；非终态写入要求 `DB.status NOT IN (terminal, 'cancelling')`。`completed_at` CASE 加 `ELSE completed_at` 保留旧值。零行 UPDATE 走 `debug` 日志 `build_run_update_skipped_by_state_guard` 留观测线索。
  2. **批次循环显式 re-raise PipelineCancelled**：`gather` 返回后**第一遍**遍历 results 仅识别 `PipelineCancelled` 并 re-raise，**第二遍**才走 `failed_chunk_count` 路径；批次入口加 `if is_cancelled(run_id): raise PipelineCancelled(...)` 早退。
  3. **`process_chunk` retry 短路**：`except (TimeoutError, Exception) as exc: if isinstance(exc, PipelineCancelled): raise` 优先于 retry 判断。
  4. **`maybe_report_chunk_progress` cancel 守卫**：函数入口 `if is_cancelled(run_id): return`。
  5. **Watchdog 收紧 + 去重**：统一 watchdog `interval_seconds=300→60`，删除重复 `_kg_build_watchdog_tick` 注册；默认 `cancelling_threshold_minutes=5→2`。
- **验证证据**：
  - 单元测试 7 条（`TestUpdateBuildRunStateMachineGuard` ×4 + service 取消传播 ×3）全绿；
  - 相关回归测试 68 条全绿（`test_graph_repository` + `test_graph_service` + `test_pipeline_tracker_cancel` + `test_cancel_api`）。
- **后续防范**：
  1. **状态机迁移合法性**应在 SQL 层显式守护（Kleppmann DDIA §9.4：多写入路径必须通过 SQL 约束序列化迁移合法性，而非寄望每个 call-site 正确判断）；
  2. **协作式取消**检查点必须在所有 hot loop 入口铺设，且 `asyncio.gather(return_exceptions=True)` 后**第一遍**必须扫自定义 cancel 异常；
  3. **任何长任务的进度心跳**必须区分”非终态写入”（保留 `completed_at` 旧值）与”终态写入”（设 `NOW()`），既保留 cancel 时间锚，也让 watchdog 阈值真实反映”最后心跳”而非”启动时间”。
- **同类问题影响**：
  - KB 侧 `KnowledgeRunDao` 已通过条件 UPDATE + OCC 机制规避同型 race；KG 侧本次修复使两侧语义对齐；

---

<a id="I-081"></a>

## I-081：KG Build Dual-Write 因 SELECT/INSERT 列不一致触发事务级联崩溃（2026-05-12）

- **表因**：单次 KG Build（20 chunks）耗时 18 分钟，317 个实体仅同步 22 个、444 条关系同步 0 条，PageRank / Community / Summary 三个下游阶段全部 `*_skipped_empty_graph`。日志中 ~740 条 `Can't operate on closed transaction` warning 与 1 条 `UniqueViolationError`。
- **根因**（"第一块多米诺骨牌"+ 级联链路）：
  1. **根因**：[`entity_service.sync_entity_from_knowledge`](../apps/negentropy/src/negentropy/knowledge/graph/entity_service.py) 幂等 SELECT 使用 `(canonical_name, entity_type, corpus_id)` 三列匹配，而 UNIQUE 约束 `uq_kg_entity_corpus_name` 仅覆盖 `(corpus_id, canonical_name)` 两列。当同一 canonical_name（如 `claude.ai`）以不同 `entity_type` (`product` → `organization`) 先后出现，SELECT 查不到已有记录 → INSERT 触发 `UniqueViolationError` → SAVEPOINT 缺失 + `shared_session.begin()` 包裹整个 batch_sync → session 进入 closed-transaction 状态 → 后续 295 个实体 + 全部 444 条关系全部 "closed transaction" 级联失败。
  2. **放大器 1（Dual-Write 缺 SAVEPOINT 隔离）**：[`entity_service.batch_sync_from_graph_build`](../apps/negentropy/src/negentropy/knowledge/graph/entity_service.py) 逐条 try/except 但未用 `begin_nested()`，单条 IntegrityError 即崩整体事务。
  3. **放大器 2（LLM 退避策略与 Cloudflare 不匹配）**：[`extractors.py`](../apps/negentropy/src/negentropy/knowledge/graph/extractors.py) 固定 `asyncio.sleep(1.0)`。Cloudflare 120s Proxy Read Timeout 返回 524，应用层 1s 后立即重试连续撞墙，3 次重试浪费 ~360s。应用层超时设 300s > Cloudflare 120s 进一步保证每次都先被代理斩断。
  4. **放大器 3（实体提取低信噪比）**：LLM 提取了大量泛化术语（"CSS"、"JSON"、"agent"、"spec"、"app"）、日期（"Published Nov 26, 2025"）、URL、文件名（"claude-progress.txt"）、源码引用（"LevelEditor.tsx:892"）作为实体，污染图谱并提高 SAVEPOINT 冲突触发面。
  5. **可见性短板**：18 分钟构建中 chunk 处理无 INFO 级日志，仅 1 次 `chunk_batch_progress` 输出，用户/工程师感知不到正在做什么。
- **处理方式**（7 项正交修复，按依赖关系排序）：
  1. **根因修复（Issue 0）**：`sync_entity_from_knowledge` 的 SELECT 移除 `entity_type` 列条件，与 UNIQUE 约束对齐；命中已有记录时按 type_precedence（person > organization > location > product > event > concept > document > other）更新 `entity_type`。
  2. **SAVEPOINT 防御层（Issue 1）**：`batch_sync_from_graph_build` 中每条 entity/relation 操作包裹在 `async with db.begin_nested()` 中，单条失败仅回滚该 SAVEPOINT。
  3. **下游阶段 Session 状态恢复（Issue 2）**：`_execute_build` 在 PageRank / Community / Summary 三个阶段开始前各加 `if shared_session.in_transaction(): await shared_session.rollback()` 防御。
  4. **LLM 退避策略（Issue 3）**：抽出 `_compute_retry_backoff()` 统一函数 — 检测 524 / timeout 采用递增退避（30s, 60s, 90s, cap 120s + jitter），普通错误指数退避（cap 10s）。`KG_LLM_TIMEOUT_SECONDS` 默认 `300 → 110`（低于 Cloudflare 120s），让应用层先于代理斩断连接。
  5. **实体质量过滤（Issue 4）**：新增 `_GENERIC_ENTITY_STOPWORDS` frozenset + `is_noise_entity()` — 过滤泛化停用词、URL、日期字符串（regex）、文件名（扩展名 regex）、源码引用（`name:digits` regex）、过短（≤ 2）/ 过长（> 150）实体；strategy.py 的 `RegexEntityExtractor._is_valid_name` 复用同一函数。LLM prompt 显式约束"不提取 CSS / HTML / app / UI / 日期 / URL / 文件名"。
  6. **进度可见性（Issue 5）**：chunk_processing 起止日志升至 INFO 含 chunk_index / total_chunks / elapsed_ms / mode（5 种路径区分）；小批次（≤ 50 chunks）进度上报间隔 5s → 2s。
  7. **空社区降级（Issue 6）**：`CommunitySummarizer.summarize_communities` 当 community_entities 为空但实体表非空时，调用 `_load_all_entities()` 加载 Top-200（按 importance_score / confidence / mention_count）实体作为单一全局社区生成 level=0 摘要，确保 GraphRAG Global Search 仍有 query-focused 召回基线。
- **验证证据**：
  - 单元测试：`tests/unit_tests/knowledge/` 669 通过（仅 1 个 pre-existing `test_extraction_llm_plan` 失败与本次改动无关）；
  - 新增 SAVEPOINT 路径 fake session 支持（`conftest.py` 加 `begin_nested()`，`test_graph_entity_service.py` mock 对应行为）；
  - 静态：5 个修改源文件全部通过 `ast.parse` 校验。
- **后续防范**：
  1. **数据库幂等 SELECT 必须与 UNIQUE 约束的列集严格一致**：任何 "存在则更新，否则插入" 的应用层逻辑都要审视 SELECT 谓词列集是否完全等于（或更宽于）UNIQUE 约束列集，否则将产生"应用层未察觉但 DB 唯一约束触发"的悖论。
  2. **batch 处理的事务隔离必须用 SAVEPOINT 而非 try/except**：SQLAlchemy 的 `session.begin()` context manager 一旦内部抛异常进入 rollback 后，整个 session 进入 closed state，后续操作必失败。逐条 try/except 必须配合 `begin_nested()` 才能实现真正的错误隔离（Kleppmann DDIA §7.3 嵌套事务）。
  3. **跨网关的 timeout 设计必须先调研代理层超时**：Cloudflare 默认 100-120s Proxy Read Timeout 是隐式上界，应用层 timeout 必须 < 该值并配合 524 错误的指数退避策略，否则陷入"3 次重试 3 次撞墙"的死循环。
  4. **LLM 提取必须配合显式 stopword 过滤**：单靠 confidence 阈值不足以剔除泛化噪声（LLM 对 "CSS" 也会给 0.9 confidence），需要结合领域停用词 + 正则模式（日期 / URL / 文件名 / 源码引用）双层过滤。
- **同类问题影响**：
  - 任何使用 `db.add() + db.flush()` 风格的批量同步路径都需复核是否套用 `begin_nested()`；
  - 项目内其他依赖 LiteLLM 经 Cloudflare 代理调用的路径（如 embedding / chat completion）若 timeout > 110s 都存在 524 风险；
  - 任何对 `kg_entities` / `kg_relations` 表的多入口写入路径（如未来的 `merge_entities` / 外部 ingestion）都需复核 SELECT 谓词是否对齐 UNIQUE 约束。

---

<a id="I-082"></a>

## I-082：KG Build 管线七项级联缺陷端到端修复（2026-05-12）

- **表因**：一次 20-chunk 的 KG Build（corpus `43bacd7e-...`，~520s）日志中并发暴露 7 个相互独立的缺陷。名义结果 `entity_count=98 relation_count=152`、`status=completed`，但实际：
  - PageRank UPDATE 抛 `syntax error at or near "uuid"` → `importance_score` 全为 NULL；
  - Leiden 三次 `'leiden_communities' is not implemented by 'networkx' backend` → `community_count_by_level={}`；
  - Community Summary LLM 三次 `gpt-5 models … don't support temperature=0.3` → 1 个 fallback "global community" 摘要生成失败；
  - Embedding 上游 `400 request body doesn't contain valid prompts` → 社区摘要无 embedding + Graph Search 退化到关键字模式；
  - 三个并发 chunk 同时 log `chunk_index=1` / `=11` → 观测性失真；
  - extracting 阶段 `build_run_updated entity_count=0 relation_count=0` 持续 8 分钟 → UI 进度 80% 但计数恒为 0；
  - `kg_first_class_sync relations_synced=152` 与最终 `graph_loaded edge_count=143` 不一致 → 9 条关系神秘消失。
- **根因**（按缺陷编号正交分解）：
  1. **PageRank/Community UPDATE SQL**：[`graph_algorithms.py:142-158`](../apps/negentropy/src/negentropy/knowledge/graph/graph_algorithms.py) 与同文件 `compute_communities` 共用 `FROM (VALUES …) AS v(eid uuid, score float)` 内联类型声明 — **PostgreSQL 不接受 AS 子句内联类型**，应改为占位符级 `CAST(:p AS uuid)` 显式转型。
  2. **Leiden 后端误用**：NetworkX 3.x 的 `nx.community.leiden_communities` 是 dispatch wrapper — **不会自动派发到 leidenalg backend**，调用时反而抛 `NotImplementedError`。必须经由 `igraph + leidenalg.find_partition` 直连。
  3. **drop_params 未透传**：[`extractors.py::call_llm_with_retry`](../apps/negentropy/src/negentropy/knowledge/graph/extractors.py) 自构建 `kwargs` 但既未读取 `resolve_llm_config()` 返回的 `drop_params=True`，也未全局设置 `litellm.drop_params`。导致 `temperature=0.3` 经过 gpt-5 系列触发 `UnsupportedParamsError`。
  4. **Embedding 上游 400**：本地 Gemini 翻译代理（`localhost:3392` / `NATIVE_GEMINI_BASE_URL`）对 `:batchEmbedContents` 兼容不全 — **同 I-020 / I-026 同型**；代码侧无 actionable hint，运维难以快速定位环境问题。
  5. **chunk_index 并发竞态**：[`service.py::process_chunk`](../apps/negentropy/src/negentropy/knowledge/graph/service.py) 内 `chunks_processed + 1` 非原子读，semaphore 限 3 并发同读 0/10 → log 中 3 条 `chunk_index=1` 同时出现。观测性 bug。
  6. **extracting 阶段计数静默**：`maybe_report_chunk_progress` 仅更新 `progress_percent`，未把 `len(all_entities) / len(all_relations)` 累计同步到 `build_run`；resolving 阶段才补 132/152。
  7. **relations_synced 计数虚高**：[`entity_service.sync_relation`](../apps/negentropy/src/negentropy/knowledge/graph/entity_service.py) 在端点缺失 / 重复三元组时 **silent return**（非 raise），caller `try: … relations_synced += 1` 把跳过当成功。152 → 143 静默丢失 9 条关系长期不可观测（日志级别 `debug`）。
- **处理方式**（7 项最小干预正交修复，提交 949d77e1）：
  1. **PageRank/Community SQL**：[`graph_algorithms.py:142-160`、`368-384`](../apps/negentropy/src/negentropy/knowledge/graph/graph_algorithms.py) 改为 `CAST(:eid_n AS uuid)` / `CAST(:cid AS uuid)` 占位符级显式 cast；AS 子句仅声明列名。同型扫荡覆盖两处。
  2. **Leiden 直连**：[`graph_algorithms.py:34-89`](../apps/negentropy/src/negentropy/knowledge/graph/graph_algorithms.py) 增 `_run_leiden()` 经由 `igraph + leidenalg.RBConfigurationVertexPartition`；`compute_communities` 替换原 dispatch wrapper 调用；首层 Leiden 失败一次性降级到 Louvain，避免多 resolution 重复触发同型错误。[`pyproject.toml`](../apps/negentropy/pyproject.toml) 追加 `igraph>=0.11` hard dep（与 `leidenalg>=0.10` 协同）。
  3. **drop_params 透传**：[`extractors.py:285-340`](../apps/negentropy/src/negentropy/knowledge/graph/extractors.py) `call_llm_with_retry` 增可选参数 `extra_kwargs: dict`，幂等设置 `litellm.drop_params = True`，按 `_PROTECTED_KEYS = {"model","messages","temperature","timeout","num_retries","max_retries","max_tokens"}` 过滤外部覆盖；[`community_summarizer.py::_call_llm`](../apps/negentropy/src/negentropy/knowledge/graph/community_summarizer.py) 解析 `resolve_llm_config()` 后透传 `extra_kwargs`（caller 显式指定 model 时仅保留 `drop_params` 字段避免凭证错配）。
  4. **Embedding hint**：[`embedding.py::_build_embedding_failure_hint`](../apps/negentropy/src/negentropy/knowledge/ingestion/embedding.py) 检测已知"invalid prompts"模式 → 输出含 `NATIVE_GEMINI_BASE_URL` / 切换 openai embedding 建议的 actionable hint，写入 `embedding_request_failed` / `batch_embedding_request_failed` 结构化日志的 `hint` 字段。
  5. **chunk_index 预分配**：[`service.py:824-832`](../apps/negentropy/src/negentropy/knowledge/graph/service.py) 在批次调度时 `enumerate(batch)` 注入 1-based 全局序号 `i + offset + 1`；`process_chunk(chunk_index: int)` 签名增加该参数，消除并发竞态。
  6. **extracting 累计计数**：[`service.py::maybe_report_chunk_progress`](../apps/negentropy/src/negentropy/knowledge/graph/service.py) 同步落 `entity_count=len(all_entities) / relation_count=len(all_relations)`；`chunk_batch_progress` 结构化日志同步输出 `total_entities / total_relations`。
  7. **sync_relation 返回 bool**：[`entity_service.sync_relation`](../apps/negentropy/src/negentropy/knowledge/graph/entity_service.py) 改返回 `bool`（True=新插入，False=跳过）；端点缺失日志级别 `debug → warning`；[`batch_sync_from_graph_build`](../apps/negentropy/src/negentropy/knowledge/graph/entity_service.py) 按返回值累加 `relations_created / relations_skipped / relations_failed`（同样 `entities_created / entities_updated / entities_failed`），日志与返回 dict 同步透出新字段。`sync_entity_from_knowledge` 同型修改。
- **验证证据**：
  - 新增 `tests/unit_tests/knowledge/test_kg_build_pipeline_fixes.py` 9 条 UT 锁定 7 项修复契约（PageRank SQL CAST / Leiden via leidenalg / drop_params 透传 / Embedding hint / sync_relation bool 返回）；
  - `tests/unit_tests/knowledge/test_kg_entity_service_unit.py` 与 `test_graph_entity_service.py` 三条既有 UT 升级 — 之前实为"silent assertion of bug"（把跳过当成功），现校正为 `relations_synced=0 + relations_skipped=2`；
  - `uv run pytest tests/unit_tests/knowledge` 678 通过（1 pre-existing 失败 `test_extraction_llm_plan` 与本次无关）；`uv run ruff check` 全绿；
  - 浏览器实机验证按 Browser Validation Protocol 在用户主 profile 完成；端到端 KG Build 后 SQL `SELECT importance_score, community_id FROM kg_entities WHERE corpus_id=...` 非 NULL、`SELECT level, community_id FROM kg_community_summaries` 多条非空摘要、`kg_first_class_sync relations_synced` 与 `graph_loaded edge_count` 数值一致（差额由 `relations_skipped` 明示）。
- **后续防范**（跨上下文准则）：
  1. **PostgreSQL UPDATE-FROM-VALUES 范式**：批量 UPSERT/UPDATE 一律采用占位符级 `CAST(:p AS type)`，禁用 `AS v(col type)` 内联类型 — 后者在 asyncpg / psycopg3 / pg-protocol bridge 多驱动行为不一致。
  2. **NetworkX 3.x dispatch wrapper 边界**：调用 `nx.community.*` 前必须确认是否为 dispatch wrapper（隐式 backend 派发会以 `NotImplementedError` 形式出现而非明确 `ImportError`）。Leiden / Modularity 类算法一律走 `igraph + leidenalg` / `cdlib` 直连。
  3. **LiteLLM 入口 drop_params 强制兜底**：所有 `litellm.acompletion / aembedding` 入口必须传 `drop_params=True` 或进程级 `litellm.drop_params = True`。`call_llm_with_retry` 已统一注入，新增 LLM 调用入口应复用本函数。
  4. **Silent return = silent data loss**：服务层任何"幂等跳过"必须以返回值或专属计数器外露；调用方按返回值累加 `success/skip/fail`，禁用"未抛异常 = 成功"语义。
  5. **Phase-level cumulative reporting**：节流上报路径除 progress 外，业务计数必须同步落库；UI 应避免"进度走 80% 但计数为 0"的反直觉体验。
- **同类问题影响**：
  - `apps/negentropy/src/negentropy/knowledge/graph/` 全部 SQL 中的 `VALUES … AS v(col type)` 已扫荡（仅 PageRank、Communities 两处，全部修复）；未来新增类似 UPDATE-FROM-VALUES 路径需复核同型缺陷；
  - 其他 `nx.community.*` 高层 API 调用入口（如未来引入 `nx.community.label_propagation_communities`、`nx.community.greedy_modularity_communities` 等）需确认是否同样依赖 dispatch backend；
  - 任何 service 层"幂等跳过"（如 `merge_entities` / `dedupe_relations` / `upsert_*`）需复核是否区分返回值 / 计数器；调用方计数若依赖"未抛异常"语义，需同步重构。

---

<a id="I-083"></a>

## I-083：KG 3D 引擎节点标签带边框 + 小节点标签嵌入球体（2026-05-12）

- **表因**：Knowledge Graph 3D 引擎下，节点标签呈现两处视觉缺陷：(a) 每个标签外围有可见矩形边框 + 背景盒，与 2D 引擎的纯文字风格不一致；(b) 低 importance（小球）节点的标签文字嵌入球体内部，被球面遮蔽。
- **根因**（正交分解）：
  1. **边框/背景源自显式配置**：[`GraphCanvas3D.tsx::getNodeThreeObject`](../apps/negentropy-ui/app/knowledge/graph/_components/GraphCanvas3D.tsx) 第 177-198 行配置 `sprite.borderWidth = 0.5`、`sprite.borderRadius = 2` 与不透明 `backgroundColor`，是上一次"标签被球体遮挡"修复（commit `dd1a6c85`）为强化视觉边界引入的副作用，与 2D 引擎纯文字范式相悖；
  2. **位置公式错把 volume 当作 radius**：原 `sprite.position.set(0, effectiveVal + 3, 0)` 把 `val`（即 `nodeRadius3D(importance)` 返回值 ∈ [2, 8]）直接当作球体**半径**使用 — 但 `react-force-graph-3d` 将 `nodeVal` 视为**体积量**，实际渲染半径为 `Math.cbrt(val) * nodeRelSize`（`nodeRelSize` 默认 4）。当 `val=2` 时实际半径 ≈ 5.04 而 sprite 中心 y=5，导致 sprite 整体落入球体内部。
- **处理方式**（最小干预单文件修复）：
  1. **去边框去背景**：[`GraphCanvas3D.tsx`](../apps/negentropy-ui/app/knowledge/graph/_components/GraphCanvas3D.tsx) 内 `sprite.borderWidth = 0`、`sprite.backgroundColor = "rgba(0,0,0,0)"`、`sprite.padding = 0`；文字色提升对比度（dark `#f4f4f5` zinc-100 / light `#18181b` zinc-900），与 [`ForceGraphCanvas.tsx`](../apps/negentropy-ui/app/knowledge/graph/_components/ForceGraphCanvas.tsx) 2D 引擎对比层级对齐；
  2. **位置公式按实际半径计算**：模块作用域新增常量 `NODE_REL_SIZE = 4`（与 `<ForceGraph3D>` 默认值同步）、`LABEL_GAP = 1.5`；位置改为 `sprite.position.set(0, Math.cbrt(effectiveVal) * NODE_REL_SIZE + sprite.textHeight / 2 + LABEL_GAP, 0)`，即「球体真实半径 + 半个文字高 + 视觉间隙」；
  3. **保留 dd1a6c85 引入的深度修复**：`material.depthWrite = false` + `renderOrder = 999` 不动，标签穿透其他球体始终可见。
- **验证证据**：
  - `pnpm --filter negentropy-ui typecheck` 通过；`pnpm --filter negentropy-ui lint --max-warnings=0` 通过；
  - 浏览器 `evaluate_script` 复刻完整公式校验：对 `importance ∈ {0, 0.5, 1.0}` × `selected ∈ {false, true}` 共 6 + 1 默认值组合，标签底边距球面恒为 1.5 单位，所有情形下**无嵌入**。最小节点（val=2）实际半径 5.04，标签 y=8.04，底边 6.54；最大选中节点（val=12）半径 9.16，y=12.16，底边 10.66；
  - 用户生产服务器运行 standalone build 且正在构建语料库 KG，为避免破坏会话不进行强制重启 — 最终像素级视觉确认在下次 dev/build 周期完成。
- **后续防范**：
  1. **三方库参数语义边界**：`react-force-graph-3d` 的 `nodeVal` 是**体积量**而非半径，类似 `d3.scaleSqrt / scaleCbrt` 量纲转换；任何后续依赖球体实际几何的渲染（如标签、晕圈、ray hit area）必须经 `Math.cbrt(val) * nodeRelSize` 换算，禁止把 `val` 字面理解为半径；
  2. **跨引擎视觉一致性约束**：5 种图谱引擎（2D Force / 3D / Sigma / Cytoscape / Cosmograph）应共享同一套「标签风格」契约 — 默认纯文字、可读对比度、必要时启用深度排序。引入背景/边框需有明确理由且全引擎同步；
  3. **修复回归隐患**：本次修复回退 dd1a6c85 引入的 `borderWidth/borderRadius/backgroundColor` 部分但保留其深度排序部分。后续若再次需要为 3D 标签加视觉强化（如选中态高亮），应优先考虑文字加粗/放大/颜色，而非回退背景盒。
- **同类问题影响**：
  - 其他依赖 `nodeVal` 派生几何的代码位（如 `ForceGraphCanvas.tsx` 中 `node.x! + size` 这类基于 `size` 直接做空间计算的逻辑）已正确使用 radius 量纲，无需改动；
  - Sigma / Cytoscape 引擎使用自有 size 体系，未受影响；
  - 若未来引入 4D / WebGPU 引擎实现，需复核其 size 参数语义并同步修正本类公式。

---

<a id="I-084"></a>

## I-084：Interface / Models 模态框窄长 + 缺少 Embedding 模型连通性自检（2026-05-12）

- **表因**：[`apps/negentropy-ui/app/interface/models/page.tsx`](../apps/negentropy-ui/app/interface/models/page.tsx) 中 OpenAI / Gemini / Anthropic 三个 vendor 共用的 Setup/Edit 模态框被固定为 `max-w-md`（~448px），宽屏下显得拥挤、Registered Models 行的多个 badge 容易折行；同时整套 Model 管理界面仅有 LLM Ping 端点（`POST /interface/models/ping` → `litellm.acompletion`），新增 Embedding 模型后只能等到 Corpus Ingest 触发首次向量化时才能验证 vendor / api_base / api_key 是否生效。
- **根因**：
  1. 模态框宽度选型偏窄（早期 LLM-only 时期遗留），未随「Registered Models 多 badge + Test Connectivity 子区」迭代同步扩容；
  2. Test Connectivity 子卡片只承载 LLM 维度的「文字往返」回包，未抽象出与 model_type 正交的「最小动作」契约，导致 Embedding 维度没有可复用的注入点；
  3. 后端 `_ping_llm` 与 `knowledge/ingestion/embedding.py` 各自实现 litellm 调用，前者 60s 超时 + 单次调用、后者 30s 超时 + 3× 指数退避——两套语义共存但缺一个面向交互验证的中间形态。
- **处理方式**：
  1. **模态框加宽**：`max-w-md → max-w-4xl` + `max-h-[90vh] overflow-y-auto`，单文件 [`page.tsx:570`](../apps/negentropy-ui/app/interface/models/page.tsx) 单点修改；API Key 与 Base URL `<input>` 加 `max-w-2xl` 防止在 896px 容器内被拉得过长；
  2. **Test Connectivity 卡片 2 列化**：将 Ping 子组与新增的 Test Embedding 子组并排（`grid grid-cols-1 md:grid-cols-2 gap-4 items-start`）；Anthropic 没有官方 Embedding API → 通过 `VendorSetupItem.embeddingPingModelPlaceholder?: string` 控制是否渲染该子组，Anthropic 设为 undefined 时整组隐藏，网格自动退化为单列；
  3. **新增后端端点 `/interface/models/ping-embedding`**：[`apps/negentropy/src/negentropy/interface/models_api.py`](../apps/negentropy/src/negentropy/interface/models_api.py) 内增加 `ModelEmbedPingRequest`（含 `text: str = Field(..., min_length=1, max_length=2000)`）+ `ping_embedding_model` 路由 + `_ping_embedding` 函数。`_ping_embedding` 与 `_ping_llm` **同源不同代**——固定 60s 超时、单次调用（`num_retries=0`）、复用 `normalize_api_base_for_litellm`，返回 `{status, message, dimensions, preview[:4], latency_ms}`；
  4. **错误分类增强**：复用 [`embedding.py::_build_embedding_failure_hint`](../apps/negentropy/src/negentropy/knowledge/ingestion/embedding.py) 中识别本地 Gemini 翻译代理对 `:batchEmbedContents` 不兼容的字面量「doesn't contain valid prompts」，作为 Test Embedding 失败时的专属诊断 hint 优先匹配；
  5. **Next.js 代理**：新建 [`app/api/interface/models/ping-embedding/route.ts`](../apps/negentropy-ui/app/api/interface/models/ping-embedding/route.ts)，完全镜像现有 `ping/route.ts`，仅替换上游路径，保证 buildAuthHeaders / cache no-store / 502 fallthrough 行为一致；
  6. **前端状态隔离**：`openVendorSetup` / `closeVendorDialog` 同步重置 `vendorEmbedModel` / `vendorEmbedText` / `vendorEmbedResult`，避免「OpenAI Test 成功 → 切换 Anthropic → 再回 OpenAI」时残留前一次绿色 OK 框；
  7. **审慎边界**：刻意 **不复用** `embedding.py` 的 `_call_with_retry`（3× 指数退避）——交互式管理操作应快速失败而非让管理员等待数十秒；刻意 **不抽公共模块** 容纳 `_extract_upstream_text` / `_build_embedding_failure_hint`，本次只在 `models_api.py` 内联约 10 行 hint 检测，避免本 PR 牵涉 `knowledge/ingestion/` 路径。
- **验证证据**：
  - `pnpm --filter negentropy-ui typecheck` / `lint --max-warnings=0` 通过；
  - `uv run ruff check src/negentropy/interface/models_api.py` 通过；
  - 新增单元测试 [`tests/unit_tests/interface/test_models_ping_embedding.py`](../apps/negentropy/tests/unit_tests/interface/test_models_ping_embedding.py) 6 个用例全过：对象/dict 响应回退、Gemini 官方域名归一化、OpenAI 自建网关 `/v1` 补齐、`drop_params` / `num_retries=0` / 无 `max_tokens` 注入校验、空 data / 缺 embedding 字段错误返回；
  - 现有 `test_models_ping.py` 5 个用例零回归；
  - **未完成项（透明披露）**：浏览器端到端验证因当前登录用户 (`cm.huang@aftership.com`) 在 `user_states.state.roles` 中未持久化 admin 角色而被前端 `useEffect → router.replace("/interface")` 重定向拦截，无法在不修改访问控制（违反 safety 规则）的前提下进入 Models 页面截图。前端日志结构通过 `pnpm typecheck` + ESLint 严格模式校验后**不可能**存在 JSX 语法或类型错误，但像素级 layout 验证遗留给用户在自己具备 admin 角色的会话中完成。
- **后续防范**：
  1. **管理面板验证矩阵**：所有新增 admin-only 端点应同时落地至少一组「litellm 调用桩 + 状态机回归测试」，杜绝「依赖前端浏览器 + 真实凭证」的单一验证路径；
  2. **模态框宽度纪律**：Tailwind 容器宽度选项（`md/lg/xl/2xl/3xl/4xl/5xl/6xl/7xl`）应按内容密度评估，单纯 form 表单 `md`、表单+列表 `2xl`、表单+多区+列表 `4xl`。引入新区前先评估是否需要扩容，避免后期补救；
  3. **凭证回退链可观测性**：`api_key_source` 字段（`payload / db / env`）已沉淀进 `model_ping_start` / `model_embed_ping_start` 日志键，运维定位「明明配了 key 还报 401」类问题时优先看这一字段；
  4. **dev 角色入口**：考虑提供一个无需手改 DB 的「dev-only 临时 admin 角色」机制（环境变量 `NEGENTROPY_DEV_ADMIN_EMAILS` 之类），方便后续 Agent / E2E 在不触碰生产语义的访问控制变更下完成验证。
- **同类问题影响**：
  - SubAgent / MCP / Skills / Tools 等 Interface 子页面的 Setup 模态框若日后承载多维度子动作（如「Test Tool」「Test Skill 执行」），可复用本次「Test Connectivity 卡片内 grid 多子组 + 可选子组通过 placeholder 字段控制是否渲染」的范式；
  - `litellm.aembedding` 的桩化测试范式（对象响应 + dict 响应两条回退路径同测）对未来任何 embedding 相关功能（如「Test Rerank」）均可作为参考模板；
  - Anthropic 这种「缺失原生 capability」的供应商在 UI 上应统一采用「不渲染对应子组」而非「渲染但 disable」的处理，避免诱导用户填表后被告知不支持的二次挫败。

---

<a id="I-085"></a>

## I-085：KG 构建管线四项级联缺陷：事务冲突、关系端点 45% 流失、日志双身份、retry_after 失尊（2026-05-13）

- **表因**：一次完整 KG 构建（20 chunks，6.5 分钟）日志暴露多处缺陷：① 终态被降级为 `completed_with_errors`，warning `community_summary_failed error=A transaction is already begun on this Session.`；② 75 条原始关系经 resolving 阶段后 34 条端点 unresolved（45% 流失），日志聚集出现 `entity:57cff7c895...` 等 32-hex hash ref（出现 15 次同一目标）；③ `build_run_updated` 日志 `run_id=f3c60faa-...` 与外层 `run_id=build-5ac15262-...` 双身份割裂；④ Cloudflare 502 错误返回 `retry_after: 60` 但 `_compute_retry_backoff` 仅按指数退避 1.1s 立刻重试。
- **根因**：
  1. **事务双管理**：[`apps/negentropy/src/negentropy/knowledge/graph/service.py`](../apps/negentropy/src/negentropy/knowledge/graph/service.py) B3 阶段在 try 块内对 `shared_session` 直接 `execute(SELECT FROM corpus)` 隐式 auto-begin 了事务；紧随的 `async with shared_session.begin():` 触发 SQLAlchemy 2.x `InvalidRequestError`。二阶问题：[`community_summarizer.py`](../apps/negentropy/src/negentropy/knowledge/graph/community_summarizer.py) 三处 `await db.commit()` 与外层 `begin()` 形成双重事务，违反"事务边界单一来源"。
  2. **id 映射断链**：[`entity_resolver.py:ResolutionResult`](../apps/negentropy/src/negentropy/knowledge/graph/entity_resolver.py) 仅暴露 `merge_map: dict[str, str]`（label→label），无 id 维度；service.py:937 的 `id_to_label` 仅覆盖存留实体。extractors 将 `GraphEdge.source/target` 设为 SHA256 哈希 id（`entity:<32-hex>`），关系端点经 resolver 后引用被合并实体 hash 时 `_resolve_ref` 链 4 层查找均 miss。**更深的二阶缺陷**：`_ann_stage` 只返回 `set[int]`、不维护任何 merge_map，使得 ANN 命中 DB 既有实体（survivor 是 DB UUID、不在 new_entities 中）的场景 100% 落入 unresolved（修复前未爆发是因为该路径触发量低）。
  3. **日志字段语义割裂**：`kg_build_runs` 表存在两个标识 `id`（UUID PK）+ `run_id`（VARCHAR `build-<hex>-<ts>` 人类可读），[`repository.py:1885-1891`](../apps/negentropy/src/negentropy/knowledge/graph/repository.py) 的 `build_run_updated` 日志字段名是 `run_id` 但传值是 UUID PK 字符串化，与 `build_run_created` 日志中 `run_id=人类可读字符串` 跨条目语义不一致。
  4. **502 误退避**：[`extractors.py:_compute_retry_backoff`](../apps/negentropy/src/negentropy/knowledge/graph/extractors.py) 仅识别"网关超时（524/timeout）"与"普通错误"两类，未解析错误体中的 `retry_after` 字段（JSON body 或 HTTP header），Cloudflare 502 + 显式 60s 建议被指数退避 1.1s 覆盖。
- **处理方式**：
  1. **B3 事务剥离**：service.py B3 阶段使用独立 `AsyncSessionLocal()` 创建专用会话（与 emit_phase 通过 `_session_scope()` 走独立 session 同模式）：corpus 配置查询 + summarizer 调用全部走该独立会话，shared_session 不再涉入；summarizer 内部三处 `db.commit()` 全部移除，由独立 session 出口统一 commit / 异常 rollback。
  2. **id_merge_map 上升为一等返回值**：`ResolutionResult` 新增 `id_merge_map: dict[str, str]` 字段；Stage 1 (Exact) / Stage 1.5 (Token) / Stage 2 (ANN) 三阶段同步维护，特别是 `_ann_stage` 签名变更为 `tuple[set[int], dict[str, str]]`，在命中 DB 既有实体时记录 `entity.id → str(similar_db_id)`；`resolve()` 末尾调用新增工具函数 `_flatten_chain` 展平 label / id 两条链路的传递映射（A→B→C ⇒ A→C, B→C）。service.py:927-998 重写 `_resolve_ref`：优先级 ID 直查 → 已是存留 id 原值返回 → 标签级 fallback；删除"32 位 hex hash unresolved"专属分支（已被 id_merge_map 覆盖）。
  3. **日志双字段**：[`repository.py:update_build_run`](../apps/negentropy/src/negentropy/knowledge/graph/repository.py) 与抽象基类同步增加可选参数 `human_run_id: str | None = None`，`build_run_updated` / `build_run_update_skipped_by_state_guard` / `build_run_created` 三处日志统一输出 `run_uuid=<DB PK> + run_id=<人类可读>` 双字段；service.py 所有调用点（emit_phase、extracting progress、final update、cancel、failed）传入 `human_run_id=run_id`。
  4. **retry_after 解析**：新增 `_extract_retry_after_seconds(error_str)` 同时支持 JSON body（`'retry_after': N`）和 HTTP header（`Retry-After: N`）；`_compute_retry_backoff` 仅在错误命中 `_TRANSIENT_PROVIDER_HINTS`（502/503/429/bad gateway/rate limit/too many requests）时启用；叠加 floor（≥ 默认指数退避防反向加速）与 cap（≤ 120s 防超长阻塞）+ jitter 防羊群。
- **验证证据**：
  - 单元测试：新增 [`test_extractors_retry_backoff.py`](../apps/negentropy/tests/unit_tests/knowledge/test_extractors_retry_backoff.py) 18 个用例（JSON / HTTP header 解析、502+retry_after 尊重、429 cap 至 120s、retry_after=1 不加速、400 非瞬时故障不被错误延长、524 优先级高于 retry_after）；新增 [`test_entity_resolver.py::TestEntityResolverIdMergeMap`](../apps/negentropy/tests/unit_tests/knowledge/test_entity_resolver.py) 6 个用例（Exact / Token / ANN 三 stage 各自 id 映射 + ANN→DB UUID 跨表 + 多跳传递链展平 + 空输入 / 无合并空字典）；新增 `TestFlattenChain` 5 个用例（单跳/二跳/三跳/环路防御/空字典）；适配既有 `test_resolve_ref.py` 结构断言（`id_merge_map` 引用 + 移除 `relation_endpoint_hash_unresolved`）与 `test_entity_resolver_token_overlap.py` 3-tuple 解包；
  - 范围覆盖：affected 7 个测试文件 158 项断言全过；KG 单元测试目录 788/788 通过（pre-existing 单个 `test_extraction_llm_plan.py::test_build_llm_invocation_plan_returns_none_when_serialization_fails` 失败与本次修复完全无关，git stash 已验证）；
  - **修复指标对比**：
    - `unresolved_endpoints` / `raw_count`：日志中 34/75 ≈ 45% → 预期 < 5%（id_merge_map 直查命中率）；
    - `community_summary_failed` 警告：1 次 → 0 次；
    - 终态 `status`：`completed_with_errors` → `completed`；
    - `build_run_updated` 字段一致性：单字段 `run_id=UUID` → 双字段 `run_uuid` + `run_id`；
    - **未完成项（透明披露）**：端到端浏览器回归遵循 browser-validation 协议 需用户在自有 Chrome 主 profile 操作真实语料库 corpus，本次未在 agent 上下文执行——本修复全由单元测试与结构断言保障。
- **后续防范**：
  1. **事务边界单一来源**：service / repository / domain 模块层级应明确"谁开 begin / 谁负责 commit"的契约；domain service（如 summarizer）只负责写入，事务边界由 application service 持有，杜绝跨层双重事务管理；
  2. **多策略消解的 ID 维度必维护**：任何"按 label 合并"的策略都必须同步暴露 ID 映射（new_id → surviving_id），下游不应被迫从 label 反推 id；新增 stage 时（如未来 LLM 验证）必须遵循此契约；
  3. **传递链展平作为通用工具**：`_flatten_chain` 应作为消解管线的强制收尾步骤，防止多跳合并的中间节点丢失；
  4. **日志字段命名规范**：DB PK（UUID）与业务可读 ID 共存时，日志字段名应分别为 `<entity>_uuid` 与 `<entity>_id`，双字段并存输出避免跨条目语义割裂；
  5. **Provider retry hint 尊重**：RFC 9110 §10.2.3 `Retry-After` 是服务端速率提示的标准契约，所有外部调用的重试退避都应优先识别并尊重；仅在错误明确表示瞬时故障（502/503/429）时启用以避免误用。
- **同类问题影响**：
  - **事务双管理**：项目内任何"service 层 `async with session.begin():` + domain 模块内部 `commit()`" 的组合都需复核，PageRank / TemporalResolver / first-class sync 等阶段建议同步审视是否存在隐式 auto-begin 残留；
  - **ID 映射断链**：未来如引入额外的"按某属性合并"策略（embedding 聚类、LLM 仲裁、规则映射等），必须强制返回 ID 映射；HippoRAG / LightRAG 等检索阶段若有类似实体规范化逻辑，需复用 `id_merge_map` + `_flatten_chain` 范式；
  - **provider retry 策略**：所有 LiteLLM 调用点（KG 抽取、社区摘要、Test Connectivity、Wiki Publish 等）应统一走 `_compute_retry_backoff`，避免单点遗漏。

---

<a id="I-086"></a>

## I-086：KG 全局问答查询侧模型选错 + 凭证缺失 + 不可重试错误盲目重试（2026-05-13）

- **表因**：用户在 Knowledge Graph 页面执行「全局问答」时，后台一次请求 8.8s 内连续暴露四组症状：① `embedding_request_failed model=gemini/text-embedding-004 api_base_host=localhost:3392 → 404 Not Found for /api/gemini/v1beta/models/text-embedding-004:batchEmbedContents`，连续重试 3 次均失败；② ~6 个并发社区查询每个均报 `litellm.AuthenticationError: OpenAIException - The api_key client option must be set`，每个独立重试 3 次共 ~30 行 retry 日志；③ 接口最终返回 200 + `evidence=0`，answer 为「所有社区均无与查询相关的信息。」——把基础设施故障伪装成内容缺失。
- **根因**（按层级追溯）：
  1. **查询侧 embedding 模型与语料库实际绑定模型脱钩（核心 bug）**：[`apps/negentropy/src/negentropy/knowledge/api.py:4126`](../apps/negentropy/src/negentropy/knowledge/api.py) 的 `global_search_knowledge_graph` 调用 `build_embedding_fn()` **没有传入语料库专属 `embedding_config_id`**，调用链最终落到 [`model_resolver.py`](../apps/negentropy/src/negentropy/config/model_resolver.py) 的硬编码默认 `_DEFAULT_EMBEDDING_MODEL = "gemini/text-embedding-004"`——并不是当前 Corpus 在 `config.models.embedding_config_id` 实际绑定的模型。ingestion 阶段（commit 809c24dd 修复后）社区摘要 embedding 已使用 Corpus 自己的模型，查询侧仍用硬编码默认模型去 embed 用户问题；即便那个硬编码模型代理可达，**向量空间也已不同**，余弦相似度退化为噪声。本次 case 里硬编码默认模型在用户环境又恰好不可达（localhost:3392 上没有该 Gemini 路由），表面症状才表现为 404——两层错误叠加：先选错了模型，再撞上了不可达的路由。
  2. **completion_config_id 流失 + 凭证缺失**：[`apps/negentropy/src/negentropy/knowledge/graph/global_search.py::GlobalSearchService._call_llm`](../apps/negentropy/src/negentropy/knowledge/graph/global_search.py) 调用同步 `get_fallback_llm_config()`（永远返回硬编码 `openai/gpt-5-mini`，**无 api_key/api_base**），并且 **不向 `call_llm_with_retry` 传 `extra_kwargs`**。[`community_summarizer._call_llm`](../apps/negentropy/src/negentropy/knowledge/graph/community_summarizer.py) 早已示范了正确写法（`resolve_llm_config()` + `extra_kwargs` 透传），但 Global Search 路径缺这一关键步骤。
  3. **不可重试错误盲目重试**：[`extractors.py::call_llm_with_retry`](../apps/negentropy/src/negentropy/knowledge/graph/extractors.py)、[`embedding.py::_call_with_retry`](../apps/negentropy/src/negentropy/knowledge/ingestion/embedding.py) 的重试循环对 `AuthenticationError`/`NotFoundError`/`BadRequestError` 仍执行完整 3 次指数退避——这些错误不会因等待而消失，徒增日志噪声与端到端延迟（本次 ~8.8s 主要消耗于此）。
  4. **静默 200 屏蔽真实失败**：候选社区存在但全部 map 调用因凭证错误失败时，接口仍返回 200 + 「所有社区均无与查询相关的信息。」——违反 *Operational Excellence* 与 *Visibility of System Status*；用户无从判断需要修配置还是补语料。
- **处理方式**：
  1. **共享 helper `_resolve_corpus_model_ids`**：[`apps/negentropy/src/negentropy/knowledge/api_helpers.py`](../apps/negentropy/src/negentropy/knowledge/api_helpers.py) 新增异步工具，复用 `graph/service.py:1341-1354` 已确立的 `corpus.config['models']` 查询模式，返回 `(embedding_config_id, llm_config_id)`；字段口径与 `_MODELS_WHITELIST` / `_validate_models_references` 一致（JSONB 中实际键为 `embedding_config_id` 与 `llm_config_id`）。
  2. **三处 API 端点同源注入**：[`api.py::global_search_knowledge_graph`](../apps/negentropy/src/negentropy/knowledge/api.py) / `search_knowledge_graph` (line 3280) / `multi_hop_reasoning` fallback (line 3982) 均改为先 `await _resolve_corpus_model_ids(db, corpus_id)`，再以 `build_embedding_fn(embedding_config_id)` 构建查询向量；global_search 额外把 `llm_config_id` 传给 `GlobalSearchService`。语料库无自定义配置时 helper 返回 `(None, None)` → 等价于现状，保持向后兼容。
  3. **`GlobalSearchService` 支持 `llm_config_id` + 凭证透传**：[`global_search.py::GlobalSearchService.__init__`](../apps/negentropy/src/negentropy/knowledge/graph/global_search.py) 新增 `llm_config_id` 形参；`_call_llm` 重写为 `resolve_llm_config_by_id(llm_config_id) > resolve_llm_config() > get_fallback_llm_config()` 三级优先级解析 + 把 `extra_kwargs` 透传给 `call_llm_with_retry`；caller 显式指定 `model` 时沿用 community_summarizer 既定行为（保留 `_CREDENTIAL_KEYS` 子集）。
  4. **重试层 fail-fast**：[`extractors.py`](../apps/negentropy/src/negentropy/knowledge/graph/extractors.py) 新增 `_is_non_retryable_error(exc)` 模块级 helper，双层兜底：① `isinstance` 匹配 `litellm.exceptions.{AuthenticationError, NotFoundError, BadRequestError, PermissionDeniedError, UnsupportedParamsError, ContextWindowExceededError}`；② 退化为类名 + 错误文本模式（`"no route matched"` / `"api_key client option must be set"` / `"api key not found"` 等），防御 LiteLLM 包装层把异常重包成 generic `Exception`/`APIError`。`call_llm_with_retry` 在命中时立即 `return ""` 并打 `{context_label}_non_retryable` 日志；`embedding.py::_call_with_retry` 局部 import 同一 helper 在命中时立即 `raise`，由 `build_embedding_fn` 包装为 `EmbeddingFailed` 触发降级路径。
  5. **零证据语义二分**：[`global_search.py::search`](../apps/negentropy/src/negentropy/knowledge/graph/global_search.py) `if not evidence` 分支按 `candidates_total>0 但全部 map 失败 → 基础设施问题` vs `candidates_total=0 → 数据问题` 二分；前者 answer 改为「全局检索失败：候选社区 N 个，但所有 Map 阶段 LLM 调用均失败。请检查后端 LLM 模型配置（api_key / api_base / 模型可用性）并查看服务日志。」并同步打 `global_search_all_map_failed` warning。
- **验证证据**：
  - 静态检查：`uv run ruff check src/negentropy/knowledge/ tests/unit_tests/knowledge/` 全部通过；
  - 单元测试：[`test_global_search.py`](../apps/negentropy/tests/unit_tests/knowledge/test_global_search.py) 新增 3 个用例（`llm_config_id` 路由到 `resolve_llm_config_by_id`、无 id 走 `resolve_llm_config` 全局默认、`evidence=0` + `candidates>0` 返回基础设施错误文案）+ 现有 7 个用例零回归；[`test_embedding.py`](../apps/negentropy/tests/unit_tests/knowledge/test_embedding.py) 新增 `TestNonRetryableFailFast` 4 个用例（AuthenticationError 不重试、NotFoundError 不重试、文本模式兜底命中、ConnectionError 仍按指数退避到上限）+ 现有 5 个用例零回归；
  - 范围覆盖：`tests/unit_tests/knowledge/` 全量 816 项断言通过（pre-existing `test_extraction_llm_plan.py::test_build_llm_invocation_plan_returns_none_when_serialization_fails` 失败已 `git stash` 比对验证与本次修复无关）；
  - 契约 smoke：`uv run python` 内联校验 `_is_non_retryable_error(AuthenticationError)` / `NotFoundError` / `BadRequestError` / 文本模式 generic Exception 全部 True，`ConnectionError` False；`GlobalSearchService(llm_config_id=...)` 构造与读字段一致；
  - **未完成项（透明披露）**：浏览器端到端验证遵循 browser-validation 协议 需用户在自有 Chrome 主 profile + 真实语料库 corpus 操作；agent 上下文 chrome_devtools 通道被占用且不应启用 sandbox profile，本次未在 agent 内执行实机验证——本修复全由单元测试与结构断言保障。
- **后续防范**：
  1. **「查询侧模型 = ingestion 侧模型」契约**：所有需要在向量空间中比较的查询路径（global_search / hybrid_search / multi_hop / future rerank），必须经 `_resolve_corpus_model_ids` 解出 `embedding_config_id` 后传给 `build_embedding_fn`；新增类似路径时 review 必须显式检查此契约。
  2. **重试白名单契约**：任何外部 API 重试循环必须区分「瞬时故障（5xx 网关 / 429 / timeout）」与「终态故障（4xx 凭证 / 路由 / 参数）」，前者退避重试、后者立即降级；`_is_non_retryable_error` 应作为 KG 子系统跨模块的标准 fail-fast 工具，不要在新调用点重新实现。
  3. **零证据语义不归并**：任何「无证据」返回必须区分「无候选数据」与「全部下游调用失败」两种正交语义，answer 文案应能让运维一眼判断需要补数据还是修配置。
  4. **管理面板验证矩阵复用**：与 I-084 一致，新增 admin/API 端点应在单元测试里覆盖 litellm 调用桩与状态机回归，避免「依赖前端浏览器 + 真实凭证」的单一验证路径。
- **同类问题影响**：
  - **查询侧模型脱钩同型 bug**：本次同步修复了 `search_knowledge_graph` (api.py:3280) 与 `multi_hop_reasoning` fallback (api.py:3982) 两处同根问题；未来如新增「rerank by corpus」「query-side LLM agent」等阶段，需复用 `_resolve_corpus_model_ids` helper；
  - **完成模型流失同型 bug**：community_summarizer 当前以 caller 显式 `model` + `resolve_llm_config()` 凭证拼接的方式工作；如未来需要严格按 corpus 绑定 LLM（而非仅 model name），应迁移到与 GlobalSearchService 一致的 `llm_config_id` 注入模式；
  - **重试层 fail-fast 扩展**：`_is_non_retryable_error` 当前覆盖 LiteLLM 6 个异常类 + 6 个字符串模式；如未来引入新厂商专属错误类型，应在 `_NON_RETRYABLE_ERROR_PATTERNS` / `_NON_RETRYABLE_TYPES` 中增量添加，而非在调用点各自实现 try/except；
  - **API 端点同源校验**：所有 `/knowledge/base/{corpus_id}/...` 路径下需要语料库感知的端点（已枚举的 search/global_search/multi_hop 三处之外），应在评审时一致性检查是否使用了 `_resolve_corpus_model_ids`。

---

<a id="I-087"></a>

## I-087：后台 LLM 调用点缺失 UI 模型选择入口（2026-05-16）

- **表因**：用户在 Interface / Models 页虽然可以注册 OpenAI / Anthropic / Gemini 三家 vendor 的若干模型，但 Memory Consolidation 流水线（事实提取 / 摘要 / 反思 / 实体规范化）、Session 标题生成、Knowledge Graph 实体 / 关系 / 文档抽取这些后台 LLM 调用**始终回退到全局唯一的 `model_configs.is_default=true`** 或硬编码 fallback `openai/gpt-5-mini`，**无法在 UI 上为每个任务单独指定使用哪个模型**。这与 I-086 在查询侧已修复的 corpus 维度绑定形成断层：用户希望"全局所有用到 LLM 和 Embedding Model 的地方"都能从已配置的目录中选具体模型，但 8 处后台调用点完全缺失对应入口。
- **根因**（架构层面）：
  1. **`model_configs.is_default` 仅支持单一默认**：[`model_resolver.py:_resolve_from_vendor_configs`](../apps/negentropy/src/negentropy/config/model_resolver.py) 的解析链是 `is_default → 硬编码 fallback`，没有"任务维度"的中间层；不同后台任务被迫共享同一个全局默认 LLM。
  2. **调用点直接消费同步 `resolve_model_config()`**：[`engine/utils/model_config.py`](../apps/negentropy/src/negentropy/engine/utils/model_config.py) 旧版接口只接受 `explicit_model: str | None`，本质上把 model 选择推给了 caller，但 caller 在 [`llm_fact_extractor.py:70`](../apps/negentropy/src/negentropy/engine/consolidation/llm_fact_extractor.py) / [`memory_summarizer.py:74`](../apps/negentropy/src/negentropy/engine/consolidation/memory_summarizer.py) / [`reflection_generator.py:69`](../apps/negentropy/src/negentropy/engine/consolidation/reflection_generator.py) / [`entity_normalization_step.py:41`](../apps/negentropy/src/negentropy/engine/consolidation/pipeline/steps/entity_normalization_step.py) / [`summarization.py:46`](../apps/negentropy/src/negentropy/engine/summarization.py) 全部以 `None` 调用——等于把全部决策权外推给 `is_default`。
  3. **UI 与后端契约缺失**：Interface / Models 页只能管理"模型目录"，没有"任务 → 模型"映射页；Corpus 设置页虽有 `llm_config_id / embedding_config_id`，但只作用于 KG ingestion 整体，未细分到 entity / relation / extract 三个子任务。
- **处理方式**（5 步落地）：
  1. **数据库 + ORM**：[`db/migrations/versions/0032_task_model_settings.py`](../apps/negentropy/src/negentropy/db/migrations/versions/0032_task_model_settings.py) 与 [`models/task_model_setting.py`](../apps/negentropy/src/negentropy/models/task_model_setting.py) 新建 `task_model_settings(scope_corpus_id NULL/UUID, task_key, model_config_id)` 复合主键表 + 偏唯一索引 `WHERE scope_corpus_id IS NULL` 保证全局映射唯一；`scope_corpus_id NULL` = 全局映射，`NOT NULL` = corpus 级覆盖。
  2. **Task Registry 单一事实源**：[`config/task_registry.py`](../apps/negentropy/src/negentropy/config/task_registry.py) 集中登记 8 个任务槽位（5 个 global：`consolidation.fact_extract` / `consolidation.summarize` / `consolidation.reflection` / `consolidation.entity_normalization` / `session.title`；3 个 corpus：`knowledge.kg.extraction.entity` / `.relation` / `knowledge.ingestion.extract`）。前后端通过 `/interface/task-models/registry` 端点共享，避免硬编码漂移。
  3. **Resolver 扩展 + 五级回退链**：[`model_resolver.py`](../apps/negentropy/src/negentropy/config/model_resolver.py) 新增 `resolve_llm_config_for_task(task_key, *, corpus_id)` 与同步缓存读取接口；缓存键命名空间 `task:<llm|embedding>:<corpus_id|'_'>:<task_key>` 独立，写操作触发 `invalidate_cache(prefix="task:")`。解析顺序：`explicit_model > task_model_settings(corpus) > task_model_settings(global) > model_configs.is_default > 硬编码 fallback`，每一层失败静默继续。
  4. **调用点接入**：8 处 LLM 调用统一注入 `_TASK_KEY` 类属性 + lazy `_resolve_model()` / `_ensure_model_config(corpus_id)` 模式（llm_fact_extractor / memory_summarizer / reflection_generator / entity_normalization_step / summarization / extractors.LLMEntityExtractor / .LLMRelationExtractor / ingestion/extraction._build_llm_invocation_plan），每次公共入口前重新解析以接住 cache invalidation。KG `LLMRelationExtractor.extract` 与 `CompositeRelationExtractor.extract` 新增 `corpus_id` 可选参数，service.py:774 调用点同步传递。
  5. **UI 与 API**：
     - 后端 [`interface/task_models_api.py`](../apps/negentropy/src/negentropy/interface/task_models_api.py) 暴露 `/interface/task-models/{registry,settings,settings/{task_key}}` + `/knowledge/corpus/{id}/task-models/[task_key]` 双套端点；写端点要求 admin、强校验 task_key + model_type + scope 一致性。
     - 前端 [`/interface/task-models/page.tsx`](../apps/negentropy-ui/app/interface/task-models/page.tsx) 全局管理页 + [`ModelConfigPanel.tsx`](../apps/negentropy-ui/app/knowledge/graph/_components/ModelConfigPanel.tsx) 内嵌 corpus 级 task-models 折叠区块；新组件 [`TaskModelSelect.tsx`](../apps/negentropy-ui/components/interface/TaskModelSelect.tsx) 处理 id ↔ vendor/model_name 双向映射，避免破坏复用组件 [`LlmModelSelect.tsx`](../apps/negentropy-ui/components/ui/LlmModelSelect.tsx) 的现有契约。
- **验证证据**：
  - 静态：`uv run ruff check` 与 `pnpm exec tsc --noEmit` 双线通过；
  - 单元：新增 17 个用例（`tests/unit_tests/config/test_task_registry.py` 7 项、`tests/unit_tests/config/test_model_resolver_task.py` 5 项、`tests/unit_tests/interface/test_task_models_api.py` 5 项）100% 通过；
  - 回归：`tests/unit_tests/` 1634 通过 / 1 deselected（`test_extraction_llm_plan.py::test_build_llm_invocation_plan_returns_none_when_serialization_fails` 在 master 即失败，与本次修复无关，已 `git stash` 比对验证）；
  - 调试观测：resolver 命中后输出结构化日志 `task_model_resolved {task_key, corpus_id, resolved_model, source ∈ {corpus_task, global_task, default}}`，可用于线上链路核对。
  - **未完成项（透明披露）**：浏览器实机回归遵循 browser-validation 协议 需用户在 Chrome 主 profile + 真实凭证操作；本次未在 agent 内执行实机验证——所有路径由单元测试 + 静态检查覆盖。
- **后续防范**：
  1. **"调用点新增 LLM 操作 → 同步登记 task_key"契约**：任何新增后台 LLM/Embedding 调用点必须先在 [`task_registry.py`](../apps/negentropy/src/negentropy/config/task_registry.py) 注册槽位，再通过 `resolve_*_for_task` 解析。Code review 时检查"裸调 `resolve_llm_config()` 或 `litellm.acompletion(model="…")`"作为 red flag。
  2. **缓存命名空间隔离**：新增 resolver 时务必使用独立 cache key 前缀（`task:` / `subagent:` / `llm:<id>` 等已建立），写操作匹配的 `invalidate_cache(prefix=...)` 必须同步覆盖；不可与全局 `llm` / `embedding` 缓存共用键。
  3. **Migration 兼容**：`task_model_settings` 缺行 = 回退默认链路，与现状等价；启用前先合并代码 + migration，部署后再 opt-in 即可，避免破坏性变更。
- **同类问题影响**：
  - 同型"硬编码模型 / 全局唯一默认"模式在 [`knowledge/retrieval/reranking.py:95`](../apps/negentropy/src/negentropy/knowledge/retrieval/reranking.py) 与 `:217` 的 Reranker 中仍存在（BAAI/bge-reranker-v2-m3、Cohere `rerank-english-v3.0`）；用户本期决策不纳入治理范围，后续可复用同一 task_model_settings 表扩展 `reranker.local` / `reranker.api` 两个槽位；
  - Memory Consolidation pipeline 中 `dedup_merge` / `auto_link` / `topic_cluster` 三个 step 当前为规则/嵌入驱动，未来若引入 LLM 评判，须在 task_registry 增量补充并接入 `resolve_model_config_async`；
  - Embedding 模型当前由 `corpus.config.models.embedding_config_id` 覆盖主链路，本期未拆细粒度 embedding 任务槽；如未来 KG 子任务（实体 embedding / 关系 embedding）需要差异化 embedding 模型，可扩展 task_registry 增加 `embedding` 类型槽位。

---

<a id="I-088"></a>

## I-088：Home 左栏 Sessions 单击无法切换会话（Next.js 16 router.replace 在同 pathname 仅 query 变更下变 no-op）（2026-05-16）

- **表因**：Home 页 (`/`) 左栏 Sessions 列表中，左键单击会话条目无法完成切换：
  - URL 保持旧 `?sessionId=<old>` 不变；
  - 但 ChatStream / StateSnapshot / EventTimeline 全部被清空，主区显示"发送指令开始对话…"，State 显示 "No State Available"；
  - 顶部仍显示旧会话标题，造成"清空但未切换"的错位状态。
  - 三种触发方式（`mcp__chrome_devtools__click`、JS `element.click()`、手动 `dispatchEvent(mousedown→mouseup→click)`）均稳定复现。
- **根因**：[`apps/negentropy-ui/app/page.tsx`](../../apps/negentropy-ui/app/page.tsx) 的 `setSessionId` 与 [`apps/negentropy-ui/features/session/hooks/useSessionListService.ts`](../../apps/negentropy-ui/features/session/hooks/useSessionListService.ts) 的 `setSessionListView` 都依赖 `useRouter().replace(target, { scroll: false })` 写 URL。在 Next.js 16.2.3 dev 模式下，对"同 pathname、仅 query 变更"的目标，路由器实际调用：
  ```js
  history.replaceState(
    { __NA: true, __PRIVATE_NEXTJS_INTERNALS_TREE: { ..., renderedSearch: "?sessionId=<new>" } },
    "",
    "/?sessionId=<old>",  // ← 第三参 URL 仍是旧值
  );
  ```
  `__NA: true`（Navigation Aborted/Not Applicable）+ 旧 URL 让浏览器 URL 完全不更新 → `useSearchParams()` 不重派生 → `sessionId` / `agent` / `activeSession` 维持旧值。与此同时 `handleSessionChange` 中 `clearSessionState()` 已同步清空 projection，造成"清空但未切换"错位。这是 Next.js 16 App Router RSC 导航判定路径的一个已知 regression（同源记录见 memory `feedback_router_replace_race.md`，但失败模式更严重——URL 完全不更新）。
- **处理方式**：
  1. **直写浏览器 history API，绕开 RSC 判定**：在以上两个入口将 `router.replace(target, { scroll: false })` 替换为 `window.history.replaceState(null, "", target)`。
  2. Next.js 14+ App Router 的 `useSearchParams` 会监听 `history.pushState` / `replaceState` 写入并触发派生重渲染（实机验证 OK），整条响应链（agent useMemo 重建、`loadSessionDetail` effect、ChatStream 渲染）恢复正常。
  3. 同步移除两文件中不再使用的 `useRouter` import 与 `useCallback` deps 中的 `router`；保留 `usePathname` / `useSearchParams` / `queryString` 派生稳定字符串 deps 模式（I-062）。
  4. 单测同步迁移：[`tests/unit/features/session/useSessionListService.test.ts`](../../apps/negentropy-ui/tests/unit/features/session/useSessionListService.test.ts) 取消 `routerReplace` mock，改 spy on `window.history.replaceState` + 从 `window.location.search` 派生 `useSearchParams`，覆盖 `setSessionListView('archived')` / `('active')` 两条路径。
- **后续防范**：
  1. **同 pathname + 仅 query 变更的 URL 更新一律走 `window.history.replaceState`**：避免再次踩到 Next.js RSC 判定的 NA no-op。涉及 pathname 跳转（`/`、`/interface`、`/admin` 等）的入口继续使用 `router.replace` / `router.push`，两者职责分明。
  2. **Code review 红线**：评审看到 `router.replace(somePath, { scroll: false })` 且 `somePath` 与当前 pathname 同源（仅 query 不同）时，明确要求改写为 `window.history.replaceState`。
  3. **实机验证为兜底底线**：本类 bug 的根因在 Next.js 路由层，vitest jsdom 环境覆盖不到——单测仅能保证"写 URL 这个动作发生"，是否"真的更新了 URL 并触发派生"必须在用户主 Chrome 实机验证（参见 browser-validation 协议）；任何同型 URL-only 写入改动至少 ≥ 5 个正交场景实机回归。
  4. **故障时的错位提示**：`handleSessionChange` 仍是 `setSessionId → clearSessionState` 顺序。若未来再出现"清空但未切换"错位，说明 URL 写入又失败了——先验证 URL 是否真的更新，而不是去调换清理顺序（调换清理顺序无法解决根本问题，只会改变错位的外观）。
- **同类问题影响**：
  - 本仓库其余 `router.replace` / `router.push` 调用（`app/admin/layout.tsx`、`app/interface/layout.tsx`、`app/interface/task-models/page.tsx`、`app/interface/models/page.tsx`、`app/knowledge/documents/page.tsx`）均为 pathname 级跳转，不在 bug 影响面，保持不变。
  - 未来若在 Knowledge / Memory / Interface 页加入"仅 query 切换 tab/filter"的入口（如 `?tab=...` / `?filter=...`），需直接采用 `window.history.replaceState` 模式而非 `router.replace`。
  - 与 [I-061](#I-061) / [I-062](#I-062) / [I-220](#I-220) 一起构成 Next.js App Router URL 单源派生模式下的四件套：URL 派生（061 v2-D）、稳定 deps（062）、router.replace 异步延迟下的 pending auto-send（220）、router.replace 同 pathname no-op 绕道（本期 088）。后续接入新 URL-派生场景时，应同步审视这四件套是否完整。

---

<a id="I-089"></a>

## I-089：`builtin_tools.visibility` ORM Enum 与迁移 VARCHAR 漂移致 `/interface/tools` 与 `/interface/stats` 500（2026-05-18）

- **表因**：服务端日志（开发本机与开发环境同步复现）`uvicorn.error` 反复抛出 `Exception in ASGI application`，根因是 SQLAlchemy 抛 `ProgrammingError`：
  ```
  asyncpg.exceptions.UndefinedFunctionError: operator does not exist:
    character varying = negentropy.pluginvisibility
  HINT: No operator matches the given name and argument types.
  [parameters: ('google:106729725448726600925', 'PUBLIC', 'builtin_tool', 'google:...')]
  SQL: ... WHERE negentropy.builtin_tools.visibility = $2::negentropy.pluginvisibility ...
  ```
  两个端点 500：`GET /interface/tools`（[`api.list_builtin_tools`](../../apps/negentropy/src/negentropy/interface/api.py)）与 `GET /interface/stats`（[`api.get_stats`](../../apps/negentropy/src/negentropy/interface/api.py)），同一链路都经过 [`permissions.get_visible_plugin_ids`](../../apps/negentropy/src/negentropy/interface/permissions.py) 的 `model.visibility == PluginVisibility.PUBLIC` 子查询。
- **根因**：
  1. PG 枚举 `negentropy.pluginvisibility` 在 [`0001_init_schema.py:196`](../../apps/negentropy/src/negentropy/db/migrations/versions/0001_init_schema.py) 创建，成员 NAME 为大写 `PRIVATE/SHARED/PUBLIC`。`mcp_servers/skills/sub_agents` 三类 plugin 均沿此模板建表。
  2. [`0031_builtin_tools.py:82`](../../apps/negentropy/src/negentropy/db/migrations/versions/0031_builtin_tools.py) 偏离模板，把 `builtin_tools.visibility` 建为 `VARCHAR(20) NOT NULL DEFAULT 'private'`，并以小写字面量 `'public'` 种子化 `google_search` 行（line 127）。
  3. ORM 模型 [`builtin_tool.py:30-34`](../../apps/negentropy/src/negentropy/models/builtin_tool.py) 沿用 `Enum(PluginVisibility, schema=NEGENTROPY_SCHEMA)`，SQLAlchemy 据此生成 `WHERE visibility = $N::negentropy.pluginvisibility` 的显式 cast，绑定值用枚举成员 NAME（大写 `'PUBLIC'`）。
  4. PG 无 `varchar = pluginvisibility` 操作符，对 VARCHAR 列做 enum cast 直接报 `UndefinedFunctionError`。
- **处理方式**：
  1. 新增前向迁移 [`0036_builtin_tools_visibility_enum.py`](../../apps/negentropy/src/negentropy/db/migrations/versions/0036_builtin_tools_visibility_enum.py) 三步走：
     1. `UPDATE` 把 `LOWER(visibility::text) ∈ {'private','shared','public'}` 的行规范化为 enum 成员名（大写）；
     2. `DO $$ ... RAISE EXCEPTION ... $$` 防御性断言：若仍有非法值，明确抛错而非让 `ALTER TYPE` 报含糊的 cast 错误；
     3. `DROP DEFAULT` → `ALTER COLUMN visibility TYPE negentropy.pluginvisibility USING visibility::negentropy.pluginvisibility` → `SET DEFAULT 'PRIVATE'::negentropy.pluginvisibility`。
  2. **不修改 0031**：违反 forward-only 约定会破坏既有部署的 stairway 测试，且 0036 已在数据规范化阶段覆盖 0031 的小写遗留。
  3. `downgrade()` 同样三步反向，`USING visibility::text` 中转回 `VARCHAR(20)`、恢复 `DEFAULT 'private'`，与 [I-012](#I-012)「枚举列上 text-only 操作必须经 `::text` cast」对齐。
  4. 新增 integration 测试 [`tests/integration_tests/interface/test_get_visible_plugin_ids.py`](../../apps/negentropy/tests/integration_tests/interface/test_get_visible_plugin_ids.py) 守护真实 PG round-trip：参数化覆盖 4 类 plugin（`builtin_tool/mcp_server/skill/sub_agent`），断言 own + PUBLIC + SHARED（PluginPermission 授权） + is_system 的并集语义全部生效，他人 PRIVATE 不可见；并补一个直接的「`builtin_tool` PUBLIC 子查询不抛 ProgrammingError」回归点位。
- **后续防范**：
  1. **新增 plugin 表的强制模板**：任何新表若有 `visibility` 列，必须复用 `Enum(PluginVisibility, schema=NEGENTROPY_SCHEMA)`（ORM）+ `sa.Enum("PRIVATE", "SHARED", "PUBLIC", name="pluginvisibility", schema="negentropy")`（迁移），与 0001 的 `mcp_servers/skills/sub_agents` 三处保持对称；review 时若发现 `visibility VARCHAR` 直接打回。
  2. **ORM ↔ 迁移漂移的代价是「类型层 SQL 错误」**：与字段名漂移（[I-010](#I-010)）、属性懒加载漂移（[I-016](#I-016) 三阶）同属「写入侧契约与读取侧契约错位」家族。Review 红线：所有 `mapped_column(Enum(...))` 的 PR 必须对照同表 `CREATE TABLE` / 后续 `ALTER COLUMN` 迁移是否落地为对应 PG enum 类型。
  3. **真实 PG round-trip 测试是底线**：单元测试只能验证纯函数语义，类似 `get_visible_plugin_ids` 这种「ORM 表达式 → PG 执行」路径必须有 integration 用例覆盖；本期补的参数化用例可作为下次新增 plugin 表时的「填空」模板。
- **同类问题影响**：
  - 与 [I-012](#I-012)（枚举列上 `LOWER`/`UPPER` 必须 `::text` cast）同源——本期是「读侧 cast 失败」，012 是「迁移侧 cast 失败」，两者共同提示「PG 枚举列与 text 之间的所有交互都需要显式 cast，且 ORM 侧声明类型必须与 DB 真实列类型严格一致」。
  - 已确认本仓库其他 plugin 表（`mcp_servers/skills/sub_agents`）的 `visibility` 列与 ORM 声明一致，无同型漂移。任何未来新增 plugin 类型（如假想中的 `prompt_template`/`workflow`）必须按上文「新增 plugin 表的强制模板」实施。

---

<a id="I-090"></a>

## I-090：Memory/Activity 子页与 Memory 领域语义错位（2026-05-19）

- **表因**：`/memory/activity` 子页位于 Memory 二级导航，但承载的是「平台 Toast 通知历史」（localStorage 数据源、跨模块写入），Memory 上下文用户找不到自己的活动记录而误以为功能丢失；Memory 二级导航 7 个 tab 又显得过载。
- **根因**：
  1. **领域归属错置**：`useActivityLog` / `ActivityEntry` 类型曾通过 `features/memory/index.ts` re-export，让活动日志看起来像 Memory 子领域；但实际 `lib/activity-toast.ts` 在全平台所有 toast 调用处写入，与 Memory 数据无任何耦合，违反 **正交分解** 与 **Single Source of Truth**；
  2. **导航语义错位**：MemoryNav 7 个 tab 中 6 个均围绕 user/semantic memory 操作，唯独 Activity 是平台级日志，认知一致性被打破。
- **处理方式**：
  1. 将 `useActivityLog` 上移至 `apps/negentropy-ui/hooks/useActivityLog.ts`（与 `useSubAgentsList` / `useHeartbeatPoll` 等平台级 hook 同级），末尾 re-export `ActivityEntry`/`ActivityLevel` 类型供单点 import；
  2. 在 `app/(home)/dashboard/_components/` 新建 `ActivityLogPanel.tsx`，复用 `ExecutionTimeline` 卡片视觉范式（`rounded-lg border border-border bg-card shadow-sm` + uppercase tracking-wider 头部 + `max-h-[480px] overflow-auto`），并在 `dashboard/page.tsx` 主网格之后追加整宽嵌入；
  3. **拒绝合并为 Tab 容器**（Executions ⇄ Activity）：后端调度执行流（SSE）与前端 Toast 历史（localStorage）数据源、生命周期、消费者均正交，不应耦合进单一容器；
  4. 删除 `app/memory/activity/page.tsx`、`features/memory/hooks/useActivityLog.ts`，清理 `features/memory/index.ts` barrel 的对应 re-export；
  5. `components/ui/MemoryNav.tsx` 移除 Activity NAV_ITEM；e2e 测试从 `tests/e2e/memory/activity.spec.ts` 迁移到 `tests/e2e/dashboard/dashboard-activity.spec.ts`，通过 `data-testid="activity-log-panel"` 缩域避免与 `ExecutionTimeline` 选择器冲突；
  6. `memory-pages.spec.ts` 中 「7 个页面标签」断言降为 6 个；`docs/concepts/user-guide/memory-basics.md`（迁移后路径，原 `docs/memory/user-guide/basics.md`）同步表格 + 加迁移说明。
- **后续防范**：
  1. **以"数据源 + 写入触发面"判定模块归属**，而非以"看起来像什么"：凡是 `lib/*` 单例存储 + 跨模块写入的状态，hook 应栖息在 `apps/negentropy-ui/hooks/` 顶级，而非任何 `features/<domain>/` 子目录；
  2. **二级导航 tab 列表必须保持单一概念主体**：新增 tab 前先核对其数据源与同级其它 tab 是否同源（同领域 / 同生命周期 / 同写入面）；
  3. **`features/<domain>/index.ts` barrel 不允许 re-export 非领域类型**——本期被 re-export 的 `ActivityEntry`/`ActivityLevel` 直接来自 `lib/activity-store`，从未在 Memory 领域被消费过，纯属语义污染。
- **同类问题影响**：
  - 检视其它 `features/*/index.ts` barrel：凡 `export type { ... } from "@/lib/..."` 形态的 re-export 均需用本期同款判定标准复核（是否真的属于该领域）；
  - 二级导航过载的子页（`/memory` 系 7 → 6、`/interface` 系、`/knowledge` 系）若有类似「平台级面板栖息在领域 tab 下」的错位，应统一上提到 Home / Dashboard 整体快照。

---

<a id="I-091"></a>

## I-091：`agent_inspection.scheduled_tasks_summary` 自巡检永久失败：SQLAlchemy 重复 `func.coalesce(col, literal)` 触发 PG `GroupingError`（2026-05-19）

- **表因**：服务端日志 `engine.schedulers.registry` 每次心跳都抛 `asyncpg.exceptions.GroupingError: column "scheduled_tasks.last_status" must appear in the GROUP BY clause or be used in an aggregate function`，调用栈定位到 [`engine/schedulers/handlers/agent_inspection.py:_scheduled_tasks_summary`](../../apps/negentropy/src/negentropy/engine/schedulers/handlers/agent_inspection.py)；自巡检 `scheduled_tasks_summary` 任务永久失败，`consecutive_failures` 累积进入退避窗口，Dashboard 顶部「全员失败」系统告警链路自身瘫痪。
  ```
  [SQL: SELECT coalesce(scheduled_tasks.last_status, $1::VARCHAR) AS status,
               count(scheduled_tasks.id) AS count
         FROM scheduled_tasks
         WHERE scheduled_tasks.enabled IS true
         GROUP BY coalesce(scheduled_tasks.last_status, $2::VARCHAR)]
  [parameters: ('none', 'none')]
  ```
- **根因**：原查询在 SELECT 与 GROUP BY 各调用了一次 `func.coalesce(ScheduledTask.last_status, "none")`，SQLAlchemy 为两个相同的 Python 字面量 `"none"` 生成独立 `BindParameter`，编译后变成 `$1` / `$2`。PostgreSQL 在校验 GROUP BY 时按 **AST 等价**（含 BindParameter 序号）判断 SELECT 非聚合表达式是否在 GROUP BY 子句中——`coalesce(col, $1)` 与 `coalesce(col, $2)` 在它眼里不是同一表达式，遂判 `last_status` 列「未分组、又非聚合」并拒绝执行。即便复用同一 Python `func.coalesce(...)` 对象，select() 编译阶段的子句克隆仍可能拆出新 bind，此模式属于 SQLAlchemy + 严格 PG 的经典陷阱。
- **处理方式**：
  1. 把「NULL → `"none"`」归一化**从 SQL 层下沉到 Python 层**——SELECT/GROUP BY 直接用 `ScheduledTask.last_status` 列对象（PG 允许 NULL 作为独立分组键），dict comprehension 一次性归一化键名，下游 `metrics.distribution` 键集合与原行为完全等价；
  2. 在 [`tests/unit_tests/engine/test_scheduler_handlers.py`](../../apps/negentropy/tests/unit_tests/engine/test_scheduler_handlers.py) 新增 `TestScheduledTasksSummary` 6 个用例：全 ok / 含 NULL 行 / failed>50% / 空表 / total<2 防误报，并加 **SQL 回归守门用例**——`compile(literal_binds=True)` 后断言查询不再出现 `coalesce`，防再次踩坑。
- **后续防范**：
  1. **严禁在同一 statement 的 SELECT + GROUP BY 中重复出现 `func.coalesce(col, literal_value)`**（即便复用同一 expression 对象也存在 bind 拆分风险）；同类 SQL 端归一化（`coalesce` / `case when ... then literal`）只能在 GROUP BY **或** SELECT 任一侧出现一次，另一侧用别名 / 序号 / 原列引用；
  2. **优先在 Python 层做 NULL 归一化**——对于结果集行数有限（与 distinct group 数同阶）的聚合查询，Python 端 `if x is not None else default` 比 SQL 层 `coalesce` 更稳健、可读、可测；
  3. **自巡检模块自身必须有单测覆盖**——`agent_inspection.scheduled_tasks_summary` 这类「监控其他任务健康度」的 handler 一旦失败，告警链路就会反向静默；review 中若发现「handler 函数无对应 Test 类」一律打回；
  4. 类似的「SQL 翻译产物与原 Python 表达式不等价」陷阱与 [I-012](#I-012)（枚举列上的 `LOWER` 需 `::text` cast）、[I-089](#I-089)（ORM Enum 与列类型漂移）同属「SQL 编译期细节悄悄改写语义」家族——核心律：任何含 literal 的复杂表达式跨多个子句出现时，必须用 `compile(literal_binds=True)` 打印实际 SQL 验证。
- **同类问题影响**：
  - 搜索 `func.coalesce` 配合 `group_by` 的全仓库使用，**仅 `_scheduled_tasks_summary` 一处命中**，本次已修复；
  - 类似模式（`func.case` / `cast` 在 SELECT + GROUP BY 重复出现）需 review 时主动核对：本期未发现，但作为未来 review 红线纳入；
  - 调度框架退避窗口策略本身正常：本次失败任务在修复后第一个心跳成功时 `consecutive_failures` 由 Registry 清零，无需手工 reset。

---

<a id="I-092"></a>

## I-092：Perceives Security Audit 因 PYSEC 数据库增补 21 条新告警致 pip-audit 退出 1（2026-05-20）

- **表因**：[`negentropy-perceives-ci.yml`](../../.github/workflows/negentropy-perceives-ci.yml) 的 `security` job 在 PR #594（仅改动 `.github/actions/setup-python-uv/**`）触发的运行中失败；`uv run pip-audit` 列出 22 条已知漏洞（joblib 1, pyjwt 1, torch 11, transformers 8 + 既有 `CVE-2026-1839`），其中仅 1 条命中现有 `--ignore-vuln`，剩余 21 条令 pip-audit 退出码 1。
- **根因**：PYSEC 数据库自上次成功审计后追加 21 条新条目——
  - **joblib `PYSEC-2024-277`** / **pyjwt `PYSEC-2025-183`**：均为 supplier disputed，upstream 无 fix；
  - **torch 2.10.0 `PYSEC-2025-189..197` / `PYSEC-2025-210` / `PYSEC-2026-139`**：本地内存破坏 / DoS / pt2 反序列化，需攻击者构造恶意 tensor 或 `.pt2`，upstream 暂无 fix；
  - **transformers 4.57.6 `PYSEC-2025-211..218`**：`convert_config` / checkpoint 转换路径 RCE，且 transformers 受 `marker-pdf` / `docling` 兼容交集制约硬锁 `<5.0.0`，4.x 无后向 patch。
  本项目威胁模型为：仅加载第一方已转换模型 artifact，不调用 transformers 转换工具链，亦无加载不可信 `.pt2` / `.joblib` 缓存的路径——21 条全部不适用。
- **处理方式**：
  1. 在 [`negentropy-perceives-ci.yml`](../../.github/workflows/negentropy-perceives-ci.yml) 把扁平 `--ignore-vuln` 链改为 **bash 数组字面量**（`ignore_args=( … )` + `"${ignore_args[@]}"`），每条按包分组、追加中文威胁模型注释，避免反斜杠续行下 inline 注释失效；
  2. 追加 21 条新 PYSEC ID（含 dispute / upstream-无-fix / upstream-fix-但被硬锁三类），保留既有 8 条 CVE/GHSA 条目；
  3. 本地用 Homebrew `python3.13 -m venv` + `pip-audit==2.10.0` 重现：迷你 requirements (joblib/pyjwt/torch/transformers 四列) 命中相同 22 条，套用本次新数组后输出 `No known vulnerabilities found, 22 ignored`，`exit=0`。
- **后续防范**：
  1. **`--ignore-vuln` 是「降噪」而非「免疫」**：每条 ignore 必须随附「包-版本-威胁模型-是否有 upstream fix」四元注释，便于季度 review 时识别可移除项；
  2. **威胁模型门槛优先于「等 upstream fix」**：本项目所有新增 ignore 条目都被压在「需要不可信输入路径」假设上——一旦未来引入用户上传 `.joblib` 缓存 / `.pt2` artifact 的功能，该假设破裂，需立即升级或拆出独立审计；
  3. **bash 数组优于反斜杠续行链**：多元素 CLI 列表场景（pip-audit/ruff/pytest 长 flag 列）一律走数组字面量，原生支持 `#` 注释与空行，无需依赖 `` `# foo` `` 反引号「假注释」trick；
  4. **CI 触发面识别**：`paths` 过滤包含 `.github/actions/setup-python-uv/**` 的 workflow 会被本仓库根级 action 变更牵连——后续修改 composite action 需预判其牵涉的所有 workflow。
- **同类问题影响**：
  - 其它 app（`cognizes` / `negentropy` 主仓）若引入 `pip-audit` 步骤，应直接复用本数组式模板；
  - 周期性的 PYSEC 数据库增补会让任何使用 `pip-audit` 且依赖锁定到老旧 ML 套件（torch / transformers / numpy / scipy 等）的项目出现同类「无 fix 可升、必须 ignore」局面，须按本案的「威胁模型 + 锁版本约束」双轴评估，而非盲目跟随 CVSS 分数升级；
  - 现有 8 条历史 ignore（pygments / fastmcp / litellm）已不在本次失败报告里，下次例行升级时应核对其匹配性，避免 ignore 列表演变为僵化白名单。
- **CVE-2026-4372 增补（2026-07-05，Dependabot alert #492）**：
  - **新向量（区别于 PYSEC-2025-211..218）**：`CVE-2026-4372`（GHSA-29pf-2h5f-8g72，HIGH CVSS 7.8）是 `config.json._attn_implementation_internal` 注入 RCE，**绕过 `trust_remote_code=False`**——受害者仅需 `from_pretrained` 加载恶意模型即被 RCE；4.x 全线无回溯补丁，唯一修复为 `transformers>=5.3.0`。
  - **实测升级回归**：临时移除 `<5.0.0` 钉子 → `uv lock` 解析 transformers 5.3.0；perceives 三层 smoke 验收：①import smoke 过；②引擎单测 68 passed；③1 页 PDF 实跑——**docling 2.98 在 5.3.0 下 140s 正常出文**，但 **marker-pdf 1.10.2 / surya-ocr 0.17.1 崩溃：`No module named 'transformers.onnx'`**（5.x 移除 ONNX 子模块，marker 仍 import 它）。即旧注释所谓「marker-pdf + docling 兼容交集」实为**仅 marker 阻断**，docling 已就绪。
  - **决策**：marker-pdf 是 perceives PDF→MD 三引擎之一（高精度 OCR），不能为修 CVE 牺牲该能力；上游 marker-pdf/surya-ocr 尚未适配 transformers 5.x。故**保留 `transformers>=4.56.1,<5.0.0` 钉子**，Dependabot #492 以 `tolerable_risk` dismiss。
  - **威胁模型复核（覆盖 CVE-2026-4372）**：perceives 零直接 import transformers，仅经 docling/marker/surya 加载其官方第一方模型 artifact（Docling Layout / TableFormer / surya 系列），无任何加载用户/第三方不可信模型 repo 或 `.pt2`/`.joblib` 缓存的代码路径；CVE-2026-4372 的 `config.json` 注入需攻击者控制被加载模型的 config，第一方官方模型不满足该前提，故风险降至「官方模型 repo 被攻陷」二阶场景，可容忍。
  - **解锁条件**：跟踪 marker-pdf/surya-ocr 适配 transformers 5.x 的上游 release（docling 跟踪 #3090）；一旦 marker 解锁，立即抬 `transformers>=5.3.0` 重启该 CVE 修复。
- **2026-07-20 复发增补（bandit 放行后暴露；与 [I-160](#I-160) 同 PR）**：
  - **触发**：I-160 修复 bandit B310 使 `Run bandit security scan` 转绿后，**同 job 的 `pip-audit` 步骤首次得以执行**（此前恒被 bandit 提前 exit 1 跳过），暴露 15 条不在 ignore 列表中的 advisory（PYSEC 数据库增补 + 依赖版本推进的双重结果，非本 PR 引入，base 分支同样红）。
  - **处理（升级可修复 + 仅锁定项 ignore，见本仓 [PR #1093](https://github.com/ThreeFish-AI/negentropy/pull/1093)）**：① **升级 4 包消除 14 条**——经 `[tool.uv] override-dependencies` 抬下限 `pillow>=12.3.0`（解 PYSEC-2026-2253..2257/3451..3453 共 8 条图像解析）/ `click>=8.3.3`（PYSEC-2026-2132）/ `json-repair>=0.60.1`（GHSA-xf7x-x43h-rpqh）/ `mcp>=1.28.1`（CVE-2026-52869/52870/59950）后 `uv lock`（实解 8.4.2 / 0.61.6 / 1.28.1 / 12.3.0，`fastmcp` 3.2.4 不变即兼容 mcp 1.28.1，marker/docling/surya/transformers 零位移）。② **2 条新 ignore**——`transformers PYSEC-2026-2290`（CVE-2026-5241，LightGlue 加载路径 `config.json` 覆盖 `trust_remote_code` 的 RCE，**同 CVE-2026-4372 威胁模型**：仅加载第一方 artifact 不可达；且 last-affected 5.2.0、无 released fix，锁 `<5.0.0` 亦制约升级）；`setuptools PYSEC-2026-3447`（CVE-2026-59890，CVSS 6.1，MANIFEST.in 排除规则在 macOS APFS/HFS+ 构建 sdist 时被 Unicode 归一化绕过——Linux CI 构建不可达；修复仅 83.0.0，保持既有 82.0.1 运行时 pin 不升级）。
  - **关键排查教训（setuptools pkg_resources 误判纠偏）**：初判「setuptools 83.0.0 移除 pkg_resources 破坏 undetected-chromedriver 运行时」，遂拟锁 `<83.0.0`；后用 `uv run --no-project --with 'setuptools==82.0.1'/'==83.0.0' python -c 'import pkg_resources'` **隔离验证**，发现 **82 与 83 皆无 pkg_resources**（上游早于 82 已移除）——即 pyproject 该 pin 的注释理由已陈旧、且 82↔83 对本项目无功能差异（base 用 82.0.1、pkg_resources 缺失下 CI 仍全绿，说明该 import 路径未被测试触达）。故最终**保持 base 的 `setuptools>=82.0.1` 原样不动**（最小干预），仅 ignore 不可达的低危 build-time flaw，而非无谓变更 build 后端版本或写入基于误判的 `<83` 上限。**教训**：涉及「版本 X 是否移除某模块」的判断，须用隔离环境按版本对照验证（勿凭「升级后报错」直接归因于新版本，可能是既存条件）。
  - **验证**：本地 `pip-audit`（沿用完整 ignore_args + 上述 2 新条目）→ `No known vulnerabilities found, 7 ignored`，exit 0；4 升级包 import smoke（PIL 12.3.0 / click 8.4.2 / json_repair / mcp / fastmcp）全过；`pytest -m "not slow"` 快测无回归；最终以 PR #1093 线上 `Security Audit`（bandit + pip-audit）转绿为准。
- **2026-09-06 复盘增补（104 条 Dependabot alert 人工核销；transformers 锁定根因纠偏）**：
  - **触发**：仓库累计 104 条 open alert（15 包 / 7 manifest，且无 `.github/dependabot.yml`、无自动升级 PR）需人工核销。其中 100 条经升级消除，perceives 的 4 条（transformers ×2、torch ×1、setuptools ×1）无法通过升级解决，需 dismiss 留档。
  - **transformers 锁定根因纠偏（本次最重要结论）**：pyproject 与 CI ignore 长期记载的阻断理由是「marker-pdf 1.10.2 / surya-ocr 0.17.1 在 5.x 下崩 `No module named 'transformers.onnx'`」——该表述**已过时**。经上游元数据核实：**marker-pdf 2.0.0（2026-07-20）与 surya-ocr 0.22.1 均已适配 `transformers>=5.12.1`**，onnx 崩溃不复存在；真实阻断是**二者同时要求 `pillow<11`**，而本项目 override `pillow>=12.3.0`（修 PYSEC-2026-2253..2257/3451..3453 共 8 条图像解析 CVE）。另核实 **mineru 3.0.9 的 `transformers<5.0.0` 仅在 `vlm`/`pipeline` extra 下生效**，当前装基础版，不构成约束。
  - **决策依据（攻击面可达性对比）**：perceives **直接解析不可信 PDF/图片**，Pillow 攻击面**可达**；transformers **零直接 import**（仅经 docling/marker/surya 加载第一方官方 artifact），攻击面**不可达**。升 marker 换取 transformers 修复 = 用 8 条可达高危换 1 条不可达高危，属**安全债平移而非偿还**，故维持 `transformers>=4.56.1,<5.0.0` 不变。
  - **解锁条件迁移（务必注意）**：从「等 marker-pdf/surya-ocr 适配 transformers 5.x」改为「**等 marker-pdf/surya-ocr 放开 `pillow<11` 上界**」。跟踪对象完全不同——沿用旧条件会看到「marker 已支持 5.x」而困惑为何仍锁。
  - **torch `CVE-2025-3000` 性质变化**：**upstream fix 2.13.0 已发布**（本 Issue 原记「upstream 暂无 fix」已过时）。ignore/dismiss 理由须改为「有 fix 但受 marker-pdf / surya-ocr / docling-ibm-models / torchvision 四方联动约束 + 需构造恶意 tensor 故向量不可达」。**这恰好印证本 Issue「后续防范」第 1 条**——四元注释（含「有无 upstream fix」）的价值正在于季度 review 时暴露此类状态迁移。
  - **setuptools 复核**：重跑 2026-07-20 的隔离验证（`uv run --no-project --with 'setuptools==82.0.1'/'==83.0.0' python -c 'import pkg_resources'`），确认 **82 与 83 皆无 `pkg_resources`**，结论不变。维持 82.0.1，并将 pyproject L74 已证伪的注释理由改写为事实陈述。
  - **ignore 清单季度 review（本次执行）**：fastmcp（`CVE-2025-64340` / `CVE-2026-27124`）与 litellm（`CVE-2026-35029` / `CVE-2026-35030` / `GHSA-69x8-hrgq-fjj8` / `CVE-2026-42271`）共 6 条注释停留在 3.1.1 / 1.80.0，实锁已 3.2.4 / 1.85.0。**实跑 `pip-audit` 确认两包零命中后删除**（未凭版本号推断——affected range 可能被上游修订）。裁剪后暴露新 advisory `CVE-2026-66007`（PYSEC-2026-3716，datasets folder-based builder 路径穿越），因 mlx-vlm 仅要求 `datasets>=2.19.1` 无上界，**直接升级 4.8.5→5.0.1 而非新增 ignore 债**。ignore 条目 34→28，`pip-audit` 退出 0（`No known vulnerabilities found, 10 ignored`）。
  - **dismiss 清单（4 条，全部 `tolerable_risk`）**：`#499` transformers（GHSA-fgcw-684q-jj6r / CVE-2026-5241，LightGlue 加载路径 RCE，fix 5.5.0）、`#678` transformers（GHSA-xrqw-3rrv-vx5w / CVE-2026-9856，save_pretrained 路径穿越，fix 5.10.0）、`#507` torch（GHSA-rrmf-rvhw-rf47 / CVE-2025-3000，fix **2.13.0 已存在**）、`#555` setuptools（GHSA-h35f-9h28-mq5c / CVE-2026-59890，fix 83.0.0）。
  - **2026-09-06 第二轮（存量 alert 清零：4 条 open 逐条定性，2 条改判为「可升级」并实测复核）**：
    - **背景**：首轮把 104 条消到 4 条 open，但 I-092 记录的「dismiss 清单」**只写进文档、从未在 GitHub 执行**，故 4 条仍挂 open。本轮逐条重新定性——不照单 dismiss，先问「能不能修」。
    - **setuptools `#555` 由 dismiss 改判为升级（已落地）**：抬 `setuptools>=83.0.0`（实解 84.0.0）。依据：① 首轮隔离验证已证 82↔83 对本项目零功能差异；② negentropy / cognizes 两 app 早已跑 84.0.0，perceives 停在 82 反而是**不对称**；③ 实跑 `pip-audit` 对照——保留与剔除 `PYSEC-2026-3447` 两种配置**匹配数同为 8、均 exit 0**，证明该 ignore 在 84.0.0 下已是死配置。**教训：当「不可达低危」有零成本修复路径时，消因优于记账**，首轮「不为低危变更 build 后端版本」的最小干预判断在此处过于保守。
    - **torch `#507`：推翻旧归因，但实测证明确实不能升（维持 dismiss）**——本轮最有价值的一条：
      - **旧记载「受 marker-pdf / surya / docling-ibm-models / torchvision 四方联动约束」不成立**。以 `constraint-dependencies`（尊重上游声明、冲突即报错）解析 `torch>=2.13.0`：exit 0，前三者版本**纹丝不动**；上游 wheel METADATA 亦佐证 marker-pdf 1.10.2 声明 `torch<3,>=2.7.0`、docling-ibm-models 3.13.0 声明 `torch<3,>=2.2.2`，2.14.0 落在区间内。真正联动的**只有 torchvision**（其 0.25.0 硬钉 `torch==2.10.0`）。
      - **真实阻断（实测得出，非推断）**：升级后 torchvision 0.25.0→0.29.0，而 transformers 受 pillow 冲突钉死在 4.57.6，二者在 **docling engine worker 的导入链**上不兼容。同一条 `perceives parse-pdf` 命令：torch 2.10.0 → `Status: Success`（757B，表格正常）；torch 2.14.0 → `Status: Failed`，worker 报 `cannot import name 'AutoProcessor' from 'transformers'`，**连续两次确定性复现**。据此回退升级、维持 2.10.0。
      - **⚠️ 陷阱记录**：`DocumentConverter().convert()` **直接调用在 torch 2.14 下是成功的**（600B 正确 markdown），只有经 perceives engine worker 才失败。**只验证上游库本身会得出完全相反的结论**——运行时验证必须走本项目的真实调用路径。
    - **transformers `#678` / `#499`：dismiss 依据经实测证实**。撤掉 `pillow>=12.3.0` override 并要求 `transformers>=5.10.0` 后 `uv lock` **exit 1**；上游 METADATA 确认 marker-pdf 2.0.0 与 surya-ocr 0.22.1 均声明 `pillow<11`。首轮结论成立。
    - **附带订正**：marker-pdf **1.10.2（当前锁定版）本身也声明 `Pillow<11`**，现状已由 override 压过。故准确表述不是「升 marker 会把 pillow 降到 <11」，而是「会把一个**已验证**的 override 组合换成**未验证**的组合」——风险仍在，但归因需改写，勿沿用旧说法。
    - **方法论增补（本轮新得，与下方三条并列）**：④ **`override-dependencies` 会静默压过上游声明，故不能用它验证「某约束是否可行」**——必须用 `constraint-dependencies`（冲突即报错）。首轮一度用 override 试 `transformers>=5.10.0` 得到「能解析」的假象，正是栽在这里。⑤ **两个扫描器判据会打架**：OSV 对多数 torch advisory 无 `fixed` 记录，Dependabot 却按 GHSA 判定已修复；**该删哪条 ignore 只能以 `pip-audit` 实跑为准，不可从版本号推断**。
    - **收口**：CI ignore 条目 28→27（删 `PYSEC-2026-3447`）；`pip-audit` exit 0（`No known vulnerabilities found, 8 ignored`）；GitHub 侧 dismiss `#678` / `#499` / `#507`（均 `tolerable_risk`），并**刷新历史 dismiss `#492` / `#343` 的 comment**——二者原载「marker-pdf 1.10.2 crashes under 5.x (transformers.onnx removed)」「5.x upgrade breaks PDF pipeline」，正是已证伪口径，不刷新等于把刚清出仓库的腐化表述留在 GitHub 继续误导。
  - **方法论沉淀**：① **「上游已适配」不等于「可升级」**——须核对**全部**约束维度（本例 marker 的 transformers 已放开、pillow 仍封顶）；② **安全债决策应比较攻击面可达性而非 CVSS 分数**，否则会把可达高危换成不可达高危；③ **ignore 注释里的「阻断原因」会腐化**，其失效速度快于 CVE 本身——review 时须同时校验「原因是否仍成立」，而不只是「是否有新 fix」。
- **2026-09-14 轮次（19 条 open 告警核销；扫描分支错位这一前提首次被记录）**：
  - **本轮最重要的结论——Dependabot 只扫默认分支 `master`，而本仓开发落在 `feature/1.x.x`**。本轮 19 条 open 告警里有 6 条（`apps/cognizes` 系的 next×4 + vitest×1、perceives 的 accelerate×1）在 1.x.x 上**早已不存在**：cognizes 双项目已随 [PR #1132](https://github.com/ThreeFish-AI/negentropy/pull/1132)（`2817db6a`）整体删除，accelerate 已随 [PR #1131](https://github.com/ThreeFish-AI/negentropy/pull/1131) 升到 1.15.0（受影响区间 `<= 1.14.0`）。它们仍挂 open 只因 `master` 停在 `e70274ec`（2026-09-06）、落后 15 个提交。**诊断任何告警前必须先用 `git show origin/master:<manifest>` 与工作分支对照**，否则会对着已修好的东西反复「修」，或误判为修复失效。
  - **这 6 条刻意不 dismiss**：它们挂 open 是「master 落后」这一真实信号的投影，dismiss 会把信号抹掉、只留下面板好看。正确处置是等特性列车例行并入 master 后自然关闭。**dismiss 的适用面是「不能修」，不是「已修但未发布」。**
  - **真实受影响的 13 条及其消除路径**：
    - `next` 16.2.12 → **16.3.5**（ui / wiki，4 条 critical）。[GHSA-p293-qw3h-jr36](https://github.com/advisories/GHSA-p293-qw3h-jr36)（CVSS 9.0，Windows 宿主未认证 RCE）与 [GHSA-2xp9-vwfh-vxw4](https://github.com/advisories/GHSA-2xp9-vwfh-vxw4)（Image Optimization API 的 AVIF 路径 RCE）。**16.2 线无回溯补丁**（registry 至 16.2.12 为止），升 16.3.x 是唯一路径；目标取 16.3.5 而非最低修复版 16.3.3，因为 **16.3.3 是以停用 AVIF 图像优化换来的修复、16.3.4 才把 AVIF 正确恢复**，停在 16.3.3 等于用功能退化换安全。
    - `js-yaml` 4.3.1 → **4.3.2**（11 个 Remotion 视频工程，9 条 high）。[GHSA-2883-xcg3-v3hh](https://github.com/advisories/GHSA-2883-xcg3-v3hh)（CVSS 7.5，`maxTotalMergeKeys` 对空 merge 源不限流致 CPU 耗尽），经 `cosmiconfig@8.3.6` 传递引入。修法为在 `video/pnpm-workspace.yaml` 写 override 地板后重锁——该文件属 `skeleton.toml` 的 **frozen 档**，故 11 份追加内容逐字节相同，`verify_skeleton.py --strict` 保持「未登记漂移 0 处」。
  - **顺带消因（未告警但同属受影响区间）**：仓库根 `pnpm-lock.yaml` 的 `js-yaml@4.2.0` 落在同一 GHSA 的 `>=4.0.0 <4.3.2` 内，Dependabot 尚未标出。地板由 `>=4.2.0` 抬至 `>=4.3.2`。
  - **override 无上界会把补丁升级变成 major 跳跃（本轮踩中）**：首次只写 `js-yaml: '>=4.3.2'`，pnpm 当场解到 **5.4.2**（`latest` dist-tag）——而消费方 `@eslint/eslintrc` 声明的是 `^4.1.0`。补 `<5.0.0` 后才落到 4.3.2。**教训：安全地板 override 一律写闭区间**；仓库里 `@babel/core` / `undici` 早有同款处置，本条只是把它补齐到 js-yaml。
  - **next minor 升级的两处非显式回归（均非本仓代码缺陷，但会当场红 CI）**：
    1. `@next/eslint-plugin-next@16.3.x` **新增规则** `no-location-assign-relative-destination`（已核对 16.2.12 包内无此规则文件），命中 `AuthProvider.tsx` 的 `login` / `logout` 两处 `window.location.href`。二者都是**必须的整页跳转**——`/api/auth/login` 是 302 到外部 IdP 的 Route Handler，`router.push()` 无法承接跨源跳转；登出则须整页重载以丢弃客户端状态并让 Server Components 在已清空的 cookie 下重跑。故按仓库既有风格加带理由的定向豁免，而非改动认证行为。ui 的 `lint` 用 `--max-warnings=0`，新规则的 warning 会直接让 job 红。
    2. **16.3 的 `next build` 扩大了构建期类型检查范围**：wiki 的 `tests/components/WikiToc.test.tsx` 有一条已失效的 `@ts-expect-error`（`TS2578`）。该错误在基线上跑裸 `tsc` 同样报，但 **16.2.12 的 `next build` 不报、16.3.5 报**——即它是被升级**暴露**的存量债，不是被引入的缺陷。取证方式：`git worktree add --detach` 出基线树，分别跑 `tsc` 与 `pnpm build` 对照，这是区分「引入」与「暴露」的最短路径。
  - **验证**：ui 的 `lint` / `typecheck` / `typecheck:test` / `test`（123 文件 1015 用例）/ `build` / `test:e2e`（70 passed 1 skipped）全绿；wiki 的 `lint` / `test`（14 文件 122 用例）/ `build`（含 pagefind）全绿；`verify_skeleton.py --strict` 退出 0；influence 管线 288 passed，唯一失败 `test_source_ledger.py::test_real_map_derives_ep1_urls_byte_identical` 已在基线 worktree 逐字复现，与本次变更无交集。
  - **嵌套工程重锁的防破坏检查（沿用 I-175 的第 ④ 坑）**：11 次嵌套 `pnpm install --lockfile-only` **每次之后**比对根 `pnpm-lock.yaml` 的 md5，全程零变更。另：模板 `video-skeleton/video/` 只有 `package.json.tmpl` 没有 `package.json`，pnpm 会以 `Scope: all 0 workspace projects` **静默空跑**——须临时渲染出 `package.json`、重锁、再删除，否则模板锁文件被无声跳过，日后新集从第一天起就带着旧漏洞。

---

<a id="I-093"></a>

## I-093：Studio 左栏 Session 列表新增 Delete 选项与硬删除链路（2026-05-21）

- **表因**：用户希望在 Studio 页（`/studio`，根路径 `/` 重定向至此）左栏 `SessionList` 中提供一个 **Delete** 选项，把已归档或不再需要的会话**永久清理**。现有交互只有 Archive（active 视图归档）/ Unarchive（archived 视图恢复）/ 双击重命名，已归档会话无法在 UI 上彻底清除。
- **根因**：
  1. 后端 `apps/negentropy/src/negentropy/engine/adapters/postgres/session_service.py` 的 `delete_session()` 被有意重写为 `archive_session(archived=True)` 以维持 ADK 基类兼容契约——这是产品级"保护数据"决策，**不能**直接改回硬删除；
  2. 因此后端**缺失**真硬删除入口（无 `DELETE` 路由、无独立 service 方法）；
  3. 前端 `SessionList.tsx` 没有 `onDelete` prop，`useSessionListService` 没有 `deleteSession` 方法，BFF 转发层（`[sessionId]/route.ts`）只有 GET。
- **处理方式**：
  1. **后端**：在 `PostgresSessionService` 新增独立的 `hard_delete_session()`，直接 `DELETE FROM threads`（`Event.thread_id` 已声明 `ondelete="CASCADE"`，关联 events 由 PostgreSQL 级联自动清理）；保留 `delete_session()` 现有的归档行为不变，避免破坏 ADK 兼容契约；在 `sessions_api.py` 新增 **`@router.post("/apps/{app}/users/{user}/sessions/{id}/delete")`** 路由（**实机回归阶段发现 ADK 路由冲突**：初版使用 `@router.delete(...)`，但 ADK Web Server 已在 `DELETE /apps/.../sessions/{id}` 上注册自己的处理器，FastAPI 路由匹配先命中 ADK 版调用被重写为"归档"的 `delete_session`，让我们的硬删除路由形同虚设——curl 验证返回 `200 + null` 而非预期的 `200 + {status: ok}` 或 `404`。改走 `POST .../delete` 路径既绕开冲突，又与同模块 `archive`/`unarchive` 风格一致），调 `hard_delete_session()`，未命中返回 404；**review 补丁**：路由外层显式 `try/except ValueError` 抛 `HTTP_400_BAD_REQUEST`，与同模块 `_update_archive_state` 行为对齐，避免非 UUID 入参回落到 FastAPI 默认 500。新增集成测试覆盖：存在→True / 不存在→False / 已归档也可硬删 / events 级联清理 / 非 UUID 入参 → `ValueError`（5 个用例）。
  2. **前端**：在 `lib/agui/session-schema.ts` 新增 `aguiSessionDeleteResponseSchema`；`_request.ts` 新增 `buildSessionDeleteUpstreamUrl()`（路径含 `/delete` 后缀）；新建独立的 `app/api/agui/sessions/[sessionId]/delete/route.ts` 转发 `POST`（与 archive/unarchive 同构，body 承载 `app_name`/`user_id`）；`useSessionListService.ts` 新增 `deleteSession(id)`，采用与 archiveSession 同构的乐观更新 + 选中切换 + 日志范式；`SessionList.tsx` 新增 `onDelete` prop 与 `Trash2` 红色按钮（active + archived 两个视图都显示），ConfirmDialog 文案明确强调"永久删除……不可恢复"，cancel autoFocus 防误触；`home-body.tsx` 注入 `onDelete={deleteSession}`。
  3. **修复同期发现的 race**：archive/unarchive 现有范式中"在 `setSessions((prev) => { nextActiveId = prev[0]?.id ?? null; ... })` 回调内赋值闭包变量、紧随其后读它"在 React 18+ 的 lazy reducer 调度路径下会读到 `null`（已在 vitest 用例中复现）。`deleteSession` 改用同步预计算：直接读 `sessions` 闭包值 → 过滤 → 算 `nextActiveId` → 再 dispatch `setSessions(remaining)`，把 `sessions` 加入 useCallback 依赖。
  4. **实机回归证据**（cancun-v1 工作区独立栈，后端 3293 + UI 3193）：创建测试 session → DB 写入确认 → 通过 cancun-v1 BFF `POST /api/agui/sessions/{id}/delete` 返回 `HTTP 200 + {"status":"ok"}` → DB 中该行 `remaining=0`，端到端链路（BFF transport → POST /delete 后端路由 → hard_delete_session() → DELETE FROM threads SQL → events 级联清理）全通。删除不存在的 session 通过 BFF 返回 `502 AGUI_UPSTREAM_ERROR`（透传上游 404），与 archive/unarchive 既有错误包装行为一致。
- **后续防范**：
  1. **"破坏性 UI 操作"必须满足三层防御**：(a) destructive 红色按钮 + cancel autoFocus（视觉与默认焦点）；(b) ConfirmDialog 文案明确写"不可恢复"并陈述清理范围；(c) 后端 service 与 ADK 标准接口解耦命名（`hard_delete_session` ≠ `delete_session`），避免后续重构悄然回退；
  2. **`setState((prev) => { 闭包外赋值; return next; })` 是反模式**：若 dispatch 后立即需读取赋值结果，应同步预计算或将相应状态加入 useCallback 依赖。React 18+ reducer 并非紧跟 dispatch 同步执行，存在 lazy 评估路径；archive/unarchive 现有代码同样有此潜在 race，可在未来按本次修复范式重构；
  3. **后端 ADK 兼容接口**（`delete_session` / `update_session` / `list_sessions` 等）若要新增正交语义，须新增独立方法 + 路由，禁止覆盖基类约定；
  4. **events 表级联**：`Event.thread_id` 的 `ondelete="CASCADE"` 是本次硬删除可行的前提；新增涉及 `threads` 表的硬删除调用前必须确认这一前提仍成立；
  5. **ADK 路由抢占检查**：凡是新增 `apps/{app}/users/{user}/sessions/{id}/...` 或 `apps/{app}/users/{user}/sessions` 下的路由，须先确认 ADK Web Server 是否在同路径同 method 上已注册——可通过 `curl` 真实请求验证（200 + 非预期 body 即说明被 ADK 抢占）；若冲突，优先在路径加业务后缀（如 `.../delete`、`.../archive`）改走 POST，而非企图覆盖 ADK 注册。单测无法发现这类冲突（只能在真实 FastAPI app 装配的运行时复现），属于"集成 / 实机回归不可替代"的典型场景。
- **同类问题影响**：
  - 其他模块（Skills、Knowledge Documents、Wiki Publications 等）若已有"软删/归档"语义而后续要新增"永久清理"入口，应直接复用本案范式：独立 Service 方法 + 独立 HTTP 动词路由 + UI 二次确认 + 同测试范式；
  - 全仓库 `setState((prev) => { 闭包赋值 })` 范式可借此机会做一轮 review（grep `let \w+: .*?\| null = null;\s*setSessions`），按需重构。

---

<a id="I-094"></a>

## I-094：PDF → Markdown 学术论文 1:1 还原：图片宽高丢失 / 公式静默丢弃 / 首页双栏误判（2026-05-25）

- **表因**：Knowledge Base → "Harness Engineering" Corpus → Documents View 渲染学术论文（Context Engineering 2.0 PDF）时三类失真：
  1. ASI / GAIR 小 logo 被放大到接近全宽，Figure 1 也呈现压扁，所有图均无显示尺寸；
  2. 论文「Theoretical Framework」章节有 7 条编号块公式，最终 Markdown 仅含 2 条 `$$..$$`；
  3. 首页 `## Abstract` 标题被错排到 Abstract 正文与 Figure 1 之后，作者署名 / Github / SII Context badges 也散乱于其间。
- **根因**（三处独立根因，碰巧叠加于同一回归现场）：
  1. **图片宽高链路断裂**：`apps/negentropy-perceives/src/.../pipeline/stages/pdf/assembly.py` 的 `_image_to_markdown()` 历史实现只发 `![alt](path)`，丢弃 `ExtractedImage.width`/`height`；`MarkdownFormatter._restore_image_placeholders()` 又仅服务于 HTML→Markdown 链路（依赖 sentinel registry），PDF 链路完全旁路。即使加上宽高，下游 negentropy 主应用 `apps/negentropy/src/.../knowledge/ingestion/extraction.py:_rewrite_markdown_image_links` 又只匹配 Markdown `![]()` 形式，把 HTML `<img>` 的相对路径漏改写，致前端 404。
  2. **MinerU v3.x content_list.json schema 错位**：`apps/negentropy-perceives/src/.../pdf/engines/mineru.py::_extract_formulas` 用 `item.get("latex")` / `page_no` / `format` 取字段，而 MinerU v3.x 实际写入 `text`（已含 `$$..$$` 包裹）/ `text_format`（"latex"）/ `page_idx` / `bbox`。Strategy 1 因此返回空，仅靠 Strategy 2（markdown 正则）兜底；后者无 bbox/page_number，公式被丢给 `_orphan_block_formulas` 做文本匹配，命中率低至 2/7。同时 `formula_extraction.py` 中 MinerU 工具的 `ExtractedFormula(...)` 构造也漏传 `bbox=`，结构化公式失去定位锚点。
  3. **首页双栏误判**：`assembly.py` 几何 gap 检测把页 0 的 18 个元素（两侧装饰 logo + 居中正文）判为双栏：max_gap=94.88pt 略超 max(x_range*0.25, 80)=91pt，split_x≈215。所有 ≥255pt 的正文段落走"全宽"判定到 col 0，而 affiliation / badges / Abstract heading（width 45） / Figure 1 Y 轴标签等**装饰性短元素**被分到 col 1。排序 `(page, col, y0, x0, reading_order)` 把 col 1 整批挪到 col 0 之后，Abstract H2 因此与其 body 段被拆散，错排到 Figure 1 下方。
- **处理方式**：
  1. **图片宽高（Fix #1）**：`assembly.py::_image_to_markdown` 改输出 HTML `<img src alt width height style="max-width:100%;height:auto;" />`，宽高优先取 `image.bbox`（PDF 点坐标，即原版视觉显示尺寸），bbox 缺失时退化到 `image.width/height` 像素分辨率，全空降级 Markdown；同时把 `_dd` 去重逻辑里的 alt 文本提取扩展为同时支持 `![]()` 与 `<img alt="...">`。`extraction.py` 增 `_HTML_IMG_SRC_RE` 与 `_iter_image_src_matches()`，让 `_extract_markdown_image_refs` 与 `_rewrite_markdown_image_links` 两侧同时覆盖两种语法，避免 HTML img 的相对路径漏改写。新增 `tests/unit/test_assembly_helpers.py::TestImageToMarkdown`（6 用例）锁定 bbox 优先 / 像素退化 / 极端降级 / HTML 转义 / 异常 bbox / caption-as-alt 契约；`tests/unit_tests/knowledge/test_extraction_image_assets.py` 增 4 用例覆盖 HTML img 提取与重写。
  2. **MinerU v3.x 公式（Fix #2）**：`mineru.py` 给 `MinerUFormula` 加 `bbox` 字段；`_extract_formulas` Strategy 1 改读 `text` / `text_format` / `page_idx` / `bbox`，并剥离 `text` 字段开头的 `$$..$$` 或 `$..$` 包裹得到纯 LaTeX；同时把剥离后的纯 LaTeX 写入 `seen_latex`，与 Strategy 2 的 markdown 正则提取（同样是纯 LaTeX）实现互通去重。`formula_extraction.py` 的 MinerU wrapper 补 `bbox=getattr(f, "bbox", None)` 透传到 `ExtractedFormula`。`tests/unit/test_mineru_engine.py::TestMinerUStructuredExtraction` 增 2 用例：v3.x text/text_format/page_idx/bbox schema 全字段断言、以及 Strategy 1 与 Strategy 2 互通去重断言。
  3. **首页双栏误判（Fix #3）**：`assembly.py` 双栏检测在原"max_gap > max(0.25*x_range, 80)"几何阈值之上增加稳健性二次校验——要求每列至少含 **3 个宽度 ≥100pt 且非跨栏（width ≤ 0.7*x_range）** 的"实质性元素"，否则强制降级单列。该校验对真正双栏 ACM/IEEE 论文（每列 10+ 段正文）零影响，但能让"首页 / 报告封面"这类"装饰性元素散落 + 中央单栏正文"场景正确归一。
- **可观测验证**：连续 5 次浏览器实机回归（chrome_devtools 接入用户主 Chrome），三次 refresh_markdown：
  - **v3（image fix）**：37/37 张图 HTML `<img>` + width/height；图片显示尺寸符合 PDF 视觉比例（ASI logo 35×27 px、Figure 1 406×199 px）。
  - **v4（column fix）**：开启临时 `NE_DEBUG_ASSEMBLY_P0=1` env 调试日志，确认页 0 全部 18 个元素归到 col=0；markdown 顺序：logos → Title → Authors → Affiliation → Badges → Quote → **Abstract H2 → Abstract body** → Figure 1 → labels → caption → footnote，与 PDF 视觉一致。调试日志在诊断结束后已从代码中移除。
  - **v5（formula fix）**：block formulas 从 2 → 6（与 content_list.json 的 7 条相比 86% 完整，剩 1 条 165 char 长式因 `_sanitize_latex` 或 fingerprint dedup 未入栈，待后续二次抛光）；KaTeX 在 UI 端正常渲染 `Char: E → P(F)\tag{1}` 等公式。
- **后续防范**：
  1. **工具版本 schema 漂移监测**：MinerU / Docling / Marker 等深度学习引擎升大版本时（如 v2.x → v3.x）极可能悄然改 content list 字段名。新增"全字段断言"型单测（同时校验 `text`/`text_format`/`page_idx`/`bbox` 四字段被正确读取），比"length ≥ N"型断言更早暴露字段名错位类回归。
  2. **跨语法重写覆盖**：当一端切换图片输出形式（Markdown ↔ HTML），所有依赖该形式做正则匹配的下游链路（rewriter / dedup / ref extractor）必须同步扩展，并通过"混合语法 doc order 保序"型单测锁定。
  3. **几何启发式必须配上"含义校验"**：纯几何 gap / IoU / 比例阈值在装饰性元素与正文混杂的页面极易误判。增加"列含义校验"（substantial element count）这类语义层兜底，能在不影响真双栏召回的前提下显著降低首页/封面误判。
  4. **临时调试日志的纪律**：env-gated debug 块（如 `NE_DEBUG_ASSEMBLY_P0`）适合一次性根因定位，但**修复落地后必须移除**，避免在生产代码中长期留存"诊断脚手架"；同时把诊断中得到的核心数据（bbox + content preview）转化为回归用例的 fixture，让今后的同类问题不必再依赖临时探针。
  5. **`uv run pytest` 跨包验证**：本次同时改了 `apps/negentropy-perceives/` 与 `apps/negentropy/` 两个包，必须分别在两个包目录下 `uv run pytest` 验证，避免单包验证遗漏。
- **同类问题影响**：
  - 其他 PDF 元素提取（Tables / Code blocks / Footnotes / Captions）若也读取 MinerU content_list 字段，需同步审视 v3.x schema 兼容；
  - `_rewrite_markdown_image_links` / `_extract_markdown_image_refs` 的双语法覆盖思路可推广到任何"前后端约定的 Markdown 扩展语法"（如 footnote、KaTeX block、Mermaid block）的转换链路；
  - 几何分栏判断模式在长报告、产品 deck 类 PDF 上将持续出现误判，substantial-element 校验应作为通用启发式入库。

### 第二轮迭代（2026-05-25 补强）

继续对比 PDF 与 Markdown 后定位 3 处额外根因，承接 I-094 主条目继续抛光：

- **长公式被 `_deduplicate_approximate_paragraphs` 误删（commit `61f2cf26`）**：``M_l = f_long(c ∈ C : w_importance > θ_l ∧ w_temporal ≤ θ_s)`` 长公式与同章节 ``M_s = f_short(...)`` 共享 ``M``/``f``/``c``/``\theta``/``\in`` 等大量令牌，``_normalize_paragraph_breaks`` 在 ``$$`` 与 LaTeX 之间插入空行后把数学块拆为 3 段，Jaccard 相似度比对致整段被误删。修复：``MarkdownFormatter`` 新增 ``_protect_math_blocks`` / ``_restore_math_blocks`` 范式（与 ``_protect_code_blocks`` 对称），format() 入口把 ``$$\n..\n$$`` 块替换为 ``%%MATHBLOCK_<uuid>%%`` 占位符，整个管线视其为原子单元，末尾 ``_cleanup_math_blocks`` 后统一还原；同步给 ``_deduplicate_approximate_paragraphs`` 内嵌 ``_is_math_block`` 防御性兜底。回归：公式 6/7 → 7/7。
- **公式视觉区"字符流文本"漏过滤（commit `d8c1d2a7`）**：``_block_overlaps_special`` 的几何检测（含 8pt bbox 膨胀）对"公式视觉区垂直之上 / 之下几十 pt 的字符流文本"覆盖不足；同时 ``_formula_eq_nums`` 仅识别 ``(N)`` 形式编号，遗漏 MinerU 输出的 ``\tag{N}`` 大括号形式。修复：``assembly`` 新增 ``_formula_text_signature`` 字符级扁平签名归一化（剥 LaTeX 命令 / 大括号 / 标点 / 空白 / Unicode 数学符号，仅留 ASCII 字母数字小写），以及 ``_text_block_matches_formula`` 语义层兜底；``_formula_eq_nums`` 同时收集 ``\tag{N}`` 编号。回归：``M l = f long (...)`` / ``M l = f short (...)`` / ``f transfer ...`` / ``e ∈E rel Char ( e ) (2)`` 等 4/5 字符流碎片清零，仅余 1 处极短 ``C = [``（5 字符，无 ``(N)``/无 Unicode 数学符号，无明确过滤信号）。
- **二轮防范要点补充**：
  1. **多层防御**：纯几何（bbox 膨胀）+ 字符级签名（跨形式等价）+ 符号锚定（``(N)`` / ``\tag{N}``）三层组合才能高召回过滤公式冗余文本，单一手段都有死角；
  2. **占位符保护范式可复用**：``_protect_*_blocks`` / ``_restore_*_blocks`` 模式可推广到任何"内部内容不应被任何 formatter 步骤修改"的块级元素（数学块、Mermaid 块、ASCII art 等）；
  3. **跨形式签名的最小启用长度**：字符级扁平签名 ≥20 字符是经验阈值，更低易在短公式（如 ``\alpha = 0``）上产生假阳性匹配，更高漏过中等长度公式；
  4. **临时调试 env-gated 探针**：``NE_DEBUG_FORMULA=1`` 可在二轮根因定位中快速暴露 7 公式如何在 ``add → join → format → final`` 各环节流转，确认是 ``format()`` 内部某步骤丢弃，比再加 print 高效得多。该探针修复落地后已移除。

### 第三轮迭代（R10，2026-07-05）：Self-Improving Agents 综述（88 页 / 双栏 / 数学密集）

以 88 页新维度 PDF 为回归基线，暴露并修复 **9 类失真**（Q6 为伪命题）。完整逐项根因 / 修复 / 单测见 [pdf-harness-engineering-parity.md §9](./pdf-harness-engineering-parity.md#9-r10-增量self-improving-agents-综述88-页--a4-双栏-latex)，此处仅记跨上下文复用要点：

- **两类 auto_batch 跨切片状态泄漏**（同源根因）：
  - **Q2 标题层级**：assembly 2.1 级联 `_first_h1_seen` 是 per-slice 局部状态，切片 N>0 首标题被误册封 H1。修复：`slice_index` 贯穿 pipeline，切片>0 不册封。
  - **Q4 公式跨切片泄漏**：MinerU 引擎 pool 复用时 `_ensure_output_dir` 缓存目录，某切片解析失败时 `rglob` 命中前切片遗留 `content_list.json`，静默继承其全部公式/表格/图片。修复：每次 `convert()` 用独立子目录隔离。
- **三类仅浏览器渲染态可见的失真**（DB markdown 层不可见，实机验证发现）：Q7 figure 过度捕获（`_expand_figure_bbox` 把 Abstract 底纹框烘入图）、Q8 KaTeX ParseError（裸花括号失衡 + `\aftergroup` 等不兼容 primitive）、Q9 公式双份并存（inline 文本流 + block 未去重）。
- **防范要点**：
  1. **auto_batch 无共享可变状态铁律**：凡引擎/组装状态在切片间复用，产物目录须 per-call 唯一，级联/册封类状态须显式接收 slice_index；
  2. **resume 缓存 + 进程热更盲区**：改 perceives 代码验证同一 PDF，必须①重启 MCP 进程（Python 无热重载）②清 `.batch_state/` checkpoint，否则 resume 复用旧切片跳过新代码——本轮曾因此白跑 2 次 re-ingest；
  3. **1:1 还原验收必须走到浏览器渲染态**：Q7/Q8/Q9 在 DB markdown 层均"看似正确"，仅 KaTeX/图片渲染后才暴露；
  4. **NFKD 折叠是 Unicode 数学↔LaTeX 跨形式去重的前提**：仅保留 ASCII 会把数学字母块（U+1D400–1D7FF）签名坍缩，须先 `unicodedata.normalize("NFKD")`；
  5. **figure caption 双源**：多数 figure caption 已烘入 region PNG 像素，wiki/ui 不宜再从 alt 渲染 figcaption（双图注）。
  6. **Codify 沉淀（2026-07-05）**：本轮洞察已对齐进三件套——巡检派生 Routine 的 `PATROL_SYSTEM_PROMPT`（`engine/routine/patrol_prompt.py`）step 1 前置 `rm -rf output/.batch_state`（CLI 不暴露 `--no-resume`，只能靠清 checkpoint 生效）；Skill 双 twin（`.agent/skills/pdf-fidelity-restore/SKILL.md` + `skill_templates/pdf_fidelity_restore.yaml@1.1.0`）补「热更铁律 / 关键洞察」并修 perceives 死链，经 migration `0090` 非破坏重播到 live DB 全局技能行（`is_global`，供一核五翼）。

### 第四轮迭代（R11，2026-07-05）：同基线长尾抛光（封面 icon / URL 拆分 / 引用括号 / 数学下标 / 度数）

R10 闭环后继续在**同一 88 页综述基线**上做渲染态长尾抛光，挖出 R10 之后剩余的 6 类失真（A/B/B2/C/D/F）。完整逐项根因 / 修复 / 单测见 [pdf-harness-engineering-parity.md §10](./pdf-harness-engineering-parity.md#10-r11-增量self-improving-agents-综述长尾抛光同基线深化)，此处仅记跨上下文复用要点：

- **D（数学下标/上标拍平）是本轮主菜，亦最难**：根因在 PyMuPDF 把 ``U_t`` 抽为「主字号 span + 更小更低 baseline 的 sub span」，plain `" ".join` 拍平为 ``𝑈𝑡``、经 `_normalize_unicode_math` 包成 ``$Ut$``（无下标）。修复需在 text_extraction `_extract_chunk` 阶段，对含数学字体的块用 `FormulaReconstructor.reconstruct_line_formulas` 逐行重建（sub/sup → ``_{...}``/``^{...}``，包 ``$...$``）。下游 formatter 的 `_normalize_unicode_math` split-and-skip 天然保留既存 ``$...$``，零冲突。
- **D 一阶段上线即触发 25 处 Double subscript KaTeX ParseError**（``M_{\theta}_{t}``），DB 层完全不可见，仅浏览器实机暴露——再次印证「1:1 验收必须走到浏览器渲染态」。D2 用「连续同型 sub/sup 合并为单 ``_{...}``」修复。
- **几何启发式两个易错锚点**：(a) `normal_size` 取 ``max(sizes)`` 而非众数——纯数学行 sub span 数量 > base 时众数会被拉到 sub 字号；(b) baseline 取自「正文字号 span 的 origin」而非所有 span 中位数——多 sub 行的中位 origin 会被 sub 拉低。两个锚点错任一都会致 sub 误判 normal、漏 ``_{}``。
- **零成本红利：B/B2 修 URL 后 GFM autolink 免费恢复 278 处超链接**。修 ``https: //`` 与路径拆分后，裸 URL 由 remark-gfm 自动渲染 ``<a>``，无需额外链路。
- **citation 年份正则的字母消歧后缀陷阱**：``\b2026\b`` 在 ``2026b`` 处无词边界，须 ``\b2026[a-z]?\b``；初版漏此致 5 处 letter-suffix 引用未收紧。
- **同形字符的语义边界**：U+25E6 ``◦`` 在表格是 partial-support 标记（合法）、在度数位是 ``°`` 误代（缺陷），用「数字前缀」作语义守卫精准区分；``§`` 在 ``§8.2`` 是章节号、在 ``§ GitHub`` 是 icon-font mojibake，用「按钮词上下文」区分。
- **防范要点**：
  1. **几何启发式须锚到「正文」基准**：normal_size = max（base 最大）；baseline = 正文字号 span 的 origin。两个锚点都对「sub 主导的纯数学行」稳健。
  2. **连续同型 sub/sup 必须合并**：per-span ``_{...}`` 会产生 ``M_{a}_{b}`` Double subscript；用 pending buffer 收集同型组、一次性 ``math_text_to_latex`` 处理（保留 ``\theta t`` 字母间空格）。
  3. **re 的 ``\u`` 与 Python 字面量 ``\u`` 语义不同**：raw 串 ``r"◦"`` 在 re 报 ``bad escape \u``；用非 raw 串或字面字符。
  4. **D 类改动验收看浏览器 KaTeX 错误数**，DB ``_{}`` 计数不反映双下标错误。

### 第三轮迭代（2026-05-25 端到端质量回归：断字 / 公式漏检 / 标题误判 / TOC 错乱 / 图片孤儿）

第二轮收尾后切到 71 页双栏 LaTeX 论文 `50714_Agent_Harness_Engineerin.pdf` 做端到端基线回归，再次定位 5 类独立根因（与第一/二轮正交、可单独 cherry-pick）：

- **表因**：以 71 页双栏 LaTeX 论文为基准实测发现 5 类高发缺陷：跨行断字 218 处全部残留、`formula_extraction` Stage 被 selector 整段短路（71 页学术论文仅识别 0 个块级公式 / 2 个 inline）、作者署名 + Table N: caption 被 PyMuPDF 文本块识别为 H4 大字号 heading 污染目录、docling 提取的目录页 (TOC) 表格列对齐错乱（首行 `| 1 | 1 | 1 |` 而非 `| 1 | Introduction | … | 4 |`）、矢量图渲染落盘但 markdown 末段被 caption/IoU 去重链路误删导致"图片孤儿"（disk vs markdown_refs 不一致）。
- **根因**：
  1. **断字**：`markdown/formatter.py::_typography_inner` 无 `[a-z]- [a-z]` 合并规则，PyMuPDF 跨行 `word-\nword` 被 assembly 折行为 `word- word` 后无处复合；
  2. **公式漏检**：`pipeline/stages/pdf/quick_scan.py::FitzQuickScanner._run` 固定扫描前 10 页（`scan_pages = min(10, end_page - start_page)`），而该 PDF math font span 集中在 page 16/18/47/62，前 10 页一无所获 → `has_formulas=False` → ProfileAwareSelector 短路 `formula_extraction` 整个 Stage；
  3. **作者署名 / Table caption 误判**：`_is_author_byline` 要求 unicode 标记 `∗†‡` 或 `len < 80`，但本文 15 位作者用 ASCII `*` 且超长；`Table 2:` / `Table S2:` 等被 PyMuPDF 大字号识别为 heading 时无任何降级路径；
  4. **TOC 错乱**：docling 表格结构识别在目录页（章节号 + 点 leader + 页码 4 列）的 cell merge 错乱不可挽救，且学术 PDF 的 Markdown 阅读不需要重建 TOC（H2/H3 自然导航）；
  5. **图片孤儿**：`markdown/image_ref_normalizer.py::normalize_image_references` 只做两阶段（占位符替换 + 路径规范化），无第三阶段"已落盘但 markdown 无引用 → 末尾追加"兜底；
  6. **货币 vs LaTeX 边界**：`pdf/math_formula.py::_MATH_DELIMITERS` 的 inline `$ ... $` 正则跨段贪婪匹配，把 `$0.30/MTok … $2.86M … $200 to $125` 三对货币号当作 math 保护整段，连锁导致区域内 `gener- ator` 等断字逃过 typography 修复（修 hyphenation 时连锁暴露）。
- **处理方式**：
  1. **`formatter._typography_inner`** 增加 `re.sub(r"([a-z])- ([a-z])", r"\1\2", text)`，仅匹配 ASCII 小写两侧，复合词（`state-of-the-art`）、数字范围（`20- 30`）、专有大写边界（`X- Ray`）自然不命中；
  2. **`pdf/math_formula._MATH_DELIMITERS`** inline 段改为 `(?<!\$)\$(?![\$\d])[^$\n]+?\$(?!\d)`：开头不跟数字 + 不跨行 + 结尾不接数字，三层防御 USD 货币误识；
  3. **`quick_scan`** 新增 `_compute_scan_page_indices(start, end, max_scan=15)`：1/3 前段 + 1/3 中段（均匀步长）+ 1/3 末段，覆盖学术论文方法/实验/附录章节的特征信号；
  4. **`assembly`** 扩展 `_is_author_byline` 识别多作者 `Name 1,2,*` ASCII 模式（regex `[A-Z][A-Za-z\-]+(?:\s+[A-Z][A-Za-z\-]+)*\s+\d+(?:,\s*\d+)*(?:,\s*\*)?`），并把作者署名 / Table caption 误判 heading 从"continue 跳过"改为"降级为段落"（保留信息脱离层级）—— 新增 `_byline_to_paragraph`、`_table_caption_to_paragraph`；
  5. **`assembly`** 新增 `_is_toc_table_text(text)`：GFM 表格行 ≥3 + 点 leader 行 ≥2 或章节编号行 ≥3 + 页码列 ≥2 三条件同时满足，文本块和 table_extraction 输出两处都跳过；
  6. **`image_ref_normalizer`** 新增 Phase 3 `_append_orphan_images`：basename 不在 markdown 引用集的图片按列表顺序追加到文档末尾，带显式 HTML 注释标记 `<!-- orphan images appended -->`，可通过 `append_orphans=False` 关闭以保持旧合约；
  7. **测试**：5 个新单测套件覆盖（hyphenation 7、math protection 货币 2、quick_scan sampling 6、assembly byline filter 14、TOC filter 6、image ref orphan 5 + 既有 21）= 共 61 个新单测 + 1 个集成测试套件（7 例）；
  8. **golden 特征签名** 落 `tests/fixtures/pdf/harness-engineering/expected_signature.json`：计数 + 容差 + must_contain / must_not_contain 关键子串，集成测试 `tests/integration/test_pdf_harness_engineering_parity.py` 默认 CI 跳过（`@pytest.mark.slow`），本地手跑；
  9. **端到端实机验证**：accra-v1 启独立 perceives MCP（port 2993）+ 临时切换 corpus extractor route 到新 server，通过 backend `POST /knowledge/base/{corpus_id}/documents/{document_id}/refresh_markdown` 重提取，UI 上 `chrome_devtools` 截图对照 PDF 多页（封面 / 双栏 / Figure 5 / Section 8.6 / References 列表），所有断字 / 误判 / TOC 残留全部消失，13 张图片正确缩放显示（width 属性透传 + `[&_img]:h-auto`）。
- **量化效果**（全本 71 页）：
  - 断字残留 218 → 0；
  - formula_extraction 由 `skipped:profile:no_has_formulas` 改为命中 `mineru` 引擎抽取 3 个块级公式；
  - 误判 H4 由 2 个（作者行 + Table S2）→ 0；
  - TOC 区从 83 行错乱表格 → 干净（仅保留 `## Contents` 标题）；
  - 全本耗时 60s（mineru 漏跑）→ 180-300s（mineru 公式抽取 200s+ 是固有开销，layout_analysis 80s，合计在 ≤320s 范围内可接受）；
  - 切片前 5 页 24s（< 30s 目标）；
  - 既有单测 525 例无回归。
- **三轮防范要点补充**：
  1. **`reverse-dedup` 反向去重一律走"降级而非丢弃"**：assembly 阶段对疑似"作者 / caption / TOC / 元数据"的 heading 识别，默认降级为段落或加粗段落，保留信息；只有完全无信息密度的页眉/页脚（如纯页码、DOI 行）才直接 drop。错误丢弃比错误保留更难诊断；
  2. **`quick_scan` 任何"前 N 页扫描"启发式都是坑**：长文档（论文、书、报告）的特征分布从来不集中在开头；任何选项扫描必须用 first/middle/last 三段策略；
  3. **`$ ... $` inline math 正则跨行禁用 + 货币号 negative lookahead**：`$200 to $125` 是真实学术论文（NLP/Economics）的常见结构，必须设计成不可误匹配；
  4. **图片"落盘 vs markdown 引用"是独立的失败维度**：image_extraction 成功 != markdown 包含；最终 assembly 阶段对所有持久化的图片必须有兜底引用（孤儿追加 + 显式注释，便于审查）；
  5. **学术 PDF 质量回归必须双 PDF 守护**（target + `2603.05344v3.pdf` 之类的相邻样本），每次改 assembly 反向去重前后跑双 PDF 计数签名，diff >10% 触发 review；
  6. **端到端验证不能只靠 CLI**：accra-v1 工作区独立的 perceives MCP + 临时切 corpus extractor route 是低侵入的端到端验证范式，可复用到其他 PDF/Webpage extractor 改动；
  7. **UI 透传 `<img width height>` + `[&_img]:h-auto` 是高保真渲染的关键**：perceives 端为每张图输出尺寸属性后，UI 自适应缩放无需任何额外改动（[DocumentMarkdownRenderer.tsx 现状](../apps/negentropy-ui/features/knowledge/components/DocumentMarkdownRenderer.tsx)），保持这个契约不要回退。
- **三轮同类问题影响补充**：
  - 任何"学术 / 长文档"型 PDF（arXiv、ICLR、NeurIPS 等）经过 `parse_pdf_to_markdown` 都会受益；本期回归基准 `2603.05344v3.pdf` 已确认无退化（14 公式 / 23 图 / 18 代码块 / 9 表全部正常）；
  - `quick_scan` 三段采样、formatter 货币号防误识、TOC 表抑制三个改动**正交独立**，可按需 cherry-pick；
  - `extractor_routes.targets[].timeout_ms` 在 corpus config 中需要为学术论文体量调到 600s+（默认 300s 在 71 页 + mineru 公式抽取下偶发超时）—— 本期已 UPDATE 该 corpus，新建 corpus 时需同步把 `parse_pdf_to_markdown` timeout 默认值上调或暴露 UI 配置项；
  - 端到端实机验证范式：a) 独立工作区起 perceives MCP（不同 port），b) 临时更新 `corpus.config->extractor_routes->file_pdf->targets[].server_id/url` 指到新 MCP，c) `POST .../refresh_markdown` 触发重提取，d) 验证完后回滚 corpus config。

### 第四轮迭代（2026-05-26 unseen 样本 Context Engineering 2.0 驱动）

第三轮收尾后切到 28 页混合双栏 + 大量图表 + 多语言作者名（中文 / 葡萄牙文 / 德文）的 unseen sample `Context Engineering 2.0: The Context of Context Engineering.pdf` 做端到端 1:1 还原验证，再次定位 6 类独立根因（与前三轮正交、可单独 cherry-pick），全部修复后字符数从 131369 → 113979（-13.2%），图片引用从 93 → 11（孤儿重复 + 装饰小图全部清空，仅保留 8 张真实 figure + 3 张真孤儿）：

- **表因**：以 Context Engineering 2.0 论文为驱动样本端到端实测发现 6 类高发缺陷：``\`\`\`algorithm`` 代码块误判（Section 2.1 / 5.3 正文被整段包装为算法代码块，引入数百行重复 PDF 文本）；装饰性小图（SII 章节图标、脚注上标，bbox 20×22 pt）逃过渲染像素 50px 过滤被当作正常图片输出；文档末尾整段重复追加 56 张孤儿图（与正文已渲染的 HTML img 1:1 重叠）；章节复合编号 `3.1.1` → `3. 1.1` 拆裂被 markdown 误识为有序列表；多语言作者名变音字符断裂 `Pok ´ emon` / `Baltru ˇ saitis` / `Westh ¨ außer` / `Perdig ˜ ao`；list formatter 把已合并的复合编号在管线末端再次拆开。
- **根因**：
  1. **algorithm 误判**：`markdown/algorithm_detector.py::detect_algorithm_regions` standalone 路径仅评分 ≥ 7 不够。学术 PDF 段落含 `if/for/then` 英文高频词命中关键字 +5（封顶）、`∈/≤/∧` 数学 Unicode 字符命中特殊字符 +2，恰好凑齐 standalone 阈值 7 分，整段被误包装为 ```algorithm``` 代码块；
  2. **装饰小图过滤穿透**：`pdf/extraction/image.py::extract_images_from_pdf_page` 按渲染像素 `< 50px` 过滤，对原图 ≥ 50px 而 PDF 显示尺寸仅 20×22 pt 的装饰图标无能为力（典型 SII 章节图标在 fitz 中原图分辨率正好 50px 起步）；
  3. **孤儿图重复追加**：`markdown/image_ref_normalizer.py::_append_orphan_images` 仅扫描 markdown 语法 `![alt](path)` 判定引用关系，但 `assembly._image_to_markdown` 为承载 PDF 原始显示尺寸把所有图渲染为 HTML `<img src="..." width="..." height="..." />` 形式，导致主体已用 HTML 引用的 56 张图全部判为孤儿，在末尾整段重复追加；
  4. **复合编号 span 断裂**：PyMuPDF `page.get_text("dict")` 经常把章节编号 `3.1.1` 拆为多个 span（`3.` + `1.1`），`FitzTextExtractor` 块拼接采用 `" ".join` 后输出 `3. 1.1 Foo` 形态；
  5. **变音字符 PDF 拆解**：PyMuPDF 把 `Pokémon` / `Baltrušaitis` 等含组合变音字符（acute / caron / diaeresis / tilde / grave / circumflex）的词在 PDF 中拆为 `base + 独立间隔符号 + 后续字母`，`" ".join` 拼回 `Pok ´ emon` 形态，破坏非英语作者名 / 专有名词 / 参考文献可检索性；
  6. **list formatter 二次拆裂**：`MarkdownFormatter._format_lists` 正则 `^(\d+)[\.\)]\s*(.+)$` 把 `3.1.1 Foo` 解析为 `\1='3', \3='1.1 Foo'`，强行输出 `3. 1.1 Foo`，撕裂 FitzTextExtractor 已合并的复合编号（与根因 #4 是同一缺陷的两个独立触发点）。
- **处理方式**：
  1. **`markdown/algorithm_detector.py`** 新增 `_has_pseudocode_skeleton` 守卫：standalone 路径除评分 ≥ 7 外还要求出现 `Require/Ensure/Input/Output` 结构化头部或 ≥ 3 行 `N: step` 编号步骤。+ 3 个新测试覆盖正负样本；
  2. **`pipeline/stages/pdf/image_extraction.py`** 在 raster 路径上对 `bbox` 维度 ≤ 24pt 的光栅图做二次拦截，与矢量 figure 渲染分支（< 20pt）形成梯度防御。阈值 24pt 而非 20pt 留 ±2pt 栅格化抖动余量。+ 2 个新测试；
  3. **`markdown/image_ref_normalizer.py`** 扩展 `_append_orphan_images` 引用集识别：新增 `_HTML_IMG_SRC_RE` 同时扫描 `<img src="...">` 标签，按 basename 匹配；同时支持 `/api/documents/<id>/assets/<basename>` 后端重写路径。+ 3 个新测试；
  4. **`pipeline/stages/pdf/text_extraction.py`** 在 `_extract_chunk` 块拼接后加入 `re.sub(r"\b(\d+)\.\s+(\d+\.\d+(?:\.\d+)?)\b", r"\1.\2", text)` — 模式在自然语言中极罕见，不会误伤普通有序列表、年份句号、小数表达。+ 11 个新测试；
  5. **`markdown/formatter.py`** 在 `_typography_inner` 前置 `_rejoin_split_diacritics`：识别 `<letter><space>?<spacing-diacritic><space>?<letter>` 模式，把组合字符贴到 **后续字母**（PDF 视觉语义），经 `unicodedata.normalize("NFC", ...)` 收敛为预组合 codepoint。覆盖 6 类常见变音符号（acute / grave / circumflex / diaeresis / tilde / caron）。+ 16 个新测试；
  6. **`markdown/formatter.py::_format_lists`** 在 list-item 识别正则中追加 negative lookahead `(?!\d+\.\d)`，仅当数字 + 点后接的内容**不以** `\d+\.\d` 起手时才视为列表项。+ 8 个新测试。
- **量化效果**（28 页 unseen 论文）：
  - `code_blocks` 误判 2 → 0（algorithm 误判块消失，节省 ~14k 字符的重复文本）；
  - 图片总数 93 → 11（其中 8 张 HTML img 全部是真实 Figure 1-7 + 论文 banner，3 张 markdown img 是真孤儿）— `images.html_img_tag` 37 → 8（装饰小图过滤），`images.markdown_img` 56 → 3（HTML img 已引用识别）；
  - `Pok ´ emon` / `Baltru ˇ saitis` / `Westh ¨ außer` / `Perdig ˜ ao` / `Hervé J ´ egou` 等 8+ 处变音断裂全部还原为预组合形式；
  - `3. 1.1` / `3. 1.2` / `3. 1.3` / `5. 3.1` / `5. 3.2` 等 5 处子章节复合编号还原为紧凑 `3.1.1` 形态；
  - char_count 131369 → 113979（-13.2%），word_count 17484 → 16276；
  - hyphen_residue 持续保持 0；
  - 既有单测 1400 例无回归（仅 `test_config.py` 因用户配置 `concurrent_requests=32` 覆盖默认 16 而失败，与本期修复无关）。
- **四轮防范要点补充**：
  1. **算法块 standalone 路径必须要求真伪代码结构骨架**：仅靠数学符号 + 英文高频词凑分会大量误判学术正文。要求 Require/Ensure 头部或 ≥ 3 行 `N:` 编号步骤是低成本高 ROI 守卫；
  2. **图片过滤必须双层防御**（像素 + bbox 维度）：渲染像素阈值只能挡到原图低分辨率的装饰图，对原图分辨率正好达标但 PDF 显示尺寸极小的装饰图无能为力；要在 ExtractedImage 落入 assembly 前再按 bbox 维度做一次拦截；
  3. **图片引用集判定必须同时识别 markdown 与 HTML 两种语法**：assembly 阶段为承载尺寸优先输出 HTML img，仅扫描 `![alt](path)` 会把全部图判为孤儿，引入数倍重复；
  4. **复合编号 / 多语言变音字符是 PDF span 拆解的两大典型表象**：PyMuPDF 的 `" ".join` span 拼接对所有 PDF 都会触发；用稳定的正则后处理（数字模式 / Unicode combining 字符）可一次性覆盖学术 PDF 整体；
  5. **同一缺陷可能有多个独立触发点**：根因 #4 在上游 `FitzTextExtractor` 修好后又被下游 `MarkdownFormatter._format_lists` 二次撕裂 — 需要管线全程审视每一处 `^\d+\.` 起手的正则修改是否会撕裂复合编号；
  6. **unseen sample 是发现新失真维度的最高 ROI 验证策略**：基线 PDF 跑 1:1 后切换到新 sample（不同领域 / 不同排版 / 不同语言）端到端跑一轮，能在 1-2 小时内暴露 5-10 类独立根因，远超基线 PDF 的二次抛光收益。
- **四轮同类问题影响补充**：
  - 任何包含多语言作者 / 章节复合编号 / Figure 装饰元素的学术 PDF 都会受益本期 6 个修复；
  - 修复全部以独立 commit 串接在 `ThreeFish-AI/pdf-to-markdown-parity` 分支：`a7c97130` (algorithm) / `85beb20d` (image filter) / `60bb4ad6` (orphan dedup) / `67110907` (compound number FitzTextExtractor) / `d48b1baa` (diacritic) / `d198413d` (compound number formatter)，可按需 cherry-pick；
  - **inline 数学公式 `$...$` 包裹缺失** 是已知未修问题（`CE : (C, T) → f_context (3)` 等行内公式在 assembly 阶段被静默丢弃），需要单独的 inline formula 重定位架构改造，留待第五轮；
  - **PDF-specific 噪声文本**（`§ Github` / `SII Context` 等）暂未规则化，建议依靠未来 layout-aware logo 区域识别而非通用正则。

### 第五轮迭代（2026-05-26 Context Engineering 2.0 inline 公式恢复 + 等式编号借入）

第四轮收尾笔记把 **inline `$...$` 公式包裹缺失**作为唯一明确遗留问题留到第五轮。本期以 R4 收尾时的 Context Engineering 2.0 markdown（`013c5ebc-51b8-4a54-8e52-17241fdb67ed`，char_count=113973、inline `$...$` 计数=0）为起点端到端实测，最终在 UI Document View 上把等式 (3) (4) 全部恢复为 KaTeX 可渲染的 inline 公式，等式 (6) 重复 PyMuPDF 字符流文本段被剔除，字符数 113973 → 113917（-56，含两次微调），inline `$...$` 计数 0 → 2，block `$$...$$` 5 块保持稳定，单测 161 → 163 项无回归（test_assembly_inline_formula_orphan.py 新增 29 例），UI 端 7 个 KaTeX 实例零 ParseError：

- **表因**：以 R4 收尾后的同份 PDF 为驱动样本端到端实测发现 3 类正交 + 1 类 KaTeX 语法限制（与前四轮缺陷正交，可独立 cherry-pick）：
  1. **inline 公式被 assembly 静默丢弃**：`assembly.py` 第 241 行 `elif formula.latex and formula.formula_type == "block":` 仅承接块级孤儿，MinerU 对短公式（如 `CE: (C, T) → f_context (3)`）常分类为 `inline` 且缺失 bbox，直接落入丢弃分支；
  2. **公式编号借入失败导致重复 plain text**：docling 抽取 eq (6) 时仅给出 `$$ M_l = f_{long}(...) $$` 主体，编号 `(6)` 留在下方紧邻的 PyMuPDF 字符流文本段（含 `M l = f long ( c ∈ C: w importance ...) (6)`）。`_formula_eq_nums` 集合从公式 LaTeX 末尾扫不到编号 → 该字符流文本未被剔除，公式 + 重复文本并存；
  3. **PDF 抽取层漏抽 inline 公式整段**：MinerU 公式 stage 在 28 页学术论文上跑 ~600s 超时，降级 docling，docling 也不抽出 eq (3) / (4)（短文本型公式落进 paragraph stream）。需要在 assembly 末段对"含数学符号 + 尾部 `(N)` + 短小段"的孤立文本元素做后置识别 + 包裹；
  4. **KaTeX 语法限制**：`\\tag{N}` 仅支持 display equation（`$$...$$`），inline `$...$` 使用 `\\tag` 触发 ParseError `"tag works only in display equations"`。需改用 `\\quad (N)` 编号写法。

- **根因**：
  1. **assembly 公式承接分支硬编码 `formula_type == "block"`**：上下文 [`pipeline/stages/pdf/assembly.py`](../../apps/negentropy-perceives/src/negentropy/perceives/pipeline/stages/pdf/assembly.py) 第 60-244 行的 `_orphan_block_formulas` 命名与 elif 守卫把 inline 公式排除在兜底链路之外，这是 R3 引入孤儿匹配时的设计遗留（彼时假设所有需兜底公式都是块级）；
  2. **`_formula_eq_nums` 仅从 LaTeX 主体扫描**：`assembly.py` 2.4 段集合构造对应代码 `re.finditer(r"\\(\\s*(\\d+)\\s*\\)", elem.content)` 等只识别 ``elem.content`` 即公式自身的 LaTeX；当公式 LaTeX 缺编号、编号留在相邻 PyMuPDF 文本段时无可借入路径；
  3. **公式 stage 是 best-effort、缺乏 markdown 末端 fallback**：现状管线把"公式抽取"局限在 `formula_extraction` stage（mineru/docling/pymupdf_heuristic），如某段落型短公式三引擎都漏抽，最终 markdown 永远是 plain text。assembly 末段需要补充"语义层"的 inline 公式识别（避免对 `formula_extraction` stage 过度依赖）；
  4. **KaTeX 接入 R4 已锁定但未单测覆盖 inline 语法兼容**：UI 端 [`DocumentMarkdownRenderer.tsx`](../../apps/negentropy-ui/features/knowledge/components/DocumentMarkdownRenderer.tsx) 已挂 `remark-math + rehype-katex`，但 assembly 输出的 inline LaTeX 与 KaTeX 语法 ABI 在 R4 未建立强契约，导致本期使用 `\\tag` 渲染失败被推迟到 UI 实机验证才暴露。

- **处理方式**（5 个独立修改点，集中在 [`pipeline/stages/pdf/assembly.py`](../../apps/negentropy-perceives/src/negentropy/perceives/pipeline/stages/pdf/assembly.py) 一个文件，单测覆盖均落在 [`tests/unit/test_assembly_inline_formula_orphan.py`](../../apps/negentropy-perceives/tests/unit/test_assembly_inline_formula_orphan.py)）：
  1. **`_orphan_block_formulas` → `_orphan_formulas`**，把 elif 守卫从 `formula_type == "block"` 放宽为接收所有无 bbox 的公式（inline + block 共池兜底），`_formula_to_markdown` 内按 `formula_type` 决定 `$` 或 `$$` 包裹；
  2. **新增 `_extract_formula_eq_number()` helper**：用 `_FORMULA_EQ_NUMBER_PATTERNS` 三模式覆盖 `\\tag{N}` / `\\quad (N)` / LaTeX 尾部 `(N)`；2.2 段 orphan 匹配把策略 1（编号匹配）作为第一优先；策略 2（数学符号 + LaTeX 关键词）退化为 block 公式专用；
  3. **2.4.5 段"借入相邻文本段编号"**：扫描每个公式元素其后一个文本元素，若该文本段以编号 `(N)` 收尾、含数学符号、长度短小，则把编号 `N` 借入 `_formula_eq_nums` —— 让 2.4 公式-文本去重规则能命中此文本段并剔除（典型 eq (6) 重复字符流场景）；
  4. **2.5 段"inline 公式 promotion"**：识别"含数学符号 + 尾部 `(N)` + 短小段（5-120 字符）"的孤立文本元素，整段包裹为 `$<core> \\quad (N)$` 并升级为 formula 元素。守卫包括：不以 markdown 元字符起手、不含自然语言句尾标点（限定 `\\.\\s+[A-Z]` 句首字母 + 行末点）、不含 `。? ! ！？`、数学符号集覆盖 `∈ → ⊆ ⊆ ϕ φ` 等多 Unicode 形态；
  5. **`\\tag → \\quad` KaTeX 语法兼容**：inline `$...$` 包裹时编号写法用 `\\quad (N)` 而非 `\\tag{N}`，绕过 KaTeX `tag works only in display equations` ParseError；这把"公式识别"与"UI 渲染"两个端的契约固化在 promotion pass 注释中。

- **量化效果**（28 页 Context Engineering 2.0 论文，DB doc=`013c5ebc-51b8-4a54-8e52-17241fdb67ed`）：
  - **inline `$...$` 计数**：0 → 2（eq 3、eq 4 全部包裹）；
  - **block `$$...$$` 块**：5 块（eq 1, 2, 5, 6, 7）保持不变；
  - **等式 (6) 重复 PyMuPDF 字符流文本段**：消失（被 borrow + dedup 链路命中剔除）；
  - **char_count**：113973 → 113917（-56 字符）；
  - **algorithm 块**、**hyphen residue**、**HTML img (8)**、**markdown img (3)**：与 R4 收尾完全持平，无回归；
  - **KaTeX 渲染**：浏览器实机 7 个 KaTeX 实例（5 display + 2 inline）零 ParseError；
  - **单测**：本期新增 29 例（3 个 Test Class：`TestExtractFormulaEqNumber` 9 例、`TestFormulaToMarkdown` 4 例、`TestInlineFormulaPromotion` 12 例、`TestBorrowTrailingNumber` 4 例），与既有 1538 例无回归（仅 `test_config.py` 因本地用户配置 `concurrent_requests=32` / `llm_model='gpt-5.4-mini'` 覆盖默认值的 2 例预存在失败，与本期无关）。

- **五轮防范要点补充**：
  1. **assembly 兜底承接分支必须 inline + block 共池**：用 `formula_type` 进行细粒度处理（包裹符号选择），而非 elif 守卫直接丢弃。短公式在学术论文中的占比往往高于块级公式；
  2. **公式编号识别必须三模式并行**（`\\tag{N}` / `\\quad (N)` / 尾部 `(N)`）：不同引擎（MinerU / docling / marker）的 LaTeX 编号写法差异巨大，硬编码任一模式都会漏；
  3. **`_formula_eq_nums` 必须支持"邻接文本段借入"**：当公式 LaTeX 无编号但下方相邻文本段以 `(N)` 收尾时，把编号借入集合让公式-文本去重链路能命中。同一公式的"主体"与"编号"在 PDF 抽取层经常被拆到不同元素；
  4. **assembly 必须保留 markdown 末端 inline 公式识别 pass**：当所有公式 stage（mineru / docling / pymupdf_heuristic）都漏抽某段落型短公式时，仅靠"含数学符号 + 尾部 `(N)` + 短小段"的语义守卫能恢复 KaTeX 渲染可能性，是低成本高 ROI 兜底；
  5. **inline `$...$` 公式中严禁使用 `\\tag{}`**：KaTeX 接入面契约。任何 promotion / 升级路径使用 `\\quad (N)` 写法（display & inline 双兼容），并在单测中用 `katex_errors` 数组锁定此契约；
  6. **省略号、复合编号、句号判定需精细化**：PDF 把省略号拆为 `. . .` 三个独立点带空格非常常见；句号特征严格限定为 `. ` 后接大写字母（句首）或行末点，避免误吞含 `. . .` 的公式段；同理小数 `3.14` / 复合编号 `3.1.1` 也通过"点后接数字"模式天然规避。

- **五轮同类问题影响补充**：
  - 任何含"短文本型 inline 公式"的学术论文（NLP / Economics / 偏理论的 CS survey）都会受益本期 5 个修复；
  - 修复全部在一个 commit 内（本轮变化集中、解耦自然），可按需 cherry-pick：`apps/negentropy-perceives/src/negentropy/perceives/pipeline/stages/pdf/assembly.py` + `apps/negentropy-perceives/tests/unit/test_assembly_inline_formula_orphan.py`；
  - **inline 公式 KaTeX 渲染契约**（仅 `\\quad (N)`，禁 `\\tag{N}`）已在 promotion pass 注释中固化，未来扩展任何公式升级链路都应遵守此契约；
  - **`_orphan_formulas` 统一命名**让"inline + block 共池"语义更显式，未来扩展 caption 类元素的相似处理（如 Figure caption 与 figure 分离的情况）也可参考此模式；
  - **R5 浮现但不在本期范围**的 `[2]` 引用跳号问题已记录在 `.context/r5-defects.md`：根因在 PDF 提取上游（pymupdf text block 缺失），R4 与 R5 markdown 中均存在，非本期回归，留待后续单独立 issue。

### 第六轮迭代（2026-05-26 Figure 矢量 overlay 标签抑制 + caption 例外保留）

R5 commit `a97171ad` 合入后双 Tab 浏览器对比 R5 markdown 与原 PDF 再次浮现：**Figure 1 的矢量 overlay 标签作为独立段落散落到位图下方**，破坏正文阅读流。PDF 中 Figure 1 是一个矢量 + 位图复合图形（顶部 "More Intelligence. More Context-Processing Ability..."、4 列 "Context 1.0 / 2.0 / 3.0 / 4.0" 标题行、中间机器人位图、底部 "Context Input" 与 "Intelligence Level" 两行分类标签 + 4 个角色名 "Passive Executor / Initiative Agent / Reliable Collaborator / Considerate Master"），但 markdown 中只渲染中间位图，而矢量标签因落在位图 bbox 之外被 PyMuPDF 当作独立 `text block` 抽出并散落到图下方。

- **表因**：[`assembly.py:1117 _block_overlaps_special`](../../apps/negentropy-perceives/src/negentropy/perceives/pipeline/stages/pdf/assembly.py) 的"包含检测 + IoU 双策略"用的是 `image_extraction.ExtractedImage.bbox`（即 PyMuPDF 抽取出来的**位图自身 bbox**，约 width=299 / height=199），而**整个 Figure 视觉区域**（含矢量标签）远大于位图本身（layout 给出的 `figure` region 通常完整覆盖标签 + 位图），导致矢量标签 text block 几何上落不进 `special_regions`，作为独立段落被装入正文流。

- **根因**：assembly **没有消费 `input_data.layout.regions`**（`AssemblyInput.layout` 字段早已存在并由 `layout_analysis` stage 填充）—— `special_regions` 仅由 `formula.bbox / table.bbox / image.bbox` 构造，没有用更精确的 `region_type="figure"` 几何信息。这是设计遗漏：layout stage 的核心价值（用 layout-aware bbox 覆盖完整 figure 区域）从未被 assembly 消费。

- **处理方式**（[`apps/negentropy-perceives/src/negentropy/perceives/pipeline/stages/pdf/assembly.py`](../../apps/negentropy-perceives/src/negentropy/perceives/pipeline/stages/pdf/assembly.py) 单文件聚焦修改）：
  1. **assembly `special_regions` 构造扩展**：把 `input_data.layout.regions` 中 `region_type in ("figure", "picture")` 的 bbox 一并加入 `special_regions`。这样落入完整 figure 视觉框（含矢量标签）的 text block 会被 `_block_overlaps_special` 自然抑制；
  2. **Figure / Table caption 例外保留**：新增 `_is_figure_or_table_caption_text` 守卫 + `_FIGURE_TABLE_CAPTION_RE` 正则（兼容 `Figure 1:` / `Fig. 2:` / `Table 3.` / `Tab 4 -` 等多种学术论文 caption 写法）。文本块即便落入 layout figure region，只要起手匹配 `Figure N:` / `Table N:` 模式即作为段落保留，确保图表语义描述不被一同抑制；
  3. **新增 `_layout_figure_regions` 局部索引**：为后续可能的"按 figure 区域聚类相邻 text block"做铺垫，目前仅用于显式标注 layout 来源（与公式 / 表格 / 图片 bbox 区分）。

- **量化效果**（28 页 Context Engineering 2.0 论文，DB doc=`013c5ebc-51b8-4a54-8e52-17241fdb67ed`）：
  - **Figure 1 矢量 overlay 标签**（`Context Input` / `Intelligence Level` / `Passive Executor` / `Initiative Agent` / `Reliable Collaborator` / `Considerate Master` / `More Intelligence...` 等 7+ 处散落标签）：**全部消失**；
  - **Figure 1 caption** "Figure 1: The Overview of context engineering 1.0 to context engineering 4.0..." **完整保留**（例外守卫生效）；
  - **char_count**：113917 → 113806（-111 字符，等于被抑制的 overlay 标签合计长度）；
  - **inline `$...$` 与 block `$$...$$`**：与 R5 完全持平（2 inline + 5 block），R6 改动不影响公式链路；
  - **既有单测**：本期新增 10 例 `test_assembly_figure_overlay_text.py`（覆盖 7 种 caption 形态正样本 + 7 种 overlay 标签负样本），与 R5 后的 1567 例无回归；
  - **浏览器实机对照**：Markdown view 中 Figure 1 区域显示为「位图 → caption → 1 Introduction」的清洁阅读流，与 PDF 原版阅读体感对齐；唯一权衡是 PDF 矢量绘图层的分类标签信息丢失（属于 PDF→Markdown 转换的**固有损失**：PyMuPDF 把矢量绘图层的标签作为 text 抽走，位图本身不含这些标签）。

- **六轮防范要点补充**：
  1. **assembly `special_regions` 必须消费 layout stage 输出**：image_extraction 给出的位图 bbox 不能等同于"完整 Figure 区域"。Layout-aware 的 `region_type="figure"` 才是 figure 视觉框的权威 bbox；
  2. **Caption 例外保留必须显式守卫**：扩大 `special_regions` 必然把同区域的 caption 也命中。`Figure N:` / `Table N:` 起手的文本块是图表语义价值的核心载体，必须**例外保留为段落**而不是一同抑制；
  3. **正则起手严格定位避免误伤**：`_FIGURE_TABLE_CAPTION_RE` 用 `^\s*(Figure|Fig\.?|Table|Tab\.?)\s+\d+\s*[:.\-]` 模式锚定起手 + 编号 + 分隔符，避免段落中部的 "Figure 1" 引用被误识为 caption；
  4. **PDF 矢量绘图层标签的固有损失要承认**：当 PDF 用矢量绘图层（PDF vector painting ops）渲染 Figure 内部标签时，PyMuPDF 把它们作为独立 `text block` 抽出而非位图的一部分；位图本身不含这些标签。"还原矢量绘图层 + 位图为完整图像" 需要 `fitz.Page.get_pixmap(clip=figure_region)` 重渲染（属于 R7+ 工程），R6 选择"丢弃散落标签换阅读流畅"是合理 trade-off；
  5. **R6 修改面**：仅 `assembly.py` 单文件 + 单一新增单测文件，与 R5 `_orphan_formulas` / `_extract_formula_eq_number` 等链路完全正交，可独立 cherry-pick。

### 第七轮迭代（2026-05-26 layout figure region 整图渲染 + PDF pt → CSS px 比例修复）

R6 合入后双 Tab 实测发现两类正交缺陷：
1. **Figure 矢量信息丢失**：R6 抑制了 figure 内部矢量 overlay 标签（"Context 1.0..4.0" / "Context Input" / "Intelligence Level" 等）的散落，但位图本身只是中间小图（机器人），PDF 原版 Figure 1 顶部 4 列 Context 标题、底部分类标签等矢量内容彻底丢失，markdown 中只剩"光秃秃的中间位图"；
2. **Figure 显示宽度仅占容器 1/3**：`_image_to_markdown` 把 PDF 点（pt）直接当作 CSS 像素（px）输出，导致 A4 全宽 figure（~595pt）在 markdown view 仅显示为 ~595px，而 web 默认 96 DPI 下 595pt 应换算为 ~793px。视觉感受是"图被压缩到容器 1/3 宽"。

- **表因**：用户连续 2 次浏览器截图反馈 — Figure 1 markdown 视觉与 PDF 原版相比严重失真。R6 抑制 overlay 标签后阅读流畅，但 PDF 原版的「演进图视觉信息」（4 列 Context 1.0-4.0 标题 + 中间机器人 + 底部分类标签）在 markdown 中彻底丢失；同时 figure 显示宽度仅占阅读容器约 1/3，视觉与 PDF 严重不一致。

- **根因**：
  1. **`_render_figure_regions` 去重方向反了**：[`image_extraction.py:103`](../../apps/negentropy-perceives/src/negentropy/perceives/pipeline/stages/pdf/image_extraction.py) 早已实现 `page.get_pixmap(clip=region.bbox)` 整图渲染分支，但「figure region 与 raster 重叠 > 50% 时 **跳过 figure 渲染**」的去重逻辑反了。Figure region 通常完整包含 raster 位图，按当前逻辑 figure 整图渲染**总是被跳过**，结果只剩 raster 小位图。正确思路应反转为「figure region 完整包含 raster 时 **以 figure 整图替代 raster**」。`_OVERLAP_THRESHOLD = 0.5`（R7 前）与 `_FIGURE_CONTAINS_RASTER_THRESHOLD = 0.8`（R7 后）的语义完全反向。
  2. **PDF 点 → CSS 像素换算缺失**：[`assembly.py:_image_to_markdown`](../../apps/negentropy-perceives/src/negentropy/perceives/pipeline/stages/pdf/assembly.py) 把 PDF 点（72pt = 1in）直接当作 CSS 像素（96px = 1in）输出，缺失 4/3 比例换算。这是从 R3 起就存在的隐性 bug，但 R4 时机器人位图本身较小（299pt × 199pt）在 web 容器中显示不算太突兀；R7 整图渲染产物变大（373pt × 215pt 等接近 A4 全宽）后视觉变形被放大暴露。

- **处理方式**（[`image_extraction.py`](../../apps/negentropy-perceives/src/negentropy/perceives/pipeline/stages/pdf/image_extraction.py) + [`assembly.py`](../../apps/negentropy-perceives/src/negentropy/perceives/pipeline/stages/pdf/assembly.py) 双文件聚焦修改）：
  1. **`_render_figure_regions` 反转去重 + 返回签名变更**：`_OVERLAP_THRESHOLD = 0.5` 改为 `_FIGURE_CONTAINS_RASTER_THRESHOLD = 0.8`；计算「raster 被 figure region 包含的比例」（`_compute_overlap_ratio(raster, figure)`），≥ 80% 时把该 raster 列入 `drop_indices` 集合让上层主流程剔除；返回值从 `List[ExtractedImage]` 改为 `Tuple[List[ExtractedImage], Set[int]]`；stage 主流程消费 `raster_drop_indices` 在合并前剔除被替代的 raster；同时把 `region_type` 从 `"figure"` 扩展为 `("figure", "picture")` 以兼容多引擎命名差异。仅在 figure region 渲染成功后才剔除 raster，渲染失败时同时保留 raster 与 layout figure region 信息（双保险防双重信息损失）。
  2. **`_image_to_markdown` 加 PDF pt → CSS px 换算**：新增 `_PDF_PT_TO_CSS_PX = 96.0 / 72.0` 常量，bbox 宽高乘以 4/3 因子后再 round 输出。`image.width` / `image.height` 退化路径（引擎报告的 px 单位）不应用此因子。

- **量化效果**（28 页 Context Engineering 2.0 论文）：
  - **Figure 1**：从 R6 的中间小机器人位图（299×199 pt）→ R7 的完整演进图（含 4 列 "Context 1.0..4.0" 标题 + 中间机器人 + 底部 "Context Input / Intelligence Level" 分类标签 + caption），与 PDF 原版 1:1 等价；
  - **Figure 2-7**：全部从原始嵌入位图（仅部分内容）→ 完整 layout region 渲染产物（含全部矢量绘图层 + 标签 + caption）；
  - **char_count**：113806 → 113108（-698 字符，被 figure region 替代的 raster 引用合计长度）；
  - **markdown img refs**：3 张孤儿图全部消失（被 figure region 替代后不再触发 orphan fallback），仅保留 8 张 HTML `<img>` 引用（全部指向 `fig_p*_*.png` 整图渲染产物）；
  - **图片显示宽度**：Figure 1 从 373px → 497px（PDF 点 373 × 4/3），Figure 5/6/7 接近 A4 全宽 ~588-595px，与 PDF 原版视觉宽度 1:1；
  - **既有单测**：本期新增 8 例 `test_image_extraction_figure_clip.py`（覆盖 `_compute_overlap_ratio` 参数顺序 + `_FIGURE_CONTAINS_RASTER_THRESHOLD` 阈值），修改 1 例 `test_assembly_helpers.py::test_emits_html_img_with_bbox_display_size`（同步 4/3 换算），新增 2 例 full-width + 真实场景断言；与 R6 后的 1577 例无回归（仅 `test_config.py` 预存在的环境覆盖失败 2 例与本期无关）。
  - **浏览器实机对照**：Markdown view 中 Figure 1 显示宽度从「容器 1/3」→ 「~50-60% 容器宽度」（与 PDF 原版比例接近），完整演进图清晰可见。

- **七轮防范要点补充**：
  1. **去重方向必须语义清晰**：`_compute_overlap_ratio(A, B)` 是「A 被 B 覆盖的比例」（非对称）。R7 前误把「figure 被 raster 包含」当作「raster 是 figure 的子组件」判定，是参数顺序导致的逻辑反转。应明确「谁应被替换」：layout figure region（含矢量绘图层）信息密度更高 → raster 应被替代；
  2. **PDF pt 单位换算必须显式**：PDF 标准 72pt = 1in，HTML/CSS 默认 96px = 1in。任何把 PDF 几何信息转 CSS 渲染的代码路径都必须显式应用 `96/72 ≈ 1.333` 系数。R7 在 `_image_to_markdown` 集中应用，未来扩展 table / formula 等几何输出时需注意同理；
  3. **`get_pixmap(clip=region)` 是 PDF 矢量信息保真的标准做法**：PyMuPDF `get_images()` 仅抽嵌入位图，对矢量绘图层无能为力；`page.get_pixmap(matrix=zoom, clip=rect)` 可对任意 layout region 重渲染完整视觉。Zoom 因子建议 ≥ 2.0（150 DPI）以保留高清；
  4. **stage 输出契约变更需双向兼容**：`_render_figure_regions` 返回值从 `List` → `Tuple[List, Set]` 是 breaking change，必须同步修改所有调用方（仅 1 处：`FitzImageExtractor._run`）。新增 stage tool 时务必锁定签名；
  5. **R7 修改面**：`image_extraction.py`（去重反转 + 阈值更名 + 返回签名变更）+ `assembly.py`（pt→px 换算常量与应用）+ 测试加固。所有改动语义独立，可单文件 cherry-pick；
  6. **R6 与 R7 是同一缺陷的两层修复**：R6 用 `_block_overlaps_special` 把 figure overlay 文本抑制掉（避免散落），但牺牲了 figure 视觉信息；R7 用 `page.get_pixmap(clip=figure_region)` 把 overlay 文本重新成像入 figure（恢复视觉），并通过反向去重剔除 raster 避免双轨。两轮结合后 R6 抑制的 caption 例外保留逻辑依然生效（独立段落 caption + alt 同时保留）。

### 第八轮迭代（2026-05-26 Docling 公式 bbox 透传 + PyMuPDF 公式残片清理）

R7 后浏览器对照 Section 2.1 区域发现两类正交缺陷：
1. **公式顺序错乱**：Definition 3 后 PDF 中先 `Char: E → P(F) (1)` 再 `C = ⋃ Char(e) (2)`，markdown 输出却是 (2) 在 (1) 上方；
2. **`C = [` 残片单独成段**：PyMuPDF 在 Definition 3 后跟的公式视觉区抽出 `C = [` 起手残片，与公式 stage 主体共存却互相不命中签名兜底（残片长度 < 20 触发 `_formula_text_signature` 最小长度阈值）。

- **表因**：mineru 公式 stage 在 28 页学术论文 600s 超时降级 docling 后，docling `_extract_formulas` 仅从 markdown 文本里 regex 抽取公式（无 bbox 字段），assembly 五级稳定排序键 `(page, col, y0, x0, reading_order)` 中 y0 维度无信息可用，公式按 enumerate 顺序兜底（≠ 视觉顺序），出现 Section 2.1 中 Eq(1) Eq(2) 顺序倒置等回归。同时 PyMuPDF 在公式视觉区抽取的 `C = [` 残片绕过签名兜底，与公式主体并存。

- **根因**：
  1. **Docling 公式适配器从未输出 bbox**：[`pdf/engines/docling.py::_extract_formulas`](../../apps/negentropy-perceives/src/negentropy/perceives/pdf/engines/docling.py) 历史实现只用 markdown `$$...$$` / `$...$` 正则匹配，完全忽略 `doc.iterate_items()` 中 `label='formula'` 的 item 自带的 `prov[0].bbox`。这是 docling stage 与 mineru/marker 适配器的契约不一致 —— mineru 已通过 `content_list.json::bbox` 字段透传 bbox。
  2. **公式残片签名兜底盲区**：[`assembly.py::_text_block_matches_formula`](../../apps/negentropy-perceives/src/negentropy/perceives/pipeline/stages/pdf/assembly.py) 与 `_formula_text_signature` 的 ≥ 20 字符最小阈值是为避免短 LaTeX 与正文假阳性匹配。但 PyMuPDF 把长公式视觉区拆为「短残片 + 后续字符流」时，残片字符 ≤ 6 完全绕过签名匹配，遗留在 markdown 中。

- **处理方式**：
  1. **`DoclingFormula` 加 `bbox: Optional[Tuple[float, float, float, float]]` 字段**；`_extract_formulas` 优先路径：遍历 `doc.iterate_items()` 拿 `label == "formula"` 的 item，从 `item.text` 抽 latex（剥离 `$$...$$` / `$...$` 包裹），从 `prov[0].bbox` 经 `_to_topleft_bbox` 拿 TopLeft 坐标系 bbox；同 latex 字符串去重；当 iterate_items 为空或不可用时降级到 markdown 正则匹配（保持向后兼容，无 bbox）。
  2. **`formula_extraction.py::DoclingFormulaExtractor`** 透传 `bbox` 字段到 `ExtractedFormula`，与 mineru extractor 适配器对齐。
  3. **`assembly.py` 新增 2.5.5 段公式残片清理**：`_FORMULA_FRAGMENT_RE = re.compile(r"^\s*[A-Za-z]\w*\s*=\s*[\[\(\{]\s*$")` 匹配「Identifier = Open-Bracket」短公式残片（≤ 15 字符），且紧邻下一个 element 是公式时剔除（避免误删合法的赋值起手）。

- **量化效果**（28 页 Context Engineering 2.0）：
  - **Section 2.1 阅读顺序**：Definition 1 → Eq(1) → Definition 2 → Definition 3 → Eq(2) → Definition 4 → Eq(3) → Eq(4) → ... 全部按视觉顺序，与 PDF 原版 1:1 等价；
  - **`C = [` 残片**：消失（被 2.5.5 段命中剔除）；
  - **Definition 1 段落**：完整保留（R7 时因 docling 公式无 bbox 导致 element 排序错乱被 dedup 误删；R8 后 docling 给的公式带 bbox，五级排序正确，Definition 1 段落保留）；
  - **block math `$$...$$`**：7 个（Eq 1, 2, 3, 4, 5, 6, 7 全部）；
  - **char_count**：113108 → 114815（+1707，恢复了之前丢失的 Definition 1 + Eq 5/6/7 的 latex 主体）；
  - **既有单测**：本期新增 6 例 `test_docling_formula_bbox.py`（iterate_items 优先路径 + 降级路径 + 去重 + dollar wrapping 剥离 + label 过滤）+ 11 例 `test_assembly_formula_fragment.py`（残片正则边界），既有 1587 例无回归。

- **八轮防范要点补充**：
  1. **stage 适配器必须透传所有可用元信息**：docling adaption 缺 bbox 是历史遗漏，引擎本身在 `iterate_items` 中已有 prov.bbox 字段。任何 stage 引擎切换链路上必须保证「能透传则透传」，缺失元信息会让下游 assembly 排序退化；
  2. **`_extract_*` 优先 doc 结构，降级 markdown 正则**：docling、marker、mineru 等都通过 markdown export 输出公式 / 表格，但 markdown 是「丢失元信息」的扁平表示。优先用 `doc.iterate_items()` 拿结构化项，markdown 正则仅作为降级路径；
  3. **签名兜底必须双向**：公式 LaTeX 字符流签名 + 公式残片正则两层兜底缺一不可。前者拦截"完整公式视觉区字符流"，后者拦截"残片 + 公式主体"组合；
  4. **assembly 五级排序的 y0 维度依赖上游 bbox 完整性**：上游 stage 任何一个公式无 bbox 都会落到同页末尾，破坏视觉顺序。新增 stage tool 必须强制 bbox 透传 + 单测锁定；
  5. **`C = [` / `M_l =` 类残片正则模式**：`^\s*[A-Za-z]\w*\s*=\s*[\[\(\{]\s*$` 兼容多字符 identifier（CE、Var）、下标 (`M_l`)、各种 open bracket（`[ ( {`）；起手限定为字母（避免误命中 `1 = ` 行号）；
  6. **R8 修改面**：`pdf/engines/docling.py` + `pipeline/stages/pdf/formula_extraction.py` + `pipeline/stages/pdf/assembly.py` 三文件 + 2 新增单测文件。改动语义独立，可单文件 cherry-pick。

---

<a id="I-095"></a>

## I-095：Interface / Tools `Test Connection` 与 Tool 详情读取 500 — `check_plugin_access` 调用缺第 5 参数（2026-05-27）

- **表因**：用户在 [Interface / Tools](http://localhost:3192/interface/tools) 页打开任一 Tool（如 `google_search`）后点击 **Test Connection** 按钮，UI 立即抛出：
  ```json
  { "error": { "code": "PLUGINS_UPSTREAM_ERROR", "message": "Internal Server Error" } }
  ```
  导致用户在保存配置前无法验证 API Key / CX ID 等凭证可用性，「测试连接」前置兜底闭环完全失效。同一类缺陷还命中 `GET /interface/tools/{id}` 详情读取端点。
- **根因**（单点故障 → 三层错误传递链）：
  1. **后端调用方契约漂移**：[`apps/negentropy/src/negentropy/interface/api.py`](../../apps/negentropy/src/negentropy/interface/api.py) 在 `get_builtin_tool` (旧 L1463) 与 `test_builtin_tool` (旧 L1540) 中以 4 参数调用 [`permissions.check_plugin_access`](../../apps/negentropy/src/negentropy/interface/permissions.py)：
     ```python
     has_access, error = await check_plugin_access(db, "builtin_tool", tool_id, user)
     ```
     而函数签名 `async def check_plugin_access(db, plugin_type, plugin_id, user, required_permission: str)` 第 5 参数 `required_permission` 无默认值 → Python 抛 `TypeError: check_plugin_access() missing 1 required positional argument: 'required_permission'`。同 PR (#511) 共 17 处 `check_plugin_access` 调用，**仅 `builtin_tool` 这两处漏传**，`mcp_server / skill / sub_agent` 全部正确，形成「绿叶丛中两片黄」型遗漏。Blame 锁定 commit `39938525`（PR #511, 2026-05-11 «feat(tools): 新增 Tools 管理系统»），缺陷自该 PR 落地起潜伏 16 天。
  2. **Starlette ServerErrorMiddleware 兜底为裸文本 500**：未被 FastAPI 异常处理器捕获的 `TypeError` 由 Starlette 默认 `ServerErrorMiddleware._unexpected_exc` 返回 `PlainTextResponse("Internal Server Error", status_code=500)`，**不是** FastAPI 习用的 `{"detail": "..."}` JSON。
  3. **Next.js UI 代理包装为 PLUGINS_UPSTREAM_ERROR**：[`apps/negentropy-ui/app/api/interface/_proxy.ts`](../../apps/negentropy-ui/app/api/interface/_proxy.ts) 的 `upstreamErrorResponse` 对非 OK 响应尝试 `JSON.parse(text)`，裸文本 `"Internal Server Error"` 解析失败 → fallthrough 到 `errorResponse("PLUGINS_UPSTREAM_ERROR", text, status)` —— 即用户最终看到的题面 JSON。
- **漏网原因**：
  - 项目 CI 未强制 mypy strict-mode（4-arg 调用属于「静态类型可发现」缺陷）；
  - 该端点缺乏对应单元测试，CI 跳过即 OK；
  - `_proxy.ts` 错误包装把上游 500 「升格」为带专用 code 的结构化响应，**反而掩盖了**原始服务端 stacktrace 暴露给观察者的可能性。
- **处理方式**：
  1. **补齐第 5 参数**（最小干预）：[`api.py:1466`](../../apps/negentropy/src/negentropy/interface/api.py) 与 [`api.py:1546`](../../apps/negentropy/src/negentropy/interface/api.py) 改为 `await check_plugin_access(db, "builtin_tool", tool_id, user, "view")`。选 `"view"` 而非 `"edit"` 的依据：
     - 系统内置 `google_search`（`is_system=True`）走 [`permissions._is_plugin_builtin`](../../apps/negentropy/src/negentropy/interface/permissions.py) 分支：`view` 全员通过、`edit` 仅 admin。改 `"edit"` 会让非 admin 用户无法测试系统内置工具，违背设计语义；
     - 测试连通性不写库，与 MCP 同类只读端点（[`list_mcp_tool_runs` 在 api.py:1318](../../apps/negentropy/src/negentropy/interface/api.py)）用 `"view"` 对齐；
     - 用户自有 Tool 经 owner 分支短路通过，与 `view/edit` 取值无关。
  2. **契约测试**（核心防回归）：新增 [`tests/unit_tests/interface/test_builtin_tool_api.py`](../../apps/negentropy/tests/unit_tests/interface/test_builtin_tool_api.py) 12 用例，三层覆盖：
     - **签名锁定**：`inspect.signature(check_plugin_access)` 断言 5 参 + `required_permission` 无默认值。若 `permissions.py` 签名再变更，单测立即失败，强制同步全部调用点；
     - **调用点契约**：`patch.object(api, "check_plugin_access")` 捕获实际 `await_args`，断言 `get_builtin_tool` 与 `test_builtin_tool` 都传 5 个位置参数且末尾 == `"view"`。**这是真正阻断本类回归的关键 —— 不依赖运行时是否 raise**；
     - **业务路径**：mock `httpx.AsyncClient` 覆盖 Google Search 200 / 403 / 缺凭证 / 不支持 tool_type / 404 等 5 条正交分支；额外验证 inline payload 优先于 DB 存储（「未保存即可测试」契约）。
  3. **浏览器实机回归**（chrome_devtools 接入用户主 Chrome 真实登录态）：连续 3 个正交 case 全绿、截图存档 [`docs/.agents/screenshots/issue-095-case-c-invalid-key.png`](./screenshots/issue-095-case-c-invalid-key.png)：
     - **Case B 凭证为空** → HTTP 200 + `{"success":false,"message":"API Key or CX ID is not configured","latency_ms":null}`（不发外网请求）；
     - **Case C 凭证错误** → HTTP 200 + `{"success":false,"message":"API error: API key not valid...","latency_ms":278.1}`（穿透 → Google API → 业务文案）；
     - **Case D 详情读取** → HTTP 200 + 完整 `BuiltinToolResponse`（L1463 同步生效）。
     - 后端日志 `tail` 确认 0 次 `TypeError` / `Exception in ASGI` / 5xx 复现。
- **后续防范**：
  1. **静态防护**：在 [`apps/negentropy/pyproject.toml`](../../apps/negentropy/pyproject.toml) 评估对 `negentropy.interface` 子包 enable mypy strict 模式，或至少加入 `.pre-commit-config.yaml` 的 mypy hook scope；本类「调用方实参数 < 形参数」缺陷属典型 mypy 可发现项；
  2. **Review 红线**：任何 `check_plugin_access` / 同类权限 API 调用必须显式传 `required_permission` —— 新增 plugin 端点时按 [`test_builtin_tool_api.py`](../../apps/negentropy/tests/unit_tests/interface/test_builtin_tool_api.py) 「契约测试模板」复制 2 条断言（5 参 + 末位值）；
  3. **错误包装层的可观测性补强**：`_proxy.ts:upstreamErrorResponse` 当前会把上游 plain-text 500 完全隐藏 stack。考虑在该路径上把 `response.status` 体现在 error.code（如 `PLUGINS_UPSTREAM_500` / `PLUGINS_UPSTREAM_502`），便于运维 / 用户一眼分辨「真正的上游 5xx」与「连接拒绝 / 超时」，但这是后续抛光项，不在本次最小修复范围；
  4. **「签名 + 调用点」对称约束**：本 ISSUE 沿用 [I-089](#I-089) 「ORM ↔ 迁移漂移」的思路扩展到 Python 函数签名层。任何 `def f(..., required_*: str)`（必填、无默认值）型参数引入时，必须在 PR review 时 grep 出全部调用点同步更新。
- **同类问题影响**：
  - 与 [I-089](#I-089) 同属 `builtin_tool` 端点 500 家族但根因正交：089 是 ORM Enum ↔ Migration VARCHAR 类型漂移，095 是 Python 函数签名 ↔ 调用点参数数量漂移；两者共同提示「跨层契约一致性」是 `builtin_tool` 子系统的主要熵源（因 PR #511 引入时间紧、未对齐 mcp/skill/sub_agent 的成熟模板）。
  - 与 [I-010](#I-010)（字段名漂移）、[I-017](#I-017)（前后端 + SSG 三源漂移）、[I-018](#I-018)（BFF JSON body 强制契约）共同构成「跨层契约漂移」问题谱系；
  - 推广价值：本 ISSUE 新增的「**`patch.object` 捕获 await_args，断言实参数 == N 且末位 == V**」契约测试模式，可推广到任何「必填位置参数 + 团队约定取值范围」的内部 API。比起断言运行时是否抛错，前者能在 IDE 跳转级粒度立刻定位缺陷。

---

<a id="I-096"></a>

## I-096：Composer @ 唤出框：四 Tab 决策负担过重 + 文字密度挤占视觉（2026-05-27）

- **表因**：Home/Studio 输入框 `@` 唤出框暴露 4 个并列 Tab（Agents / 知识检索 / 输出沉淀 / 图谱模式），用户键入 `@` 后被迫先决策「以什么方式使用 Corpus」再选「用哪个 Corpus」；同一份 Corpus 被拆到 `corpus-retrieve` / `corpus-output` / `graph` 三个 MentionKind，弹层顶部图标 + 中文文字并排挤占宽度，视觉密度低。
- **根因**：早期产品阶段把后端三个不同的语义动作（检索范围 / 输出沉淀 / 强制图谱）直接映射到三个用户可见 Tab。这违反了「用户只表达意图，由系统决定执行路径」的原则——后端 HybridPlanner 本身就能根据 query Intent + effective corpus 数量自主决策是否触发 graph expansion，无需前端额外强制信号；输出沉淀更适合走显式 UI 入口或后续 IntentClassifier，不应作为 mention 默认行为。
- **处理方式**（前后端一并迁移）：
  1. **类型层（packages/agents-chat-core）**：`MentionKind` 收敛为 `agent | corpus`（删除 `corpus-retrieve` / `corpus-output` / `graph`）；`DerivedMentionProps` 改为 `{ preferred_subagent, corpus_ids }`；`buildStateDeltaFromForwardedProps` 删除 `scoped_corpus_ids` / `output_corpus_ids` / `graph_mode_corpus_ids` 三块分支，新增 `corpus_ids` 分支（沿用 sanitize / 空数组显式清空语义）。
  2. **UI 层（apps/negentropy-ui）**：引入 `@radix-ui/react-tooltip`；`MentionPopover` Tab 收敛为 2 项（Agents / Corpus），按钮仅图标 + `aria-label` + Radix Tooltip on hover；`MentionChipList` 颜色映射收敛为 sky（agent）+ emerald（corpus）；Composer 底部提示文案改为「@ 选对象」。
  3. **接入层（home-body.tsx）**：`corpusCandidates.kind` 改为 `"corpus"`；forwardedProps 单字段 `corpus_ids`；移除 RUN_FINISHED 中 ingest 沉淀链路（含 `outputCorpusIdsByRunRef` / `userPromptByRunRef` / `conversationTreeRef` / `extractFinalAssistantText` / `ingestText` 等遗留资产）。
  4. **后端层（apps/negentropy）**：`perception.py` 把 state key 由 `scoped_corpus_ids` / `graph_mode_corpus_ids` 收敛为 `corpus_ids`；`hybrid_planner.py` 移除 `force_graph_mode` 参数与 `_classify_intent(..., force_graph_mode)` 分支，graph expansion 仅由 Intent + effective corpus 数量自主决策。
  5. **测试同步**：`MentionPopover.test.tsx` / `mention-parser.test.ts` / `state-delta.test.ts` / `agui-route-state.test.ts` / `test_hybrid_planner.py` / `test_search_knowledge_base_scope.py` 等 6 处用例同步新字段名与 2 Tab 契约。
- **后续防范**：
  1. **用户语义 vs 系统执行**：UI 入口只承载「想用什么对象」级语义，绝不把「以什么方式使用」的执行决策外溢成 N 个 Tab；任何「检索 vs 沉淀 vs 强制图谱」类二分决策应由后端 IntentClassifier 或独立 UI 入口承载。
  2. **forwardedProps 字段单一事实源**：mention 派生字段命名要与后端 state key 保持 1:1 对齐（前端 `corpus_ids` ↔ ADK state.corpus_ids ↔ tool_context.state.corpus_ids），避免多语义字段并存导致跨 turn 状态污染。
  3. **空数组清空语义**：跨 turn 残留是 BFF→ADK 链路的高频 bug 源。新增 mention 派生字段时，前端必须在每轮 turn 显式发送字段（含空数组），BFF 据空数组写入 state_delta 触发清空。
  4. **Ingest 智能识别闭环（已落地）**：通过 `engine/utils/action_intent.py` 关键词分类器 + `agents/agent.py::_pick_root_model` 写 `state.action_intent_hint` + Root instruction「Ingest 意图分流」段 + `agents/tools/ingest.py::ingest_to_corpus` 工具 + InternalizationFaculty instruction「Ingest 触发协议」段五件套，把「沉淀」语义还给 LLM 自主决策，避免 UI 入口反弹。详见 [docs/concepts/037-federated-kg.md §5.5](../concepts/subsystems/037-federated-kg.md#55-ingest-智能识别intentclassifier)。
- **同类问题影响**：未来若需引入「@ Tool」「@ Memory」等新类别 mention，必须先评估能否合并到现有 `MentionKind`（如以「对象类别」而非「使用方式」为维度），避免再次发散为多 Tab。

### 后续 PR：Ingest 智能识别（IntentClassifier）实机验证记录（2026-05-27）

- **单测全过**：`test_action_intent.py` 17 例 + `test_ingest_to_corpus.py` 11 例 + `test_paper_tools.py` 既有 11 例 + 其他 25 例 = **64 例全通**（无回归）。
- **浏览器实机（chrome_devtools，主 Chrome 已登录用户）**：
  - 场景 1（retrieve）：用户 `@Harness Engineering` 后追问「查询 davao-v2 是什么项目」→ Root 派 KnowledgeAcquisitionPipeline → PerceptionFaculty 4 次 `search_knowledge_base` + 4 次 `search_web` → InternalizationFaculty 调 `save_to_memory` + `update_knowledge_graph` 收尾。**未触发 `ingest_to_corpus`，符合预期**。forwardedProps 透传 `corpus_ids: ["43bacd7e..."]` 正确。
  - 场景 2（ingest 触发）：用户 `@Harness Engineering 把"HippoRAG ..."沉淀到这个 Corpus` → forwardedProps 含 `corpus_ids`，LLM 已被 `_ROOT_INSTRUCTION` 引导 transfer 到 InternalizationFaculty——但 ADK 框架抛 `'SequentialAgent' object has no attribute 'mode'` 后阻断了 ingest tool call 的实际落地。
- **已知阻塞（独立于本次改动）**：ADK 框架 `SequentialAgent` 缺 `mode` 属性。在 KnowledgeAcquisitionPipeline 之类 SequentialAgent 与具备 `mode` 字段的 LlmAgent（如本次 InternalizationFaculty）混用时会触发 `event_generator` 错误。该错误**不是**本 PR 引入——但本 PR 提供的 `ingest_to_corpus` 端到端验证因此暂时被阻断。
- **应对建议**：
  1. 短期：把 InternalizationFaculty 的 `mode="single_turn"` 暂时改为 `mode=None`（恢复默认行为），让 ingest_to_corpus 链路实机验证完成；或单独使用 `transfer_to_agent("InternalizationFaculty")` 不经 Pipeline 时直跑。
  2. 中期：升级 ADK 框架到修复版本，或为 `SequentialAgent` 注入 `mode` 默认属性的 monkey-patch。
  3. 长期：在 ADK 仓库开 issue 跟踪。
- **不影响合并**：单测覆盖了 ingest_to_corpus 的越权防御 / Approval / 失败降级 / metadata 注入等所有契约语义；前端 corpus_ids 透传、Root callback 写 hint、Faculty 注册、Approval 白名单等都已通过浏览器 NDJSON 流验证。生产侧只待 ADK 框架 fix 即可端到端跑通。

---

<a id="I-097"></a>

## I-097：negentropy-ui 语义 token 工具类半失效（Tailwind v4 `@theme inline` 映射不全）

- **表因**：`globals.css` 已声明 `--muted` 等 CSS 变量，但组件大量使用的 `text-muted` / `bg-muted` / `text-primary` / `bg-primary` / `bg-accent` / `text-accent-foreground` / `text-muted-foreground` / `text-destructive` / `ring-ring` 等工具类在页面上「静默失效」——颜色回退到继承值或透明，明暗与层级一致性下降。
- **根因**：Tailwind v4 下工具类仅在 `@theme inline` 映射了对应 `--color-*` 时才会生成。`globals.css` 只映射了 `--color-text-*`（产出 `text-text-muted` 等），但**未映射** `--color-muted/-primary/-accent/-secondary/-destructive/-ring/-*-foreground`，因此 shadcn 习惯写法 `text-muted` 等并不存在。全站约 **638 处 / 96 文件** 命中此问题。
- **关键约束（不可调和的重载）**：`text-muted`（弱化**文本**，期望 `#71717a`，**374 处/78 文件**）与 `bg-muted`（浅色**表面**，期望 `#f4f4f5`，**118 处/56 文件**）共用同一 `--color-muted`，取任一值都会让另一方出错。故「全局补全」**必然附带**一次约 500 处类名、跨 ~90 文件的 codemod（如 shadcn 标准：`muted`=surface + 全量 `text-muted`→`text-muted-foreground`），并需全站明暗双主题回归。
- **本次处理（Studio 范围，PR：Home/Studio UI 精修）**：仅在 Studio 涉及文件内把失效类收敛到**已定义等价物**（`text-muted`→`text-text-muted`、`bg-muted`→`bg-border-muted`、`text-accent-foreground`→`text-foreground` 等），并**新增** `--color-primary/-foreground/-hover` 与 `--color-ring`（净增、零值冲突，统一主强调色 indigo）。未触碰其它页面渲染。
- **后续防范 / 待办（独立专项 PR）**：对全站执行 token 规范化 codemod——在 `@theme inline` 补齐 `--color-muted/-foreground`、`--color-accent/-foreground`、`--color-secondary/-foreground`、`--color-destructive/-foreground` 等，并按 shadcn 语义统一改写重载用法；提交前对 Studio / Dashboard / Knowledge / Memory 主路由做明暗双主题回归。
- **同类问题影响**：所有沿用 shadcn 命名（`muted/primary/accent/secondary/destructive`）的组件均受影响；新增组件应优先使用本仓已定义的 `text-text-*` / `bg-card` / `border-border` / `bg-border-muted` / `text-success|warning|error|info` / `bg-primary` 等，避免再次引入未映射工具类。

---

<a id="I-098"></a>

## I-098：Memory Hybrid 检索长期静默失效（双层缺陷：缺 DB 函数 + SQLAlchemy `::` 绑定 bug）

- **表因**：`PostgresMemoryService.search_memory` 的 Hybrid 策略从未真正生效——每次检索都从 `hybrid` 静默回退到纯向量（`vector`）检索，且因 F1 HippoRAG PPR 仅在 Hybrid 分支做 RRF 融合，PPR 通道被连带架空（即便 `hipporag.enabled=true` + KG 关联越过数据闸也不融合）。
- **根因（两层独立缺陷）**：
  1. **缺 DB 函数**：`_hybrid_search_native` 调用 `negentropy.hybrid_search()`，但该函数仅存在于 `docs/reference/cognizes/engine/schema/perception_schema.sql` 与 cognizes app 的 schema 文件中，**从未移植成 negentropy alembic 迁移**；`memories` 表也缺 `search_vector tsvector` 列与 GIN 索引。线上 `pg_proc` 查无此函数 → `UndefinedFunctionError`。
  2. **SQLAlchemy 绑定 bug**：SQL 用 `:embedding::vector(1536)`。`text()` 把 `::` 误解析为绑定名分隔符，导致 `:embedding` 不被绑定、渲染出裸 `:` 触发 `PostgresSyntaxError: syntax error at or near ":"`。即便函数存在也会失败。
- **处理方式**：
  1. 新增迁移 `0047_memory_hybrid_search_function.py`：为 `memories` 增 `search_vector` 列 + BEFORE INSERT/UPDATE OF content 触发器（`to_tsvector('english', content)`）+ 回填存量行 + GIN 索引；以 perception_schema.sql 权威定义创建 schema 限定的 `negentropy.hybrid_search()`（语义 + BM25 FULL OUTER JOIN 加权融合）。纯新增、不改写既有数据。
  2. 修 `memory_service.py::_hybrid_search_native`：`:embedding::vector(1536)` → `CAST(:embedding AS vector(1536))`，并把 embedding 序列化为 pgvector 字面量 `'[...]'` 后绑定。
- **验证**：新增 `tests/integration_tests/engine/test_ppr_fusion.py`（种入 Corpus + KgEntity×2 + KgRelation + ≥100 entity 关联，断言 PPR 实跑并融合；稀疏 KG 下数据闸自休眠回退 Hybrid）；`test_memory_service.py` 6 例 + RRF/PPR 单测 34 例全绿。日志由 `search_fallback ... to_level=vector` 变为 `hybrid_search_completed`。
- **后续防范**：
  1. **运行时依赖的 DB 函数必须有迁移**：任何 `_native` 路径调用的 SQL 函数都要在 alembic 迁移中 `CREATE OR REPLACE`，并配单测在真实库断言函数存在 + 端到端跑通；`.sql` schema 文件只是参考，不是生效源。
  2. **`text()` 内禁用 `:param::type`**：一律用 `CAST(:param AS type)`，避免 `::` 与绑定名歧义。仓内可加 lint/grep 守卫扫描 `:%w+::`。
  3. **降级要可观测**：Hybrid→vector 这类「静默回退」必须升级日志级别或暴露指标（如 `/memory/metrics` 增 hybrid_fallback_count），否则核心特性失效数月无感。
- **同类问题影响**：`kb_hybrid_search()`（Knowledge 侧）与任何引用 perception_schema.sql 但未迁移的 SQL 函数都应排查是否存在同样「schema 文件有、迁移没有」的断裂；所有 `text()` 拼 `::vector` 的检索/向量路径都应改 `CAST`。

---

<a id="I-099"></a>

## I-099：F4 Presidio PII 在热路径上是死代码（写侧绕过工厂 + 检索守门员从未接线）

- **表因**：把 `memory.pii.engine` 改成 `presidio` 对生产行为零影响；检索路径对低权限角色也从不脱敏含 PII 的记忆。F4「生产级 PII 治理」实质未生效。
- **根因（两处接线断裂）**：
  1. **写侧绕过工厂**：`memory_service` 的 `_simple_consolidate`（`:157`）与 `add_memory_typed`（`:1493`）硬编码调用 legacy `pii_detector.detect`（固定 `RegexPIIDetector`），从不读 `settings.memory.pii.engine`、从不经 `get_pii_detector()`，使 `PresidioPIIDetector` 成为热路径死代码；且只落 `metadata.pii_flags`（计数），不落 `pii_spans`。
  2. **检索守门员未接线**：`PIIGatekeeper` 定义并导出，但 engine 内**零调用点**（grep `PIIGatekeeper`/`from_settings` 仅命中定义处）。即便启用也因写侧不落 `pii_spans` 而无数据可遮蔽。
- **处理方式**：
  1. 新增 `engine/governance/pii/storage_helper.py::detect_pii_for_storage(content)`：经 `get_pii_detector()`（工厂引擎）检测，返回 `(flags, spans_json)`；异常降级空结果不阻断写入。两处写侧改用之，落 `pii_flags` + `pii_spans`。
  2. 检索侧：`_build_search_response` 增 `viewer_role` 形参，出口处经 `PIIGatekeeper.from_settings()` 按角色 mask/anonymize（受 `gatekeeper_enabled` 控）；`search_memory` 透传 `viewer_role`。
  3. `PIISettings` 增声明字段 `retrieval_policy`（独立于写入 `policy`）。
  4. 依赖默认化：`pyproject.toml` 把 presidio/spacy 从 optional extra 提升为主依赖；新增 CLI `negentropy bootstrap-pii-models` 下载 spaCy NER 模型（`en_core_web_lg` / `zh_core_web_sm`，独立下载产物非 pip 依赖）。
  5. `config.default.yaml` 翻转：`engine: presidio` + `gatekeeper_enabled: true` + `allow_engine_fallback: true`（缺模型降级 regex 并写 ERROR，经 `/memory/health` 可观测，不阻断启动）+ `retrieval_policy: anonymize`。
- **验证**：新增 `tests/integration_tests/engine/test_pii_writepath.py` 7 例（写侧 flags+spans / 低权限 anonymize / 高权限透传 / 守门员关闭透传 / presidio PERSON NER / 缺模型降级 regex / fallback=false 抛错）；既有 `test_pii_phase5.py` 24 例无回归。
- **后续防范**：
  1. **工厂是唯一入口**：凡「可切换引擎」的能力（PII / Memory backend / 检索）都必须经工厂解析，禁止业务代码硬编码具体实现，否则 settings 形同虚设。可加单测断言写路径经 `get_pii_detector()`（如 monkeypatch 工厂验证被调用）。
  2. **定义即接线**：新增 governance 组件（如 Gatekeeper）须同时提供调用点 + 端到端测试，避免「定义了但没人用」的僵尸代码；可用 grep 守卫扫描导出符号的调用点数。
  3. **重模型依赖要可观测 + 可降级**：默认引擎依赖大模型下载时，必须提供 bootstrap 命令 + 缺失降级 + health 暴露实际引擎，兼顾开箱即用与保密性优先。
- **同类问题影响**：Memory backend 工厂（InMemory/VertexAI/Postgres）、检索引擎切换等所有「可插拔」点都应核对业务代码是否真的经工厂；任何 `settings.*.engine` 类开关都要有「翻转后行为确实改变」的测试佐证。

---

<a id="I-100"></a>

## I-100：测试隔离：test_runner_artifacts 永久污染 sys.modules 致下游测试拿到 MagicMock

- **表因**：全量跑 engine 测试时，`test_full_pipeline` / `test_ppr_fusion` 等真实集成测试报 `object MagicMock can't be used in 'await' expression`（`get_association_service` / `get_fact_service` / `upsert_fact` 等返回 MagicMock）。单独跑各文件均通过，仅在与某些文件同会话时复发。
- **根因**：`tests/integration_tests/engine/test_runner_artifacts.py` 在**模块导入期**调用 `mock_modules()`，用 `sys.modules["negentropy.engine.factories.memory"] = MagicMock()`（及 session 工厂、agents、google.adk.runners）永久替换真实模块且**从不还原**。pytest 单会话内 `sys.modules` 全局共享，导致此文件被收集后，后续任何 `from negentropy.engine.factories.memory import get_*` 都拿到 MagicMock 属性。
- **处理方式**：改为「临时替换 + 立即还原」——`_install_temp_mocks()` 保存原始引用、装上 mock 仅为让 `runner` 工厂可导入；`try/finally` 中 import 完成后 `_restore_modules()` 还原 `sys.modules`（原本不存在的键 pop 掉，存在的还原）。测试自身行为不变（其在用例体内用 `patch` 注入 Runner / artifact_service）。另在受影响集成测试加 autouse `reset_*_service()` 防御性兜底。
- **后续防范**：
  1. **禁止模块级永久改 sys.modules**：测试如需 mock 模块以绕过重导入，必须用 fixture + finalizer 或 `try/finally` 还原；模块级副作用会跨文件泄漏。
  2. **真实集成测试防御工厂污染**：依赖工厂单例的集成测试可在 fixture 里 `reset_*` 兜底。
  3. **CI 应跑全量同会话**：`uv run pytest tests/`（不分目录）才能暴露此类跨文件污染；分目录跑会掩盖。
- **同类问题影响**：任何 `sys.modules[...] =` 或模块级 `patch.dict("sys.modules", ...)` 不还原的测试都应排查；优先 grep `sys.modules\[` 审计。

---

<a id="I-101"></a>

## I-101：Presidio 中文分析失效：AnalyzerEngine 未装配 zh NLP 引擎致 CN 识别器全失效

- **表因**：实机巩固日志反复出现 `presidio_analyze_failed lang=zh error="'zh'"`；中文文本里的手机号 / 身份证（CN_MOBILE / CN_ID_CARD 自定义识别器，supported_language='zh'）完全不命中，身份证还被英文模型误标成 `date_time`。
- **根因**：`PresidioPIIDetector` 用 `AnalyzerEngine(supported_languages=["en","zh"])` 但**未提供 nlp_engine**。Presidio 默认 NLP 引擎只配了 en（`en_core_web_lg`）；分析 zh 文本时按 `nlp_engine.process_text(text, "zh")` 查不到 zh 模型抛 `KeyError('zh')`，该语言整条分析链（含挂在 zh 上的自定义 PatternRecognizer）被跳过。
- **处理方式**：新增 `PresidioPIIDetector._build_nlp_engine(languages)`：按语言→spaCy 模型候选表（en→lg/sm、zh→`zh_core_web_sm`）探测已安装模型，用 `NlpEngineProvider(nlp_configuration={"nlp_engine_name":"spacy","models":[{lang_code,model_name},...]})` 显式构建多语 NlpEngine 注入 AnalyzerEngine；缺模型的语言被剔除（优雅降级），并只注册 supported_language 在可用集合内的识别器。
- **验证**：新增 `test_presidio_detects_cn_mobile_via_zh_nlp_engine`——`13912345678` 经 CN_MOBILE 命中 `phone`；EN PERSON/email 仍正常；既有 31 例 PII 测试无回归。实机日志 `presidio_analyze_failed lang=zh` 消除。
- **后续防范**：多语 NLP/检索引擎必须显式声明每语言的模型/资源映射，不能依赖库默认（默认通常单语）；新增语言时同步扩 `_build_nlp_engine` 候选表 + bootstrap 模型清单（`_PII_SPACY_MODELS`）。
- **同类问题影响**：任何按 `supported_languages` 跑多语的组件（NER、翻译、检索）都要核对底层引擎是否真的为每种语言装配了资源。

---

<a id="I-102"></a>

## I-102：裸 `text-[Npx]` 魔法字号全站规范化为语义令牌

- **表因**：`negentropy-ui` 全站约 450+ 处裸 `text-[10px]/[11px]` 等任意小字号散落 113 文件，无语义、无单一事实源、档位混用（8/9/10/11/12/13px）；上一处 `body` 行高改无单位修复（`d3883bdc`）后它们虽能正确缩放，但仍是难维护的魔法数字。
- **根因**：设计令牌标度（`apps/negentropy-ui/app/globals.css` 的 `@theme inline`）止于 `--text-body`(14px)，缺 caption 档语义令牌，开发者只能就地写任意 px。
- **处理方式**：
  1. 新增 `--text-caption`(0.6875rem/11px)、`--text-micro`(0.625rem/10px)，**故意不配对 `--line-height`**——Tailwind v4 仅输出 `font-size`，与裸 `text-[Npx]` 行为逐字节一致，行高沿用 body 无单位 1.375 比值；对 10/11px 主流站点实现像素零变化（含祖先覆写行高），低于 micro 两档下限的原 8/9px 站点随之上调至 10px（见验证项与 review 收口补充）；
  2. 机械替换 `text-[11px]→text-caption`、`text-[10/9/8px]→text-micro`（脚本前置核验：**零** `text-[Npx]` 出现在 `[&_]:`/`sm:` 变体前缀中 → 安全）；
  3. overline 模式（`uppercase`+小字号）：39 个 `tracking-wide/wider`(0.025/0.05em) + 19 个无字距统一为既有 `tracking-overline`(0.06em)，**保留** 13 个故意更宽的 `tracking-widest`(0.1em)/`tracking-[0.16~0.24em]`（折叠会可见收窄，违背最小干预）；
  4. `text-[12/13px]`(3 处) 介于 caption 与 body 之间、两档模型无对应，保持原值豁免。
- **验证**：残留 `text-[8/9/10/11px]`=0；`text-caption`=198、`text-micro`=267、`tracking-overline`=55 与基线精确对账；编译 CSS 确认仅 `font-size`；chrome_devtools computed-style 探针证 **10/11px→caption/micro 逐像素一致**；原 **8/9px(15 处:评分徽标/角标/眼纹标签)上调至 10px micro 下限**(+1~2px、已知可见可接受——10px 较 8px 更易读，与下述 tracking 位移同口径)、overline 字距 +0.1px 子像素；tsc/eslint(`--max-warnings=0`)/727 单测全绿；明暗双模实机抽检 knowledge/base 与 scheduler 渲染正常。
- **后续防范**：①Tailwind v4 字号令牌**仅当被源码用到才生成**工具类/`:root` 变量（tree-shaking），验证须先迁移真实使用点再 grep 编译产物，不能抽象空验；②`@theme` 字号令牌按需决定是否配对 `--line-height`——不配对=继承祖先比值（适合需随上下文缩放的小字），配对=固定（适合标题）；③大规模 className 机械替换前必须确认目标 token 不在变体前缀内（`[&_]:`/响应式/伪类），且替换按 token 字符串而非 `className=` 锚定（因大量 token 散在 `cn()` 片段与抽出的 `const xCls` 中）；④折叠 ad-hoc 间距/字号前先核验目标值与现值差异是否子像素，可见差异（如 0.1em→0.06em）应保留而非强行归一。
- **同类问题影响**：其余 ad-hoc 任意值（`leading-[...]`、`gap-[...]`、`rounded-[...]` 等魔法数字）若后续规范化，可复用本条的「前置安全核验 + token 字符串替换 + 编译/computed-style 双重实证 + 子像素差异保留」范式。
- **后续补充（tracking-[...] 宽标签语义化）**：复用上述范式处理剩余 14 处 `tracking-[0.14~0.24em]`。实测其中 **13 处为 `uppercase` 宽间距标签眼纹**（一致设计模式，众数 0.18em），新增 `--tracking-label: 0.18em` 语义令牌收敛；**剔除** 1 处非 uppercase 的作者名 pill（`MessageBubble.tsx` 的 `tracking-[0.14em]`，语义不符且非该模式）。computed-style 量化收口：众数 0.18em→0.18em 渲染零变化、0.16em→0.18em +1.6px、极端 0.24em→0.18em 短标题 −5.3px（已知可见、可接受，因属短 section 标题且更趋一致）。`rounded-[1.5~2rem]`(6) 与 `gap-[2px]`(1) 为定制一次性值、无对应令牌且 ROI 低，**不纳入**。教训补充：⑤ad-hoc 值语义化前必须先按「是否同一设计模式」分类（此处以 `uppercase` 判别 label vs pill），勿因值相近就盲并；⑥单令牌吸收一段值域时，用 computed-style 量化**最坏值**的累计宽度位移（非单 gap 差），据此判定可接受性而非仅看 em 差。
- **后续补充（review 收口：sub-10px 下限与冗余清理）**：评审指出原 `text-[8/9px]` 并入 `text-micro` 后，`RetrievedChunkCard` 评分徽标 `isCompact` 分支残留冗余 `text-micro`（base 已是 micro），致紧凑态字号不再随密度收缩、仅 padding 收紧。**确认 10px 为 micro 档下限**（8px 近不可读，10px 更佳且与「可接受可见位移」口径自洽），删除该 3 处冗余类（`text-micro` 计数 267→264，渲染零变化）；标准缩档 base `text-caption`→compact `text-micro`(11→10px) 保持不动。教训⑦：单令牌设最小档后，原低于该档的散值会被**静默上调**——机械替换须对「低于令牌最小档」的来源值单独标注，勿令「残留=0」的计数对账掩盖真实像素位移。

---

<a id="I-103"></a>

## I-103：模型下拉 Default 占位移除 + 默认 gpt-5-nano + test-vendor 残留清理与 fixture 清理加固（2026-05-30）

- **需求触因**：Home/Studio 中栏 Composer 的 LLM 下拉首项为可清除的 "Default" 占位（`value=""` = 不指定模型，后端回退硬编码默认），且下拉里出现一个 `TEST-VENDOR` 分组的 `Test Model`。用户要求：①移除 Default 占位、默认显式选中 `openai/gpt-5-nano`；②清除 TEST-VENDOR。
- **表因**：`Composer.tsx` 给 [`LlmModelSelect`](../apps/negentropy-ui/components/ui/LlmModelSelect.tsx) 传 `allowClear`（默认即 `true`）+ `placeholder="Default"`，渲染出可清空占位；`home-body.tsx` 多处 session 初始化分支在「无选择」时回退 `null`（= Default）。
- **现象（test-vendor 泄漏）**：DB 中残留一行 `vendor=test-vendor / model_name=test-model-9b7f642a / display_name=Test Model`（**随机后缀** = 集成测试 fixture 历史版本生成；当前 `_seed_model_config` 已用固定 `model_name`），并被 `task_model_settings` 2 行（同测试孤儿，FK=RESTRICT）引用。源头为 [`test_task_model_settings_db.py`](../apps/negentropy/tests/integration_tests/interface/test_task_model_settings_db.py) 的 seed-yield-teardown fixture。
- **根因订正（循证复核，⚠️ 初判已证伪）**：初判「teardown 用 `db.delete(mc)` 删跨 session detached 对象 → SQLAlchemy 2.0 async 静默失效（不报错不生效）」**经实测推翻**——用本仓库 `AsyncSessionLocal` 对 `ModelConfig`（无 relationship）与含 `cascade=all,delete-orphan` 的 `Corpus` 各复刻「add→commit→refresh→关闭 session→新 session 内 `db.delete(detached)`→commit」，**两者均无异常且行被真实删除（查回 0 行）**：`session.delete()` 会按 identity key 把 detached 对象重挂当前 session 并于 flush 发 DELETE。逻辑反证亦支持：若每跑必静默失效，随机 `model_name` 后缀将令**每跑泄漏一行**（应见多行），而实际仅残留**一行**，更符合**一次性 teardown 未跑完**（测试中途报错/被中断，或彼时某测试遗留 orphan `task_model_settings` 致 `model_config` 删除触 FK=RESTRICT 而未删成）。历史 granular commit 已被 release squash（`dda324d8`）吞并、旧 fixture 原貌不可回溯，真实触发点无法精确钉死，但可确定**不是 detached-delete 静默失效**。
- **处理方式**（四部分，正交解耦）：
  1. **前端去占位**：`Composer.tsx` 改 `allowClear={false}` 并移除 `placeholder="Default"`，下拉不再出现可清空首项；
  2. **前端默认值**：`home-body.tsx` 新增 `DEFAULT_LLM_MODEL = "openai/gpt-5-nano"` 常量，将 5 处「无选择回退 null」点（`useState` 初值、离开 session、已知 session、pending 转移、首入既有 session 无 persisted）+ **Effect 2 后端 snapshot 未命中点**全部回退默认；`selectedLlmModel` 类型仍 `string|null`（契约不变）但运行时不再为 null；
  3. **后端 fallback 对齐**：[`model_resolver.py`](../apps/negentropy/src/negentropy/config/model_resolver.py) `_DEFAULT_LLM_MODEL` 由 `openai/gpt-5-mini` 改为 `openai/gpt-5-nano`，前后端默认一致；
  4. **清理加固（防复发）**：两处 fixture teardown 改用 `delete(Model).where(id==...)` DELETE 语句替代 `db.delete(detached_obj)`——幂等、不依赖对象/session 状态、不触发 ORM cascade/lazy-load，并顺带删去原 teardown 中**结果被丢弃的 `select()` 死代码**；属稳健性改进，**非**「修复静默失效」（见上「根因订正」）；
  5. **DB 清理（数据非代码）**：单事务按 FK 依赖顺序先删 2 行 `task_model_settings`、再删 test-vendor `model_config` 行（精确按 id + 二次校验 vendor）。
- **验证**：DB 删前后只读计数对照（test-vendor 1→0、引用行 2→0、全表 14 行真实 vendor 无误删）；fixture 清理语义经独立临时脚本证「seed→DELETE teardown→查无残留」（同脚本实测旧 `db.delete(detached)` 在此**亦正常删除**、非泄漏，详见「根因订正」）；后端 grep 确认 fallback；tsc + eslint(`--max-warnings=0`) 双绿；alt-port(3193) dev server + chrome_devtools 复用真实登录态实机：下拉 8 项/3 真实组、`hasDefault:false`、`hasTestVendor:false`、默认 `gpt-5-nano`、双向切换 + localStorage 持久化(`openai/gpt-5-nano`↔`anthropic/claude-opus-4-6`)均正常。
- **同类问题影响 / 跨上下文注意**：①**detached 对象的 `db.delete()` 在 async 下可正常删除**（按 identity key 重挂 session + flush 发 DELETE，已实测），**勿**据此把跨 session detached delete 误判为「静默泄漏」而盲目审计——`test_global_setting_insert_and_read`（line 114-116）即同型写法、实测清理正常。async ORM 下真正危险的是**对 detached 对象触发 lazy-load**（访问未加载的属性/关系 → `DetachedInstanceError`/`MissingGreenlet`，与 312-313 行谱系同源）；seed-yield-teardown 清理仍**推荐** `delete().where()`，理由是幂等、不依赖对象状态、不触发 cascade/lazy-load，而非 `db.delete()` 会失效。②前端「占位/默认」语义变更须穷举**所有** state 初始化分支（本例 home-body 含 6 处，易漏 Effect 2 后端 snapshot 回退点），否则「打开历史会话」等冷路径仍回退旧 null。③`is_default` 字段（DB 层全局唯一默认）与前端默认选中（代码常量）是**两套独立机制**，本期前端默认不读 `is_default`，勿混淆。

---

<a id="I-104"></a>

## I-104：Wiki 节点描述未同步至站点首页卡片（条目层缺列 + 前端取值错源）

- **表因**：主站点 Knowledge / Wiki 为根节点 Harness Engineering（描述「智能体工程化综述」）、Negentropy（描述「熵减引擎设计概念与使用指引」）填了 `DocCatalogEntry.description`，但 wiki 站点首页「内容主题」卡片只显示标题、描述缺失。
- **根因（两处独立断裂）**：
  1. **后端条目层丢字段**：`CatalogDao.get_subtree` 返回的 node dict 含 `description`，但 `wiki_service._apply_container_mappings` 调 `WikiDao.upsert_container_entry(...)` 时只传 `entry_title` 未传描述；且 `WikiPublicationEntry` 根本无 description 列——描述自同步落库即丢失，导航树（`wiki_tree._entry_to_item`）/ nav-tree API / 前端类型一路皆无该字段。`upsert_container_entry` docstring 早已声明容器条目应承载「title、description、entry_id」，属"文档承诺、实现缺失"。
  2. **前端取值错源**：`apps/negentropy-wiki/src/app/page.tsx` 首页卡片按 nav tree 一级节点逐个生成，却用 Publication 级 `pub.description` 给所有卡片赋值（对同一 Publication 恒相同，且该 Publication 描述为空 → 回退「暂无描述」），而非节点级描述。
- **处理方式**（反规范化，与 `entry_title` 同生命周期）：
  1. 迁移 `0051`：`wiki_publication_entries` 加可空列 `entry_description TEXT`（`ADD COLUMN IF NOT EXISTS`，不回填）；
  2. 模型 `WikiPublicationEntry` 加 `entry_description`；DAO `upsert_container_entry` 加 `entry_description` 参数并写入更新/创建两分支；
  3. Service `_apply_container_mappings` 传 `entry_description=node.get("description")`；`_freeze_snapshot` frozen dict 同步冻结该字段；
  4. `wiki_tree._entry_to_item` 经 `getattr(entry, "entry_description", None)` 输出，合成容器补 `None` 保形；
  5. 前端 `WikiNavTreeItem` 加可选 `entry_description`；`page.tsx` 改为 `item.entry_description || pub.description || "暂无描述"`（节点级优先 → Publication 级回退 → 占位）。
- **后续防范**：
  1. **denormalize 字段须全链同改**：`WikiPublicationEntry` 这类"发布快照"表新增展示字段，必须同步覆盖「DAO upsert 参数 + sync 服务写入 + 快照冻结 + nav tree 输出 + 前端类型 + 渲染取值」六层，漏任一层即断链；
  2. **docstring 承诺即契约**：`upsert_container_entry` docstring 写了 description 却从未实现，属危险的"虚假完备"——新增/审阅时须核对 docstring 声明字段与签名/落库是否一致；
  3. **逐节点卡片禁用聚合级字段兜底**：前端按节点渲染的卡片，描述/图标等须取节点自身字段，`pub.*` 仅作回退，勿对所有同级卡片赋同一聚合级值。
- **生效注意**：与 `entry_title`/`display_name`（I-040）一致，新列对**既有已发布数据**需用户主动点一次「同步并发布」回填后首页卡片才显示描述（迁移不隐式回填）。
- **同类问题影响**：与 I-002（`sync_entries_from_catalog` 死代码 + 契约缺口）同域——凡 Catalog → Wiki Publication 的字段映射（未来 icon / cover / order 等节点元数据）都须按"六层全链"核对；其它经 `getattr` 读 ORM 的 duck 调用点新增字段时记得给安全默认。

---

<a id="I-105"></a>

## I-105：Routine 编辑/查看面板五屏割裂统一为单一「Edit Routine」抽屉 + 模板「使用」内联展开被遮挡（2026-05-31）

- **需求触因**：Interface / Routine 模块存在 5 个职责重叠、文案中英混杂的编辑/查看面板（只读详情抽屉 `RoutineDetailDrawer` + 编辑模态 `RoutineFormDialog` + 模板详情抽屉 `TemplateDetailDrawer` + 模板三步向导 `TemplateFormDialog` + 内联创建 `InlineCreateFromTemplate`），体验割裂、字段定义重复。用户要求收敛为单一可直接编辑的「Edit Routine」通用抽屉、宽度 1.5×、文案全英文一致。
- **表因（图 4 遮挡 bug）**：模板库点击「使用此模板」展开的内联填写区被下一行卡片遮住、无法操作。
- **根因（图 4）**：`templates/page.tsx` 把 `TemplateCard` 与 `InlineCreateFromTemplate` 放进同一 grid cell（`<div key={t.id}>`），grid cell 无 `overflow`/定位上下文，卡片 `h-full` + 内联块在 cell 内堆叠 → 内联块底部被相邻 grid item 的卡片视觉覆盖。属「把展开态塞进等高网格单元」的布局误用。
- **处理方式（正交分解：单组件判别式驱动）**：
  1. 新增 `RoutineEditDrawer.tsx`，以判别式联合 `mode`（`routine-create`/`routine-edit`/`template-create`/`template-edit`/`use-template`）驱动 5 种形态——`entity ∈ {routine,template} × op ∈ {create,edit}` + 一个实例化态。页面是「打开哪个 mode」的单一事实源，抽屉只自持表单草稿态；
  2. 图 4 根治：模板「Use」改为**打开抽屉**（非内联展开），删去 grid cell 内联分支，回归「一个卡片一个 grid cell」；
  3. 图 1+2 合并：行点击直接进可编辑抽屉，底部 Edit→**Save**（不再二次弹模态）；图 3：模板卡片进同一抽屉，内置只读仅 Use、用户模板 Save+Use+Delete；
  4. 提交统一走 `createRoutine`/`updateRoutine`（模板 `is_template:true` + 元数据并入 config）；模板「Use」忠实提交用户编辑过的完整字段（`from-preset` 快捷通道与 6 个旧组件 + 死代码 `PresetCard`/`CreateFromTemplateDialog` 一并删除，净减 ~1824 行）；
  5. 宽度 `w-[460px]`→`w-[690px]`（实测 690px）保留 `max-w-[92vw]` 窄屏兜底。
- **UX 加固（ui-ux-pro-max skill 循证）**：①可见 label 替代原 placeholder-only（Goal/Acceptance 等，修原 High-severity a11y 缺陷）；②read-only ≠ disabled——运行中/内置模板只读态附**恢复路径**说明（"Pause to edit"/"Click Use"）；③弃改二次确认（dirty close → "Discard changes?"）防误丢编辑；④字段错误 icon+文案（非仅红框）+ `aria-live`。
- **关键易错点 / 二阶风险**：
  1. **SSE 刷新勿重置草稿**：抽屉表单**仅挂载时** seed 初值，外层按 `key={kind}:{id}` 强制重挂以切实体；同一 routine 的 `selected` prop 更新（SSE 状态翻转）只流向 header 状态徽标/`readOnly`/footer 控制（读实时 prop），不回灌 `form` 草稿；
  2. **脏基线 seed 同源**：`baseline = useState(form)` 复用 `form` 的 `useState(() => buildInitial(mode))` 初值——`use-template` 的 `crypto.randomUUID()` key 只生成一次，避免 form/baseline 双生随机致**恒脏**（误判 + 每次关闭都弹弃改确认）；
  3. **运行中锁定不静默**：SSE 将状态翻 running 时若用户有未保存编辑，字段会即时 disabled + 隐藏 Save——加 `wasRunningRef` 边沿检测 + `toast.warning` 显式告警，避免「字段变灰 + Save 消失」成为无声数据丢失陷阱；
  4. **判别式收窄取 id 勿用 `as` 强转**：`mode.kind === "routine-edit" ? mode.routine.id : mode.template.id`（按 kind 穷尽），保留联合穷尽性，未来新增 mode 由编译器兜底（`as {template}` 强转会让缺 `.template` 的新 mode 编译通过、运行时 throw）；
  5. **React Compiler 规则**：`isDirty` 比较基线用 **state**（非 render 期读 `ref.current`，触 `react-hooks/refs`）；字段错误渲染用普通函数 `renderFieldError()`（非 render 期创建组件，触 `react-hooks/static-components`）。
- **验证**：`pnpm typecheck`（pretypecheck 重建 `@negentropy/agents-chat-core` 消除 stale-dist 噪声）+ eslint(`--max-warnings=0`) 双绿；alt-port 3193 `next dev` + chrome_devtools 复用真实登录态实机走查 **5 条 mode 全链路**：图 4「Use」弹抽屉不再被遮挡、cwd 必填校验 + 实际创建并跳转详情；图 1+2 行点击直接可编辑 + Save（PUT 200 + 列表/详情刷新）；paused 显 Resume/Cancel + Save、failed 显 Delete；内置模板全字段 disabled 仅 Use；New Routine 空表单 + Advanced 折叠；弃改确认；抽屉实测 690px；明暗双主题；console 仅余 font-preload 框架噪声 0 报错。
- **同类问题影响 / 跨上下文注意**：①**展开态/内联块勿塞进等高网格单元**（`h-full` + `grid` cell）——会被相邻 item 遮挡；展开交互优先用抽屉/弹层（脱离文档流 + z-index 分层），或把展开块移出 grid 容器；②多形态面板优先**判别式联合单组件 + keyed remount** 而非 N 个并存组件（消重复字段定义 + 单一事实源）；③React 19 + eslint-plugin-react-hooks v7 的 React Compiler 规则禁止 render 期读 ref / 创建组件，dirty-baseline 用 state、字段助手用普通函数；④抽屉宽度等"任意值"改动后须 computed-style/`getBoundingClientRect` 量化实证（本期实测 690px / 0.54 视口），勿凭截图目测。
- **收尾 chore（2026-05-31）**：I-105 删 UI 组件时遗留 `from-preset` API 管线孤岛——前端 client（`fetchPresets`/`createRoutineFromPreset`）+ 类型（`RoutinePresetSummary`/`RoutineFromPresetPayload`）+ `index.ts` re-export + 对应单测，及后端 `GET /routines/presets`、`POST /routines/from-preset` + `RoutineFromPresetRequest`（均**无调用方、无测试**，已被 `/templates` + `createRoutine` 取代）。本 chore 一并清除，使上文「`from-preset` 快捷通道…一并删除」端到端为真（彻底熵减）；`agents/routine_presets/`（`load_all` + 4 个 YAML）**保留**——仍由合并端点 `GET /routines/templates` 加载内置预设。同步：user-guide [routine-presets.md](../concepts/user-guide/routine-presets.md)「API 参考」改指 `/templates` 与 `POST /routines`；404 错误处理单测载体改用 `fetchKpis`。另统一两页 Save 体验——`templates` 页 `template-edit` 保存后抽屉保持打开（对齐 `routine` 页 `routine-edit`，草稿基线由抽屉自身 `setBaseline` 重置）。

---

<a id="I-106"></a>

## I-106：Routine 执行「全过程」动作级审计 + 实时流（事后审计 + 边跑边看）

- **表因**：Routine 单任务页虽名为「全过程」视图，但仅到迭代粒度——每轮只持久化最终摘要（`summary` 截断 2000 字符）+ 成本/轮数/评分。Claude Code 在一轮内真正执行的**所有动作**（读/改/跑命令、中间推理）以及评估阶段的 Judge prompt/原始回复、Gate 完整输出全部被丢弃，无法事后审计与 Review。
- **根因**：
  1. `engine/claude_code/service.py` `_invoke_cli` 逐条解析 stream-json 但只取最终 `result`，丢弃每个 `tool_use`/`tool_result`/中间 `assistant`；且 assistant 分支误读扁平 `event.get("content")`（真实 CLI 嵌套在 `message.content` 块列表）——**实为死代码**；
  2. `engine/routine/evaluator.py` 的 Judge prompt、原始回复、Gate 完整输出本地算出后即弃，只留 score/verdict/reflection/gate_exit_code。
- **处理方式**（全链路，新表 + 捕获 + 持久化 + 实时 + 审计 UI）：
  1. **新表** `routine_iteration_events`（模型 `RoutineIterationEvent` + 迁移 `0052`，schema `negentropy`，双 FK CASCADE + `UniqueConstraint(iteration_id,seq)` + 两索引）——append-only 动作事实流；
  2. **归一化捕获** `service.py::_normalize_stream_event`（防御式解析 system/init、assistant 块列表→text/tool_use/thinking、user tool_result 字符串/块列表、result、未知 type **绝不丢弃**）+ `_cap`/`_coerce_content`/`_cap_json`（16KB/字段）+ `_MAX_EVENTS_PER_ITER=1000` 封顶 + `_truncated` 哨兵；顺手修复 assistant 摘要回退读 `message.content`；
  3. **`invoke(on_event=...)` sink + `events_holder`** 可变容器（仿 `session_holder`），超时/取消/出错路径亦回带已捕获部分事件；
  4. **Runner 持久化**：`_do_write_back` 在 `rowcount==1`（与计数同条件）+ `capture_events` 开关下，`pg_insert(...).on_conflict_do_nothing(["iteration_id","seq"])` 批量插 seq 0..N-1，与状态翻转同事务；`_make_action_sink` 经非阻塞总线（`put_nowait`+丢旧）实时广播 `action` 事件（`suppress` 异常，绝不阻塞 CC 执行）；
  5. **Orchestrator 评估事件**：`_persist_eval_events` 仅在迭代翻转 `evaluated` 时以 DB 侧 `MAX(seq)+1` 追加 gate+evaluation 行（`on_conflict_do_nothing`），**评估失败重试期间 status 停留 executed 不追加**（防每 tick 重复）；`EvaluationResult` 新增 judge_prompt/judge_raw/gate_output；
  6. **API** `GET /routines/{id}/iterations/{iid}/events`（升序 seq 分页，catch-all 代理自动转发，**无需新前端路由**）；events 不内联进迭代详情（保持列表/详情载荷小，抽屉懒加载）；
  7. **审计 UI**：`IterationAuditDrawer`（复用 `BaseDrawer`，宽 ~720px，懒加载 + 实时缓冲按 seq 去重合并 + 终态回查）+ `IterationEventTimeline`（纵向 trace，类型图标**颜色+图标双编码**，分组 执行→结果→门控→评估，折叠展开 input/output/context 用 `JsonViewer`/`pre`，skeleton/空态/LIVE 脉冲/`role=alert`）；`useRoutineDetailLive` 增 `liveActionsByIteration`（仅在途迭代缓冲，**action 事件不触发整 routine 重拉**）。
- **后续防范**：
  1. **签名变更的 cascade**：`invoke`/`_invoke_cli` 新增 kwargs 后，既有用 4-arg mock 替换 `_invoke_cli` 的单测会以「takes 4 args but 6 given」失败被吞为 `error`——替换内部协程的 mock 必须同步新签名（`test_claude_code_service.py::test_invoke_timeout_returns_partial_session_id`）；
  2. **`_cap` 输出须 ≤ limit**：截断标记若**追加在 limit 之外**会使返回值超长，写入定长列（`title` String(255)）触发 `StringDataRightTruncation` 中断评估事务——`_cap` 必须从 head 预扣标记预算；定长列入库再做 `[:255]` 防御性收口（runner 与 orchestrator 两处一致）；
  3. seq 双写者（runner 0..N-1 / orchestrator MAX+1）全程 `ON CONFLICT DO NOTHING` 兜底 reaper/abort/重试竞态；
  4. 实时为 best-effort，**持久化端点为事实源**（队列满丢弃的事件经 refetch 补齐）。
- **验证**：unit（归一化各形态/截断边界/seq 单调/tool_use↔tool_result 配对/sink 异常吞噬）+ integration（写回 seq 幂等/capture 关闭仍翻转/gate+eval 追加于 MAX+1/失败重试零事件/超长 verification_command 不溢出）+ API（升序分页 + 404）共 **66+ 用例全绿**；迁移在隔离库 upgrade/downgrade 往返干净；alt-port 3194 dev server + 路由级 router-only verify 后端（3393，无心跳）+ 13 条种子事件，Playwright 明暗双主题实机走查：4 分组正确、人读标题（`Read src/...`、`Bash: pytest -q`、`Judge: progressing · 72`）、error 徽章、cost、折叠 JsonViewer 展开 `command`/`tool_id`——全部如设计；验证后**删种子事件+手建表恢复 live DB 原状**。
- **同类问题影响 / 跨上下文注意**：**跨工作区 alembic `0052` 撞号（已解决）**——本分支原 `0052_routine_iteration_events`（revises `0051`）与 sibling（`tel-aviv-v1`/`routine-failed-restart`）的 `0052_routine_eval_floor_seq`（同 revises `0051`）撞号。sibling 先合入 `origin/feature/1.x.x` 后，处理方式 = **merge 最新基线 + 将本迁移线性重链为 `0053`（revises `0052`，renumber 文件名/`revision`/`down_revision`/docstring 四处一致）**，`alembic heads` 单 head 收敛。隔离库实测 `0051→0052(eval_floor_seq)→0053(events 表)` upgrade/downgrade 往返干净，两特性运行期共存（**79 用例全绿**：本审计事件 + sibling eval_floor/restart）。**教训**：共享 DB + 多工作区并行时迁移撞号是常态；后合入者须 fetch 最新基线、把自己的迁移重链到对方之后（**严禁 rebase，用 merge**），并验证单 head + 往返；测试文件「文件尾各自追加新用例」也极易触发同段冲突，解析时须**两侧用例都保留**。

---

<a id="I-107"></a>

## I-107：Memory Core Memory e2e 在 CI 失败：Playwright route mock 非 hermetic（本地有后端掩盖）（2026-05-31）

> 注：本条原编号 I-106，因与 `feature/1.x.x` 上先合入的 Routine 审计条目（现 I-106）合并冲突，按「后合入者顺延」重编为 107。

- **表因**：`ui-quality / UI Playwright Smoke` 仅 `tests/e2e/memory/core-blocks.spec.ts` 两例失败（其余 68 例全过）。「列出 blocks」断言记忆内容 `toBeVisible` 超时（元素未渲染）；「新建 block」点击 `New Block` 按钮 30s 超时（`element is not enabled` —— 按钮始终 disabled）。**本地（含 alt-port dev server）全过**，仅 CI 复现。
- **根因**：测试**非 hermetic**。`New Block` 按钮 `disabled={!activeUserId}`，`activeUserId` 由 `fetchMemories()` → `GET /api/memory?app_name=negentropy` 的用户聚合列表自动选中；`useCoreBlocks` 同样依赖选中的 user。原 `mockUserList` 用 `page.route("**/api/memory", …)`——**glob 无尾通配**，匹配不到带 query 的 `/api/memory?app_name=negentropy`。该请求遂未被拦截，**穿透 Next 代理回退到真实后端**：本地后端（:3292）在跑 → 返回真实 users → `activeUserId` 被设 → 测试假性通过；**CI 无后端**（日志可见 `Error connecting to backend ... fetch failed`）→ 代理 502 → `fetchMemories` throw → `users=[]` → `activeUserId` 恒 null → 按钮 disabled + 列表永不加载。环境差异（本地有后端 / CI 无）掩盖了 mock 缺口。
- **处理方式**：把两例改为**单一 catch-all 始终 fulfill**——`page.route("**/api/memory**", …)`（带尾通配，匹配带 query 的 URL），内部按 `url.includes("/api/memory/core-blocks")` 分支返回 core-blocks，否则返回 `USER_LIST`，**绝不回退网络**。复刻 `memory-pages.spec.ts`「Retrieval Metrics」passing 例的成熟范式。
- **验证**：以 CI 等价**无后端** webServer（`playwright.config.ts` 默认 `pnpm build && pnpm start` on :3210，注释明示「没有 backend」）本地复现——改前必败、改后 `core-blocks.spec.ts` 2/2 过、`tests/e2e/memory/` 全量 21/21 过。
- **后续防范 / 同类问题影响**：①Playwright route glob **务必带尾 `**`**（`**/api/x**`）以匹配 query string——`**/api/x` 不匹配 `/api/x?…`，是静默穿透的高频坑；②**E2E 必须 hermetic**：CI 无后端，凡页面初始化依赖的接口（尤其驱动「默认选中/按钮可用态」的列表类接口）都须 mock 且 catch-all **always-fulfill**，勿留「未匹配 → 穿透代理 → 撞真实后端」的回退路径；③**本地验证须复现 CI 拓扑**：涉及后端代理的 e2e 用默认 config（自带无后端 webServer on :3210）跑一遍，勿只在「本地后端在跑」的 alt-port 环境验证，否则 mock 缺口被真实后端掩盖；④凡「按钮 disabled / 列表空」类 e2e 失败，先查**前置数据接口的 mock 是否命中**（route glob、query、method），而非急改断言或加 `waitFor`。

---

<a id="I-108"></a>

## I-108：Routine 交互模式双向 stdin 死锁 + 评估门控在 worktree routine 用错 cwd（全闭环阻断，2026-06-02）

- **表因**：实机走 Routine 全闭环（resume → dispatch → execute → evaluate → decide）时，**没有一个 routine 能跑通**。两个独立缺陷叠加：(1) 任何 routine 启动后迭代恒卡在 `in_flight`、`turn_count=0`、`cost=0`、零审计事件，Claude Code 子进程 CPU 0% 长期 sleep，直到外层超时（默认 3h）或被 kill——卡死的子进程占满 Runner 全局并发槽位（`max_concurrent=2`），导致**后续所有 routine 永远无法 dispatch**（`launched=0`，假性「调度停摆」）；(2) 即使绕过 (1)，worktree routine 的产物完美却始终 `gate_exit≠0`、评分被 Judge 规则压在 ≤60、永远达不到阈值。
- **根因**：
  1. **交互模式双向 stdin 死锁**（`engine/claude_code/service.py::_invoke_cli_interactive`，随 #824 auto-answer 引入）：`--input-format stream-json` 下 claude CLI **忽略** `-p <prompt>` 命令行取值，改从 **stdin** 读首条 `user` 消息作为任务输入；旧实现只在检测到 AskUserQuestion 后才写 stdin，**初始 prompt 从未经 stdin 投喂** → CLI 永久阻塞等待 stdin（既不产事件也不退出）。更隐蔽的第二层：即便投喂了 prompt，CLI 产出 `result` 后**仍不自退**，保持 stdin 打开等待更多输入；而 reader 用 `async for ... in _iter_json_events(stdout)` 等 stdout EOF（依赖进程退出）、writer 等 reader 发 None sentinel（依赖 reader 结束）→ **三方循环死锁**。
  2. **评估门控 cwd 错位**（`engine/routine/evaluator.py::evaluate`）：`_run_gate(verification_command, routine.cwd)` 用的是**原始仓库根 `cwd`**，而 worktree routine 的 Claude Code 实际在引擎备好的隔离 `worktree_path` 内改代码（见 `orchestrator._build_config` 的 `effective_cwd`）。门控在 `cwd` 根目录跑 `python3 hello.py` / `uv run pytest` 找不到 CC 在 worktree 内新建/改的文件（`exit 2/127` file-not-found），与 `_build_config` 的 worktree 寻址逻辑**不一致**。
- **处理方式**：
  1. **死锁修复**（三处）：新增 `_build_stdin_user_prompt(prompt)`（封装 `{"type":"user","message":{"role":"user","content":prompt}}\n`，`ensure_ascii=False` 保中文）；启动 reader/writer 后**立即经 write_queue 投喂初始 prompt**；reader 命中 `result` 事件即先 `_emit_events` 落审计、再 `write_queue.put(None)` 闭合 stdin 并 `break`；`gather` 后加 **10s 优雅退出窗口**（`asyncio.wait_for(proc.wait(), 10)`），让 CLI 因 stdin 闭合自然 rc=0 退出，避免 `finally` 抢先 `terminate()` 误判 SIGTERM(143) 把成功迭代标记 error。
  2. **门控 cwd 修复**：新增静态 `RoutineEvaluator._gate_cwd(routine)`=`worktree_path or cwd`（`getattr` 兜底旧视图），`evaluate` 改用之；`_RoutineLike` 协议补 `worktree_path` 字段。
- **后续防范**：
  1. **stream-json 输入模式的契约**：开 `--input-format stream-json` 后 `-p` 失效、prompt 必须经 stdin；且 result 后须**主动闭合 stdin**触发退出——这是「读 + 写 + 子进程退出」三方依赖，任一环不闭合即死锁。新增交互/双向管道路径务必端到端验证「能产事件 + 能干净退出（rc=0 非 143）」。
  2. **僵尸子进程占满并发槽 = 假性调度停摆**：Runner `max_concurrent` 槽被 hang 死的 CC 占满时，现象是「新 routine 永不 dispatch、inspector `launched=0`」，**极易误判为调度器/数据库锁问题**。排查链路应含：`ps aux | grep 'claude -p'` 看僵尸子进程 + CPU%/STATE（0%/S = 等 stdin 死锁）+ 进程级 RCA（`lsof -p` 看 PIPE fd）。
  3. **「机制（worktree 寻址）」必须在所有消费点一致**：CC 执行 cwd（`_build_config.effective_cwd`）与门控执行 cwd（`evaluator._gate_cwd`）**同源**，否则产物与验收错位、评分恒低、无限迭代直至 `max_iterations` 假性 `failed`。新增任何「在 routine 工作目录跑命令」的代码都须走统一的 worktree 寻址。
  4. **gate 失败的两面性**：`gate_exit≠0` 既可能是「产物未达标」也可能是「门控命令本身环境不匹配」（如 `python` 不存在只有 `python3`、cwd 错位）。Judge 的 reflection 能准确诊断（实测「环境缺少 python 命令」「找不到 hello.py」），是排查 cwd/环境类门控误判的高价值信号。
- **验证**：①隔离单测（`uv run python` 直调 `ClaudeCodeService.invoke` interactive，连跑 3 次稳定 `status=success`/`turns>0`/`session_id` 回带；AskUserQuestion auto-answer 路径 `turns=2`/`error=None`）；②新增单测 `test_routine_evaluator_gate.py`（5 例：`_gate_cwd` worktree 优先/回退 cwd/空串回退/全 None/缺属性兜底）+ `test_claude_code_service.py` 新增 3 例（stdin prompt builder × 2 + `_DuplexFakeProc` 端到端复刻「prompt 经 stdin 投喂 + result 后闭合 stdin 干净退出」）；routine+claude_code 全量 **85 用例全绿**；③**实机全闭环**（Chrome devtools 实操，dest-project `data-la-maps` + baseline `origin/feature/1.x.x`）：修复前 #1-#4 `gate=2` 评分卡 55；门控 cwd 修复后 restart → #5 `gate=0` 评分跃升 95 → IMPLEMENT 自动推进 FINALIZE → #6 执行 git add/commit/push/`gh pr create` → 捕获 `PR_URL`（实建 PR #1）→ routine `succeeded`/`term=success`/score 98 → worktree `on_success` 自动清理（`worktree_status=cleaned`、物理目录删除）；ConvergenceChart/Gantt/PR card/审计抽屉（49 CC 事件 + 2 Negentropy 事件，owner 归属正确）全部正确渲染；原「项目复刻」routine resume 后 #2 正常 dispatch、产 8+ 审计事件（init→thinking→Agent→Bash/Read→task_progress，证明 CC 真实执行不再死锁）；手动 `POST /cleanup-worktree` 对 cancelled/failed routine 的 worktree 回收亦验证通过。
- **同类问题影响 / 跨上下文注意**：缺陷 (1) 自 #824（auto-answer 引入交互模式）起潜伏，凡 `settings.routine.auto_answer_questions=True`（默认 ON）的 routine 全部受害；缺陷 (2) 自 #793（隔离 worktree）起潜伏，凡配 `verification_command` 的 worktree routine 全部受害。二者叠加使 Routine 子系统**整体不可用**，但因 hang 表现为「慢」而非「报错」、低分表现为「还在迭代」而非「失败」，**极具隐蔽性**，必须实机全闭环（非单测）才能暴露。修复均为纯后端 `service.py`/`evaluator.py`，无 schema/迁移变更，无前端改动。
- **收尾 chore（2026-06-02）— PR#831 CI 集成测试因 sibling PR#829 守卫红**：本 PR（#831）CI 的 `backend-quality / Backend Integration Tests` 报 5 例失败（`test_routine_orchestrator.py` 3 个 dispatch + `test_routine_api.py` 2 个 restart），均非本 PR 改动所致——而是 sibling **PR#829「补齐 restart/resume 端点 baseline_branch 守卫 + orchestrator 纵深防御」**先合入基线后，给 `_dispatch_due`（无 baseline 的非模板 routine 直接 `terminate(unrecoverable)` + `launched=0`）与 restart/resume 端点（无 cwd+baseline → 409）加了守卫，**却未同步更新既有集成测试**（这些测试造的 routine 不带 baseline_branch/cwd）。本地跑全绿是因为本工作区基线停在 #829 之前（`30e84fb1`），而 CI 把 PR merge 进**更新的基线**（含 #829）后才暴露。处理方式 = **merge 最新基线 + 修测试满足新守卫**：3 个 dispatch 用例补 `baseline_branch+cwd`，auto-launch 用例 `patch("...workspace.ensure_worktree", AsyncMock(return_value=WorkspaceInfo(...)))` 避免真实 git；2 个 restart 用例接入既有 `git_repo` fixture（真实临时 git 仓库 + `main` 分支）并在 create 时带 `cwd+baseline`。**教训**：①给 API/编排加「拒绝某类输入」的守卫时，**必须同批次更新所有造该类输入的测试**，否则破窗在 sibling PR 的 CI 才爆；②本地集成测试通过 ≠ CI 通过——本地基线可能滞后于 origin，**合 PR 前应 `git fetch && git merge origin/<base>` 把最新基线纳入再跑测试**，复现 CI 的 merge 拓扑；③守卫类 PR 的「纵深防御」（API + orchestrator 双层）会放大测试面，新增守卫点须全量跑 routine 集成测试而非仅单测。

---

<a id="I-109"></a>

## I-109：Routine CC 会话上下文窗口耗尽导致死亡螺旋（巨型长任务自迭代夭折，2026-06-03）

- **表因**：实机全闭环验证 Routine `a83d9c94`（"Map 项目复刻"：Go 版 athens-v2 → Python 3.13 一比一复刻到 data-la-maps，巨型任务）时，routine 仅跑 5/50 迭代、$12/$5000 预算即 `failed`/`unrecoverable_error`。迭代序列异常：seq=1 冷启动跑 **157 turns / $10.19** 成功（score=50），seq=2~5 全部 `exec_status=error`、summary 恒为 `"API Error: The model has reached its context window limit."`，seq=4/5 更是一启动即 1 turn 失败、`cost=0`。连续 4 次 exec error 触发 `decision._consecutive_exec_failures≥3` → `unrecoverable_error` 终止。
- **根因（三处协同缺陷）**：
  1. **错误识别只看 exit code**（`engine/claude_code/service.py`）：`_invoke_cli` / `_invoke_cli_interactive` 收尾均 `status = "success" if proc.returncode == 0 else "error"`，**丢弃 result 事件已携带的 `is_error` 信号**——把「可自愈的会话上下文耗尽」与普通失败混为一谈。实测上下文耗尽的 result 事件形态为 `{subtype:"success"（误导！）, is_error:true, result:"API Error: The model has reached its context window limit."}` + exit 1，故识别**必须以 `is_error` + 文本为准，不能依赖 subtype**。
  2. **session 污染**（`engine/routine/runner.py::_do_write_back`）：`if result.session_id: routine.claude_session_id = result.session_id` **无条件回写**，即使 exec error。CC resume 一个已耗尽会话时其 `system/init` 仍报同一 session_id，于是 routine 被**永久钉死在已满会话**，后续每轮 resume 一启动即撞上下文上限——死亡螺旋。
  3. **无条件 resume**（`engine/routine/orchestrator.py::_build_config`）：`config.resume_session_id = routine.claude_session_id` 无「会话已耗尽则冷启动」逃逸路径。
- **修复可行性关键事实**：`prompt_builder.build_prompt` **每轮都注入完整 goal + acceptance_criteria + 最近 N 条 reflections + 隔离 worktree 上下文**；worktree 是持久状态（既往 commit + working tree 全保留）。**故 CC 会话仅是「工作记忆优化」而非「正确性必需」**——重置 session 让下一轮在同一 worktree 冷启动、重读既往产出即可续干。这与 `restart` 端点本质不同：restart 会 `remove_worktree` 销毁既往产出，**不能用于恢复长任务**。
- **处理方式（最小外科手术 + 机制/策略分离，零 DB 迁移）**：
  1. **机制层**（service.py）：新增纯函数 `_classify_result_error(result_event, returncode)` + 常量 `ERROR_KIND_CONTEXT_EXHAUSTED`；双信号 OR 识别（文本 `_CONTEXT_EXHAUSTION_RE` 主据 + subtype `_CONTEXT_SUBTYPES` 辅据），仅 `returncode!=0` 触发不误伤成功路径；`ClaudeCodeResult` 增 `error_kind` 字段（默认 None 向后兼容）；`_invoke_cli` / `_invoke_cli_interactive` 两路径保存原始 result 事件并共用该纯函数分类。
  2. **策略层**（runner.py `_do_write_back` 三态）：上下文耗尽且 `reflections._context_resets < context_reset_max` → 清空 `routine.claude_session_id`（下轮冷启动）+ 计数 +1 + 给 `iteration.metrics` 打 `context_exhausted` 标记；达上限 → 不清、记 `_context_reset_exhausted`（落回 unrecoverable 自然路径防 runaway）；非上下文耗尽 → 维持原 session 续接。**orchestrator dispatch 零改动**（session 已被清空 → 下轮自然冷启动，解耦红利）。
  3. **decision.py 不误判**：`decide` 增显式入参 `max_context_resets`（纯函数边界，不读 settings）；`_consecutive_exec_failures` 在 `max_context_resets>0` 时把标记 `context_exhausted` 的失败**透明跳过**（continue，不计数也不中断），避免可自愈失败被误判 unrecoverable；runaway 由 runner 侧重置计数上限兜底。
  4. **配置**：`RoutineSettings.context_reset_max`（默认 10，`config.default.yaml` 同步）。
- **后续防范 / 跨上下文注意**：
  1. **CLI result 事件的 `subtype` 不可靠**：上下文耗尽时 subtype 竟为 `"success"`，凭它判错会漏判。识别可恢复错误类型须以 `is_error` + result 文本为准，subtype 仅作辅助信号。
  2. **「执行失败」需区分可恢复 vs 不可恢复**：原系统把所有 exit≠0 一律当 error 计入连续失败守卫，对「会话上下文耗尽」这种纯属工作记忆溢出、可经冷启动自愈的错误一刀切终止。新增错误类型时应评估其可恢复性，纳入 `error_kind` 分类与对应自愈策略。
  3. **session 是工作记忆而非事实源，worktree 才是持久状态**：worktree routine 的真相在隔离工作区（含 commit + working tree），CC 会话可丢弃重建。任何依赖「resume 同一会话」的逻辑都应有「会话不可用则冷启动」的退化路径。
  4. **巨型长任务会耗尽 1M 上下文**：本例模型为 `claude-opus-4-7[1m]`，单轮 157 turns 即撑满。长周期 routine 必须具备跨会话的上下文管理（冷启动自愈 + reflections 注入 + worktree 持久），不能假设单一会话能承载整个任务。
- **验证**：①单元（`test_claude_code_service.py` 10 例覆盖 `_classify_result_error` 用 seq=4 真实事件 fixture / 全 marker 大小写容错 / subtype 独立信号 / 负例防误判 / `_invoke_cli` 端到端打标签；`test_routine_decision.py` 5 例覆盖可自愈失败放行 / reset_max=0 退化 / 普通 error 仍 unrecoverable / continue 不隔断链 / success 归零）+ 集成（`test_routine_orchestrator.py` 3 例覆盖 runner 写回清 session+标记 / 成功正常续接 / 达上限封顶）；routine+claude_code 全量 **144 用例全绿**，零回归；ruff clean。②**实机全闭环**（Chrome devtools，复活 `a83d9c94`）：改 DB 复活（`status=running`、`claude_session_id=NULL`、`eval_floor_seq=5` 隔离旧失败窗口、保留 worktree）后，inspector 下一 tick dispatch seq=6——CC 子进程 `claude -p`（**无 `--resume`，确认冷启动**）、`resume_session_id=NULL`、189s 内产 **339 审计事件含 112 tool_use**（对比旧 seq=4/5 仅 ~6 事件 1 turn 即死），routine 持续 `running`、worktree（123.3M seq=1 产出）完整保留。UI 迭代时间线、Evaluator-Optimizer Loop、Reflexion 注入面板全部正确渲染。
- **同类问题影响 / 跨上下文注意**：缺陷自 Routine 子系统引入即潜伏，凡「单会话上下文撑满」的长任务全部受害（短任务因不撑满上下文不触发）。承 I-108 修复使 Routine 全闭环可跑通后，本缺陷是「跑得足够久」才暴露的下一层失败模式——**只有用巨型真实任务实机长跑才能发现，单测与小任务均无法触发**。修复纯后端（service.py/runner.py/decision.py/config），无 schema/迁移变更，无前端改动；新增字段/参数均默认向后兼容（`error_kind=None`、`max_context_resets=0` 退化原行为）。

---

<a id="I-110"></a>

## I-110：Routine worktree 隔离缺失「源目录只读读授权」物理通道——Prompt 声称可读而运行时无法兑现（复刻类长任务硬阻断，2026-06-06）

- **表因**：以「Maps 项目复刻」（`9e90c3c7`，Go `platform-maps/jerusalem-v3`→Python `data-la-maps`）为模板的复刻类 routine，goal 明确要求 CC「通过 `/add-dir` 加载 source-project 全量代码进行源项目全方位分析」，但 CC 在隔离 worktree 中实际**读不到** worktree 之外的 Go 源码（407 文件）；隔离 system prompt（ISSUE 见 commit `002f58dd`）虽声称「goal 显式引用的绝对路径可读」(rule 2)，却无任何物理机制兑现该读权限。复刻因「看不到源」而不可能做好（历史 iter1 仅靠零散探索拿到 92 分，本质是盲人摸象）。
- **根因**：**Prompt 授予了运行时无法兑现的读权限——隔离的物理层与 prompt 层不一致**：
  1. CC 子进程 cwd 被钉在隔离 worktree；Claude Code 对 cwd 之外的路径默认不可读，需经 `--add-dir`（CLI）/`add_dirs`（SDK）显式授予；
  2. goal 让 CC 用 `/add-dir`——但 `/add-dir` 是**交互式 slash 命令**，在 `claude -p` 非交互子进程 / SDK `query()` 中**完全不生效**；
  3. `grep -rniE "add[_-]?dir|additional_director"` 全 `engine/` **零命中**——`ClaudeCodeConfig` 无 `add_dirs` 字段，`_build_cli_args` 不发 `--add-dir`，`_build_config` 也无来源接线。三层皆缺，rule 2 的「可读」沦为空头支票。
- **处理方式**（物理授权 + 只读封锁 + prompt 对齐，最小干预）：
  1. `claude_code/models.py`：`ClaudeCodeConfig` 增 `add_dirs: list[str]|None` + `settings: str|None`（repr 安全）；
  2. `claude_code/service.py`：`_build_cli_args` 逐目录发 `--add-dir <path>`（**非逗号合并**，经 SDK 源码 `subprocess_cli.py::_build_command` 核实）+ `--settings <json>`；`_invoke_sdk` 经 `hasattr` 守卫设 `options.add_dirs`/`options.settings`（SDK 未装时仅告警，CLI 为权威路径）；**两处** config 重建点（`_invoke_cli` + `_invoke_cli_interactive`）均补透传 `add_dirs`/`settings`（同 credential 静默丢弃回归类——Routine 实际走交互式路径）；
  3. `routine/orchestrator.py`：新增 `_normalize_read_dirs`（绝对化+去重+滤杂质）与 `_build_readonly_settings`（对每个 add_dir 生成 `permissions.deny:["Edit(//<abs>/**)"]`，`//` 为文件系统绝对锚点）；`_build_config` 从 `routine.config.read_dirs` 填充 `config.add_dirs` + `config.settings`——`--add-dir` 默认授予**读+写**，故必须以 `Edit` deny 把源码物理锁只读（deny 优先级最高，`acceptEdits/bypassPermissions/--add-dir` 均不可越权；CC 仍可 Read，但 Edit/Write/MultiEdit/识别的 Bash 写命令被封死，worktree/cwd 无 deny 写入正常）；`_build_scope_system_prompt` 改为枚举「worktree + 授予的只读源目录（标 READ-ONLY）」并禁止其余，使 prompt 层与物理层一致（无 read_dirs 时回退旧 rule 2 文案，零回归）；
  4. `interface/routine_api.py`：新增 `_validate_read_dirs`，create/update 校验 `config.read_dirs` 为字符串数组且每项绝对化后是已存在目录（422 早反馈）。
- **后续防范**：
  1. **物理隔离的「授予」与「禁止」必须成对、且都落到运行时**——只声明「禁止读 X」而不提供「允许读 Y」的物理通道，会把本可达成的任务变成不可能；任何「prompt 说可读/可写」的语句都要追问「运行时有无对应的物理机制（`--add-dir`/`permissions.allow`/挂载）兑现」，否则即是 I-110 式的「空头权限」；
  2. **`--add-dir` 是读+写双授**：凡需「只读引用外部目录」，必须叠加 `settings.permissions.deny(Edit(//dir/**))` 物理锁只读，不能依赖 prompt 自律（Prompt 无强制力）；
  3. **交互式 slash 命令（`/add-dir`/`/model`/`/compact`…）在 `-p` 非交互子进程中全部无效**——凡 goal/prompt 指示 CC 执行 slash 命令的，引擎都须翻译为等价 CLI flag 或 settings，不能寄望 CC 在 headless 下「自己敲」；
  4. **config 重建点是字段静默丢失的高发区**：`service.py` 有 `_invoke_cli` 与 `_invoke_cli_interactive` 两处 `ClaudeCodeConfig(...)` 逐字段重建，新增任何 config 字段都须同步两处 + 加「重建后字段存活」回归（镜像既有 credential 回归）。
- **同类问题影响**：所有「在隔离环境中需读取环境外资源」的 routine（复刻、迁移、跨仓重构、对照基线 diff 等）此前全部受害；`config.read_dirs` 为通用解。审计点：凡 goal 含外部绝对路径引用的 worktree routine，须显式配 `read_dirs` 方能让 CC 物理读到。
- **验证**：①单元（`test_claude_code_service.py` 7 例：`--add-dir` 逐目录非逗号 / `--settings` 注入 / None 时不发 / 非交互+交互**两处**重建存活；`test_routine_phase.py` 4 例：scope prompt 枚举授予目录且标 READ-ONLY+写限 worktree / 无 read_dirs 回退旧契约 / 无 config 属性不抛 / `_normalize_read_dirs` 去重绝对化滤杂 / `_build_readonly_settings` 绝对锚点 deny 无 allow 削弱）；`routine_phase`+`claude_code` 全量 **84 用例全绿**。②**实机**（Chrome 实机跟踪 + ps/DB）：探针 routine（`77efcd8e`，phased）dispatch 后，运行中 `claude -p` 子进程 argv 实测含 `--permission-mode plan`、`--add-dir /Users/.../jerusalem-v3`、`--settings {"permissions":{"deny":["Edit(//Users/.../jerusalem-v3/**)"]}}`；plan 相位 9 分钟内 CC 对 Go 源 `find/ls/Read` **124 次**（README/go.mod/Makefile/Dockerfile…），零 session/compact 重试——源码物理可读、改写被 deny 封锁，复刻首次具备「看得见源」的前提。③**重派发链路**（iter2/implement）：`--resume <iter1 session>`、cwd 恒为隔离 worktree（**非历史 `/tmp/wt/dispatch-auto`**）、`--add-dir` 与只读 deny 跨迭代保持、`--permission-mode` 随相位 plan→acceptEdits 切换——历史 iter2-5 的「cwd 错位 + 会话死亡螺旋」失败链已端到端愈合。

---

<a id="I-111"></a>

## I-111：测试套件直连生产库——`test_migrations` 降级摧毁生产数据 + orchestrator 测试污染真实 routine（潜伏数据灾难，2026-06-06）

- **表因**：以模板 routine（`9e90c3c7`）复刻任务实机长跑时，发现其历史 iter2 失败于 `working directory does not exist: '/tmp/wt/dispatch-auto'`——而 `/tmp/wt/dispatch-auto` 是 `test_routine_orchestrator.py` 的测试夹具值，却写进了**生产** routine 的迭代行。顺藤摸瓜发现整个测试套件直连生产 `negentropy` 库。
- **根因**：**测试无独立数据库，与生产共享 `negentropy` 库**：
  1. `tests/conftest.py::db_engine` 直接 `create_async_engine(str(settings.database_url))`——生产库；
  2. `tests/integration_tests/db/test_migrations.py::reset_database`（autouse）执行 `command.downgrade(alembic_config, "base")`——**把生产库降级到 base，DROP 全部表 = 摧毁 routines/knowledge/memory/sessions 全部数据**，违反 AGENTS.md「严禁删除现有数据」；其 `_sync_database_url()` 亦读 `settings.database_url`（生产）；
  3. `orchestrator._dispatch_due` / `_evaluate_and_decide` 查询条件为 `Routine.status=='running'`（**扫描全部** running routine，不限于测试自建行）；集成测试 patch `ensure_workspace`→`WorkspaceInfo('/tmp/wt/dispatch-auto')` 后调 `_dispatch_due`，会把该假 cwd 派发给当时正在 running 的**真实**模板 routine → CC 报 cwd 不存在 → 该 routine 随后陷入会话死亡螺旋（I-110 表征的历史 iter2-5 即源于此）。
  - 模板 routine 至今尚存，说明全量 `pytest tests/` 本地近期未跑全——否则 `reset_database` 一次即清空生产库。这是「跑得够全才爆」的潜伏数据灾难。
- **处理方式**（会话级强制隔离到专用测试库，单一改写点）：
  1. `tests/conftest.py` 新增 session 级 autouse fixture `_isolate_test_database`：幂等 `CREATE DATABASE negentropy_test`（asyncpg autocommit 连维护库 `postgres`）→ 覆盖 `Settings` 类的 `database_url` 纯属性返回测试库 DSN → `alembic upgrade head` 迁移测试库 → yield → 还原属性；
  2. 选「覆盖 `database_url` 属性」而非改 `settings.database.url`——后者是 frozen pydantic 模型（`_check_frozen` 拒写）；而 `database_url` 是 `@property`（`str(self.database.url)`），且**同进程** alembic env.py（`configuration["sqlalchemy.url"]=str(settings.database_url)`）、`_sync_database_url`、conftest `db_engine` 全经它读 DSN——改一处即让迁移测试的 down/up、orchestrator 集成测试、全部 DB 访问落到 `negentropy_test`，绝不触碰生产库；
  3. `db_engine` 无需改动（读 `settings.database_url`，已被改写）。
- **后续防范**：
  1. **测试**与**生产**必须物理分库——任何 conftest/fixture 直读 `settings.database_url` 建引擎或跑 DDL 都是红线，CR 必须确认测试落到 `*_test` 库；
  2. **破坏性 DDL 的 autouse fixture（`downgrade base` / `DROP` / `TRUNCATE`）尤其危险**——必须在物理隔离的库上执行，且 fixture 自身应断言所连库名以 `_test` 结尾方可放行；
  3. **扫描全表的编排逻辑（`status=='running'`）在共享库下会跨数据污染**——集成测试 patch workspace/外部副作用时，必须保证库隔离，否则测试副作用外溢到生产行；
  4. 可选加固：在 `_isolate_test_database` 起始 `assert not str(settings.database_url).rstrip('/').endswith('/negentropy')` 之外，再对生产库名做显式黑名单断言，杜绝任何回退路径直连生产。
- **同类问题影响**：所有 `tests/integration_tests/**` 此前都在生产库跑（knowledge/memory/mcp/interface 等）；隔离后一律落 `negentropy_test`。承 [I-100](#)（test_runner 污染 sys.modules）同源——测试隔离是系统性议题，DB 层是其最危险的一环。
- **验证**：隔离前快照生产库 `routines=30 / iterations=174 / 模板存在`；跑 `test_migrations.py`（含 stairway down→up，历史会清生产库）+ `test_routine_orchestrator.py` + `test_routine_phase.py` 共 **59 例全绿**；跑后生产库快照**完全不变**（30/174/模板在），`negentropy_test` 库建成且 `routines=0`（干净隔离）——数据灾难闸门关闭。

---

<a id="I-112"></a>

## I-112：Routine PLAN 相位评估误跑验证门控（pytest），对无实现的方案污染评分（2026-06-06）

- **表因**：phased routine 的 PLAN 相位迭代评估后，迭代行 `gate_exit_code=5`（pytest「no tests collected」）、`verdict=stalled`、`score=50`——方案阶段尚无任何实现，却跑了 `uv run pytest -q`。
- **根因**：`orchestrator._do_evaluate` 构建 `routine_eval_view` 时无条件透传 `verification_command`，`evaluator.evaluate` 凡 `verification_command` 非空即跑门控（`if routine.verification_command:`），**不区分相位**。PLAN 相位无实现，门控必然失败（exit 5/非零），其失败输出喂给 LLM Judge 会错误压低方案评分，且白白消耗 gate 超时延迟。
- **处理方式**（最小干预）：`_do_evaluate` 中 `skip_gate_in_plan = routine.current_phase == PHASE_PLAN`，PLAN 相位把 `routine_eval_view.verification_command` 置 None——`evaluate` 的既有 `if verification_command:` 守卫自然跳过门控，Judge 纯评估方案质量；IMPLEMENT/FINALIZE 相位门控照跑。
- **后续防范**：门控/验证类副作用必须「相位感知」——PLAN（无产物）跳过、IMPLEMENT/FINALIZE（有产物）执行；任何「无条件对当前工作区跑测试」的逻辑都要先问「此相位有无可验证的产物」。
- **同类问题影响**：所有配 `verification_command` 的 phased routine 的 PLAN 相位评分此前都被门控失败拉低；本修复使方案阶段评分回归方案质量本身。
- **验证**：集成测试 `test_plan_phase_skips_verification_gate`（PLAN 相位 eval_view.verification_command 为 None）+ `test_implement_phase_runs_verification_gate`（IMPLEMENT 相位照传）对照锁定，全绿；实机「before」证据：探针 PLAN 迭代 `gate_exit_code=5`（修复前），忠实任务 PLAN 迭代 `gate_exit_code=NULL`（修复后）。

---

<a id="I-113"></a>

## I-113：交互式 CC 产出干净成功 result 后被拆解 SIGTERM(143) 误标 error → phased 长任务 ~iter3 夭折（2026-06-06）

- **表因**：phased routine 的 PLAN 迭代 `exec_status=error`、`exec_error="CLI exited with code 143"`，即便该迭代已产出方案（事件流尾部明确有 `result: success`）；Judge 因见 `exec_status=error` 给出 `stalled`/低分（实测忠实任务 plan 评 40/stalled）。
- **根因**：**「我方拆解」的退出码被当作真实失败**。stream-json 输入模式下 CLI 产出 `result` 后**不自退**、保持 stdin 打开等更多输入；`_invoke_cli_interactive` 的 reader 见 `result` 即主动闭合 stdin 触发其退出，并给 10s 优雅窗口；若 CLI 未在窗口内退出，`finally` 强制 `terminate()`（SIGTERM → rc=143/-15）。旧状态判定 `status = "success" if proc.returncode == 0 else "error"` 据该退出码一律标 error，无视已捕获的成功 `result` 事件。
- **二阶严重性（实测校准）**：实机数据显示该误标主要命中 **PLAN 迭代**（plan 模式下 CC 在 ExitPlanMode + plan_review 回环后产出 result 却不自退 → 拆解 SIGTERM → error/143），而 **IMPLEMENT 迭代多干净退出（rc=0/success）**——故并非「每迭代必 error」（忠实任务实测 iter1=plan/error/143、iter2=implement/success）。其危害有二：① PLAN 迭代被误标 error → Judge 见 `exec_status=error` 给 `stalled`/低分（实测忠实 plan 评 40/stalled），污染方案评分与反思；② **潜在**长跑夭折风险——`decision._consecutive_exec_failures` 把连续 `exec_status∈{error,timeout}` 计数达 `_CONSECUTIVE_FAILURE_LIMIT=3` 即判 `unrecoverable`；正常情况下 implement 的 success 会打断该计数，但若个别 implement 迭代亦因 stdin 拆解迟退而 143，连续 3 次即误判不可恢复夭折。修复从源头消除两者。
- **处理方式**：`_invoke_cli` 与 `_invoke_cli_interactive` 的状态判定改为「**干净成功 result 优先于退出码**」：当 `last_result_event.subtype == "success"` 且 `not is_error` 时判 `success`，否则按退出码判定。关键守卫 `not is_error`：上下文耗尽事件的 `subtype` 误导性为 `success` 但 `is_error=True`，必须仍判 error 并由 `_classify_result_error` 归类 `context_exhausted`——否则会破坏 I-109/`729bfe54` 的死亡螺旋自愈。
- **后续防范**：
  1. **「进程退出码」≠「任务成败」**——当编排方主动 SIGTERM/kill 子进程（超时、拆解、abort）时，退出码反映的是「我方动作」而非「被编排任务的成败」；判定成败应优先采信任务自身的终态信号（此处为 `result` 事件），退出码仅作兜底；
  2. **任何「连续失败计数 → 不可恢复」守卫，其失败判定的准确性是系统能否长跑的命门**——一个把「成功」误标「失败」的上游缺陷，会经此守卫放大为「长任务必在固定轮次夭折」，且只有真正长跑才暴露；新增此类守卫时必须审计「failure 的判定是否会把正常终态误判为失败」；
  3. 交互式子进程「产出 result 后不自退」是 stream-json 模式的既有契约，闭合 stdin 后应给足优雅窗口，且**即使最终 SIGTERM 也不得据此抹掉已捕获的成功终态**。
- **同类问题影响**：所有走交互式路径（`interactive=True`，即全部 Routine）的迭代均受益；非交互路径 `rc` 通常已为 0，该分支为防御性等价、消除两路径漂移。
- **验证**：单测 `test_interactive_clean_result_success_survives_teardown_sigterm`（干净 result + SIGTERM(-15) → success）+ `test_interactive_is_error_result_not_masked_as_success`（`subtype=success` 但 `is_error=True` 仍 error 且归类 context_exhausted，守卫死亡螺旋自愈）；`claude_code_service` 全量 63 例全绿。实机「before」：探针/忠实任务 PLAN 迭代均 `error/143` 含 `result:success` 事件。

---

<a id="I-114"></a>

## I-114：长 worktree routine 的 IMPLEMENT 进度仅以未提交工作树形态滞留——进度丢失风险 + PR 留存缺口（2026-06-06）

- **表因**：忠实复刻长跑实机观测——worktree 已写出 `src/`、`tests/`、`pyproject.toml`、`Dockerfile` 等大量实现且 `pytest` 通过（gate exit 0），但 `git rev-list --count origin/feature/1.x.x..HEAD` 为 **0**（工作分支零提交），全部以未提交工作树形态存在。
- **根因**：`prompt_builder.build_prompt` 仅在 **FINALIZE** 相位注入 `git add -A && git commit`，IMPLEMENT 相位（`继续`/`开始`）无任何提交指令。对能走到 FINALIZE 的 常规 phased routine 无碍；但本类**巨型长任务**（阈值 99 → 评分恒 ≤50、几乎不触发 FINALIZE，且会迭代至 max_iterations=100）下，上百轮成果**始终未落 git**：① worktree 一旦被重建/清理（stale 重建、人工删除、`git worktree prune`），未提交成果**全部丢失**；② 工作分支零提交，FINALIZE/人工建 PR 时 `git push` 仅推空分支（提交在 FINALIZE 内补，但长跑不触发 FINALIZE 即无任何 checkpoint）；③ 无跨迭代 git 检查点，单轮误改无法回滚。
- **处理方式**（最小干预、相位感知）：`build_prompt` 在 **worktree routine 的 IMPLEMENT 相位** 追加「迭代检查点」段，指示每轮收尾 `git add -A && git commit` 提交到工作分支——**仅提交不推送**（推送/建 PR 仍属 FINALIZE），无实质改动则跳过。PLAN（只读）与 FINALIZE（自带 commit+push）不重复注入；扁平 routine（无 worktree）不注入。
- **后续防范**：
  1. **长 agentic 任务必须有跨迭代检查点**——不能让上百轮昂贵成果仅以「未提交工作树」单点形态存续；提交（或引擎侧确定性 auto-commit）是抵御 worktree 丢失的基本保险；
  2. **「提交时机」应相位感知**：PLAN 不提交（无产物）、IMPLEMENT 增量提交检查点（仅本地）、FINALIZE 提交+推送+PR；
  3. **进一步加固备选**（未实施，记录备忘）：引擎在每个 IMPLEMENT 迭代成功写回后**确定性 auto-commit** worktree（不依赖 CC 遵循 prompt），对成本极高的长跑更稳妥；本次先以 prompt 指令落地（与既有 FINALIZE 提交风格一致、零引擎热路径改动）。
- **同类问题影响**：所有 worktree routine 的 IMPLEMENT 相位均受益；尤以「高阈值/不触发 FINALIZE 的长任务」获益最大。
- **验证**：单测 `test_build_prompt_worktree_implement_injects_checkpoint_commit`（IMPLEMENT 注入 commit、禁 push）+ `test_build_prompt_worktree_checkpoint_only_in_implement`（PLAN/FINALIZE 不注入）+ `test_build_prompt_flat_implement_no_checkpoint`（扁平不注入）；`test_routine_phase` 全量绿。实机「before」：忠实任务工作分支 0 提交、15 项未跟踪/改动。
- **加固落地（2026-06-06，承上文「进一步加固备选」）**：将「备选」升级为已实施——引擎侧**确定性 auto-commit**，不再仅依赖 CC 遵循 prompt（与 I-116「硬约束由引擎机制兜底、不托付 LLM 自觉」同源）。新增 `workspace.checkpoint_commit(worktree_path, settings, seq)`：best-effort，`git status --porcelain` 有改动才 `git add -A && git commit --no-verify`（`--no-verify` 跳过 worktree 内 pre-commit 钩子——质量门控由 `verification_command` 负责，钩子失败不应阻断引擎检查点），无改动跳过，异常仅日志绝不冒泡。`runner._do_write_back` 在事务内捕获 `(worktree_path, seq)` 快照（gated：`checkpoint_commit_enabled` + `exec_status==success` + 有 worktree + 非 PLAN 相位），`db.commit()` 后在**事务外**执行 git I/O（不持 DB 事务）。新增 `settings.routine.checkpoint_commit_enabled`（默认 True）。prompt 指令与引擎 auto-commit 并存：双保险（prompt 引导 CC 自己提交得更语义化的 message，引擎兜底确保即便 CC 不提交也有检查点）。验证：`test_checkpoint_commit_commits_changes`（有改动→提交、工作树净、HEAD+1、message 含 seq）+ `test_checkpoint_commit_noop_when_clean`（无改动→False、HEAD 不动）+ `test_checkpoint_commit_missing_path_returns_false`（路径不存在安全返回）；workspace+orchestrator 共 43 例全绿。

---

<a id="I-115"></a>

## I-115：门控超时/异常退出码语义重载 + 门控超时不可调，长复刻评分被永久压顶（2026-06-06）

- **表因**（潜伏，随复刻测试套件增长触发）：① 门控（`uv run pytest -q`）超时返回 `gate_exit_code=None`，与「未配置门控」同值；② 全局门控超时固定 120s，大型复刻的测试套件一旦超 120s，每轮门控必超时 → Judge 见门控失败 → 评分被规则 2 永久压顶 ≤60，复刻再好也无法被判高分收敛。
- **根因**：
  1. **`None` 语义重载**：`evaluator._run_gate` 超时/异常均 `return None, ...`；而 `decision.decide` 的成功判据 `latest.gate_exit_code in (None, 0)` 把 `None` 视为「门控通过/无门控」。于是「门控超时」（验证状态**未知**）被误当「门控通过」——若 Judge 给出达标分（如低阈值 routine 或 LLM 未严格执行评分上限规则），会据此误判 SUCCESS，把「未验证」当「已验证通过」。
  2. **门控超时不可 per-routine 调**：`RoutineEvaluator._gate_timeout_seconds` 由 orchestrator 初始化时从全局 `settings.routine.gate_timeout_seconds`（默认 120）一次性设定，无 per-routine 覆盖；大型测试套件无法抬高超时。
- **处理方式**：
  1. `_run_gate` 超时返回 `124`（约定超时码）、异常返回 `1`——**绝不返回 None**，使 `None` **仅**表示「未配置门控」；`decision` 的 `in (None,0)` 遂自动把超时/异常（124/1）排除出「通过」，超时不再被误判成功；
  2. `_run_gate` 增 `timeout` 形参，`evaluate` 从 `getattr(routine,"gate_timeout_seconds",None)`（即 `config.gate_timeout_seconds`）取 per-routine 覆盖、回退实例默认；orchestrator `_do_evaluate` 的 `routine_eval_view` 注入该字段。大型复刻可经 `config.gate_timeout_seconds` 抬高门控超时，避免评分被超时压顶。
- **后续防范**：
  1. **哨兵值语义不可重载**：`None`/`-1`/`0` 等若同时承载「未发生」与「发生但失败」两义，下游布尔判据必踩坑；「未运行」与「运行了但超时/异常」必须可区分（本例以非零退出码区分）；
  2. **「未知 ≠ 通过」**：任何客观门控的「超时/异常/不可达」都应作**保守失败**处理，绝不可等同「通过」——尤其当其结果参与「终止为成功」这类不可逆判定时；
  3. **资源阈值（超时/预算/上限）应 per-task 可调**：固定全局阈值对「重量级长任务」必然失配，须留 per-routine 覆盖通道。
- **同类问题影响**：所有配 `verification_command` 的 routine；尤以测试套件较重、运行时长接近/超过 120s 的复刻/迁移类长任务。审计点：凡下游以 `x in (None, 0)` / `x is None` 兼判「无」与「失败」者，均需复核哨兵语义。
- **验证**：单测 `test_run_gate_timeout_returns_124_not_none`、`test_run_gate_per_routine_timeout_overrides_instance_default`（传 timeout=1 约 1s 超时）、`test_run_gate_passes_through_exit_code`、`test_decide_success_blocked_by_gate_timeout_sentinel`（124 不判成功）；evaluator_gate + decision 共 39 例全绿。

---

<a id="I-116"></a>

## I-116：LLM-as-Judge 不遵守 acceptance_criteria 的「未达标即封顶」散文规则，评分越线污染收敛（2026-06-06）

- **表因**：忠实复刻长跑实机观测——任务 `acceptance_criteria` 明文规定「若未达到 Acceptance Criteria，评分一律减半，有效得分永远不高于 50」，但 Judge（`gpt-5-nano`）给 iter8 打 **85**，其自身 reflection 却写明「未完成 Acceptance Criteria 的端到端生产验证」——自相矛盾且越线；相邻 iter 在同等未达标下又打 45-50，评分剧烈震荡（50→50→45→85→48）。
- **根因**：**关键评分约束仅以自然语言写在 acceptance_criteria 散文里，依赖小模型自觉执行**。LLM-as-Judge 对「全局硬约束（未达标即封顶）」的遵循本就不稳定（见 arXiv:2411.15594 偏差综述），小模型尤甚。后果：① `best_score=85` 是越过封顶规则的「幻象高分」，污染 `last/best_score`；② 评分剧烈震荡破坏 `_is_no_progress`/`_is_oscillating` 的停滞/振荡判据可靠性；③ 若震荡到达成阈值，会据幻象分误判 SUCCESS。
- **处理方式**（把散文规则提升为引擎确定性机制）：
  1. Judge JSON 契约新增结构化布尔 `acceptance_met`（prompt 要求：当且仅当**全部**验收项客观达成才 true，含其中声明的端到端/部署/切换硬条件）；`_parse` 解析该字段（缺失→None）；
  2. `RoutineEvaluator` 新增 `acceptance_unmet_score_cap`（实例默认来自 `settings.routine.acceptance_unmet_score_cap`，默认 0=关闭）+ per-routine `config.acceptance_unmet_score_cap` 覆盖；
  3. `evaluate`：当 `acceptance_met is False` 且 `cap>0` 且 `score>cap` 时，**确定性把分数封顶到 cap**，并把越线的 `verdict=pass` 纠正为 `progressing`（验收未达成绝不应判 pass → 防误终止）。`acceptance_met=None`（旧模型未遵循契约）或 `cap=0` 时不封顶，向后兼容、对其它 routine 零影响。
- **后续防范**：
  1. **不可把关键约束只托付给 LLM 自觉**——凡「硬性、可判定的评分/终止约束」（未达标封顶、门控失败上限、预算红线），都应在引擎层以确定性代码兜底，prompt 仅作软引导；LLM 适合「质量打分」，不适合「规则裁决」；
  2. **让 Judge 输出结构化裁决信号**（如 `acceptance_met` 布尔）而非仅一个综合分——把「裁决」与「打分」正交分离，裁决项交确定性逻辑消费，比从单一分数反推更鲁棒；
  3. 复刻类任务的 `acceptance_criteria` 若含「未达标即减半/封顶」语义，应同时设 `config.acceptance_unmet_score_cap`（落地引擎强制），不能仅写散文。
- **同类问题影响**：所有依赖 LLM-as-Judge 评分的 routine；尤以「acceptance 含硬性末态条件（部署/切换/端到端）、主体完成但末态未达」的长任务——主体完成易诱使模型给高分，封顶机制确保「未达末态即不越线」。
- **验证**：单测 5 例（`test_acceptance_unmet_caps_score_and_corrects_pass` 封顶 85→50 且 pass→progressing / `test_acceptance_met_true_not_capped` / `test_acceptance_met_none_not_capped` 向后兼容 / `test_acceptance_cap_disabled_when_zero` / `test_acceptance_cap_per_routine_overrides_instance`）；engine 全量 912 例全绿。实机「before」：忠实 iter8 score=85 而 reflection 自述验收未达成。

---

<a id="I-117"></a>

## I-117：6 Agents 的 `invoke_claude_code` 全局默认（mcp_config/allowed_tools）从未注入 session-state——全系统默认 MCP 对 Agent 入口形同虚设（2026-06-06）

- **表因**（潜伏，在"为全系统内置默认浏览器 MCP"时浮现）：把 Playwright 浏览器 MCP 注入 `builtin_tools(claude_code).config.mcp_config` 后，Routine / Scheduler 入口经 `_load_claude_code_defaults` 直读 DB，立即生效；但 6 个 ADK Agent 经 `ActionFaculty.invoke_claude_code` 调 Claude Code 时**拿不到**该默认 MCP。
- **根因**：`agents/tools/claude_code.py` 的 `invoke_claude_code` 从 `tool_context.state.get("claude_code_config")` 读全局默认（`mcp_config` / `allowed_tools` / `permission_mode` …），但该 session-state 键**全仓从未被任何代码写入**——遂恒为空 dict，Agent 侧每次都以 `mcp_config=None`、内置 6 工具默认裸跑。即"全系统默认"对 Agent 入口形同虚设：三条 Claude Code 入口（Routine / Scheduler / Agent）中，唯独 Agent 入口未对齐单一事实源（builtin_tools）。
- **处理方式**（SSOT 收敛，最小干预）：`invoke_claude_code` 在 `tool_context.state["claude_code_config"]` 缺省时**惰性回退** `_load_claude_code_defaults()`（与 Routine/Scheduler 同源），把 cli_path/model/system_prompt/cwd/max_turns/timeout/permission_mode/`allowed_tools`/`mcp_config` 投影为默认；凭证复用其已解析结果（回退路径无原始 credentials dict）。state 已注入时维持原路径不变（向后兼容）。
- **后续防范**：
  1. **"读取点"必有"写入点"**：任何 `state.get(K)` 形态的全局配置消费，都要追问"K 由谁写入"；若无写入方则该配置链路断裂（本例 `claude_code_config` 读而不写，潜伏至今）。新增 state 驱动配置时，读写两端须成对落地或显式回退单一事实源；
  2. **多入口共享配置须收敛到单一事实源**：同一能力的多条入口（此处 3 条 Claude Code 调用路径）应统一经一个 loader 取默认，避免某条入口悄悄走"空配置裸跑"分支；
  3. **"全系统默认"声明须按入口逐一核验**：声称系统级默认时，须枚举所有消费入口分别验证，不能假定一处注入即全域生效。
- **同类问题影响**：所有经 `invoke_claude_code` 触发 Claude Code 的 ADK Agent 行为（不止浏览器 MCP——此前 model/system_prompt/allowed_tools 全局默认对 Agent 入口同样未生效，本次一并修复）。
- **验证**：单测 `test_invoke_claude_code_falls_back_to_global_defaults_when_state_empty`（空 state → 回退默认，携 playwright mcp_config 与 mcp__playwright allowed_tools，复用已解析凭证）+ `test_invoke_claude_code_prefers_session_state_when_present`（state 存在 → 不触发回退、沿用 state 配置）。相关：迁移 0062 端到端注入与 Routine `_build_config` 合并语义见 [浏览器操作 MCP 集成方案](../concepts/design/browser-automation-mcp-integration.md)。

---

<a id="I-118"></a>

## I-118：`_evaluate_one` 生产死路径 + 事件持久化集成测试覆盖错路径（单一事实源违背 + 测试保真缺口）（2026-06-07）

- **表因**：实机回归 Routine 闭环时审阅 orchestrator，发现 `_evaluate_one`（同步内联评估）已不被 `inspect_once` 调用——心跳实际走 `_evaluate_and_decide` → `_claim_for_eval` → 后台 `_do_evaluate`（Evaluate 后台化，729bfe54）。但 4 个事件持久化集成测试（`test_routine_event_persistence.py`）仍 `await orch._evaluate_one(rid)`，即测试在验证生产**从不执行**的死路径。
- **根因**：Evaluate 后台化新增 `_do_evaluate` 时，未删除旧 `_evaluate_one`、亦未迁移其测试 → 同一「评估 → 写回 → 追加 gate/eval 事件」逻辑存在两份副本（违 Single Source of Truth），且测试钉在旧副本上（测试保真缺口：两副本一旦漂移，测试无法发现真实生产路径的回归）。
- **处理方式**（最小干预，熵减）：① 测试新增 `_evaluate_latest(orch, rid)` 辅助，驱动真实路径 `_claim_for_eval` → `_do_evaluate`，替换 4 处 `_evaluate_one(rid)` 调用；② 删除 `_evaluate_one`（123 行死代码）。事件持久化 `_persist_eval_events` 本为两副本共享、行为等价，迁移零语义变更、无运行时行为改变。
- **后续防范**：① 重构出「执行下沉/后台化」的新路径时，**必须同步迁移其测试到新路径并删除旧同步副本**，避免测试钉死在死代码上、给出虚假绿；② 同一核心闭环逻辑（评估/写回/决策）严禁双副本，须单点收敛。
- **同类问题影响**：仅 Routine 评估路径；生产早已只走 `_do_evaluate`，本修复纯属代码/测试熵减，无行为变更。
- **验证**：迁移后 `test_routine_event_persistence.py` 6 例全绿（真实路径）；routine 单测 126 + orchestrator/api 集成 44 全绿，零回归。

---

<a id="I-119"></a>

## I-119：共享 `negentropy_test` 测试库跨 Conductor workspace 迁移版本污染（test-infra 脆弱性）（2026-06-07）

- **表因**：在 puebla-v3（alembic head=0062）运行集成测试，conftest `_isolate_test_database` 的 `alembic upgrade head` 报 `Can't locate revision identified by '0064'`，全部集成测试 setup 失败。
- **根因**：同一 PostgreSQL 实例被多个 Conductor workspace 共享，而 I-111 的测试库隔离仅区分「测试 vs 生产」——**测试库名固定为 `<db>_test`（`negentropy_test`），跨 workspace/分支共享同一物理库**。某更高分支的 workspace 跑测试时把 `negentropy_test` 迁到 0064，puebla-v3（本地仅到 0062）无法 upgrade（0064 在本地迁移脚本中不存在）→ setup 失败。生产 `negentropy` 同样已被迁到 0064（加列式增量迁移，故 0062 代码仍能在 0064 schema 上运行，routine 读写未受影响）。
- **处理方式**（当前缓解）：`negentropy_test` 为空（routines=0、无活动连接），`DROP DATABASE ... WITH (FORCE)` 后由 conftest 重建至本地 head 0062，集成测试恢复全绿。
- **提议根因修复**（候选后续轮次）：把测试库名做 **workspace 唯一化**（如以 repo 根路径 hash 派生 `negentropy_test_<hash>`），使多 workspace 并发测试互不污染；CI 在隔离容器内不受影响。另可在 conftest 升级前校验「DB 版本 ≤ 本地 head」，超前时给出明确重建指引而非裸 alembic 报错。
- **后续防范**：① 共享 DB 服务器上的「测试库」命名须计入并发维度（不止 test/prod 二分，还要 workspace/分支隔离），否则迁移版本互相踩踏；② 跨实例共享的 schema 版本须有「本地代码 head 与 DB version 偏差」的可观测校验。
- **同类问题影响**：所有在共享 postgres 上并发跑集成测试的 workspace；环境性问题，非产品代码缺陷。
- **验证**：drop+重建后集成测试全绿（见 I-118 验证：6+126+44 全绿）。

---

<a id="I-120"></a>

## I-120：引擎 venv/uv 激活变量泄漏进 worktree 子进程（gate + CC），物理隔离未覆盖 Python 环境（2026-06-07）

- **表因**：忠实复刻 routine 的 IMPLEMENT 门控 `uv run pytest -q` 输出首行恒为 `warning: VIRTUAL_ENV=.../negentropy/apps/negentropy/.venv does not match the project environment path \`.venv\` and will be ignored`。
- **根因**：worktree 隔离此前只覆盖文件系统（cwd / `--add-dir` / `Edit` deny），但任务子进程**整体继承引擎 `os.environ`**。引擎自身经 `uv run` 启动，注入 `VIRTUAL_ENV`（指向 `negentropy/.venv`）与 `UV_RUN_RECURSION_DEPTH`；二者越界泄漏给在**另一项目** worktree（自有 `.venv`）内运行的 gate 与 CC 子进程——`service._build_subprocess_env` 直接 `os.environ.copy()` 未剥离；`evaluator._run_gate` 的 `create_subprocess_shell` 干脆不传 `env=`。
- **影响**：本任务 gate 是 `uv run pytest`，uv 检测错配后忽略（自愈，仅警告）；但**非 uv 门控（裸 `pytest`/`python`）会落到引擎 venv 找错包 → 假失败污染评分**；`UV_RUN_RECURSION_DEPTH` 把任务独立 `uv run` 误计为嵌套递归、蚕食任务自身的嵌套预算。
- **处理方式**（单一事实源）：新增 `engine/utils/subprocess_env.py::inherited_env_without_engine_venv()`，剥离 `{VIRTUAL_ENV, VIRTUAL_ENV_PROMPT, UV_RUN_RECURSION_DEPTH}`；`_build_subprocess_env`（CC 子进程）与 `_run_gate`（gate 子进程）统一复用，使物理隔离从文件系统延伸到 Python 运行环境。
- **后续防范**：① worktree / 隔离子进程不应整体继承父进程 env；跨项目子进程须净化继承环境中的「venv / 工具激活」变量；② strip 逻辑单点收敛，避免双副本漂移。
- **同类问题影响**：所有 worktree routine 的 gate 与 CC 子进程；尤以非 uv 门控者评分会被假失败污染。
- **验证**：单测 `test_inherited_env_strips_engine_venv_vars` + `test_run_gate_subprocess_does_not_inherit_engine_virtualenv`（端到端 gate 子进程 `$VIRTUAL_ENV` 为空）；evaluator_gate 17 例 + routine 单测 130 + claude_code 164 + 集成 50 全绿。

---

<a id="I-121"></a>

## I-121：弱 Judge 误判 acceptance_met=true 触发过早不可逆 SUCCESS+PR（复刻仅骨架即「成功」）（2026-06-07）

- **表因**：忠实复刻 routine 实机跑完整闭环 `PLAN→IMPLEMENT→FINALIZE→succeeded`，建出真实 PR（`data-la-maps#4`），best_score=92。但检视产物：核心业务逻辑（geocoding 11 阶段管线 + 6 模式矩阵 + IP 双源融合——Go 服务存在的根本理由）**未实现**——`domain/geocodes/service.py` 仅 45 行桩，自述「Phase 2：简化实现，仅支持按 postal_code 直接查 PlacesRepo；Phase 4：完整 11 阶段 Pipeline + 6 模式矩阵」。即「成功」过早，复刻实为骨架。
- **根因**：不可逆 SUCCESS（→FINALIZE→PR→succeeded）取决于**单次弱 Judge（`gpt-5-nano`）对 `acceptance_met` 的裁决**。I-116 的 cap 仅守护 `acceptance_met=False` 方向（未达标封顶），对**误判 `acceptance_met=true`**（假阳性）无任何防护。弱模型见「~21 端点 + 75 测试通过 + 架构清晰」即判 `acceptance_met=true`/92，未核验行为级 Go 对齐（其自身 reflection 反而承认「下一步聚焦 Phase 3 Write API 与规则引擎基线」——自相矛盾）。
- **处理方式**（本轮，引擎层根因杠杆）：新增 per-routine `config.evaluator_model` 覆盖，经 `evaluate → _judge → resolve_model_config` 的 `explicit_model` 注入——高风险复刻类 acceptance 裁决可指定更强 Judge 模型，缓解弱模型假阳性；opt-in，未设时回退实例默认，其它 routine 零影响。配套任务定义将 acceptance 强化为「行为级对齐（管线/融合 faithfully 实现，非简化桩）」并设强 Judge 模型。
- **后续防范**：① 触发**不可逆动作**（建 PR / 终止成功）的判定不应系于单次弱模型意见——高风险裁决须用足够强模型或多信号佐证；② LLM-as-Judge 的**假阳性与假阴性都要防**（I-116 防假阴性「达标却被压分」，本条防假阳性「未达标却判成功」）；③ acceptance 须可被 Judge **行为级**核验，避免「结构齐备即判达标」。
- **候选后续加固**：当 `acceptance_met=true` 且分 ≥ 阈值（即将触发不可逆成功）时，以更强模型做一次对抗式确认门（confirm-before-commit），未确认则降级继续迭代。
- **同类问题影响**：所有以弱模型 Judge 裁决 acceptance 的高风险 routine；尤以「结构易搭、业务逻辑深」的复刻/迁移类。
- **验证**：单测 `test_evaluator_model_override_flows_to_judge`（per-routine 模型覆盖流经 `_judge`）+ `test_evaluator_model_falls_back_to_instance_default`（未设回退实例默认）；evaluator_gate 17 例全绿。实机 before：seq3 judge raw `acceptance_met:true, score:92` 而 `geocodes/service.py` 为 45 行简化桩。
- **修复补正（端到端正确性）**：I-121 的 per-routine `evaluator_model` 经 `explicit_model` 注入，而 `resolve_model_config_async` 原对 `explicit_model` **短路返回 `(name, {})`**——丢失 `model_configs`/`vendor_configs` 的 `api_key`/`api_base` 代理凭证，致 Judge 的 litellm 调用必因缺凭证失败（单测因 mock 了 resolver 未暴露）。改为优先 `resolve_llm_config_by_model_name(explicit_model)` 解析以携带凭证 kwargs，DB 未命中再回退 `(name, {})`。实机验证 `anthropic/claude-sonnet-4-6` → kwargs 含 api_base/api_key/temperature/thinking；新增单测 `test_explicit_model_resolves_credentials_via_by_name`。

---

<a id="I-122"></a>

## I-122：`--skip-build` 重启时 start-production.mjs `linkRuntimeAsset` 非幂等 → UI 启动失败连锁中止全部服务（2026-06-07）

- **表因**：以 `cli.sh restart --no-pull --skip-build` 做后端 only 快速重启时，UI 启动报 `Error: src and dest cannot be the same .../.next/standalone/apps/negentropy-ui/.next/static`（ERR_FS_CP_EINVAL）；cli.sh 见「ui 启动失败」遂**中止并停掉已起的 backend/perceives**，全栈宕。
- **根因**：`start-production.mjs::linkRuntimeAsset` 先 `symlinkSync(relativeSource, targetPath)`，target 已存在（monorepo 下 Next standalone 自带 `.next/static` 软链，或上次启动已链接）则抛 EEXIST 落入 `catch` 的 `cpSync(source, target)`；而 target 软链回指 source → src/dest 同 inode → `ERR_FS_CP_EINVAL`。即该函数对「重复启动（--skip-build 不重建前端）」非幂等。次生：cli.sh 对单服务启动失败采取「中止 + 停全部」策略，放大为全栈宕。
- **处理方式**：`linkRuntimeAsset` 增幂等保护——`existsSync(targetPath)` 即 return（Next 自带软链 / 上次已链接则跳过），不再走 symlink→cpSync 冲突路径。使 `--skip-build` 快速重启可用（后端 only 改动免全量前端构建）。
- **后续防范**：① 启动期「链接/复制运行时资产」须幂等（重复启动不报错）；② cli.sh 单服务启动失败的「中止全部」策略放大故障半径，可考虑保留已健康服务或更精确的回滚边界。
- **同类问题影响**：所有 `--skip-build` 重启；阻断后端 only 快速迭代（被迫每次全量前端构建）。
- **验证**：修复后 `restart --no-pull --skip-build` UI 正常启动、四服务健康（见下次重启）。

---

<a id="I-123"></a>

## I-123：交互工具未入白名单致 Plan Review 反馈无法送达 CC，评审闭环 DOA（2026-06-07）

- **表因**（用户实机指认 routine `5ae4af6e` Iteration#1）：CC Turn 9 经 `AskUserQuestion` 提交 Plan、NegentropyEngine 产出 Plan Review，但**该 Review 从未送达 CC**；Turn 10 报错，Turn 12 跳过评审问询自行 `ExitPlanMode`，Turn 18 单方面交付 Plan。预期闭环「CC 提交 Plan → Engine 评审 → 反馈 CC → CC 完善/通过」名存实亡。
- **根因**（事件级实证）：iteration 事件 seq218 `tool_use AskUserQuestion` → seq219 `plan_review`(Engine 算出 refine/38) → **seq220 送达 CC 的 tool_result = `{"output":"Answer questions?","is_error":true}`**（非评审反馈）；seq223/225 `ExitPlanMode` → `{"output":"Exit plan mode?","is_error":true}`。即 CLI 因 `--allowed-tools` 白名单**不含 AskUserQuestion/ExitPlanMode** 而直接拒绝二者（返回许可提示串 + `is_error=true`），Engine 经 stdin 写回的应答根本无法被消费。`_build_config` 启用 `interactive=True`（`auto_answer_questions` 默认开）却从未把这两个交互应答工具并入 `allowed_tools`——per-routine `config.allowed_tools`（模板仅 8 工具）与 `_ROUTINE_DEFAULT_TOOLS` 均不含之。v4 routine 实测同样复现（seq485→487）。
- **处理方式**（最小干预）：`_build_config` 在 `auto_answer_questions` 开启时，强制把 `AskUserQuestion` + `ExitPlanMode` 并入 `config.allowed_tools`（幂等，去重），使 CLI 放行二者、Engine 经 stdin 的 Plan Review/auto-answer 得以送达 CC，评审反馈链路恢复（CC 可据反馈完善或通过）。新增模块常量 `_INTERACTIVE_AUTO_ANSWER_TOOLS`。
- **后续防范**：① 任何「依赖工具被 CLI 放行才能运作」的机制（auto-answer/plan-review），其所需工具必须由引擎强制进白名单，不能假定用户 config 含之；② 交互工具的 tool_result `is_error=true` + 许可提示串（"Answer questions?"/"Exit plan mode?"）是「工具被白名单拒绝」的指纹，排障可据此快速定位；③ 评审反馈这类「写回 stdin 必达」语义，应有送达确认/失败可观测，而非静默被拒。
- **同类问题影响**：所有启用 auto_answer/plan-review 且 `allowed_tools` 未含交互工具的 routine（含全部沿用模板 8 工具者）——即此前**所有** worktree routine 的 Plan Review 反馈均未真正送达 CC，评审形同虚设。
- **验证**：集成测试 `test_build_config_forces_interactive_tools_when_auto_answer` + `test_build_config_per_routine_tools_override`（覆盖工具+强制并入交互工具）；_build_config 7 例、routine 单测 131 全绿。

### I-123 深层根因（受控实验定性，2026-06-07）
- **allowed_tools 白名单仅是必要前提，非完整修复**：把 AskUserQuestion/ExitPlanMode 并入 allowed_tools 后实机复跑（探针 routine `cf3022c9`），CC 收到的 AskUserQuestion tool_result **仍为 `{"output":"Answer questions?","is_error":true}`**。即白名单放行后问题依旧。
- **受控实验（ground truth）**：直接 `printf '<stream-json user msg>' | claude -p --input-format stream-json --output-format stream-json --permission-mode default --model claude-haiku-4-5`，强制模型调用 AskUserQuestion，观察到 CLI **立即**自emit `user` tool_result `is_error=true out="Answer questions?"`，**根本不读 stdin、不发 control_request**。结论：**claude 2.1.150 headless(`-p`) 下 AskUserQuestion 被 CLI 即时自动报错解析，无法经 stdin tool_result 应答**——引擎「检测 tool_use → 写 stdin tool_result 应答」的交互式 auto-answer 机制对 AskUserQuestion 自始无效（CC 只是吞掉错误继续、自行 ExitPlanMode 单方面交付）。Plan Review 反馈物理无法经此通道送达 CC。
- **可行性勘察**：① `--permission-prompt-tool` 在 homebrew 2.1.150 与 conductor 2.1.156 的 `--help` 均**未暴露**（不可经 CLI flag 启用）；② `claude_code_sdk` / `claude_agent_sdk` **均未安装**（引擎 `_invoke_sdk` 为死路径）。故「同轮答复」两条路径（SDK canUseTool / --permission-prompt-tool stdio）均非现成可用，需较大改造且 canUseTool 能否真正「答复」（而非仅许可）AskUserQuestion 尚待证实。
- **两条修复路线**（待定）：
  1. **跨迭代评审闭环**（headless 鲁棒、可立即落地）：PLAN prompt 不再让 CC 用 AskUserQuestion，改为直接产出方案；引擎迭代后评审，未通过则留在 PLAN 相位 + 反馈注入下一轮（CC 据此完善），通过才推进 IMPLEMENT。实现用户「提交→评审→反馈→完善/通过」意图，只是改为相邻迭代之间。
  2. **同轮答复**（保留单轮内闭环，改动大、可行性待证）：安装 `claude_code_sdk` 并改走 SDK `query()` + `can_use_tool` 回调（或确证 conductor 隐藏 flag 的 stdio 控制协议），由引擎在回调内返回 AskUserQuestion 答复。
- **当前状态**：allowed_tools 前提修复已提交（`2eea8249`）；完整修复路线待与用户确认后实施（用户已倾向路线 2，但其依赖项非现成、需评估投入与可行性）。

### I-123 同轮闭环可行性已证实（hooks 路径，2026-06-07）
- **SDK can_use_tool 路线否决**：`claude_code_sdk` 0.0.25 与 claude 2.1.150 不兼容（`rate_limit_event` 解析崩溃）；`claude-agent-sdk` 0.2.93 兼容，但 `can_use_tool` 仅许可（`PermissionResultAllow` 字段 `behavior/updated_input/updated_permissions`，**无返回答案字段**），无法「答复」AskUserQuestion。
- **hooks 路线证实可行（受控实验）**：PreToolUse hook 拦截 AskUserQuestion，返回 `{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny","permissionDecisionReason":<评审反馈>}}` → CC **同轮收到反馈并据此修订**。SDK 内置 hooks 与 **CLI `--settings` hooks（引擎实际路径，homebrew claude 2.1.150）双双验证通过**（`CLI_HOOK_DELIVERED_FEEDBACK_SAME_TURN=True`，CC 下一 turn 输出「我会补充错误处理…增加单元测试…」）。
- **落地设计（CLI hooks，已实现）**：
  1. `plan_review_hook.py`：PreToolUse hook 入口。从 stdin 读 hook 载荷（AskUserQuestion 的 tool_input 含 CC 提交的完整方案），从命令行参数指向的 per-iteration ctx 文件读 routine 上下文（goal/acceptance/reflections/model/timeout），调 `PlanReviewer.review()`，输出 deny+reason：refine→反馈+要求据此修订重提；approve→告知通过、退出 Plan 模式。
  2. orchestrator `_build_config`：phase=plan 且 plan_review_enabled 时，写 ctx 文件并把 PreToolUse hook 合并进 `config.settings`（与只读 deny 共存），命令 = `<engine_python> plan_review_hook.py <ctx_path>`。
  3. prompt_builder PLAN 相位：指示 CC 把**完整方案写入 AskUserQuestion 的 question** 提交审阅（使 hook 能读到方案全文）。
  4. 保留 I-123 的 allowed_tools 前提（AskUserQuestion/ExitPlanMode 须放行）。

### I-123 实机端到端复验：三处真因逐一修复后 ✅ 完全修复（2026-06-07）
首次接入钩子后实机仍复发（CC 仍收 "Answer questions?"），逐层定位并修复三处叠加真因：
1. **stdout 污染**：钩子 stdout 混入引擎 structlog 噪声（`disposer_registered` 等）→ Claude Code 按纯 JSON 解析失败 → 放弃钩子 → CC 落回 CLI 自动报错。修复：`_emit` 经**保存的原始 stdout fd** 写最终 JSON + 进程级 `fd1→fd2` + `sys.stdout→stderr` + `configure_logging(sinks=file)` 四重纯净化。
2. **`-m` 预导入父包**：`python -m negentropy.engine.routine.plan_review_hook` 会让 runpy 先 import 父包 `__init__` 链（在钩子重定向代码执行前触发 lifecycle 日志写 stdout）。修复：改 **脚本路径**执行（`python <hook.py> <ctx>`，不预导入父包），钩子自举把 `src/` 加入 `sys.path`。
3. **钩子超时**：钩子实际耗时（引擎冷启动 + PlanReviewer LLM ≈ 15-20s）超 Claude Code PreToolUse 默认超时（~10s）→ 被放弃。修复：settings hook 项加 `"timeout" = plan_review_timeout_seconds + 30`。
- **实机证据（probe `374b5f36`）**：seq11 CC 调 AskUserQuestion 提交方案 → seq12 tool_result = **「✅ NegentropyEngine 已通过本方案审阅（评分 85/100）。审阅意见：…」**（评审同轮送达）→ seq13 CC「审阅已通过…直接进入实施」→ seq14 ExitPlanMode → seq17 进入实施。`"Answer questions?"` 自动错误消失，闭环按预期工作。
- **残留小问题（低优先）**：ExitPlanMode 同样被 headless CLI 自动报错（seq16 `"Exit plan mode?" is_error=true`），但此处无害——CC 正确理解为「已批准、继续」并进入实施。可后续让同一钩子对 ExitPlanMode 也 allow/无害化，进一步消噪。
- **回归**：plan_review_hook 单测 5 + _build_config 集成 7 + routine 单测全绿；钩子从任意 cwd 输出纯净单行 JSON、exit 0。

---

<a id="I-125"></a>

## I-125：`plan_review_model` 无 per-routine 覆盖——重型复刻方案审阅仍由弱模型把关（2026-06-07）

- **表因**：`orchestrator._write_plan_review_ctx` 只读全局 `settings.routine.plan_review_model`（默认 None → 解析到弱模型 gpt-5-nano）；重型复刻类 routine 的**方案审阅**无法指定强模型。
- **根因**：与 I-121 同源缺口的对偶——评估侧 Judge 已在 I-121 拿到 per-routine `config.evaluator_model` 覆盖（orchestrator `_do_evaluate`），但**方案审阅侧 Plan Reviewer 漏配**对应的 per-routine 覆盖。审阅意见质量直接决定 CC 修订方向，弱模型审阅不可靠（同 I-116/121 的「弱模型裁决/审阅不可信」），在 Plan 闸门处仍开放。
- **处理方式**（镜像 I-121 范式，最小干预）：`_write_plan_review_ctx` 的 `model` 改为 `(routine.config or {}).get("plan_review_model") or settings.routine.plan_review_model`。hook 从 ctx 读 model 无需改。
- **后续防范**：成对能力（评估 Judge / 方案 Reviewer）的「强模型覆盖」配置须对称落地——新增一侧覆盖时同步审计另一侧是否同源缺失。
- **同类问题影响**：所有启用 Plan Review 的 routine；尤以重型复刻/迁移类需强模型审阅者。
- **验证**：单测 `test_write_plan_review_ctx_per_routine_model_override`（config 覆盖）+ `test_write_plan_review_ctx_falls_back_to_global`（回退全局）。

---

<a id="I-126"></a>

## I-126：ExitPlanMode 残留 headless 自动报错噪声——同钩子返回「已批准」消噪（2026-06-07）

- **表因**：I-123 修复 AskUserQuestion 后，ExitPlanMode 仍走 service.py 的 stdin auto-answer（headless 下同样无效）→ 实测 probe4 seq16 `{"output":"Exit plan mode?","is_error":true}`。无害（CC 理解为已批准继续）但属同根残留噪声、污染审计。
- **根因**：headless `claude -p` 下 ExitPlanMode 与 AskUserQuestion 同类——CLI 自动报错、不读 stdin tool_result。受控实验另证 PreToolUse `permissionDecision=allow` **不能**消除（ExitPlanMode 的退出确认非 permission allow 可满足）。
- **处理方式**：ExitPlanMode 同走 `plan_review_hook.py`（按 tool_name 分支），返回 `deny + permissionDecisionReason=「✅ 已批准退出 Plan 模式，进入实施…无需再调用」`。受控实验证实该 reason 同轮回灌 CC（替代 opaque "Exit plan mode?"），CC 据此继续实施。orchestrator settings 追加 ExitPlanMode matcher（瞬时分支、timeout=15）；service.py 在 `plan_review_via_hook` 时跳过失效的 ExitPlanMode stdin auto-answer。
- **后续防范**：headless 交互工具（AskUserQuestion/ExitPlanMode）的「应答」一律经 PreToolUse 钩子 deny+reason 投递，不依赖 stdin auto-answer（其对这两个工具自始无效）。
- **同类问题影响**：所有 PLAN 相位经钩子评审的 worktree routine。
- **验证**：单测 `test_exit_plan_approved_reason_content` + `test_main_exit_plan_emits_approval` + `test_main_unrelated_tool_no_emit`；钩子对 ExitPlanMode 输出批准 JSON。routine 单测 141 + build_config 7 + claude_code 163 全绿。**实机复验通过**（探针 `e49bf962`）：monitor 报 `✅(3) ExitPlanMode=APPROVED(no is_error noise): "✅ NegentropyEngine 已批准退出 Plan 模式…"`，opaque "Exit plan mode?" 消失。

---

<a id="I-127"></a>

## I-127：强模型 JSON 围栏致 Judge/PlanReviewer/记忆提取解析全线失败（2026-06-07）

- **表因**：I-125 接入强模型 `anthropic/claude-sonnet-4-6` 作 Plan Reviewer 后，实机首跑钩子返回「（NegentropyEngine 评审暂不可用）」fail-open——`plan_review_judge_failed: Expecting value: line 1 column 1 (char 0)` 重试 3 次耗尽。
- **根因**：`claude-sonnet-4-6`（经代理）即便指定 `response_format={"type":"json_object"}`，仍把 JSON 包在 markdown 代码围栏里——实测恒返回 ` ```json\n{...}\n``` `。而 `evaluator._parse` / `plan_reviewer._parse` / `memory_extractor._parse_response` 均直接 `json.loads(content)`，见前导反引号即抛。弱模型（gpt-5-nano）返回裸 JSON 故历史未暴露——但凡切到会围栏的强模型（即 I-121/125 的目标场景），评审/评分/记忆提取**全线静默退化**。受控实验 2× 复现，且证实「无论加不加 `response_format`」sonnet 都围栏。
- **处理方式**（单点收敛）：新增 `engine/utils/json_extract.py::loads_lenient`——先剥 ```fence```（正则 `_FENCE_RE`）再 `json.loads`；仍失败则兜底截取首个平衡 `{...}`/`[...]` 子串；彻底失败返回 default。三处解析器（evaluator/plan_reviewer/memory_extractor）统一复用。
- **后续防范**：① 消费 LLM「JSON 输出」一律经容错解析，不可假定模型严格裸 JSON（即便声明 `response_format`，部分模型/代理仍围栏）；② 新增任何 LLM-JSON 消费点必须走 `loads_lenient`；③ 切换模型档位（弱→强）须回归所有结构化输出解析路径。
- **同类问题影响**：所有以 LLM 结构化 JSON 输出驱动的 Routine 子系统（Judge 评分 / Plan 审阅 / 记忆提取）；尤在启用强模型覆盖（I-121 evaluator_model / I-125 plan_review_model）时必触发。
- **验证**：单测 `test_json_extract.py` 8 例（围栏/裸/散文夹带/数组/垃圾兜底）；端到端 `PlanReviewer(explicit_model="anthropic/claude-sonnet-4-6").review(...)` → `ok=True verdict=approve score=92`（修复前 3 重试全败）。routine 单测 149 + build_config/evaluate 集成 14 全绿。

---

<a id="I-128"></a>

## I-128：巡检 Routine 被 `_is_no_progress` 假阳性误杀为 failed：点态停滞判定对 Judge 聚合分天然振荡零容忍（2026-06-29）

- **表因**：PDF Fidelity Patrol 巡检 Routine `35ff2e9f-9a25-4706-be38-96fa32c35628`（PDF→Markdown 效果值守与自主拟合优化）运行**仅 6 轮、花费 $28 / $1500 预算**即 `status=failed, termination_reason=no_progress`。用户预期：这类「尽力优化型」Routine 本不该 hard-fail，只应在运行时长与优化程度上有差异。实测迭代评分轨迹 `72→84→62→72→42→72`（`best_score=84` 为 seq 2 早期尖峰），各轮 reflection 均显示实质推进（图廊去重 14→1、双栏排序修复、伪 SQL 围栏消除）。
- **根因**：`engine/routine/decision.py::_is_no_progress` 用**点态、零容差**的 `all(score <= 窗口前最优)` 判定停滞。Judge 聚合分对「修一处 perceives 缺陷、回归压低另一处」的拟合任务天然 **±20 振荡**；`patience=3` 时窗口前最优取 `max([72,84,62])=84`（一次早期运气尖峰立起 watermark），窗口 `[72,42,72]` 全 ≤84 → 误判停滞 → `decide()` 判 `terminate/no_progress` → `_terminate` 映射 `failed`。`accept_verdict_pass=True` 旁路兜不住：该旁路仅当 `verdict=="pass"`（"仅剩 unfixable 即 done"）触发，本文档仍有可修复缺陷，Judge 正确判 `progressing/stalled` 而非 `pass`——旁路为「收敛但分低」场景设计，不覆盖「仍在修复中但分震荡」场景。`_is_oscillating` 不接力误杀（其 verdict 过滤 `stalled`、仅认 `progressing/regressed`，巡检翻转是 `progressing↔stalled`，过滤后 `len<3` 永不满足；已用真实模块复现 `oscillating=False`）。
- **二阶影响**：误杀后 `pdf_fidelity_patrol._finalize_terminal_patrols` → `patrol_memory.persist_terminal_outcome` 因 `best_score=84<qualified_threshold=95` 且契约非 done，把文档标 `unfixable` 永久进 `skip_ids` 不再巡检——**一次假阳性永久污染文档**。主修复消除上游假阳性后，该映射对「真正耗尽预算」场景语义正确，故本次不动下游（最小干预）。
- **处理方式**（最小干预、向后兼容）：为 `_is_no_progress` 与 `decide()` 引入 per-call 关键字参数 `no_progress_score_tolerance: int = 0`（容差带）；比较改为 `all(score <= best - tolerance)`，窗口内任一评分落在 `[best-tolerance, +∞)` 即视为「接近最优·有进展」不判停滞。`tolerance=0` 逐字节退化原行为（向后兼容）。`orchestrator.py` decide 调用点镜像 `accept_verdict_pass` 从 `config.no_progress_score_tolerance` 透传（`max(0,int(...))` 防负值）；`patrol_prompt.build_routine_config` 注入 `no_progress_score_tolerance: 20`（典型振荡幅度）。`_RoutineLike` Protocol、`_is_oscillating`、`persist_terminal_outcome`、`_terminate`、ORM、迁移均不动。
- **后续防范**：① 任何以 LLM-as-Judge 聚合分驱动的停滞/振荡判定，须考虑该分天然波动性，点态阈值判定对振荡型收敛任务须配容差带或趋势判定，不可零容差；② 「尽力优化型」Routine（巡检）的非成功终态（no_progress/oscillation/budget）映射为 hard `failed` 是更上游的语义债——理想应有 `converged`（尽力收敛）独立终态，由 `persist_terminal_outcome` 按 best_score 判 done/unfixable，列为后续演进（需谨慎处理 `_propagate_patrol_outcomes` 的 Scheduler 状态映射，不得回归 `be3b257a`「失败不再误标成功」）；③ **更深层根因（评分口径）**：决策用分是 Evaluator Judge 基于「本轮 summary」独立重打的分，每轮无历史、无客观锚点（巡检 `verification_command=None`），与 CC 自评的累计视觉一致度 `contract.score`（口径正确、应单调趋近 100）口径错配——这是评分大幅波动甚至走低的结构性根因，治本方向是让累计 contract.score 进入决策位，需独立评估其可信度（亦 LLM 自评），列为后续演进。
- **同类问题影响**：所有 `accept_verdict_pass=True` 类「完成判据无法被单一分数阈值捕获」的长尾 Routine；与 I-116（评分越线封顶）、I-121（弱 Judge 误判 acceptance）正交但同属 LLM-as-Judge 评分链路稳定性议题。
- **验证**：`test_routine_decision.py` 新增 5 例（核心回归编码真实轨迹 `72→84→62→72→42→72` 断言 `continue`、向后兼容锁 tolerance=0 仍 `no_progress`、平线远低于最优仍停滞、边界精度 `best-tolerance` 闭区间、in-window-climb 守护）+ `test_pdf_fidelity_patrol_handler.py` 补 config 断言；engine 全套单测 **1043 passed**、ruff All checks passed。真实数据回放：`decide(...,no_progress_score_tolerance=20)` 由 `terminate/no_progress` 反转为 `continue`。

---

<a id="I-129"></a>

## I-129：强模型 Plan Review 在大型方案上超时（plan_review_timeout=60 过小 + 钩子重试预算错配）（2026-06-07）

- **表因**：复刻长跑 `b378039d` seq1（重型任务，CC 探索 19 turns/666 事件后提交大型方案）的 Plan Review 失败——CC 收到 `"Answer questions?"`（I-123 老症状复现），评审反馈未送达。但评估侧 sonnet Judge 同轮**成功**（score=18/stalled/acceptance_met=false，反思详实）。
- **根因**（钩子日志实证 `litellm.Timeout ... Timeout passed=60.0, time taken=60.002`）：① `plan_review_timeout_seconds=60`（为弱模型 nano 调的默认）对强模型 sonnet 审阅**大型方案**过小，单次 LLM 调用即超 60s；② 钩子内 PlanReviewer `max_retries=3`，最坏 3×60=180s，而 orchestrator 给钩子的 `hook_timeout=plan_review_timeout+30=90s` **覆盖不了重试总耗时** → Claude Code PreToolUse 超时杀钩子 → CC 落回 `"Answer questions?"`。两处叠加：超时过小 + 重试预算错配。
- **处理方式**：① `plan_review_timeout_seconds` 默认 60→**120**（强模型大方案足够，实测大方案审阅 24.8s）；② 新增 per-routine `config.plan_review_timeout_seconds` 覆盖（写入 ctx）；③ 钩子内 PlanReviewer **`max_retries=1`**——钩子受 PreToolUse 硬超时约束，真正「重试」是 CC 据 refine 反馈重新提交（外层闭环），钩子内多次重试只会撑爆超时预算；④ `hook_timeout = review_timeout + 45`（单次尝试 + 冷启动余量，不再 ×retries）。
- **后续防范**：① 为弱模型调的超时/重试默认，切强模型时必须复核（强模型更慢、输出更长）；② 受外层硬超时约束的子调用（钩子/gate）其内部重试次数 × 单次超时必须 ≤ 外层预算，否则永远在耗尽重试前被杀；③ 「重试边界」应设在正确的层级——评审的重试是 CC 重新提交，而非钩子内空转。
- **同类问题影响**：所有用强模型 plan_review 且方案较大的 routine（即 I-125 的目标重型复刻场景）。eval Judge 因用独立的 `evaluate_judge_timeout_seconds`（更大）未受影响。
- **验证**：端到端 sonnet 审阅大型方案 `elapsed=24.8s ok=True`（修复前 60s 超时 ×3 全败）；hook 单测 10 + build_config 集成 7 全绿。当前长跑已进 IMPLEMENT（评审失败非致命、引擎照常推进，I-225/相位机驱动），修复对后续 PLAN 迭代与新 routine 生效。

---

<a id="I-130"></a>

## I-130：`plan_review_hook` 模块级全局副作用（stdout 重定向 + 日志改道）经 import 泄漏，污染全套单测（CI backend-unit 3 例红）（2026-06-07）

- **表因**：CI `backend-quality / Backend Unit Tests` 报 3 例失败，全在 `tests/unit_tests/agents/test_skills_injector.py`（`test_resolve_skills_logs_permission_filter_at_warning` 等），断言一律 `AssertionError: assert 'skills_injector_permission_filtered' in ''`——即 `capsys` 捕获的 stdout/stderr 为空。本地复现：3 例单独运行**全绿**，与 `test_routine_plan_review_hook.py` **同批收集即全红**。
- **根因**（二阶涟漪，I-123 引入的 `plan_review_hook.py` 的副作用）：该钩子为「脚本路径执行」设计，在**模块顶层**（import 即执行）做了三件进程级全局副作用：① `os.dup2(2, 1)` 把进程 stdout(fd1) 重定向到 stderr；② `sys.stdout = sys.stderr`；③ `configure_logging(level="WARNING", sinks="file")` 把全局 structlog 改道到 `/tmp/negentropy-plan-review-hook.log`。而 `test_routine_plan_review_hook.py:9` 以 `from ... import plan_review_hook` **顶层 import**——pytest **收集阶段**即触发上述副作用，全局 structlog 自此只写文件。`skills_injector` 经 `negentropy.logging.get_logger().warning(...)` 打的日志遂全部进文件、`capsys`（stdout/stderr）一无所获 → 断言空串失败。clean session 下 structlog 未被 `configure_logging` 接管、停在内置默认（`PrintLogger` 调用时惰性解析 `sys.stdout` = capsys 缓冲），故单独跑全绿；upstream 无此钩子故历史全绿——确系本分支回归。次生：`orchestrator._plan_review_hook_command` 仅为取 `__file__` 而 `from . import plan_review_hook`，同样会在**引擎进程内**触发该副作用（潜伏生产隐患——长驻引擎 stdout 被永久重定向）。
- **处理方式**（最小干预，根因杠杆）：把模块顶层的 ①②③ 副作用收敛进 `_bootstrap_stdout_purity()` 函数，仅在 `if __name__ == "__main__":` 入口（即生产以**脚本路径** `python <hook_path> <ctx>` 执行时，`orchestrator.py` 实证）调用；import 时**绝不执行**。`_emit` 改用 `_REAL_STDOUT_FD`（默认 `None`）兜底到 fd 1。脚本执行路径行为零变化（bootstrap 顺序不变：先 fd/对象级重定向，再 import `configure_logging`，赶在引擎 import 噪声前生效）；in-process import（单测收集 / orchestrator 取 `__file__`）不再有副作用。
- **后续防范**：① 任何「脚本入口专用」的进程级全局副作用（fd 重定向、`sys.stdout` 替换、全局日志重配、信号处理器等）**必须**置于 `if __name__ == "__main__":` 或显式 bootstrap 函数内，**严禁**写在模块顶层——否则任何 import（含 pytest 收集、仅取 `__file__`）都会泄漏到宿主进程；② 依赖 `capsys` 捕获 structlog 的单测本身脆弱（隐含「全局 structlog 未被接管」前提），后续可迁移到 `structlog.testing.capture_logs()` 彻底解耦全局配置，但本轮按最小干预先断源头。
- **同类问题影响**：任何在进程内 import `plan_review_hook` 的路径（pytest 收集、orchestrator）此前都被静默重定向 stdout + 改道日志；修复后一并消除。排查同类：`rg -n "^(os\.dup2|sys\.stdout =|configure_logging\()" src` 审计模块顶层全局副作用。
- **验证**：复现批（hook 测 + skills_injector 3 例）修复前 3 红 → 修复后 **8 全绿**；`agents/` + `engine/` 全量单测同批收集 **1066 passed**；脚本路径 smoke（`echo '{"tool_name":"ExitPlanMode"}' | python plan_review_hook.py`）输出**纯 JSON**（`permissionDecision=deny`，无日志噪声），证 bootstrap 在 `__main__` 仍正确生效；`ruff check`/`format` 全过。

---

<a id="I-131"></a>

## I-131：Plan Review 8000 字符静默截断致大型方案 refine 闭环结构性死循环（Plan 提交未漏斗到 AskUserQuestion）（2026-06-07）

- **表因**：重型复刻 routine（`0b9cec1f`，Go→Python 一比一迁移）的单 Iteration（`ee448c74`）在 PLAN 段陷入 **14+ 轮 refine 死循环**（ExitPlanMode ×13、AskUserQuestion ×3、累计 1453 事件仍未进 IMPLEMENT）；CC 在 Turn 50 留言「审阅引擎持续无法读取完整方案文件（Phase 7-9 在文件中存在但被截断）。让我通过 AskUserQuestion 直接提交方案全文。」后继续空耗。
- **根因**（live DB + 代码逐行实证）：`plan_reviewer.py` `_PLAN_MAX_CHARS = 8000` 在拼装 judge prompt 前把方案**静默截断到 8000 字符且不附标记**。CC 提交的方案 10K~16K 字符（Phase 0-9），judge 只看到前 ~8000 字符（切在 Phase 3~6），于是**审阅反馈本身反复写**「方案被截断 / Phase 7-9 完全缺失」（seq 548/1023/1111/1320/1347/1368…）。CC 不断补内容重提，但截断点恒定在 8000 → **循环结构性无法收敛**。CC 误判为「ExitPlanMode/文件读取截断」，转用 AskUserQuestion 仍走同一 8000 链路；且 **unified PLAN prompt 未要求 `options`** → AskUserQuestion 报 `InputValidationError: questions[0].options is missing`（seq 1115/1372）二次空转。`max_refines=5` 封顶本应在第 5 轮放行，但 live 引擎（主仓旧 checkout）早于封顶代码、sidecar 目录不存在 → 计数恒 0 → 永不触发（当前分支封顶逻辑已逐行核验无 bug，部署即生效）。
- **处理方式**（最小干预，根因杠杆）：① 截断上限 `_PLAN_MAX_CHARS=8000` → `_DEFAULT_PLAN_MAX_CHARS=200_000` 且**可配置**——新增 `settings.routine.plan_review_max_plan_chars`（默认 200000，镜像 I-129/125 的 settings→ctx→hook→reviewer 线缆 + per-routine 覆盖）；② **截断感知**——真超限时在方案尾部附 `_TRUNCATION_NOTICE` 显式告知 judge「勿据未见尾部判定缺失」，从机制根除复发；③ **提交路径漏斗到 AskUserQuestion**——unified PLAN prompt 改为只引导 AskUserQuestion（`question` 写全文 + **必带 `options`**=[批准方案/需要完善]，显式「不要调用 ExitPlanMode」），消除 `options` 缺失报错；ExitPlanMode 仍由钩子真实评审作**安全网**（CC 反射误调也不绕过评审），零绕过、无需重定向状态机。
- **后续防范**：① 任何「交给 LLM 的长文本」截断上限必须按目标模型上下文设定（现代 judge 200K tokens，8000 字符是过时弱模型遗产），且**截断必须留显式标记**——静默截断会让下游（judge/CC）对「看不到的内容」做出错误归因，制造结构性死循环；② 「评审反馈要求补全 X、而 CC 确认 X 已在方案中」这类**自相矛盾的 refine 信号**是「输入被截断」的强特征，排查应直查 reviewer 侧字符上限而非 CC 侧；③ 无头闭环中工具入参约束（如 AskUserQuestion 必带 `options`）必须在 prompt 显式声明，否则 CLITool 校验报错空耗 turns。
- **同类问题影响**：所有提交大型方案的 worktree routine（重型复刻场景）。排查同类静默截断：`rg -n "\[:[A-Z_]*MAX[A-Z_]*\]|\[:\d{3,}\]" src` 审计交 LLM 前的硬截断。
- **验证**：新增 `test_routine_plan_reviewer.py`（长方案不截断/超限附标记/空方案占位/默认上限 ≥100K）+ hook 透传 `max_plan_chars`（per-routine 覆盖/全局回退/默认兜底）+ phase prompt 漏斗（含 `options`/「不要调用 ExitPlanMode」）；`engine` 全量单测 **924 passed**、`ruff check`/`format` 全过。注：live 卡死 iteration `ee448c74` 不被本代码改动追溯修复（引擎需部署），本修复**防复发**。

---

<a id="I-132"></a>

## I-132：Routine 重启每次铸新工作分支，破坏「终生单一工作分支」不变量（2026-06-08）

- **表因**：一个 Routine 任务每经一次 `/restart` 就在仓库新建一个工作分支（`routine/<slug>-<时间戳1>`、`-<时间戳2>`…），同一逻辑任务散落多个分支与潜在多个 PR，违背「无论重启几次都只有一个基于 Baseline 的工作分支、最终单一 PR 回基线」的诉求。
- **根因**（逐行实证）：① `routine_api.py:restart_routine` 复位运行态时**清空 `r.work_branch = None`** 并 `remove_worktree`（注释「从基线重建」），全仓库仅此一处清空该终生句柄；② `workspace.ensure_worktree` 的创建段**永远**按 `routine/<slug>-<时间戳>` 铸新名（`datetime.now()` 后缀），从不复用已存在的 `routine.work_branch`——故崩溃致 worktree 目录丢失（reuse 校验失败落入创建段）时亦会再造新分支。两者叠加：`work_branch` 本应是 `id` 级终生句柄（其余清理点 delete/manual/reaper 均只置空 `worktree_path` 而保 `work_branch`），却被 restart 与时间戳命名双重破坏。
- **处理方式**（机制/策略分离，确定性单一身份）：
  1. **确定性命名**：新增 `_stable_work_branch(routine)=routine/<sanitize(key)>-<id.hex[:8]>`（由不可变 `id` 派生，可复算、自愈）；`ensure_worktree` 创建段改 `work_branch = routine.work_branch or _stable_work_branch(...)`、`worktree_path = routine.worktree_path or <root>/<slug>-<id8>`（复用持久化路径，勿对存量 legacy 活动目录另算新路径而误删）。
  2. **分支存在感知三级阶梯**（始终绑定同一 `work_branch`）：本地分支存在→`worktree add <path> <b>`（直接 checkout，含检查点提交，重启续作）；否则 `origin/<b>` 存在→`worktree add -b <b> <path> origin/<b>`（清理删本地分支后从远端恢复）；否则→`worktree add -b <b> <path> <baseline>`（首次/无可恢复提交）。
  3. **重绑健壮性**：add 前 `prune` → `_purge_sibling_worktrees`（强制移除占用本分支但路径不符的兄弟注册）→ 再 `prune` → 清残目录（防 `already used by worktree`/`already exists` 硬失败，经真实 git 实验确证）。
  4. **`remove_worktree(keep_branch=False)`**：新增开关，True 时仅回收 worktree 目录、保留本地分支与提交。`restart` 改 `keep_branch=True` 且**删去 `work_branch=None`**（从上一检查点续作、不铸新分支）；reaper 对 failed/cancelled 传 `keep_branch=True`（保进度待重启），succeeded 仍删本地分支（PR 已在 origin）。
  5. **FINALIZE PR 复用确定化**：worktree FINALIZE prompt 改「先 `gh pr view <head> --json url -q .url` 查、空才 `gh pr create`」，消除重启后 head 已有 PR 时 `gh pr create` 报错致 `PR_URL=` 丢失的回归（与单一分支配套）。
- **后续防范**：① 「终生唯一资源句柄」（此处 `work_branch`）应由不可变身份（`id`）派生确定性名、首次铸定后**绝不在任何重置路径清空**；带时间戳/随机后缀的命名天然与「单一」诉求冲突；② 复用既有外部资源（git 分支/worktree）的「重建」必须做**存在感知**与**残留清扫**（prune/force-remove/清目录），不能假设目标干净——`git worktree add -b` 在分支/目录已存在时硬失败；③ 跨进程/跨重启的幂等性，须区分「持久身份」（保留）与「运行期句柄」（可重建），restart 只重置后者。
- **同类问题影响**：所有 worktree routine（`baseline_branch` 非空）的重启/崩溃恢复路径。存量已持久化的时间戳 `work_branch` 经 `work_branch or ...` 短路原样保留、不迁移、无需 DB 变更，向后兼容。
- **验证**：`test_routine_workspace.py` 新增 11 例锁定不变量（确定性命名/目录删除后重绑同名/检查点续作/origin 恢复/基线回落/清残目录/legacy 兼容/keep_branch 保分支 vs 默认删分支/**跨重启仓库始终只有一个 `routine/*` 分支**）+ `test_routine_phase.py` 新增 FINALIZE「先 view 后 create」断言；`test_routine_workspace.py`+`test_routine_phase.py` **51 passed**、`test_routine_api.py`+`test_routine_orchestrator.py` 集成 **48 passed**、`ruff check`/`format` 全过。注：live 引擎运行旧 checkout，本修复需部署后对运行中任务生效。

---

<a id="I-133"></a>

## I-133：大型 PDF「Ingest from File」因 MCP 同步阻塞调用双重超时而失败（2026-06-08）

- **表因**：Pipeline Run `ingest_file-General_-_浪潮之巅_2019_第四版-a539`（13.5MB / 约 500 页书籍）在 `extract_primary` 阶段失败，错误 `Connection timeout after 300.0s`（tool=`parse_pdf_to_markdown`、adapter=`single_string_source_v1`、source_kind=local_path），耗时 303,927ms；failover 段 `parse_pdfs_to_markdown` 亦被卷入而悬挂。
- **根因**（live DB pipeline payload + 代码逐层实证）：MCP 工具调用是**同步阻塞**模型——backend `session.call_tool()` 直接 await 等待 perceives 返回完整结果，无异步/Task ID/心跳轮询，故必须设超时防连接永悬。两处独立超时叠加致大 PDF 必败：① backend `_DEFAULT_EXTRACTION_TIMEOUT_MS[file_pdf]=300_000`（5 分钟）；② perceives `auto_batch` 在**单次 MCP 调用内**串行处理所有分批（默认 40 页/批，每批 100-200s），500 页≈25 批共 2500-5000s，无论 backend 超时设多大，单次调用都无法覆盖。且 backend 从未将自身超时预算传递给 perceives（perceives 工具声明了顶层 `timeout` 参数却收不到）。
- **处理方式**（保持 perceives auto_batch 架构，参数化控制 + 双层超时 + 断点续传）：
  1. **backend 超时 300s→3600s（1 小时）**（`extraction.py` `_DEFAULT_EXTRACTION_TIMEOUT_MS[file_pdf]`），覆盖大书全程串行分批。
  2. **超时预算注入**：新增 `_maybe_inject_tool_timeout`，当 MCP 工具 schema 声明顶层 `timeout` 属性且 arguments 未含时，注入 `target.timeout_ms//1000`——让 perceives 与 backend 共享同一时间预算（尊重 LLM 规划/用户 tool_options 已设的值，不覆盖）。
  3. **perceives 分批粒度细化 40→20 页/批**（`ops/pdf.py` `DEFAULT_BATCH_PAGE_SIZE`、`tools/pdf.py` 签名默认值），每批 100-200s→50-100s，降低单批超时风险、提升 checkpoint 恢复效率。
  4. **逐批 5 分钟超时**：新增 `DEFAULT_PER_SLICE_TIMEOUT_SECONDS=300`，`_run_batched_pipeline` 用 `asyncio.timeout` 包裹每切片；超时切片标记 partial failure 并继续后续切片（不拖垮整批），仅写 failure marker（不写 markdown checkpoint）。
  5. **断点续传**（复用 perceives 既有机制，无需新开发）：成功切片立即落盘 `slice_{i}.json`+`slice_{i}.markdown.txt`（checkpoint 基于 PDF **内容 SHA-1** 而非文件路径，跨 MCP 调用稳定）；`resume=True`（默认）时 `_load_slice_checkpoint` 见超时切片无 markdown→返回 None 重处理，仅重跑未完成切片。
  6. **工具描述校准**：`tools/pdf.py`+`tools/markdown.py` 的 `timeout` 描述「默认 300s」→「默认 900s」（与 `config.default.yaml` `task_timeout_seconds=900` 对齐，原描述与实际配置不符）。
- **后续防范**：① 同步阻塞的远程调用（MCP）必有超时，调用方与被调方的超时预算应**显式传递并对齐**，避免「双方各自独立超时、谁先到谁杀连接」；② 长耗时串行任务（分批处理）应有**逐项超时 + 失败隔离 + 断点续传**三件套，单项失败不应级联致整体失败；③ 跨调用的进度持久化键应基于**内容指纹**（SHA-1）而非临时路径——backend 每次调用写新临时文件，按路径派生 checkpoint 会永远 miss；④ 对外工具的参数默认值/描述必须与底层配置（YAML）**单一事实源**对齐，避免文档漂移误导调用方。
- **同类问题影响**：所有大型 PDF（>60 页触发 auto_batch）的 ingest_file / ingest_url 提取路径。小 PDF（≤60 页）走原单次路径零影响；URL/通用文件用各自独立默认超时不受波及。
- **验证**：perceives `test_pdf_auto_batch.py` **15 passed**（新增逐批超时切片标记 partial+续传断言、常量改为动态比对工具签名消除魔数脆性）；backend `_maybe_inject_tool_timeout` 4 守卫条件经直接导入验证全过 + 新增 4 例契约单测（注：backend 单测库 alembic 残留版本不一致致 fixture ERROR，为预先存在环境问题，已 stash 对比基线确认与本改动无关）；两仓 `ruff check`/`format` 全过。注：live 引擎运行旧 checkout，本修复需部署后对运行中任务生效；失败的 `a539` run 可经 UI「Resume from checkpoint」或重新触发 ingest（同内容 PDF 命中 checkpoint）续作。

### follow-up: 依旧 300s 超时——配置 SSOT 与 DB 持久化副本 Split-Brain 闭环（2026-06-08）

- **深层根因**（上一轮「处理方式」第 1 点「backend 超时 300s→3600s」的盲区）：上一轮修改的是 `_DEFAULT_EXTRACTION_TIMEOUT_MS[file_pdf]=3_600_000`，但该值**仅在 `if not target.timeout_ms:` 时生效**（`extraction.py:2074`）。标准路径下 `target.timeout_ms` 始终从 corpus 持久化 JSONB 读回 `300_000`（建库时由 `_shared.py:503` 从 YAML/config 默认值固化），条件永假 → 兜底永不触发 = **死代码**。真正的 300s 取值链：`config.default.yaml` 锚点 `timeout_long_ms: 300000` → `KnowledgeSettings.default_extractor_routes.file_pdf.primary.timeout_ms=300000` → 建库时固化进 `corpus.config.extractor_routes.file_pdf.targets[].timeout_ms` → 抽取时实时读回 → 后端 MCP（`extraction.py:2390` `target.timeout_ms/1000.0=300.0`）与 perceives（`extraction.py:2269` 注入 `timeout=300`）双层超时均落在 300s。**一句话：超时值的「定义源(YAML/config)」与「持久化副本(corpus JSONB)」存在 Split-Brain；上一轮只改了永不命中的代码兜底，既未改 YAML 定义源，也未纠正已固化进 DB 的存量副本。**
- **处理方式**（SSOT 对齐 + 数据迁移，最小干预）：
  1. **Part A — 配置 SSOT（修新建库）**：`config.default.yaml` 锚点 `timeout_long_ms` 300000→3600000（1h）/ `timeout_xlong_ms` 600000→7200000（2h）；`config/knowledge.py` Python 默认值同步对齐。仅 file_pdf 路由使用这两个锚点，url 用 short/medium 零外溢。
  2. **Part B — Alembic 迁移 0066（修存量库）**：幂等 SQL UPDATE 重写 `negentropy.corpus.config` JSONB 内 `file_pdf.targets[]` 中**精确等于旧默认值**的 `timeout_ms`（300000→3600000、600000→7200000）。`CASE ... ELSE t` 保留用户显式自定义值（如 `Harness Engineering` 的 `1200000` 不被触碰）、无 `timeout_ms` 元素、`url` 路由一律不动。`WITH ORDINALITY` + `ORDER BY ord` 保序；downgrade 逆向同形。后端超时数据驱动（`extraction.py:2390` 每次运行实时读），迁移落库后存量库重试即取新预算，**无需引擎改码**。
- **后续防范（补充 I-133 原有 4 点）**：⑤「代码兜底」不等同于「运行期默认值」——当默认值在**另一层**（配置→DB 固化）被消费方缓存后，代码层 fallback 即成死代码。变更必须追溯到**真正的取值源**（YAML/config → 建库逻辑 → DB 固化 → 运行期读取），逐层验证每一层是否已同步更新；⑥ 跨层数据（config→DB JSONB）存在「建时快照」语义——建库固化后，config 源头变更不自动反映到存量库。对此类数据需在**设计阶段**即考虑「配置漂移修正路径」（数据迁移或运行期 floor），而非仅靠修改默认值。
- **验证**：单元 `test_file_pdf_extractor_timeout_defaults`（file_pdf 默认 3600000/7200000 断言）+ 集成 `test_corpus_pdf_extractor_timeout_bump_0066`（升级正确性 + 自定义保留 + 无键不注入 + 幂等 + downgrade）全过。对共享 live 库 `alembic upgrade head` 落迁移，DB 直查确认 `Sinestesia of Cognition`（失败 corpus）300000→3600000 / `Harness Engineering` 自定义 1200000 不受影响。重试《浪潮之巅》失败 run（`resume=true`），新 run 跑至 **323s（>300s）** 不再触发 `Connection timeout after 300.0s`——超时上限彻底解除。

### follow-up 2: 二级问题——PDF 解析产物夹带 NUL 字符致 PostgreSQL 写库失败（2026-06-08）

- **表因**（超时解除后暴露的下一层失败）：300s 上限解除后《浪潮之巅》重试 run 跑满 323s、perceives 返回 `success:true`（PDF 解析成功），却在后端持久化阶段失败：`UPDATE negentropy.mcp_tool_runs SET result_payload=$::jsonb` 抛 `asyncpg.exceptions.UntranslatableCharacterError:   cannot be converted to text`，run 标记 failed（duration 323087ms）。
- **根因**：某些 PDF 解析产物（图层/字体异常）会夹带 NUL 字节（`\x00`），而 PostgreSQL 的 `jsonb` 与 `text` 类型**均无法存储 NUL**——asyncpg 序列化时即抛 `UntranslatableCharacterError`。该 PDF 内容流经**三个写库边界**且均无净化：① `interface/execution.py` MCP tool run 的 `result_payload`(JSONB)+`error_summary`(Text)（**实际失败点**）；② `storage/service.py::save_markdown_content` 的 `markdown_content`(Text)；③ `knowledge/service.py::_ingest_text_with_tracker` 的 chunk content → `Knowledge.content`(Text)。仅修第①处只会把失败下推到 ②③。代码库原 `_json_safe`（`json.dumps/loads`）不剥离 NUL（` ` 是合法 JSON 转义，仅 PG 拒绝）。
- **处理方式**（单一共享净化器 + 三处咽喉点，正交 + 最小干预）：
  1. **共享 helper** `negentropy/serialization.py::strip_nul_chars(value)`：递归剥离 str/dict/list/tuple/set 中的 `\x00`，非字符串标量原样返回（无 NUL 时返回同一对象避免拷贝），仅去 NUL 不改其他结构/JSON 语义。置于 `serialization.py`（已被 `extraction.py`/`agent_presets.py` 引用的序列化 SSOT）。
  2. **三处写库边界应用**：`execution.py` 的 `result_payload`+`error_summary`；`storage/service.py::save_markdown_content`（覆盖全部 save 调用方）；`_ingest_text_with_tracker` 入口 `text`（全摄入路径 file/url/refresh/rebuild 的 chunk 持久化单一咽喉）。
- **后续防范**：⑦ 远程工具（尤其文档/PDF/OCR 解析类）的产物可能含**控制字符/NUL**，凡落 PostgreSQL `text`/`jsonb` 的边界都应在**写库前**净化；净化器应放在被多方复用的 SSOT 层，并在**每个独立写库咽喉**都应用（仅修首个失败点会把同类失败下推到下游列）；⑧ `json.dumps/loads` 的「JSON 合法」不等于「PG 可存」——` ` 是合法 JSON 转义却为 PG text/jsonb 所拒，依赖 JSON 往返做净化是错觉。
- **同类问题影响**：所有经 perceives 解析并落库的内容（PDF/网页 → mcp_tool_runs.result_payload、knowledge_documents.markdown_content、knowledge.content）。无 NUL 的内容零行为变化（返回同一对象）。
- **验证**：`test_serialization.py` 新增 2 例（递归净化嵌套 str/dict/list/tuple/set + 标量/无 NUL 不变且返回同一对象）；对真实 PostgreSQL（test 库临时表）验证「原始 NUL 写 jsonb 必抛 `UntranslatableCharacterError` / `strip_nul_chars` 净化后写 jsonb+text 均成功」；`ruff check`/`format` + 既有 extraction-contract 16 例回归全过。注：本项为**代码改动**（区别于 follow-up 1 数据驱动的超时迁移），需部署 live 引擎后对运行中任务生效。

---

<a id="I-134"></a>

## I-134：PDF 重试入口缺失且语义重叠：「断点续传」隐藏 + 「重新开始」能力缺失（2026-06-08）

- **表因**（I-133 暴露的 UX/语义缺陷，用户实证）：① 失败 PDF run 的「Resume from checkpoint」入口几乎不可见——藏在 Pipeline Run 详情面板（需先展开），叫「Continue →」的**跳转链接**（跳文档页再手动 refresh），非真按钮；② **语义重叠且缺「重新开始」**：`resume` 永远默认 `True` 且 backend 从不控制，导致"重新触发 ingest"也命中同内容 SHA-1 checkpoint **续传**——与续传入口语义重复，反而没有"完全重新开始"的能力。
- **根因**（代码逐层实证）：`extract_source`→`DataExtractorProvider.extract`→`_invoke_target` 整条链路**无 `resume` 参数**，perceives 永远用工具默认 `resume=True`；backend 仅能通过 corpus 级 `tool_options` 间接控制（非 per-request）。UI 侧「Continue」仅是 `<Link>` 跳转，不调任何 retry API，且 pipelines 路由**只有 cancel、无 retry 端点**。
- **处理方式**（端到端「双入口」打通，复用既有模式）：
  1. **新 retry 端点** `POST /pipelines/{run_id}/retry`（body `{app_name, resume}`）：`dao.get_pipeline_run` 加载原 run → 从 `input.document_id/corpus_id` 提取 → `DocumentStorageService` 重取 GCS 原文件（传 corpus_id/app_name 做归属校验）→ `create_pipeline` 创建**新 run**（`input.retried_from` 关联原 run，规避 PipelineTracker 终态 cancel 竞态）→ `execute_ingest_file_pipeline(resume=...)` 后台派发。404（run/文档不存在）、422（非文件 ingest）边界齐备。
  2. **`resume: bool|None` 透传 5 层**：`execute_ingest_file_pipeline`→`_extract_file_document`→`extract_source`→`provider.extract`→`_invoke_target`。单一 `bool|None` 自文档化（None=普通 ingest 不注入沿用默认；True/False=显式重试意图）。
  3. **`_maybe_inject_resume`**（镜像 `_maybe_inject_tool_timeout`）：仅当工具 schema 声明顶层 `resume` 属性且 arguments 未含时注入——perceives `resume` 是顶层参数。`resume=False` 时 perceives `_load_slice_checkpoint` 永不调用、所有切片重处理并覆盖、manifest 重写，等价全新重跑，无需显式删 checkpoint。
  4. **UI 卡片直显双按钮**：`PipelineRunCard` 失败摘要后渲染【断点续传】（amber 实心，resume=true）【重新开始】（描边，resume=false），镜像既有 `onCancel`/`cancelPipelineRun` 模式（`onResume`/`onRestart`/`retryPipelineRun` + `useConfirmDialog` 二次确认）。移除详情面板的「Continue →」跳转块。`extractDocumentRef`/`isRunResumable`/`canRetryRun` 迁移到 `pipeline-helpers.ts` 单一事实源，page 与 panel 共用。
- **后续防范**：① 「续传 vs 重来」是两种不同意图，必须各有显式入口——同一行为复用两个入口而缺另一意图是 UX 反模式；② 工具的"幂等续传/全量重跑"开关（如 perceives `resume`）应可从**调用方 per-request 控制**并端到端透传，而非仅靠被调方默认值或粗粒度 corpus 配置；③ 关键操作入口应**前置到主视图直显真按钮**（卡片），而非埋在详情面板的跳转链接——后者体验上等于不存在；④ 父/子组件双重判定同一可见性条件时，应以一方为**单一权威**（此处 `canRetry`），否则两者分歧会让一方判定形同虚设（code review 实捕：卡片旧 `isRetryableStatus` 门控会误隐藏 run 级非终态但含失败 stage 的可重试 run）。
- **同类问题影响**：所有 KB ingest_file run 的重试路径。KG run（无 document_id 重跑语义）不暴露重试入口；URL/text run 同样不暴露（无 document_id）；普通 ingest（resume=None）零行为变化。
- **验证**：backend `_maybe_inject_resume` 5 守卫条件 + 既有 `_maybe_inject_tool_timeout` 4 条经直接导入验证 **9 全过**（同 alembic fixture 环境问题，纯函数逻辑无碍）；retry 端点导入 + 路由注册 + `get_document` corpus 校验签名核验通过；前端 `tsc --noEmit` + `eslint --max-warnings=0`（含移除 helper 后无 unused-var）**全过**；`ruff check`/`format` 全过；code review 捕获的卡片/helper 判定分歧 bug 已修（卡片信任父组件 `canRetry` 单一权威）。注：live 引擎运行旧 checkout，需部署后生效。

---

<a id="I-135"></a>

## I-135：新建 Corpus 未消费全局默认 Embedding 模型（model_resolver 忽略 model_configs.is_default）（2026-06-08）

- **表因**（用户实证）：在 Interface/Model 模型卡片将 `openai/text-embedding-3-small` 设为全局默认（Default）Embedding 模型后，新建的、未显式指定 Embedding 模型的 Corpus 在文档构建（ingest）时仍使用硬编码 `gemini/text-embedding-004`，与用户设定不符。
- **根因**（逐层实证）：`build_embedding_fn(None)` 闭包**每次调用**都重解析 `resolve_embedding_config()`→`_resolve("embedding")`（非构造期锁定）；而 `_resolve` 回退链为「缓存→`_resolve_from_vendor_configs`→`_resolve_defaults`」，其中 `_resolve_from_vendor_configs` 直接取硬编码 `_DEFAULT_EMBEDDING_MODEL`，**从未查询 `model_configs.is_default`**——与该模块自身在解析链注释中声明的契约（第 3 层应为 `model_configs.is_default`，第 4 层才是硬编码 fallback）不符，属「契约已声明、实现缺失」。本缺陷与 [I-028](#I-028) 互补：028 修好「有 corpus pin」时索引/查询侧的对称解析，但「无 pin」时双方都回退到忽略全局默认的 `resolve_embedding_config()`，单点修复 `_resolve` 即同时修好索引侧与查询侧。补充：向量列固定 `vector(1536)`（`models/base.py` `DEFAULT_EMBEDDING_DIM=1536`，hybrid SQL 硬转 `::vector(1536)`），768 维 gemini 默认根本无法写入 1536 列，故用户所选 1536 维 `text-embedding-3-small` 才是维度正确项；`model_resolver.py` 旧注释「768 维匹配既有索引」系陈旧错误。
- **处理方式**（最小干预 + 复用驱动 + 创建期固化）：
  1. **Fix #1 — `_resolve` 消费 is_default**：抽取 `_build_resolved_config(model_type, mc)`（复用既有 `_get_vendor_config`/`_build_embedding_kwargs`/`_build_llm_kwargs` + LLM `_DEFAULT_LLM_KWARGS` 合并，供「按 id」与「按默认」两路复用，DRY）；新增 `_load_default_model_config_row`（`is_default=True AND enabled=True LIMIT 1`，`enabled` 过滤排除「设为默认后又禁用」的行）与 `_resolve_from_default_model_config`；`_resolve` 在缓存命中后、`_resolve_from_vendor_configs` 之前插入 is_default 分支（**独立 try/except**，DB 异常记 warning 降级不冒泡），对 `llm`/`embedding` 对称生效。
  2. **Fix #2 — 创建期固化绑定**：resolver 新增 `resolve_default_model_config_id`（复用同一行查询，仅返回 id）；`_shared._pin_default_embedding_config` 在 `create_corpus` 序列化前将当前全局默认的 `embedding_config_id` 写入 `corpus.config.models`（已显式指定 / 无默认行 → no-op），使语料创建即绑定具体模型，免疫日后全局默认变更；后续改模型走 `update_corpus` 既有的 `_resolve_embedding_dimension` 维度比对 + `_enqueue_embedding_rebuild` 重建保护。
  3. 订正 `model_resolver.py` 陈旧注释（硬编码值仅为 DB 不可达时末位回退、权威默认来自 `model_configs.is_default`、列维 1536）。未改硬编码默认值（属部署/env 范畴）与前端（默认设置链路本就正确）。
- **后续防范**：① 解析器「文档化契约」须与实现一致——注释声明的回退层若未落地即为隐性缺陷，新增解析层应配套单测钉死；② corpus 级配置应在创建期固化为具体引用（pin），避免运行期跟随全局默认导致索引/查询维度漂移（与 I-028「索引/查询对称」同源）；③ 凡新增「全局默认 + 可空覆盖」语义，须显式覆盖「设默认后又禁用」等边界（此处 `enabled` 过滤）。
- **同类问题影响**：① **LLM 默认同路修好**（`_resolve` 对称生效）；② **既有「无 pin」历史语料**：Fix #2 不回填（需独立数据迁移），仍由 Fix #1 运行期跟随全局默认；③ **多 worker 缓存陈旧窗口（≤60s，既有非新增）**：`_cache` 单进程模块级，写端点 `invalidate_cache(None)` 仅清处理该请求的 worker，余者至多 TTL 后跟进，Fix #2 对新建语料以具体 id 绕过此窗口。
- **验证**：新增 `tests/unit_tests/config/test_model_resolver_default.py`（7 例：is_default 命中且不触达 vendor_configs / 无默认回退 gemini / `enabled` 过滤入查询 / DB 异常降级不崩 / LLM 对称且合并 `_DEFAULT_LLM_KWARGS` / 缓存命中仅查一次 / 失效后重查）+ `tests/unit_tests/knowledge/test_pin_default_embedding.py`（3 例：固化 / 显式 no-op / 无默认 no-op）；连同既有 `test_model_resolver_by_id`/`_task`/`test_model_names`/`test_embedding`/`test_search_resilience` 共 **140 全过**；三处改动模块导入校验通过。注：live 引擎运行旧 checkout，需部署后生效。

---

<a id="I-136"></a>

## I-136：Wiki 目录节点「拖拽到顶层」刷新后回退（移动未持久化）（2026-06-08）

- **表因**：Knowledge → Wiki 页将节点「Sinestesia of Cognition」从「Negentropy」子节点拖拽到与「Negentropy」「Harness Engineering」同级（提升为根节点），拖拽瞬间 UI 乐观更新正确显示在顶层，但**刷新页面后总是回退**为「Negentropy」的子节点——移动未持久化。
- **根因**（全链路逐层实证）：前端 `updateCatalogNode` 正确发出 `PATCH {parent_id:null, sort_order}`、Next.js BFF `proxyPatch`（`JSON.parse`→`JSON.stringify`）保留 null、Pydantic `CatalogNodeUpdateRequest.parent_id: UUID|None` 接收正常；缺陷在后端写路径**两处独立「丢弃 None」**叠加，使 `parent_entry_id` 永不被清空为 NULL：① 路由层 `routes/catalog.py:299` `{k: v for ... if v is not None}` 把显式 `parent_id=None` 一并剔除，下发 service 的 kwargs 仅剩 `sort_order`；② DAO 层 `catalog_node_dao.py:158` `if parent_id is not None: entry.parent_entry_id = parent_id` 即便 None 抵达也跳过赋值。两者任修其一都不够。读路径（递归 CTE 以 `parent_entry_id IS NULL` 锚定根节点）本身正确，故只要写入正确，刷新即稳定停留顶层。`parent_entry_id` 列本就 nullable（迁移 0003），**无需 DB 迁移**。
- **处理方式**（PATCH「字段存在性」语义 SSOT，最小且正交）：
  1. **路由层**：抽出纯函数 `_build_update_kwargs(body) = body.model_dump(exclude_unset=True)`（以「请求显式出现的字段」为 SSOT，`exclude_unset` 已保证未传字段不出现，去掉 falsy 过滤），路由改用之；保留「空 kwargs→400」守卫（`{"parent_id": None}` 为非空 dict 可正常通过）。
  2. **DAO 层**：引入模块级哨兵 `_UNSET = object()`，`parent_id` 默认值改 `_UNSET`、守卫改 `if parent_id is not _UNSET:`——未传(`_UNSET`)保持原父指针、显式 `None` 提升为根、UUID 改挂父。其余字段维持「None=不改」零回归。同时矫正 `move_node(new_parent_id=None)` 提升为根的语义（虽当前无路由调用）。
  - 前端无需改动：乐观更新本就把节点显示在顶层，回退纯由后端未持久化导致。
- **后续防范**：① PATCH/部分更新接口必须区分「字段未传(保持)」与「字段显式为 null(清空)」——以 `model_dump(exclude_unset=True)` 或哨兵承载「字段存在性」，严禁用 `if v is not None` / `if x:` 之类 falsy 过滤吞掉**有业务含义的 None**（如「提升为根」「清空可空外键」）；② 同一语义在「路由」「DAO」多层各设过滤时，任一层吞掉 None 即整体失效——字段存在性应单点(SSOT)承载并端到端透传，避免多层各自判定的隐式纠缠；③ 乐观更新会掩盖持久化缺陷至刷新才暴露，验证此类「拖拽/排序/移动」务必含「写入后新会话重读」一环（而非仅看乐观态）。
- **同类问题影响**：所有经 `PATCH /catalogs/{cid}/entries/{eid}` 的目录节点更新——尤其「提升为根」「清空可空字段」。改名/改序/改父到非根等既有功能零影响（61 例 catalog 测试回归全绿）。
- **验证**：DAO 集成测试 2 例（显式 None 清空 parent + 新会话重读确认 / 不传 parent_id 不清空）+ 路由边界单测 4 例（`_build_update_kwargs` 保留显式 None、UUID 原样保留、未传 parent_id 不出现、空请求空 kwargs），`uv run pytest` **6 passed**；catalog 全量回归 **61 passed**；`ruff check`/`format` 全过。**浏览器实测**：临时以本工作区版本替换 3292 live 引擎（同 `negentropy` 库、真实数据；单引擎不违反「同库勿并起第二引擎」约束），经生产 HTTP 路由对真实节点 `Sinestesia of Cognition` 执行 `PATCH {parent_id:null}` → 重新拉取树确认其 `parent_id=None, depth=0`、与「Harness Engineering」「Negentropy」同级（即「移动+刷新」已持久化；旧引擎对同请求会 200 但静默不改父，反证运行的是修复版）；验证后恢复主仓 live 引擎，重启后重读仍为根节点（DB 写入引擎无关、持久）。注：fix 在工作分支，运行中 live 引擎需部署后对**其它**节点的移动生效；已移动的 Sinestesia 因 DB 已落库故引擎无关。

---

<a id="I-137"></a>

## I-137：docker-compose perceives healthcheck 永假，service_healthy 依赖链阻塞全栈一键启动（2026-06-11）

- **表因**：`docker compose up -d` 后 perceives 容器持续 `unhealthy`，backend/ui/wiki 因 `depends_on: condition: service_healthy` 级联永不启动，「一键启动全套服务」的声明实际不可达。该缺陷自 compose 引入（#816）后从未被端到端实测暴露。
- **根因**：healthcheck 探针 `curl -sf http://localhost:2992/` 的前提假设（FastMCP HTTP 服务在根路径返回 2xx/3xx）不成立——实测 FastMCP 3.2.4（perceives uv.lock 锁定版本）：`GET /` 返回 **404**（Starlette 未注册根路由，MCP 端点挂载在 `http_path` 默认 `/mcp`）、`GET /mcp` 缺 MCP Accept 头返回 **406**，`curl -f` 对 ≥400 一律退出 22。FastMCP 亦无内置 `/health` 类端点（`/health`、`/healthz`、`/ready`、`/status`、`/ping` 实测全 404）。
- **处理方式**（最小干预，仅改 compose 探针）：改为 MCP 端点状态码允许清单探针 `case $(curl -s -o /dev/null -w '%{http_code}' http://localhost:2992/mcp) in 200|307|405|406) exit 0;; *) exit 1;; esac`——406 即可证明 ASGI 栈已就绪；连接拒绝/超时时 `%{http_code}` 为 `000` 走 FAIL 分支。探针语法在 dash/sh 与 FastMCP 3.2.4 真实服务上双向实证（406→PASS、不可达→FAIL）。
- **后续防范**：① healthcheck 探针属「事实性陈述」，必须以目标服务真实 HTTP 行为为证据（最小复现实测或运行实例实测），不得按「根路径理应 200」惯性假设——MCP/gRPC 网关类服务对裸 GET 返回 4xx 是常态；② `curl -f` 语义是「≥400 即失败」，对以 4xx 证明存活的端点应改用状态码允许清单；③ compose 引入/变更后应至少完整跑通一次 `docker compose up` 至全栈 healthy（本次同步落地的 negentropy-docker-validate.yml 已覆盖构建与配置校验，运行时 healthcheck 仍需实测兜底）；④ 长期更优解是在 perceives 注册显式 `/health` 自定义路由（FastMCP `custom_route`），将探针语义从「侧证存活」升级为「一等健康契约」。
- **同类问题影响**：backend healthcheck `GET /` 经本机运行实例实证返回 307（ADK ApiServer 路径），`curl -sf` 通过，无需改动；ui/wiki 为 Next.js 根路径 200，无此问题。同 PR 一并校准 `.env.docker.local` 加载矛盾与 Compose >= 2.24 版本前置（详见 CHANGELOG [Unreleased] Fixed）。
- **验证**：本地最小复现（`uv run --with fastmcp==3.2.4` 启动 HTTP transport + `/mcp` path）实测探针通过/失败两分支；`docker compose config -q` 通过；变更经 PR #902 的 Docker Build Validation workflow（4 镜像 × 2 架构构建 + compose lint）端到端校验。

---

<a id="I-138"></a>

## I-138：记忆检索机制全局断链：交互式主链路零接入、embedding 从未接线、零命中不可观测（2026-06-12）

- **表因**：Memory → Insights 页「Retrieval Quality」恒为「暂无检索活动」，SEARCH·24H=0、30 天 `total_retrievals=0`；但 Memories=110 / Facts=47 / KG=671（写入侧正常），呈「只写不读」。
- **根因**（三处独立断链叠加）：
  1. **交互式对话主链路无检索接入点**：root_agent（`agents/agent.py`）仅有 `log_activity` 工具，五个 Faculty 工具列表均无记忆检索工具；唯一可达路径 `_fallback_to_memory_search`（`agents/tools/perception.py`）只在 KB 无 corpora 或 KB 检索 0 结果时被动触发——KB 有数据时永不触发。写入侧三层全接线（save_to_memory 工具 / routine 提取 / REST），读写严重不对称。
  2. **embedding_fn 从未接线**：`engine/factories/memory.py` 的 `_BACKEND_FACTORIES` 无参调用 `create_postgres_memory_service()` → 运行时单例 `embedding_fn=None` → 语义/混合检索永不生效（只走 BM25/ilike）、写入不生成向量（live 库 75/94 条记忆缺向量）、写入去重被静默跳过。
  3. **零命中检索不可观测**：`_record_access` 空结果直接 return、`log_retrieval` 空 `memory_ids` 返回 None，`retrieval_tracking_failed` 仅 debug 级——「检索发生但未命中」在指标层完全消失。
  - 另有多个「有实现、无调用方」的悬空组件佐证系统性断链：`ContextAssembler.assemble()`、`ProactiveRecallService`（仅 API 暴露）、`memory_tools.memory_search()`（无端点无 Faculty 暴露）。
- **处理方式**：
  1. 新建 `agents/tools/memory.py::NegentropyPreloadMemoryTool`（继承 ADK `PreloadMemoryTool`）：root Agent 每轮自动以用户消息检索长期记忆注入 `<RELEVANT_MEMORIES>` 块；以 `temp:` state 缓存做**同 invocation 去重**（ADK 每个 LLM step 都重跑 `process_llm_request`，不去重会重复累加 access_count/importance 并重复落检索日志）；受 `memory.retrieval.preload_enabled`（默认 true）门控，top_k/max_chars 截断封顶 token 预算。
  2. Perception/Contemplation/Internalization 三系部接入 ADK 原生 `load_memory` 显式工具（经 tool_context 取 app_name/user_id，无越权风险）+ instruction 触发指引与互斥规则。
  3. factory 默认接线 `build_embedding_fn()`（与 Knowledge ingestion 同链路，fail-soft）；新增 `scripts/backfill_memory_embeddings.py` 回填存量（已对 live 库执行：memories 75 条、facts 39 条全部补齐）。
  4. `_record_access` 解耦为 A 段（访问计数，仅命中）+ B 段（检索日志，**始终记录**，含零命中）；`log_retrieval` 放宽空列表；`retrieval_tracking_failed` 升 warning；新增 `zero_hit_rate` 指标贯通 tracker → `RetrievalMetricsResponse` → UI 卡片。
  5. 补全 `POST /memory/self-edit/search` 端点（与 write/update/delete 对称）。
- **后续防范**：
  1. 「契约型读路径」（检索/召回/查询）必须与写路径同 PR 接线调用方并以结构测试锁定（本次新增 `test_root_agent_tools` 断言 preload_memory、`test_faculties_have_load_memory_tool`），防止「只写不读」的静默退化；
  2. 依赖注入的可选能力（embedding_fn 等）若长期以 None 运行，应在 factory 处显式默认接线 + fail-soft 降级，而非依赖调用方记得传参；
  3. 可观测性埋点必须覆盖失败/空分支——「零命中」与「未发生」在指标上必须可区分；
  4. **部署后必须执行 `POST /interface/agents/sync/negentropy`**：instruction 运行时优先读 DB（60s TTL），不 sync 则 LLM 看不到新文案（preload 不受影响）。
- **同类问题影响**：`ContextAssembler.assemble()` / `ProactiveRecallService` 会话级注入仍为悬空组件（独立议题）；指标语义变化需知悉——`total_retrievals` 分母自此包含零命中行，`precision_at_k` 与历史数据不可比；vector 检索无最小相似度阈值，无意义 query 也会返回近邻（preload 注入块靠 instruction 的「无关即忽略」约束兜底，阈值调优为后续议题）。
- **验证**：单测 2429 全绿（新增 preload 去重/门控/截断 9 例、_record_access 解耦 5 例）；集成测试 7/7（含零命中落日志新例）；live 库服务级 E2E：embedding 接线后 `search_level='hybrid'` 首次生效、检索日志 219→221 落行；回填后 `embedding IS NULL` 归零。

---

<a id="I-139"></a>

## I-139：brew 升级 postgresql@16 清除手装 pgvector，本机向量能力静默瘫痪（2026-06-12）

- **表因**：单测会话级 fixture 重建测试库时 `CREATE EXTENSION vector` 报 `extension "vector" is not available`；进一步实测 live 库 `SELECT '[1,2,3]'::vector` 报 `could not access file "$libdir/vector"`——本机 Postgres 的 vector 类型在**新连接**上已不可用（旧 backend 因 dylib 已 mmap 仍可部分工作，呈「半瘫痪」假象）。
- **根因**：Homebrew 升级 `postgresql@16` 16.13→16.14 时替换了 keg 目录，清掉了此前手动安装进 keg 的 pgvector 文件（control/sql/dylib）；brew 官方 `pgvector` formula 仅为 postgresql@17/18 构建，不覆盖 @16。
- **处理方式**：源码编译 pgvector v0.8.2（与库内扩展版本一致）并 `make install PG_CONFIG=/opt/homebrew/opt/postgresql@16/bin/pg_config`；实测 vector cast 恢复。测试库残留其他工作区的 alembic 版本（0069 > 本分支 head 0068）一并 `DROP DATABASE negentropy_test` 由 conftest 重建。
- **后续防范**：① brew 升级 PG 后必须复验扩展（`SELECT '[1,2,3]'::vector`），手装扩展不在 brew 升级保障范围内；② 长期更优解是迁移到 docker-compose 的 pgvector 官方镜像（仓库已具备），消除宿主机 PG 版本漂移；③ 测试库跨工作区共享，分支间迁移版本超前会以 `Can't locate revision` 报错——重置 `*_test` 库即可（disposable，conftest 自动重建）。
- **同类问题影响**：live 引擎（主仓 checkout，端口 3292）连同一实例——修复前其向量检索/写入路径在新 backend 上同样失效，是 Insights 检索断链表象的环境侧放大因素。

---

<a id="I-140"></a>

## I-140：`cli.sh restart` Phase 3 报 `role "aigc" does not exist`——@16 `postgresql.conf` 残留 pg_cron 致 FATAL、@17 顶替触发角色缺失（2026-06-14）

- **表因**：`scripts/cli.sh restart` 在 Phase 3/5（数据库迁移）执行 `uv run alembic upgrade head` 时报 `asyncpg.exceptions.InvalidAuthorizationSpecificationError: role "aigc" does not exist`。`cli.sh` Phase 3（`scripts/cli.sh:318-327`）仅以 `pg_isready -h localhost -p 5432` 做进程级探活，能越过预检、在 alembic 真正建连时才炸。
- **根因**：本机同时装 PG@16/17/18，当前 5432 实际由 **@17** 监听——一个干净实例（仅 `postgres` 库、仅 macOS 同名超级用户 `cm.huang`，无 `aigc` 角色、无 `negentropy` 库、无 pgvector 扩展）。而项目配置全链路（`config.default.yaml:65` / `config/database.py:20` Field 默认 / `alembic.ini:58` / `~/.negentropy/config.yaml`）一致期望 `postgresql+asyncpg://aigc:@localhost:5432/negentropy`。**为何是 @17 而非 @16**：@16 的 `postgresql.conf` 残留两行 pg_cron 配置（`shared_preload_libraries = 'pg_cron'` + `cron.database_name = 'cognizes-engine'`，后者为 cognizes 子项目遗留），而 pg_cron 扩展**从未链接到任一 PG 版本**（brew 装过 formula 但 @16/17/18 extension 目录均无）→ conf 引用一个不存在的共享库 → @16 **FATAL 启动失败**（`postgresql@16.log` 每 10 秒刷 `could not access file "pg_cron": No such file or directory`）→ @17 顶上 5432。pg_cron 自迁移 `0042` 起已被进程内 Unified Scheduler 替代（PR #691 / `6c7f3994` 落地，代码实体 `engine/schedulers/{async_scheduler,registry,handlers}`、`agents/skill_scheduler.py`、`interface/scheduler_api.py`；落库迁移 `0035_unified_scheduler.py` / `0042_memory_automation_unified_scheduler.py`），运行时非硬依赖——故该 conf 残留是纯历史垃圾。
- **处理方式**：① 删除 @16 `postgresql.conf` 的 `shared_preload_libraries = 'pg_cron'` + `cron.database_name = 'cognizes-engine'` 两行（移除零影响：pg_cron 本就 FATAL 不可用，无服务依赖；对齐 `development.md §10.3` 既载排查项）；② `brew services stop postgresql@17` + `restart postgresql@16`（@16 启动时自动 crash recovery 恢复 data dir，约 20s 就绪，无 pg_cron FATAL）；③ 验证 @16 上 `aigc` 角色/`negentropy` 库已存在（历史 data dir 完整，含 cognizes-engine 等，无需补建），`psql aigc@negentropy` 连通、`alembic upgrade head` 通过（current `0070 head`，pgvector 扩展可用）；④ `cli.sh restart --no-pull` 5 Phase 全过、4 服务（backend 3292 / ui 3192 / wiki 3092 / perceives 2992）就绪。**未改动任何项目代码**（`cli.sh`/`env.py`/`config.*`/`alembic.ini` 零改动），纯本机 PG 环境修复。
- **后续防范**：① 切换/升级 PG 版本后，先 `tail /opt/homebrew/var/log/postgresql@N.log` 确认无 FATAL，再 `pg_isready`——进程级探活（端口在听）**不等于**角色/库就绪；② `postgresql.conf` 的 `shared_preload_libraries` 引用的扩展必须真实安装到对应 PG 的 extension 目录，否则该 PG 实例直接 FATAL、会被其它版本顶替而静默错位；③ 长期更优解仍如 I-139 所述——迁移到 docker-compose 的 pgvector 官方镜像，消除宿主机多版本 PG 共存与手装扩展漂移；④ `cli.sh` Phase 3 仅 `pg_isready` 是已知薄弱点（不做角色/库级认证探活），未来可考虑增强为认证级探活或幂等 DB 引导子命令（本次按用户「最小干预」选择未改）。
- **同类问题影响**：任何「配置期望 `aigc@negentropy`，但 5432 被一个干净/错误 PG 实例占据」的场景都会复现此报错——排查第一动作应是 `psql -h localhost -p 5432 -d postgres -c "SELECT version();"` 确认实际监听版本与角色，而非盲改项目配置。与 I-139 同属本机 PG 环境侧问题，但根因不同：本次是 pg_cron conf 残留致版本错位，彼次是 brew 升级清扩展。

---

<a id="I-141"></a>

## I-141：negentropy-perceives `pip-audit` CI 失败：upstream 新增 17 CVE 未纳入忽略列表——4 包可升 1 包无修复（2026-06-18）

- **表因**：[GitHub Actions Run 27769280161](https://github.com/ThreeFish-AI/negentropy/actions/runs/27769280161)（PR #918 `feature/1.x.x → master`）`Perceves CI` 的 **`Security Audit` job 失败**——`Run pip-audit vulnerability scan` 步骤 exit 1（`Process completed with exit code 1.`）。其余 6 个 job（Test×3 / Lint & Type Check / Build Package / Coverage Report）全绿。
- **根因**：perceives 在 `.github/workflows/negentropy-perceives-ci.yml:88-141` 维护了一份精心策展的 `--ignore-vuln` 列表，仅忽略「upstream 无修复 / 修复受硬约束」的漏洞。近期 PyPI 上游新增一批 CVE，致 **17 个漏洞（5 个包）未在忽略列表**，pip-audit 因发现未忽略漏洞而 exit 1：`pypdf 6.10.2`（8 CVE，构造 PDF 触发的 DoS）、`starlette 1.0.1`（4 CVE，MCP http-transport 攻击面）、`python-multipart 0.0.27`（3 CVE，表单解析）、`cryptography 46.0.7`（1 GHSA）、`torch 2.10.0`（CVE-2025-3000，**upstream 确无修复**）。前四者均有修复版本且逆向依赖无 upper-cap；torch CVE-2025-3000 被 upstream disputed、攻击面与已忽略的 PYSEC-2025-189..197/210 同类（本地内存破坏/DoS，需构造恶意 tensor）。
- **处理方式**（严格循项目既有「双轨」安全约定，最小干预、零结构性改动）：
  1. **约定 1·直接依赖升级**：`apps/negentropy-perceives/pyproject.toml:53` `pypdf>=6.10.2` → `pypdf>=6.13.3`，注释覆盖全部 8 个新 CVE。pypdf 是直接依赖且 `pypdf.PdfReader` 在 4 处不可信 PDF 入口被调用（`pipeline/stages/pdf/text_extraction.py:858`、`preprocessing.py:182`、`pdf/processor.py:875`、`pdf/llm/orchestrator.py:868`），攻击面真实可达，对标既有 `docling>=2.94.0` 先例。
  2. **约定 2·传递依赖 override 强制升级**：`pyproject.toml:198` `override-dependencies` 追加 `starlette>=1.3.1`、`python-multipart>=0.0.32`、`cryptography>=48.0.1`（均经 PyPI `requires_dist` 核实 fastapi 0.135.2 / mcp 1.26.0 / sse-starlette 3.3.4 / mineru 3.0.9 及 cryptography 的 5 个消费者 authlib / google-auth / joserfc / pdfminer-six / secretstorage 对三者只设下界、无 upper-cap）。`uv lock` 解析后 cryptography 实际落到 **49.0.0**（latest，含 48.0.1 修复且更多）。
  3. **约定 3·忽略列表**：workflow `--ignore-vuln PYSEC-2026-139` 之后追加 `--ignore-vuln CVE-2025-3000`，附简注复用既有 torch 注释块理由（仅加载第一方模型 artifact、无不可信输入路径、upstream 无 fix）。
  4. `cd apps/negentropy-perceives && uv lock` 重新生成 `uv.lock`（313 packages，37s 无解析冲突）。
- **后续防范**：① pip-audit 忽略列表是「动态漂移」契约——upstream 持续新增 CVE，每次 CI 失败须按「**先升后忽略**」优先级处理：有修复版本且无硬约束者必升级（约定 1/2），仅无 upstream fix 或受硬锁者方入忽略列表（约定 3，每条附威胁模型注释）；② 升级传递依赖前必须核实逆向依赖的 `requires_dist` 有无 upper-cap（本次 fastapi/mcp/sse-starlette/mineru 及 cryptography 5 消费者均无），否则 `uv lock` 会解析失败；③ cryptography 跨大版本（46→49）虽走 `cp311-abi3` stable-ABI、消费者不加载原始 X.509 CRL 故不受 48.0.0 的 CRL breaking-change 影响，但 fastapi/mcp 无官方 starlette 1.x 兼容矩阵——建议升级后跑通 MCP http-transport 启动冒烟兜底；④ 本地复现 pip-audit 须用 `uv run pip-audit`（env 模式，审计 uv 已装环境）——`pip-audit -r requirements.txt` 模式会创建内部 venv，在 uv 管理的 standalone Python（astral-sh/python-build-standalone）上 `ensurepip` SIGABRT 失败，不可用。
- **同类问题影响**：所有经 `negentropy-perceives-ci.yml` 的 perceives 依赖变更均受此「忽略列表漂移」影响——未来新增/升级依赖后若引入 upstream 暂无修复的 CVE，CI 会再次失败，需同流程处理。cognizes 子项目若引入同类 pip-audit 步骤亦同。
- **验证**：`uv lock` 313 packages 无解析冲突，4 包落到目标版本（pypdf 6.13.3 / starlette 1.3.1 / python-multipart 0.0.32 / cryptography 49.0.0）；本地 `uv run pip-audit`（复用 CI 完整 ignore_args + 新增 CVE-2025-3000）验证；最终以 CI `Security Audit` job 重跑转绿为准（见 PR）。

---

<a id="I-142"></a>

## I-142：Dependabot 无补丁告警以「可接受风险」驳回——dompurify GHSA-x4vx / torch GHSA-rrmf（2026-06-19）

- **表因**：GitHub Dependabot 安全面板 99 条开放告警中，有 **3 条无任何 patched 版本**（`first_patched_version.identifier == null`），无法靠升级依赖消除：① #472 `dompurify` GHSA-x4vx-rjvf-j5p4（npm，pnpm-lock.yaml）——`IN_PLACE` 模式信任攻击者可控 `nodeName` 致 script 残留/XSS（low）；② #390 `torch` GHSA-rrmf-rvhw-rf47（pip，apps/cognizes/uv.lock）——`torch.jit.script` 内存破坏（low）；③ #389 `torch` GHSA-rrmf-rvhw-rf47（pip，apps/negentropy-perceives/uv.lock）——同上。
- **根因**：上游（DOMPurify / PyTorch）对这 3 个 advisory 尚未发布修复版本，`fixed_in` 字段为空。任何版本升级都无法核销——它们与「可升级修复」的告警是两类问题，须分别处理（注意：I-141 中 perceives CI 忽略的 torch `CVE-2025-3000` 是另一个 advisory，与本 ISSUE 的 torch `GHSA-rrmf-rvhw-rf47` 不同，二者独立成立）。
- **处理方式**：随本次安全核销（negentropy/cognizes/npm 经本 PR 修复、perceives 经同期 PR #921 覆盖），对这 3 条无补丁告警以 `dismissed_reason=tolerable_risk` 经 `gh api -X PATCH repos/.../dependabot/alerts/<n>` 驳回，理由：① **dompurify** 仅由 `mermaid`（图表渲染）传递引入，用于**受控的 mermaid SVG/HTML 清洗**而非任意用户 DOM，项目代码不使用 `IN_PLACE` 模式、不将 DOMPurify 暴露给攻击者可控的 live DOM 节点，触发路径不可达；② **torch** 仅由 `docling`/`mineru`/`sentence-transformers` 等 PDF/Embedding 引擎传递引入，且仅在 `cognizes` gpu 组 + `perceives` PDF 处理路径加载，项目**从不调用 `torch.jit.script`**（JIT 编译入口），漏洞函数不在调用图内。两者均为 low 严重度，触发条件不满足，故定级可接受风险。
- **后续防范**：① 定期（如每月）复查这 3 条已驳回告警——一旦上游发布 patched 版本（`fixed_in` 不再为 null），应立即升级核销并清理由此产生的「可驳回」状态；② 新增传递依赖若引入 DOMPurify 的 `IN_PLACE` 用法或 `torch.jit.script` 调用，须重新评估本驳回是否仍成立（在 PR 评审中显式核对）；③ Dependabot 驳回状态可在 GitHub 安全面板按 `Dismissed` 过滤复查，驳回理由（tolerable_risk）附在本 issue 摘要中可追溯。
- **同类问题影响**：所有「上游无补丁」类 Dependabot 告警（`fixed_in` 为空）都适用本模式——先评估「项目调用图是否触及漏洞函数」与「触发前置条件是否满足」，满足「不可达 / 不满足」且 low 严重度方可 `tolerable_risk` 驳回并在 issue.md 留痕；high/critical 即便无补丁也应单独跟踪（如通过虚拟补丁、WAF、依赖替换缓解），不得直接驳回。

---

<a id="I-143"></a>

## I-143：Dependabot 可补丁告警核销——undici CVE-2026-9697 / CVE-2026-9678（override 地板提至 7.28.0）（2026-06-19）

- **表因**：GitHub Dependabot 安全面板经 PR #922 / #921 核销后仅剩 **2 条 open 告警**，均指向 npm 传递依赖 `undici`（manifest: `pnpm-lock.yaml`，relationship: transitive）：① #480 `CVE-2026-9697`（GHSA-vmh5-mc38-953g，high，CVSS 7.4）——SOCKS5 `ProxyAgent` 丢弃 `requestTls` 致 TLS 证书校验绕过 / MITM，受影响 `>=7.23.0, <7.28.0`；② #479 `CVE-2026-9678`（GHSA-pr7r-676h-xcf6，medium，CVSS 5.9）——shared cache 空白符绕过致跨用户信息泄露，受影响 `>=7.0.0, <7.28.0`。二者 `first_patched_version` 均为 **7.28.0**。
- **根因**：`pnpm-workspace.yaml` 已设 `undici` override `>=7.24.0 <8.0.0`，但**地板 7.24.0 低于修复线 7.28.0**，lockfile 实际解析到 `7.25.0` 仍落在两条告警的受影响区间内。`<8.0.0` 上限是刻意保留——`jsdom@28.1.0` 引用 `undici/lib/handler/{wrap,unwrap}-handler.js`，该路径在 `undici@8` 已删除，故不能直接跳到 8.x（advisory 虽给出 8.5.0 备选，但会破坏 jsdom）。
- **处理方式**：最小干预——override 地板由 `>=7.24.0` 提至 **`>=7.28.0`**（保留 `<8.0.0` jsdom 兼容上限不变），`pnpm install` 重生成 lockfile 使 `undici@7.25.0 → 7.28.0`。`pnpm why undici -r` 确认 undici **仅由 `jsdom@28.1.0` 传递消费**（经 vitest 用于 `negentropy-ui` / `negentropy-wiki` 的 dev/test），**无任何 workspace 包直接依赖**、运行时不暴露；`pnpm -r typecheck` 全过。两条告警随 fixed_in 命中 7.28.0 自动转 `fixed`。
- **后续防范**：① override 地板应随新 CVE 修复线持续上提——每次 Dependabot 告警核销时核对既有 override 地板是否已低于新修复线，是则同步上提（勿新建重复 override）；② 待 `jsdom` 升级到 29+ 且引用的 undici 内部路径稳定后，可评估放开 `<8.0.0` 上限、跟进 undici 8.x；③ undici 仅处 dev/test 路径、运行时无暴露面，此类「传递依赖 + 父包无版本封顶」的可补丁告警，优先以 override 地板模式修复（参考 PR #922 同批 form-data/ws/js-yaml/@babel/core/esbuild 处理）。
- **同类问题影响**：所有「npm 传递依赖、父包（如 jsdom/axios/eslint 链）无版本封顶、`fixed_in` 非空」的 Dependabot 告警均适用本 override 地板模式。**注意与 I-142 区分**：本 ISSUE 为「有补丁可升级」类（升级即核销），I-142 为「上游无补丁」驳回类（`fixed_in` 为空，须 `tolerable_risk` 驳回），二者根因与处理路径截然不同，不可混为一谈；若未来 undici 出现无补丁 advisory，应另起 ISSUE 按 I-142 流程评估驳回，而非在此续写。

---

<a id="I-144"></a>

## I-144：全局版本号单一事实源（SSOT）落地；cognizes 版本自治与内部漂移遗留（2026-06-19）

- **表因**：monorepo 版本号散落于 8+ 清单（5 package.json + 3 pyproject.toml + 3 uv.lock），纯手工维护，历史多次分裂——commit `c54917b3` 统一版本时漏掉 negentropy 后端（分两次提交才补齐）、`agents-chat-core` 长期停滞 `0.1.0` 未与主栈对齐；`docs/concepts/docker-operations.md` 警告「tag 须与 pyproject version 对齐否则 wheel 名 / tag / Release 标题三者错位」此前完全靠人肉核对。
- **根因**：混合语言 monorepo（pnpm workspace + 3 个独立 uv Python 项目）无原生跨语言版本工具，缺单一事实源与防漂移机制。
- **处理方式**：① 仓库根新增 `VERSION` 文件作 SSOT（当前 `0.0.1-rc.1`）；② 新增 `scripts/sync_versions.py`（PEP 723 单文件，tomlkit 保格式写 pyproject + 行级正则写 package.json + `packaging` 规范化比对消除 `0.0.1-rc.1`↔`0.0.1rc1` 字面误报 + 对受影响 app 跑 `uv lock`），含 `sync`/`check` 两子命令；③ pre-commit `version-sync-check` local hook（只校验不 autofix）+ CI `.github/workflows/version-consistency.yml`（fail-only）双重防漂移；④ 管辖主栈 6 包（root / negentropy / negentropy-ui / negentropy-wiki / negentropy-perceives / agents-chat-core），`cognizes`/`cognizes-ui` 保持独立（pnpm-workspace.yaml 已注明其为独立项目，且 `0.1.0` 与主栈 `0.0.1-rc.1` 语义本就不同步）。
- **后续防范**：① 改版本只动 `VERSION` 后跑 `uv run scripts/sync_versions.py sync`，勿手改清单；② 发版前确保 git tag 版本号 == `VERSION` 值（docker-operations.md 既有要求，SSOT 让清单侧自动满足）；③ CI 发布是 tag-driven，SSOT 是开发期写入、CI 仍信任 tag，二者职责正交。
- **同类问题影响 / 已知遗留**：(1) `cognizes` 内部版本漂移未治理——`apps/cognizes/pyproject.toml`=`0.1.0`、`src/cognizes/__init__.py` `__version__`=`0.1.0`、`api/main.py` FastAPI `version`=`"1.0.0"`、`agents/claude/__init__.py` `__version__`=`0.1.0` 多处不一致，本方案刻意不动（正交边界）；若 cognizes 未来并入主栈统一发版，将其加入 sync 脚本目标列表并先治理内部漂移。(2) `perceives` 独立发 PyPI（`perceives-v*` tag）当前与主栈同 version 安全；未来若需独立演进，从脚本目标列表移除即 opt-out（清单驱动，预留正交解耦）。

---

<a id="I-145"></a>

## I-145：`cli.sh restart` 健康检查超预算致整链中止 + 脏树 pull 惊吓提示 + perceives 冷启动 selenium 懒加载（2026-06-22）

- **表因**：`scripts/cli.sh restart` 在实机整链失败——perceives（2992）冷启动约 66s 才打印 `Starting MCP server`，而健康检查在 67s 已放弃 → `start_service` 误判"启动失败"并 `stop_service` 清理"即将就绪"的进程 → `cmd_start` Phase 5 `exit 1` → EXIT trap 中止全部已启动服务。运行日志另暴露两类缺陷：① 脏工作树下 `git pull --ff-only` 输出 `Your local changes would be overwritten by merge` / `run git reset --hard to recover`（`--ff-only` 实为安全中止，但易诱导破坏性操作）；② 健康检查失败时 `tail -20` 把上一轮运行的日志混入本次诊断，且本轮日志稀疏时只回显 STARTING banner，误导排查。
- **根因**：① `wait_for_health` 硬编码 `attempts=60` 按次数计、每探针 `curl + sleep 1`，预算实为 `attempts × (curl + sleep)` 既可能 < 60s 也可能 >> 60s，非真正壁钟上限；perceives 冷启动 45~90s、backend 15~45s 均可超 60s。② perceives 冷启动慢的根因在 `apps/negentropy-perceives/src/negentropy/perceives/scraping/`：`core/services.py:14` 导入期即 `web_scraper = WebScraper()` → 触发 `scraping/__init__.py` → `engine.py` 模块体执行 5 处 selenium 导入（`webdriver`/`By`/`WebDriverWait`/`EC`/`TimeoutException`）+ `browser.py`/`form_handler.py`/`anti_detection.py` 另 4 处——selenium 冷启动约 30-50s。playwright 已是懒加载（仅函数内 + TYPE_CHECKING），selenium 是唯一模块级重导入。
- **处理方式**（PR #950，`ThreeFish-AI/fix-cli-restart` → `feature/1.x.x`）：
  - cli.sh：① 新增 `_svc_health_secs()` 按服务分级预算（perceives/backend 180s、ui/wiki 60s，`NEGENTROPY_HEALTH_TIMEOUT_SECONDS` 可整体覆盖）；② `wait_for_health` 改 **`$SECONDS` 壁钟截止**（预算即真上限）、返回码 0/1/2（就绪/进程死亡/超时），单探针 `--connect-timeout 2 --max-time 5` 仅作安全阀；③ `start_service` 用 `|| health_rc=$?` + `case` 三态分支（`set -e` 下 bare `$?` 会被 errexit 抢先，必须 `||` 兜），区分"进程异常退出"与"冷启动超预算、进程仍存活"；④ `_git_pull_best_effort` 用 `git diff --quiet HEAD` 预检（`||` 兜 rc=1），脏树跳过 + WARN，仅干净树执行 `pull --ff-only`；⑤ `_tail_this_attempt(logf, offset)` spawn 前记字节偏移，失败时 `tail -c +N | tail -30` 仅展示本次启动新增日志（偏移失效回退整文件尾部，`|| true` 兜 pipefail），分支前 `sleep 0.3` 等 `_log_sink` 排空。
  - perceives：4 个 scraping 模块的 5 处模块级 selenium 导入下沉到方法体内（首次调用才加载，import 缓存后续零成本）；`engine.py` 补 `from __future__ import annotations` + `TYPE_CHECKING` 块（注解惰性 + 过 ruff F821）。实测修复后启动期 `sys.modules` selenium 模块数 = 0，`WebScraper()` 实例化不再触发 selenium。
  - 同步修正 3 处单测 patch 目标（`test_form_handler.py` / `test_advanced_features.py` 的 `Select`/`ActionChains`）由已移除的模块级符号改为源模块属性（`selenium.webdriver...`），与 `test_browser_utils` 既有约定一致——懒加载符号的 patch 须指向源模块（方法内 `from X import Y` 调用期从 `sys.modules[X].Y` 取值，patch 源属性可拦截）。
- **后续防范**：① 服务健康检查预算应按**壁钟**（`$SECONDS` 截止）而非次数——探针本身有耗时（curl/连接），按次数会漂移；② `set -euo pipefail` 下捕获函数返回码必须 `cmd || rc=$?`，bare `rc=$?` 紧跟会被 errexit 抢先；③ Python 服务冷启动慢，优先排查模块级 eager 导入的重依赖（selenium/playwright/ML 框架），下沉为函数内懒加载 + `TYPE_CHECKING` 守卫注解，既不拖慢启动又过静态检查；④ 测试 patch 懒加载符号须指向**源模块属性**而非消费方模块别名（后者已不存在）；⑤ `git pull --ff-only` 在脏树的行为虽安全但输出惊吓，交互脚本应预检脏树。
- **同类问题影响**：任何 Python 服务在模块级 eager 导入重依赖（浏览器自动化/ML/PDF 引擎）都会拖慢进程启动，进而压垮按固定预算计的健康检查——`cli.sh wait_for_health` 是 4 服务通用探活模式，perceives 的 selenium 是典型样本，backend 的 `bootstrap.py`（litellm + 20+ 路由）属同类（本次未动，仅放宽预算兜底）。与 I-140（cli.sh Phase 3 仅 `pg_isready` 进程级探活）同属 cli.sh 探活薄弱面，但维度不同：本次是预算/冷启动时长，彼次是探活深度（角色/库级认证）。

---

<a id="I-146"></a>

## I-146：Wiki 发布面板 ISR 时代 UI 残留移除：三步流水线指示器 + content-status 轮询 + 「5 分钟窗口」提示均与纯静态架构脱节（2026-06-22）

- **表因**：Wiki「发布」面板红框内的「保存版本 / 通知 SSG / 验证内容」三步指示器，以及「未配置主动 ISR，内容将通过 5 分钟窗口异步更新」提示，在当前架构下功能失效或主动误导——用户发布后看到「通知 SSG」「验证内容」长期停在未完成态，且误以为内容要等 5 分钟才上线。
- **根因**：wiki 完成纯静态化（`apps/negentropy-wiki/next.config.ts` `output: "export"`，无 server runtime / API routes / ISR）后，`apps/negentropy-ui/app/knowledge/wiki/_components/WikiPublishPipeline.tsx` 的整套 ISR 语义与真实链路脱节：
  ① **「验证内容」彻底失效**——组件轮询 `${SSG_BASE_URL}/api/content-status`，但该端点在 wiki app **根本不存在**（纯静态无 API route），且 `NEXT_PUBLIC_WIKI_SSG_BASE_URL` 从未在任何 env 配置（全仓唯一引用即在组件内）→ 轮询永不触发、`freshness` 永停 idle。
  ② **「通知 SSG」语义错误**——真实部署机制是 `wiki_service.publish` fire-and-forget spawn `build-wiki-local.sh`（测试）/ `publish-wiki-pages.sh`（生产），不是"通知 SSG"；UI 消费的后端 `revalidation` 字段实为独立的 `trigger_wiki_redeploy` webhook 旁路返回值，而 `wiki_redeploy.url` 默认 None → 恒为 `"not_configured"`，UI 却渲染成"未配置主动 ISR"。
  ③ **「5 分钟窗口」提示主动错误**——ISR 已退役（`docs/reference/wiki/deployment.md` 不变量："ISR 已退役——不存在运行时 5 分钟自动刷新"），不存在所谓窗口；真实机制是 spawn 脚本重建（秒级到分钟级）。
  ④ **「保存版本」恒绿勾纯装饰**——底层版本递增/快照/回滚真实有效（`wiki_dao.py` `version += 1` + `wiki_publication_snapshots` + `ops.md` §12.3 回滚 + buildId 幂等），但作为"始终 completed"的步骤指示器不传递任何信息。
- **处理方式**（本次 PR）：
  - **前端**：重写 `WikiPublishPipeline.tsx`——删除三步指示器（`getSteps`/`StepDot`）、全部 `STATUS_MESSAGES`（ISR/SSG/5 分钟文案）、`/api/content-status` 轮询 + freshness 状态机、`SSG_BASE_URL`/`NEXT_PUBLIC_WIKI_SSG_BASE_URL` 依赖；改为 `action + target + version` 驱动的**单行精确状态**（publish+local：「已保存版本 vX · 已触发本地重建（:3092）」；publish+production：「已触发生产发布（GitHub Pages）」；unpublish：「已取消发布」）。`WikiPublishToolbar.tsx` 用 `pipelineAction + pipelineTarget` 替换 `pipelineRevalidation` 状态，移除 `WikiRevalidationStatus` 导入；单测同步移除 mock 中已不消费的 `revalidation` 字段（Pipeline 组件本身在单测中已 mock，无文案断言需改）。
  - **后端死代码**：删除生产零引用的 `revalidate.py`（111 行，旧 ISR revalidate 触发器，已被 `wiki_redeploy.py` 取代）及其专测 `test_revalidate.py`；修正 `wiki_service.py` `unpublish` docstring（谎称"通知 SSG 主动 revalidate"，实为 redeploy webhook 旁路）。
  - **契约保留**：`WikiRevalidationStatus` 类型与 `WikiPublishActionResponse.revalidation` 字段、`trigger_wiki_redeploy` webhook 旁路均保留（云端 CI 回溯兼容），仅 UI 停止以 ISR 语义消费。
  - **文档**：修正 `ops.md` §8.1 两行 ISR 自愈/缓存过期排错描述（ISR 不复存在，纯静态站需重新发布触发重建）。
- **后续防范**：① 架构范式迁移（如运行时 ISR → 纯静态 SSG）须同步审计 **UI / 文案 / 配置 / 文档** 四层，杜绝「代码已迁、UI 未迁」的语义漂移；② 后端字段（如 `revalidation`）被前端以过时语义渲染时，应以「真实链路」为准重写消费侧，而非保留误导性中间层；③ 删除死模块时须连带其专测与配套配置类评估（本次 `WikiRevalidateSettings` 配置类因仍被 yaml/docs 引用、爆炸半径跨 config schema，刻意保留待专项治理）。
- **同类问题影响**：所有「运行时范式 → 构建时范式」迁移（SSR/ISR → SSG、动态 → 静态）都会留下 UI 中间层语义残骸。已识别的相邻遗留：(1) `WikiRevalidateSettings` 配置类 + `wiki_revalidate` 字段（`config/knowledge.py:61/349`）+ `config.default.yaml:218` + `docker-operations.md:220` env 表的 `NE_KNOWLEDGE_WIKI_REVALIDATE__*`——本 PR 删 `revalidate.py` 后该配置完全孤立（仅自身定义 + yaml/docs 引用，无生产消费方），建议专项 ISSUE 一并清理；(2) `docs/reference/wiki/design/knowledge-graph.md:132` 图缓存旁注「与 SSG ISR 5 分钟窗口一致」属同型 ISR 残留表述，归图 API 子系统，留待该子系统治理；(3) `issue.md` I-020 记录的 ISR 缓存毒化历史保留不动，仅作回溯参考。

---

<a id="I-147"></a>

## I-147：docs/ → wiki 排序随机 + frontmatter 泄漏渲染

- **表因**：wiki「Negentropy」一级目录的导航顺序「随机」——带数字前缀与无前缀文件交错、目录间仅字母序；且带 frontmatter 的文档页顶部会渲染出 `---` 横线与 `sidebar_position` 等裸键文本。
- **根因**（三层）：
  1. `wiki_docs_ingest.py` **从不解析 frontmatter**——`_extract_title` 只取 H1、`_sort_children` 只按文件名自然序排序；37 个文件里已写的 Docusaurus 风格 `sidebar_position` 是**死数据**。
  2. wiki 渲染器 `MarkdownRenderer.tsx` 的 `remarkPlugins` 仅 `[remarkGfm, remarkMath]`，**未装 `remark-frontmatter`** → frontmatter 围栏被当作 `<hr>` + 裸段落渲染；而 ingest 又把含 frontmatter 的**全文**原样写入 `markdown_content`（`_emit` 直接 `rewrite_doc_links(raw_md)`），双重作用致泄漏。
  3. 个别既有 frontmatter 为**非法 YAML**（`research/034-knowledge-base.md` 的 `title: Knowledge Base: RAG ...` 未加引号、冒号致 `yaml.safe_load` 抛错），即便启用解析也会**静默忽略**该文件 `sidebar_position` 使其沉底。
- **处理方式**（本次 PR，详见 [Wiki 文档排序元数据规范](./wiki-docs-ordering.md)）：
  1. **机制**：ingest 新增 `_parse_frontmatter`/`_read_category_json`/`_coerce_position`；`_sort_children` 改为「有效位次」主键（显式位次升序 / 索引页 `-∞` 浮顶 / 其余 `+∞` 沉末，文件名自然序 tiebreak）；标题 `frontmatter title → H1 → humanize`；`_emit` **先拆 frontmatter、只重写 body、剥离后不回填**（frontmatter 不进 `markdown_content`，同时消除围栏内链接被误改的隐患）。
  2. **治理**：为 104 个纳入文件落定 `sidebar_position`、补 15 个 `_category_.json`；**续编各分部既有 taxonomy**（如 research 小数 taxonomy、engine 去重 `1.0` 冲突）；修复 034 非法 YAML（标题加引号）。复用既有 `pyyaml` 依赖，零新增包；不新增 feature flag（改动纯增量、零回归）。
  3. **验证**：`build_docs_pack` 真实导出 nav-tree 逐级核验 + `pnpm build` 127 页 + 浏览器实机（侧栏顺序正确、frontmatter 不泄漏、标题取 frontmatter title）。
- **后续防范**：① 新写文档 frontmatter 必须是**合法 YAML**——值含冒号/特殊字符须加引号，否则 `sidebar_position` 会被静默忽略（ingest 仅 WARN 不中断）；② 任何「消费 markdown frontmatter」的链路（渲染/搜索索引/链接重写）都须**先剥离围栏**再处理正文，禁止把 frontmatter 当正文传递；③ 排序位次变更用**小数中点插入**避免重排整段；DB 出版物路径（`entry_position`）与 docs 路径（`sidebar_position`/`_category_.json`）正交，互不影响。
- **同类问题影响**：仓内其他「文件 → 站点」合成链路若引入 frontmatter 元数据，须复用本 PR 的 `_parse_frontmatter` 惯例（`isinstance(dict)` 守卫 + 失败回退原文 + 剥离不回填）。

---

<a id="I-148"></a>

## I-148：Memory Overview 后端检索串行 N+1 + 缺索引全表扫描

- **表因**：首次加载 `/memory/overview` 各模块数据加载慢（用户感知 >5s）。页面一次性并行拉取 `/api/memory/dashboard`、`/api/memory/health`、`/api/memory/metrics`（admin）三端点（无轮询），经 Next.js BFF 代理到后端 `engine/api.py`。
- **根因**（两层；循证：EXPLAIN ANALYZE + 实测）：
  1. **首屏 >5s 的直接主因是 dev-only**：本机 UI 为 `next dev --webpack`，首次访问触发 webpack 按需编译路由/bundle；后端三端点实测直连 `:3292` 仅 ~20–46ms、BFF ~40ms（dev DB 极小：memories=1/facts=47/audit=11）。非后端检索瓶颈。
  2. **但后端确有随规模放大的真实低效**（本 PR 目标）：① 串行 N+1——`/dashboard` 串行 8 次 `db.scalar()`（6 次打 memories 同一过滤）、`/health` 开 2 个独立 session、`/metrics` 7 次含 2 次相同 WHERE 重复全扫 memories；② 缺索引——`memories`/`facts`/`memory_audit_logs`/`kg_entities` 对 `app_name`(+`user_id`) 聚合全部 Seq Scan，且 `memories` 每行携带 `Vector(1536)`≈6KB，Seq Scan 把 embedding 拖过 I/O。
- **处理方式**（本次 PR，纯查询合并 + 索引，逐字节契约不变，**不引入缓存/不引入 asyncio.gather**）：
  1. **dashboard**（`engine/api.py`）：6 个 memories 聚合合并为单条 `select(count/avg/sum(case))`，fact/audit 各 1 条 → 8 往返降为 3。`func.count()`≡旧 `count(subquery)`、`sum(case(...,1,else_=0))`≡旧 `count(filtered subquery)`（空集 NULL→0 由 `or 0` 兜底）。
  2. **metrics**（`memory_metrics.py`）：`retention_stmt`+`pii_stmt` WHERE 完全相同 → 合并单条，`pii_total` 复用合并行 `total`（分母等价，`pii_detection_rate` 逐字节不变）；消除一次 memories 全扫。
  3. **health**（`health_checker.py`）：2 session→1；两个无过滤 count 用双标量子查询并入单往返；保留 `SELECT 1` 探针；双 inner try + 外层 try **保留失败粒度**（「连通 OK 但计数失败」/「会话完全不可用 db+tables 均 error」）。
  4. **索引迁移 0073** + ORM `__table_args__` 同步：`ix_memories_app_user(app_name,user_id)`、`ix_facts_app_user`、`ix_kg_entities_app_active(app_name) WHERE is_active IS TRUE`、`ix_memory_audit_logs_app_created(app_name,created_at)`、`ix_memory_retrieval_logs_app_created`。CONCURRENTLY + `autocommit_block`（沿用 0010）+ `IF NOT EXISTS`（沿用 0029），可重入；kg 部分索引入 `env.py _IGNORED_INDEXES`（沿用仓库部分索引惯例）。
- **关键坑（务必复用经验）**：PG **部分索引谓词证明器不会把 `is_active IS TRUE`（BooleanTest）蕴含为裸布尔 `is_active`**。最初写 `WHERE is_active` 建成的索引，对实际查询 `... AND is_active IS TRUE`（`memory_metrics.py`）**完全无法命中**（`SET enable_seqscan=off` 仍走 Seq Scan，cost 带 1e10 惩罚）。修正：部分索引谓词须与查询 `BooleanTest` 形态**逐字匹配**（改为 `WHERE is_active IS TRUE`），改后 Index Only Scan 命中。**前导列法则**同理：`(app_name,user_id)` 经前导列服务 `app_name`-only，故无需单列 `app_name` 索引；现有以 `user_id`/`corpus_id` 前导的索引对 app-scoped 查询无效。
- **验证**：受控种子（独立 `app_name='__perf_verify__'`，覆盖 low_retention/high_importance 边界/deleted/pii/valid_until 各分支，验后清理）对比 NEW 合并查询 vs OLD 逐条查询——dashboard 三 user 维度全字段 MATCH；`dashboard.memory_count=5`(含 deleted) vs `metrics.memory_total=4`(排除 deleted)、`dashboard.fact_count=2`(过滤过期) vs `metrics.fact_count=3`(不过滤) 证差异化过滤器保留。956 engine 单测全过；alembic up/down 幂等；autogenerate 无漂移；ruff 通过。
- **后续防范**：① 新建部分索引务必让谓词与查询布尔表达式 AST 形态一致（`IS TRUE` vs 裸布尔不互通），建索引后用 `SET enable_seqscan=off; EXPLAIN` 实测命中；② 多聚合同表同 WHERE 应合并为单条 `select(... sum(case))`（复用 `retrieval_tracker.py`/`scheduler_api.py` 惯例），勿逐条 `db.scalar`；③ 跨表计数因基数不同不能合并（笛卡尔积污染），按表拆条是下限；④ 区分「dev webpack 首屏编译慢」与「后端检索慢」——前者非后端范畴，勿误改后端；⑤ pool_size=5/max_overflow=10 下慎用 `asyncio.gather` 多 session（连接放大），优先单 session 多语句合并。
- **同类问题影响**：knowledge 模块若新增 dashboard/metrics 聚合端点应复用本 PR 合并范式与 `(app_name,user_id)` 前导索引惯例；所有 `app_name`-scoped 聚合查询都应核查是否落到以 `user_id` 前导的既有索引（无效）。

---

<a id="I-149"></a>

## I-149：PDF Fidelity Patrol 交付仅含 `patrol-candidate.md` 的 PR（候选产物落 worktree 被提交 + 引擎缺 no-op 终态）（2026-06-29）

- **表因**：巡检 Routine（#1010）最终交付的 PR **仅含一个文件 `patrol-candidate.md`**（+676/−0），而非对 `apps/negentropy-perceives` 的代码优化——该 `.md` 是闭环步骤 1 `perceives parse-pdf -o` 的**评估用临时候选 Markdown**，根本不该进交付。
- **根因**（三个叠加结构性缺陷）：
  1. **候选产物落 worktree 内被 `git add -A` 提交**：`CANDIDATE_MD_FILENAME = "patrol-candidate.md"` 是**相对路径** → agent 在 worktree 根写出 → IMPLEMENT 检查点（`prompt_builder.py:199`）与 FINALIZE（`prompt_builder.py:167`）的 `git add -A` 将其提交并随 PR 推出。反证：渲染底图已正确落到 worktree 外 `/tmp/<doc_id>/render`，且 `patrol_input_dir` 配置 docstring 明示其为「源 PDF 暂存**与候选 Markdown 输出**根目录」——**相对路径是对设计意图的偏离**。
  2. **「零代码改动」的收敛仍开 PR**：doc 早轮即 score≥合格阈值 95、无可修复缺陷 → 未改 perceives；worktree 内唯一变更就是候选 `.md`。
  3. **引擎 FINALIZE 终态强依赖 `pr_url`**（`orchestrator._advance_phase_or_terminate`）：修缺陷 1 后无改动巡检无可提交、`gh pr create` 报「no commits between base and head」、永不产出 `pr_url` → Routine 在 FINALIZE **空转至 max_iterations(400) 才 failed**（虽 `persist_terminal_outcome` 因 best_score≥95 仍标 done，但白烧预算且终态 failed 污染 consecutive_failures）。
- **处理方式**（PR #1012）：
  1. **FIX1 候选移出 worktree**：`pdf_fidelity_patrol._build_patrol_routine` 将候选路径改为暂存目录内**绝对路径**（`source.pdf` 同级、worktree 之外）。写入经 bash 子进程 `-o`，不受 `read_dirs` 的 Edit-deny 限制（与 `/tmp/render` 同理）。
  2. **FIX2 引擎 no-op 干净终态（仅 `config.patrol`）**：`orchestrator` 新增 `_finalize_is_noop`（`git rev-list --count <baseline>..HEAD == 0` → 无可交付）；`_advance_phase_or_terminate` 新增 `finalize_noop` 参数（默认 False，既有调用零变更），FINALIZE 下「无 PR + 0 提交 + 本轮成功裁决」判 succeeded 无 PR。配套 prompt（`prompt_builder` FINALIZE STEP0 守卫 + `patrol_prompt` 非回归门控补「零改动即 done 不开 PR」）。
  3. **兜底**：`.gitignore` 忽略 `patrol-candidate.md`。
- **关键坑（务必复用经验）**：
  1. **「临时评估产物」与「交付物」须物理隔离**：任何 agent 在 worktree 内生成的中间产物（候选、渲染、报告），经 `git add -A` 会无条件进 commit/PR。须落到 worktree **之外**的暂存目录（如既有 `patrol_input_dir`/`/tmp`），而非靠 `.gitignore` 或「agent 自觉」——后者是软约束、终会漏。
  2. **引擎「无 PR 即 failed」对「零改动收敛」任务是错配**：worktree routine 的 FINALIZE 终态强依赖 `pr_url`，对「达标即无需改代码」的自拟合任务会空转。no-op 成功须 **`rev-list --count` 量「提交载荷」**（精确对应 `gh pr create` 报错条件），**勿用 `git diff --quiet`**（误判工作树脏污）；且须 **合取本轮 `is_success`、严格限定 `config.patrol`**——普通 feature routine 的「零改动收敛」可能是漏提交/跑空，不可一概判成功（首要安全护栏）。核心不变量：**no-op 成功仅在「可证明零可交付提交」时可达**。
  3. **async/sync 边界**：`_advance_phase_or_terminate` 是 sync（单 worker 事件循环禁阻塞 IO），no-op 的 git 探针须在 async 捕获点（`_do_evaluate` 内 pr_url 捕获同处）算好 bool、经参数传入 sync 方法，**勿在 sync 方法内直接调 git 子进程**。
- **验证**：`test_pdf_fidelity_patrol_handler`（候选绝对路径 / worktree 外）、`test_routine_phase`（FINALIZE `rev-list --count` + `PR_URL=NONE` 守卫先于 push/create）、`test_patrol_prompt`（协议含「零代码改动」）、`test_routine_orchestrator` 集成（no-op 巡检→succeeded 无 PR；安全回归：有提交+无 PR→留 running 仍须真实 PR）；既有 finalize/worktree 用例 7/7 无回归；ruff lint+format 通过。
- **后续防范**：① 新增「worktree 内生成中间产物」的 routine 须第一时间检查产物落点是否在 worktree 外；② 为「达标即完成、未必有代码改动」类任务设计 routine 时，须校验 FINALIZE 终态对「零改动」的处理（开 no-op 成功或文档化空转代价）；③ `git add -A` 是 worktree routine 的默认提交语义——任何不该进 PR 的产物都不能留在 worktree。
- **同类问题影响**：所有派生 worktree + PR 的 routine（非仅巡检）若在 worktree 内写中间产物，都会复现「PR 含无关文件」；通用 worktree routine 若未来需要「零改动收敛」语义，可参考本 no-op 终态范式（但须各自论证安全性，本次刻意只为 patrol 开启）。

---

<a id="I-150"></a>

## I-150：Routine 多 Agent 归因落地 + orchestrator 集成测试跨文件 DB 累积假阳性（2026-06-29）

- **背景**：实施 ADR 040「一核五翼 Faculty 接入 Routine 编排链」，为 `routine_iteration_events` 加 `agent_role` 字段（migration 0078，纯加 nullable 列）、`auto_answer` 提级为独立 event_type 并去 500 字截断、新建 `FacultyBridge` 同步桥接 ADK Faculty（flag `faculty_bridge_enabled` 默认关、失败降级 litellm）。
- **表因**：全量后端测试中 `test_routine_orchestrator.py::test_dispatch_auto_launches_and_writes_back` 偶发 `assert launched == 1` 失败为 `2`；`test_evaluate_high_score_terminates_succeeded` 偶发失败。
- **根因**（与本次改动**无关**，循证：隔离重跑全过）：① `RoutineOrchestrator._dispatch_due()` 是**全局全表扫描**——派发**所有** running + 无在途 + 预算未尽的 routine，断言 `launched == 1` 隐含「测试库仅有本测试自己的 routine」前提；当同一 pytest 进程内 `test_routine_event_persistence.py` / `test_routine_api.py` 等先跑、向共享 `negentropy_test` 留下可派发 routine 时，`launched` 被抬到 2。② 另一例失败实为本机无有效 Gemini API key（`embedding_request_failed` / `API_KEY_INVALID`），属环境侧。`negentropy_test` 不跨 test/session 清空（见 memory「test DB accumulates across sessions」），多轮运行后累积放大。
- **处理方式**：① 本次改动经 `py_compile` + 受影响单测（event_capture/plan_reviewer/evaluator_gate/claude_code_service）+ 集成测试（event_persistence/routine_api）+ 新增 `test_routine_faculty_bridge.py` 全绿验证；② 失败两例经「`DROP DATABASE negentropy_test` 重建 + 隔离重跑」确认 100% 通过（orchestrator 文件单独跑 41/41 过），证明为跨文件污染而非回归；③ 未改这两个历史测试的断言（不在本次 PR 范围，避免扩大改动面）。
- **后续防范**：① 凡断言「全局计数 == N」的 routine 集成测试（`_dispatch_due` / `_reap` / `_select_*` 等全表扫描被测函数）应**相对化**（断言增量 `after - before` 或仅断言「本 routine 的迭代状态」）或在 fixture 内**自清理所有 routine**，而非依赖「库里只有我」；② 后端集成测试的「确定性验证」必须在 **fresh `negentropy_test`** 上跑（`DROP DATABASE` 后 conftest 自动重建 + alembic 到 head），同进程多文件混跑的偶发失败优先怀疑 DB 累积而非代码；③ 涉及 embedding 的测试在无 API key 环境会失败，与逻辑无关，排查时先看是否 `API_KEY_INVALID`。
- **同类问题影响**：与 ISSUE（memory「test-db-accumulates」「routine cwd NULL」）同源——所有 Routine 全表扫描类被测函数的集成断言都有此隐患；新增 `agent_role` 字段对 `_persist_eval_events` / `_persist_events` / `_evt_to_row` 的透传已加防御性 `[:32]` 截断（与 event_type `[:24]` 同范式），migration 0078 幂等可重入（information_schema 探测，仿 0075）。

---

<a id="I-151"></a>

## I-151：Session 列表大量无语义占位标题（「首次标题」/「标题 v2」/「会话标题自动生成」）写回 DB 且无法自愈（2026-06-30）

- **表因**：Home / Studio 页 Session 列表出现大量无语义占位标题（如「首次标题」「标题 v2」「会话标题自动生…」），用户无法一眼看出对话内容；截图实证重复 6 次的「首次标题」。
- **根因**（全链路排查确认，**非调度未触发**——反应式 `append_event`→`_schedule_title_generation` 与巡检 `session_title_inspect`（enabled=True、300s）双路径均在跑）：① 生成质量差——`summarization.generate_title` 把同一份指令文本**同时**塞进 `system_instruction` 与追加到 `contents` 末尾的 user message（prompt 双用），弱模型（fallback `gpt-5-nano`）在 history 文本稀薄时把「指令本身」当对话内容描述，输出元描述性标题；prompt 无 few-shot、无元词汇禁止；后处理只 strip/截长度无法识别此类标题。② history 提取只取最近 6 条事件的 `text` part，长会话丢失首条主题消息、工具密集会话 text 极少。③ 生产代码无占位符字面量/无 mock 泄漏（失败时只累加 `title_attempt_count` 不写 title），故这些坏标题确为 LLM 实际生成并写回。④ **存量坏标题卡死**：写回时 `title_source=auto` + 记录 `title_generated_at_event_seq`，但巡检刷新条件 `max_seq - gen_seq >= refresh_delta(默认20)` 对短会话永不可达 + `_title_skip_reason` 对已有 auto 标题非 force_refresh 返回 `already_titled`，三者叠加→坏标题无任何自愈路径。
- **处理方式**（生成质量门禁 + 存量治理两块闭环）：① `summarization.py` 新增模块级纯函数 `is_semantically_vacant_title`（黑名单正则 + 剥离元词汇后实质 `<3` + 复述指令检测）作为**单一事实源**，并在 `generate_title` 后处理接入——命中返回 None（宁可不写也不写无语义标题，走前端 `Session <id>` 兜底）；同时重构 prompt（system 承载全部指令含 few-shot + 元词汇禁止、contents 仅末尾极简触发句，消除双用）。② `session_service._generate_title_for_session`：history 改为「首条 user + 最近 6 条」去重合并、保守纳入 `functionCall`/`functionResponse` 可读摘要、有效文本 `<8` 字符 return。③ 新增一次性回填 CLI `negentropy backfill-session-titles`（`cli_backfill_titles.py`）：keyset 分页扫描 auto 标题、Python 侧复用 SoT 判 vacant、清空 title 及溯源字段（与 `update_session_title(title=None)` 同款 metadata 形状）、per-session advisory lock + UPDATE WHERE 二次校验 `title_source='auto'` 护栏、默认 dry-run、永不碰 manual/legacy、严禁 DELETE；交巡检下一 tick 自然重新生成。④ 验证：`test_summarization.py` 38 例（含 35 条门禁表驱动）+ `test_session_title.py`/`test_title_inspector.py` 14 例全绿；CLI dry-run/apply 端到端实测（dry-run 命中 6 条含泛化识别的「唯一标题」、--apply --limit 2 成功清空并结构化日志）。
- **后续防范**：① `is_semantically_vacant_title` 是任何回填/巡检/生成的**唯一判定源**，严禁在 SQL 或他处镜像黑名单（单一事实源）；② **部署时序硬约束**：生成侧门禁必须先于 CLI `--apply` 上线，否则清空后巡检仍会再次生成坏标题；③ 巡检的「刷新条件仅看事件增量」对短会话不友好——本 issue 以 CLI 兜底存量，未来如需巡检自愈 vacant，应在 `_process_candidate` Python 侧判定（SQL 不放宽以免 LLM 配额空耗）；④ 任何「自动生成 + 写回 + 巡检刷新」链路都必须有「劣态可识别 + 自愈路径」，避免一次错误写入永久冻结。
- **同类问题影响**：所有「LLM 自动产物 + 写回 DB + 周期巡检」链路（如 memory/facts 自动摘要、Wiki 同步）都应复核「输出是否经质量门禁」「刷新条件是否对低增量对象失效」「劣态是否可自愈」；本 SoT 函数 `is_semantically_vacant_title` 可被未来同类链路复用。注：本机 `negentropy_test` 的 alembic_version 被更主干（live 主仓）迁移到 0080，而本工作区分支 head 仅 0079，导致 conftest `upgrade head` 报 `Can't locate revision '0080'` 阻断全部后端测试——临时 stamp 0079 跑完测试后已恢复 0080（schema 未变，仅 meta），属分支分叉的 pre-existing 环境问题，非本次改动引入。

---

<a id="I-152"></a>

## I-152：Judge 无历史锚点评分致 ±20 振荡、no_progress/oscillation 误杀收敛中任务（2026-07-02）

- **表因**：自治 Routine 的 LLM-as-Judge 评分在迭代间剧烈振荡（典型 ±20，如 PDF 高保真巡检修一处感知缺陷常压低另一处总分），触发 `_is_no_progress` / `_is_oscillating` 把仍在收敛中的任务误判 `failed`（曾致 PDF Fidelity Patrol 仅 6 轮即 failed、文档被永久标 unfixable）。I-128 加了 `no_progress_score_tolerance` 容差带治标。
- **根因**：`evaluator.py:37-67` 的 `_JUDGE_PROMPT` 要求 Judge 判定 verdict「较上轮有实质推进 / 退步」，**但 prompt 从未提供任何上轮信息**——Judge 每轮仅看本轮 summary 独立重打分，被要求做无输入依据的对比判断。这是综述 *Self-Improving Agents in the Era of Experience* §8「纵向评估」缺失与 §10.3「弱反馈信用分配」的直接体现：单点重打分天然 ±振荡，非单调。
- **处理方式**（治本）：证据锚定的纵向评估（Anchored Longitudinal Judging）。① 新增 `engine/routine/trajectory.py` 纯函数（`score_trajectory` / `format_anchor_context` / `build_anchor_audit`）。② evaluator 模板增锚定版：注入近 K 轮评分轨迹 + 历史最优 + 上轮反思，追加 `progress_evidence`（先于评分完成，强制「证据先于给分」生成顺序）与评分锚定一致性两条要求（无实质退步不得低于上轮 10 分以上、无实质新进展不得高于上轮 10 分以上；**锚点非地板 / 天花板**）。③ orchestrator `_do_evaluate` ①段只读查 floored history 注入、③段 metrics.judge_anchor 审计。④ 量化振荡 opt-in（`oscillation_min_amplitude`，默认 0）作为锚定降振荡后的兜底护栏——**与容差带存在张力故默认关闭、巡检不启用**。关键不变量：锚点「历史最优」取 floored history max（非 `routine.best_score`，后者跨 restart 不复位会泄漏旧高分）；「上轮反思」取 `history[-1].reflection`（非 routine.reflections 全生命周期流）；faculty_bridge 与 litellm 两路同串注入零改动。
- **后续防范**：任何「LLM-as-Judge + 多轮迭代」链路，若 verdict/score 语义含「较上轮」对比，则 prompt **必须**提供上轮锚点信息——禁止让模型对不存在的输入做对比判断。新增锚点上下文写入 metrics JSONB 供审计对照前后方差。
- **同类问题影响**：所有 LLM-as-Judge 评估（含 FacultyBridge Contemplation Faculty 路径、Plan Reviewer）都应审视是否需要历史锚点；纵向评估的其余 SI 目标（retention / stability / efficiency / path attribution / safety non-regression）仍需后续补全。详见 [140 号调研](../research/self-evolution/140-experience-era-self-improvement.md)。

---

<a id="I-153"></a>

## I-153：`decay_override` 死配置致经验记忆约 7-8 天全灭 + 检索反馈链断裂（2026-07-02）

- **表因**：Routine 经验记忆（`IterationMemoryExtractor` 提取的 procedural/episodic/semantic/fact，含巡检 done/unfixable 确定性标记）写入后约 7-8 天消失，跨 routine 的经验复用与失败教训回流形同虚设；记忆检索的 outcome 反馈管道（Rocchio 调权）从未被激活。
- **根因**（三段叠加）：① 夜间清理任务（seed cron `0 2 * * *`）调用 SQL 函数 `cleanup_low_value_memories(0.1, 7, 0.1)`（迁移 0043），以**平坦 λ=0.1 重算全表 retention 并物理 DELETE**，完全忽略 `metadata->>'decay_override'`——而 `IterationMemoryExtractor` 的 verdict×type 衰减矩阵（λ=0.003≈230 天半衰意图）和 `MemoryGovernanceService.calculate_retention_score` 均无生产调用方，`decay_override` 沦为死配置。推演：`retention = LEAST(1, EXP(-0.1·d)·(1+ln(1+access))/5)`，access=0 时 d≈6.9 天跌破 0.1、叠加 min_age=7 天 → 第 7-8 天物理删除。② 记忆写入（`add_memory_typed`）无去重准入，同模板 routine（如每文档一个巡检）近似经验线性累积并互相霸占检索槽位。③ `依据 Memory <id8>` 引用格式只存在于 prompt 侧要求、全仓库无输出侧解析器；`memory_retrieval_logs.was_referenced` 的 `mark_referenced` 唯一调用方是 Agent 对话路径的「注入即引用」，不覆盖 Routine；`outcome_feedback` 仅手动 API 写入——而下游 Rocchio 调权管道（memory_reweight 每 6h）**已建成在跑，只缺反馈源**。
- **处理方式**（双支柱之「经验记忆闭环补强」E/B/A/C/D）：**E**（地基）`memory_automation._run_cleanup` 弃 SQL 存储函数、改 handler 内联 SQL，λ 取 `COALESCE((metadata->>'decay_override')::float, :decay_lambda)`——零迁移（SQL 函数定义保留），无 override 记忆逐字节不变。**B** `search_memory` 四策略分支接收 `_record_access` 返回的 log_id（原被丢弃）经 `_build_search_response(retrieval_log_id=…)` 注入 entry metadata；`_retrieve_memory_context` 返回 `(context, injection_meta)`、dispatch 写 `iteration.metrics["memory_injection"]`；评估期 `_fire_reference_feedback` 解析产出引用（与注入集求交防伪引用）→ `mark_referenced` + 据 verdict 粗粒度 `record_feedback`（cited+pass/progressing→helpful；零引用→irrelevant；cited+regressed/stalled→不写）；删 `_launch_approved` 死代码检索。**A** `add_memory_typed(dedupe=True)` opt-in：命中既有近似记忆 → touch 既有行而非新增（「重复出现即重要性信号」）。**C-lite** `_build_termination_prompt` 对失败 reason 注入三段式教训指令（教训 / 根因 / 下次行动目标）；metadata 补 `termination_reason`/`routine_status`/`repository_id`。**D** `_retrieve_memory_context` 增同 repo 失败教训确定性 SQL 补充段（与语义命中按 id 去重）。
- **后续防范**：① 任何「写入期落 metadata 配置（如 decay_override）」必须确认下游清理 / 重算路径真的读取它——配置只写不读比没有更糟（误导设计者以为已生效）。② 「检索 → 注入 → 引用 → 效果」是闭环，缺任一环则检索质量信号无法回流；新检索路径接入时必须同时接通反馈解析（`retrieval_log_id` 透传 + 产出引用解析）。③ 清理任务的 deleted 指标在修复后会骤降（带 override 记忆存活期从 ~7 天延长至设计值数月），属预期、需在 PR 说明标注避免误判回归。
- **同类问题影响**：所有「带衰减 / TTL 的经验型数据」（facts 自动摘要、routine_iteration_events 审计、PatrolMemoryStore 确定性标记）都应复核「配置的衰减参数是否真的被清理路径读取」；所有「注入式 prompt + 期望引用」链路都应补全输出侧引用解析。详见 [140 号调研](../research/self-evolution/140-experience-era-self-improvement.md)。

---

<a id="I-154"></a>

## I-154：GEPA 进化提案器 + 记忆检索权重自进化第一切片落地（2026-07-02）

- **表因**：四层自进化架构（docs/concepts/design/self-evolving-agents.md）长期处于「蓝图完成、代码 Day 0」状态——`engine/evolution/` 不存在、13 张进化表全无、evolution_inspector 未注册。综述要求实现「GEPA 进化提案器 + 记忆/知识参数自进化」。
- **根因**：非 bug，是阶段性能力缺口。关键约束：agent-prompt GEPA 的证据源（Phase 1 `tool_invocations` 遥测）dormant 未建；而记忆检索面因 PR #1036 已接通 `outcome_feedback`（helpful/irrelevant），是唯一已有完整「检索→引用→反馈」遥测、可立即端到端验证 GEPA 的面。
- **处理方式**：选记忆检索权重（semantic/keyword hybrid）面优先落地全闭环。新增 `engine/evolution/` 包（6 模块，严格对齐既有范式：decision 镜像 routine/decision.py 纯函数护栏、proposer 镜像 reflection_generator 的 LLM+容错骨架抽成 `_ProposerBase`、orchestrator 镜像 routine orchestrator 三段式 SKIP LOCKED 状态机）+ `evolution_proposals`/`memory_config_versions` 两表（迁移 0081，后者 seed 基线 v0.1.0={0.7,0.3} 与 `_DEFAULT_*_WEIGHT` 逐字节对齐）+ `memory_retrieval_logs` 加 `config_version`/`strategy` 分桶列（shadow eval 对比地基）+ `search_memory` 内部 canary 路由（按 user 桶 + 在途 canary 提案）+ `evolution_inspector` 心跳。晋升判据：候选 zero_hit_rate 不退化 AND helpful_ratio 改进 ≥0.02 AND 样本 ≥50 → canary → 在线不退化 → promote，任一退化 rollback（新写 active=基线，不删候选行）。默认全关灰度（`enabled`/`auto_mode` 均 False）。
- **后续防范**：① 任何「LLM-as-X + 配置写回」的自进化链路，proposer **无 pattern fallback**（进化提案无合理兜底，宁可不提不乱提），与 reflection 的模板兜底刻意区分；② **配置版本表 is_active 单一性**用部分唯一索引兜底，promote/rollback 一律新写行+翻转指针、永不删旧行（保留全历史供审计与回溯）；③ 高频检索路径（search_memory）内嵌的 canary 查询必须带短 TTL 缓存（queries.py 15s），否则每次检索打 DB 拖慢 p95；④ 进化写表范围严格限白名单两表（evolution_proposals + memory_config_versions），权重三层校验（proposer clamp → 偏差过大丢弃 → DB promote 再校验 is_within_bounds）防「进化出极端权重」；⑤ 后续 agent/skill/knowledge 面接入时，复用 `_ProposerBase`/decision/orchestrator 骨架，仅扩 target_kind 白名单 + 各面 proposer 子类 + eval_runner + 专表 config_versions，**零重造**。
- **同类问题影响**：所有「带 TTL 缓存的运行时配置解析」（如 model_resolver、未来 agent_versions active 指针）都应遵循「DB SSOT + 代码常量兜底 + invalidate 强一致」三件套；所有「高频路径内嵌的低频状态查询」都应加短缓存。详见 [140 号调研](../research/self-evolution/140-experience-era-self-improvement.md) 与 [自进化 Agents Team 方案](../concepts/design/self-evolving-agents.md)。

---

<a id="I-155"></a>

## I-155：`longitudinal_recheck` handler 模块漏入 bootstrap 元组，dispatch 报 `not registered`（2026-07-03）

- **表因**：调度器任务「Evolution Longitudinal Recheck」（迁移 0085 seed，cron 每日 04:17）执行报 `handler_kind=longitudinal_recheck not registered`，写 failed `TaskExecution`；UI handler 下拉也不见 `Longitudinal Recheck`。
- **根因**：handler 模块 `engine/schedulers/handlers/longitudinal_recheck.py` 已存在且实现正确（`@register_handler("longitudinal_recheck")` + `register_descriptor(...)` 齐全），但 `_bootstrap_default_handlers()`（`handlers/__init__.py`）中的**硬编码 import 元组漏了 `"longitudinal_recheck"`**。该元组是触发各 handler 装饰器副作用的**唯一入口**——模块未被 import → 装饰器未执行 → `HANDLER_REGISTRY["longitudinal_recheck"]` 缺失 → `ScheduledTaskRegistry.dispatch()`（`registry.py:333-335`）查不到 handler 报 `not registered`。**测试盲区**：`test_scheduler_handlers.py::test_all_eight_handlers_registered` 仅断言「硬编码 8 个旧 handler 是 `HANDLER_REGISTRY` 的子集」，新增 handler 不在断言集、子集断言永远通过 → 缺陷静默过 CI。DB/前端均无误（seed 幂等正确；前端从 `GET /scheduler/handlers` 动态拉取 descriptor，无硬编码清单）。
- **处理方式**：① `_bootstrap_default_handlers` 元组在 `evolution_inspector` 后补 `longitudinal_recheck`（单行修复，import 链全 lazy 安全）。② 新增 `TestHandlerBootstrapCompleteness::test_every_handler_module_is_bootstrapped` AST 守门：`pkgutil.iter_modules` 扫 `handlers/` 目录，AST 解析每个模块的 `@register_handler(...)` 声明（覆盖字符串字面量 `"kind"` 与模块级常量 `KIND = "kind"` 两种形式——`pdf_fidelity_patrol` 即常量形式 `@register_handler(PATROL_HANDLER_KIND)`，纯正则会漏），断言 bootstrap 后全部 ∈ `HANDLER_REGISTRY`；测试自身**不** import handler 模块（否则掩盖元组缺漏）。③ 删除腐化的 `test_all_eight_handlers_registered`（名字说 eight、内容已过期两次，新守门严格更强）。④ docstring 改指针式（清单 SSOT = 元组本身 + `list_handlers()`，避免注释与代码二次分裂）。
- **后续防范**：① **「文件存在 ≠ 运行时注册」**：任何依赖装饰器副作用 + 显式 import 清单的注册模式（handler / route / plugin），新增模块必须同步入清单——本仓库已有 AST 守门兜底「漏入清单」子类。② **遗留隐患（本次 YAGNI 不修）**：bootstrap 第 189-192 行 `try/except Exception + logger.warning` **静默吞 import 异常**——若未来某 handler 顶层 import 失败，会重现「模块在清单里但 registry 仍缺」的同类症状，仅一条 `scheduler_handler_import_failed` warning 暴露。后续可：启动期对 `ImportError/ModuleNotFoundError` 直接 re-raise，或在守门测试加「bootstrap 未对任何模块打出 import_failed」断言。③ AST 守门比正则更鲁棒（对注释/格式免疫、能解析常量形式），类似「按约定扫描目录 + 解析声明」的回归测试应优先 AST。
- **同类问题影响**：所有「显式 import 清单 + 装饰器副作用注册」的子系统（当前 `engine/schedulers/handlers/` 是唯一一处；未来若 ADK faculty / tool / route 采纳同类模式同样适用）都应补「目录扫描 ↔ 清单 ↔ registry」三方一致性守门；新增模块时须区分三态：模块在磁盘 / 模块被 import / 装饰器副作用真正执行。

---

<a id="I-156"></a>

## I-156：审批弹窗 `ingest_paper`「批准」无效、无法关闭致流程卡死（2026-07-04）

- **表因**：Studio 页 `ingest_paper`「中风险」审批弹窗点「批准」无反应、弹窗无法关闭、整条对话卡死；无 error、无 toast、无「提交中」——典型 silent no-op（对齐 I-064 模式）。
- **根因**（复合式，指向同一架构缺陷——HITL 审批存活性被耦合到「工具内 30s 轮询竞速」，且清除 `pending_approvals` 的职责只存在于 happy-path 的 `consume_approval_response`）：① `ingest.py`/`paper.py` 审批门以**最多 30s** 轮询 `state.approval_responses`（`_APPROVAL_TIMEOUT_SECONDS=30.0` / `paper.py` 另有硬编码 `max_wait=30.0`），人类读完中风险请求 + JSON 参数再决策极易超 30s；② 超时后工具 `return failed` **但不清除 `pending_approvals[action_id]`** → run 结束 → NDJSON 流 `RUN_FINISHED` 终止（`ndjson-agent.ts`，终态无 resume）；③ 用户此时点批准 → `submit_approval_response` 端点只写 `approval_responses`、**不清 `pending_approvals`**，且已无存活工具 consume；④ 前端 `handleApprovalRespond` POST 后**既不 `scheduleSessionHydration` 回填、也无本地乐观关闭**（对照兄弟流程 `handleConfirmationFollowup` 提交后会 runAgent + hydration + loadSessions），即便回填服务端 `pending_approvals` 仍在；⑤ 弹窗无 ESC / 无遮罩 / 无关闭按钮，成为无法逃离的陷阱。关键机制：实时快照来自 reducer `hydrate_session`（非事件重放），`pending_approvals` 只经 `loadSessionDetail → adkEventsToSnapshot`（整字典浅合并）到达弹窗——**端点清除若无前端回填则完全无效**。
- **处理方式**（全栈最小分层修复，四层缺一不可）：**L1 端点权威清除**——`sessions_api.submit_approval_response` 在记录决策的**同一 `state_delta`** 内剔除 `pending_approvals[action_id]`（决策场景单一事实源清除点，与 run 是否存活无关）。**L2 前端乐观关闭 + 回填**——`home-body.tsx` 新增 `resolvedApprovalIds` 集合 + `visibleApprovals` 包裹 memo（从展示层剔除已决策/已延后项，弹窗立即关闭）；`handleApprovalRespond` 成功后加集合 + `scheduleSessionHydration` 对账 + toast，失败 toast + rethrow（保留 `approval-error` 供 retry，不乐观关闭）；切会话重置集合。**L3 超时兜底 + 常量统一**——`approval.py` 新增 `APPROVAL_WAIT_SECONDS=300`（人性化窗口，`asyncio.sleep` 挂起协程不冻结单 worker）/ `APPROVAL_POLL_INTERVAL` 常量 + `expire_approval(tool_context, action_id)` helper（幂等清两侧 dict），ingest/paper 超时/拒绝分支调用它清孤儿（ingest.py 以**别名导入** `as _APPROVAL_TIMEOUT_SECONDS` 保留既有 monkeypatch 目标）；超时/拒绝文案拆分（「审批超时未响应（已自动取消）」vs「用户已拒绝」）。**L4 硬门逃生舱**——`ApprovalDialog` 加 `onDismiss` + ESC handler + 「稍后」按钮，**仅本地延后关闭、绝不发送批准/拒绝**（ESC 映射为决策是安全漏洞）；home-body 既有 ESC 监听在弹窗可见时早返避免双监听竞争。`pending_approvals` 清除点恰好三处（端点 / `consume_approval_response` / `expire_approval`），不加第四处。
- **后续防范**：① **禁止 silent no-op**（承 I-064）——任何「看似可用却内部静默拒绝/无回填」的按钮必须补 toast/inline 反馈 + 乐观 UI；② **模态弹窗必须可逃生**——审批类硬门以「决策」为主关闭路径，但须额外提供 ESC/关闭的延后逃生，杜绝无法关闭的陷阱；③ **HITL 等待窗口须匹配人类决策时间**，30s 级轮询对人不友好，且「清除待审态」的职责不能只放在 happy-path——超时/拒绝收尾必须兜底清理，否则遗留孤儿态永久冻结 UI；④ **端点 state_delta 与前端回填是闭环**：服务端清除若无前端 hydration 触达则无效，新增「写回 state」的端点须确认前端有对应回填路径；⑤ 测试必须覆盖「弹窗关闭 / pending 清除」而非仅「回调被调用」——旧 `approval.test.tsx` 把 `onRespond` mock 成 resolve 却从不模拟后端清除，故漏检此卡死。
- **同类问题影响**：所有 HITL 门（`ui.confirmation` 确认流、未来的 approval 类工具）都应审视「决策是否有存活消费者 + 超时是否兜底清理 + 前端是否乐观关闭 + 是否可逃生」；所有「工具内轮询等待外部信号」的模式（approval / long-running tool）都应把清理职责从 happy-path 抽出为幂等收尾 helper。改动文件：`agents/approval.py`、`engine/sessions_api.py`、`agents/tools/ingest.py`、`agents/tools/paper.py`、`app/home-body.tsx`、`components/ui/ApprovalDialog.tsx` + 对应单测/集成测试。

---

<a id="I-157"></a>

## I-157：审批弹窗「关掉一个又顶一个」——LLM 重试死循环 + 选择器死代码 + Stop 缺失（2026-07-04，I-156 续）

- **表因**：I-156 修完「弹窗逻辑」并合并（PR #1043，实测「稍后」逐条 dismiss 确实生效），但用户**仍被困**——「无论点哪个按钮都关不掉」。实机用 React fiber + DOM 排查发现：弹窗逻辑本身没坏，**关掉一个、下一个立刻顶上来**，体感「关不掉」。
- **根因**（三层叠加，均非 I-156 覆盖范围；实时会话实证 `ingest_paper` 出现 **126 次** / 16 超时 / 7 拒绝 / 15 failed）：① **LLM 重试死循环**——工具在审批超时/被拒时返回 `{"status":"failed"}`，LLM 看到 `failed` → 「没成功，再试」→ 又触发审批门 → 新弹窗 → goto 1。InternalizationFaculty 指令只说 `failed → 转达 error`，**无「不要重试」约束**；`tool_context.state` 跨调用持久但**无任何 denial/cooldown 机制**可掐断重复弹窗。② **用户无法自救**——Composer 仅在 `isGenerating`（streaming/connecting）显示 Stop；审批待决时连接态是 `idle`/`blocked` → `isGenerating=false` → **Send 被禁用、又无 Stop**（`showStop = Boolean(isGenerating && onCancel)`）。③ **审批策略选择器压根没生效 + 自治 faculty 仍被门控**——前端 `ApprovalPolicySelector` 的 `forwardedProps.approval_policy` 在 BFF `buildStateDeltaFromForwardedProps`（`packages/agents-chat-core/src/server/state-delta.ts`）**被静默丢弃**（无对应 handler），工具永远读到 `None` → 默认 `per_tool` → 永远拦截，**用户即使选「never」也无效**；`faculty_bridge._drive` 用全新 session 调 ADK faculty（带 ingest_paper/ingest_to_corpus），同样默认 `per_tool` → 自治 faculty 调用无人审批 → 超时循环。**关键勘误**：Routine 主链路跑 Claude Code（`runner.py:255 ClaudeCodeService.invoke`），与 ADK 审批门正交；用户的死循环在 **studio 交互式 ADK Agent**，非 Routine runner。
- **处理方式**（三层治本，分别实施）：**Fix 1 断掉重试循环（denial 缓存 + 终结性 `blocked`）**——`approval.py` 新增 `APPROVAL_DENIAL_TTL_SECONDS=300` + `_stable_hash`（sha1 前 8 位，跨进程稳定）+ `record_approval_denial`/`was_recently_denied`（写/查 `state["approval_denials"][f"{tool}:{args_key}"]`，沿用整字典重赋值契约）；ingest.py（denial_key=`{corpus_id}:{text[:256] 哈希}`）/ paper.py（denial_key=`arxiv_id`）在 `should_request_approval` **前**先查缓存，命中直接返回 `{"status":"blocked",...}`、**不再调 `request_approval`**；超时/拒绝分支调用 `record_approval_denial` 并把返回从 `failed` 改为终结性 `blocked`；InternalizationFaculty 指令补 `blocked → 严禁重试，告知用户重新发起`。结构性把循环压到至多 1 次弹窗，**不依赖 LLM 自觉**。**Fix 2 Stop 按钮常驻 + 一键破局**——`Composer.tsx` 新增 `forceShowStop` prop，`showStop = Boolean((isGenerating || forceShowStop) && onCancel)`；`home-body.tsx` 传 `forceShowStop={blocked || 有待决审批}`；`handleCancelRun` 增强——除 `abortRun` 外，把所有 `pendingApprovals` 的 action_id 一并加入 `resolvedApprovalIds`（清空所有弹窗），即便 run 已结束的孤儿态也能即时逃生。**Fix 3 审批策略真正生效 + 自治 faculty 免门控**——3a：`state-delta.ts` 追加 `approval_policy` handler（合法 `{mode:"always"|"per_tool"|"never"}` 透传，非法 fail-soft），修复「选择器死代码」；3b：`faculty_bridge._drive` 在 `runner.run_async` 前用 `service.create_session(state={"approval_policy":{"mode":"never"}}, session_id=...)` 预创建 session，使自治 faculty 调用免审批门，失败降级不阻断主流程。
- **后续防范**：① **HITL 重试必须有结构性兜底**——不能只靠 LLM「看到不要重试」的自觉；任何「外部信号门控 + LLM 驱动」的工具，被拒/超时后应记 negative 决议，工具入口前置查缓存，命中即返终结结果。② **「失败」状态语义需区分可重试与不可重试**——`failed` 是 LLM 的「再试一次」信号；用户拒绝/超时这类**不可重试**的失败须用独立 status（`blocked`）+ 显式反重试文案。③ **前端 forwardedProps 与后端 state_delta 是契约**——新增前端控制项必须确认 BFF `buildStateDeltaFromForwardedProps` 有对应 handler，否则就是「选择器死代码」（UI 有反应、后端无效果）。④ **「自救按钮」的显示条件不能只看 streaming**——模态/阻塞陷阱下连接态常为 idle/blocked，Stop 须基于「有待决异步态」常驻，否则用户被禁用 UI 困死。⑤ **实机排查优先于源码推演**——本 issue 的「循环」结论来自实时 DOM/fiber 读 `pending_approvals` 多 action_id + innerText 计数 `ingest_paper` 126 次，源码侧无任何线索；复杂运行时态必须用浏览器实测验证假设。
- **同类问题影响**：所有「LLM + 外部门控」工具（approval / long-running / 外部 IO 等待）都应补「negative 决议缓存」掐断重试；所有前端 forwardedProps 字段都应核对 BFF state_delta 是否真透传；所有「禁用主按钮 + 异步态」的 UI 都应有常驻 Stop/逃生。改动文件：`agents/approval.py`、`agents/tools/ingest.py`、`agents/tools/paper.py`、`agents/faculties/internalization.py`、`engine/routine/faculty_bridge.py`、`packages/agents-chat-core/src/server/state-delta.ts`、`apps/negentropy-ui/components/ui/Composer.tsx`、`apps/negentropy-ui/app/home-body.tsx` + 对应单测（denial 缓存 / forceShowStop / state-delta 透传 / faculty_bridge 注入）。

---

<a id="I-158"></a>

## I-158：PDF 巡检状态仅在 Memory 标记，不精准 / 不可见 / 不可重试（2026-07-08）

- **表因**：「PDF Fidelity Patrol」对 PDF 文档做高保真自拟合巡检，但**巡检结果完全不存在于文档行**——文档级状态（`done|unfixable`）只以 `negentropy.memories` 表 `tag=pdf-fidelity-status` 标签行存在（无 `in_progress`），且 Memory 受衰减治理可被清理。由此：① Documents 列表无法展示「巡检状态 / 拟合分数」；② 已拟合（done）文档被永久跳过，无入口触发「二次深度巡检」；③ selector 依赖 Memory 标签跳过已完成文档，衰减后语义漂移、状态非与文档生命周期绑定的持久事实。
- **根因**：文档级聚合状态（巡检态）被错放在 Memory 标签（设计上承载可衰减的语义记忆），而非 `KnowledgeDocument` 主表的持久列——违反「单一事实源」：状态的可观测性（UI 展示）、可重试性（重置入口）、持久性（抗衰减）三个诉求都无法从 Memory 满足。
- **处理方式**（SSOT 迁移 + UI + 重置 API，详见 [PDF 巡检状态落库方案](pdf-fidelity-patrol-status.md)）：① **落库**——`KnowledgeDocument` 新增 `patrol_status`(NULL/in_progress/unfixable/done 四态)/`patrol_score`/`patrol_routine_id`/`patrol_updated_at` 列 + 索引（迁移 0092，含从 memories 回填存量状态）。② **写入路径 dual-write**——spawn 写 `in_progress`、终态 `_upsert_status` 写 done/unfixable、cancelled 双守卫回退 NULL；DB 列为权威读源，Memory TAG_STATUS 暂保留写入（Phase 2 deprecate），不破坏既有集成测试断言。③ **selector 迁移**——`_select_next_pending_doc` 把 `id NOT IN :skip` 换成 `patrol_status IS NULL`，`_has_running_patrol` 保持读 routines 表（防 in_progress 残留卡死全系统）。④ **「重置为未拟合」API**——`DocumentStorageService.reset_patrol_status`（保守策略：在跑 409 拒绝；取消终态 Routine 解除 selector NOT EXISTS 门；清列 + 清 Memory TAG_STATUS/TAG_UNFIXABLE）+ 双路由（corpus + 库文档）。⑤ **前端**——Documents 列表顺势由旧 `div+grid-cols-13`（全仓无定义、列宽靠隐式网格自适应的隐患表）重构为 `<table table-fixed> + <colgroup>` 黄金标准（修复隐患 + 合规 CLAUDE.md 表格规范），新增「巡检状态」列（`PatrolStatusBadge` 四态 + 分数，非 PDF 显示「—」）+ 「重置为未拟合」按钮（`useConfirmDialog` 确认 → `resetDocumentPatrol` → `listRefresh`，409 toast 提示）。
- **后续防范**：① **文档级聚合状态必须落主表持久列，不能放可衰减的 Memory 标签**——Memory 适合承载可衰减的语义/方法记忆（pattern/baseline/区域避让），不适合承载「文档是否已拟合」这类与文档生命周期绑定、需可观测可重试的事实状态。② **状态迁移须配 dual-write 过渡**——读侧先收敛到新 SSOT（降低风险），写侧暂保留旧路径，灰度观察后再 deprecate，避免一刀切破坏既有测试/调用方。③ **`:param::uuid` cast 会破坏 SQLAlchemy text() 的 bindparam 自动检测**（`::` 触发负向预查失败）——一律用 `CAST(:param AS uuid)`（同 0040 迁移既定范式）。④ **重置类操作要解除 selector 门**——仅清状态列不够，若 selector 有「NOT EXISTS 非 cancelled Routine」并发门，重置须同步把旧终态 Routine 标 cancelled，否则重置后仍被挡。⑤ **共享测试库（negentropy_test 不跨 session 清空）下 selector 测试须用「单 doc 视角门控判定」断言**——`ORDER BY ... LIMIT 1` 在累积数据下选中不确定（多次运行残留多份 created_at 相近的 pending 文档），flaky。
- **同类问题影响**：任何「把聚合状态错放 Memory / JSONB 标签」的设计都应审视是否需迁主表列（可观测 / 可重试 / 抗衰减诉求）；selector 的「ORDER BY LIMIT 1」类测试在共享库下统一改单 doc 判定。改动文件：`models/perception.py`、迁移 `0092`、`engine/routine/patrol_memory.py`、`engine/schedulers/handlers/pdf_fidelity_patrol.py`、`storage/service.py`、`knowledge/routes/documents.py`+`library.py`、`knowledge/schemas.py`+`_shared.py`；前端 `app/knowledge/documents/page.tsx`、`_components/PatrolStatusBadge.tsx`、`features/knowledge/utils/knowledge-api.ts`、BFF 两条 `reset-patrol/route.ts` + 46 个单测/集成测试。

---

<a id="I-159"></a>

## I-159：巡检态被「先 failed 后 cancelled」的 Routine 污染：succeeded/95 显示成 巡检失败·2（2026-07-08，I-158 续）

- **表因**：文档「Code as Agent Harness」（`2605.18747v1.pdf`）多次巡检、最近一次 `succeeded`/95，但 Documents 列「巡检状态」显示「巡检失败 · 2」。用户预期：以最后一次巡检结论为准 → 应显示「拟合成功 · 95」。
- **根因**（实机查 PG 定位，非推演）：该 doc 有 3 个巡检 Routine——① `cancelled`/95（`redrive_reset`）、② `succeeded`/95（success，真实拟合成功）、③ `cancelled`/2（`superseded_patrol`）。缺陷链：`_finalize_terminal_patrols` 按 **finalize 顺序 last-write-wins** 写列（不看 Routine 新旧/是否会被取消）；routine ③ 先以 `failed` 终态 finalize（best_score=2 → `unfixable/2`），**覆盖**了更早 routine ② 的 `done/95`；随后 `_collapse_superseded_patrols` 把 routine ③ 标 `cancelled`（`superseded_patrol`），但**取消时不回写巡检态**。于是列停留在 routine ③ 的 `unfixable/2`，迁移 0092 又从这条陈旧 Memory 回填了列。**核心：finalize 的写入顺序 ≠ Routine 的时间序，且 cancelled Routine 的污染写入不会被纠正。**
- **处理方式**（权威源切到 routines 表 + 每 tick 校正，详见 [方案 §3.1](pdf-fidelity-patrol-status.md)）：新增 `_reconcile_patrol_status(db)`，每 tick 在 `_collapse_superseded_patrols` 之后运行，以**每 doc 最新的非 cancelled 终态 Routine**（`succeeded`/`failed`，按 **`updated_at DESC`**）为权威重算列——`updated_at` 是终态达成时间、代表「最近一次巡检结论」（`created_at` 仅 spawn 时间，完成顺序与创建顺序相反时会误判）；`cancelled` = 被取代/放弃、非真实结论，故排除；`succeeded` 或 `best_score ≥ patrol_qualified_score_threshold` → `done`，否则 `unfixable`；**跳过有 `running`/`paused` Routine 的 doc**（spawn 写的 `in_progress` 是当前真实态，不可回退到旧终态）；幂等（仅变化时写）。迁移 `0093` 用同 SQL 在部署时一次性修复存量受污染数据。dry-run 验证：该 bug doc 的 winner = routine ②（`succeeded`/95）→ 校正为 `done/95`。
- **后续防范**：① **last-write-wins 的状态机须有「权威源校正」兜底**——当写入顺序（finalize 时序）与语义顺序（Routine 时间序/优先级）不一致、且有「事后作废」（collapse 取消）动作时，仅靠写入方维护状态必然漂移；须有一个以**权威事实表**（此处 routines）为源、按**语义优先级**（非 cancelled > cancelled、最新 > 旧）重算的 idempotent 校正步骤，定期或事件触发运行。② **「取消/作废」类操作必须回写其曾经污染的派生态**——collapse 取消一个已 finalize 写过状态的 Routine 时，若不纠正状态，该 Routine 的陈旧写入会永久残留；reconcile 兜底比「在取消点逐一回写」更鲁棒（取消路径多、易漏）。③ **状态语义须明确「cancelled 不算结论」**——巡检态以非 cancelled 终态为准；cancelled 是过程态（被取代/用户放弃），不应作为文档拟合结论。④ **排查须读真实数据**——本 issue 的「routine ③ 先 failed 后 cancelled」结论来自直接查 PG 的 routines（status/best_score/termination_reason/created_at）+ 列值 + Memory，源码推演无线索。
- **同类问题影响**：任何「派生态由多源写入 + 事后作废」的状态机（如多 Routine 聚合态、多 attempt 任务态）都应审视是否需 reconcile 兜底；selector 已读列（`patrol_status IS NULL`），校正后 done/95 仍被正确排除（done ≠ NULL），二次巡检须用户「重置为未拟合」。改动文件：`engine/schedulers/handlers/pdf_fidelity_patrol.py`（`_reconcile_patrol_status` + tick 调用）、迁移 `0093`、方案文档 §3.1/§7 + 2 个集成测试。

---

<a id="I-160"></a>

## I-160：Perceives CI「Security Audit」因新增 `urlopen` 触发 bandit B310 未豁免致 job 红灯（2026-07-20）

- **表因**：[GitHub Actions Run 29731468489](https://github.com/ThreeFish-AI/negentropy/actions/runs/29731468489)（`Perceives CI`，PR #1092）**`Security Audit` job 失败**——`Run bandit security scan` 步骤 exit 1（`Process completed with exit code 1.`），并连带跳过后续 `pip-audit` 步骤；其余 6 个 job（Test×3 / Lint & Type Check / Build Package）全绿。注意与 [I-092](#I-092) 区分：I-092 是 `pip-audit` 的依赖漏洞（PYSEC/CVE），本条是 `bandit` 的源码 SAST（B310），二者独立。
- **根因**：PR #1092 新增巡检验证器 `apps/negentropy-perceives/src/negentropy/perceives/tools/patrol_verify_fidelity.py` 有两处 `urllib.request.urlopen(...)`（第 38、55 行），被 bandit 标记为 **B310**（`Audit url open for permitted schemes`，Severity=Medium / Confidence=High，CWE-22）。CI bandit 步骤第二次调用 `uv run bandit -r src/negentropy/perceives/`（无 `|| true`），bandit 对任何 Medium+ **未豁免**发现返回退出码 1。全仓无 `[tool.bandit]` 配置，安全闸门完全依赖**逐行 `# nosec BXXX` + 理由注释**这一既有约定（perceives 包内彼时已有 54 处 `# nosec`），新文件遗漏了对这两处的豁免。
- **处理方式**：在两处 `urlopen` 调用行（bandit 报告的确切行号）追加 `# nosec B310` + 中文理由——URL 均由内部代码基于**受信 CLI 参数 `--backend`**（默认 `http://127.0.0.1:3292`，由 Routine 配置注入、非终端用户输入）拼接，B310 所虑的 `file:/`／自定义 scheme 攻击面在此不可达。B310 是纯 AST 黑名单检测，**运行时加 scheme 守卫无法消除静态发现**，故只能以 `# nosec` 豁免（否决了「全局 skip B310 / `|| true`」等弱化闸门的方案）。零运行时行为变更。本地 `uv run bandit -r src/negentropy/perceives/` 退出码 0、`Medium: 0`、`#nosec` 豁免数 58→60；最终以 CI `Security Audit` 转绿为准。
- **后续防范**：① **新增 `urlopen`/`urlretrieve` 等 B310 家族调用必须同步附 `# nosec B310` + 理由**——在无 `[tool.bandit]` 配置、闸门依赖逐行豁免的仓库里，任何未豁免的 Medium+ 发现都会红灯；`# nosec` 注释须落在 bandit 报告的**确切行号**（多行调用取起始行）。② URL 拼接优先约束受信来源（内部常量 / 配置注入），把「豁免理由真实可辩护」作为提交前自检项。③ **routine 自动生成的 PR 若引入新第三方/标准库调用，须过一遍 SAST 闸门**——本文件由 pdf-fidelity-patrol routine 产出，生成侧无 bandit 意识，人工兜底不可省。
- **同类问题影响**：所有 perceives 内经 `urllib`/`subprocess`/`random` 等 bandit 黑名单 API 的新代码，均须遵循逐行 `# nosec` + 理由约定；其它子应用若同样无 `[tool.bandit]` 配置，须比照办理。改动文件：`apps/negentropy-perceives/src/negentropy/perceives/tools/patrol_verify_fidelity.py`（+2 行注释）。
- **连带效应（bandit 放行后暴露 pip-audit）**：本次 bandit 转绿后，同 `Security Audit` job 的 `pip-audit` 步骤首次得以执行，暴露 15 条既存依赖 advisory（advisory DB 增补，非本 PR 引入）。该 pip-audit 复发按其归属统一记于 [I-092 的 2026-07-20 复发增补](#I-092)（升级 4 包 + ignore transformers/setuptools 各 1 条），同 PR #1093 一并处理，避免同 Issue 多处维护。

---

<a id="I-161"></a>

## I-161：科普视频管线配置漂移：分集 README 复现命令与推荐位分叉，照跑即作废整集声纹缓存（2026-08-19）

- **表因**：三集 README 的复现命令写 `--style passionate --ref …/me-1.wav`，而 [VOICE-CLONING.md](https://github.com/ThreeFish-AI/vibe-video/blob/main/pipeline/VOICE-CLONING.md) §5 推荐位已迁至 `sunny`/`sunny-steady` + `me-bright.wav`（PR #1107）——文档间口径分叉且无任何机制提示。
- **根因**：**无分集声明式配置**。可执行参数以复制粘贴形式散落三份 README，推荐位一迁移，旧命令全部变成「合法但错误」——`{id}.mp3` 单槽位 + 摘要含 style/ref_sha1（tts.py `digest_indextts`），照旧命令跑会把整集克隆音频静默改写成 deprecated 风格（179–228 句、数小时级返工）。
- **处理方式**：① 每集新增 `pipeline.toml`（episode/narration/tts/render 四节）作为可执行参数唯一来源，README 只留 `pipeline.py tts` 一行；② `pipeline.py` 编排入口从配置装配参数并自动带 `--expect-ref-sha1` 指纹硬校验；③ 新增 `.engine` 音色签名标记 + `--allow-voice-switch` 显式放行（含 `--plan` 路径前置，排期阶段即拦截误重录）；④ `refs.py` + `voices/refs.toml` 指纹清单（只存哈希与生成参数，.gitignore 白名单例外放行）。见 [pipeline README](https://github.com/ThreeFish-AI/vibe-video/blob/main/pipeline/README.md)。
- **后续防范**：**可执行参数不落散文文档，文档只引用配置**。任何「文档里手写命令行参数」的流水线都有同款漂移面；评审时见到 README/文档内联长命令行（含风格/样本/版本等会变参数）应要求收敛到声明式配置。
- **同类影响与注意**：本类漂移在「推荐位会迁移」的领域（模型档位、样本、API 版本）必然复发；修复时务必同时上「拦截层」（签名/指纹硬失败）而不只改文档——文档改对了，下一次迁移照样分叉。

---

<a id="I-162"></a>

## I-162：站点数字取自未水合 HTML 源码，把占位符写进口播（111 vs 331）（2026-08-19）

- **表因**：第一集口播 p6-13a 说配套仓库「收录了**一百一十一篇**论文」、p6-13b 九章含「工具」「定义」两章——与真实数据（331 篇/330 唯一 id；九章为 引言/Harness/技能/记忆/环境/RL 与持续学习/元进化/评测/安全）不符。
- **根因**：官方站点 `index.html:57` 的 `<dt id="stat-papers">111</dt>` 是**未水合占位符**，`app.js:333` 实际执行 `els.statPapers.textContent = String(papers.length)`（真实访客看到 331）；上一轮信源补充把 **HTML 源码当渲染结果读**，占位数字进入口播；九章清单则是基于占位数字的**推断**而非站点原文（`data/manuscript.json` 的 chapterOrder 才是权威）。旁证：`DEV_LOG.md` 明写 "331-paper data set unchanged"、`index.html` 加载 `papers.js?v=links-331`。取证链见 [paper-notes.md](../../apps/negentropy-influence/episodes/self-evolution/experience-era-agents/research/paper-notes.md)「2026-08 v3 重读校准」节。
- **处理方式**：口播改「三百多篇」约数 + 画面标精确值 331 与取数日期（活数据说死数字到发布必陈旧）；paper-notes 记全取证链；九章按章序用片中已教过的词重写。
- **后续防范**：**站点数字只能取自数据文件（JSON/CSV 端点）或水合后 DOM，绝不取 HTML 源码**；静态抓取（curl/gh api/wget）拿到的一切统计数字都应视为占位符直至与数据文件互证。同批连带教训：正文引用年份 ≠ 事件纪年（ClawHavoc [Jiang et al., 2026b] 是引用年）；统计单位口径以原文为准（>90% 的单位是 trials 不是场景）。
- **同类影响与注意**：凡「官方工程站点信源补充」（skills/01 规范）都适用；提取数字时优先找 `/data/*.json` 类端点或页面脚本里的赋值语句。

---

<a id="I-163"></a>

## I-163：tts.py 漏写 --engine indextts 会静默用预置音色覆写整集克隆音频（2026-08-19）

- **表因**：`tts.py` 对克隆专属参数（--ref/--style 等）在 edge 引擎下只打 stderr「提示后忽略」并照常合成。
- **根因**：`{id}.mp3` 单槽位 + 摘要不含引擎标识——换引擎=每句摘要都「合法地」变了，逐句 sidecar 察觉不到「整集正在被换音色」；且硬化不对称：`--plan` 路径已按同一危害论证改为硬失败（tts.py:605-612 注释写明），**合成路径漏了同样的处理**。
- **处理方式**：带值克隆参数（--ref/--style/--lang/--emo-*/--duration-factor/--num-beams/--steady）在 edge 下 `parser.error` 硬失败（典型手型=「照抄文档打了 --ref/--style 却丢了 --engine」）；`.engine` 音色签名标记作第二层（覆盖「一个参数都没打」的场景），不一致须 `--allow-voice-switch`。测试 `test_engine_guard.py` 六个用例锁定行为。
- **后续防范**：**破坏性默认值必须硬失败而非提示**——静默降级的输出会覆盖唯一产物槽位时尤甚；修一处同类风险要横向扫全部入口（plan/合成/编排三层当时只硬化了一层）。

---

<a id="I-164"></a>

## I-164：逐字稿「数字与汉字间加空格」的排版约定击穿中文归一化的年份规则，8 句成片读成「两千零二十六年」（2026-08-20）

- **表因**：已上线三集共 **8 句**年份读错——`2025 年` 被念成「两千零二十五年」而非「二零二五年」，`1966 年` 念成「一千九百六十六年」而非「一九六六年」。命中句：EP1 `p0-01`/`p0-11`、EP2 `p0-01`/`p0-12`/`p5-15`/`p5-22`、EP3 `p0-16`/`p2-06`。
- **根因**：**「排版约定 × TN 规则」的隐式耦合**，而非任何一方单独的缺陷。逐字稿有「数字与汉字之间加空格」的排版习惯（`88 页`/`15 分钟`/`16.2 个百分点`），这一约定对绝大多数场景无害；但 macOS 上实际的中文归一化引擎是 **wetext**（`~/tools/index-tts/indextts/utils/front.py:116-142` 按 platform 分叉，Linux 才走 `tn.chinese.normalizer`），其 date/year 规则要求**数字与「年」字面相邻**，插入空格后该规则失配、回落到 cardinal（基数）读法。实测空格敏感性矩阵里**只有 4 位年份这一条被击穿**：`6 月`/`20 日`/`88 页`/`47.6%`/`第 3 章`/`1.2 节`/`0.5~1.0 秒`/`9:30` 加不加空格结果一致且全部正确。另注：中文**不走** NeMo（`infer_v2_5.py:703-707` 是 if/elif，只有 ja/es 走 `nemo_tn`），此前若按 NeMo 排查等于查一条死路径。
- **处理方式**：① 三集 `narration.md`（唯一维护处）共 8 句去掉数字与「年」之间的空格，重跑 `build_narration.py`；② `check_script.py` 新增 `READING_TRAPS` 成门，把**实测确认会读错**的 7 类写法固化为 FAIL/WARN（4 位年份带空格、三段版本号 `2.5.1`→「二.五点一」、连字符区间 `3-5 倍`→「三减五倍」、`±3%`→「百分之正负三」、`10x`→「十x」、整句无汉字→路由到英文归一化、`1080P`→「一千零八十P」WARN）；③ 每条规则都在 `test_check_script.py` 里配正反例，**反例组同等重要**——本轮调研初稿把 `0.5~1.0 秒` 与 `9:30` 也列为错误，实测证明它们其实正确（`零点五到一点零秒`/`九点三十分`），凭直觉扩大清单会造成误伤。
- **后续防范**：**给外部引擎的文本，任何排版约定都要过一遍该引擎的真实行为探针，不能凭直觉列禁写清单**。归一化是**幂等**的（预写成汉字读法后再过一遍结果不变），故此类修复可逐句增量做、无需一次性全量改写、也不需要关 `text_normalization` 开关（关掉反而会丢失 `%`/小数/量词这些**已经正确**的能力）。加规则前先跑探针拿到「错读证据」，再把证据写进规则消息里——`READING_TRAPS` 的每条 message 都带实测输出。
- **同类问题影响与注意**：① 生产若迁 Linux，归一化引擎换成 `tn.chinese.normalizer`，**必须在 Linux 上重跑同一组空格矩阵**确认行为一致；② 修复会改写这 8 句音频（每处少 2–3 个音节、约 −0.4~0.7 s），**牵动 beat 时长与片尾渐黑窗口**（同族踩坑：渐黑窗口须用 beat 时长而非末句时长），故重合成须按集排期、`pipeline.py tts --plan` 确认只有这几句 miss、重渲后 `qa_frames.py --last-n 6 --check` 复检尾幕；③ 本轮同时发现上游有一整套发音标注能力（`<行|HANG2>`）可治多音字，已接通并成门，见 [INDEXTTS-2.5-ADVANCED.md](https://github.com/ThreeFish-AI/vibe-video/blob/main/pipeline/INDEXTTS-2.5-ADVANCED.md) 与 [PRON-GLOSSARY.md](https://github.com/ThreeFish-AI/vibe-video/blob/main/pipeline/PRON-GLOSSARY.md)。

---

<a id="I-165"></a>

## I-165：站点标注的规模数字与固定提交实测复算不一致（102/135/180/232 vs 141/191/241/255）（2026-08-21）

- **表因**：制作《拆开 Claude Code》时，课程站点四章各自标注 `102 / 135 / 180 / 232 LOC`。按 [I-162](#I-162) 的教训先验证「是否未水合」——结论是**站点为 SSG 预渲染，数字同时出现在可见文本与框架载荷中，不存在占位符问题**。但把同一批文件按固定提交拉下来实测，四章 `code.py` 是 `141 / 191 / 241 / 255` 行（`wc -l`），「非空非注释」口径是 `106 / 145 / 181 / 203`——**没有任何一种口径能同时对上那四个数**（s04 尤其致命：站点声称 232，而实测非空行只有 213，比声称值还少）。
- **根因**：**这是与 I-162 不同的失效模式**。162 是「取数姿势错」（读了未水合的 DOM），本例是「**信源自身的数字已相对其代码陈旧**」——站点数字应为某个早期提交上的统计，而课程仓库持续演进（本次固定的 `f9e8b28` 与站点文案不同步）。一个「取数姿势完全正确」的流程照样会把陈旧数字搬进口播，因为**页面上的数字与页面旁边的代码本来就不是同一时刻的产物**。
- **处理方式**：
  1. 口播**只说趋势不说绝对值**（「从一百四十行出头长到两百五十多行」），画面角标给**我方实测值 + 口径名 + 固定提交号 + 取数日期**；
  2. 事实源 `research/source-notes.md` 增「站点与仓库分歧清单」大节，逐条记录分歧点/两轨说法/处置，本条列为第 3 项；
  3. 新增 `source_ledger.py`：`repo` 类信源强制 URL 含 commit sha 且 raw 指纹漂移即 FAIL，`site` 类只比归一正文、漂移报 WARN，把「信源陈旧可发现」变成机器门。
- **后续防范**：
  1. **凡引用他方标注的规模数字（行数/条目数/参数量），必须在固定版本上自己复算一遍，并写明口径**；复算不上就降级为趋势表述——「复算不出」本身就是「该数字已陈旧」的证据，不是自己算错了。
  2. **散文与代码的新鲜度要分别评估**：同一个信源的不同部分（文案 / 代码 / 图）改版节奏不同，不能因为「取自同一个站点」就认为同龄。
  3. 双轨取证（站点叙事 + 仓库固定提交）应作为**文档/代码型选题的默认姿势**，规格见 [skills/01-source-extraction.md](https://github.com/ThreeFish-AI/vibe-video/blob/main/pipeline/skills/01-source-extraction.md) B 型大节。

---

<a id="I-166"></a>

## I-166：`ERR_PNPM_IGNORED_BUILDS` 在 esbuild 上是无害噪声——不要为消音改动跨集冻结文件（2026-08-21）

- **表因**：新建 `apps/negentropy-influence/episodes/claude-code-explained-video/video` 后首次 `pnpm install --ignore-workspace`（pnpm 11.17.0）报 `[WARN] The "pnpm" field in package.json is no longer read` + `[ERR_PNPM_IGNORED_BUILDS] Ignored build scripts: esbuild@0.28.1`，与 [I-076](#I-076) 同源（四集视频工程的 `package.json#pnpm.onlyBuiltDependencies` 都是 v10 写法）。
- **误判与纠正**：起初判定为「首个卡点」，依次尝试 `.npmrc` 的 `only-built-dependencies[]=esbuild`（v11 不读）、`--allow-build` 旗标（11.17 无此旗标）、本地 `pnpm-workspace.yaml` + `allowBuilds`（能消掉报错，但需去掉 `ignore-workspace=true`，否则连本目录的 workspace 文件一起被忽略）。**随后做端到端验证才发现方向错了**：旧写法下 `@esbuild/darwin-arm64` 平台包与二进制**本来就落地**（它是 optionalDependency，不依赖 postinstall），`esbuild.transform()` 正常、既有集 `remotion bundle` 跑到 100% 并产出 `build/`。
- **根因**：`ERR_PNPM_IGNORED_BUILDS` 只表示「postinstall 被跳过」，**不等于「依赖不可用」**。是否有害取决于该包的 postinstall 是否**承载功能**：esbuild 的 postinstall 只做校验/链接，平台二进制走 optionalDependencies 分发，故跳过无实际后果；而 I-076 里的 `sharp` / `unrs-resolver` 才是真正依赖 postinstall 的。
- **处理方式**：**撤销全部修改**，把 `.npmrc` 恢复到与另外三集逐字节一致（md5 四集相同），只在 [pipeline/README.md](https://github.com/ThreeFish-AI/vibe-video/blob/main/pipeline/README.md) 新集脚手架清单里留一条说明：这条提示已实测无害、刻意不消音。
- **后续防范**：
  1. **报错不等于故障——先做端到端验证再动手修**。为消掉一条无害提示而改动「A 档跨集冻结文件」，代价是给隔离基线引入一处纯噪声差异，比那条提示本身更贵。
  2. 判据可复用：遇 `ERR_PNPM_IGNORED_BUILDS`，先查该包的平台二进制是否走 optionalDependencies（走 = 大概率无害），再查功能是否真的可用（`require` + 实际调用 + 端到端构建）。
  3. 与 I-076 的边界：**应用工程**（negentropy-ui/wiki，含 sharp 等真需 postinstall 的依赖）必须按 v11 迁移；**视频工程**（只有 esbuild）无需迁移。

---

<a id="I-167"></a>

## I-167：半透明字幕底使「亮列连通段」侵入判据整片假报（500+ 条 WARN，画面实际干净）（2026-08-21）

- **表因**：《拆开 Claude Code》草渲后首跑 `qa_frames.py --check`，七幕共刷出 500+ 条 `WARN … 角标/图形侵入 bottom≥160px 安全区`；逐帧目检（含标题卡帧、真值表帧、信源卡帧）画面**完全干净**，字幕带内除字幕本身别无他物。
- **根因**：判据与被测对象的**渲染实现不匹配**。旧判据的模型是「字幕框是一块实心亮矩形，取字幕带内最宽亮列连通段即为字幕框，其余亮段即侵入物」；而 `Subtitle.tsx` 的框底是**半透明** `rgba(6, 8, 12, 0.68)` 压在 `#0E1116` 上，实测灰度仅 **≈0.10–0.14**，远低于文字笔画阈值 `TEXT_BRIGHTNESS = 0.45`。于是用 0.45 找框时，框底根本不达阈值，**每个汉字各成一段**（实测：一条 14 字字幕切出 14 段，"最宽段" 仅 20px），字幕于是把自己的每个字都举报成「侵入物」。
- **误修一轮（值得记下）**：先试「两级阈值」——低阈值找框、高阈值找侵入物。仍不稳：阈值放到 0.09 时抗锯齿把框切成 8 段；放宽到能连成一片时又与页面底色（0.045）区分不开。**症状是「参数怎么调都不对」，这类症状通常说明判据的模型错了，不是参数错了。**
- **处理方式**：改用**几何法**——字幕框高度是已知量（`Subtitle.tsx` 的 `marginBottom 54` + 上下 `padding` 各 12 共 24 + 行高 `fontSize(≤44)×1.35 = 59.4`，即框顶距画底 137.4；墨水顶实测 ≈118，故检查线取 `SUBTITLE_BOX_H_PX = 132`——落在框顶之下、墨水顶之上，窄带下缘只探进框顶那段无墨水的 padding），故只检查框**上方**那条窄带（`y ∈ [H-160, H-132)`）内有无宽度 ≥24px 的亮块。这正是「角标是否压进字幕安全区」的原始问题，与 skills/06「角标 `bottom ≥ 150`」是同一口径，且**没有任何亮度阈值自由度**，不受字幕底透明度影响。复跑：FAIL 0、WARN 由 500+ 降到 2 条，两条均为刻意设计（画面凝住 / 信源卡停留）。
- **后续防范**：
  1. **视觉判据必须与渲染实现对账**，不能凭「看起来应该是这样」写。写判据前先把目标元素的 CSS/几何拉出来（本例只要看一眼 `background: rgba(...,0.68)` 就能避开整轮弯路）。
  2. **优先用几何量而非亮度阈值**：几何量（尺寸、边距、行高）来自代码常量、可推导、零自由度；亮度阈值是经验值，会随配色/透明度/抗锯齿漂移。
  3. **假报的成本不低于漏报**：500+ 条 WARN 会让「FAIL 0 · WARN N」这行输出彻底失去信噪比，实际等于关掉了这项检查。判据上线前应在**一帧已知干净**的画面上验证「零报警」。
  4. 测试要锁死真实形态：本次同时修了 `test_intrusion_warns` 的合成帧几何（旧 fixture 把侵入物画在框占位区内，本身就不符合真实形态、因此从未真正测到这条判据），并新增半透明字幕底的回归用例。

---

<a id="I-168"></a>

## I-168：`qa_frames --scene` 单值 store 使「多幕体检」静默只查末幕，`FAIL 0` 与全幕通过不可区分（2026-08-22）

- **表因**：《Claude Code 通俗全解》EP2 交付前跑「七幕抽帧体检」，命令写成
  `--scene P0 --scene P1 … --scene P6 --check`，输出 `FAIL 0 · WARN 1`，据此判定七幕全过并写入交付表。
  复核时发现抽出的帧全部是 `p6-*`：argparse 的 `--scene` 是**单值 store**，重复传参**静默只留最后一个**。
- **根因**：`FAIL 0` 这行输出**不携带检查面信息**——查一幕和查七幕的成功输出逐字相同。
  于是「检查面被静默缩小」在验收环节完全不可观测，而人对「命令里写了七个 flag」有天然的完成错觉。
  这与 [I-163](#I-163) 同族（破坏性默认必须硬失败）的镜像面：**静默缩小检查面**比静默破坏产物更隐蔽，
  因为前者的失败形态就是「一切正常」。
- **处置**：① `--scene` 改 `action="append"`；② 多幕抽样按**各幕自身**句数定步长再拼接
  （若用合并后的总数算 `[::N]`，句少的幕会被整幕跨过——同族的第二个静默漏检面）；
  ③ `pipeline.py qa --scene` 同步改 append 并按幕逐个转发；④ 补两条回归用例（声明面必须是
  `_AppendAction`、短幕必须有帧被抽到）；⑤ 用修复后的命令重跑 EP2 七幕，实测 **P0 与 P6 各 1 WARN、其余五幕 0**
  ——原结论（FAIL 0）成立但**当时的证据不足以支撑它**。
- **后续防范**：
  1. **凡「可重复传的选择器」一律 `action="append"`**，不要依赖调用方只传一次；单值 store 的重复传是
     语言层的静默丢弃，评审时看不出来。
  2. **成功输出必须自带检查面**：`FAIL 0` 之类的判定行应同时打印「查了什么」（本次已由 `--scene` 累积后
     的帧清单隐式满足；更强的做法是把幕列表打进那一行）。判定行不带范围，等于把「是否真的查过」交给记忆。
  3. **交付表里的 QA 结论要能被命令原样复现**：本轮结论正确纯属幸运（末幕恰好含唯一的设计性 WARN），
     若漏检的是中间幕的真实缺陷，就会带着「FAIL 0」发布。
- **同类问题影响**：任何「多目标 flag + 汇总判定」的工具都有这个面（`--check-theme` 系列、
  未来的批量取证 `--episode`）。识别方法：把 flag 传两遍，看输出是否变化——不变就是静默丢弃。

---

<a id="I-169"></a>

## I-169：TTS 长跑的 s/char 漂移到 1.5× 却无热告警——负载竞争与热节流是两种因，判据不可混用（2026-08-22）

- **表因**：《Claude Code 通俗全解》EP3 配音长跑中，`tts_progress.py` 报 `1.40×→1.49× > 1.2×`
  并给出「机器疑似被并行任务压热，暂停闲置负载 20 分钟」的处置建议。按建议停掉同机的 Remotion 渲染后，
  比值**没有回落**（1.40 → 1.47），若照原文案继续走就会升级为「中止长跑、验证环境」。
- **根因**：两件事被同一句话概括了——
  ① **CPU 竞争**：`sysctl -n vm.loadavg` 实测 10+（编辑器 + 会话 + 浏览器 + TTS），
  `pmset -g therm` **零告警**。慢是排队慢，**产物无损**，正确处置是「重排期或停掉别的活」；
  ② **热节流**：负载不高却仍慢、或有热告警。那才需要中止并按
  [INDEXTTS-2.5-ADVANCED §6.5](https://github.com/ThreeFish-AI/vibe-video/blob/main/pipeline/INDEXTTS-2.5-ADVANCED.md) 验证环境。
  更根本的一点：**基线 1.868 s/char 取自机器空闲时的长跑**——分母的前置条件没写在判据旁边，
  于是「日常有人用这台机器」这种常态被读成了异常。
- **处置**：`tts_progress.py` 的越阈文案改为**先分因后处置**（打印 loadavg / therm 两条自检指令与两条分支结论）；
  基线常量旁补注「分母是空闲态」与本次实测（1.4–1.5× / loadavg 10+ / 无热告警 = 竞争）。
  同时修一处纪律违反：渲染队列曾与 TTS 同机并跑（把比值从 ~1.0× 推到 1.40×），队列改为
  **每集渲染前等 TTS 进程消失 + 冷却 3 分钟**。
- **后续防范**：
  1. **性能判据必须带上分母的前置条件**。「1.868 s/char」这类基线在文档里是死数字，
     在判据旁边必须写清它是在什么条件下测的，否则常态会被误判为故障。
  2. **越阈提示要给分因动作，不要直接给结论**。同一个「慢」至少有竞争/节流/参数变更三种因，
     文案直接断言其中一种，会把排查引向错误方向（本轮就照着错方向停了渲染，虽然那一步本身该做）。
  3. **不可逆动作（中止长跑）的门槛要更高**：逐句缓存让「中止」代价很低，但重排期的人力代价不低；
     判据应先穷尽零代价的自检（两条 shell 命令）再谈中止。
- **同类问题影响**：任何「拿历史实测当基线」的监视器都有这个面（渲染耗时、测试套件时长、
  巡检轮次时长）。识别方法：问一句「这个基线是在什么负载下测的」——答不出来就说明判据缺前置条件。

---

<a id="I-170"></a>

## I-170：抽帧体检对「入场瞬态」结构性失明——落位态干净的越界能整段逃过 `--check`（2026-08-22）

- **表因**：EP1 P6 的 6-A「挂件卡咬合上环」交付后复审，抽 `out/final.mp4` 第 24666 帧发现
  「闸门」卡下半连同副标题「守着底线」被字幕条切掉。而该幕的终渲抽帧结论是 **FAIL 0 · WARN 1**，
  WARN 1 还是别处刻意的静止帧——这条侵入完全没被报出来。
- **根因**：卡片沿径向自 `px = 1.6` 倍半径滑入，起点中心 y ≈ 1013、下沿 ≈ 1047，直到
  `t ≈ 0.66`（约 10 帧 / 0.33 秒）才升出 y=930 红线；**落位态 y ≈ 836 是干净的**。
  `qa_frames --scene Pn` 每幕按句均匀抽 ~8 帧，一句一帧的粒度下，句首这 10 帧几乎不可能被抽中。
  与 [I-168](#I-168) 是同一族的第三个面：168 是**检查面**被静默缩小（查了一幕当七幕），
  这里是**采样密度**天然覆盖不到亚秒瞬态——判据本身正确，但它只对被抽到的那几帧成立。
- **处置**：① 入场起步倍率不再写死，改为按「卡片下沿贴住字幕安全带上沿」逐卡反算封顶
  （`SAFE_TOP_Y = 1080 - 160`，与 `qa_frames.py` 的 `SUBTITLE_BAND_PX` 同口径；向上入场的两张
  卡 `sin < 0` 不受限、仍走完整行程）；② 重渲 EP1 终片并抽同一帧对照。
- **后续防范**：
  1. **运动的边界应当由代码约束，而不是由抽帧发现**。凡是「元素从画外/远处滑入」的动效，
     入场极值位置要和落位一样受安全区约束——把安全带常数写进场景代码里反算，比事后抽帧便宜得多。
  2. **`FAIL 0` 的适用范围是「被抽到的帧」**，不是整幕。交付表引用抽帧结论时，说清抽了多少帧；
     对含滑入/飞入动效的幕，额外抽「动效起始后 3–8 帧」这一档。
  3. 与 [I-168](#I-168) 防范 2 合看：判定行不带范围（检查面 + 采样密度），
     就等于把「是否真的查过」交给记忆。
- **同类问题影响**：所有含入场/退场位移的场景组件。识别方法：把动效进度 `t` 代 0 而不是 1，
  手算元素包围盒——极值位置越界与否是纯几何题，不必等渲染。

---

<a id="I-171"></a>

## I-171：四集交付时长统一短 2.19 秒——数字取自非复算口径，且被抄到四个地方（2026-08-22）

- **表因**：《Claude Code 通俗全解》EP2–EP5 的交付时长登记为 13:11.81 / 13:12.26 / 13:06.71 /
  13:01.08，实测 `ffprobe` 分别是 13:14.00 / 13:14.47 / 13:08.90 / 13:03.27，**四集恒差 2.19 秒**。
- **根因**：这四个数不是用 `total_duration_in_frames(narration.json, timing.json)` 复算的
  （复算值与 `ffprobe` 逐帧吻合），恒定偏差指向「取了音轨末点而非含 `tailSec` 的片尾」。
  EP1 的 14:14.73 因为在 README 里显式写了复算式而正确——**有复算式的那一集对了，靠抄的四集全错**。
  第二个面是登记面：同一个数字散在 `series.json` / `series.md` / 各集 README / CHANGELOG 四处，
  一次抄错就四处皆错，而没有任何门校对它们。
- **处置**：四集四处全部按复算值回填，并在 `series.json` 的 statusNote 与各集 README 里
  **把复算式与帧数一起写下**（`= 23820 帧 @30fps = 794.00s`），让后来者能一眼复现而不是重新测量。
  顺带统一了容量单位口径：planning/memory 原按 MiB 写、其余按 MB，现统一为 MB（10⁶）。
- **后续防范**：
  1. **交付数字必须带复算式，且复算式要用仓内已有的纯函数**。写「13:11.81」是断言，
     写「23820 帧 @30fps = 794.00s」是可执行的证据——后者错不了，因为它能被一行命令验证。
  2. **同一事实不要在四个地方各写一遍**。`series.json` 是机读 SSOT，其余三处应引用它；
     在没有机器执法之前，至少让复算式跟着数字走，使不一致可被就地发现。
  3. 可加门：`check_series.py` 增一条规则，把 `statusNote` 中的时长与
     `total_duration_in_frames` 复算值互校（数据都在仓内，纯离线、零网络）。
- **同类问题影响**：所有「从工具输出里眼读一个数、再抄进交付表」的环节（文件大小、句数、cue 数、
  字数）。识别方法：问「这个数能用一条命令重算出来吗」——不能，就说明它是记忆而不是证据。

---

<a id="I-172"></a>

## I-172：`pipeline.py --series` 扇出丢弃子命令 flag——检查面被静默缩小的第四个面（2026-08-22）

- **表因**：`pipeline.py --series claude-code-explained check --check-scenes` 里 argparse 正常解析了
  `--check-scenes`，但 `fanout()` 拼子进程命令时只写了 `--project <root>` 与 `cmd`，五集全部按**不带**
  该 flag 的窄检查跑完；扇出汇总照样逐集打 `✅`，输出与「全集全项通过」逐字不可区分。
- **根因**：转发面是**第二个声明面**。子命令的 flag 由 argparse 声明一次，扇出又要把它重建一次；
  只要重建面漏一项，失败形态就是「一切正常」。这与 [I-168](#I-168) 的 `--scene` 单值 store
  同一族（静默缩小检查面），只是这次搬到了编排器：168 修的是**工具本体**的选择器，本条是**扇出层**
  的转发；同族第三面是 [I-170](#I-170)（采样密度覆盖不到入场瞬态）。
  三者的共同结构：判定行不携带检查面，于是「查了多少」在验收环节不可观测。
- **处置**：① 新增纯函数 `sub_argv(cmd, argv)`——从命令行里切出子命令之后的原样 token，逐字转发给
  每集，**不按 Namespace 重建**（重建就要维护 dest→flag 抄件，抄件漏登记正是本 bug 的成因，
  而切片对新增 flag 零维护、声明面仍只有 argparse 一处）；② 常量 `GLOBAL_OPTS_WITH_VALUE`
  显式登记「带取值的顶层选项」，切片时连值一起跳——否则 `--series check check` 这种「系列 id 恰与
  子命令同名」会命中取值、从错误位置开始切；③ 扇出头部行打出 `· 转发 <flags>`，把检查面写进判定行
  （168 防范 2 的落实）；④ 补两条回归（转发语义 + 同名取值不切错）。
- **后续防范**：
  1. **凡「把一条命令行重播到 N 个目标」的编排器，转发必须是切片而不是重建**。重建面等于抄件，
     抄件必漂；切片对被转发工具的演进免疫。
  2. **带取值的选项必须显式登记**才能安全地做 argv 切片。识别方法：让取值恰好等于位置参数的值，
     看切片是否错位。
  3. 白名单（`FANOUT_OK`）管的是「哪些命令可以扇出」，管不了「扇出时带什么」——两个维度正交，
     各自要有自己的判据。
- **同类问题影响**：任何 `subprocess` 重播命令行的地方（`cmd_tts` / `cmd_qa` / `cmd_check` 对
  `uv run` 的拼装同族）。识别方法：给外层命令加一个只有内层认识的 flag，看内层是否真的收到。

---

<a id="I-173"></a>

## I-173：归档了上游 MIT 源码却没带许可声明——「取证归档」同时也是「再分发」（2026-08-22）

- **表因**：为对抗「raw URL 钉在未合并分支、分支强推即取不回原文」，四集 `research/source-archive/`
  下归档了上游课程的原样字节共 32 文件 / 15946 行（单文件最大 2130 行），但归档目录树内**没有任何**
  LICENSE / NOTICE / 版权声明文件。上游是 MIT（`source-map` 与台账都登记了 `license = "MIT"`，
  片尾信源卡也打了「许可 MIT」），而 MIT 明文要求「所有副本或实质性部分」附带版权与许可声明。
- **根因**：归档这一步是**为了取证**设计的，心智模型是「留个证据副本」，于是判据全落在可复现性上
  （双指纹、固定提交、取数日期）——没人问「这批字节进了仓库之后，仓库在做什么」。答案是：
  在再分发。取证与再分发是同一个动作的两个面，而合规判据只挂在后一个面上。
  第二个面是 SSOT 惯性：仓内一切出处信息都被刻意收敛到系列地图一处，于是「按集重复放 LICENSE」
  直觉上像是违规，反而挡住了正确做法。
- **处置**：① 四集 `source-archive/` 各放上游**同一固定提交**下的 `LICENSE` 字节副本
  （sha256 `204ff5ee…`，随文记录以便日后复核取的是哪一版）+ `README.md` 出处表
  （上游项目/仓库/许可/固定提交/取数日期/指纹台账位置，章节归属只链接地图不重述）；
  ② [skills/01](https://github.com/ThreeFish-AI/vibe-video/blob/main/pipeline/skills/01-source-extraction.md) §多章批量取证
  增第 4 步「归档即分发，许可声明必须随副本落地」，并写明**这是单一事实源纪律的唯一显式例外**——
  各集工程目录是可被单独取出、单独交付的单位，声明收敛到系列级一处，取出单集时就会丢；
  ③ 上游无许可文件或不允许再分发时**不建归档**，只留台账指纹并在 source-notes 记明理由；
  ④ `test_source_map.py` 加两条门（有归档必有 `LICENSE`+`README.md`；LICENSE 非空且含 `Copyright`
  行，防空文件占位），并实测删掉一份 LICENSE 确认门会红——不是空转的门。
- **后续防范**：
  1. **凡把第三方字节写进本仓的动作，先问「许可允许再分发吗、声明放哪了」**，而不只问「取证够不够」。
  2. **合规声明是 DRY 的显式例外**：它必须与被声明的内容同处一个可独立取出的单位内。
     判断边界的方法是问「这个目录被单独打包发出去时，声明还在吗」。
  3. 已有 `license` 字段的地方（`source-map`/台账/片尾卡）只是**记录**了许可，不等于**履行**了许可——
     记录与履行是两件事，需要各自的落点。
- **同类问题影响**：`research/` 下一切第三方原文归档（A 型论文的 PDF/图片摘录同理，且论文多为
  更严格的出版商版权而非 MIT——那类内容应只留指纹与页码，不留字节）。
- **复发（2026-09-24，openviking-video）**：声明文件齐备但放深了一层（`source-archive/348d879/`
  下），不在约定的 `source-archive/{LICENSE,README.md}` 根位置，`test_every_source_archive_carries_upstream_license`
  在真树集成模式下失败。处置：两文件 `git mv` 至归档根（LICENSE 字节不变），README 相对链接与归档文件
  路径同步修正；`test_source_map` 12 passed、`check_series` FAIL 0。教训：声明位置是契约的一部分——
  pin 子目录只放取证字节，声明放归档根，这样同一集换 pin 或多 pin 并存时声明不随子目录走丢。

---

<a id="I-174"></a>

## I-174：tts.py 显式 `--seed` 会改缓存摘要——单句补配变成整集重录，且旧缓存被新签名覆盖（2026-08-23）

- **问题描述**：给 `tts.py` 传 `--seed` 只想复现一条新句，结果脚本把 seed 记进**缓存摘要后缀**
  （`sampling_suffix`），与全部存量句的摘要失配 → 触发整集 170 句重新排队；已合成的句子 mp3 与
  `.sha` 被新签名覆盖，若就此停手，之后**不带 seed 的正常管线会再次全量重录**（双层浪费）。
- **表因**：「--seed 让结果可复现」的直觉与「seed 入摘要保证缓存键含合成参数」的设计相撞。
- **根因**：**A/B 实验参数与成片参数共用同一缓存命名空间**。seed 是实验工具（记忆条目也写明
  「A/B 必须固定 --seed」），而成片缓存摘要的契约是「与合成结果相关的参数全入键」——两者都对，
  但实验态写进了成片态的缓存槽。缺一个「实验句不落缓存 / 落隔离槽」的逃生口。
- **处理方式**：发现后立即 pkill 合成进程（已覆盖 26 句），随后**用与基线完全一致的参数
  （无 seed）重跑一次**：26 句恢复 + 1 句新句（p5-06）一并落回基线签名，`tts --plan` 归零验证。
  代价约 15 分钟合成时间，无数据损失。
- **后续防范**：
  1. **补配已有集的单句时，永远不传 `--seed`**——基线缓存签名不含它，传了就是整集改写。
  2. tts.py 若要根治：显式 `--seed` 时打印「此参数将使 N 句缓存失配」的预告并要求
     `--force`/`--allow-voice-switch` 级别的显式确认，或把带 seed 的结果写进隔离后缀槽。
  3. 判断自己是否踩坑的最快信号：`--plan` 显示的「待合成」数量远大于预期改动句数。
- **同类问题影响**：所有会改 `sampling_suffix` 的参数（temperature/top-p/top-k/length-penalty/
  repetition-penalty/max-mel-tokens）都有同一形态——对成片集做**实验性**参数调整时，
  先 `--plan` 看失配面，再决定。

---

<a id="I-175"></a>

## I-175：pnpm 12 升级：嵌套工程 `install --ignore-workspace` 会**静默覆写根 lockfile**，故障延后到 Docker 才以「overrides 不符」现形（2026-09-01）

- **问题描述**：把 pnpm 从 11.25.0 升到 12.2.1（`latest` dist-tag 当时仍指向 11.25.0）时踩到四个坑，
  其中第 ④ 个会**破坏数据**：① `packageManager` 的 integrity 编码抄错；② 旧 lockfile 上
  `--frozen-lockfile` 直接硬失败；③ 嵌套工程加 `--frozen-lockfile` 报
  `ERR_PNPM_PACKAGE_MANAGER_NO_IMPORTER`；④ **嵌套工程 `pnpm install --ignore-workspace`
  把仓库根 `pnpm-lock.yaml` 覆写成"只含该嵌套工程"的 lockfile，全部 overrides 丢失**。
- **表因与根因**：
  1. **integrity 编码不同源**。npm registry 的 `dist.integrity` 是 SRI 标准的 **base64**
     （`sha512-9Vymiqy…==`），`packageManager` 字段要的是 corepack 的 **hex**
     （`sha512.f55ca68a…`）。二者只差一个分隔符（`-` vs `.`），肉眼极易误判为同一编码。
     换算：`Buffer.from(b64,'base64').toString('hex')`；**换算方法必须先用在用版本反向复算验证**
     （本次用 11.25.0 复算命中仓库原值后才敢写 12.2.1）。corepack 这次报错友好，别的工具未必。
  2. **v12 新增 `packageManagerDependencies`**：把 pnpm 自身与 8 个平台的 `@pnpm/exe.*` 原生二进制
     （v12 起 CLI 是 Rust 实现）记进 lockfile，落盘为**多文档 YAML**——第 1–100 行是新增的
     packageManager 文档，第 101 行 `---` 之后才是原项目文档（原文档逐字节未变）。
     关键后果：**旧 lockfile 上 `pnpm install --frozen-lockfile` 会硬失败**
     （`Cannot update packageManagerDependencies with "frozen-lockfile"`），即 CI / Docker 的执行路径
     会当场红。**这一段 lockfile 变更是升级的必要组成，不是可选副产品。**
  3. 同一机制在嵌套工程上翻车两次。嵌套 Remotion 工程不 pin `packageManager`，corepack 沿目录树
     向上找到仓库根的 pin，于是 pnpm 把**仓库根**当作 lockfile 锚点——`--frozen-lockfile` 下
     禁止写入且找不到对应 importer，报 ③；**不带 frozen 时它就直接写**，用嵌套工程的解析结果
     覆盖根 lockfile，这就是 ④。全过程零报错，唯一线索是进度条上一个不起眼的 `../..` 前缀。
  4. **④ 的症状与病灶相距极远**：根 lockfile 被毁后本地一切照常（node_modules 已就绪），
     直到 `docker build` 才以 `ERR_PNPM_LOCKFILE_CONFIG_MISMATCH`（"当前 overrides 配置与 lockfile
     中的值不符"）现形——报错指向 overrides，而真正被动过的是 lockfile 的**整体身份**。
- **实测取证（隔离夹具，非推断）**：
  - v12 复现：根 lockfile 128 行 / `overrides=1` / importers=`.`+`pkgs/a`
    → 在嵌套目录跑一次 `pnpm install --ignore-workspace`
    → 123 行 / **`overrides=0`** / importers=`.`+`episodes/vid`，且嵌套工程自己的 lockfile **未生成**。
  - **v11 对照组：根 lockfile 逐字节不变，嵌套 lockfile 正常生成** ⇒ 确证为 v12 独有回归。
  - **失败的缓解**：给嵌套工程自身补 `packageManager` pin **无效**，根 lockfile 照样被覆写。
- **处理方式**：
  1. 根 `package.json#packageManager` → `pnpm@12.2.1+sha512.f55ca68a…`（hex）。CI 的
     [`setup-pnpm-ui`](../../.github/actions/setup-pnpm-ui/action.yml) /
     [`setup-pnpm-wiki`](../../.github/actions/setup-pnpm-wiki/action.yml) 用不带 version 的
     `pnpm/action-setup@v4` 自动继承，无需改动——**单一事实源在这里兑现了收益**。
  2. **给 8 集 + 骨架模板的 `video/` 各加一份 `pnpm-workspace.yaml`（`packages: []`）**，把每个嵌套
     工程钉成它自己的 workspace 根。实测：带不带 `--ignore-workspace`，根 lockfile 均零变更，
     嵌套工程正常生成 22 行单文档 lockfile（不含 packageManagerDependencies，故 8 份既有
     lockfile 无需改动）。该文件已登记进
     [`skeleton.toml`](https://github.com/ThreeFish-AI/vibe-video/blob/main/pipeline/templates/video-skeleton/skeleton.toml)
     的 `frozen` 清单受漂移门执法（受门 17→18 文件）；`scaffold.py` 用 `rglob` 全量复制，新集自动继承。
  3. 顺带消除两处**第二事实源**：[`docker/frontend/Dockerfile`](../../docker/frontend/Dockerfile) 与
     [`docker/wiki/Dockerfile`](../../docker/wiki/Dockerfile) 原为 `corepack prepare pnpm@latest
     --activate`。npm 的 `latest` 与 `packageManager` 是两条独立漂移的轨道，升级后立即分叉
     （该层预热 11.25.0，`pnpm install` 却按 pin 另取 12.2.1）。改为 `corepack enable`
     + COPY 清单后 `corepack install`（不带参数＝读本地 `packageManager`），层缓存不变。
  4. lockfile 用非 frozen install 重建（+101 行），并**逐字节校验 doc2 与升级前一致**，
     确保没有夹带依赖重解析。
  5. 多文档格式撞上 pre-commit 的 `check-yaml`（默认只许单文档），加
     `exclude: ^pnpm-lock\.yaml$` **只豁免这份机器产物**——而非全局开
     `--allow-multiple-documents` 把手写 YAML 的约束一起放掉。已做反向正控：
     给 `pnpm-workspace.yaml` 临时插入第二个文档，门确实报红。
- **验证结论**：workspace 键校验（v12 把未识别键从静默忽略改为硬报错
  `ERR_PNPM_UNRECOGNIZED_WORKSPACE_SETTINGS`）**通过**，`packages`/`allowBuilds`/`catalog`/`overrides`
  均在册；最担心的 peer 解析 canonical cycle breaking **未触发 re-key**（`Lockfile is up to date`）；
  `pnpm -r typecheck` 0 error、`pnpm test` 1152 passed、`pnpm build` 三个 Next 应用全绿；
  **两个 Docker 镜像本地构建成功**（frontend 493MB / wiki 24.6MB，`corepack install` 正确解析到
  12.2.1）；`pipeline/tests` 261 项全绿、`verify_skeleton --strict` 未登记漂移 0 处；
  `globalShims` 新默认（`{node,deno,bun:true}`）**零副作用**——未生成任何全局 shim，`node` 仍首位
  命中 nvm。另注意 v12 每次 install 会跑一遍 supply-chain policy 校验（根 workspace 1264 entries ≈ 43s），
  是新增的固定开销。
- **回滚可行性（已实测，勿凭直觉推断）**：先验假设是"多文档 lockfile 会让 v11 读不懂，回滚不对称"，
  **实测推翻**——隔离工程里用 v12 生成多文档 lockfile 后把 `packageManager` 回退到 11.25.0，
  pnpm 11.25.0 `install --frozen-lockfile` 正常通过（`Lockfile is up to date`），且**原样保留**
  v12 写入的 packageManager 文档（frozen 与非 frozen 两种写法皆不剥离）。即 v11 对该文档是前向兼容的
  惰性忽略，回滚只需改回 `package.json` 一处。
- **后续防范**：
  1. **升级包管理器后，第一个要验的不是"能不能装"，而是"lockfile 还是不是原来那个 lockfile"**。
     本次 `git status` 只显示"pnpm-lock.yaml modified"——与预期中的变更同名，于是被一眼放过；
     真正该做的是 `git diff --stat` 看量级、并核对 `overrides` / `importers` 等结构性锚点仍在。
     [`pipeline/README.md`](https://github.com/ThreeFish-AI/vibe-video/blob/main/pipeline/README.md) 早有"装完检查根
     lockfile 零变更"的纪律，说明这个危险区**此前已被识别**，只是 v12 把"偶尔"变成了"必然"。
  2. **`latest` dist-tag 未切换＝上游自己说"还不建议默认"**。本次是在 `latest` 仍指向 11.25.0 时
     抢升（12.0.0 发布 6 天内已迭代到 12.2.1），属知情决策；后续同类升级须显式核对
     `npm view pnpm dist-tags`，把"`latest` 指向哪"作为独立于版本号的判据记录下来。
  3. **`@latest` 与显式 pin 并存即分叉**——可跨文件复用的类模式。仓库内任何
     `install/prepare <tool>@latest` 都应先问"这个工具是否已有单一事实源 pin"。
  4. **"隔离"不是一个布尔量**。嵌套工程此前有三重隔离声明（`.npmrc` 的 `ignore-workspace=true`、
     命令行 `--ignore-workspace`、根 workspace glob 不匹配），v12 仍从第四个维度
     （`packageManager` 的目录树向上查找）穿透进来。判断隔离是否成立，要问的是
     "**还有哪些机制会沿目录树向上走**"，而不是"我声明了几次隔离"。
  5. `package.json#pnpm` 字段自 v11 起失效（[I-076](#I-076)）。
     **2026-09-03 后续复验修正了本条的初始裁决**：pnpm 12.2.1 在这些独立 Remotion 工程中会因
     未许可 `esbuild` 以 `ERR_PNPM_IGNORED_BUILDS` 中断安装并留下半残 `node_modules`，不再只是
     [I-166](#I-166)
     所记录的无害提示。故 8 集与骨架已统一删除失效的 `onlyBuiltDependencies`，并在各自
     `pnpm-workspace.yaml` 写入 `allowBuilds.esbuild = true`；安装说明必须引用该唯一有效位置。
- **同类问题影响**：与 [I-076](#I-076)
  （v10→v11）构成升级序列。凡"子目录里跑包管理器"的场景都需重新体检。
  `travel-agent-ui`（`apps/cognizes` 下的示例，2026-09-10 已随 `2817db6a0` 整个删除）
  **已用完整 5 member 夹具实测**，是当时本仓唯一还敞着的同款入口——它连 `.npmrc` 都没有，三重隔离声明一条不具备（8 集 `video/` 至少还有）：
  - 根 `pnpm-workspace.yaml` 内注教的**裸 `pnpm install` 不覆写**根 lockfile，只是
    `Scope: all 5 workspace projects` 装到仓库根、子目录不生成 `node_modules/`
    ——**该示例按文档跑不起来，但无数据损失**。
  - 覆写根 lockfile 的是 **`pnpm install --ignore-workspace`**：实测 12991 行 → 12705 行、
    `overrides` 归零、子目录不生成 lockfile，与 8 集 `video/` 同一形态，线索同样只有
    进度条上的 `../../../../../../../..`。
  - 故危险路径是"**发现裸 install 没装到子目录 → 照 8 集的习惯补 `--ignore-workspace`**"。
    修复照搬本次方案（补一份 `packages: []` 的 `pnpm-workspace.yaml`）即可，因不属 pnpm 升级
    的必要变更而未纳入本次改动；触碰该示例前先补文件，勿先跑安装。
- **从 12.2.1 升到 12.30.1（2026-12-26，修 GHSA-jg5c-8mvg-5wph，严重，12.10.0 修）**：上面的坑逐个重验，另外踩到两个新的。
  1. **坑 ④ 上游修好了**（12.4.2，pnpm #14809）。拿一集去掉它自己的 `pnpm-workspace.yaml`，跑 `pnpm install --ignore-workspace --lockfile-only`：12.2.1 把根锁文件从 11,727 行写成 2,799 行、`overrides` 归零；12.30.1 根锁文件不变，那一集的锁文件正常生成。各集自己的 `pnpm-workspace.yaml` 照样要留，`overrides` 和 `allowBuilds` 都在里面。
  2. **新坑：给视频工程重锁别带 `--ignore-workspace`**。这个开关连工程自己的 `pnpm-workspace.yaml` 也不读，`overrides` 整段丢掉，ws 从 8.23.4 退回 8.21.0，zod 从 4.6.7 退回 4.5.4，都是有漏洞的版本，退出码还是 0；12.2.1 和 12.30.1 都这样。直接跑 `pnpm install --lockfile-only` 就对。有 5 集的 `.npmrc` 写着 `ignore-workspace=true`，pnpm 12 不认，不影响。
  3. **新坑：带修复的版本真正重新解析一次，就会把旧版写进锁文件的可选 peer 清掉**。只换 pin 不触发，改 `overrides` 或加包才触发。同一份清单拿 21 个版本各重锁一遍，跟 12.2.1 的结果比：12.3.0 起差 174 行（`supports-color` 写进 peer 后缀，包没少），12.9.0 起 358 行（少 17 个包，是 `@babel/core` 8 那一串），12.10.0 起 369 行（recharts 用的 react-is 从 18.3.1 变成 17.0.2），12.19.0 起 402 行，12.25.0 起到 12.30.1 是 826 行（少 57 个包，又去掉 msw 那一串）。漏洞是 12.10.0 修的，所以没有一个修好的版本是干净的，临时换 12.17.0 也绕不开。不想带出来就分两步：`package.json` 的 pin 临时换回 12.2.1，只跑 `pnpm install --lockfile-only`，不装依赖；再恢复 12.30.1 的 pin 跑一次。`fast-uri`、zod、parse5 都是这么抬的，根锁文件 `---` 之后只差要改的那几个包。以后谁直接在 12.30.1 下加包，会撞见这八百多行，不是改错了：那份锁文件单独装过，ui 类型检查、ui 1,015 条与 wiki 122 条测试、两个站的 `next build` 都过。
  4. **坑 ①、② 的结论不变**：哈希换算先用 12.2.1 反算命中仓库原值，再算 12.30.1，跟下载 tarball 自算的 sha512 一致。旧锁文件加 `--frozen-lockfile` 仍然硬失败，所以 `package.json` 和根锁文件必须在同一个提交里。`packageManagerDependencies` 从 8 个平台变成 16 个，那一段从 100 行变成 176 行。pin 改完以后，在仓库里跑 `pnpm --version` 都会改写这一段。
  5. **默认行为**：12.3.0 到 12.30.1 的 45 份更新说明筛过，没有会咬到本仓的。发布时间门默认还是 1,440 分钟、不从严，本仓没有显式配；`allowBuilds` 照旧有效；`lockfileVersion` 还是 9.0；根配置的四个键（packages、allowBuilds、catalog、overrides）都不在 pnpm 13 的弃用名单里。两处要留意：换到刚发布的版本时，pnpm 会往 `pnpm-workspace.yaml` 里写 `minimumReleaseAgeExclude`（12.7.0），前一天才发的 12.31.0 没取，这也是一个理由；`pnpm update` 会连 `packageManager` 一起往上带（12.17.0）。
  6. **验证**：30 个视频工程逐份重锁加冻结校验，根锁文件和各自的锁文件都没变；干净目录里装依赖、类型检查、测试、两个站的 `next build` 都过；两个 Dockerfile 在隔离的 arm64 虚拟机里构建成功（ui 494 MB、wiki 23.8 MB），起容器访问，wiki 首页 200、25,897 字节，ui 首页 307、标题是 Negentropy（要像 compose 那样带 `HOSTNAME=0.0.0.0`，不带时在容器里访问 localhost 连不上）；`pnpm/action-setup@v4` 在 Linux 容器里实跑，装出来就是 12.30.1。amd64 镜像本机没构建：`Docker Build Validation` 除了每周一的定时，只在 PR 改到 `docker/**`、`.dockerignore` 或它自己的工作流时自动跑，升 pnpm 不会触发，要在分支上手动触发一次。

---

<a id="I-176"></a>

## I-176：组件存在却零调用：FadeUp 三度分镜承诺未进代码，~50 处布尔硬门瞬现无人拦（2026-09-03）

- **表因**：重制《执行层：一个循环，就是全部》前的动效审计发现：frozen `cards.tsx` 的 `FadeUp`/`Pill` 场景调用数为 **0**，而分镜 3 处明写「`FadeUp`」（1-B 五步点亮、4-A 需求浮现、6-A 标签）——工程师每次手写了一个参数不同的内联版本。同幕另有约 50 处 `frame >= X ? <el/> : null` 布尔硬门（元素零过渡瞬现，可感知的质量缺陷），全片 30 处 clamped 进度变量时长取值 12 种任意值、11 处错峰步长任意、10 处 spring damping 不一致。
- **根因**：三个结构性缺口叠加——① 复用组件是 **div 包装器**，打不进 svg `<g>`/absolute 布局，工程师宁可内联；② 分镜「动效」列是自由散文，`check_script.py` 只解析镜号与句区间，转译环节零机检；③ 无运动令牌标尺，时长/步长/阻尼每次现场发明。
- **处理方式**：引入 frozen 运动层 `video/src/motion/`（「共享怎么动、不共享画什么」：Carbon 六档时长令牌 + M3 缓动 + 本仓实测弹簧手感 + win() 窗口 + Manim lag_ratio 编排 + 12 个运动模型 **hooks**——返回数值/CSS 片段而非 DOM）；分镜动效列 `@动词` 标注 + `check_script --check-motion`（WARN-only，词表自 hooks.ts 派生）；布尔硬门改 `useProgress` 淡入。以 EP1 全片重制验证（A/B 同帧号对拍归因每一处差异）。
- **后续防范**：
  1. 可复用动效原语的形态必须是 **hook/纯函数**，不是包装组件——包装器对 svg 布局的排他性在代码评审里不可见，在「没人用」里可见。
  2. 分镜承诺的动效动词须可机检：散文「FadeUp」不进任何门；`@动词` 标注让「写了没实现」变成 WARN。
  3. 时序常数（时长/步长/阻尼/安全带）收敛令牌后，「看起来差不多的手写值」失去了存在的理由——新代码裸 interpolate 属逃生舱，须有注释说明为何豁免。
- **同类问题影响**：全部 8 集约 356 处 `frame - i*N` 错峰、82 处 dasharray 描线、71 处计数散写同病；EP2–5 的 retrofit 与 HarnessStack 同步是后续独立批次（skills/06 落地状态块显式登记五集不一致）。

---

<a id="I-177"></a>

## I-177：3D 化重构把 flex 行改成 absolute 叠层，常驻条五 chip 塌陷重叠——A/B 对拍的「低差异」反而掩盖了它（2026-09-04）

- **表因**：EP1 A 轨改造（`@remotion/three` 层板 3D 化）首版全片草渲后，P1–P6 六幕左上角常驻 `HarnessBadge` 的五个 chip **全部塌缩重叠在同一位置**、字形糊成一团。基线（改造前 `2722929e`）同帧完全正常。
- **根因**：把 `Plate` 的文字部分抽成共用 `PlateTextRow` 时，为了让 3D 档的文字能叠在 canvas 之上，给文字容器加了 `position:absolute; inset:0`——而 **chip 档常驻条靠内容自然撑宽**（`HarnessBadge` 是 flex 行、chip 无固定宽度）。绝对定位使文字脱离常规流，chip 失去撑宽内容后宽度塌为 padding 之和，五块于是重叠。full/p6 档因宽度由 `width` prop 显式给定（460/420）而不受影响——**同一改动只在「宽度依赖内容」的那一档致命**。
- **处理方式**：`PlateText` 改为返回 **Fragment**（只给文字节点，不带任何定位/尺寸容器）；平面 `Plate` 恢复为与改造前逐字等价的 flex 行；绝对定位只保留在 `PlateSlab3D` 内部的文字叠层（该处宽度显式给定，absolute 安全）。修复后实景抽帧（第 6989 帧）目检 badge 五 chip 排列与基线一致。
- **后续防范**：
  1. **抽取共用子组件时，容器的 `position`/`width` 属于调用点契约，不属于被抽取内容**——把定位写进共用件，等于让所有调用点继承一个只对其中一档成立的假设。共用件只出内容（Fragment），定位留给各档自己。
  2. **`--compare` 的低 meanΔ 不等于无回归**：本例 A/B 对拍四帧差异仅 0.8–1.0%（远低于 JND=12 阈值、`>5%` 零命中），因为坏掉的 badge 只占画面左上角约 2% 面积——**A/B 数值门对「小面积但严重」的缺陷天然不敏感**，必须配合逐帧目视。同理 `qa_frames --check` 的 FAIL 0 也未拦住它（它不是黑帧/冻帧/安全带侵入/对比度问题）。
  3. 改动若触及**跨幕常驻元素**（badge/角标/水印一类），验证抽帧必须至少覆盖一个「非改动幕」——本例改的是 P0/P6 的层板，坏的却是 P1–P6 的常驻条，只看 P0/P6 会全过。
- **同类问题影响**：EP2–5 尚无 `harness-stack.tsx`（该组件目前仅 EP1 有），暂无同款风险；但「共用件带定位」的形态在 `motifs.tsx` 的 `Panel`/`Footnote` 一类容器组件里同样可能出现，后续抽取时按防范 1 执行。
- **同批次第二处（材质读色）**：同一次 3D 化里，板体用 `meshStandardMaterial` + `emissive={theme.core}` 表达 active，实景 P6 收尾帧目检发现**点亮层被烧成实心橙块**、压掉白色层名对比度，未点亮层则因棱线只有单像素而在暗底近乎不可见——3D 材质的默认读色与平面 Plate 的「描边框 + 深底 + 文字浮起」契约完全脱节。修法：面色改 `meshBasicMaterial`（不吃光、恒等于 `theme.panel`，active 仅掺极少量暖意 `#241C1E`），描边在 `edgesGeometry` 之外再叠一圈正面 `lineLoop` 加权。**教训**：把 2D 组件换成 3D 渲染后端时，「读色契约」不会自动继承——受光材质 + 自发光是 3D 的惯用法，但它表达的是「发光体」，而原设计表达的是「深底描边框」，两者视觉语义不同；换后端必须逐档目检点亮/常态两态，不能只验几何。

---

<a id="I-178"></a>

## I-178：口播断言在事实源里没有锚点也能进成片——真实性纪律写在散文里，没有任何门在执行（2026-09-06）

- **表因**：EP1《执行层》已交付成片的 `p0-06`「Harness 供给它五样东西：文件、命令、权限、记忆、**护栏**」，与官方 glossary 原文不符——第五样是 "**the loop that chains actions together**"（把动作串起来的循环）。而这一集整整 14 分钟讲的就是那个循环，P0 命名帧却把它从官方定义里漏掉、换成了别的东西。
- **根因（两层）**：
  1. **该断言在 `research/source-notes.md` 里根本没有对应条目**。该文件开篇第一句写着「每一条断言都必须能回溯到本文件的某一节；回溯不到的断言不得进入口播」——但这条纪律**只存在于散文里，没有任何机器门在执行**。`check_script.py` 查覆盖性/时长/读法陷阱/beat 互比，唯独不查「这句话有没有事实源」。
  2. **更上游**：2026-08 的 Harness Engineering 改造把六个官方文档（glossary / how-claude-code-works / hooks / permissions / auto-mode 博客 / harnessing 博客）引为新事实源，却**一条都没有进 `sources.toml`**。于是既没有条目可回溯（缺陷 1 的直接成因），也没有漂移预警（见 I-179）。
- **处理方式**：① 修正 `p0-06` 口播与 P0-C 第五辐条（并借机让它染 `core`，成为 P1 环诞生的视觉引信）；② `source_ledger.py fetch --kind site` 补录六条官方信源，`verify` 受检面 12 → 18；③ `source-notes.md` 新增「轨 C · 官方文档」与 §十 断言表，把 P0/P3/P4/P5 全部官方断言的原文逐条落纸。
- **后续防范**：
  1. **「门是绿的」不等于「查过了」——先问它在看什么**。补录前 `source_ledger verify` 报的是「受检 12 · FAIL 0」全绿，而出问题的六个页面根本不在受检集里。判定行不带**受检面**，等于把「是否真的查过」交给记忆（与 [I-168](#I-168)/[I-170](#I-170) 同族：那两条是检查面被静默缩小与采样密度不足，这条是**受检集从一开始就不含它**）。
  2. **引入新事实源时，登记台账与写进 source-notes 是同一个动作的两半**，缺任一半都会退化成「散文里的纪律」。
  3. 双重校验（skills/04）的定稿门槛是「RISKY 归零」，而 RISKY 的定义正是「无锚点或与原文有出入」——`p0-06` 本应判 RISKY。**校验是人做的，所以它只在有台账可查时才有效**。
- **同类问题影响**：Harness Engineering 系列 **5 集全部**缺官方文档信源（`grep -l code.claude.com` 全系列零命中）。本轮在 EP1 建立轨 C 范式，EP2–5 待跟进。

---

<a id="I-179"></a>

## I-179：静态口径写死的官方数字会周期性陈旧——「31 个 hook 事件」四个月后变成 33（2026-09-06）

- **表因**：EP1 `p4-23`「真实产品里这样的时机，官方文档口径**三十一个**」。2026-09-06 复核官方 hooks 页事件表：**33 个**（较 2026-08 新增 `UserPromptExpansion` / `PostToolBatch` / `MessageDisplay` / `PreModelSwitch` / `PostModelSwitch` / `DirectoryAdded` 等）。
- **根因**：该数字被当作「静态口径」写进口播，但它**是活数据**——同时踩了本集 `source-notes.md` §九禁用清单第 1、2 条（不引用活数据）。2026-08 从 27（第三方数源码）切到 31（官方文档口径）时只换了数字，没有意识到**换来的仍是一个会变的数**。口播一旦录音就冻住，而官方文档每月都在长。
- **处理方式**：口播改抗漂移表述「有**三十多个**，官方文档还在往上加」；绝对数降入画面角标并带取数日期（既有纪律：画面给数字须带口径 + 取数日期）；`Counter` 0→33、角标注「取数2026年9月」。
- **后续防范**：
  1. **判断「是不是活数据」不看它此刻是否精确，而看它未来会不会变**。产品文档里的枚举计数、章节数、star 数、事件表长度全属此类；口播用「三十多个 / 一大批 / 还在加」，精确值留画面。
  2. 与 I-178 配套：把来源页登记进 `sources.toml`（`kind=site`）后，正文漂移会自动报 WARN「去复核引自该页的断言是否仍成立」——**这是活数据陈旧的唯一自动预警**。
  3. 反例留档：同批的 `p4-24`「三种节奏」与 `p3-31`「九成三」复核后**未变**——结构性表述（分类、比例）比枚举计数稳定得多，优先选前者入口播。
- **同类问题影响**：全系列凡引用官方文档枚举计数处；EP2–5 起草时按防范 1 自检。

---

<a id="I-180"></a>

## I-180：3D 化「壳/井」用四条边框拼，读成一堆细线框——面色与 bg 同色时，3D 只剩棱线（2026-09-06）

- **表因**：EP1 5-D「四层合拢成一个壳」首版 3D 化后实景抽帧：画面读作**一堆嵌套的细线框**，完全没有「壳」的体积感，与替换前的 3px 边框 div 相比几乎没有表意增益。连修两轮（改面色梯度、关 edges）仍是线框。
- **根因（两条叠加）**：
  1. **构造错了**：井壁用「四条边框 Slab 拼一圈」× 4 层 = 16 条板，每条自带 12 条 edges + 正面轮廓 ⇒ 屏幕上是几十个矩形轮廓，线条密度压倒面。正解是**每层一整块实心板**逐层放大后移，内层遮住外层中央区——**洞是遮挡的产物，不是画出来的框**。
  2. **面色与背景同色**：首版四层面色取 `#232A36`→`#12161E`（灰度 0.10–0.14），而 bg 是 `#0E1116`（0.09）。面在暗底上根本读不出来，于是只剩棱线可见。**「面要被看见」必须与 bg 拉开**，提到 `#39435A`→`#1B212D` 后体积感立刻成立。
- **处理方式**：改实心板嵌套 + 面色梯度提亮 + `noEdges`（层身份只留每层一条正面轮廓）+ 外层棱线逐层压淡（`0.85 - depth*0.17`，防最外圈彩边抢过主体）+ 终端 `zIndex:1` 浮于壳上。
- **后续防范**：
  1. **3D 是 `--check` 的完全盲区**（它只看黑帧/冻帧/字幕带侵入/对比度），本例三轮修复全靠 `remotion still` 逐帧目视。3D 改动的验收成本主要在目视，排期时按「每轮出图 4–5s + 判读」计。
  2. **`zIndex:-1` 会让 3D 画布沉到同容器所有兄弟节点之后**（本例壳整个消失）。z 层级属调用点契约，不写进原语。
  3. 规格已公共化到 [skills/06 「3D 点缀」节](https://github.com/ThreeFish-AI/vibe-video/blob/main/pipeline/skills/06-remotion-implementation.md)（三条宪法 + 读色契约 + 构造经验 + 验收），EP2–5 采纳 3D 前先读。
- **同类问题影响**：任何「嵌套容器 / 井 / 盒」类 3D 表达；`Socket3D` 的井壁同样按实心板 + 遮挡构造。

---

<a id="I-181"></a>

## I-181：两个渲染进程并发写同一 mp4 → 索引损坏，抽帧 seek 全部落回第 0 帧，伪造出 52 条 WARN（2026-09-06）

- **表因**：EP1 3D 改造后草渲，七幕 `--check` 报 **FAIL 0 · WARN 52**（基线只有 1 条已知假阳性）：P0/P1 大面积「字幕带内无文字亮度像素（字幕缺失？）」、P2/P3 大面积「帧指纹相同（疑似冻帧）」。而同代码态用 `remotion still` 直接渲染的帧完全正常。
- **根因**：先用 `nohup ... &` 起了一次后台渲染（被判定完成），又因 `setsid` 在 macOS 上不存在而重跑了一次前台渲染——**两个 remotion render 进程并发写同一个 `out/draft.mp4`**。产物 mp4 的 moov/索引因此损坏：`ffmpeg -ss <任意时间戳>` 全部解码回第 0 帧（诊断特征：日志出现 `dup=11768`，且不同时间戳抽出的 PNG **md5 完全相同**）。于是「每一帧都是同一帧」⇒ 相邻采样帧指纹必然相同（伪冻帧）、第 0 帧无字幕（伪字幕缺失）。杀掉进程、删文件、干净重渲后：**FAIL 0 · WARN 1**，与交付基线逐条一致。
- **处理方式**：`pkill -f "remotion render"` → `rm out/draft.mp4` → 单进程重渲（363s）→ 抽帧 seek 正常（两个时间戳得不同 md5）→ 复跑体检恢复基线。
- **后续防范**：
  1. **抽帧 QA 之前先验产物本身**：同一文件取两个相距较远的时间戳，md5 必须不同。这一步只要 5 秒，却能挡住「整轮 QA 结论全是伪信号」这类最昂贵的错误——**判据正确不等于输入正确**。
  2. **渲染是独占写操作，不可并发**：本仓 `pipeline.py render` 无锁。起后台渲染前先 `ps aux | grep "remotion render"` 确认无在跑实例；macOS **没有 `setsid`**（Linux 习惯直接搬过来会静默失败），长跑用 `nohup ... &` 或前台跑。
  3. 与 [I-177](#I-177) 防范 2 互补：那条说「低差异不等于无回归」（判据不敏感），这条说「高 WARN 也未必是真回归」（**输入已损坏**）。异常数量的 WARN 突然出现时，先怀疑产物而不是代码——52 条 WARN 集中在**未改动的 P0–P3**、而改动的 P4/P5 反而干净，这个分布本身就是产物损坏的信号。
- **同类问题影响**：所有 `out/*.mp4` 产物；`--compare` A/B 对拍尤其危险（两个损坏文件对拍会得出「差异为 0」的假结论）。

---

<a id="I-182"></a>

## I-182：注释写对了、代码做反了：3D 层序只对了 z 一个维度，尺寸与色阶反向 —— 评审面复制了同一个反转所以也验不出来（2026-09-06）

- **表因**：EP1 5-D「四层合拢成壳」交付后评审复核，实景抽帧 frame 23510 发现由内向外的圈序是 `插口(mech) / 闸门(deny) / 分发表(mech) / 循环(core)`，即 core 色的**「循环」被渲染成最外圈**——与 storyboard 5-D、README、组件文档块三处白纸黑字的「循环最内、插口最外」完全相反。口播此刻正说「一个愿意反复跑、能查表、会拦门、留了插口的壳」，观众看到的层序是倒的。
- **根因（三条叠加）**：
  1. **「里面」是多个量共同表达的，只对齐了其中一个**。`const depth = SHELL_RIMS.length - 1 - i` 让 i=0（循环）拿到 depth=3：z 序确实是「循环最深」（作者验的就是这一项，所以自查通过），但 `w/h`、`SHELL_FACES[depth]`、`edgeOpacity = 0.85 - depth*0.17` 三项全部同时反了。正交投影下 z 只体现为极小的遮挡差，**真正决定「谁看起来在里面」的是尺寸**。
  2. **注释与代码在同一次编辑里分了叉**。该行上方的注释自己写着「循环…（z 最深、**尺寸最小**）」，下一行代码却给了它最大尺寸——注释记录的是**意图**，代码实现的是**另一半意图**，两者相邻却没人对账。
  3. **评审面复制了同一个反转**。`dev/retrofit-gallery.tsx` 的 `HousingCell` 用 `const d = 3 - i` 手抄了同一段逻辑，于是这块「一屏看层序对不对」的专用画布，**看到的也是错的层序**——它验证不了自己复制过来的那个错误。
- **处理方式**：`depth = i`（尺寸/色阶/edgeOpacity 三项随之自洽），同步改 `P5Stack` 文档块、`Rim3D` 文档块与 gallery 的 `d`；连带修掉画布余量（原 `+60` 漏算合拢期 `-(1-close)*180` 的 z 后推量被俯角投影出的 ~75px，最外层底缘被画布下沿在 y=876 直切 635px——用 `THREE.Euler('XYZ',−12°,8°)` 投影八角实测得 W≥1397 / H≥751，改为 `SHELL_PAD_X=66` / `SHELL_PAD_Y=142`）。
- **后续防范**：
  1. **判据要落在成片像素上，不落在某一个中间量上**。「层序即 z 序」这句话本身没错，错在把它当成了充分条件——正确的自查问题是「抽一帧，从内向外读颜色，和口播顺序一致吗」，而不是「z 是不是递减」。
  2. **评审面不能手抄被评审的逻辑**。`HousingCell` 应当直接消费生产代码的同一份映射（或至少把 `depth` 的计算提成一个可共享的纯函数），否则它只是把错误画了第二遍。与 [I-177](#I-177) 防范 3 同族：验证面必须与被验对象**正交**，不能同源。
  3. **相邻注释与代码不一致时，先信抽帧**。本例注释、storyboard、README 三处一致而代码孤立——多数派是对的，但确认它的方式仍然是出图，不是投票。
  4. **3D 画布余量必须按投影算，不能按几何尺寸算**：任何沿 z 的位移都会被俯角折算进 y。余量算式里出现「层厚」而不是「投影后的外扩量」就是错的信号（本例还误用了 `SHELL_DEPTH` 26 代替 `SHELL_STEP` 30）。
- **同类问题影响**：`Socket3D` 的井壁同为「多量共同表达一个读法」的形态，但它的层序由 `wellDepth` 单量决定，无此风险；EP2–5 若采纳 5-D 这类多层嵌套，按防范 1、2 执行。修复后 `out/final.mp4` 的 5-D 段已过期，需重渲。

---

<a id="I-183"></a>

## I-183：reorder 字面量路由注册在 {id} 参数路由之后被吞——无路由测试的单体里，这类缺陷永远静默（2026-09-10）

- **表因**：`/interface` 的 MCP Servers / Builtin Tools / Skills 三个管理页拖拽排序后松手，请求返回 422，排序从不持久化；控制台里 422 detail 是 `path.server_id: Input should be a valid UUID ... found 'r' at 1`——把字面量 `reorder` 当 UUID 解析了。
- **根因**：`interface/api.py` 单体里 `PATCH /{mcp/servers,tools,skills}/reorder` 三个端点注册在各自 `{id: UUID}` 路由**之后**。Starlette 按注册序首次全匹配：`/mcp/servers/reorder` 命中 `/mcp/servers/{server_id}`，`server_id="reorder"` 过 UUID 校验失败 → 422，reorder handler 从注册起就不可达。`agents/reorder` 恰好注册在 `{agent_id}` 之前故幸免。三个域的 UI（拖拽持久化，#910 交付）与 BFF 一直在调一个 422 端点，无人察觉——因为没有路由级测试。
- **处理方式**：三组「路由+schema」区块上移至各自 `{id}` 路由之前并加防遮蔽注释（PR 三批序列：测试先行→修 bug→机械拆分，见 `codebase-entropy-reduction-2026-09.md` §3）。拆分前先写了**静态遮蔽 lint**：对每对同方法同段数路由，若前路由各段均可兼容匹配后路由（前参数段 vs 后字面量段）则后路由存在不可达请求——该 lint 精确红在三个被遮蔽路由、不误报 agents。
- **后续防范**：
  1. **字面量路径段路由必须注册在同形态参数段路由之前**——FastAPI/Starlette 无「具体优先」启发式，只有注册序。
  2. 路由表契约测试（`(注册序, method, path, handler)` 四元组快照 + 遮蔽 lint）已固化为常驻测试（`tests/unit_tests/interface/test_route_table_contract.py`），新增路由若触发遮蔽会立刻红。
  3. 「无路由测试的单体」是这类缺陷的温床——先立行为基线再动结构，否则拆分会把 bug 固化进基线。
- **同类问题影响**：全仓其余 27 个 APIRouter 均值得过一遍同款遮蔽 lint（尤其 `knowledge/routes/` 的 16 个子路由与 `engine/sessions_api.py`）；凡有 `/{id}` + 字面量子路径并存（versions/schedules/templates/reorder）的域都该自查注册序。

---

<a id="I-184"></a>

## I-184：test_migrations 在共享测试库上做全量降级循环，砸坏同会话全部后续集成测试——本地「大面积红」先查库再查码（2026-09-10）

- **表因**：本地全量 `pytest` 稳定出现 117 failed + 90 errors，失败集中在 routine orchestrator（51）/ knowledge 集成（79 errors）；重跑签名逐次一致，且 `routines.repository_id does not exist`、`eval_suites 不存在`、`corpus_app_name_unique 重复键` 三类报错并存。CI 全绿。
- **根因**：`tests/integration_tests/db/test_migrations.py::reset_database` 在**共享** `negentropy_test` 库上执行 `downgrade(base)`：0067 迁移的破坏性降级护栏检测到 347 条遗留 library documents 拒绝降级（护栏本身按设计工作）→ 降级半途停在 0073 → 同一 pytest 会话内其后运行的全部集成测试对着残缺 schema 崩坏。叠加历史会话的固定名测试残留（`test-catalog-corpus` 等三行）触发 UniqueViolation。CI 每次起新空容器故不复现——**本地红 ≠ 分支坏**。
- **处理方式**：非破坏修复三步——① `NE_DB_URL=postgresql+asyncpg://…/negentropy_test uv run alembic upgrade head`（additive 升至 0099；注意 env.py 是 async 引擎，`postgresql://` 会被解析为 psycopg2 直接炸）；② 固定名残留 corpus 改名保全（`-legacy-20260910` 后缀，不删数据）；③ 本地全量门固定 `--deselect tests/integration_tests/db/test_migrations.py`，以「失败名清单 ⊆ 已知基线集」判绿。
- **后续防范**：
  1. **本地大面积红先查库再查码**：`SELECT * FROM negentropy.alembic_version`（测试库无此表说明 schema 是 create_all 历史产物）+ 对失败做异常类型聚类，三条以上异构 DB 异常（缺列/缺表/唯一冲突）同时出现即 schema 破窗而非代码回归。
  2. `test_migrations` 应改用独立临时库（`negentropy_mig_test` 闲置库的存在暗示了此意图）——它在共享库上的降级循环注定与「测试库累积数据」冲突（护栏拒绝 → 半途残缺）。
  3. 集成测试写固定名实体必须自带 setup 期清理或相对化断言（全表扫描断言 `assert 358 == 3` 这类在累积库上永远红）。
- **同类问题影响**：所有依赖共享 `negentropy_test` 的本地开发流；`negentropy_amsterdam_test`（0094）等历史工作区库同理存在漂移可能。

---

<a id="I-185"></a>

## I-185：「已取代的并行实现」滞留仓库持续产生维护税——cognizes/cognizes-ui 退役（2026-09-10）

- **表因**：apps/cognizes（16,283 行 Python）与 apps/cognizes-ui（8,882 行 TS，含被跟踪的 600K playwright-report）功能与主栈各域全面重叠却长期并存，持续产生维护税：5 条 paths 触发的 CI workflow、pnpm workspace 成员膨胀（jsdom 双版本、axios→form-data 传递链带来安全告警）、兄弟锁测试枚举、根配置注释漂移，以及 Dependabot 104 条告警中的约 52 条。
- **判定依据**（三路并行取证）：① 逐子系统功能映射——7 个 skill 1:1 迁入 `.agent/skills/` 且已入 DB（迁移 0098）、PDF→perceives 多引擎、翻译→`knowledge/translation`（harness + 确定性校验）、论文→paper/arxiv 工具、RAG/记忆/沙箱均有等价物、UI 业务页在 knowledge/scheduler 域有成熟实现——**无未落地能力，故删除而非合并**（合并还需引入 torch 级重依赖并对抗「全走 LiteLLM」范式）；② 引用爆炸半径全量 git grep——功能性必改仅 1 处测试枚举（SIBLING_LOCKS）+ 1 份 lockfile 重生成，其余全为注释/文档级；③ 保留资产判定——`docs/reference/cognizes/` 被主栈源码（config.default.yaml、retrieval/repository.py）、alembic 迁移注释（0007/0008/0044/0047）与 wiki ingest 测试活跃引用，整树保留。
- **处理方式**：workflow 与代码**同 commit** 删除（规避 push 事件按推送区间匹配 paths、在已删 working-directory 上触发 cognizes CI 必挂）；`pnpm install --lockfile-only` 先行审 diff（包全集与版本集零变化，72 行新增均为 optional/deprecated 元数据注记）再应用；SIBLING_LOCKS 摘条与 .gitignore/pnpm-workspace/README「独立项目」注记同步；9 个视频工程 .npmrc 先例注释泛化；4 处研究文档加「已退役」历史快照注记（加注不改史）。
- **后续防范**：
  1. 并行实现立项时须登记「取代关系 + 退役条件」，取代完成即退役，不允许双实现长期共存——「备用」「实验」名目下的滞留就是下一个维护税源。
  2. 「注册表类资产」（workspace importer、CI paths、SIBLING_LOCKS、allowBuilds、.gitignore 白名单）新增时写明归属主体，退役时与代码**同 commit** 收回；残留的注册表项（如 form-data 死 override）是静默漂移的起点。
  3. 产物目录（playwright-report 等）依赖 .gitignore 预防性覆盖，不得先入库再事后删除——本次顺带回收了 cognizes-ui 已入库的 600K 报告。
- **同类问题影响**：travel-agent-ui「示例驻留仓库」模式已随 cognizes 一并移除；perceives 经查无同类被取代滞留；negentropy-wiki/content.fixture 中的 cognizes 字样为自包含 fixture 字符串非引用，不动。既有死链（config.default.yaml:131 等指向 025/026/035/036 的注释）为历史遗留非本次所致，按「不改史」未处理。

---

<a id="I-186"></a>

## I-186：架构图从 Mermaid 升级为「生成图 + 动效」：两条渲染链路互斥约束 + 无头采集产物的四个静默陷阱（2026-09-10）

- **表因**：把三处同源的三层架构 Mermaid 升级为高清静图 / MP4 / GIF 主视觉时，六类问题逐一浮现且**全部静默**：① README 里 `<video>` 与 `![](x.mp4)` 都不播放；② `docs/**.md` 里 `<img src="相对路径">` 在 GitHub 正常、在已发布 wiki 上 404；③ 新资产在合并进 master 前于已发布 wiki 上必然 404；④ archify 内置 WebM 导出按钮整个不可用且无提示；⑤ 按官方 smoke test 范式拦截导出 blob 后 PNG 导出静默失败；⑥ `Archify.guidedViews.activate(0)` 返回 `false`，引导叙事驱动看似被门控。
- **根因**：分四层。
  1. **渲染链路互斥**：`docs/**` 有两条正交链路（GitHub Markdown 直看 / `wiki_docs_ingest` → wiki 静态站）。ingest 只重写 **markdown 图片语法** 的相对路径为 raw@`github_ref`（默认 `master`，`wiki_docs_ingest.py` `is_image` 分支），**HTML 属性不在射程内**——`<img src>` 原样输出按站内路径解析即 404。`<video>` 则被两侧 sanitize 剥离（wiki 的 `MarkdownRenderer.tsx` 只加白 `figure`/`figcaption`；GitHub 渲染器同样不放行）⇒ **就地动效只有 GIF 一条路**。
  2. **无源规格生成物 = SSOT 倒退**：`architecture-diagram.html`（15,005 行）由 PR #1133 直接引入，仓内无 archify JSON spec。若删掉 Mermaid，架构图唯一可编辑源就变成生成物 HTML——与「升级」目标反向。
  3. **产物内导出机制的两个暗坑**：`canRecordMotion()` 要求 `svg[data-animation="trace"]`，本产物 SVG 无该属性 ⇒ WebM 菜单被禁用且 `recordWebm()` 直接 reject（且其内部 `Math.min(1, 1280/vb.width)` 硬封顶 720p、画的是合成流光而非真实动效）；`rasterize()` 先为**中间态 SVG** 调一次 `URL.createObjectURL`——smoke test 的「吞掉 blob 返回假 URL」范式会饿死中间态 `Image` 的加载，导出**静默失败无异常**。
  4. **API 签名误读**：`guidedViews.activate === activateById(id)`，**收章节 ID 字符串**（`chat-request` / `knowledge-ingestion` / `static-delivery` / `model-and-sandbox`），传下标必然 `findIndex → -1 → return false`——不是门控，是签名错用；DOM 点击 `.guided-view-chapter` 一直有效。
- **处理方式**：按「每种写法只用在它成立的那条链路上」分派，不找通吃写法。① 根 README 与 zh-CN README 不进 wiki（`exclude_dirs=["i18n"]` + 根 README 不在 `docs/`）⇒ GIF 主视觉（`<img width=720>`，720×406@6fps 全程 29s = 875 KiB）+ 链接旁挂 MP4/静图；② framework.md 进 wiki ⇒ **纯 markdown `![]()`** 引 5120×2880 暗色 PNG（双主题 SVG 有「wiki 手动主题覆盖 vs SVG 只读系统偏好」的失配，降级为链接旁挂）；③ MP4/SVG/交互 HTML 一律只跳转不内嵌；④ Mermaid **不删**，三处各自折叠进 `<details>`（实读 pnpm store 内 `hast-util-sanitize@5.0.2/lib/schema.js` 确认 `details`/`summary` 在 defaultSchema 白名单内，wiki 零改动放行）；⑤ 采集管线落地 `scripts/capture-arch-media.mjs`（零依赖 CDP + Remotion compositor 自带 ffmpeg 的 libx264，系统无 ffmpeg 也不装），blob 拦截改「记录但**透传**、取末个」；⑥ 派生方向与约束沉淀 [doc-media-assets.md](./doc-media-assets.md)，knowledge-map `:22` 同源登记同步改写。
- **后续防范**：
  1. `docs/**` 新增媒体先判「进不进 wiki」（判据 SSOT：`config/knowledge.py` 的 `WikiDocsSyncSettings`）：进 ⇒ 只用 markdown 图片语法；不进 ⇒ 才可用 `<picture>`/`<img>` 富标签。
  2. 「某一条链路上不显示」**不会报错**，只能靠双链路各出实机截图发现；合并前验 wiki 用 `github_ref` 覆盖为已推送 SHA 本地重建。
  3. 拦截页面内 blob 类导出时，先读源码数清 `createObjectURL` 的调用次数——**中间态 blob 的存在决定拦截范式必须是透传式**。
  4. 调 archify 产物 API 前先读导出表：`activate` 是 `activateById` 的别名，参数是 ID 字符串；对「返回 false」先查签名再怀疑门控。
  5. GIF 体积由**分辨率**主导而非帧率（同素材实测 800px@6fps 全程=1031 KiB OVER、720px@6fps 全程=875 KiB OK、960px@8fps 截短=1540 KiB）：**降帧率保全程叙事，优于降分辨率截短**；动效估算一律按「帧间差分失效」保守估。
  6. 无源规格的生成物入库必须同时登记「源在哪、怎么再生成」，宁可保留弱表达力的可 diff 文本源，不留只能整体替换的黑盒。
- **同类问题影响**：framework.md 成为全仓**首个**进 wiki 且带图片的文档，`is_image` 重写分支此前只有单测覆盖、无端到端实证；wiki 与 ui 两个 MarkdownRenderer 的 sanitize 白名单不对称（ui 加白 `video/audio/source`、wiki 没有）且无孪生执法，后续媒体标签需求须两侧同核。README 既有 9 处死链与中英结构漂移为独立既有债，本次未动。

---

<a id="I-187"></a>

## I-187：成片「体检全绿」却有四类画面缺陷：数值门的盲区清单 + 场景重写的系统性退化模式（2026-09-19）

- **表因**：horizon-context-video v3 终渲自证材料全绿（七幕 + 尾幕 `qa_frames --check` FAIL 0 · WARN 0、`check_archify` FAIL 0、`tsc` 绿、信源双指纹吻合、lab 行号全中），但逐帧复核发现四类真缺陷：① 1-A 记忆条**永远填不满**且该镜 30.4s 里有 27.6s 是静止帧；② 证据角标在 2-B / 4-E 被 archify inset 画框整块压掉（只剩顶部约 12px）；③ 木牌 / 第三道闸分别抖满 22.9s / 24.8s；④ 五处 payoff（复印机 300、24 vs 7、第二层防线、明文出楼、三卡对撞）提前 3.5–13.5s 落在**错的句子**上。另有两张已录制工程图（6 章 / 28.6s）从未上屏，而文档写着「14 张进片」。
- **根因**：
  1. **`useShake` 的 `dur` 是条件参数**：`motion/hooks.ts` 只在 `decay: true` 时读 `dur`，否则恒返回 `amp*sin(t/freq)`。调用点写 `{at, amp, dur: DUR.f6}` 读起来像「抖 21 帧」，实为「永久抖」——被删的旧场景同样踩中，是跨版本复现的写法陷阱。
  2. **重写把「双句锚点」收敛成「单锚点 + 写死偏移」**：旧实现 `CopierTrap sumAt` / `ForkCards punchAt` 显式传第二拍的句锚点，重写统一成一个 `at` 加 `+26 / +30` 之类的常量偏移，于是 payoff 与台词解耦——违反运动层铁律⑤，且**幅度随 beat 变长而放大**。
  3. **`fill - wipe` 的两个时长不同源**：`fill` 用 `DUR.f6`(21) 而 `wipe` 从 `at+10` 起用 `DUR.f2`(3)，`max(0, fill-wipe)` 峰值只有 0.476、`at+12` 起恒 0。**差值型进度必须保证减项在被减项到顶之后才启动**。
  4. **新增画中画档位时没有枚举同镜的绝对定位元件**：`ArchifyClip` 的 `inset` 占 y∈[56,315] 且底色不透明，与 `EvidenceBadge` 的 `top:44` 直接重叠；组件注释里的「零遮挡」论证只覆盖了 `Stage` 流内内容。
  5. **提取式门会静默少算**：`check_archify.scene_cues()` 的正则只认 `at: at('句id')`，写成 `at: 0, durationInFrames: bX.durationInFrames` 的 cue 被漏掉，29 个只报 27 个——漏掉的那个 rate 0.62 越界降档没进清单，`--stills` 也没给它排抽帧，于是「K1/K4 自检 27/27」实为 27/29，错误数字还被抄进了 README 与 series.json。
  6. **逐文件循环里复用全局累加器**：`archify_lead.py` 的 `missing` 从不归零，`d["clapper_found"] = missing == 0` 让前一张图的失败污染其后所有图——43/43 章都测到白闪，却有 11/14 个 sidecar 入库为 `false`。
- **数值门的盲区清单**（本轮实证，四类缺陷**全部**从门下漏过）：
  1. `qa_frames --check` 的冻帧判据是「逐句采样帧的 16×16 均值哈希两两比对」，而字幕带逐句变化保证了哈希必然不同 ⇒ **对「beat 内部整段静止」结构性失明**。看得见它的唯一办法：同一镜内跨句抽帧 + 裁掉字幕带（`crop(0,0,W,900)`）逐像素比。
  2. 同一判据对**图层遮挡**全盲（安全区侵入只查字幕框上方那条窄带），对**文字朝向 / 几何锚点**亦然（承 I-167/170/177）。
  3. `--compare` 的低 meanΔ 对小面积缺陷失明（角标只占画面 0.5%，承既有结论）。
  4. **payoff 时序错位没有任何门能拦**：它不改变任何一帧的「合法性」，只改变「落在哪句上」——只能靠「句边界帧 ± 语义」人工对位。
- **处理方式**：① 两处 `useShake` 补 `decay: true`，并**复测该镜运动剖面**——发现仅补 decay 会露出 11.8s / 12.5s 静止窗（永久抖动一直在掩盖它），故把抖动改成「在被绕过/被拒收的那一句上打一次」，同时把 `wall` / `[LEAK]` / `hi` 高亮全部重锚到各自的句边界，让运动在 beat 内连续；② 记忆条改「每根柱子在 `[前一清零点, 自己的清零点]` 窗口内涨满、到点 3 帧抹平」，清零点取 p1-03..p1-07，静止窗从 27.6s 降到 4.0s（末句时长）；③ `EvidenceBadge` 加可选 `top`（默认 44），两镜传 335；④ 五处 payoff 按旧范式把第二拍单独作 prop（`sumAt` / `clashAt` / `bumpAt` / `leakAt` / `hitAt`）；⑤ 两个 `at: 0` cue 改回锚定写法（单句 beat 完全等价），并给 `scene_cues()` 加「声明数 == 识别数」硬断言 + 给 `check_archify` 加「manifest 有图但无任何 cue 引用」判据（本轮两张未落镜即由它常驻 WARN 暴露）；⑥ `clapper_found` 改由本文件自身数据派生 `all(c["lead_sec"] ...)` 并重跑回填 11 个 sidecar；⑦ `probe_lead` 的 fps 改取每章 `measured_fps`。
- **后续防范**：
  1. **改动效时长参数后必须复测该镜的运动剖面**，不能只看「参数现在对了」——衰减/停止类修复天然会暴露被掩盖的静止段，这是必然的二阶效应而非意外。
  2. **提取式门一律自带计数断言**：任何「用正则从代码里捞对象再逐个判定」的门，必须把「声明数」与「识别数」对齐并在不等时 FAIL。少算不报错的门比没有门更坏——它会把错误数字写进交付文档。
  3. **per-file 标记只能由该文件自身的数据派生**，不得读循环外的累加器；写入前用「入库值能否由文件内容重算出来」自检。
  4. 新增**绝对定位**的画面元件或新档位时，枚举同镜所有 `position: absolute` 元件的 bbox 做交集判定；组件注释里的遮挡论证必须写明它覆盖了哪些元件、没覆盖哪些。
  5. 差值型进度（`max(0, a - b)`）的两个时长必须同源或显式错开，减项起点 ≥ 被减项终点。
  6. **「FAIL 0 · WARN 0」只是「没踩到已编码的判据」，不是画面正确性的证据**。承既有结论并补充本轮判据：新增视觉机制时，先问「如果它错了，现有哪条判据会响」——答案是「没有」就必须同时补判据或补目视清单。
- **同类问题影响**：`useShake` 的 `decay` 陷阱对全仓所有视频工程成立（`motion/` 是 frozen 七文件，只能在调用点修）；`EvidenceBadge` × `inset` 的遮挡判据对后续新增任何画中画档位成立；`scene_cues()` 的计数断言范式适用于 `check_script.py` 的 `SCENE_CALL_RE` 等同类提取式门。`evolution-timeline` / `autopilot-loop` 未落镜按「文档改为 12 张进片 / 14 张录制 + 门常驻 WARN」处理，接进成片属编排决策未做。内容门的 28 条「分镜陈旧」WARN 为既有债（冻结集同样有 30 条），本轮未动。
- **追记（2026-09-19 v4 代码评审，同 ISSUE 不另立条目）**：① 类静止窗又漏网两处，均在既有「已知欠账」清单之外——5-B 交集环 21 帧收窄后 p5-06/07 ≈9.3s、0-B 列名墙固定 stride 1.3s 完成后 ≈9.4s，两处均以「同句内抽两帧 + `crop(0,0,W,900)` 逐像素对拍」定罪（差分恰为 0）；I-188 修复时只对四空镜做了目视补齐，**镜内连续性**仍无机械化判据。已修：0-B 改 `useStagger(fit)` 铺满 p0-04..05（末格恰在染金前落定）+ 金列辉光 breathe 常驻；5-B 改三句三拍（入场 p5-05 / fitted 收窄铺满 p5-06「最小子集」/ 机密文案点亮 + 透镜弹跳 p5-07 + 辉光呼吸），同句对拍复验非零。「每句抽两帧裁字幕带像素对拍」可直接脚本化为镜内静止审计门，成本 ≈ 每镜两次 `remotion still`。

---

<a id="I-188"></a>

## I-188：I-187 复盘之后仍漏的两类画面缺陷：空镜与冻结素材异框（2026-09-19）

- **表因**：horizon-context-video v3 交付材料再次全绿（`qa_frames --check` 七幕 + 尾幕 FAIL 0 · WARN 0、`check_archify` FAIL 0、`tsc` 绿、逐 cue K1/K4 像素差 29/29、信源双指纹吻合），代码评审逐帧复核又抓到两类：① **四个镜近乎空屏**——3-A / 4-D / 5-A / 5-E 只渲染 `SceneTag` + 一个 archify cue，cue 只覆盖其中一句，其余 2042 帧（≈68s，占全片 7.5%）画面上只有幕标题与字幕；② **`fit='hold'` 切到末帧的瞬间画面突跳**——末帧 PNG 截的是 `.diagram-container` 元素（1516×788 / 1440×998 / 1856×716 各异），webm 是 1920×1080 整视口，同进 `ArchifyClip` 的 16:9 画框做 `objectFit: contain` ⇒ 图表标题行与底部注释卡消失、图形放大约 25% 并被裁边，13/29 个 cue 走 hold、合计约 26s 冻结段逐个中招。
- **根因**：
  1. **「镜里有 archify cue」被当成了「镜有画面」**。这四镜恰好是全片仅有的「没有 `Stage`、只有 full 档 `ArchifyRecap`」的镜；storyboard 给它们都写了自制装置（逐页验放扫描仪 / 管网台账 / 工牌与万能钥匙 / 贴标流水线），重写时只落了 archify 那一拍。**覆盖率的统计单位错了**：镜级看「有内容」，句级才看得出 14 句空屏。
  2. **冻结素材与运动素材不同构**。`page.locator(...).screenshot()` 与 `record_video_size` 是两套取景，长宽比随图而异；只要两者进同一个定比画框，`contain` 就必然在切换处跳一次。缺陷**只存在于两段素材的接缝上**，抽单帧永远看不到——K1/K4 自检把接缝两侧的差异读成了「句内有动效」的证据。
  3. **数值门的判据与缺陷正交**（承 I-187 结论并补两条）：空屏帧不黑（底色 `#0E1116` + 幕标题 + 字幕）所以黑帧判据不响；字幕逐句变化所以冻帧哈希必然不同；K1/K4 只在 **cue 区间内**采样，从不落在无 cue 的句子上。
  4. **提取式门的噪声被写成了文档基线而不是被消除**。`check_scenes` 把 cue 里的 `w('句id')` 字面量当成镜区间，恒定 28 条 WARN，storyboard 前言据此把验收基线写成「WARN ≤ 30 且全部属该类」——等于每次人工肉眼核对 28 行。而本仓早有现成约定（`claude-code-explained-video/P6Ending.tsx`：非 beat 用途不得写 `w('句id')` 字面形态）。
  5. **新目录出现第一批真实逻辑时没有同步扩 lint 覆盖面**。`episodes/*/scripts/` 原先只有三个薄包装，`archify_lead` / `archify_manifest` / `check_archify` 落地后仍在所有 lint 门之外（钩子锚定 `^apps/negentropy-influence/pipeline/`），`archify_manifest.py` 已漂移。
- **处理方式**：① 录制器末帧改截整视口（`page.screenshot()`），重录 14 图 / 43 章并重跑 `archify_lead` → `archify_manifest` → `check_archify`，43/43 末帧现为 1920×1080，hold 接缝前后帧对拍已同框；② 四镜按「母图推近 → archify full 锚句 → 机制装置」补齐，新增共享 `MechZoom` / `AskCard` 与本集 `PipeLedger` / `KeyVsBadge` / `IntakeBacklog` / `TagLine`，并把 `PageScanner` 改成可省略打码参数的「正演一次」形态与 3-B 共用同一 `Stage top`；③ 各 scene 加与 `at` 对称的 `dur('句id')` 取长辅助，29 处 cue 与新嵌套 Sequence 全部改用它，`check_scenes` WARN 28 → **0**，storyboard 基线同步收紧为「FAIL 0 + WARN 0」；④ pre-commit 的两个 influence ruff 钩子 `files:` 扩到 `^apps/negentropy-influence/(pipeline|episodes/[^/]+/scripts)/`。
- **后续防范**：
  1. **冻结/补位素材必须与它接续的运动素材同构同框**（同分辨率、同取景、同来源）。判据：两段素材进同一容器时，接缝两侧任取一帧，主体的位置与尺度必须逐像素可对齐。
  2. **画面覆盖率按句统计，不按镜统计**。新增「本镜每一句是否都有至少一个非字幕、非幕标题的可见元素」这一问，作为镜级自检的第一问；「镜里挂了 archify」不构成回答。
  3. **接缝类缺陷要抽成对的帧**。凡是「A 素材播完接 B 素材」的结构（hold 补足、跨镜同装置、archify 换章），抽帧计划必须是 `videoFrames-1` 与 `videoFrames` 成对，单点抽帧对它结构性失明。
  4. **提取式门的噪声优先用命名约定消除，不要写成验收基线**。把「人工确认 N 行 WARN 都属某类」变成「WARN 必须为 0」，噪声才不会掩盖真漂移——本轮 `@breathe` 那条真 WARN 正是在 WARN 归零后才浮出来的（storyboard 声明了 P3 未调用的动词）。
  5. **扩 lint 覆盖面前先排除证据快照类目录**：`episodes/*/research/source-archive/` 是按固定提交归档的第三方源码，实测有 116 处报错、12 个文件会被重排，进门即毁保真度；故用 `(pipeline|episodes/[^/]+/scripts)` 精确模式而非整棵子树。
- **追记（2026-09-20 v5 扩产，防范 2 已落地为自动门）**：`check_archify_coverage.py` 上线并由
  `pipeline.py check` 自动串联（无 flag——忘带 flag 即检查面静默缩小，I-168 形态）。三个维度：
  句级 cue 锚定率（总体 + 分幕下限，整幕零锚 FAIL）、丰富度地板（图/cue/被引用章比，`[archify]` 六键
  入 config.py SCHEMA、默认宽松、本集 toml 定稿为决策记录）、匹配度（分镜声明↔cue 双向对账 + 章 token
  可解析 + 同 slug 播放单调性 WARN）。先红后绿验证：扩产前首跑即红（P0/P6 整幕零锚 + 5 个章节重命名后
  的陈旧 storyboard token——恰是 I-187「提取式门带计数断言」要抓的形态）；探针证伪了 note↔锚句
  关键词重叠判据（29 cue 里 28 个重叠 <0.2，假阳性 96.5%），未收录。cue 提取器上移为中心脚本单一事实源，
  episode `check_archify.py` 改 import。另：cdp 高清录制上线时发现 `Page.startScreencast` 激活与场记板
  白闪存在竞态（19/86 章白闪丢失 → lead=0 → 白闪帧进正片），修法 = 录制前 300ms 预滚泵 ack，86/86 全命中。
- **同类问题影响**：`ArchifyClip` 的 `endStill` 机制对后续任何集成立，改录制取景必须连带重录全部末帧；`dur('句id')` 约定应推广到所有用 `ArchifyRecap` 的集；`planning.md` §三 承诺的「母图全片出现 10 次（展开 1 + 每机制推近 7 + 合拢 1 + 塌方 1）」本轮补到 6 次（展开 1 + M2/M5/M6/M7 推近 4 + 塌方 1），**M1@2-A、M3@3-C、M4@4-A 三处推近与 P5 合拢仍缺**——那三镜本身有装置不空屏，属母题完整性欠账而非缺陷，另轮处理。3-B（p3-05..08，≈19.9s）扫描条 21 帧走完、p3-06/07/08 无专属动效且 storyboard 承诺的「代理识别灯 breathe」在代码里不存在，与本轮四镜同类，同样另轮处理。

---

<a id="I-189"></a>

## I-189：v4 评审收口：终端「真实输出」实为改写、5-F 映射方向写反、6-B 栅栏边界闪断与装置计数失实（2026-09-19）

- **表因**：v4 交付后的代码评审发现四处：① 五条代码走廊的 TerminalLog 行是改写文案——`[LEAK]` 标记在 lab 里不存在（selftest 只打 `[PASS] <sid>: <detail>`），narration.md 画面备注承诺的是第三套字符串（`[D5 PASS] leak == blocked,…`），而 README/storyboard/planning 均声称「滚真实 selftest 输出」且这些镜压着【一】本仓原型实测输出角标；planning 新规「D1–D10 只进角标与终端输出」也因此落空（D 编号画面上无处出现），5-D 的 storyboard/narration 承诺「终端 D9」但场景根本没渲染 TerminalLog。② 5-F 代码走廊把 `TAG_MAPPING` 方向写反：真实 lab（:805）是系统标签→用户标签（`{"CONTACT_INFO": "pii"}` + 元组查表），画面呈用户标签→系统标签列表 + 交集扫描，行尾注释与所示字典自相矛盾。③ 6-B 的 Fences 重挂载且 `at` 缺省 0，在 p6-06→07 边界把已全亮的栅栏清零再 stagger 弹回（同变更里 P5 刚用「HUD 提到镜外常驻」修过的同类闪断）。④ planning/storyboard 写「20 个装置」，清单实列 25 项（母图归 ① 层后 24）。
- **根因**：
  1. **「终端卡滚真实输出」的承诺没有对应的执法点**：TerminalLog 是自由文本，改写不触发任何门；证据分级的保真度约束只写在了文档里。
  2. **代码走廊的「节选压缩」没有方向校验**：五处走廊四处保义压缩、一处把映射的数据流方向写反，caption 的 `:行号` 锚点反而放大了误导（观众会拿行号去对源码）。
  3. **跨镜常驻装置没有复用 P5 已确立的修复范式**（HUD 提镜外 / 抑制重入场），修复模式没有回扫同类调用点。
  4. **文档计数是手维护的**，清单增删后计数不重算。
- **处理方式**：① 实跑 `--selftest` 取逐字节原文，五条走廊的终端行全部改为 verbatim 摘录（含前导两空格，长行靠 `pre-wrap` 折行）：2-B→D6、3-F→C2+D5、4-E→E1b+D8、5-D→D9（新增 TerminalLog，兑现 storyboard 承诺）、5-F→D10（E3 正向对照因纵向预算未入画）；D 编号随之回到终端、满足 planning 新规；narration.md 五处画面备注与 source-notes §十一 表格同步改为原文引用，并加「终端行不得改写」口径；5-G 的「终端 D4」措辞改为「NumberClash 数字卡（非终端行）」。原文长行折行后挤占字幕安全带，4-E 合并 def 签名两行为一行并去 prompt 行、5-F 代码走廊压缩为 5 行 + Stage top 350→320（须低于 inset 底边 315+5），抽帧复测底边回到 ≤920。② 5-F 代码走廊改为真实方向（`TAG_MAPPING :805` / `TAG_POLICY :807` / `policy_for :816-821` 节选），caption 改 `:805 内 :821` 对齐「:X 内 :Y」压缩节选惯例。③ `Fences` 加 `entered` prop（stagger 结果恒 1），6-B 传入以承接 6-A；6-D 的重新立起有 storyboard 背书、不传。④ planning.md/storyboard.md 计数改 24，并把「大厦剖面母图」从装置清单移回 ① 母图层注记。
- **后续防范**：
  1. **凡是文档声称「真实输出/原文」的画面元素，验收时必须与源输出做逐字 diff**（本轮即 `diff <(grep PASS /tmp/selftest.out) 场景字符串`）；自由文本组件承载「引用」语义时，改写即违规。
  2. **代码走廊上屏代码与 caption 行号做方向/语义抽检**：压缩可以，方向不能反；`hi` 高亮行改索引后须重对 `:行号` 锚点。
  3. **修一类闪断后回扫同组件的所有调用点**（HUD/栅栏/常驻角标同为「跨镜常驻」家族）。
  4. 文档内「N 个 X」计数随清单同改，或干脆不写计数只留清单。
- **同类问题影响**：终端保真口径对全部用 TerminalLog 的集成立；`Fences.entered` 范式适用于任何「同装置跨连续 beat」的复用；v4 成片如已渲染，本轮改动涉及 2-B/3-F/4-E/5-D/5-F/6-B 六镜的画面，**需重渲后才反映到成片**（口播与时长零变化）。

---

<a id="I-190"></a>

## I-190：动效图例对文案覆盖不足 + archify 画中画看不清：2× 扩产与全屏切换的系统性收口（2026-09-20）

- **表因**：horizon-context-video 在 #1152 扩产到 33 图/73 cue 后，逐字稿 187 句中大量具体事例（外挂词典漂移、官方三句、粒度重算、权限回收时间线、治理≠验证等 36 处缺口）仍无动效图例演示；archify 录制画面以 640×360 右上角画中画与自制装置同屏，无法直观看清。
- **根因**：
  1. 覆盖门只有四个阈值（图数/cue 数/锚定率/章比），**没有密度、连续性、分幕比例、图型多样性维度**——「33 图」达标的同时可以留下 7 句连续无图的长窟窿与 lifecycle 图型空白；
  2. inset 画中画是「同屏分带」时代的产物，显示面积只有全屏档的 26%；
  3. 两张整图（autopilot-loop/evolution-timeline）录而未接线，只 WARN 不阻断迭代。
- **处理方式**：
  1. 覆盖门新增六维判据（最长无锚 run / 分幕锚定率 / cue 密度/分 / 图型多样性 / forbid_inset / 同句排他 + 第 4 道 dur 单参形态断言），sidecar 落 `type` 字段（record_archify --type + 存量回填脚本）；
  2. inset 档整体删除（tsc 执法完备性），三分法切换（嵌套子窗 / ArchifyYield 淡出 / 画框直遮），42 处全屏化；
  3. 34 张新图 author→verify 双阶段流水线（33/33 全过）+ 13 闲置章接线 + 2 挪锚；终态 67 图/162 章/156 cue、锚定 83.4%、密度 10.3/分、图型 5 种、最长无锚 4 句、FAIL 0 · WARN 0。
- **后续防范**：
  1. 阈值即验收声明：任何用 archify 的集低于本集 toml `[archify]` 六维线，`pipeline.py check` 直接红；
  2. **工单/分镜里的「空档句」前提必须对照 narration.json 实存句集核验**——本次 p1-23 是跳号句（不存在），据此建的嵌套窗 tsc 与覆盖门全放行、渲染期才抛「未找到句 id」（非 cue 的 at()/dur() 引用不在任何门的形态断言内）；
  3. 跨实例背靠背（含镜界——beat 间无 sceneGap）必须给后挂实例 `lead={false}`，enters 判定只在单实例内生效；
  4. 装置与图的视觉主权「一句一主」：被图整镜接管的装置退役清退（连 helper/import），独有隐喻装置保留可见岛。**⚠️ 本条漏了半步——分镜「动效」列必须与「画面」列同批回收，否则承诺留在表里、以 WARN 延后暴露：见 I-191。**
- **同类问题影响**：六维门与 forbid_inset 对所有用 archify 的集生效（默认宽松地板，本集收紧为策略声明）；p1-23 类坏句引用建议后续在 check_script 加一道全量 at()/dur()/w() 句 id 存在性断言（本轮以渲染抽帧拦截）。

---

<a id="I-191"></a>

## I-191：装置清退只改了分镜「画面」列：30 条动效 WARN 里 19 条真退役、9 条陈年假标注、2 条门误报（2026-09-21）

- **表因**：`check_script --check-scenes --check-motion` 在 horizon-context-video 上稳定报 `FAIL 0 · WARN 30`
  （0-A/0-B/0-C · 1-B..1-E · 4-A..4-E/4-G · 5-A/5-E · 6-A..6-F），而该集 `storyboard.md` 表头自述的判定基线是
  「FAIL 0 + WARN 0，出现任何 WARN 都是真漂移」。按镜级复算更严重：**75 条 `@token` 里镜级为真的只有 14 条**，
  另有 31 条是「同幕别的镜用过就算过」的假通过，门一条都没报。
- **根因**（30 条按病理分三类，不可一概而论）：
  1. **A 类 19 条 · 真退役**：#1153（`f35d546d`「archify 画中画档退役，全屏独占切换改造七场景」）按「视觉主权一句一主」
     清退约 1000 行自制装置（TerminalAsk/ColumnWall/ThreeDefs/OfficialLadder/WrongPage/StampedAnswer/PipeLedger/
     ThreeGates/KeyVsBadge/TagLine/RentedSmart 等，`scenes/` 净 +879 / −1911），**同一提交重写了分镜「画面」列，
     却让「动效」列 45/45 镜逐字未动**——装置没了，承诺留着。
  2. **B 类 9 条 · 陈年假标注**（`0-B@progress` `1-B/1-D/1-E@stagger` `4-A@shake` `4-C@spring` `4-G@spring`
     `6-B@progress` `6-F@draw`）：用 `git show ec9043ec:` 重放证实，**这些镜在 #1153 之前本镜就没有对应 hook**
     （HalfWall 两版都只有 `useProgress`、「四方印鉴」装置在任何一版代码里都不存在、「蓝图 draw 铺开」从未被画过），
     靠**幕级粒度**蹭同幕别的镜过关。#1153 只是搬走了替它背书的室友。**门的幕级归属会把假标注养到暴露那天，
     暴露时又伪装成本次回归**——归因写错就会把陈年债记到别人的提交上。
  3. **C 类 2 条 · 门误报**（`6-A/6-C@progress`）：这两镜挂着 `EvidenceBadge`，其首行即 `useProgress`
     （`components/devices.tsx:30`），动效真实存在；门只扫 `scenes/*.tsx`（`check_script.py:347-357`）看不见。
  4. **验收口径先被放宽，回归才得以过关**：本集 README 验收行在 `fed3b321` 写的是「FAIL 0 · WARN 0」，
     到 `ec9043ec`（#1152）被缩成只剩「FAIL 0」；#1153 在这个已放宽的口径下引入 30 条 WARN，无人拦截，
     其验收清单亦未列 `--check-motion`。
- **处理方式**：不改场景代码、不重渲染——逐镜比对句区间与 cue 锚句证实**动效整条消失的镜每一句都有 cue、
  archify 整镜接管、零视觉空洞**（有未覆盖句的恰好只有保留了自制装置的 4-C/6-A/4-G/6-F/1-B-p1-15）。
  只回收分镜「动效」列，且按镜级一次性收口：
  1. **45 镜全表对账**，token 75 → **23**（删 61 = 30 WARN + 31 幕级假通过；补 9 条此前漏声明的真实调用：
     2-E `@impulse` · 2-F `@spring` · 3-C `@spring @progress` · 3-E `@progress` · 5-B `@impulse @breathe` ·
     5-F `@stagger` · 6-F `@stagger`）。改后各幕 token 集与该幕 scene 文件实际调用集**逐幕相等**，
     且每条保留 token 在镜级也能指到行号。
  2. **34 镜转零 token**，四句定型措辞（纯图主控 / + 证据角标 / + HUD 点柱 / 装置镜实态），
     统一以 `（本镜无动效 hook）` 收尾；C 类与装置层动效改为**散文点名承担者**（devices.tsx / ArchifyClip / CodeWalk），
     真话不丢、门不误报。
  3. 修正 12 处失实散文（1-E「角标 impulse 一闪」本镜根本没有 EvidenceBadge、2-G「时间轴 draw」实为纯函数
     `progress`、3-C「承重墙 draw」实为 `useSpring`、5-F「断口 shake；绿线 draw」两者都不存在、
     6-A「第一道 dim 压暗」实为样式分支等）；2-D「静态对照」与 4-F「静态意象卡」两处**既有先例本身也已失实**
     （两镜已转纯图主控、连 `Stage` 都没有），一并改正。
  4. storyboard 表头写死 `@动词` 判据与 `（本镜无动效 hook）` 的准确语义；README 验收行复位为 FAIL 0 · WARN 0；
     `skills/06` 补两条配套铁律。
- **后续防范**：
  1. **装置清退必须同一提交改三处**：scene 代码 + 分镜「画面」列 + 分镜「动效」列。只改前两处，第三处会以 WARN
     延后暴露，且幕级粒度下只暴露一半。I-190 防范 4 写了「退役清退（连 helper/import）」，**唯独漏了分镜同步**。
  2. **提取式门的粒度即盲区**：加严路径已明确——按 `<Sequence name="N-X">` 切段后再提取 `useXxx(`，把归属收到镜级。
     本轮以「表头写死镜级判据 + 表内 45 行镜级取证」建人工不变量，**门的加严另轮**（改门牵动全部 10 集：
     `context-layer-video` 现有 45 条 motion-WARN 且含 `@snap/@flip/@rotate` 三个词表外动词——它们其实是
     `SpringPreset`/`EnterKind` 预设名，词表从 `export function use(\w+)` 派生，结构性地无法表达预设；
     另有 7 集 storyboard 零 token 属「恒绿空过」）。**禁用「一跳 import 闭包」修门**：实测 WARN 30→13，
     被洗绿的 17 条里 8 条是 A 类真退役（`devices.tsx` 里零引用的 `SplitCompare`/`AskCard` 会让 P0 白拿 stagger）；
     两跳更糟——42/45 镜挂 `ArchifyRecap`→`ArchifyClip`，`@spring` 与 `@progress` 将在全片不可证伪。
  3. **「门看不见」不等于「可以不写」**：装置层动效必须进散文并点名承担者，只是不进 `@token`；
     反过来任何 `@token` 都必须能在本幕 scene 文件里指到行号。两条同时成立才算对账完成。
  4. **验收口径不得在散文里被无声改小**：README 的门清单是契约，缩写一次就等于把回归合法化。
- **同类问题影响**：幕级盲区对所有用 `--check-motion` 的集成立（`context-layer-video` 同法待对账）。
  ⚠️ **动效列禁照搬画面列的 `archify` + `full`/`inset` 字面标注**——`check_archify_coverage` 的 `ANN_COUNT_RE`
  扫 storyboard **全文**而解析数只取画面列，多一处命中即 **FAIL**（本轮实测：表头警示语误写该字面量，当场
  107≠105 红门）；同理禁写 `@archify` 之类非动词表标记（触发「不在词表」WARN）。
  **本轮只动动效列，以下同源债另轮**：① 分镜**画面列**八处失实（1-D 剖面展开 / 1-E「HUD 首次点亮」实为
  `PillarHUD lit={0}` 一根不亮 / 2-D 静态对照卡 / 3-A 扫描仪 / 4-F 探照灯 / 4-G 四方印鉴 / 5-D 双钟+代码走廊④ /
  6-C 塌方剖面+NumberClash），改它会动覆盖门的标注计数断言，须与 `check_archify_coverage` 同跑；
  ② `planning.md` 计数失实——「母图全片 10 次」实存 1 次（`MechZoom` 仅 `P3Gate.tsx:143` 一处引用）、
  「24 个装置」实存 8 个；③ `devices.tsx` 的 `SplitCompare`/`AskCard` 全仓零引用，属 I-190 防范 4 的清退遗漏，
  且是未来任何 import-closure 改门方案的污染源；④ `skills/05` 把动效列定性为「对实现者的设计指令」、
  `skills/06` 定性为「事后意图摘要」，两份规格互相矛盾，需裁决。

---

<a id="I-192"></a>

## I-192：成片 47s 处 p0-10 句尾「Context」读成「Context text」：TTS 尾音节重复采样被 tts-store 逐代继承 + ASR 验证自证陷阱（2026-09-21）

- **表因**：horizon-context-video 成片约 47s 处，「这集拆一拆 Snowflake 的解法：「Horizon Context」。」句尾的 *Context* 多读出一个尾音节，听感 "Context text"。
- **根因（两层）**：
  1. **采样层**：IndexTTS 自回归采样在「中文句 + 句尾英文 token（全角引号+句号收尾）」上高频把 `-text` 拖成独立音节/复读尾簇。原坏 take 4.73s（多出 ~0.4s 摩擦尾簇）；首轮盲重掷 4.28s 仍带同型缺陷（ASR "Context Tabbed"）——**该位置缺陷率约 50%，盲掷不可收敛**。坏 take 自 v4 起被机器级 tts-store 按 digest 逐代继承（恢复 187/187 句零重合成＝把缺陷一并继承），历轮 QA 全在视觉侧，成片音频无听审。
  2. **验证层（本次最大教训）**：首轮「新 take 已验证干净」的结论是**错的**——复验时给 faster-whisper 传了 `initial_prompt="…Horizon Context。"`，等于把期望答案喂给判据，模型倾向复述 prompt 压掉异常；去掉 prompt 后同一 take 立即现形（"Context Tabbed"）。凡 ASR 验证**一律禁传 initial_prompt**，prompt 只可用于格式引导、绝不可含被测内容。
- **处理方式（定稿）**：CMU 音素标注治本——narration.md 写 `<Context|K AA1 N T EH2 K S T>`（英文专名走 pron_marks.py 的 ARPAbet 通道，重音 AA1 在首音节、辅音簇 K S T 收尾不带元音，锁死读法）；`strip_marks` 后 `text`（字幕/字数）零变化，仅 `ttsText` 带标注 ⇒ digest 自然变化只重配该句。标注锁音素但韵律仍随机（首轮标注 take 又踩 "Context Con"），故仍需**重掷循环 + 逐 take 无偏验证**（第 2 掷干净，4.20s，zh/en 双档转写与逐字稿一致、尾部无多余有声单元），定稿 take 回存标注版 canonical digest。同型句排查：p1-16 / p1-24 / p6-23 无偏转写均干净，未扩改。终片 27336 帧，字幕随 captions 再生（p0-10 现 42.50–46.70s）。
- **后续防范**：
  1. **ASR 抽检门**（候选管线门，本次未落地）：终渲前对句尾英文产品名的句子跑无偏 ASR-与逐字稿 diff；裁决组合 = whisper medium zh+en 双档 + 尾部能量/ZCR 切分（独立齿擦音簇 ZCR>0.25 即多余尾簇）+ 成片内嵌波形与源 take 包络互相关（≥0.99 即同一音频）；whisper small 不可用于裁决（对 TTS 短音频尾 token 幻觉率高）。
  2. 句尾英文词读法一律**标注兜底**，不赌采样；标注拼写须过 `pron_marks.validate`（CMU 音素 + 重音 0/1/2）。
  3. 撤销标注类改动会使 digest 回退到旧值、静默恢复历史坏 take——死 digest 下的已知坏 take 应改名隔离（本次 `*.bad-*` 留档于 tts-store）。
- **同类问题影响**：已上线三集 + 本系列所有「句尾英文词收尾」句子均建议按 §1 组合判据抽检；换新 worktree 重建时 tts-store 会继续按 digest 继承任何既有缺陷 take，修复须显式重掷或加标注换 digest。

---

<a id="I-193"></a>

## I-193：科普视频流水线机制外置为公开 skill（vibe-video）：机制/内容分仓与存量口径迁移（2026-09-21）

- **表因**：`apps/negentropy-influence` 内机制（`pipeline/` 全树 + `.agent/skills/science-video-pipeline` 路由壳）与内容（`episodes/`、`series.json`、`source-map/`、`voices/`）同居一仓——机制每次演进都要挤本仓发布列车，而它对任何「论文/文档/代码 → 科普视频」工作区通用，本仓只是第一个消费者；反之本仓的内容交付节奏也被机制的 lint/依赖面牵连。
- **根因**：机制与内容的变更节奏不同源。机制是可独立发版的公共基建（应有自己的仓、自己的测试与版本），内容是随本仓 `series.json` 发布顺序走的交付物；同居一仓时二者在 uv workspace 边界、pre-commit files 锚定、依赖扫描面上互相耦合——「复制适配不做共享包」的隔离只做到了集与集之间，没做到仓与仓之间。
- **处理方式**：
  1. **机制外置抽取**：`pipeline/` 全树与路由壳迁入公开 skill 仓 [vibe-video](https://github.com/ThreeFish-AI/vibe-video)（MIT），实测全绿后发布，安装于 `~/.claude/skills/vibe-video`；本仓收敛为内容工作区（`.influence-root` 哨兵，skill 兼容识别）。
  2. **包装器解析器化**：全 10 集 34 个集侧脚本（30 薄包装 + horizon-context 4 件 archify 辅助）不再内嵌机制，改转发 skill 解析器执行。
  3. **voices 迁工作区根**：`pipeline/voices/` → `voices/`，`tts.ref` 口径改为工作区根相对；缓存摘要内容寻址（只含字节 sha1 不含路径），存量句缓存零失效。
  4. **钩子 skill 依赖**：pre-commit 两 ruff 钩子与 series-consistency-check 改锚工作区包装器（`apps/negentropy-influence/scripts/`），依赖已安装的 vibe-video skill，缺席即大声失败而非静默跳过。
  5. **11/11 陈述刷新**：Definitions Registry 物化口径 11/12 → 11/11（`science-video-pipeline` 随外置删除，盘上 11 个 SKILL.md 已全部入库）；对应两图（`core/framework--engine-interior`、`design/skills--management-ui`）的 HTML/PNG 重生成须走 archify 管线，作为具名跟进项登记在此——在此之前 `framework.md` 内嵌 PNG 仍显示 11/12，勿手改 HTML。
  6. **受检面声明化**：check_series 的工程级受检面（规则 2/3/5 扫 knowledge-map 与 CHANGELOG）改由工作区根 `vibe-video.toml` 的 `[check_series] project_globs` 声明，语义不变。
- **后续防范**：
  1. **既有 checkout 升级后的 voices 搬迁**：gitignored 的参考音频不随 git 走——若旧 `pipeline/voices/` 下存在 `.wav`，须先 `mv` 到工作区根 `voices/` 再跑 TTS（否则按新口径找不到样本、整集重合成）；**全程严禁 `git clean -xdf`**（同 PR #1111 搬迁纪律）。
  2. **钩子的 skill 依赖是显式前置**：新环境 clone 本仓后须先安装 vibe-video skill 再跑 pre-commit；缺席是大声失败，不许为「让钩子过」降级为静默跳过。
  3. **引用口径**：文档新增对机制的引用一律写 skill 仓 GitHub 绝对 URL（`https://github.com/ThreeFish-AI/vibe-video/blob/main/<skill 内路径>`），不再写仓内相对路径——机制文件已不在本仓，相对链必死。
- **同类问题影响与注意事项**：
  1. **HTML/PNG 重生成跟进项（具名登记）**：`docs/assets/mermaid/core/framework--engine-interior.mmd` 与 `docs/assets/mermaid/design/skills--management-ui.mmd` 标签已改 11/11，对应交互 HTML 与双主题 PNG 尚未重生成（须走 archify 管线 + capture 重采，勿手改）；在此之前两图产物与 `.mmd` 口径暂时不一致。
  2. **接受的残留**：分集冻结档 `.tsx` 内指向已迁文档的注释按原样保留——改动会触发 `verify_skeleton` 指纹漂移门、迫使全系列重登记，以「注释陈旧」换「指纹稳定」是本轮显式决策，勿顺手清。
  3. 机制侧后续演进（含 check_series 六规则判据调整）一律改 skill 仓并发版；本仓只持内容、发布顺序与工作区配置。

### 附带发现（预存漂移，非本 PR 引入）

- `context-layer-video/script/narration.json` 相对 `narration.md` 存在**预存陈旧**（HEAD `c8b9aea2` 即如此：md 首句「你可能有个常用的 AI 助手」vs json「你身边可能也有个…」，13 句文本不一致）。抽取 PR 的派生确定性回归（4 集 build）将其暴露；按「抽取不动内容」纪律本 PR 回滚该文件保持原样，**修复（重跑 build 提交新 json）应另开内容侧 PR**，注意该集 status 注记其成片已交付（json 陈旧不影响已渲成片，仅影响后续重渲的口径基线）。

---

<a id="I-194"></a>

## I-194：Skills 激活层悬空：Layer 1 目录指示调用的 expand_skill 从未挂载，连带 R6-b 在线 canary 门恒被跳过（2026-09-23）

- **表因**：[Agent Skills 规范精读](../research/agent-infra/230-agent-skills-standard.md)（当时的一代精读 090 现已并入其内）做本仓映射时发现，`format_skills_block` 在每个注入技能的 Agent 目录末行写死「To use a skill, call expand_skill(name) to retrieve its full template.」（`agents/skills_injector.py:357`），但 Agent 树内没有任何 Agent 持有该工具；多份文档（Skills 设计 §2/§3.2、172 §11、HZ-9、013 §12.4 16+4 映射表、skills-advanced / skills-paper-hunter 用户指南）却把「LLM 自主调用 expand_skill」写成已实现。
- **根因**：Phase 2（#459）实现了 `expand_skill` / `list_available_skills` / `fetch_skill_resource` 三件工具并在 `agents/tools/__init__.py:28-29` 导出，但**从未登记进 `TOOL_REGISTRY`**（`agents/tools/registry.py:64-92`）。六翼 `NegentropyToolset` 先按白名单过滤（`_dynamic_tools.py:121`）、再经 `TOOL_REGISTRY.get()` 解析（`registry.py:129`），根 Agent 仅挂 `log_activity` + `preload_memory_tool`（`agent.py:248`）。`git log -S "expand_skill"` 在 faculties / agent.py / registry.py / `_dynamic_tools.py` 上零命中，说明从未绑定过。「目录承诺的激活路径」与「实际挂载的工具」之间**没有任何机器门禁**，所以缺口能在 Phase 2 → Phase 3 → 进化闭环（#1038）多轮迭代中一直隐身。
- **二阶影响**：Skill 进化 R6-b runtime canary 在线 error-rate 门以窗口内 `expand_skill` 真实调用（`tool_invocations`）为样本（`engine/evolution/handlers/skill.py:428-480`）。样本不足 `SKILL_RUNTIME_CANARY_MIN_SAMPLES = 10` 时返回 `hold`（`engine/evolution/decision.py:282`、`:444-445`）。调用恒为 0，所以**在线门恒被跳过**，技能晋升实际只由离线复评门裁决。
- **处理方式**（本次只分析不改码）：
  1. 在 [机制映射汇总的 SK-M3](../research/mapping-negentropy.md) 给出二选一方案：(a) 兑现契约，三件工具入 `TOOL_REGISTRY` 并挂载到消费 Layer 1 的 Agent，`name` 参数按可见技能枚举约束，无技能则不出目录、不注册工具；(b) 收回承诺，删 Layer 1 末行指令，在 141 与设计文档中注明 R6-b 在线门不可用。
  2. 在设计 SSOT（`docs/concepts/design/skills.md` §3.2 与 §2 表）和 172 §11 加校正指针。其余文档的表述在方案 (a) 落地后会自动重新成立，暂不改写，以免与 M4 决策打架。
- **后续防范**：
  1. **契约即门禁**：落地 (a) 时补集成测试，断言「目录声明的激活工具名 ∈ 该 Agent 实际挂载的工具名」。凡 prompt 里写死工具名的地方，都应有同构断言。
  2. 文档把某条链路标 ✅ 前，须核到「工具被哪个 Agent 的 `tools=` 实际持有」这一层，不能停在「函数存在 / 已导出」。
- **同类问题影响与注意事项**：
  1. `fetch_skill_resource`（Layer 3）同样未挂载，typed resources 只能经 REST / 调度器间接生效。
  2. 其他在 system prompt 里点名工具的注入器（如引用协议、记忆提示）可能有同类「承诺—挂载」漂移，可按上述断言模式排查。
  3. 选方案 (a) 时须同步评估 `is_global` 技能注入所有 Agent 的描述体量，以及目录注入防护（SK-M15 / SK-M5）：挂载后目录不再只是展示，会变成真实的调用入口。

---

<a id="I-195"></a>

## I-195：交互式对话 → 长期记忆链路断开 + 映射取证牵出的 7 处漂移：add_session_to_memory 零调用方、consolidation_jobs 只入队无消费者、force_refresh 被 TypeError 吞掉（2026-09-24）

- **表因**：[机制映射汇总的 OV 域](../research/mapping-negentropy.md) 对齐 M-d「会话两阶段提交」时发现：本仓交互式对话的内容**不会自动沉淀为长期记忆**——`add_session_to_memory`（`engine/adapters/postgres/memory_service.py:84`）在全仓（含 UI/BFF）没有任何调用方；ADK Runner 也不会自动调用（venv 内 `google/adk/runners.py` 零引用），唯一暴露路径 `PATCH /apps/{a}/users/{u}/memory`（`google/adk/cli/api_server.py:1428`）本仓 UI 未调用。
- **根因**：富化层在对话路径上没有「供给入口」。`consolidation_jobs` 表（迁移 0043/0044）由调度 handler 调 SQL `trigger_maintenance_consolidation` 入队（`schedulers/handlers/memory_automation.py:173`），但**全仓无消费者**——`fast_replay` / `deep_refection` 两种任务类型从未被生产过（025 §4.3 描述与事实不符）；`create_postgres_memory_service(consolidation_worker=None)` 默认不注入 worker（`engine/factories/memory.py:104`）。Routine 路径有 fire-and-forget 提炼（`orchestrator.py:1393`）佐证断链是「交互式独有」。对比先例：OpenViking 把「会话→记忆」做成 Phase 1 同步归档 + Phase 2 异步提炼 + `.done` 水位的显式提交链，缺口在其设计里有直接对位物。
- **同批取证发现的 7 处漂移**（详表见[机制映射汇总](../research/mapping-negentropy.md)「OV 取证副产物」）：D1 `ContextAssembler.assemble()` 只有单测调用，013 §6.5 宿主更正 / 025 §6.3 曾把它写成「自动注入通道」（实际生产读取仅 `get_memory_summary()` 回退）；D3 SummarizeStep 传 `force_refresh=True` 因 `get_or_generate_summary` 签名无此参数抛 TypeError 被降级吞掉（`summarize_step.py:40` vs `memory_summarizer.py:93`），强制刷新从未生效且摘要是 24h TTL 不感知源变化；D4 ConflictResolver docstring 宣称三阶段检测、实现只有规则；D5 `save_to_memory` 直写 `embedding=None` 不去重不审计且无回填，对 vector/hybrid 不可见；D6 `_fetch_memory` 按 UUID 读 Memory 不校验 user/app（`agents/tools/skill_resources.py:167`）——**I-194 方案 (a) 挂载前必须先修**，否则成为跨用户读取通道；D7 013 旧版 §12.7 #9「L1/L2/L3 ✅」与 I-194 结论矛盾待回写（2026-10-10 版＝§12.4 承载）；D8 memory_pipeline_prompt 进化面只有 fact extractor 消费，summarizer/reflection 晋升是运行时 no-op。
- **处理方式**（本次只分析不改码，落地建议见[机制映射汇总](../research/mapping-negentropy.md)「HZ 与 OV 落地建议」）：
  1. **做**（建议独立 PR，先于 013 Phase 1）：会话巩固触发器（复用 `title_inspector` 的「事件水位差 ≥Δ 且空闲 ≥T」范式）+ `consolidation_jobs` 消费者（`FOR UPDATE SKIP LOCKED` 执行 `_simple_consolidate`）+ `threads.metadata.consolidated_at_event_seq` 水位；巩固 diff 写 `consolidation_jobs.result` 并接 UI `/memory/audit`；修 D3 签名并把 TTL 换成源水位判据。零新表。
  2. **写**：013 #9 状态行校正（§12.4）与宿主更正（D1/D7，§6.5）；025 §4.1/§4.3 与事实不符处回写。——**013/015 侧已销账（现行锚：013 §12.4 #9 校正、§6.5 宿主更正、§8.2 会话巩固三件套并入、汇总文档 OV 蓝图对位表同步（发现源登记另见同汇总「OV 取证副产物」）；「做」面仍开放）。025 §4.1/§4.3 回写未做仍开放**（2026-09-28 评审发现销账口径过早并收窄：025 在重铸分支零改动，其 §4.1 仍把 add_session_to_memory→consolidation_jobs 写成在跑链路）
  3. **暂缓**：M-a 统一 URI（与 013 ADR-1 冲突，只取寻址不取存储）、typed query、目录递归（YAGNI 触发条件见[机制映射汇总](../research/mapping-negentropy.md) OV-5）。
- **后续防范**：文档把链路标 ✅ 前须核到「调用方/消费者存在」这一层（与 I-194 同款断言纪律：函数存在 ≠ 链路存在）；「队列表」类设计须与消费者同一 PR 落地，否则只入队的表是 silent no-op 的温床。
- **锚点体例注记（2026-10-14）**：生产代码注释中的「013 2026-10-10 版；原注 §N.N」为改锚前旧注释引数的存档——「原注」指向注释自身历史（部分号出自 `docs/concepts/design/self-evolving-agents.md` 设计文档、部分为更早 013 代），非退役版 013 文档节号，回查以现行锚为准。

---

<a id="I-196"></a>

## I-196：中文关键词检索失效：memories 与知识库的 tsvector 用 english 配置，整段汉字被切成单个 token，tsvector 关键词腿对中文子串全部落空（2026-09-24）

- **表因**：[机制映射汇总的 HM-M10](../research/mapping-negentropy.md) 对齐 M10「CJK 分词索引」时发现：Hermes 为中文专门建了 `cjk_unicode61` bigram 与 trigram 两套 FTS5 索引，而本仓混合检索的关键词腿对中文几乎不起作用。本机 PostgreSQL 16.14 只读实测：`to_tsvector('english','用户偏好先给结论，少铺垫')` → `'少铺垫':2 '用户偏好先给结论':1`；以 `plainto_tsquery('english','先给结论')` 匹配为 `f`，只有整段原串 `'用户偏好先给结论'` 才为 `t`。
- **根因**：迁移 `0047_memory_hybrid_search_function.py` 的触发器写死 `to_tsvector('english', content)`（`:58`，回填 `:89`），`negentropy.hybrid_search()` 与 `_keyword_search` 用 `plainto_tsquery('english', …)`（`:146`/`:151`、`engine/adapters/postgres/memory_service.py:1255`/`:1260`）；知识库的 `search_vector` 由 `0001_init_schema.py:914` 的 `tsvector_update_trigger(search_vector, 'pg_catalog.english', content)` 生成，查询同款（`knowledge/retrieval/repository.py:841`/`:848`）。PG 默认解析器把连续的非 ASCII 字母序列当成一个 word token，`english` 词典对中文不做切分。源头：0047 以 `docs/reference/cognizes/engine/schema/perception_schema.sql` 为权威定义移植，该文件本身即 `english` 口径（`:86`/`:199`），移植时未针对中文调整。
- **影响**：中文内容的混合检索实际退化为纯向量检索，BM25 融合权重对中文空转。记忆检索在无 embedding 时回退到 `ILIKE '%query%'`（`memory_service.py:808`/`:1290`），中文子串尚能命中；知识库检索没有这层回退，是真正的全量失效。另外，精确词（人名、项目代号、报错原文的中文部分）召回依赖向量相似度，稳定性差。英文与中英混排中的英文词不受影响（`'deploy the static site to CDN' @@ 'deploying site'` 为 `t`）。
- **处理方式**（本次只登记不改码，方案另行评审）：
  1. **做**（下一次触及 hybrid search 的 PR）：候选 ① `pg_trgm` / `pg_bigm` 三元或二元组索引；② 入库时做 CJK bigram 预切分写入 `simple` 配置的独立 tsvector 列；③ 查询侧对纯 CJK 查询路由到 trigram / LIKE 回退（Hermes 同款三级回退）。选型前须在 PG16/17/18 上核扩展可用性（本机多版本漂移经验）。
  2. **写**：013 蓝图检索层补一句「关键词腿对 CJK 的分词口径」。——**已销账（013 §7.5 CJK 失效登记与三候选；「做」面仍开放）**
  3. **验收**：固定中文样本集上「子串关键词命中率」从 0 提升，且不回退英文 BM25 排序。
- **后续防范**：从英文语料项目移植检索 schema 时，把「分词配置 × 目标语言」列为显式核对项；混合检索的回归测试须含中文子串用例，并单独断言 tsvector 腿的命中——否则关键词腿失效会被向量腿或 `ILIKE` 回退掩盖、测试恒绿。

---

<a id="I-197"></a>

## I-197：审批门只接线两个工具：HIGH_RISK_TOOLS 与用户指南高估了审批覆盖面，能跑主机 Bash 的 invoke_claude_code 不在清单内（2026-09-24）

- **表因**：[机制映射汇总的 HM-M14](../research/mapping-negentropy.md) 对照 Hermes 命令守卫时，独立 Verifier 核验发现 AN-17 的前提「本仓没有通用 shell」已不成立；顺藤核查审批链路后发现覆盖面远小于清单与文档所述。
- **根因**：`agents/approval.py:46-61` 的 `HIGH_RISK_TOOLS` 只是一张判定表，审批并非统一拦截——`should_request_approval` 全仓只有 `agents/tools/ingest.py:119`（`ingest_to_corpus`）与 `agents/tools/paper.py:343`（`ingest_paper`）两处调用；root agent 的 `before_tool_callback`（`agents/agent.py:239`）只做工具遥测（`engine/observability/tool_telemetry.py:90`）。于是清单内的 `save_to_memory`、`execute_code`、`write_file`、`publish_content`、`send_notification` 在任何策略下都不弹审批，`shell_command`/`send_email` 在全仓并无对应工具。`invoke_claude_code`（`agents/tools/claude_code.py:23`）默认向 Claude Code 开放 `Bash,Read,Write,Edit,Glob,Grep` 并在主机 cwd 运行（权限由 CC 自身 `permission_mode`，默认 auto），却不在清单内。
- **文档漂移**：用户指南 `docs/concepts/user-guide/chat-essentials.md` 称 `always` 模式「任何工具调用前都弹审批 modal」，实际只作用于上述两个已接线工具；同段「其他高风险工具待后续迭代接入」一句如实，但清单本身未标注接线状态。
- **处理方式**（本次只登记不改码）：
  1. **做**（下一次触及 approval 的 PR）：二选一并与文档同 PR 落地——① 以 ADK `before_tool_callback` 统一拦截 `HIGH_RISK_TOOLS`，让清单即覆盖面；② 收窄清单至已接线工具，并把 `always` 模式的说明改为如实描述。
  2. **决策**：`invoke_claude_code` 是否纳入审批或命令级硬拦截，维持与 AN-17「CC 最大权限」一致的既定取舍，待产品决策，不在本 Issue 内默认改动。
- **后续防范**：安全类「清单」必须与「执行点」同处或有覆盖测试（断言清单内每个工具在 `per_tool` 策略下确实触发审批）；文档描述审批覆盖面时以执行点为准，而非以判定表为准。

---

<a id="I-198"></a>

## I-198：LLM 结构化决策点缺「闭合输出空间」纪律 + 3 个未注册 task key 与死配置：自动作答不校验选项成员、Judge/PlanReviewer 解析失败静默降 0 分、global_search 哨兵漏入 reduce（2026-09-24）

- **表因**：[机制映射汇总的 JV 域](../research/mapping-negentropy.md) 对齐「闭合输出空间」机制时发现：本仓让 LLM 做小判断（分类/路由/打分/是非）的路径，答案空间都没有闭合——输出是自由 JSON，经 `loads_lenient` 宽松解析，失败返回 `{}` 由调用方静默填默认值。
- **根因**：判断类调用被塞进生成通道，且**解析失败与模型真实低分不可区分**：① `claude_code/service.py:1192,1199` 的 prompt 两次要求「回答必须是选项之一」，代码却从不校验成员，非 `answers` 格式原样返回（`:1246-1248`）；② Judge `_parse` 得 `{}` 后 `data.get("score", 0)` 合成 0 分 + `stalled`（`evaluator.py:546-558`）、PlanReviewer 同理合成 `refine`（`plan_reviewer.py:237-248`）——「模型打了 0 分」与「输出被截断」在下游完全同貌；③ `global_search` map prompt 让模型说「无相关信息」（`global_search.py:51`），过滤器只丢空串（`:200-201`），哨兵随证据进 reduce（`:431-435`）。对照先例：TypeSafe adapter 对同类 LLM 基线做逐请求 schema 校验 + 纠正重试；本仓 `LocalReranker` 已有「不生成、只打分」的正确形态。
- **同批取证的配置类问题**：① `routine.auto_answer` / `routine.memory_extract` / `eval.execute` 三个 task key 在用但未注册（静默回落默认模型；`config/routine.py:187,279` 注释却称走 registry；`task_models_api.py:150-151` 拒绑未知 key）；② `auto_answer_model` / `auto_answer_timeout_seconds` 死配置（`config/routine.py:185-189` 无人读取，调用点硬编码 `timeout=30.0`）；③ ingestion planner 未钉温度、继承 0.7；④ `issue.md` 存在两个 `## I-128` 标题（`:3076`、`:3119`）。另 3 处文档-实现漂移（global_search docstring 承诺置信度、意图 boost「+10%」对代码 0.15、`entity_resolver._borderline_high` 死字段）见 Jev 映射前代版本的取证副产物 D3/D4/D6（提交 `fb56e7c78`）。
- **处理方式**（本次只分析不改码，落地建议见汇总文档「JV 落地建议」）：
  1. **做**（合并为一个小 PR）：自动作答成员校验 + 纠正重试 + 兜底；`_parse` 对 `{}` 返回显式解析失败信号交现有重试环；`global_search` 过滤「无相关信息」哨兵。
  2. **做**（配置）：三个 task key 入 `task_registry` 或移除死键；`auto_answer_model`/`timeout` 接通或删除。
  3. **写**：结构化输出约定（哪些决策必须闭合、失败信号必须显式、枚举校验成员）。
- **后续防范**：给 LLM 的「选择题」必须由代码闭合答案空间（enum 成员校验），不能只写在 prompt 里；「解析失败」必须有区别于「模型低分」的显式信号；task key 先注册再使用（`task_models_api` 的注册校验与静默回落的 resolver 之间存在空转区）。

- **独立复核（2026-09-26，Jev 精读全新重做后的映射）**：在不读本条的隔离条件下重新取证，[机制映射汇总的 JV 域](../research/mapping-negentropy.md) 独立复现了上述三点（自动作答非 JSON 分支原样放行、judge/plan_reviewer 解析矫正零日志、三个在用未注册 task key），并新增两处同族问题：① KG 抽取 `confidence` 缺省 1.0 且不 clamp（`knowledge/graph/extractors.py:972`），叠加 `min_entity_confidence` 默认 0.5（`knowledge/types.py:784`、`knowledge/graph/service.py:725-726`）⇒ 字段缺失即以满置信自动通过门槛——缺省方向与「缺省即低集中度」相反；② LLM 口头置信（fact 缺省 0.7 / KG 缺省 1.0）、正则兜底常数（0.5/0.6）与手定启发式常数（0.3–0.85）同列存储并被 `quality.py` 均值与路由门控同样消费，量纲不可比。另：离线 eval 在 judge 不可用时 `score=0.0` 计入均值与通过率（`engine/eval/runner.py:990-997`），与 ①/② 同属「失败伪装成低分」。处理与防范沿用本条三档建议，新增两项已并入 201「做 / 写」档（KG 缺省改向需注意存量回填）。

---

<a id="I-199"></a>

## I-199：jev 集画面文字逐字复述口播，与烧录字幕叠成两层（2026-09-24）

- **表因**：jev-decision-model-video v2 成片中 9 处结论行 / 标题行与口播逐字相同（如 P0「每个 Agent 系统里，都塞满了各种小判断」），底部字幕又逐句显示同一句。缺陷本体与判据的唯一登记处是 vibe-video 台账 RSI-007（[ThreeFish-AI/vibe-video#14](https://github.com/ThreeFish-AI/vibe-video/pull/14)），本条只记内容侧处置。
- **处理方式**：9 处改为关键词 / 数字 / 结构锚点（字号位置不变，口播与时间轴不变）；`check_script` 复述门 FAIL 9 → 0、`pipeline check` 与 `tsc` 通过；终渲 26400 帧（14:40 @30fps），与 v2 逐帧对拍差异仅落在改动行（差异像素 ≤0.7%），尾幕自动体检 FAIL 0。
- **同类问题影响**：其余 12 个已发布集共 76 处同类存量（明细见 vibe-video RSI-007），复述门现已缺省执法，下次重渲前须先修或逐处以 `caption-dup-ok: <理由>` 说明。

---

<a id="I-200"></a>

## I-200：vibe-video skill 2.0.0 移除全部历史兼容面：influence 工作区包装器 / pre-commit 钩子 / tts-store 缓存 / skeleton 登记四线失效（2026-09-25）

- **表因**：vibe-video 技能仓（自本仓 `apps/negentropy-influence/pipeline/` 抽取）发版 2.0.0（[ThreeFish-AI/vibe-video#16](https://github.com/ThreeFish-AI/vibe-video/pull/16) 内 RSI-009，用户决策「本仓自行适配、skill 不留兼容」）：删除 `pipeline/` 目录（迁移桩 + `scripts → ../scripts` 软链 ABI）与 `pipeline/README.md`；工作区哨兵只认 `.vibe-video-root`（不再识别 `.influence-root`）；tts-store 只读 `VIBE_VIDEO_TTS_STORE`（删 `NE_TTS_STORE` 兼容名与旧默认目录回退）；`skeleton.toml` 清零 33 条 `[[drift]]`、2 组 `[[generation]]`、`baselineOf` 并删 `.npmrc` 占位；5 份薄包装解析函数探测路径 `<skill>/pipeline/scripts` → `<skill>/scripts`（frozen 字节变更）；阶段规格编号对齐（`06-tts-voice.md`/`07-remotion-implementation.md`）。破坏在已安装 clone（`~/.claude/skills/vibe-video` 软链指向 `~/Documents/projects/aurelius/vibe-video`）拉取 2.0.0 后生效。
- **复现（本机实测 2026-09-25）**：`grep -rl 'pipeline" / "scripts' apps/negentropy-influence/{scripts,episodes/*/scripts}` 命中 **61 个文件**（14×tts/build_narration/qa_frames + 17 个 archify 类分集包装器 + 2 个工作区包装器），全部「找不到 vibe-video skill」；`.pre-commit-config.yaml` 的 `series-consistency-check` entry 走工作区包装器，触及 influence 的提交被拦；旧缓存 `~/Library/Application Support/negentropy-influence/tts-store`（65M / 1815 句，新目录不存在）回退删除后全 miss，重渲一集需重合成 2.5–3.5h；已发布集 README/pipeline.toml 的 GitHub blob 外链 42 处死链（15 处原已 404 + 27 处指向已删迁移桩）；skill 侧登记清零 + frozen 模板字节变更 ⇒ 旧集 `verify_skeleton.py --strict` 大面积 STALE/DRIFT 红。
- **根因**：机制抽取为独立 skill 后按 semver 独立演化，本仓作为唯一大版本消费方长期钉在 1.x 兼容面上；该兼容面对 skill 侧是单调维护成本（frozen 注释冻结、迁移桩、登记表携带本仓集名），其 2.0.0 决策把适配义务显式移回本仓（其台账 RSI-009 已记录推翻原「保留软链」方案的理由与本清单互链）。
- **定性**：对制片操作阻断（包装器 / 钩子 / 缓存三线失效），修复动作机械、一次性；对已发布成片零影响（内容字节不动）。
- **处理方式（第 1/2 步与骨架登记迁移已由 [#1175](https://github.com/ThreeFish-AI/negentropy/pull/1175) 落地，验收四项全过；第 3 步外链修正仍待办）**：
  1. **做**：61 个包装器探测行批量替换 `pipeline" / "scripts"` → `scripts`——与 vibe-video 2.0.0 模板字节一致，frozen 同步与 `verify_skeleton` 对模板零漂移随之达成。
  2. **做**：工作区根补空 `.vibe-video-root` 哨兵；`mv ~/Library/Application\ Support/negentropy-influence/tts-store ~/Library/Application\ Support/vibe-video/tts-store`（缓存零重合成迁移）。
  3. **做（可选）**：已发布集 README/pipeline.toml 的 42 处 blob 外链批量改指 `references/…` 与 `assets/video-skeleton/skeleton.toml`。
  4. **验收**：任一集 `scripts/tts.py --help` 可跑；pre-commit 钩子 Passed 而非报「找不到 skill」；不改稿跑 `pipeline.py tts` 零重合成；不重渲的已发布集接受 `--strict` 红（或整组同步模板，同步后 rc=0）。
- **后续防范**：skill 的 major 升级按依赖升级对待——升级前先过其 CHANGELOG Breaking 节；frozen 包装器是复制件，模板变更须整组同步并由 `verify_skeleton` 执法；内容侧集名不进机制仓的登记表（登记面随内容走——长期若需机器登记合法漂移，另立条目设计工作区侧登记）。
- **同类问题影响**：conductor 的 5 个 influence worktree 同形态（pull 后同样处理或重建）；`~/Documents/projects/aurelius/vibe-video-e2e` 测试工作区重建即可；skill 侧真树回归语料（`VIBE_VIDEO_TEST_WORKSPACE`）在本条 1/2 步完成后恢复可用。

---

<a id="I-201"></a>

## I-201：archify 全局 3.0.0 删除 guided-views 模块致录制静默空转 + 建图代理两漏网模式（2026-09-30）

- **表因**：ep4 建图批次两图产物缺 guided-views 嵌入——录制器空转不报错；ep2 三图漏 `claude-code--` 前缀（html_pattern 失配）、ep1 四图漏 sidecar type（图型多样性门 4<5）。
- **根因**：全局 archify CLI 升级到 3.0.0 删除了 guided-views 模块——用全局 CLI 的建图产物天然无嵌入；建图代理对前缀/type 执行不稳定属提示工程面。
- **处理方式**：锁定版 `.temp/archify-pinned-2.17.0-dev.1` 重 finalize；sidecar state→lifecycle 词表映射；建图提示词补三防。
- **后续防范**：vibe-video 建议 `record_archify_all.py --dry-run` 前置校验 guided-views 非空+pattern 匹配+type 词表合法（三静默缺陷一个门拦）。
- **同类影响**：所有用全局 archify 的新建图都有此风险。

---

<a id="I-202"></a>

## I-202：@remotion/lottie 在 headless ANGLE 渲染确定性挂死 delayRender（ep4/ep5 双实证）（2026-09-30）

- **表因**：ep4 草渲五连崩（Target closed/静默死），ep5 同款两次——swap 耗尽表象掩盖确定性崩点。
- **根因**：`LottieEmphasis` 在 chrome-headless-shell+ANGLE 下，特定 JSON 初始化挂死，`Waiting for Lottie animation to load` 的 delayRender 永不解除（plug-pulse 同环境可用——按资产触发非全量）。
- **处理方式**：换 Remotion 原生 SVG 组件（PendulumGlyph/LockStrike）；禁用法二分（100 帧段渲）实证定位。
- **后续防范**：新 Lottie 资产入片前先跑 100 帧段渲冒烟；swap 耗尽时「随机崩」会掩盖确定性崩点——分段+禁用二分是分离手段。
- **同类影响**：LottieEmphasis 的「渲染确定性」承诺在此环境有边界。
- **退役注记（2026-10-03）**：ep4 并发重制已删尽 `public/lottie/` 资产并全片零 Lottie，`LottieEmphasis.tsx` 在该集转为零引用保留（五集字节一致冻结件，单删会破跨集指纹），`@remotion/lottie`/`lottie-web` 依赖随之冻结为死依赖——待系列级统一退役时一并移除组件与依赖。

---

<a id="I-203"></a>

## I-203：vibe-video chars_per_min 默认 280 与 story 档实测 254 漂移致首轮必减脂（2026-09-30）

- **表因**：ep1 首轮 3961 字外推 15.62 分超窗，回 ③ 减脂 317 字；后续四集按 254 直写全部一次过窗。
- **根因**：默认 280 是 sunny 档口径；story 档（块级情绪演绎）实测纯语音 274 字/分（含停顿等效 254）——档位语速差未被机制感知。
- **处理方式**：五集 pipeline.toml 显式 `chars_per_min = 254`。
- **后续防范**：vibe-video 建议按 tts.style 分档设定默认值，或首轮 TTS 后自动回写校准。
- **同类影响**：story 档新集沿用 280 会重演「写完必减脂」。

---

<a id="I-204"></a>

## I-204：交付登记层系统性漂移：时长虚高×3 处 / 锚定率自矛盾 / 无源「43 块 cues」/ README 占位态×5 / _captions 归档缺口（2026-09-30）

- **表因**：v1 评审 13 条中 6 条集中在人写登记层——series.json statusNote、series.md、CHANGELOG 三处时长全部虚高 6–8s（ep2/3/4 三个不同实测被统一抄成 859s）；ep1 statusNote「锚定 36.6%」与同句「cue 64」矛盾（门输出 39.0%）；ep3 声称「43 块 cues」但 cues.toml 从未存在（自动分段应为 59 块）；五集 README 停在「脚手架已生成」；归档 `_captions/` 仅 ep4 一对（CHANGELOG 称 ×5）。
- **根因**：交付期的散文登记不走机器门——时长/锚定率/块数/归档计数无一处被 check 汇执法，「抄上次输出」与「占位态忘更新」零摩擦地进入主干；mp4 与提交 manifest 逐位一致（渲染链无辜），错的只是纸面。
- **处理方式**：时长按 total_duration_in_frames 复算回填三处（14:02.6/14:12.2/14:13.3/14:10.8/13:42.8）；锚定率回填 39.0%；ep3 宣称改「无台本·自动分段默认情绪」；五集 README 标题+状态行重写为 v1 已交付；`_captions/` 按系列惯例补齐五集「标题 vN/」目录并迁入 ep4 原平铺对。
- **后续防范**：交付登记数字（时长/锚定率/块数/归档计数）应走 build 派生或 check 汇对账，散文手写一律视为未验证；本条修复即按「三源对账」（mdls mp4 / manifest 复算 / 声称）执行。同类影响：ArchifyClip:76 铁律③注释与 useSpring 驱动 opacity 的实现矛盾（过阻尼零过冲、视觉无害）——修正需 12 集冻结件整组同步，暂记为接受债。
- **同类问题影响**：所有系列的 statusNote/README 交付登记同形态；_captions 归档验收应 find 实物计数。

---

<a id="I-205"></a>

## I-205：ep5 终幕渐黑遮罩层级缺陷：顶层金句卡盖死收尾（2026-09-30）

- **表因**：P6Finale 6-D 末镜中 p6-22 家规金句卡 Sequence 渲染在 FinaleChain 之后（DOM 上层），而末 36 帧渐黑遮罩与「后会有期」完结小字都在 FinaleChain 内部——遮罩盖不住卡片，末帧满亮、下一帧硬切进空尾场；完结语被卡片 0.86 衬底压至 ~14% 可见。
- **根因**：遮罩与被收暗元素不在同一子树且层级在下；`:650` 注释「随渐黑收暗」自证意图，但实现未对账层级。`--check` 亮度门对「亮元素在遮罩之上」全盲（E2 遮盖族收尾变体）。
- **处理方式**：渐黑遮罩+完结语封装为 `FinaleTail` 组件、作为 6-D Sequence 最后子节点（盖过金句卡），FinaleChain 内只留装置内容；卡片随遮罩收暗、镜尾不再硬切。**修复实录含一次自伤**：首版把 mask/farewell 的 hooks 直接挂到 P6Finale 主体，`useCurrentFrame` 语境从 bD 局部帧变成 P6 场景局部帧 ⇒ `tailKeep` 在 6-D 全程为 0、遮罩满黑盖死整幕——`remotion still` 亮度抽样抓出（机器门全盲），改为组件化放回 bD 语境后逐帧复验（卡 30→21→2 单调收暗、farewell 46 可读、末帧 5 近黑）。
- **待办**：ep5 重渲终集成片并重归档 v1 + `_captions`（终幕收尾变更；字幕不受影响可复用现档）。
- **后续防范**：幕内「全局收尾层」（渐黑/完结语/水印类）必须悬于该幕所有 Sequence 之后——评审清单加一条「收尾层层级对账」；**跨 Sequence 移动带 hooks 的层时，`useCurrentFrame` 语境随宿主变，窗口类 hooks 必须与消费点同语境**（组件化而非内联搬运）；目检必抽末 1 秒（亮度门盲区）。
- **同类问题影响**：五集其余 P6 已逐一核过（渐黑窗均取整镜时长、无同形态）；ep1–ep4 末镜顶层无满亮常驻卡。

---

<a id="I-206"></a>

## I-206：ep1 checkchain-order 图 scan-claim 章录制帧率 17.0 < 18（2026-09-30，随 ep1 重制失效关闭 2026-10-02）

- **表因**：`video/public/archify/checkchain-order.json` chapters[1] capture_fps=17.0，五集其余 59 图全部 ≥23；check_archify 仅 WARN 不拦门。
- **根因**：录制期负载瞬时退化（I-201 同期建图批次），CDP 档补帧合成 CFR25 掩盖了低采集率。
- **处理方式**：随 ep1 完全重制（新题《工具与执行：一个循环，三层外设》）失效关闭——checkchain-order 图已整体退役删除（新图集 13 新绘＋five-layer 复用），重录待办不再适用；CHANGELOG 同批登记「I-206 的 ep1 侧随重制关闭」。
- **合并追记（2026-10-08）**：主干 #1189 剧本 v3 只换代剧本、场景/图集未动——合并整树对齐后 `video/public/archify/checkchain-order.json`（scan-claim 章 capture_fps=17.0）随 v1 场景集原样回座并被 manifest 挂载，「整体退役删除」仅适用于 2026-10-02 重制态与外部归档 v1；fps 复核义务移交 v3 场景轮换新图集时一并重验。
- **后续防范**：录制后对 capture_fps 做「min ≥18」门（当前仅 WARN）；重录前先单帧 still 判别资源态。
- **同类问题影响**：仅此一章；五集其余图帧率健康。

---

<a id="I-207"></a>

## I-207：共享冻结件修复后五集成片全部陈旧：重渲与重归档对账（2026-09-30，开放）

- **表因**：~/Documents/video/claude-code-explained/ 五个 v1.mp4 时间戳 09-28/29，早于 09-30 修复批——6973c570f（ArchifyClip trimBefore+1 共享冻结件，五集全部生效）与 fa8b54752（ep3 at 双重偏移×2、ep5 终幕两轮修复）都不在归档成片里；I-205/206 只登记了 ep5/ep1 重渲，同样吃到共享件修复的 ep2/ep3/ep4 无登记。本批评审再修 10 处视觉缺陷（SinkSlot 叠加/终端越界/门控缺失/打字机早跑/摆相位/SlotRing 弹簧锚/scrim 只入不出/五处让位窗漏 f3）后，五集须统一重渲重归档。
- **根因**：多集共享冻结件的修复天然使全系列成片陈旧，而重渲登记按「直接涉事集」窄登记——共享件波及面无对账机制。
- **处理方式**：本批修码后五集全量重渲（render --final + captions + deliver，归档 v2），按 I-204 三源对账（mdls/mp4 实测/manifest 复算）后回填 statusNote 与 CHANGELOG。
- **后续防范**：改共享冻结件（Archify 三件/Subtitle/i18n 系）的 PR 须登记「波及集清单+重渲待办」，交付登记以成片时间戳 ≥ 修复提交为验收线。
- **同类问题影响**：未来任何共享件变更同理；RSI 侧（vibe-video #24）已把纯底色段门入仓，重渲后可自动拦截空段回归。

- **同类问题影响**：未来任何共享件变更同理；RSI 侧（to-video #24）已把纯底色段门入仓，重渲后可自动拦截空段回归。

---

<a id="I-208"></a>

## I-208：系列片头主题文案与字幕时序漂移（2026-10-06）

- **表因**：原片头只强调循环与工坊意象，没有直接点题 Claude Code 与 Harness Engineering；替换为系列总述后，长句超出原 11.4 秒 lead-in，旧字幕切点也不再成立。
- **根因**：系列片头文案写在 `series-intro.tsx`，音轨是独立生成物，缺少与片头时序一起复核的单一变更入口。
- **处理方式**：更新三段字幕为 Claude Code / Harness Engineering / 五种核心机制的统一定稿；`timing.json` 的 lead-in 调整为 23.5 秒，按新音轨静音带重排三段切点，并将字幕容器移入安全带；片头音频作为 ignored 派生物按 edge 草声参数重生成，终声版本需另行显式重配。后续收敛：8700277df 将三段长句细化为六段单行语义切换（切点改词首-4 先行、下段 in+6 交叉锚定，`series-intro.tsx` SUBS 现为 sub1a/1b/1c/2a/2b/sub3 六段）；2026-10-07 评审轮按系列禁词表（`check_series` ORDINAL_WORDS）将口播首词「本系列视频」修订为「这套视频」，重合成 edge 草声（take 18.08s）并按静音带重排 T 表。
- **后续防范**：片头改稿必须同步核对音轨时长、静音带、字幕安全带和视觉拍点；生成音频后先做句级时序验收，再进入 Remotion 渲染。片头口播不入 narration SSOT，顺序词门（`check_series` 规则1 ORDINAL_WORDS）只扫 narration.md、不覆盖组件内 NARRATION/SUBS 字面量——片头改稿须人工按禁词表核对（「本系列」漏网即此盲区实证；机器门扩面已于 2026-10-08 回馈 skill 侧——[vibe-video PR #42](https://github.com/ThreeFish-AI/vibe-video/pull/42) 以 RSI-050 扩规则1受检面至 NARRATION/SUBS 容器字面量，并以 RSI-051 将片头资产契约与静音带 T 表方法论成册；本事故的六段字幕化收敛亦经 RSI-049 先行入册）。
- **同类问题影响**：所有独立挂载音轨的系列片头、预告和品牌声画组件都可能出现文案、字幕与音轨三方漂移。

---

<a id="I-209"></a>

## I-209：系列片头耦合第一集：独立化为系列级种子并铺开五集（2026-10-08）

- **表因**：系列统一片头《一个循环》的全部资产（788 行组件内含台本/T 表/字幕 SSOT、独立音轨、评审面 intro-gallery、Main.tsx 挂载块、leadInSec 时长合同）都住在第一集项目里；I-208 已实证该形态「缺单一变更入口」的病灶，五集铺开若无机制将退化为手工逐集改码。
- **根因**：片头是系列级资产却寄居分集工程。skill 骨架「复制不共享」哲学要求每集 video/ 独立 pnpm install 可渲（禁止跨项目共享 TS 源，skeleton.toml 明文），但既有 seeded 同构复制约定（harness-stack.tsx 模式）无 canonical 种子、无机器门——五集 harness-stack md5 已三分漂移即人工纪律失守实证，「以哪份为准」全靠人记。
- **处理方式**（2026-10-08，分支 ThreeFish-AI/claude-code-video-opening）：
  - 系列级种子目录 `series-assets/claude-code-explained/intro/`：组件种子 + README 契约层（只写流程与指针，**不复制台本正文**防第二事实源；mp3 md5 与重渲前置校验、en 阻断、六路径同步纪律均入册）；
  - 六路径逐字节孪生门：`scripts/check_twin_files.py` TWIN_GROUPS 新增 `series-intro-seed` 组（种子+五集副本），pre-commit 与 CI workflow 触发面同步扩——同字节纪律从人工升格为机器执法（登记表+双触发面三处齐改，脚本自带 trigger-coverage 自检）；
  - E2–E5 铺开四件套（单 commit 原子落库纪律：组件副本与 leadInSec 拆开提交会产生 INTRO_FRAMES 静默截断的中间态）：`components/series-intro.tsx` 同字节副本；Main.tsx **整文件移植法**（以 E1 为基底仅替换场景 import 块与 SCENE_COMPONENTS 条目——归一化只剥这两面，五集归一化指纹统一 `78664c3010fd` 实测对账）；`timing.json` leadInSec 0.6→23.5；`pipeline.toml` target_minutes → `[13.0, 15.5]`（含片头口径：+687 帧后 E3 复算 14.603 已越原窗 [13.0,14.6] 上限 5 帧、E2 仅余 27 帧）；mp3 cp（md5 `bcd481979c352b681cb97fa77867361f`）；
  - drift 登记：**不删 E1 条目**——verify_skeleton I2 对全部系列执法且豁免只认逐集 drift/generation，「铺开后转系列级同形删条」的旧预写在机制上不成立（只读仿真证实删条即 STALE）；改为五条同指纹 `78664c3010fd` 登记，撤销条件改写为「skill 模板吸纳片头挂载点或片头退役时五条齐撤」；
  - E1 `harness-stack.tsx` 头注「留档待五集铺开后统一决策去留」决策落地：五集保留——E1 供 LAYERS 数据源（片头消费），E2–E5 让位改造前仍用 HarnessStackP0 开场。
- **后续防范与待办**：
  1. **五集重渲统一批次名单=五集全量**（E1 归档成片 09-30 亦不含 10-06 片头，「零重渲」仅指本次迁移不新增陈旧）；其硬前置「E2–E5 逐集 0-A 让位改造」**已于 2026-10-08 在本 PR 内完成**（沿 E1 先例 `0fed97ec5`：退役 HarnessStackP0 + 常驻条 Badge 直入 + storyboard/narration/planning 三处备注同步；E2 台面立锚节奏继承原缩退锚、E3 工坊场景去栈同拍起、E4 舞台去除「压暗作栈背景」恒满亮度、E5 `at04` 参数随栈缩退锚一并移除且 p0-04「前面亮灯的几个区」改由常驻条承接）。四集 tsc 零错误、`check_script --check-scenes` 无新增 FAIL、remotion still 抽帧目检四集开场均无五层栈残留；**未做**时序精调（各镜起手帧沿用 `DUR.f3/f4` 直入口径，未逐句对拍——重渲 QA 阶段抽句界帧复核）；
  2. E1 正片 TTS 批落后现稿（manifest 164 句 vs 磁盘 141 mp3、v2.1 减脂残留 8 句）与片头终声重配（现 take 为 edge 草声口径，I-208）并入同批；E5 同类陈旧亦已实测——全部现存工作区（tbilisi/ep5-multiagent-remake 等）的 manifest 均缺 narration 现稿 19 句（p0-13..15、p2-20..32、p4-19..21），直接渲染 P0 即 `beatWindow: 未找到句 id p0-11..p0-15` 抛错（本次抽帧以临时占位补齐验证后还原原件）——E2–E5 重渲前须逐集核对 manifest↔narration 句 id 对齐，缺句先补跑 TTS；
  3. **en 机械阻断**：skill `pipeline.py` 的 `check_skeleton_for_lang` 对非主语言渲染直比 Main.tsx 归一化指纹与 skill 模板、不读 drift 登记——铺开态五集 en render 预检全 FAIL；en 交付前置=skill 侧修预检（认可 drift 登记或模板吸纳挂载点），已双登记于 vibe-video.toml EP1 条目 reason 与本条；
  4. **既有缺陷（非本 PR 引入）**：常驻条 `HarnessBadge` 的 chip 文字在 1920 宽下折行（「工具与执\n行」「规划与协\n调」「多 Agent\n平台」），E2 改造前对照帧（f1100）同样存在，`HarnessBadge` 实现五集字节一致——独立处理（候选：chip 加 `whiteSpace: nowrap` 并复核 5 chip 总宽，改 harness-stack.tsx 属 seeded 件须五集同步）；
  4b. 各集 `video/public/audio/` 下的 mp3 副本与 manifest.json 仍为 gitignored 本地渲染前置件（管线无存在性预检）：新 worktree 重渲前从种子副本拷入 mp3（sha256 对账 `scripts/media-assets.toml`）并核对 manifest↔narration 句 id。教训：2026-10-08 验证期间曾把别的工作区的旧 manifest 拷入本 worktree（E2/E5），其过时实测值让 pre-TTS 门误报「E2 时长 12.7 分超窗」——本地产物跨工作区拷贝前必须先核对它与现稿的真实关系；
  5. srt 首条 cue 自 ~23.5s 起而片头六行字幕烧录在帧里不入 srt——五集同口径（E1 现状已然），平台 CC 观众无法以文本复制片头台词，如需覆盖再议；
  6. RSI-057（规则7 受检面扩 components/）设计约束：必须采容器锚（NARRATION/SUBS）方向，禁全量 components/ glob——五副本内 9 处注释「站点」（五机制站点轨道语义，非课程站点标识）×全量 glob=45 条假报；
  7. skill PR #42 合入前须修订两处：SERIES-INTRO §一.4 复制源头改「系列种子目录+同字节孪生门」（原文「首集 components/、复制后自由演进」与本实现互斥——harness-stack 三分漂移即自由演进实证）；§四 en 登记面改「宿主 Main.tsx drift reason 或 statusNote」（片头组件不在任何受门档位，为其登记 drift 会让 verify_skeleton 载入即 sys.exit）。
- **同类问题影响**：未来任何系列的片头/预告/品牌声画组件——先建 series-assets 种子+孪生门再铺开；skill 侧长期机制化候选（scaffold 系列资产播种通路、时长预算窗不含系列片头口径、预检认可 drift 登记）。

---

<a id="I-210"></a>

## I-210：媒体产物散状忽略规则漏斗：入库决策无登记面（2026-10-08）

- **表因**：媒体文件的入库与否散在 .gitignore 的按路径逐段枚举里（episodes 音频、series-assets、archify webm/mp4 三处各自为政），新目录新格式每处都要补行、漏行即静默漏网；用户决策片头音轨等公共固定媒体资产直接入库时，「哪些媒体在库里、为什么在、被替换了怎么办」无任何登记面与对账机制。
- **根因**：忽略规则只表达「不忽略什么」，不承载「为什么入库、指纹是什么、谁批准的」——入库决策缺少单一事实源。
- **处理方式**（2026-10-08，本 PR）：**媒体固定资产登记制**三件套——①登记表 `scripts/media-assets.toml`（唯一事实源：path/sha256/bytes/reason/added）；②校验器 `scripts/check_media_assets.py`（`--sync` 按登记表重放 .gitignore 白名单块并对每个登记路径跑 `git check-ignore` 实测放行——闭合「目录级忽略挡住 `!` 否定、git 不再下探」的规则文本陷阱；`--check` 校验已入库媒体 ⊆ 登记表、指纹一致、白名单生效、触发覆盖完整，pre-commit/CI 双挂）；③ .gitignore 收敛为「全仓通用媒体默认忽略段（mp3/mp4/wav/m4a/aac/flac/ogg/opus/webm/mov/mkv/avi/gif）+ 生成式白名单块」，删除被覆盖的零散行（episodes mp3/mp4/wav、series-assets mp3/wav、archify webm/mp4），保留目录级行（`episodes/*/video/public/audio/` 额外管 manifest.json/.sha；archify `*-end.png` 不在媒体口径内）。红绿闭环实测：未登记 mp3 默认 add 被挡、-f 强加被 --check 拦、篡改已登记 mp4 被指纹拦、各集副本 mp3 目录级忽略仍生效。首批登记 3 项：架构故事片 mp4/gif（存量合规化）、片头音轨种子 mp3（合成产物随仓分发；克隆源样本 voices/ 仍不入库——生物特征源与合成产物的口径分界）。破坏性验证的临时件（fake mp3/篡改备份）均已清理。
- **后续防范**：新增/更换媒体一律先登记再 `--sync` 再 add；更换文件须同步更新登记表 sha256/bytes（钩子按指纹对账）；新增登记项后须同步扩 pre-commit files 正则与 CI paths（`--check` 自检点名漏配）。
- **同类问题影响**：一切「默认排除某类文件、例外需登记」的仓级策略（如未来 LFS 化、图片资产收紧）可直接复用「登记表 SSOT + sync 重放白名单 + check 对账 + 触发覆盖自检」四件套形态。

---

<a id="I-211"></a>

## I-211：剧本换代中间态的已知红门与恢复条件（2026-10-07，开放——场景轮收口）

- **表因**：claude-code-explained 五集换代表意（planning/narration/storyboard 全新重写、旧场景代码不动）后，两类机器门必红：① `check_archify_coverage`（旧场景 cue 锚旧句 id，新 storyboard 不挂 cue 只写图意与预定图 slug）；② `check_script --check-scenes`（旧场景 `at()/dur()` 引用的句 id 集已不存在）。另：旧 `script/narration.cues.toml`（4 集）随换稿删除，TTS 轮重配前 pre-tts 预算门走「未生成跳过」路径。
- **根因**：vibe-video 的门假设「脚本层与场景/音频层同代」；跨代中间态（剧本新、场景旧）是该假设的盲区。
- **处理方式**：本轮以 `pipeline.py build` + `check_script.py --pre-tts` + `check_script.py`（默认）+ pre-commit `check_series`（8 规则）四绿为交付门；两类已知红门登记于此、明确不跑。storyboard 的「archify 对接说明」节保留预定图 slug 清单作为场景轮的建图工作清单。
- **后续防范（恢复条件=场景轮）**：场景轮重写场景代码 + 按预定 slug 建视频版 archify 图并挂 cue 后，恢复 `pipeline.py check` 全量（自动串联覆盖门）与 `--check-scenes`；届时本条目转已闭。PR #1185（ThreeFish-AI/negentropy：176 四件套 + ep2 v5）与本轮新产物同域冲突（ep2 `research/gl-notes.md` 同名新增、`source-notes.md` 同名删除），处置为 close as superseded（2026-10-07 评审修复轮执行关闭）——其评审循环经验已沉淀于 vibe-video skill 与本仓 issue 史。
- **同类问题影响**：未来任何「只换剧本不动场景」的迭代轮同此口径；若 skill 侧未来增加「跨代中间态」的显式模式（如 storyboard 标记 `scenes-pending`），可把本登记升级为机器执法。

---

<a id="I-212"></a>

## I-212：archify 3.0.0 figure 导出与 capture-arch-diagram.mjs 4× 断言不兼容（2026-10-01，开放；2026-10-08 合并主干时编号撞车自 208 顺延）

- **表因**：用已装 archify 3.0.0 产出新图后，`node scripts/capture-arch-diagram.mjs` 恒 FATAL「PNG 尺寸异常」——导出 PNG = viewBox + 恒定图框边距（FIGURE_CARD_PADDING=24 ×2 + 标题头 ~50，实测 viewBox 1204×548 → 导出 1308×702，×4 后非整数倍），而脚本断言严格等于 viewBox×4（为 archify ≤2.x 的 authored-height 无图框导出所写）。仓内既有全部 PNG（five-layer/hermes/execution-panorama 等）均为旧版 archify 产的精确 4×。
- **根因**：archify 3.0.0 的 PNG 导出走 `figureLayout()`（serializeSvg figure:true）：把 svg 包进带标题头与卡片衬底的「图版」再栅格化，导出区域 ≠ svg viewBox；采集脚本的完整性断言未随之演进。另注：workflow 型（readable-v2 布局契约）即便补 meta.viewBox 得到 authored-height，figure 边距依旧存在；且 workflow 型在全仓资产中从未有成功采集先例。
- **处理方式（本次）**：不改仓脚本（冻结契约），lab 侧写采集变体 `.temp/<lab>/capture-fig.mjs`——走 exportMenu 的 `svg-dark`/`svg-light` 纯 SVG 导出（无图框），页内按 viewBox×4 栅格化，双主题、尺寸断言与原子写对齐仓脚本口径；新图 `claude-code-tooling--loop-mounted-layers` 双 PNG 即此产出（4816×2192 = 1204×548×4）。
- **待办**：capture-arch-diagram.mjs 增加 archify 3.x 模式（按 figureLayout 实测边距推导期望尺寸，或直接切 SVG 导出×N 栅格化路径），否则 3.0.0 产的新图全部无法走仓管线。
- **后续防范**：archify 升版后先跑一张探针图过采集脚本再批量出图；「导出尺寸契约」属于脚本与工具间的隐性接口，升级核对面应包含它。
- **同类问题影响**：所有计划用 archify 3.x 新绘/重绘的 docs/assets/architecture 图。
- **追加（2026-10-01）**：3.0.0 产出 HTML 另含行尾空格（loop-mounted-layers 实测 15 处，2.17 无），trailing-whitespace 钩子剥空格会使 finalize/delivery 回执 sha256 与入库文件失配（仓惯例要求一致，bg-board-and-lock 2.17 实证 MATCH）。处置：pre-commit 的 trailing-whitespace/end-of-file-fixer 对 docs/assets/architecture/ 增加豁免（与 source-archive/ 同理：冻结产物保指纹，经用户确认）。
- **追加（2026-10-08，review-once R1）**：`claude-code--intake-loop` 为已登记偏差——R10（c7e0e111b）为修 five-steps 章标签「调·判→进·收」直接编辑已 finalize 的 html（-9 字节，835125→835116），delivery/finalize/finalize-summary 三回执 6 处 artifact 指纹停留旧值（898a6e0f…）。内容修正优先保留；`.archify` 会话 candidate 仍为修正前词表，直接重出会回退修正，回执待该图下次 deliver/finalize 一并重出——重出前回执对账巡检按本条对 intake-loop 豁免（全仓 37 套带 delivery 回执图集，其余 36 套 MATCH）。

---

<a id="I-213"></a>

## I-213：ep1 P6 复用图 five-layer-dependency 章节集误用记忆集视角：finale 亮错层（2026-10-02，开放；2026-10-08 合并主干时编号撞车自 209 顺延；待办须按主干 #1189 剧本换代 v3 的场景轮语境复核——2026-10-08 合并整树对齐后重制场景已删除、v1 场景集原样回座（five-layer views 亦为 v1 原状，缺陷态不在当前树），下列待办锚点（6-A/6-C 章、P6Finale、P0ForgetfulDoctor.tsx 等）均为已弃用重制实现的文件，重录对象以 v3 场景轮产出为准）

- **表因**：ep1 完全重制把复用图 `five-layer-dependency` 的 views/录制 sidecar/manifest 三处章节集整体拷贝自记忆集（claude-code-memory-video）：`layer-flash` label「记忆层一闪」、focus=[layer-3, layer-2, layer-4]、note 自述「本集视角＝五层链第三层」；`two-dark-zones` 只留 L4/L5 暗区（ep3 已播三集的状态）。成片 final.mp4 p6-01 窗抽帧实证：左下章节标题「记忆层一闪」、扫光落在规划/记忆/时机层，L1（工具与执行）不在焦点集。
- **根因**：five-layer HTML 是系列共享底座，但 guided-views 的 focus/label 是**每集视角的派生物**——「复用 html_overrides」被误执行成「连别集的叙事视角章节一起拷贝」。旧版 ep1 对同一 HTML 自派生过 layer-1 视角章节（layer-preview focus=[layer-1,2,3]、four-dark-zones focus=[layer-2..5]），证明重派生才是既有做法；重制时旧章集被删、新章集直接取自 ep3，评审对账 storyboard（6-A「本集层点亮」/6-C「后续各层」）才暴露。
- **待办**：① 按 L1 视角重写 `video/public/archify/views/five-layer-dependency.json`（6-A 章 focus=[layer-1,±相邻]、label 去「记忆」；6-C 章改四层留白 focus=[dim-zones, layer-2..5]）；② 空闲机 `record_archify.py --only five-layer-dependency` 重录三章并重生成 manifest；③ P6Finale cue chapterId 随新章名同步；④ 重渲 + 三源时长对账 + 重新归档 v1（与 I-207 重渲列车合并）；⑤ 同批捎带 P0 0-C 病历本 stagger 修复（2026-10-02 评审 #8 已改源码、成片未含，见 P0ForgetfulDoctor.tsx 评审注记）。
- **后续防范**：复用图（html_overrides）接入新集时，views/label 必须按本集视角重派生，禁止跨集拷贝 sidecar；覆盖门/录制前加一条「章 label 与本集身份一致」的人工核对项（机器门无法判视角）。
- **同类问题影响**：检查其余四集对 five-layer-dependency 的章节引用——ep2–ep5 各自 sidecar 均为当集视角派生（ep3 即正主），无同形态；未来任何跨集复用图同理。

---

<a id="I-214"></a>

## I-214：五集笔记层同概念多名：特指大语言模型的「模型/大模型」与 LLM 混用（2026-10-09，已修；本轮随 LLM 单名化统一收敛）

- **表因**：Learn Claude Code 五篇 guided-learn 产物（171–175）及五个 gl-notes 冻结件中，特指大语言模型的名称混用——0196c35e8 的 171 全篇术语精调只覆盖了 ep①（统一后仍残 7 处「模型」），172–175 从未随同口径（「模型」各 63/42/42/32 处、LLM 仅 1–8 处）；171 L11「一句话定位」首现用「模型」而定义（「大模型（下称 LLM）」）在下一段才出现（用户评审评论直接命中此句）；173 L30 已有「LLM（大语言模型）」gloss 但首现仍在 L13 的「模型」。
- **根因**：术语统一是**逐篇独立**完成的（171 精调与 172–175 生成不同轮），缺少系列级的单一规则正本与残留门——每个概念没有唯一授权写法，漂移必然在「没被同一轮精调扫过的篇目」上复发。全局 `~/.agents/docs/terminology-specifications.md` 术语正负清单亦无 LLM 行，属制度性缺口（已建议补录，待用户授权后另行处理）。
- **处理**（2026-10-09，本工作区）：规则正本落 [170「怎么读这组笔记·术语口径」](../research/agent-harness/170-claude-code-harness-overview.md)——凡特指大语言模型一律只写 LLM（首现随注全称「LLM（大语言模型）」，其余冗余注释删除）；三类不改写并保留原样：①课程原话引文（171「信任模型」、175 L132 课程 s20 结语「模型负责判断和行动选择」——盲审两抓课程源码确证原话）、②非主 LLM 的模型实体（171「小模型」权限分类器）、③非 LLM 复合概念与标识符（174「线程模型/进程模型」6 处、英文原文、代码标识符）。脚本化统一 6 篇 SSOT（113 行级变更，`re.sub` + 保护跨度 + 计数断言，行数不变），五集 gl-notes 第四次重冻（前置/后置断言：冻结段 == 链接改写(SSOT) 逐字节一致，五对全绿），`docs/research/readme.md:119` 索引转引同步。口播层（narration/planning/storyboard）按既定两层口径不动（2026-10-09 用户确认：口播恒用「模型」，TTS 英文例外清单仅 Claude Code + Harness）。
- **盲审 Finding 及采纳**（4 独立只读代理）：gloss 插入后全角括号多空格（5 篇同病，脚本时序 bug 已修）；175 L132 逐字引文被改（回退）；172 L60「调用 LLM 前往 messages」断句歧义（改「调用 LLM 之前，往」，原文同构遗留顺带打磨）。173 审查员曾把 gloss 空格判为「姊妹文件同款口径」，被 174 审查员以「全角标点除外 + 全文一致性」判据推翻——多代理独立审查的价值正在于此。
- **后续防范**：新增 guided-learn 篇目或重冻 gl-notes 时，以 170 术语口径为正本跑残留 grep（`grep -o 模型 <file>` 减去例外清单应为 0）；口播/笔记两层口径的分界照旧记于各 gl-notes 头部。**遗留待办**：四个 `lcc-*--panorama.mmd` 图源内的「模型」字样未动——改图源触发 archify 重录与回执指纹漂移（~45 min），随下次 deliver 一并处理。
- **同类问题影响**：本仓其余 GL 系列文档（horizon/procedural-graph/self-evolution 等精读产物）未按本口径扫描，如需统一应单独立项（各系列类比登记/冻结态不同，不能照搬本轮映射）；全局 terminology-specifications.md 补 LLM 行后，所有项目的文档评审才有一致判据。

---

<a id="I-215"></a>

## I-215：E1 场景层 hook 帧上下文错配：4 处入场动画丢失、1 处死样式、2 处死参数与消融面板 footer 不可见（2026-10-13，已修码待 v2 重渲吸收；2026-10-13 合并时编号撞车自 212 顺延——本侧 212 已被 archify 3.0.0 采集口径条目占用）

- **表因**：PR #1181 重写的 E1 场景中，`P0Hook/P1Folder/P2Ledger/P4Governance` 四处在**场景层组件体**调用 motion hook（`useEnter/useCount/usePushIn`，坐标系=场景局部帧），却传入 **beat 局部锚**（`at(id) - bX.from`，beat 首句锚=0）。beat Sequence 挂载时（场景帧≫锚点）progress 恒钳终态。
- **影响清单**（v1 成片已固化，按交付冻结不回改）：① P0Hook `askCard` 锚=0 → 0-E 问句金句卡瞬现；② P1Folder `count10` 锚=290 → 1-E「10 技能 · 2 项漂移」静态终值；③ P2Ledger `push` 锚=0 → 2-D 全程静态 scale(1.06)；④ P4Governance `close` 锚=342 → 4-F 章戳瞬现；⑤ P0Hook `push`（场景锚包 0-B）恒 scale(1) 死样式；⑥ P1Folder `idAt/gitAt` 声明传参未使用（GoldenCard/Git 流水带从拍首常驻）；⑦ `AblationPanel` 只渲 `children[0..1]`，X5Shadow 第三个 child（「1 处覆盖悄悄生效 🔔」行）静默丢弃。
- **根因**：`beatWindow` 返回场景局部帧坐标，hook 求值坐标系由「组件挂在哪层 Sequence」决定；场景层求值+beat 局部锚=恒错配。tsc 与既有机器门均无法拦截（类型全合法、门只查 cue 锚与帧覆盖）。
- **处理方式**：hook 移入 beat Sequence 内组件求值（对齐 P3Route/P5Security/P6Laws 既有范式）：P0Hook `ThirdRoad` 改收 `cardAt` 内部求值 + 新增 `BeatPush`（0-B 拍首锚 p0-04）；P1Folder `GoldenCard` 接 `enter`（idAt 生效）、`Governance` 加 `dashOn` 门控（gitAt 生效）、计数徽标提取 `DriftBadge`；P2Ledger 新增 `BeatPush`；P4Governance 章戳提取 `CaseStamp`；`AblationPanel` 加 `footer` prop 承载第三行。tsc/单测通过；**未重渲**（用户裁决 2026-10-13），缺陷表现以 v1 交付冻结，v2 重制时自然吸收。
- **后续防范**：motion hook 一律在 beat Sequence 内的组件里调用，锚传 beat 局部帧；场景层只算 `w()/at()` 窗口并以 prop 下传。可在评审清单加「场景层 hook 调用」检查项；QA 抽帧对「入场型装置」抽 beat 首帧比对（瞬现=progress 恒 1 的指纹）。

---

<a id="I-216"></a>

## I-216：阶段①编制层系统性缺口：类比漏登进口播、穿透矩阵不满额、真值锚未钉（2026-10-09，E1 已修——横向待查；原编号 212，2026-10-13 主干内撞号自 212 顺延为 213，2026-10-14 并入本分支时再撞号——本侧 213 已被 ep1 复用图条目占用——二次顺延为 216）

- **表因**：E1（claude-code-explained-video）阶段① C 型产物 gl-notes.md 经五维对抗审计（契约符合 / 穿透覆盖 / 漂移鲜度 / ①→②接口 / 补全批评）发现编制层缺口 20 项：P0——附录 A 类比登记表漏登「打字机」「一条沟」且 v3 逐字稿已进口播、「闸门给胆」系②新造未登记（「唯一准入清单」宣称被证伪）；P1——冻结真值锚未钉 commit（「逐字冻结」声明对不上主干现行、差 234 行文案精调）、数字穿透未达契约「全量」口径（8 项断言无 C.2 记录）、非数字断言「抽 10 条」零登记零转移、C.2 #9 定性止于 CC 源码层漏材料层穿透（learn-claude-code 各章 README「深入 CC 源码」折叠区可回源、实测代穿透零失真）、站点轨 s01–s04@67a9126c 全系列无台账无归档字节、进⑦鲜度门未登记、「系列口径卡」引用悬空（禁喻词表三处互不一致、五集域词零登记）、archify 承接形态与契约条文分叉（archify-html/ 全系列不存在、html_overrides 注释指向已不存在的分镜条目）；P2——A/B 型标签与归档指针缺失、gl-notes 未链接 source-map、.toml 头注日期自相矛盾、LICENSE 无 sha256、官方页仅指纹无字节副本、英文口播例外清单两套口径等。
- **根因**：三层。① Stage ① 编制层（附录 A/C、冻结登记）**零机器门**——类比完备性、穿透覆盖矩阵、真值锚全靠人肉自律，审计员用 grep 即证伪其宣称；② C 型契约的「上游 analogy.md 承接」动作无可勾选记录，漏登的机制层根因不可追溯（.temp 沙箱清理后不可复算）；③ 跨集共享口径（禁喻词表/域词/片头）无 SSOT 落点，各集 planning 头注自行抄录必然漂移。
- **处理方式**（2026-10-09 E1 全修；冻结正文零改动、全走编制层增量）：附录 A 补登 #10–#12 + 收录判定标准 + 编制来源声明；C.2 #9 拆双层口径 + 补穿透 #10–#14 + 修两处行号偏差（max_tokens :91→:89；agent_loop :85–111/27 行→:85–113/29 行）；新设 C.4 非数字抽样 10 条、C.5 勘误（§9.2「模拟放行」上游 10cfdc028 已修正为「『接受编辑』预检」）；头部钉真值锚 `41215b5b3` + B 型标签 + source-map 链接；C.1 修 HEAD 拓扑描述（实为 fork 旧尖、落后非领先）；`source_ledger.py fetch` 补登 `s01f-`–`s04f-` 八条 + `source-archive/67a9126c/` 字节归档（与台账指纹逐条对账一致）+ LICENSE sha256 入档；官方三页 2026-10-09 鲜度快照归档（`doc-snapshots-20261009/`：两句官方引文与六种权限模式成立、权限句微调为「not **by** the model」、**hook 事件清单已明显超过 33 个快照口径**——p5-21「三十三个」趋势化决策移交②审校）；source-map 新增 §六口播词表 SSOT（10 共通禁喻 + ep5 补充 + 「师傅」分歧登记 + 五集域词表）与 §七片头三句锚定；.toml 头注日期统一 2026-07-28→07-29（与 [[pin]] 块对齐，笔误级）；台账 `verify` FAIL 0/WARN 3（官方页漂移，已定点裁决）+ `audit --episode 1` FAIL 0。移交②审校清单：narration auto 链丢「接受编辑」首段（:204）、planning「五机制回看」应为四机制（:46/:73）、英文例外清单统一、p5-07「登记表」域词裁决、「三十三个」趋势化。
- **后续防范**：ep2–ep4 与 E1 同日同流程冻结，缺陷类别疑似系列性复现——各集进入阶段①审校时按**横向抽查清单**首查四项：①头部真值 commit 钉没钉（ep2 头部已见同构缺陷「重冻自 172 现行版」未钉）；②附录 A 完整性（正文明喻 grep vs 登记表 + narration 用喻反查）；③C.2 覆盖矩阵（冻结正文数字断言集合 diff 已登记标题）；④C.1 描述类断言抽查（拓扑/日期类表述与实测对账）。五集附录 taxonomy 漂移（ep1–4「附录 A+C」无 B、ep5「附录 A+B」同名异义）随各集审校统一。
- **RSI 候选（攒批回流 vibe-video 仓，本轮不动手）**：① Stage ① 最小机器门两条——「冻结正文数字断言集合 diff 附录 C.2 已登记标题」「附录 A 类比物词表 grep narration」（纯离线文本可实现，本轮已人肉代跑）；② C 型流程增「上游 analogy.md：在场已承接 / 不在场」勾选项；③ archify 承接条文修订（archify-html/ 实体拷贝条款 vs 五集 repo 级链接直取实践的全系列分叉）；④ `tests/test_source_map.py` 的 `VIBE_VIDEO_TEST_WORKSPACE` 门控在两仓 CI 均未设置——信源层执法无任何自动化路径；⑤ C 型验收句补「材料层穿透」（止步 CC 源码层【三】会漏掉 README 折叠区可回源的转述核验）。
- **同类问题影响**：claude-code 五集全部 gl-notes 冻结件；未来一切 C 型（guided-learn 信源）分集；B 型 source-notes 的穿透矩阵纪律同参照。

---

<a id="I-217"></a>

## I-217：「坏法/堵」准行话词族跨面清零：文档/配图/三集脚本直述化与媒体面分叉登记

- **表因**：用户指出 013 蓝图 §1 读法句（「先看坏法，再看谁来堵」）不像自然工程叙述，「坏法」「堵」两词业余，要求按「先看要解决什么问题，再看怎么解决、怎么验证真的解决了」句式全面整改。
- **根因**：「坏法/堵住机制/堵法」是早期口癖准行话，I-227 去比喻轮清的是比喻喻体、未覆盖这类词族；同一词族在 SSOT 文档、配图标签（candidate/HTML/PNG）、mermaid README、三集分集脚本（narration/storyboard/planning/glossary/tsx 屏上字）多面复制，任一面单改都会留分叉。
- **处理方式**：文档面 9 文件 40+ 处改「失效/失效形态/防护机制」（013 表头「堵住机制」→「防护机制」、读法句改自然句式；011/014/142/175/200/230/171/176 同族；030 堵车/173 包裹/176 门口等类比内物理义与 CHANGELOG/issue 台账豁免保留）；配图面 layer-mechanism-map 与 lifecycle 两 candidate 改签后 finalize 四门全过、capture-arch-diagram 重采 dark/light PNG、旧 browser-check 回执挪走重跑、节点拓扑零变动（3 处 resolvedCrossovers 系上轮既有 advisory）；governance-demolition/seal-off-caliber/mechanism-experiment-matrix/two-waiting-deaths 四个无 candidate 视频资产 HTML 按 grep 计数断言直改标签；分集面三集全改——context-layer 在产（narration 4 句等字数替换保 TTS 时序、tsx 屏上字等长、4 张 episode HTML 从已净 docs candidate 重出）、horizon-context 与 claude-code-multiagent 已交付集改文本。
- **处理方式（2026-10-17 增量·「坏」动词族残留轮）**：用户指出 013 L203「Agent 自己先坏/坏在『喂错了什么』」用「坏」抽象不专业，要求按 V8 全文整改；11 代理只读 Workflow（5 段 finder→5 段对抗核验→完整性评审）产出 80 确认/8 过度矫正剔除/约 20 评审补漏。013 约 115 处落改：「坏」动词位→失效/降质/出错（L203「Agent 自身先降质」、表头「拆掉这段转换坏什么」→「拆掉这段转换导致什么失效」四方逐字对齐、「错法」→「失败形态」）；「喂」族→供给/输入（「谁喂谁」→「谁依赖谁」统一）；「静默瞎猜」7 处统一→「静默臆测」（不用「推断」，与 provenance inferred 合法口径撞名）；管族按语境分工（无法约束/拦截不到/执法到位/治理覆盖不到）；「说了算」→「真值由谁定/不由模型自己决定」；打码→掩码、坑→陷阱、抄一份→存副本、重拼→重装配、实挂→实际挂载、垃圾定义→非法定义（L1101 lab 日志逐字输出豁免）等。011 同族同步约 35 处（三现象镜像句、M2 打码/扣行、D6 行名、L469 双「半边坏」、错法/带得走/单拎/经典坑）；lab 脚本 print 字面同步。配图 3 张重渲全过四门（lifecycle 瞎猜→臆测、object-lifecycle 与 failure-map 垃圾定义→非法定义；crossings advisory 均为 null、拓扑零变动）+ capture-arch-diagram 重采双主题 PNG。防过度矫正保留：「兜住/兜底」（通行工程称谓）、「往 SQL 生成之前挪」「裸写」（与 industry-landscape 图标签三方一致，避免第 4 张重渲）、「最硬约束」（硬证据义）、破坏实验族/好坏（既定术语）。数字多重集对账零变动（013/011 前后 digit-multiset NONE）。
- **处理方式（2026-10-17 增量·媒体 pass 收敛轮）**：context-layer 媒体面随 I-218/I-219 合并生产 pass 收敛：p0-25/p1-13/p1-28/p8-25 四句重 TTS（edge 薄包装直调避开 pre-TTS 门自锁，digest 增量缓存只重配改稿句＋audio/manifest.json 管线再生，293 句对账、纯语音 25.24 分钟）；lifecycle 章节素材 --force 重录（lc2 全 8 章，采集 fps 门 61+ 全过）吸收「瞎猜→臆测」标签。
- **待收敛**：仅剩 horizon-context-video 成片重制待办（独立集）；context-layer 本条媒体面已随本轮收敛（draft 重渲见 I-218/I-219 增量）。horizon 分集文本/屏上层与 011 现行术语存在开放分叉——权限天花板（narration p5-06/manifest/views label「权限天花板只减不增」/P5Identity caption）、静默瞎猜（p4-12/P4Ledger 屏上）、三症状/三病灶（storyboard 备注），与 011 本轮「会话权限上界/静默臆测/三类失效现象」双词并存：分集钉 011 gen2 冻结 @192ae6ca9（该版含旧词，成片与文本自洽），重制前须逐条裁决——文本层随重制同步改词、或按「钉冻结版」豁免保留，勿默认漏改。
- **后续防范**：准行话词族（坏法/堵法类）与比喻喻体同属 SSOT 层直述化对象，去口癖轮应同时 grep 名词化行话；**V8 词表只收名词形（坏法/堵法），动词位（先坏/坏在/坏掉/喂/瞎猜/管不住/说了算）是漏网面，去口癖轮须词族整体 grep（名词位+动词位+自造缩略）**；替换名先查既有术语撞名（臆测 vs 推断/inferred 判例）；带 durationSec/sha 的派生清单（audio manifest、录制清单）只能由管线再生、严禁手改文本；改 candidate 后旧 browser-check 回执须挪走重跑（复认 I-059 轮同一坑）；多命中替换必须带唯一性断言（长句优先、子串哨兵防重复计）。
- **同类问题影响**：其余分集（concurrency/memory/dream-rsi/jev/self-evolving 等）的「堵」命中均属类比层口语（堵门/撞墙/两条路都堵），按豁免边界不动；若后续扩面，须按「术语位改、类比位留」二分，且已交付集每改一句旁白即登记成片重制。

---

<a id="I-218"></a>

## I-218：013 §2.1 三现象代表性核验：补现象四（模型侧根因）＋登记簿九簇 42 行扩容十簇 49 行

- **表因**：用户质询 013 §2.1 以三现象（口径散落/执行算错/访问控制被绕过，011 §1 Snowflake 口径）引出 Context Layer 必要性，问这三类在「Context/Harness 所解决的全部典型问题」里是否够代表性、缺则替换或补充。
- **根因**：三现象全部来自数据上下文叙事线，只直接代表问题空间的语义正确性＋权限半边；6 路并行调研（仓内三族＋论文/博客/开源三路，93 条条目收敛十类正交分类）判定缺口结构性——模型认知架构极限（Context Rot/窗口/多轮退化/工具饱和/无状态）是三根因逻辑上推不出的独立根因源、恰为外部文献（Anthropic/Chroma/CoALA/Letta/Manus）着墨最重的半边；原 L189「九簇是三根因的展开」过度拉伸（42 行中约 25 行引入三根因之外的新根因类）。另有三处登记簿级缺口：多 Agent 协作三现象＋九簇双缺（CE2 八算子第 7 自认跨轴未单列）、缓存经济性 §6.3 有设计无失效行（叙事倒挂）、§5.4 三件认证威胁未入九簇。
- **处理方式**（用户拍板：补现象四＋全面对账入册）：①§2.1 补现象四「任务一长、会话一换，Agent 自己先坏」＋根因④「模型认知资源结构性不足」（数字复用 §1.6 既有行，唯一新数字＝Chroma 18 旗舰模型一手实测），L189 改双源展开（1.1–1.3 承数据侧三根因、1.6 行 1/3/5 承根因④、其余行承正交根因面）；②登记簿扩容：§1.6 +缓存前缀失效行（Anthropic prompt caching＋Manus＋172 §6/§10 争议二转锚，§6.3 设计获得对位行）、§1.8 +认证失效三行（confused deputy/token 透传/状态句柄冒充，§5.4 威胁表入册）、新增 §1.10 协作簇三行（上下文割裂/认领竞态 TOCTOU/协商不可追踪，Cognition 两原则＋175 E1–E5 转锚），九簇 42 行→十簇 49 行全量计数同步（013 正文 10 处＋frontmatter＋readme/knowledge-map/mermaid README）；③§2.2 八算子覆盖度由六项改七项（跨代理/系统共享→§1.10 落位，仅多模态仍未单列）；④三图重渲全过四门：first-class-object（SYM 节点四类失效；sublabel「过量与缺失」超宽致 validate 挂，收紧为「过量缺失」后过）、failure-map（+C10 协作簇、1.6/1.8 行数更新、T3 带改名、fm 卡片改十簇×五轴）、architecture（REG 节点十簇×49 行；2 处 resolvedCrossovers 系上轮基线同值 advisory，等长文本替换未新增，按上轮口径接受）；旧 browser-check 回执挪走重跑（复认 I-217 同坑）；⑤参考新增 6 条（Chroma 一手页/Anthropic CE 博客/Anthropic prompt caching/Manus/Cognition/CoALA——Chroma 无 arXiv 号勿引编号；CoALA 作者名调研代理报错，arXiv meta 核正为 Sumers/Yao/Narasimhan/Griffiths）；⑥媒体面文本同步：narration p0-25/p1-13 等字数改「十类、四十九行」（TTS 时序可保）＋build_narration 再生 json、planning/storyboard/component-glossary 同步、P0Errors.tsx 屏上字与计数器等长改写、views/failure-map.json（fm2-open 十簇+focus 追加 c10、fm2-ends 末端三簇）。
- **处理方式（2026-10-17 增量·媒体 pass 收敛轮）**：三图（failure-map/blueprint--architecture/blueprint--first-class-object）章节素材 record_archify_all --only 逗号集 --force 定点重录（干跑「产物已齐」不感知内容漂移——mp4 为 10-15 旧录而上游 10-17 已改，齐备判定必须 --force 覆盖；采集 fps 门 61–62 全过）；archify_lead 63/63 章回写真实 lead_sec＋archify_manifest 再生（12 图/63 章）；P0Errors 屏上字（十簇计数器）随 draft.mp4 重渲吸收（48543 帧全编码、71.1MB；qa --beat-heads 4 全片分布＋--last-n 6 尾幕渐黑体检均 FAIL 0·WARN 0）。
- **待收敛**：draft 已重渲（2026-10-17）待人工审；render --final＋captions＋deliver 待人工确认后执行（用户裁决停在草渲待审）。
- **增量（2026-10-19 评审轮）**：PR #1195 review 修复屏上术语（跨轴组合/沉淀轴段名）与 8-M lead（另同步组件注释术语）后，draft（2026-10-17 渲）相对现行码已过期——终渲前须重渲 draft 或直接终渲，并重跑十项体检（现行体检结论对应旧屏上文本）；另 p0-09/p0-17/p0-24 三句已等长改词（错法→失效，md/json/manifest 三面同步），音轨仍为旧词，随终渲前重配。
- **后续防范**：「用 N 个典型问题引出机制必要性」类论证，选样前先对问题空间做正交分类核对（本次十类），防单叙事线（如 Snowflake 数据侧）冒充全域代表；登记簿行数/簇数是跨面钉定数字（正文/图源/README/分集脚本），任一改动须全量 grep「九簇|九类|42 行|四十二行」类口径清零；archify 节点 sublabel 改长文本先想 validate 的最小投影字号门（6px），超宽收紧措辞而非动布局。
- **同类问题影响**：011 §1 三现象叙事在 Horizon 域内自洽、不动（013 已明示分叉：现象一至三承 011、现象四为本篇补充）；T9 多代理族此前三现象＋登记簿双缺，本轮入册后 175 E1–E5 破坏实验获得登记簿对位行；Chroma《Context Rot》引用只落一手页 URL（arXiv 编号存疑勿引）。

---

<a id="I-219"></a>

## I-219：013 §2 章题「第一性对象与理论锚」名不副实＋「第一性对象」生造术语全仓置换「研究对象」

- **表因**：用户质询 013 §2 章题怪、未准确表达章节主旨。核验成立：「理论锚」只盖 §2.2 形式定义一角，§2.1 问题定义、§2.4 分析单元、§2.5 研究范围全在题面之外；且全篇其余章题均为「名字：说明」式（§1 失效模式登记簿：十类失效汇总、§3 总纲：三面蓝图…），唯 §2 裸并列「A 与 B」。
- **根因**：章题沿用了生造词「第一性对象」（本意 first-class object，误沾「第一性原理」语义，违反 Plain Language 规范），并顺手拼进「理论锚」凑并列，未按章节实际载荷（问题定义→形式/产品侧定义→分析单元→范围）取名；该术语随后跨文档扩散（011、gl-notes、mermaid README、分集 planning/guided-views 标签），形成跨面术语债。
- **处理方式**（用户拍板：章题改「问题定义与分析单元」＋术语全仓换「研究对象」）：①013 五处（L189 章题、L191/L225 正文、L245 图题、L259 §3 章首回指）；②011:476 与 horizon gl-notes:498 同句式同步；③mermaid README:281 行改「§2 问题定义与分析单元」并顺手修 I-218 遗留计数漂移（「三症状三病灶」→「四类失效四个根因」，同行备注同步）；④分集 planning.md 两处（L16 章名列表、L25 钩子锚点）；⑤first-class-object 图 candidate meta.title 改「研究对象与分析单元：每轮装配事务」，finalize --quality showcase 四门全过（2540ms，旧 browser-check 回执先挪走重跑，复认 I-217/218 同坑）、.mmd 头注同步、双主题 PNG 重采（4736×3488，925574/898755 B 过 1310720 B 门）；⑥分集媒体文本层四件同步（public/archify/blueprint--first-class-object.json、views/ 同名件、archify.manifest.ts 的 fco-objects label、html/blueprint--first-class-object.html 派生件——标题×3＋guided-views 标签×1，初扫漏网经全仓 grep 复扫补齐）。slug `first-class-object` 与目录名不改（ID 非内容）；CHANGELOG:184 历史版本条目按变更记录载体冻结不动。
- **处理方式（2026-10-17 增量·§2 小节改名与 §2.2 重排轮）**：用户质询 §2.1/§2.2 小节题名与 §2.2 行文（伪数学、无分段、引用无链接），延续本条「题名名不副实」族：①§2.1 改「为什么需要：Agents 常遇到的四类问题」、§2.2 改「上下文工程的学术定义」，§2 导语「形式定义」同步改「学术定义」（旧词「形式锚」全仓 grep 零残留）；②§2.2 定义 1/3/4 各自成段、式 1–4 由 Unicode 伪数学全转 LaTeX（式 2/式 4 display 块）、八算子①–⑧行内串转 8 项有序列表、「其一/其二/其三」超长段拆三项列表、Anthropic 工程口径独立成段，§2.4 同批式 3/式 4 片段同步转 LaTeX；③引用补跳转：arXiv:2510.26493 与「Anthropic 官方定义」链接化、Dey 2001 经 Crossref 核验补 DOI 链（正文＋参考节 URL）、「010 的转述」死文本转仓内相对链接；④实测发现：wiki 管线 rehypeSanitize 先于 rehypeKatex 运行，display 数学被降级、`\tag` 报「works only in display equations」不可用——式编号保留在正文文字而非 `\tag`；渲染验证经 apps/negentropy-wiki MarkdownRenderer 真实管线 5 断言通过（KaTeX 成渲染、零 katex-error、伪数学清零、四链接成 `<a>`、货币 `$14.2M`/`$12.8M` 不误配对）；⑤§8.3 式 5–7 符号（M_s/M_l/f_transfer 等）仍为 Unicode 伪数学，与式 1–4 形成双轨，留待后续统一轮处理；分集文本层与媒体面无小节名/术语命中，无同步项、待收敛清单不变。
- **处理方式（2026-10-17 增量·收敛轮：式 5–7 统一＋三症状清零＋first-class-object 重录）**：①013 式 5–7 记号 LaTeX 化（L404 §4.1 资产表/L760 §8.3/L856 §9 共三处记号本体转行内数学，式编号引用不动；经 wiki MarkdownRenderer 真实管线断言 KaTeX 成渲染零报错）——上条增量登记的「双轨留待后续统一轮」即本轮兑现；②分集「三症状」旧计数 12 处全链清零（storyboard 7-B 镜名/画面/动效三形态、P7ReadPath 注释×2＋caption、views/blueprint--first-class-object.json note、html 派生件 5 处经 patch-archify-html.py 再生自动吸收 docs 原件「四类失效/口径·证据·越权·过量缺失」节点）；③声画计数错位连坐（本轮新发现）：7-B 特写画面钉回四标记而口播说三——p7-03「开头三种错，全发生在这一次事务里。」等长改「开头三种错与过量缺失，全在事务里。」（17 字符，md/json 双面）并入重 TTS（重配清单 4→5 句）；④first-class-object 两章（fco-objects/fco-txn）重录，定向目检 p7-03 帧确认症状节点四标记＋caption「四类失效归位」＋字幕新文案三者对齐；⑤防误伤裁决：「十簇」为 013 章题十类/图注十簇并存的合法术语不动、「三种失效」P0 章名＝开场 demo 三错语境不动（P7 补第四类成四类，叙事自洽）、L854 小节标题 f_transfer 不转 LaTeX（保锚点稳定）。
- **待收敛**：draft 已重渲（2026-10-17）待人工审；终渲＋交付待人工确认（同 I-218 口径）。
- **后续防范**：章节题名须盖全该章载荷并循全篇「名字：说明」题式，不得以子节概念（如「理论锚」）冒充全章概括；生造术语入正文前先过 Plain Language 规范（本例「第一性对象」当写作「研究对象」），一旦入图源/分集脚本即成跨面钉定词，改名成本随面数线性增长。
- **同类问题影响**：013 内部对 §2 的两处既有指称（§3 章首、mermaid README）原写作「第一性对象与分析单元」，本轮与新章题对齐为「研究对象与分析单元」；其余文档族（014/015/mapping）无该术语命中，零外溢。

---

<a id="I-220"></a>

## I-220：Home Chat 新建 Session 后对话被路由到旧 Session（2026-05-10）

- **表因**：用户在 Home Chat 已有 Session A 时点 sidebar `+ New` 创建 Session B，随即在 B 输入框 Send，消息却出现在旧 Session A。evaluate_script 同步模拟复现：Round 2 从 +New 点击到 Send 仅 8ms，三方（querySessionId、bodyThreadId、locationSearch）全部 stale 为旧 A。后端交叉验证确认：RCA-PROBE-2 应在 session `3ba0c550` 但被持久化到了 `30846c12`。详见 [baseline trace](../.context/issue-rca-home-session-routing/01-baseline-trace.json) 与 [RCA 文档](../.context/issue-rca-home-session-routing/02-rca.md)。
- **根因**：Next.js 16 App Router 的 `useSearchParams()` + `router.replace()` 构成的 sessionId 更新链路存在不可消除的异步延迟。`sendInput`（`home-body.tsx:672`）是普通 async 函数表达式，每次 render 重建闭包。当 +New 后极短时间内（实测 3-11ms）触发 Send，闭包中的 `sessionId` 和 `agent` 均为 stale 值——因为 `router.replace` 尚未 flush，React 尚未 re-render，`useMemo` 依赖 `[sessionId, user]` 的 agent 未重建。
  ![I-220 时序图：用户在 Home Chat 点击 +New 创建 Session B 后 8ms 内点击 Send，因 router.replace 异步未 flush，home-body.tsx 的 sendInput 闭包仍持有旧 sessionId=A，消息被错误路由并持久化到旧 Session A。](../assets/architecture/agents/issue--session-stale-sequence-dark.png)

  > 图源（可 diff 文本）：[`issue--session-stale-sequence.mmd`](../assets/mermaid/agents/issue--session-stale-sequence.mmd) · 交互版（下载到本地打开）：[`issue--session-stale-sequence.html`](../assets/architecture/agents/issue--session-stale-sequence.html)
  - **处理方式**：在 `sendInput` 入口添加三重同步守卫（[home-body.tsx:720](../apps/negentropy-ui/app/home-body.tsx)），不撒网、不改 sessionId 路由架构：
  1. `!agent` — agent 未就绪（原有逻辑）
  2. `switchingSessionRef.current` — +New 后同步置 true 的 ref 信号，在 agent 重建后由 auto-send useEffect 清除
  3. `agent.threadId != null && agent.threadId !== sessionId` — agent 实例与当前 sessionId 不一致（兜底检测）
  - 守卫命中时走 pending 路径：消息缓存到 `pendingSendRef`，由 auto-send useEffect 在 agent 重建后自动发送到正确 session
  - `startNewSessionWithLlmTarget` 在拿到新 session ID 后回填 `pendingForSessionRef.current = newId`
- **验证证据**：
  - 反向回滚单测：[`stale-agent-guard.test.tsx`](../tests/unit/features/session/stale-agent-guard.test.tsx) — 删除 guard → 1 failed，保留 → 637 passed
  - 浏览器实机 4 轮验证（dev server localhost:3192）：全部消息正确路由到新 session（qs === btid === newSessionId）
  - 守卫命中确认：Round 1 出现 toast "Agent 正在初始化，已排队待发送..."，doSend 从 auto-send useEffect (L781) 调用
- **后续防范**：
  1. `home-body.tsx:721` 的 `console.warn("[ISSUE-NEW] stale-agent guard")` 保留作为长期反馈信号
  2. BFF mismatch warn（`route.ts` sessionId/threadId 不一致时 warn）作为后端兜底监控
  3. **已知限制**：session 切换（点击已有 session）存在同类 race condition 但不在本次修复范围——sidebar 切换的 `setSessionId` 路径未经过 `switchingSessionRef`，需独立处理
  4. **production standalone build 的 `router.replace` 失效**是预存基础设施问题，与本次修复无关
- **同类问题影响**：I-059 / 061 / 063 / 064 均涉及前端状态机竞速。本 ISSUE 的 "ref 同步信号 + pending 自动重发" 模式可作为同类 race condition 修复的通用范式。

---

<a id="I-221"></a>

## I-221：Memory content 字段被写入结构化 JSON 而非自然语言

- **表因**：Memory Timeline UI 上 Semantic 类型记忆显示为 JSON 对象（如 `{"id":"verify-dev-fix:...","type":"verification_task",...}`），用户无法从卡片中理解记忆含义。
- **根因**：
  1. `InternalizationFaculty` 指令中有"输出的 Markdown/JSON 必须严格符合 Schema 定义"（`faculties/internalization.py:50`），Agent 据此将 `save_to_memory` 的 content 参数填入结构化 JSON；
  2. `save_to_memory()` 函数（`agents/tools/internalization.py:23-88`）对 content 参数无格式校验，JSON 畅通无阻地写入 `memories.content` 字段；
  3. `save_to_memory` docstring 对 content 参数无格式约束说明，Agent LLM 看不到"必须是自然语言"的提示。
- **处理方式**：
  1. 新建 `engine/governance/content_validator.py` — 零依赖同步 JSON 检测工具（`validate_memory_content()`）；
  2. `save_to_memory()` 加入 fail-fast 校验 — 检测到 JSON 时返回 `{"status": "failed", "error": "..."}` 并附带正确用法示例，引导 Agent 自我修正；
  3. `InternalizationFaculty` 指令 — 将"格式严谨：输出的 Markdown/JSON 必须严格符合 Schema 定义"替换为"Memory 写入约束：content 必须是自然语言描述句，严禁传入 JSON 对象"；
  4. 单元测试 13 条全绿，回归测试 34 条全绿。
- **后续防范**：
  1. Agent 工具的 content/docstring 应显式声明格式要求，不可留白让 LLM 自行推断；
  2. Agent 指令中涉及"格式"的措辞需区分**工具输出格式**（JSON Schema 用于 API）和**记忆存储格式**（自然语言用于人可读）；
  3. 记忆写入路径应建立格式守卫（至少是同步快速检测），防止非预期格式入库。
- **同类问题影响**：
  - `add_memory_typed()`（`memory_service.py:1450`）同样无格式校验，后续若 Agent 通过 `memory_write` 工具写入 JSON 也会出现同类问题，可考虑在此路径补充校验；
  - `_simple_consolidate()` 路径存储的原始对话格式（`[User] text`）虽非 JSON 但也非语义记忆，可作为后续优化项。
  - `asyncio.gather(return_exceptions=True)` 误吞 cancel 是 Python asyncio 协作式取消的经典坑，凡使用该模式的批处理循环都需复核是否会吞掉自定义 cancel 异常。

---

<a id="I-222"></a>

## I-222：升级 共享 DB 迁移版本超前致 cli.sh **启动期** alembic upgrade 失败（不止测试库）（2026-06-07）

- **表因**：会话中段（数小时后）`cli.sh restart` 在 Phase 3 数据库迁移报 `Can't locate revision identified by '0064'` 而**中止启动**，全栈无法拉起。
- **根因**：I-119 同源升级——共享 PostgreSQL 的**生产 `negentropy` 库**被另一更高分支 workspace 的 `alembic upgrade head` 迁到 0064，而 puebla-v3 本地 head 仅 0062（0063/0064 不在 `origin/feature/1.x.x`，属未合并分支）。cli.sh 启动无条件 `alembic upgrade head`，current=0064 本地不可解析 → 失败中止。生产 schema 0064 为 0062 的加列式超集，故 0062 代码运行无碍，唯启动迁移步骤踩雷。
- **处理方式**（最小可逆缓解）：迁移前临时 `UPDATE alembic_version SET version_num='0062'`（仅指针、不动 schema）使 `upgrade head` 在 0062=head 处 no-op，迁移阶段过后立即恢复 `'0064'`（真实 schema 态，保护其它 workspace 不被 0063/0064 重放误伤）；窗口约 4s。
- **后续防范**：① 见 I-119 根因修复（DB 按 workspace 唯一化，dev 库亦然）；② cli.sh 迁移步骤宜容忍「DB 版本超前本地 head」（视为 no-op + 告警）而非裸报错中止——超前是共享 DB 常态，不应阻断启动。
- **同类问题影响**：共享 postgres 上多 workspace 并发开发的启动链路；环境性，非产品代码缺陷。
- **验证**：stamp 0062→启动→恢复 0064 后四服务正常拉起。

---

<a id="I-223"></a>

## I-223：Documents 页图片把自动文件名当 figcaption 显示 + 全局技能「卡片可见 ≠ Agent 可用」

- **表因**：Knowledge/Documents 页渲染 perceives 抽取的 PDF 时，无图注的图片（如论文 logo `fig_p1_1.png`）下方显示出无语义的 "fig_p1_1.png" 文本；另：把技能标记 `is_system` 仅令其在 Skills 卡片对全员可见，却未注入任何 Agent 的 Progressive Disclosure。
- **根因**：
  1. **渲染层**：`DocumentMarkdownRenderer.tsx::DocumentImage` 对 `alt` 真值即渲染 `<figcaption>`；而 perceives 对无图注图片输出占位 `alt=<文件名>`，致文件名被当图注。
  2. **机制层**：`skills_injector.resolve_skills` 仅注入 `Agent.skills` 数组中显式列出的技能；6 个内置 Agent 经 `agent_presets._build_payload` 硬编码 `skills=[]` 且会被 "Sync Negentropy" 覆盖——故 `is_system`（可见性）与「被 Agent 调用」是两套正交语义。
- **处理方式**：
  1. 渲染层新增 `isMeaningfulCaption`：以「是否含空格」为关键判别——纯文件名 / 自动命名（`fig_p1_1` / `figure-2` / `image_4`）等无空格 token 不渲染图注，含空格的真实图注（`Figure 1: ...`）照常保留（含空格判别避免误伤 "Figure 1" 这类以图号开头的真实图注）。
  2. 机制层新增正交字段 `Skill.is_global`（迁移 0063）+ `skills_injector.resolve_global_skills`（强制 `warning` 注入，永不阻塞 Agent 启动）+ 在 `model_resolver._load_subagent_row`（DB 路径，合并去重）与 `_dynamic_instruction`（fallback 路径，互斥追加）双路径并入；技能 `pdf-fidelity-restore` 以 `is_system+is_global+PUBLIC` 种子（迁移 0064）+ 模板 YAML + `.agent/skills/SKILL.md` 三处同源物化。
- **后续防范**：
  1. **占位 alt 不得当图注**：凡「文件名兜底 alt」均须在渲染层与真实图注区分；判别用「含空格」比「前缀正则」稳健（前缀正则会误伤 `Figure 1: ...`）。
  2. **「可见」与「可用」分层**：技能/插件的 RBAC 可见性（`is_system`/`visibility`）与「被 Agent 实际调用」是两套正交开关，新增「全员可用」诉求须走注入热路径（`is_global`），而非仅改可见性。
  3. **全局注入恒 warning**：注入到全体 Agent 的技能若 `enforcement_mode=strict` 且缺 `required_tools`，会令缺工具 Agent 退化为无 system prompt；`resolve_global_skills` 强制 `warning` 守住此安全不变量。
- **同类问题影响**：所有走 `DocumentMarkdownRenderer` 的文档渲染（图注抑制对全体文档生效）；所有经 `_load_subagent_row`/`_dynamic_instruction` 装配指令的 Agent（一核五翼 + 未来新增，均自动获得全局技能）。
- **附带发现（perceives auto_batch 图注归属差异）**：对 28 页（< 60 页阈值）PDF 强制分批（threshold=10）实测：分批 + 跨片合并保全全部内容（7 图 / 2 表 / 公式 / 全文，图片 src 零重复，dedup 正常），但 Figure 1 / Figure 4 的图注在分批路径落为**正文文本**而非 `img alt`（docling 单切片 vs 全本的图注归属差异）。结论：内容无丢失，仅图注「位置」差异；28 页默认走单次路径（图注归属更整齐）为正确选择，分批保留给真正大文档（> 60 页）以可靠性优先。
- **验证**：前端 `DocumentMarkdownRenderer.test.tsx` 新增 2 用例（文件名抑制 / 图注保留），7/7 通过；后端 `test_skills_injector.py` 新增全局注入 + 安全不变量用例，34 passed；迁移 0063/0064 实测 `alembic upgrade head` 成功，`resolve_subagent_instruction` 对一核五翼 6 个 Agent 均注入 `pdf-fidelity-restore`（缺工具仅 warning，不阻断）。

---

<a id="I-224"></a>

## I-224：`backend-unit` CI 作业缺 Postgres 服务——全量单测连库失败（潜伏红，2026-06-07）

- **表因**：`backend-quality / Backend Unit Tests` 作业 2225 个单测全部 `OSError: Connect call failed ('127.0.0.1', 5432)`，作业失败；其 `needs` 的 integration/performance 作业因而连带不执行。多分支（含 `feature/1.x.x` 基线本身）CI 长期常红。
- **根因**：I-111 在 `tests/conftest.py` 引入会话级 autouse fixture `_isolate_test_database`（数据安全防护），会话开始即**无条件** `CREATE DATABASE <db>_test`（asyncpg 连维护库）+ `alembic upgrade head`，强依赖可达 Postgres。但 `reusable-negentropy-backend-quality.yml` 的 `backend-unit` 作业**无 `services.postgres` 容器**（仅 integration/performance 有），workflow 级 `env.NE_DB_URL` 又指向 `localhost:5432`——单测一启动即在 setup 阶段连库失败。该 workflow 最后一次结构性改动（PR #594）早于 I-111（PR #877）落地 fixture，故 service 从未为 `backend-unit` 补上；又因 backend-tests 仅在 `apps/negentropy/**` 变更时触发，期间多为 UI-only 改动，缺陷潜伏至首个触及后端的 PR 才显形。
- **处理方式**：为 `backend-unit` 作业补齐与 integration/performance **完全一致**的 `pgvector/pgvector:pg16` 服务块（`CREATE EXTENSION vector` 依赖该镜像，非 vanilla postgres）。fixture 自建并迁移 `test_db_test`，`alembic env.py` 在迁移前自动 `CREATE SCHEMA negentropy` + `CREATE EXTENSION vector`，故**无需**额外 `init_test_db` 步骤（与 integration 路径的差异：integration 跑预置库故显式 init，unit 由 fixture 动态建库）。
- **后续防范**：
  1. **「测试夹具的隐性外部依赖」必须在所有消费该夹具的 CI 作业同步满足**——session/autouse 且无条件副作用（建库 / 迁移 / 连网）的 fixture，等价于对**全部**收集到的测试施加前置依赖；新增此类 fixture 时须同步审计每个运行该测试目录的 CI 作业是否具备其依赖（此处 unit 作业被遗漏）。
  2. **路径过滤触发的 workflow 易掩盖潜伏缺陷**——`paths: apps/negentropy/**` 令后端 CI 仅在后端变更时跑，UI-only 期间的红 = 不可见；评审引入「无条件外部依赖」的测试基建时，应主动手动触发一次目标 workflow 验证，而非等下一个偶然触及该路径的 PR。
  3. **同族作业的服务声明应保持一致或显式注释差异**——同一 reusable workflow 内 unit/integration/performance 三作业若对 DB 依赖一致，其 `services` 块应同构；本次以注释说明「unit 由 fixture 动态建库、无需 init 步骤」的正交差异，避免后人误删。
- **同类问题影响**：所有经 `tests/conftest.py` 会话夹具运行的后端测试作业（本次 unit 已补齐；integration/performance 早已具备 service）；`cognizes` 等其它 app 若引入同形 autouse 建库夹具，须同步核验其 `backend-unit` 服务块。
- **验证**：本地以可达 pgvector（pg16/vector 0.8.x）复现 CI——原报错的 `test_permissions.py`/`test_scheduler_api.py` **27 passed**、本 PR 新增 `test_skills_injector.py` **34 passed**；fixture 仅触碰派生的 `*_test` 库，生产 `negentropy` 库只读零改动（66 表完好，恪守 I-111 安全不变量）；`pyyaml` 解析校验三作业 `services.postgres` 均为 `pgvector/pgvector:pg16` + `5432:5432`。

---

<a id="I-225"></a>

## I-225：approve 后 CC 循环调用 ExitPlanMode 空耗 turns（2026-06-07）

- **表因**：I-127 修复后强 sonnet 实审通过（探针 `6a43ed9e` seq12 评分 92 实审），但 CC 随后**循环调用 ExitPlanMode 3×**（seq14/23/30），每次 tool_result `is_error=true`，CC 误判失败而重试，空耗 turns（虽最终仍 break 出去写了 6 个文件）。
- **根因**：headless ExitPlanMode 恒被 CLI 标 `is_error`（I-126 已证 allow 不能消除）；而 prompt/approve-reason 此前指示「批准后调用 ExitPlanMode 进入实施」，CC 见 is_error 即循环重试。但 **PLAN→IMPLEMENT 推进纯由引擎 `_advance_phase_or_terminate` 在下一次评估驱动、根本不依赖 CC 退出 Plan 模式**——ExitPlanMode 在此语境下是无意义的交互残留。
- **处理方式**：approve-reason、`_EXIT_APPROVED_REASON`、PLAN prompt 三处统一改为「批准后**直接结束本轮回复**，不要调用 ExitPlanMode 或任何工具，引擎将自动推进实施阶段」。消除循环与 is_error 噪声。
- **后续防范**：无头自治闭环中，凡「依赖人机交互确认才推进」的工具（ExitPlanMode）若其状态推进实为引擎驱动，应明确指示 Agent 跳过该工具、结束本轮，而非让其与 CLI 的 is_error 反复缠斗。
- **同类问题影响**：所有 PLAN 相位经钩子审阅的 routine。
- **验证**：单测 `test_run_approve_tells_end_turn` + `test_exit_plan_approved_reason_content`（结束本轮、不调工具、引擎推进）；hook 单测 10 例全绿。实机复验见复刻长跑。

---

<a id="I-226"></a>

## I-226：context-layer v3 重制四坑：录制器 slug 推导 / pipeline 相对路径 / pre-TTS 门自锁 / 主题门钝配对

- **表因**：archify 全量录制时 `blueprint--*` 前缀六图全部失败（"sidecar 文件名须等于 slug：blueprint--architecture.json vs slug='architecture'"）；`pipeline.py --project episodes/context-layer-video` 报"缺少分集配置"却指向仓库根；改稿后 `pipeline.py tts` 被"manifest 与 narration.json 不一致——改稿后未重跑 tts" FAIL 挡死（要跑 tts 才能消的门被 tts 前置检查拦截，循环死锁）；`qa_frames.py --check-theme` 对 paperInk/terminalBg 报对比度 FAIL。
- **根因**：① 录制器按源图文件名 `--` 末段推导 slug，`context-layer-blueprint--architecture.html` 被截成 `architecture`，与集侧 `blueprint--architecture` 命名错位——`[archify.html_overrides]` 的键才是 slug 唯一事实源，去掉 overrides 走 pattern 即触发；② `pipeline.py --project` 把相对路径按 git 仓库根解析而非 CWD/workspace（record_archify_all 则按哨兵向上搜，两者口径不同）；③ pre-TTS 前置门含 manifest 新鲜度检查，而该检查在 tts 入口先行执行，形成"需要 tts 产物才能过 tts 前置门"的自锁；④ 主题门把 theme.ts 全部 hex 对 theme.bg 一律配对，纸面墨（落纸面）/终端底（终端内表面）这类表面绑定色被误配页面底色。
- **处理方式**：① toml 恢复 13→12 图 html_overrides 全显式钉 slug（值为本集 html/ 桥接副本文件名）；② --project 一律传绝对路径；③ 绕编排器直调分集薄包装 `cd $P && uv run --no-project --with edge-tts --with mutagen scripts/tts.py`（缺省即 edge，天然无 pre-TTS 门，README Quickstart 正路）；④ 记 WARN 不阻塞（五项体检才是草渲交付线），登记 RSI 候选建议主题门加表面色豁免清单。
- **后续防范**：archify 集 slug 含 `--` 复合前缀时永远显式写 html_overrides（pattern 兜底只对单词 slug 安全）；skill 编排入口的路径参数全用绝对路径；改稿重配走分集薄包装而非编排入口；语义表面色（paper*/terminal*）不参与 vs-bg 对比度断言。
- **同类问题影响**：所有 archify 3.0 桥接录制集（agent-skills 先例已用 overrides 钉 slug 但未记录根因）、所有 edge 草声集的改稿重配流程、所有含纸面/终端双表面色板的集的主题门读数。

---

<a id="I-227"></a>

## I-227：context-layer 剧场类比整集返工：规约换挡后未回检存量 + 喻体命名渗入蓝图

- **表因**：Context Layer 第 2 集以「民航维修 MRO 剧场」（机库/工卡/影子板/会签/航材/老师傅）贯穿全片制作两轮后，用户裁决喻体与技术关联差、观众记住的是机库而不是组件，「还不如不类比」，整集逐字稿/分镜/场景/组件全部返工为零类比直讲；同期发现 013 蓝图正文亦有 23 个自造比喻词族约 300 处（复利轴、接缝、铸形、死要有葬礼、权限天花板等）渗入文档与 13 张配图。
- **根因**：① 剧场定稿于 2026-09-28，vibe-video「严禁局部类比升格为贯穿全片剧场、零类比直讲合法」条款 2026-09-30 才落（RSI-032），**规约换挡后没有对已开工集做回检**；② 蓝图层的自造比喻命名（复利/天花板/葬礼）先于该条款存在，写视频时把蓝图修辞又放大成剧场——喻体命名从 SSOT 层一路传染到产物层；③ planning 门当时未校验「成本档位首行+钩子候选矩阵」，让剧场条目无阻入案。
- **处理方式**：蓝图按命名表（沉淀轴 Consolidation/会话权限上界/退役路径必备等）8 路改写 286 处直述 + 13 张配图标签同步重渲（candidate 反提取入库）；011/lab 共用术语同步；视频侧逐字稿 v6 重写（293 句零喻体 grep 0）、分镜 v4 重切（116 cue）、九幕场景与 8 个组件重写、登记面改题；④ 双重校验（含零类比门）与 ⑤ 成文优化重跑清零。
- **后续防范**：规约条款变更时对「条款生效前开工」的在制集跑一次合规回检；类比/喻体词族在 SSOT（蓝图）层就应直述化，视频层只做翻译不做再创作；机械可检的喻体词表 grep 已入 ④B 零类比门。
- **同类问题影响**：所有在 RSI-032 修订前建的集（jev 的剧场角色 SSOT、本集同批）与所有引用蓝图比喻命名的下游文档/图源；后续集的 planning 需带成本档位与钩子矩阵（本轮已补）。

---

<a id="I-228"></a>

## I-228：Memory Facts History 模态：缺 Esc 键关闭与 ARIA 语义

- **现象**：`/memory/facts` 点击「History」打开版本链模态后，按 Esc 键不关闭；模态根容器没有 `role="dialog"` 与 `aria-modal="true"`，无法被屏幕阅读器识别为模态层。
- **根因**：`apps/negentropy-ui/app/memory/facts/page.tsx:215-284` 仅在 backdrop 与 Close 按钮上挂了 `onClick`，未实现 Escape 键监听，也未设置 ARIA 角色与 focus trap。点击外层 backdrop 关闭走 `handleCloseHistory`（line 218），点击 modal body `stopPropagation`（line 222），但键盘 Esc 没有路径触发 close。
- **处理方式**：在 modal 容器加 `role="dialog" aria-modal="true" aria-labelledby="..."`；通过 `useEffect` 在打开时绑定 `document.addEventListener("keydown")` 监听 Escape，卸载/关闭时解绑。focus trap 不在本轮范围内（cost/benefit 不匹配，未来若有强需求再做）。
- **后续防范**：项目内所有自定义 modal 一律走「ARIA dialog + Esc 关闭」最小可访问模式；新增 modal 时审查清单中加这两条。可在 `components/ui/` 下沉淀 `Modal` 通用组件供后续复用。
- **同类问题影响**：复检 Memory / Knowledge / Interface 三个领域内其他自定义 modal（Audit 备注、Knowledge 实体编辑等），如无 Esc 监听同样补齐。

---

<a id="I-229"></a>

## I-229：Memory 浏览器实机验证 dev cookie 工具与 seed 数据备查

- **Dev Cookie 工具**：
  - `apps/negentropy-ui/tests/e2e/utils/dev-cookie.ts`：HMAC-SHA256 base64url 签名核心，与后端 `apps/negentropy/src/negentropy/auth/tokens.py` 算法严格对齐（包括 canonical JSON 排序）
  - `apps/negentropy-ui/scripts/sign-dev-cookie.mjs`：CLI 双模式（stdout token 与 storageState 文件），用于 MCP 浏览器实机回归
  - 单测 `tests/unit/e2e/dev-cookie.test.ts` 11 例全绿；后端 Python `decode_token` 跨进程解码 JS 端 token 通过
- **Secret 配置**：本轮新生成 `NE_AUTH_TOKEN_SECRET=<redacted>`（值仅存于本地 gitignored 的 `apps/negentropy/.env.local` 与 `apps/negentropy-ui/.env.local`，严禁写入任何已提交文档）。
- **Demo seed 数据**（来自先前轮次，本轮直接复用）：
  - user_id：`google:dev-admin`
  - 4 条 memory（episodic/semantic/preference 混合，metadata.source="browser_e2e_test"）
  - 4 条 fact（key=api_design/role/editor/preferred_language）
  - 5+ 条 audit history
  - 0 条 conflict（巩固管线 disabled + Unified Scheduler 任务未启用，本轮无法触发 fact 冲突）
- **本轮浏览器验证局限**：
  - Conflicts 页：仅验证 empty state + filter 控件；resolve 操作回归交给 mock E2E 覆盖
  - Automation 页：在 Unified Scheduler 环境下验证了 degraded readonly 模式；admin API config save / job action 流程实机未触发，交给 mock E2E
- **后续清理建议**：开发结束后 `localStorage.removeItem("negentropy:activity-log")` 清理 Activity 测试 entries；如需重置 dev seed，可手动清除上述 ID 对应的 Memory/Fact/Audit 行（**严禁** TRUNCATE）

---

<a id="I-230"></a>

## I-230：issue.md 双层结构整改与 ID 命名空间迁移（ISSUE-NNN → I-NNN）

- **表因**：AGENTS.md（术 · Issue 条）要求 issue.md 以「头部索引表 + 主体详情」双层维护（五列索引、`<a id>` 锚点、ID 唯一递增按 ID 升序）。全量审计 227 个条目块发现：无索引表与锚点；7 个 ID 撞号共 15 块（020/058/059/066/118/119×3/128）；两条以日期当标题的无 ID 条目；多处乱序（049 在 051 后、103 在 104 后、8 处撞号块插错位）；一处明文 secret。
- **根因**：早期条目按时间追加、无结构规约；跨分支并行登记时编号各自分配致撞号——212/213/216 已有自觉「撞号顺延」注记，其余 7 组未处理；两条随笔式条目漏配 ID 后被后续条目越过。
- **处理方式**：①脚本化重构为双层结构：五列索引表、每块前置 `<a id="I-NNN"></a>` 锚点、标题规范化为 `## I-NNN：<原标题>`、全文按 ID 升序重排；②撞号重编（首现保留原号，后现按原文件位置顺延）：066₂→I-220、020₂→I-221、119₂→I-222、118₂→I-223、119₃→I-224、128₂→I-225、058₂→I-226、059₂→I-227，无 ID 两条→I-228/I-229，四个指向后现条目的仓内互引（I-088/I-129/I-217 块内散文引、mermaid README 索引行）同步改指新号；③ID 前缀全仓迁移 ISSUE-NNN→I-NNN（约 281 个 tracked 文件，含媒体/取证面文本同步）；④archify 三图（context-layer--failure-map / context-layer-blueprint--layer-mechanism-map / context-layer-blueprint--mcp-threat-model）candidate 改字后 finalize 四门重过 + 双主题 PNG 重采；⑤原 L1045 明文 `NE_AUTH_TOKEN_SECRET` 脱敏为占位（值仅存本地 `.env.local`）；⑥文件内小写 slug 锚点链接约 40 处统一改规范锚点 `#I-NNN`。
- **后续防范**：新条目一律追加末尾并同步登记索引行；编号分配前先取当前最大号（勿凭记忆跳号），跨分支合并时核对撞号并按本条先例顺延重编；禁止无 ID 随笔块；secret 一律不得写入任何已提交文档。
- **同类问题影响**：历史 commit message 与外部讨论中的 `ISSUE-NNN` 引用按同号映射读作 `I-NNN`（映射声明见文件头引言）。
- **待收敛（媒体面，勿视为已完成）**：分集脚本文本层（narration `>` 备注行、storyboard 表格、planning/glossary）已同步改字——narration.json（TTS 消费面）零命中、**音频零漂移、无需重配**；屏上字（场景 tsx 角标）与已录制章节素材 / 成片中的旧 `ISSUE-` 字样，随下一轮渲染与生产 pass 吸收；archify 三图本轮已重渲收口。另承接 I-232 移交的 context-layer-video 媒体面旧词：storyboard 2-D 行「分级摘要梯 / 摘要梯逐级生成」、`archify.manifest.ts` 章标签「入窗」「五挂点」、屏上字 P0「明文入窗 / 越权入窗」、P4 与 `TokenBudget` 的「用时入窗」，随该集下一轮改稿与渲染吸收。

---

<a id="I-231"></a>

## I-231：Perceives Security Audit 复发（2026-10-17 advisory 增补 58 条）：docling 家族真升级 + 最小修复线收敛 + 一条无 fix 豁免

- **表因**：CI `Security Audit` 红灯（run 39018704951）——pip-audit advisory DB 增补致「Found 58 known vulnerabilities … in 13 packages」exit 1。
- **根因**：上游 advisory DB 周期性增补（I-092 / I-141 / I-160 同族第四次复发）。其中 docling 2.98 家族 19 条属「处理不可信 PDF」可达面、必须真升级；而升级链上 docling 2.140 对 docling-core 的依赖约束欠紧（解析器接受 2.79、运行时却要求 `FileSizeLimitExceededError` 导入），首轮升级后 import 即断——纯锁版本不动运行时导入面的验证抓不住这类断裂。
- **处理方式**：①13 包全部真升级：docling/docling-slim 2.98→2.140、docling-core 2.79→2.101.1（运行时硬需求补钉）、docling-ibm-models 4.0.3、docling-parse 7.22.3、mcp 1.28.1→1.30.0（锁 1.x 最小修复线、不跨 2.x 大版本，2.x 留待 fastmcp 生态验证）、litellm 1.85→1.96.2、pyjwt 2.15.1、pypdf 6.21.0、urllib3 2.8.0、anyio 4.14.2、fsspec 2026.6.0、multidict 6.9.1、soupsieve 2.9.0、virtualenv 21.14.5；②transformers PYSEC-2026-4174（CVE-2026-80047：`load_custom_generate` 在 trust_remote_code 确认前把远程代码落盘，Last affected 5.8.1、无已发布 fix）按既有三条 transformers 豁免同威胁模型登记 `--ignore-vuln`（仅加载第一方模型 artifact、从不调用该 API，向量不可达）；③pyproject 地板与 `[tool.uv] override-dependencies` 同步抬升（docling>=2.132.0 / pypdf>=6.19.0 / litellm>=1.96.2 / urllib3>=2.8.0 / pyjwt>=2.15.0 / mcp>=1.30.0 / docling-core>=2.101.1）。
- **验证**：CI 同款 pip-audit（28 条 ignore）本地 exit 0；bandit exit 0；perceives 全量单测 2132 passed / 16 skipped（唯一残余 fail 为本机 `~/.negentropy/perceives.config.yaml` 开发档案穿透 `test_build_with_defaults_only` 的隔离 patch 错层——挪走该文件 100/100 过、CI 无此文件恒绿，与升级无关）；torch 2.10.0 / torchvision 0.25.0 / transformers 4.57.6 / pillow 12.3.0 邻接钉零牵动。
- **后续防范**：升级传递依赖家族（docling* / mcp* 一类「主包 + 兄弟包」结构）时，必须连带冒烟兄弟包的**运行时导入面**（`python -c "import …"`）而非只看解析成功——上游约束欠紧只能靠执行期暴露；大版本（mcp 2.x）即便解析器放行也先锁最小修复线，等生态验证。
- **同类问题影响**：主后端 `apps/negentropy/uv.lock` 的 litellm / mcp 若有独立钉版，其 Dependabot 告警另行核销（本条仅覆盖 perceives 面）；本机用户配置穿透测试隔离的问题属 test_config 既有缺陷，已在此留痕，修法（patch 目标改指 `_config_yaml` 重绑层）另行处理。

---

<a id="I-232"></a>

## I-232：013 蓝图用词整改收尾：「锚」字行话与挂点/负发现等自造词，连图与兄弟文档统一落改

- **表因**：评审指出 013 §2.2 的「一手锚」生硬刻意；全篇扫描发现同类问题成片：「锚」被当出处名词用（71 行，含「证据锚」列名、「转锚」「正锚」），另有「负发现」「挂点」「进窗/入窗」「实调用」「裸信号」「同判」等自造缩略与口癖，以及 §2.2 漏列论文定义 2（交互）、符号无白话释义。
- **根因**：I-227 的去比喻整改只清了喻体词表，未清名词化行话与自造缩略；且术语在正文、表头、图源（`docs/diagrams/*.json` 与 `.mmd`）、兄弟文档（011 / mapping / knowledge-map）多面复制，单面改会让正文与配图分叉。
- **处理方式**：①正文三轮：§2.2 按论文原文补全定义 1–4 并用 Gemini CLI 例表落地；「锚」按语义分类改写（出处/对应/依据/转引/正面实证，保留「锚定」系技术术语与「分布锚点」）；三路只读 Subagent 扫描后逐条核上下文与耦合再落改。②逐词裁决：挂点→接入点、负发现→未接入项＋正面实证、进窗/入窗→进入窗口、实调用→实际调用、分域→分库、窄化→覆盖不全、设计位/落档/撞名不同义/边界如实/盘上/一角/机制载荷等直述化；稳定名（现算、错数、双计、入账、对位、品类卖方、受覆盖题、回路缺件、落位、验收位）保留并在首现补释义。③配图 8 张（assembly-economics / ingest-pipeline / injection-points / read-pipeline / failure-map / architecture / layer-mechanism-map / first-class-object）按 candidate JSON → finalize 四门 → 双主题 PNG → `.mmd` 同步重出。④011 / mapping-negentropy / knowledge-map 的「一角」「机制载荷」同步。⑤三个自造词：信封→条目元数据（依据 ingest-pipeline 图卡的作者定义句）、摘要梯→分级摘要、自供链→自动供给回路（M7，§3.3），2026-10-22 经作者确认定稿。
- **后续防范**：改任何术语前先 grep 图源（`docs/diagrams/context-layer*/`、`docs/assets/mermaid/cognitive-context/`）与 011 / 014 / mapping 的出现数，已成稳定名或入图源的词不单面改；子串假阳性须用断言排除（「真实调用」含「实调用」、「进入窗口」含「入窗」、「磁盘上」含「盘上」）；lima 类新工作区重渲配图前先挪走旧 `*.browser-check.json`（回执记着旧工作区绝对路径，否则 `viewer/evidence-path-conflict`）。
- **同类问题影响**：①horizon 六张旧图（2.17 产物、无 candidate，含「对位」「双计」「边界如实」）与其它体系图的同词异义不在本轮范围；②`apps/negentropy-influence/episodes/context-layer-video/` 的分集脚本与屏上字仍含旧词（入窗、挂点、摘要梯等），逐项清单移交 [I-230](#I-230) 媒体面待收敛段；③`docs/assets/mermaid/README.md` 与 `doc-media-assets.md` 仍写「`.mmd` 是唯一可编辑源」，与 3.0 candidate 为 SSOT 的现状不符，移交 [I-233](#I-233)。

---

<a id="I-233"></a>

## I-233：archify 文档仍称「`.mmd` 是唯一可编辑源」，与 3.0 candidate JSON 为 SSOT 的现状不符

- **表因**：`docs/assets/mermaid/README.md` 标题「archify 图的唯一可编辑源」、`docs/.agents/doc-media-assets.md` 流程第 1 步「改 `.mmd`——唯一可编辑源」，以及 `docs/i18n/zh-CN/README.md` 两处同类表述，与 archify 3.0 起「`docs/diagrams/<slug>/<slug>.json` candidate 为图源 SSOT、`.mmd` 为投影」的实际管线相反；I-232 重渲 8 图即按 candidate→finalize→`.mmd` 同步的方向执行。
- **根因**：3.0 管线切换（candidate JSON 入 `docs/diagrams/`）后，说明文档未随 SSOT 方向反转同步。
- **处理方式**：待整改——按现行管线改写上述四处表述，并核对 doc-media-assets 流程步骤顺序（candidate 编辑 → finalize 四门 → 双主题 PNG → `.mmd` 投影同步）；改写前先确认 2.17 遗留图（无 candidate）的例外口径。
- **后续防范**：管线 SSOT 方向变更时，同批 grep「唯一可编辑源」「SSOT」等声明面。
- **同类问题影响**：由 I-232 移交；仅影响文档说明，不影响已入库图产物。

<a id="I-234"></a>
## I-234：视频文案与前置文档「拆/失效」词族整改

**问题描述**：14 集视频的口播、屏上字与前置文档（分集 planning/storyboard/README/research + 上游精读 170–176/200/220/230/011/013/014/140–144/mapping）里，单字「拆」混用作分析、切分、消融三种语义（「这一期就拆上下文这一层」「再拆一次」「拆过源码的作者」），「失效」被当可数名词（「三种失效」「失效卡」「失效形态」「失效登记簿」），口播读出生硬。

**表因根因**：I-217 把「坏法」机械替换成「失效形态」族——动词义词塞进名词位，产生二次生硬；agents.md plain-language V8 正例本身推荐「失效形态」放大了扩散（规约修订走 RSI 回流）。单字「拆」是同类病灶：动词位口语词承担了三种语义。

**处理方式**（2026-10-22，语义位分档替换）：
- 「拆」五档：分析位→拆解；切分位→拆成/拆分/分成；消融位按对象选动词（闸/门/校验/检查/锁→关掉，规则/提醒/字段/保险→去掉，层/组件/模块→移除/去掉），序数「第一拆」→「第一项」；字面/成熟隐喻保留（拆封、门牌房隐喻内「拆房/拒拆/默认不拆」）；误用成语改写（拆台→较真、强拆→强制删除）。
- 「失效」三档：名词位→问题族（三种问题/问题卡/问题类型/问题登记簿）；与「提问」撞义句（context-layer 贯穿请求）→错误/出错方式；动词位（缓存失效、权限收回即失效、双门失效）保留。
- 落改：448 处文本面（12 集 narration 四面同步：narration.md/narration.json/chapters.json/cues [say]；tsx 只改字符串字面量；标准复合词 拆解/拆成/拆开/拆除/拆散/拆出 与 C4/C5/C6 冻结面共 442 处保留）。改名概念全仓追引用同步（问题登记簿：013/011/planning/tsx/readme/knowledge-map）。
- 验证：门禁基线对比零新增 FAIL（逐集 check --check-scenes、verify_skeleton 43 处存量漂移不变、check_series FAIL 0 WARN 3 不变）；残留扫描 394→0 未裁决；horizon 存量 md/json 错位（161/156 句）按改前快照豁免、镜像句全同步；双轮对抗核验 + 跨块一致化 + 成文复审。
- 交付状态三处同步：11 集分集 README、series.json statusNote、series.md 状态列标「旁白/屏上字已改（I-234）、成片待重制」（剧本 v3 待审集标「I-234 用词整改」）。

**待重录资产登记**（文本层已改，下列仍带旧词；重录/重渲时按提议改字，story 档 TTS 按块失效需重配）：


- `apps/negentropy-influence/episodes/claude-code-concurrency-video/video/public/archify/ablation-panel.json` — 拆×2 失效×0；提议：拆兜错·线程死→去兜错·线程死
- `apps/negentropy-influence/episodes/claude-code-concurrency-video/video/public/archify/html/ablation-panel.html` — 拆×73 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `apps/negentropy-influence/episodes/claude-code-concurrency-video/video/public/archify/html/spec-two-promises.html` — 拆×14 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `apps/negentropy-influence/episodes/claude-code-concurrency-video/video/public/archify/html/two-waiting-deaths.html` — 拆×1 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `apps/negentropy-influence/episodes/claude-code-concurrency-video/video/public/archify/views/ablation-panel.json` — 拆×6 失效×0；提议：一次只拆一个→一次只关一个；红=拆掉之后→红=关掉之后
- `apps/negentropy-influence/episodes/claude-code-concurrency-video/video/public/archify/views/spec-two-promises.json` — 拆×1 失效×0；提议：（判定保留，见 keeps.json）
- `apps/negentropy-influence/episodes/claude-code-concurrency-video/video/src/archify.manifest.ts` — 拆×2 失效×0；提议：拆兜错·线程死→去兜错·线程死
- `apps/negentropy-influence/episodes/claude-code-explained-video/video/public/archify/fence-to-intercom.json` — 拆×1 失效×0；提议：（判定保留，见 keeps.json）
- `apps/negentropy-influence/episodes/claude-code-explained-video/video/public/archify/views/fence-to-intercom.json` — 拆×3 失效×0；提议：（判定保留，见 keeps.json）
- `apps/negentropy-influence/episodes/claude-code-explained-video/video/public/archify/views/five-layer-dependency.json` — 拆×1 失效×0；提议：随时可拆的装置→随时可移除的装置
- `apps/negentropy-influence/episodes/claude-code-explained-video/video/src/archify.manifest.ts` — 拆×1 失效×0；提议：（判定保留，见 keeps.json）
- `apps/negentropy-influence/episodes/claude-code-memory-video/video/public/archify/views/memory-panorama.json` — 拆×1 失效×0；提议：配对不拆→配对不拆分
- `apps/negentropy-influence/episodes/claude-code-memory-video/video/public/archify/views/pair-guard.json` — 拆×1 失效×0；提议：（判定保留，见 keeps.json）
- `apps/negentropy-influence/episodes/claude-code-multiagent-video/video/public/archify/claim-guards-break.json` — 拆×2 失效×0；提议：拆守卫三→关掉守卫三
- `apps/negentropy-influence/episodes/claude-code-multiagent-video/video/public/archify/duty-clock-loop.json` — 拆×1 失效×0；提议：拆超时→去掉超时
- `apps/negentropy-influence/episodes/claude-code-multiagent-video/video/public/archify/html/claim-guards-break.html` — 拆×30 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `apps/negentropy-influence/episodes/claude-code-multiagent-video/video/public/archify/html/duty-clock-loop.html` — 拆×9 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `apps/negentropy-influence/episodes/claude-code-multiagent-video/video/public/archify/html/five-layer-dependency.html` — 拆×5 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `apps/negentropy-influence/episodes/claude-code-multiagent-video/video/public/archify/html/mailslot-consume.html` — 拆×12 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `apps/negentropy-influence/episodes/claude-code-multiagent-video/video/public/archify/html/receipt-ledger.html` — 拆×4 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `apps/negentropy-influence/episodes/claude-code-multiagent-video/video/public/archify/html/room-teardown.html` — 拆×71 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `apps/negentropy-influence/episodes/claude-code-multiagent-video/video/public/archify/mailslot-consume.json` — 拆×1 失效×0；提议：拆消费语义→去掉消费语义
- `apps/negentropy-influence/episodes/claude-code-multiagent-video/video/public/archify/receipt-ledger.json` — 拆×1 失效×0；提议：拆核验→关掉核验
- `apps/negentropy-influence/episodes/claude-code-multiagent-video/video/public/archify/room-teardown.json` — 拆×2 失效×0；提议：（判定保留，见 keeps.json）
- `apps/negentropy-influence/episodes/claude-code-multiagent-video/video/public/archify/views/claim-guards-break.json` — 拆×2 失效×0；提议：拆守卫三→关掉守卫三
- `apps/negentropy-influence/episodes/claude-code-multiagent-video/video/public/archify/views/duty-clock-loop.json` — 拆×1 失效×0；提议：拆超时→去掉超时
- `apps/negentropy-influence/episodes/claude-code-multiagent-video/video/public/archify/views/mailslot-consume.json` — 拆×1 失效×0；提议：拆消费语义→去掉消费语义
- `apps/negentropy-influence/episodes/claude-code-multiagent-video/video/public/archify/views/receipt-ledger.json` — 拆×1 失效×0；提议：拆核验→关掉核验
- `apps/negentropy-influence/episodes/claude-code-multiagent-video/video/public/archify/views/room-teardown.json` — 拆×8 失效×0；提议：（判定保留，见 keeps.json）
- `apps/negentropy-influence/episodes/claude-code-multiagent-video/video/src/archify.manifest.ts` — 拆×7 失效×0；提议：拆守卫三→关掉守卫三
- `apps/negentropy-influence/episodes/claude-code-planning-video/video/public/archify/plan-skill-layers.json` — 拆×1 失效×0；提议：（判定保留，见 keeps.json）
- `apps/negentropy-influence/episodes/claude-code-planning-video/video/public/archify/views/plan-panorama.json` — 拆×1 失效×0；提议：（判定保留，见 keeps.json）
- `apps/negentropy-influence/episodes/claude-code-planning-video/video/public/archify/views/plan-skill-layers.json` — 拆×2 失效×0；提议：（判定保留，见 keeps.json）
- `apps/negentropy-influence/episodes/claude-code-planning-video/video/src/archify.manifest.ts` — 拆×1 失效×0；提议：（判定保留，见 keeps.json）
- `apps/negentropy-influence/episodes/context-layer-video/video/public/archify/views/blueprint--architecture.json` — 拆×0 失效×1；提议：防住失效→防住错误
- `apps/negentropy-influence/episodes/context-layer-video/video/public/archify/views/blueprint--first-class-object.json` — 拆×0 失效×1；提议：四类失效→四类错误
- `apps/negentropy-influence/episodes/context-layer-video/video/public/archify/views/failure-map.json` — 拆×0 失效×2；提议：失效登记簿→问题登记簿；防住哪些失效→防住哪些错误
- `apps/negentropy-influence/episodes/dream-rsi-video/video/public/archify/evidence-162x-caliber.json` — 拆×1 失效×0；提议：（判定保留，见 keeps.json）
- `apps/negentropy-influence/episodes/dream-rsi-video/video/public/archify/teardown-d1-guard.json` — 拆×1 失效×0；提议：拆掉：矮子拔将军→去掉：矮子拔将军
- `apps/negentropy-influence/episodes/dream-rsi-video/video/public/archify/views/evidence-162x-caliber.json` — 拆×1 失效×0；提议：（判定保留，见 keeps.json）
- `apps/negentropy-influence/episodes/dream-rsi-video/video/public/archify/views/teardown-d1-guard.json` — 拆×1 失效×0；提议：拆掉：矮子拔将军→去掉：矮子拔将军
- `apps/negentropy-influence/episodes/dream-rsi-video/video/src/archify.manifest.ts` — 拆×2 失效×0；提议：（判定保留，见 keeps.json）
- `apps/negentropy-influence/episodes/horizon-context-video/video/public/archify/ghost-edge-pollution.json` — 拆×1 失效×0；提议：拆掉解析闸→关掉解析闸
- `apps/negentropy-influence/episodes/horizon-context-video/video/public/archify/hidden-vs-blocked.json` — 拆×1 失效×0；提议：拆除即泄露→关掉即泄露
- `apps/negentropy-influence/episodes/horizon-context-video/video/public/archify/mechanism-experiment-matrix.json` — 拆×1 失效×0；提议：十次拆坏预告→十次破坏预告
- `apps/negentropy-influence/episodes/horizon-context-video/video/public/archify/perimeter-loss.json` — 拆×0 失效×1；提议：（判定保留，见 keeps.json）
- `apps/negentropy-influence/episodes/horizon-context-video/video/public/archify/views/agent-identity.json` — 拆×0 失效×1；提议：（判定保留，见 keeps.json）
- `apps/negentropy-influence/episodes/horizon-context-video/video/public/archify/views/fan-trap.json` — 拆×1 失效×0；提议：拆掉「先聚后联」→去掉「先聚后联」
- `apps/negentropy-influence/episodes/horizon-context-video/video/public/archify/views/ghost-edge-pollution.json` — 拆×2 失效×0；提议：拆掉解析闸→关掉解析闸
- `apps/negentropy-influence/episodes/horizon-context-video/video/public/archify/views/hidden-vs-blocked.json` — 拆×2 失效×0；提议：拆除即泄露→关掉即泄露
- `apps/negentropy-influence/episodes/horizon-context-video/video/public/archify/views/mechanism-experiment-matrix.json` — 拆×1 失效×0；提议：十次拆坏预告→十次破坏预告
- `apps/negentropy-influence/episodes/horizon-context-video/video/public/archify/views/perimeter-loss.json` — 拆×0 失效×2；提议：（判定保留，见 keeps.json）
- `apps/negentropy-influence/episodes/horizon-context-video/video/public/archify/views/zero-window-sequence.json` — 拆×0 失效×1；提议：（判定保留，见 keeps.json）
- `apps/negentropy-influence/episodes/horizon-context-video/video/src/archify.manifest.ts` — 拆×3 失效×1；提议：拆掉解析闸→关掉解析闸
- `apps/negentropy-influence/episodes/openviking-video/video/public/archify/intent-typed-queries.json` — 拆×1 失效×0；提议：拆单→拆分
- `apps/negentropy-influence/episodes/openviking-video/video/public/archify/views/intent-typed-queries.json` — 拆×2 失效×0；提议：拆单→拆分
- `apps/negentropy-influence/episodes/openviking-video/video/src/archify.manifest.ts` — 拆×1 失效×0；提议：拆单→拆分
- `apps/negentropy-influence/episodes/skills-supply-chain-video/video/public/archify/views/ious-route.json` — 拆×0 失效×1；提议：（判定保留，见 keeps.json）
- `docs/assets/architecture/agent-harness/claude-code--ablation-panel.html` — 拆×67 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-harness/claude-code--apprentice-watch.html` — 拆×1 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-harness/claude-code--claim-guards-break.html` — 拆×28 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-harness/claude-code--clock-four-layers.html` — 拆×1 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-harness/claude-code--consolidation-txn.html` — 拆×5 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-harness/claude-code--duty-clock-loop.html` — 拆×8 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-harness/claude-code--fence-to-intercom.html` — 拆×12 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-harness/claude-code--mailslot-consume.html` — 拆×11 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-harness/claude-code--pair-guard.html` — 拆×12 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-harness/claude-code--pairing-interlock.html` — 拆×5 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-harness/claude-code--plan-prompt-sections.html` — 拆×4 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-harness/claude-code--plan-skill-layers.html` — 拆×10 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-harness/claude-code--receipt-ledger.html` — 拆×3 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-harness/claude-code--room-teardown.browser-check.json` — 拆×12 失效×0；提议：（判定保留，见 keeps.json）
- `docs/assets/architecture/agent-harness/claude-code--room-teardown.finalize-summary.json` — 拆×1 失效×0；提议：（判定保留，见 keeps.json）
- `docs/assets/architecture/agent-harness/claude-code--room-teardown.finalize.json` — 拆×13 失效×0；提议：（判定保留，见 keeps.json）
- `docs/assets/architecture/agent-harness/claude-code--room-teardown.html` — 拆×63 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-harness/claude-code--spec-two-promises.html` — 拆×13 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-harness/claude-code--two-waiting-deaths.html` — 拆×1 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-harness/claude-code--unseen-guard.html` — 拆×9 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-harness/claude-code--worktree-teardown.finalize-summary.json` — 拆×1 失效×0；提议：（判定保留，见 keeps.json）
- `docs/assets/architecture/agent-harness/claude-code--worktree-teardown.finalize.json` — 拆×1 失效×0；提议：（判定保留，见 keeps.json）
- `docs/assets/architecture/agent-harness/claude-code--worktree-teardown.html` — 拆×54 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-harness/claude-code-memory--memory-panorama.html` — 拆×6 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-harness/claude-code-tooling--execution-panorama.html` — 拆×24 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-infra/agent-skills--experiment-scan-order.html` — 拆×13 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-infra/agent-skills--shadow-warning.html` — 拆×0 失效×5；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-infra/agent-skills--teardown-identity-budget.html` — 拆×28 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-infra/agent-skills--teardown-parse-escape.html` — 拆×18 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-infra/agent-skills-std-lifecycle.html` — 拆×1 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-infra/jev--three-city-architectures.html` — 拆×4 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-infra/jev--two-deliveries.html` — 拆×1 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-infra/supply-chain--ious-route.html` — 拆×0 失效×5；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/agent-infra/supply-chain--version-gates.html` — 拆×0 失效×3；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/context-layer--failure-map.html` — 拆×0 失效×14；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/context-layer--lifecycle.html` — 拆×0 失效×2；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/context-layer-blueprint--architecture.html` — 拆×0 失效×12；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/context-layer-blueprint--first-class-object.html` — 拆×0 失效×5；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/context-layer-blueprint--layer-mechanism-map.html` — 拆×3 失效×8；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/context-layer-blueprint--object-lifecycle.html` — 拆×1 失效×1；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--agent-identity.html` — 拆×0 失效×1；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--calc-discipline-matrix.html` — 拆×5 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--declaration-execution.html` — 拆×0 失效×3；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--dedup-safety.html` — 拆×1 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--dictionary-drift.html` — 拆×0 失效×5；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--dual-challenge-fork.html` — 拆×1 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--dual-path-disambiguation.html` — 拆×6 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--fan-trap.html` — 拆×6 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--five-laws.html` — 拆×0 失效×1；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--forced-query-intercept.html` — 拆×3 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--ghost-edge-pollution.html` — 拆×7 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--governance-demolition.html` — 拆×24 失效×33；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--hidden-vs-blocked.html` — 拆×17 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--injection-threat.html` — 拆×1 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--mechanism-experiment-matrix.html` — 拆×24 失效×5；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--perimeter-loss.html` — 拆×0 失效×10；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--seal-off-caliber.html` — 拆×0 失效×4；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--tag-gate-linkage.html` — 拆×8 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--upstream-traceback.html` — 拆×4 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--venn-intersection.html` — 拆×1 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--water-pipe-ledger.html` — 拆×1 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--wrong-page-failure.html` — 拆×0 失效×19；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/horizon-context--zero-window-sequence.html` — 拆×2 失效×5；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/openviking--intent-typed-queries.html` — 拆×18 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/openviking--lab-break-matrix.html` — 拆×1 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/cognitive-context/openviking--retrieval-phase.html` — 拆×4 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/self-evolution/dream-rsi--evidence-162x-caliber.html` — 拆×1 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/self-evolution/dream-rsi--teardown-d1-guard.html` — 拆×26 失效×0；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/architecture/self-evolution/dream-rsi--teardown-d4-peek.html` — 拆×0 失效×2；提议：派生 HTML：改同名源 json 后重渲自动同步
- `docs/assets/mermaid/agent-harness/claude-code-memory--memory-panorama.mmd` — 拆×1 失效×0；提议：配对不拆→配对不拆分
- `docs/assets/mermaid/agent-harness/claude-code-tooling--execution-panorama.mmd` — 拆×1 失效×0；提议：（判定保留，见 keeps.json）
- `docs/assets/mermaid/agent-infra/agent-skills--teardown-identity-budget.mmd` — 拆×2 失效×0；提议：拆 1→第 1 项
- `docs/assets/mermaid/agent-infra/agent-skills--teardown-parse-escape.mmd` — 拆×2 失效×0；提议：拆 3→第 3 项
- `docs/assets/mermaid/agent-infra/agent-skills-shadow-warning.mmd` — 拆×0 失效×2；提议：（判定保留，见 keeps.json）
- `docs/assets/mermaid/agent-infra/supply-chain-ious-route.mmd` — 拆×0 失效×1；提议：（判定保留，见 keeps.json）
- `docs/assets/mermaid/cognitive-context/context-layer--failure-map.mmd` — 拆×0 失效×8；提议：（判定保留，见 keeps.json）
- `docs/assets/mermaid/cognitive-context/context-layer-blueprint--architecture.mmd` — 拆×0 失效×2；提议：拦截哪些失效→拦截哪些问题
- `docs/assets/mermaid/cognitive-context/context-layer-blueprint--first-class-object.mmd` — 拆×0 失效×3；提议：（判定保留，见 keeps.json）
- `docs/assets/mermaid/cognitive-context/context-layer-blueprint--layer-mechanism-map.mmd` — 拆×1 失效×1；提议：专属失效→专属问题
- `docs/assets/mermaid/cognitive-context/context-layer-design--evolution-levers.mmd` — 拆×1 失效×0；提议：（判定保留，见 keeps.json）
- `docs/assets/mermaid/cognitive-context/context-layer-design--unified-activation.mmd` — 拆×1 失效×0；提议：（判定保留，见 keeps.json）
- `docs/assets/mermaid/cognitive-context/horizon-context--amnesia-intern.mmd` — 拆×0 失效×3；提议：（判定保留，见 keeps.json）
- `docs/assets/mermaid/cognitive-context/horizon-context--declaration-execution.mmd` — 拆×0 失效×1；提议：（判定保留，见 keeps.json）
- `docs/assets/mermaid/cognitive-context/horizon-context--dual-path-disambiguation.mmd` — 拆×3 失效×0；提议：（判定保留，见 keeps.json）
- `docs/assets/mermaid/cognitive-context/horizon-context--engine-governance.mmd` — 拆×1 失效×0；提议：（判定保留，见 keeps.json）
- `docs/assets/mermaid/cognitive-context/horizon-context--evolution-timeline.mmd` — 拆×1 失效×0；提议：（判定保留，见 keeps.json）
- `docs/assets/mermaid/cognitive-context/horizon-context--fan-trap.mmd` — 拆×2 失效×0；提议：（判定保留，见 keeps.json）
- `docs/assets/mermaid/cognitive-context/horizon-context--governance-demolition.mmd` — 拆×5 失效×6；提议：（判定保留，见 keeps.json）
- `docs/assets/mermaid/cognitive-context/horizon-context--injection-threat.mmd` — 拆×2 失效×0；提议：（判定保留，见 keeps.json）
- `docs/assets/mermaid/cognitive-context/horizon-context--perimeter-loss.mmd` — 拆×0 失效×1；提议：（判定保留，见 keeps.json）
- `docs/assets/mermaid/cognitive-context/horizon-context--resolve-activation.mmd` — 拆×1 失效×0；提议：（判定保留，见 keeps.json）
- `docs/assets/mermaid/cognitive-context/horizon-context--row-column-policy.mmd` — 拆×1 失效×0；提议：（判定保留，见 keeps.json）
- `docs/assets/mermaid/cognitive-context/horizon-context--wrong-page-failure.mmd` — 拆×0 失效×5；提议：（判定保留，见 keeps.json）
- `docs/assets/mermaid/cognitive-context/openviking--intent-typed-queries.mmd` — 拆×3 失效×0；提议：LLM 拆单→LLM 分单
- `docs/assets/mermaid/cognitive-context/openviking--retrieval-phase.mmd` — 拆×1 失效×0；提议：拆 typed query→拆分 typed query
- `docs/assets/mermaid/self-evolution/dream-rsi--teardown-d1-guard.mmd` — 拆×2 失效×0；提议：拆除→去掉
- `docs/diagrams/context-layer--failure-map/context-layer--failure-map.json` — 拆×0 失效×4；提议：失效登记簿→问题登记簿；失效形态→问题类型
- `docs/diagrams/context-layer--lifecycle/context-layer--lifecycle.json` — 拆×0 失效×2；提议：第六行的失效→第六行的问题
- `docs/diagrams/context-layer-blueprint--architecture/context-layer-blueprint--architecture.json` — 拆×0 失效×4；提议：失效登记簿→问题登记簿
- `docs/diagrams/context-layer-blueprint--first-class-object/context-layer-blueprint--first-class-object.json` — 拆×0 失效×2；提议：四类失效→四类问题
- `docs/diagrams/context-layer-blueprint--layer-mechanism-map/context-layer-blueprint--layer-mechanism-map.json` — 拆×1 失效×3；提议：专属失效→专属问题
- `docs/diagrams/context-layer-blueprint--object-lifecycle/context-layer-blueprint--object-lifecycle.json` — 拆×1 失效×1；提议：（判定保留，见 keeps.json）


**成文复审轮（33 单元双视角 + 终检，91 条 findings）**：修复 1 must-fix + 18 should-fix——真漏改 4（horizon planning「拆解析门」——`拆(?!解)` 正则对「拆+解析门」误判为「拆解」前缀而漏检、context-layer planning 半改行、horizon p6-10「拆开看看」改判「试一次看看」与同集兄弟句式对齐、013:851 散文位 D8 引用）；同屏/同行半新半旧统一 6（horizon D5 面板四点统一「去掉」、concurrency P5「拆机面板→开关面板、拆机实验室→机制实验室」7 处、dream-rsi/agent-skills/memory/planning 注释随渲染字符串同步）；量词语病（011「两条独立的问题」→「两个」）；三集 README 模板句分岔（「分句结果」→「按句拆分的结果」）；knowledge-map 镜像行随 230 description 对齐；200-jev「分对/分错对象」→「问对/问错对象」与剧集口径统一。**许可替换词全表**（超出题面五词的登记项）：拆给你看→演示给你看、拆完→做完、第一拆→第一项、拆段→分段、拆两步→分两步、拆单→拆分、拆法→分法、拆出来→挪出来（时间）、拆→动（原型动了三处）、拆→回收/兑现（伏笔义）、「配对不可拆→配对不可拆分」；**教训**：①行级 decisions 若一行多命中只编辑首处会留半改行，落改断言须校验该行无残余旧词族命中；②负向先行断言 `拆(?!解)` 存在「拆+解析」盲区，扫描词表须枚举相邻字歧义；③注释引用已改字符串时注释须随改（引文型注释非独立冻结面）。66 条 note 多为复审员未见完整规则文本的词表误报（做/演示/拆分等均在 sweep 规则内），已逐条核对无需改动。

**后续防范**：口播与屏上字新句禁用单字「拆」与名词位「失效」；vibe-video skill 的归属句模板与 PIPELINE 示例仍在示范旧句式（`references/01-source-extraction.md:112`「作者拆过源码，他说…」、`check_series.py:35`、`references/PIPELINE.md:92`「失效形态」），已登 RSI backlog 待回流。

**同类问题影响**：后续新分集起草、以及任何从上游精读转写口播的场景；规约层修订经 ThreeFish-AI/agents.md V8 回流后生效。

---

<a id="I-235"></a>
## I-235：014 §3 三空间机制讲透与全篇缩写首现注解

**问题描述**：014 换代重写版（PR #1198）的 §3「viking:// 寻址与 User/Peer 归属」只有规则碎点（前缀映射/类型推导/写窄读宽/主键/~ 展开），缺机制原理叙述、具象化示例与原理图解——违反 guided-learn lecture-format §5 起草纪律 2（每个核心机制节必须含具体输入端到端走查）；同时全篇缩写词首现无注解（AGFS、VLM、MCP、DAG、BM25 等），违反 plain-language V7（自造缩写首现「全称（缩写）」）/D9 与 lecture-format §1.1 硬律 5（术语首现人话前置）。

**表因根因**：换代重写聚焦检索相翻转，§3 沿旧版 bullet 结构平移、未按三拍模板重铸；缩写注解无机器门（lint 不查语义），人审漏网。复核钉点另发现两处事实错误：文档 §3 称 peers 子树合法段含 skills、lab `context_type` 写了 peers/skills→skill 分支——钉点 `_PEER_CONTENT_SEGMENTS = {memories, resources}`（`openviking/core/namespace.py:18`）不含 skills，peers 下 skills 类型按结构回落 resource。

**处理方式**：§3 重构为「3.1 三空间地图（`visible_roots` 三根代码锚 + privacy/sessions 保留段 + 内部容器段 + 两个结构反例）→ 图 3（新 slug `openviking--namespace`，archify showcase 四门过、双主题 PNG 过 1280KiB 门）→ 点破句 → 3.2 单步沙盘（support-bot 接待 customer-alice，六步走完一条记忆落位，md5 实算）→ 3.3 细节重排」；lab 删 peers/skills 分支 + S1 重写为 9 条 URI→类型/属主/peer 实跑明细并补 4 条断言（selftest 与 B1/B3/B4/B6/B7 五路口径实测不变，§10 七锚零漂移）；全篇缩写首现注解 A 档 26 项 + B 档 10 项；连带更新 §2.1 表/§2.2 因果链/§11.1 规律 1 的 peers 表述与 NS 锚；CHANGELOG/knowledge-map/mermaid README 同步。

**后续防范**：机制章起草即按「地图→沙盘→细节」自查有无具体输入端到端走查；缩写首现注解入交稿前 grep 清单（自造缩写全称括注、专业词人话前置、通用缩写豁免）；涉上游代码语义的断言（如「X 是合法段」）须回钉点常量复核可证范围，禁以「合法」覆盖「类型推导不识别」。

**同类问题影响**：其余精读文档（011/013/170–176/220/230 等）的机制章与缩写首现未做同规扫描，如需可按同法排查；视频侧冻结资产零接触（uri-scope-tree 仍为视频 P1 专用旧视角）。

---

<a id="I-236"></a>
## I-236：精读文档批量「缩写/术语首现注解」落改与机制章走查审计

**问题描述**：I-235 收尾时登记「其余精读文档（011/013/170–176/220/230）的机制章与缩写首现未做同规扫描」。本批按同法（V7 自造缩写全称括注 / D9 内部代号一句解释 / lecture-format 硬律 5 术语首现人话前置）完成批量排查与落改。

**表因根因**：各篇精读成文于规约迭代的不同时期，缩写注解无机器门（lint 不查语义），首现裸奔随代际累积；机制章走查覆盖度从未被系统性审计过。

**处理方式**：Workflow「扫描→落改」两阶段并行（11 篇 × 2 代理）：011×65、013×124、170×19、171×13、172×34、173×22、174×46、175×62、176×15、220×84、230×43，合计 **527 处**首现注解（另扫得 986 项中豁免/已注解 459 项未动）。机器三查全过：新旧文件代码块逐行一致（零污染）、数字多重集零删除（新增数字均为注解文案自带）、表格行 pipe 数分布一致；全量括注文案人工通读一轮；013 的 MRTR「全称待核」占位经 MCP 官方仓核实为 Multi Round-Trip Requests（SEP-2322，Final，2026-02-03）改写定稿。

**走查审计（24 缺口登记待补，不随本批落改）**：011×3（§3 骨架/§3.2 检索管线/§3.3 生态出口）、013×1（§12.1 九路装配）、172×2、173×7（compact/memory 机制实例缺失最集中）、174×1、175×4、176×2、220×3、230×1；170 为总览型无机制章（分篇承载，0 缺口）、171 四机制章全过。正面结论：011 M1–M7、013 五轴、171 各机制章的「具体输入→步骤→实际运行日志」走查覆盖良好，本仓原型实测是主力保障；缺口集中在概览章、对照附录与静态对账节。

**已知未治理项**：013 三处词键撞名（SV 语义视图缩写未经引入即用；230 的 G4/B1/B3 与本文 G 键、011 实验室 B 键撞名；Tier 三级 L0/L1/L2 与生命周期 L1–L6 撞名）——登记不改，待对应文档换代时统一处置。

**后续防范**：缩写首现注解 grep 清单已随 I-235 入交稿前自查；新精读成文后建议按本批 Workflow 模板跑一轮扫描对账。

**同类问题影响**：本批范围外尚有旧代与专题文档（000/010/020 系/030–034/040–060/070–100/110–130/140–144/150/160/180/190/200 等）未扫描，如需另开批次；24 处走查缺口补写需逐篇机制级写作，宜按篇独立排期。

---

<a id="I-237"></a>
## I-237：PR #1205 双 failing check 修复——source-map-js 全仓 override 与 perceives 六包安全地板

**问题描述**：feature/1.x.x → master 同步 PR #1205 上两条门禁失败——① Dependency Review Guard：新合入分集工程（7 个新分集 + 8 个重制分集的 `video/pnpm-lock.yaml`）引入 `source-map-js@1.2.1`，命中 GHSA-68fv-2mgg-jv7q（索引型 source-map section offsets 事件循环 DoS，high，fixed 1.2.2）；修复后同日再暴露第二层：2026-10-23 当日新发布的 5 条 Next.js advisory（GHSA-vcvr-r3jv-pc5j/2464-fhr4-w9xw/673q-mjm6-r5xr 三条 critical RCE + cjq9-62q9-8jv4 SSRF/p3m5-59mp-jv5r DoS，high）击中 #1145 刚核销升到的 `next@16.3.5`（ui 与 wiki 双 manifest）；② Perceives CI / Security Audit：pip-audit 严跑新报 48 条未豁免漏洞（6 包，advisory 均为 2026-10-19 门禁上次通过后新发布）。

**表因根因**：分集 Remotion 工程的传递依赖无集中安全地板（js-yaml 先例只覆盖单包），新分集各自落 lockfile 时带入带毒版本；perceives 侧是 advisory 发布节奏与门禁节奏的窗口错位——锁文件停在 10-17 抬地板批次（I-231）时的最新版，10-19 后新披露的 pillow/aiohttp/certifi/opentelemetry-api/pypdf/virtualenv 告警未跟进。

**处理方式**：全部走「消因优于 ignore」——① 根 `pnpm-workspace.yaml` overrides 增 `source-map-js: '>=1.2.2 <2.0.0'`，15 个分集 `video/pnpm-workspace.yaml` 同口径复制（沿用 I-175 自锚 + js-yaml 先例），`pnpm install --lockfile-only` 重锁根 + 15 分集，每份 diff 收敛在 5+/4- 且 `source-map-js@1.2.1` 全仓零残留；② perceives `pyproject.toml` 抬地板并重锁 `uv.lock`：pillow override 12.3.0→13.0.0（35 条，marker-pdf/surya 的 pillow<11 声明在 12.3.0 时已越、13.0.0 同机制）、aiohttp 直接依赖 3.14.0→3.14.4（8 条）、pypdf 直接依赖 6.19.0→6.21.1、certifi 2026.10.19 / opentelemetry-api 1.45.1 / virtualenv 21.14.9 入 override 层（传递来源 requests/httpx/selenium/trafilatura/docling-slim、fastmcp、dev 组 pre-commit），实际解析 3.14.5/6.21.2/21.14.13，邻接带动 distlib/packaging/yarl 三小升；③ next 二层：五条 advisory 的 16.x 线并集修复版为 16.4.1（16.3.6/16.3.8/16.4.1 取最大），ui 与 wiki 的 `next`/`eslint-config-next` 16.3.5→16.4.1、根 lockfile 重锁（邻接带动 sharp 0.35.4→0.35.5），ui-quality 全量门禁回归。

**后续防范**：分集侧新增安全地板条目时，根与 15 分集须同步落（本次 16 处）；perceives 侧把「抬地板批次」从事件驱动改为随 master 同步 PR 前置检查——pip-audit 新告警在 sync PR 上集中暴露，宜在 feature 分支合流前清零。

**同类问题影响**：master 侧根 `pnpm-lock.yaml` 的 source-map-js@1.2.1 属存量（非本次 delta 引入，门禁不报），本次 override 已连带治愈；pillow 13.0.0 对 marker-pdf/surya 的运行时兼容由 perceives CI 测试矩阵验证，若引擎路径回归则按 I-092 模式登记实测证据再定升降。

<a id="I-238"></a>
## I-238：014 OpenViking 精读零信源原图——五渠道普查补入 10 张原图并随图更正七处时效与出处

**问题描述**：[014 精读](../research/cognitive-context/014-openviking.md)的 14 张图全部是自绘 archify 图，信源自带的原图一张没有：§7 网关、§9.1 厂商基准、§9.2 论文等处，上游有官方原图而读者无从对照；营销页滞后（§9.3）也只有文字转述、没有原图证据。

**表因根因**：guided-learn 的配图规约只覆盖自制图（archify 优先），没有「信源原图何时保留、怎么入库、怎么署名」的条款；Phase 0 通读要求「读懂图表」但覆盖表没有「原图入文」去向。演进型信源（代码仓 + 文档站 + 博客 + SPA 官网 + 云产品页）的原图还有时效问题，比论文场景多一层核验。

**处理方式**：五渠道普查（钉点仓库 152 个图片文件、文档站 248 页、博客 16 篇 54 张正文图、官网 20 页、三篇论文全部 figure）+ 逐图对抗核验（对钉点代码逐数字核对、判冗余与渲染风险）+ 完备性复核（补出火山引擎托管版产品页这一第 6 渠道），64 个候选裁定嵌入 10 张：§3 三张（博客 User/Peer 反例图、托管版 peer 隔离架构图、博客 Agent Hub peer 子树实拍）、§4 一张（托管版 L0/L1/L2 渐进加载图）、§7 三张（钉点网关 one-turn / tool-loop / architecture 官方 SVG）、§9.1 README 基准图、§9.2 VikingMem schema 图、§9.3 官网 product 页实拍。新建 [`docs/assets/source-figures/`](../assets/source-figures/README.md) 资产库并在其 README 逐图登记出处、许可与处理方式；SVG 以无头 Chrome 2× 栅格化，透明底图烘底，单图均 ≤ 1280 KiB。核验中带出七处正文修正：§7 补「插件在场网关让位」（`kernel.py:212/231`）；§9.1 ClawWork 数值卡仍显示 −22.8%（§11.2 与换代对账同步改口）；§9.2 about 页已 404 改指首页「研究基础」卡、TrieHI §V-F 端到端数字与厂商自报同源、DirIndex 结构差异给出代码锚点；§9.3 N1 改为「同页新旧并存」并新增 N6 托管版产品页递归口径、N7 首页 82.26%/63% 自相矛盾、N8 enterprise/integrations/concepts 三页漂移；参考 [7] 作者 tosaki→qin-ctx，新增 [14]–[16]。

**后续防范**：信源原图统一落 `docs/assets/source-figures/<分组>/`，判据见 [doc-media-assets §2](./doc-media-assets.md#2-决策表)；许可禁止再分发的（arXiv non-exclusive-distrib 1.0，如 TrieHI、VikingRAG）只给链接不入库。取自活体网页的图记抓取日期，描绘已删除机制的图只作矛盾佐证。guided-learn 侧的规约缺口已由 RSI-20261025-01（论文场景）在途处理，本次非论文渠道的增量登记为其后续条目。

**同类问题影响**：其余精读（011/013/170–177/190/200/230/240 等）同样可能缺信源原图；KTP（240）的论文原图原放 `docs/assets/papers/`，2026-10-26 已迁入 source-figures/multimodal-models 统一为单一原图库。

**处理注意事项**：SPA 官网与云产品页的图示多为内联 HTML/CSS，只能浏览器截图、无钉定 URL，题注须写抓取日期与前端 bundle 名；透明底浅字 SVG（如 benchmark-dark）直接嵌入在浅色主题下文字消失，必须先烘底；官方原图多为白底，暗色阅读时是亮色卡片，可读即可、不改原图。

<a id="I-239"></a>
## I-239：Daily Stock Analysis（DSA）精读与通俗拆解入库（agent-harness 178）

**问题描述**：用户以 guided-learn 发起对 DSA（ZhuLinsen/daily_stock_analysis，67k star LLM 多市场股票研究系统）的精读，信源为产品站 dsa.zhulinsen.tech 全部页面 + 仓库源码与源文档；仓内此前无该主题任何内容，agent-harness 分组需要新编号落位。

**表因根因**：非缺陷类条目——新知交付任务；编号沿分组号段取 178（170–177 已用，180/190 已占）。

**处理方式**：三源首读（S0=repo 钉 `4e622643`（2026-10-25，站点 v3.33.0-10-g4e622643 同 commit 构建）；S1=站点首页+11 任务指南页（/en/ 实测回落中文首页）；S2=arXiv:2608.26990v1 论文全文）；五机制原型 `dsa_lab.py` 入库 assets/（`--selftest` 全绿 + E1–E5 破坏性实验）；两张 workflow 图走 `.mmd`→archify finalize showcase 四门→双主题 PNG（candidate JSON 入 docs/diagrams/）；信源原图（决策仪表盘样例，钉点 commit 取图，MIT）入 source-figures/agent-harness；登记面五处同步（research readme / knowledge-map / mermaid README / source-figures README / CHANGELOG）。验收：56 行对账 8 行返工复判全过（COUNTS 全零）+ 增量 Checker 26 行 2 处改正收口（hold=持有、用例数≠独立证据措辞）+ 盲评 3 章成稿全胜 + 外行四测四项出闸（X2 走换题链；两处事实错误被测出修正）；保真核对三轮全绿。**交付后增补批次（用户指令，同 PR）**：补入信源高价值原图 4 张——论文图 1（五段工作流）与图 2（Agent 综合边界）自 arXiv PDF 题注锚定裁切（fitz clip + 图面文本标签校验，CC BY 4.0 署名），大盘复盘样例（dapan_2026-01-13_22-14-52.png）与告警中心界面（alert-center-p5-web.png）钉点 commit 取图（MIT）；正文 §2/§3/§7/§8 四处嵌入并逐图经视觉核验写图注；src 编号按正文出现顺序重排（dashboard 01→02，新增 dapan=01、alert=03），source-figures README / knowledge-map / CHANGELOG 同步为 5 张。

**后续防范**：站点版本串（git describe 形态）可反查构建 commit，用于「站点=快照」的新鲜度锚定；论文评测冻结修订与代码快照分属两个 commit 时，测试数字必须带冻结修订限定（C1 版本差异）；信源高价值原图应在交付前主动盘点（论文自带图 + 仓内真实产出截图两类优先），勿以「自制图已同构覆盖」为由省略——本条与 I-238 同型教训二次复发，精读类交付把「原图盘点」列为成稿前的固定动作。

**同类问题影响**：后续 DSA 换代再精读时按 lecture-format §7 四桶继承审计处理；archify 图按图型管线 SSOT 重走。

**处理注意事项**：67k star/fork 比例异常（fork≈0.83×star）成因材料未解释，正文已按推断标注；`docs/architecture/api_spec.json` 覆盖代码路由约 29% 且手写段滞后，引用路由契约须回代码。
<a id="I-240"></a>
## I-240：Dependabot 54 条告警批量处置——backend/katex/fast-uri/perceives 四线并进与 2 条有据 dismiss

**问题描述**：Dependabot 累积 54 条 open 告警（2026-09-18 至 10-23 多批），覆盖 apps/negentropy/uv.lock 34 条（PyJWT×15 含 1 critical、aiohttp×8、anyio×2 含 1 critical 等 11 包）、perceives transformers 1 条、opentelemetry-api 1 条、katex 2 条（ui/wiki）、fast-uri 15 条（全部分集 video lock）。

**表因根因**：分批入库的 advisory 与无 dependabot.yml 自动升级叠加；其中三条有结构性根因——① opentelemetry-api 1.45.1 被 google-adk 全系 `opentelemetry-api<=1.42.1` 硬 pin 堵死（main 分支已抬至 <=1.44，issue google/adk-python#6421 跟踪）；② transformers CVE-2026-80047 上游无修复版（range 覆盖至 5.8.1、first_patched=null），perceives 锁 <5.0.0 根因仍是 marker-pdf/surya 的 pillow<11 冲突；③ katex 0.16 线无修复版（GHSA-238p 修复在 0.18.2），而 rehype-katex 7.0.1/micromark-extension-math 均声明 katex ^0.16.0（rehype-katex 8 无时间表）。

**处理方式**：先对账 master 与 feature/1.x.x manifest 完全一致（7 提交全 docs），排除「已修待发布」幻象后四线并进——① backend：pyproject 地板抬 pyjwt>=2.15.1（一步到 2.15.1：2.14.0 紧凑 base64url 校验误杀尾部 '=' 填充 token）、litellm>=1.89.7、aiohttp>=3.14.4、urllib3>=2.8.0、mako>=1.4.2，新增 anyio>=4.14.2（critical CVE-2026-63374 IDNA TLS 欺骗）与 mcp>=1.30.0,<2.0.0（mcp 2.0.0 已破坏 SDK 表面；logged_stdio_client 引用 mcp.client.stdio 七个私有符号，升级前逐一核验存活），uv lock 收敛升级 11 包（litellm 锁 1.89.7、multidict <7、soupsieve <3 防裸升 major/跨 17 minor）；② katex：根 pnpm-workspace override `katex: '>=0.18.11 <0.19.0'` 压过两处 ^0.16.0，ui/wiki package.json 同步 ^0.18.11，0.18.0 的 20 个内部 CSS 类名加 katex- 前缀唯一命中 ui globals.css 暗色适配四处选择器（.overline-line/.underline-line/.sqrt 子线类不改名），katex.min.css 路径经 exports catch-all 仍可解析、@types/katex 0.16.8 留树不冲突（0.18 起自带 types）；③ fast-uri：根 + 15 分集 pnpm-workspace override `'>=3.1.8 <4.0.0'`（I-237 同型），全仓 lockfile-only 重锁落 3.1.9；④ perceives：pip-audit 本地实跑暴露 CI 尚未见的 10-23 后新入库 advisory（authlib×7、dnspython、fastmcp、filelock×3、msgpack、setuptools——CI push paths 触发必红），升级 fastmcp 3.4.11（主段地板 3.4.10）/authlib 1.9.1/dnspython 2.9.0/filelock 4.2.4/msgpack 1.2.4/setuptools 84.2.1 并补 override 地板，litellm 1.96.2 的 CVE-2026-114612 走 ignore（EXPERIMENTAL_UI_LOGIN 条件触发、默认 false）；dismiss #769/#1013（not_used，评论记根因与解锁条件）。验证：backend 2991 passed、ui lint/typecheck×2/test:coverage 全绿、wiki lint/test 122/build 全绿、perceives pip-audit 剩余 ⊆ ignore 集 + 测试全绿、katex 0.18.11 渲染冒烟前缀类落位。

**后续防范**：pip-audit 的 PyPI advisory DB 滚动滞后于 GitHub Advisory（10-01 的 GHSA 至 10-23 后才进 DB），perceives CI 绿不代表无新债——动 perceives 依赖时本地裸跑一次 pip-audit 对账 ignore 集；uv 裸升会跳 major/跨多 minor（litellm 1.89→1.106、multidict 6→7），安全修复一律收敛到修复版区间再锁；katex 类前缀化破坏面是自定义 CSS 选择器与类名白名单，升级前 grep 20 个改名类。

**同类问题影响**：litellm GHSA-7hp6-4w63-5g45（High，range 覆盖至 <1.100.4，修复 1.100.4+）——backend 已在收尾轮升 1.100.5 清偿（Dependency Review 硬门第二次拦截后收敛至修复线，连带 boto3/botocore 4 个 Bedrock 标配传递包）；perceives 侧 1.96.2 仍在范围但不在 delta、经 pip-audit ignore（EXPERIMENTAL_UI_LOGIN 条件触发）覆盖，随 perceives 生态升级一并清偿；GHSA-g5ff-637f-6q2m 因 Dependency Review 硬门（delta 审查对版本变化的包按新版本评漏洞，fail-on-severity: high）已在收尾轮将 backend litellm 收敛目标从 1.89.7 抬至 1.95.1 清偿（1.89.2 基线同样在 <1.95.0 范围内，「升级引入」是门的行为假象）；rehype-katex 8 发布后应移除 katex override；google-adk 放开 OTel 上界后 reopen #1013 升整组 OTel。另：perceives CI 三平台曾同挂 test_error_logging_and_handling——CI runner 上 stealth 工具可用且 error-test.com 真实可解析使管线真实抓取成功、断言失效（本地过靠工具不可用的环境性通过），已 patch run_webpage_pipeline 强制降级 legacy 路径，用例与运行环境解耦。

**处理注意事项**：mcp 升级必须先核 `mcp.client.stdio` 私有符号存活（mcp_client.py 的 logged_stdio_client 复刻 stdio client）；katex override 期间 rehype-katex 属未声明支持配置（remarkjs/remark-math#121 社区实测通过），katex 0.19 类名与 0.18 相同、跟进成本低；fast-uri 父包 ajv 无版本封顶、override 干净解析，勿在分集 package.json 落直接依赖。本条原编号 I-239，与上游同日合入的 DSA 精读条目（#I-239）撞号后重编为 I-240——本分支 commit message 与 GitHub dismiss 评论中的「I-239」引用均指本条。


<a id="I-241"></a>
## I-241：agent-harness 181 Agent4Sci 精读入库：信源 URL 伪报核验 + 四原图管线 + 首个「评测协议型」精读

- **问题描述**：arXiv:2610.28763v1 精读入库（agent-harness 181）过程中，宿主 webReader MCP 首次抓取返回幽灵全文（作者与官方 citation 元数据完全不符），若未交叉核验将整篇精读建立在伪信源上。
- **表因**：抓取通道缓存/错配返回了同名（Agent4Sci）另一篇论文内容，元数据（作者/机构/数字体系）与 arXiv 官方不一致。
- **根因**：单一抓取通道无元数据交叉核验步骤；「URL 伪报」属已知失败模式但未在流程入口设防。
- **处理方式**：以 curl 直连抓取 + arXiv abs 页官方 citation 元数据双通道核验（作者/标题/日期逐项比对、双快照字节一致）后才作为 S0 事实基线；事件记入 lab sources.md 探针节。本次交付另含：fig2 超单图 1280 KiB 门的等比降采样处理、LaTeXML 宏残留（λ\lambda 等）对源稿对账摘录命中干扰的 python 等价门禁适配。增量（2026-10-29）：交付后用户在 Markdown Preview 发现文档内 7 处相对路径多退一级断链（4 图 + source-figures README 误写 `../../../assets/`、2 处 lab 链接误写 `./agent-harness/assets/`），已在本 PR 内修正为兄弟文档 pattern（`../../assets/` 与 `./assets/`）并经全链接解析对账。
- **后续防范**：arXiv 类信源入库前一律先核官方 citation 元数据（标题/作者/版本）再采信全文抓取结果；对账摘录一律以快照字节级片段为准，不从记忆复写。
- **同类问题影响**：所有经 MCP 抓取通道的论文精读（guided-learn 各篇）；机器对账门禁在快照含宏残留时的 bash/awk 命中判定。
- **注意事项**：webReader 通道不可作为唯一事实源；降采样只改分辨率不改内容，登记表须注明处理方式。

<a id="I-242"></a>
## I-242：model-architecture 250 线性注意力精读入库（新开分组）

**问题描述**：腾讯技术工程《AI Infra进阶：3万字深入理解线性注意力机制》（2026-10-29）需精读入库：机制密度高（公式 190+ 条内嵌图片 alt、21 配图为懒加载 blob 不可取）、仓库无任何线性注意力既有笔记（需新开分组）、字数门 6000 硬约束。

**表因**：微信公式以图片内嵌且配图不可下载，公式保真与图例保留两难；vLLM/模型表细节全部出自单信源转述，有失真风险。

**根因**：公众号载体把公式当图片、把配图挂懒加载 blob，文本通道天然残缺；产业现状类论断（模型配比/引擎行为）只有厂商一手可核。

**处理方式**：① 公式走「curl 原始 HTML → awk 转写时内嵌 img alt」通道，182 条 LaTeX 完整复原，KaTeX 重排 14 条 display 入正文；② 关键机制改自绘 archify 两图（演进阶梯 workflow + chunk-wise dataflow，finalize 四门全过）；③ Workflow 并行派 6 路信源 reader 通读/锚点级对账（Kimi Linear/GDN/DeltaNet/vLLM/FWP/经典组），勘误 Devil 论文 ID（2209.07482→2210.10340）并钉死 hybrid 实为 3:1 配比；④ 纯标准库原型 17 断言（KDA/DeltaNet/GDN 顺序 vs chunk-wise 最大偏差 4.4e-16）+ D1–D5 破坏实验；⑤ 新开 docs/research/model-architecture/ 分组（250 起编号），登记面四处 + CHANGELOG。

**后续防范**：公众号类信源一律先 curl 原始 HTML 提 img alt 再谈公式保真；reader 回传的 sha256 必须实测复核（本次 3/6 被截断重建）；「配比」类数字以一手论文核对后才可入正文。

**同类问题影响**：后续公众号/图片型公式信源精读（对照 014/181 的 source-figures 管线，本篇是「公式不可取型」的新形态）；archify dataflow 节点上下同列叠放时反馈边几何不可行——砍边改 tag+卡片承载语义（K₂,₂ 判例复用）。

**注意事项**：250 是 model-architecture 分组首篇；lab 字数门沿用 179 的 count_words（上限 6000）。

<a id="I-243"></a>
## I-243：self-evolution 145 Trustworthy RSI 精读入库：webReader 幽灵全文的元数据域漏核

**问题描述**：arXiv HTML 信源经 webReader MCP 首取后，与 curl 直抓快照比对发现正文存在幽灵内容（MuZero/Bengio 等不存在于原文的引用与案例），按既有惯例判为幽灵全文并以 curl 快照为唯一基准重读。但 Phase 4 Checker 对账仍抓出一处硬伤：草稿与四处登记里的「Ang Gao 单作者」来自 webReader 版的作者块——curl 快照实际为 12 位作者（Jiayue Pu 一作，Ang Gao 二作，通信作者 Pu/Sun/Zhang），正文双核验拦住了幽灵正文，元数据（作者列表）却漏网进入了 IEEE 引用、frontmatter、CHANGELOG 与 knowledge-map。

**表因**：作者、日期、版本等元信息在首取时先入为主，重读正文时被视为「已核对过的事实」未再过快照。

**根因**：curl 双核验惯例的核对面默认为「正文内容」，未把元数据域（作者列表/提交日期/许可/版本号）列入必核清单；幽灵全文的污染范围没有先验边界，任何首取信息都可能是幻影。

**处理方式**：Checker 待核表 C1 显式列入作者断言后暴露；全链修正正文 IEEE 引用（J. Pu et al. 12 人）、frontmatter、CHANGELOG、knowledge-map 与 lab 台账；sources.md 登记幽灵作者块事实。

**后续防范**：凡 webReader/转述工具首取的信源，curl 快照到手后必须对**元数据域逐项重核**（作者全列表与次序、提交/修订日期、版本号、许可、arXiv ID），并把这几项写进 Checker 待核表首批断言；「正文以快照为准」的纪律扩展为「快照之外无事实」。

**同类问题影响**：所有 arXiv/网页类精读入库与外部信源引用（guided-learn 全系）；凡首取工具与快照并存的工作流均适用。

**注意事项**：I-241 记录的是信源 URL 伪报（链接与内容不符），本条是其姊妹形态——内容链接对了、元数据幻影；两者合并构成「首取工具输出不可信域 = 全域」的完整证据。本条原编号 I-242，与本侧合并主干时已合入的线性注意力精读条目（I-242，#1222）撞号后重编为 I-243——本分支 commit message 与 PR #1221 标题中的「I-242」引用均指本条。

<a id="I-244"></a>
## I-244：agent-harness 182 dsh-superagent 精读入库：微信原文反爬的证据分级降级与「文章 vs 仓库」零实现清单

**表因**：配套理论文章《Super-agent 设计探索》发于 DeepSeek 官方微信公众号，原文 mp.weixin 签名直链 curl 报「未知错误」、搜狗微信 /link 跳转被 antispider 拦截，全文与原图均不可达；文章最抓眼球的三机制（Watchdog/投机执行/存算分离）与仓库实现不符。

**根因**：微信公众号是 JS+签名会话环境的封闭分发渠道，服务端 curl 无会话即拒签；而文章与原型仓库分开发布（README 明言「文章讨论的部分设计是未来方向，未在此原型实现」），两份信源的内容边界并不重合。

**处理方式**：① 证据分级制度落地——仓库代码【一】/官方文档【二】/转载转述【三】，文章声称的全部指标（p95 15.7 vs 29.5 分钟、cache-read +37%、Router 决策 +30%）一律带【三】并「据 DeepSeek 文章称」归因，注明合成消息测试；② 转载存在性证实（搜狗检索快照 ≥5 篇独立转载、标题逐字一致）后登记 S1=仅线索、S3=BigGo 转述在用；③ 「文章 vs 仓库」差异本身作为核心证据链：watchdog/speculative/daemon 全仓大小写不敏感 grep 零命中 + README 免责声明原文锚定，进正文 §7；④ 原图不可达不硬抓（15 分钟止损），archify 自绘图双件补位。

**后续防范**：微信类封闭渠道信源一律先跑「转载存在性核验 + 证据分级」预案，不为取原文起可见浏览器硬闯；文章与代码仓分开发布时，先做零实现清单 grep 再动笔，差异即证据。

**同类问题影响**：所有微信公众号信源的 guided-learn 精读（250 线性注意力先例：微信图 curl+img alt 复原）；文章/代码双信源交付物。

**注意事项**：源稿对账 Checker 的信源表等级列写「三手」字样会被 SOURCE MISUSE 门禁拦截——厂商自述转述源按「厂商自述（声明经新闻通道转述）」口径登记并在正文一律据称归因。

<a id="I-245"></a>
## I-245：knowledge 写端点鉴权缺位（optional 模式 fail-open、035 声称 RBAC 但零执行）：聚合层统一注入 knowledge:write 守卫 + 机器调用方 service token + 覆盖门

**问题描述**：知识库平台差距分析（[gap-analysis](../concepts/design/knowledge-base-platform-gap-analysis.md) D4）确证：knowledge 子系统 70 个写方法端点（语料库删除、文档删除/同步/重建、Wiki 发布/下线、Catalog 改写等）几乎全部未挂鉴权依赖；035 §11.1 声称「Edit 仅 admin 或 knowledge_manager 角色」，但 `knowledge_manager` 角色不存在、`require_permission` 全仓零调用。

**表因**：`auth.mode` 默认 `optional`——`AuthMiddleware` 对无 token 请求直接放行；端点层未挂依赖即等于匿名可达，例如匿名可级联删除语料库、发布生产 Wiki。

**根因**：鉴权采用「中间件 optional + 端点按需挂依赖」的组合，默认值是 fail-open；端点忘挂依赖没有任何机器门拦截，设计文档声称的 RBAC 与代码之间也没有对账机制，导致文档声称的保护长期不存在而无人察觉。

**处理方式**：① 新增 `auth.deps.require_knowledge_write`（含两处独立挂载于聚合 router 之外的 `/knowledge/corpus/{corpus_id}/task-models` PUT/DELETE，显式挂同一守卫并由覆盖门单测锁定）：`knowledge:write` 权限（roles 经 `resolve_user_with_db_roles` 以 DB 为权威）；鉴权关闭（`enabled=False`/`mode=off`）时放行，与中间件同口径；其余模式 fail-closed（optional 模式下匿名写同样 401）。② `knowledge/api.py` 聚合层遍历全部写方法路由统一注入守卫（默认拒绝：新增写端点自动受保护），只读语义的检索类 POST、Wiki 阅读计数、评论/注解（端点自带 `get_current_user`）进入带理由的显式豁免清单 `WRITE_GUARD_EXEMPT`。③ 机器调用方：每进程随机 service token（不落库、重启轮换，与 `/mcp/knowledge` bearer 同构），经 Claude Code 子进程环境变量 `NE_KNOWLEDGE_SERVICE_TOKEN` 注入、`X-Negentropy-Service-Token` 头携带并以 `compare_digest` 校验；patrol 提示词的 `refresh_markdown` 调用同步带头。④ 覆盖门测试 `test_write_route_auth_coverage.py`（14 例）：写路由「守卫或豁免」二选一、豁免项必须存在且带理由、守卫不重复注入；守卫行为矩阵（匿名 401 / user 403 / admin 放行 / service token 放行 / 伪造 token 拒 / 鉴权关闭放行 / 真实路由端到端 401）。⑤ 035 §11.1 改写为与代码一致。

**后续防范**：写端点的授权由聚合层默认注入，端点作者不再需要记得挂依赖；新增豁免必须进清单并写理由，由覆盖门锁定。设计文档中的权限声明须有对应的机器门（本例为覆盖门测试）。

**同类问题影响**：memory、interface 等其他域若采用「optional 中间件 + 端点自挂」模式，同样存在漏挂风险，可复用本条的聚合层注入与覆盖门模式；读路径的可见性控制（visibility 三级取交集零执行）属差距分析 D4 的独立缺口，不在本条范围。

**注意事项**：普通 `user` 角色因此失去知识库写权限，这与 035 原本声称的设计意图一致；UI BFF 的写路由已全部经 `buildAuthHeaders` 转发 cookie（已逐一扫描）。`TestGetCatalogDocuments` 的 4 例集成失败在基线上同样出现，原因是测试库跨会话累积数据导致全表计数断言漂移，与本修复无关。service token 比对须两侧 utf-8 编码后再 `compare_digest`（裸 str 比对遇非 ASCII header 值会 TypeError 500，已修复并加回归测试）；service token 机器调用方路径仅在 optional/off 鉴权模式生效——strict 模式下 `AuthMiddleware` 先于路由守卫拒绝无会话 token 的请求，strict 部署若需机器调用方须先决策中间件层豁免机制。

<a id="I-246"></a>
## I-246：#1220 分集目录两级化后路径深度回归（单层 glob/正则/parents[N] 失配）：系列钩子死链、TTS 元数据漏入库、archify html 被剥空白、分集脚本脱离 lint、287 条链接失效

**问题描述**：#1220（2026-11-02）把 `apps/negentropy-influence/episodes/` 由一层 `<slug>-video/` 重组为两层 `<series>/<slug>/` 之后，在全新 worktree 提交任何触及 influence、CHANGELOG 或 knowledge-map 的变更都会被 series-consistency 钩子拦下：规则 5 报 `agent-infra/agent-skills/research/number-reconciliation.md` 6 条死链，指向 `lab2-*.log`。#1225 的评审修复因此两次 `--no-verify` 提交。

**表因**：只读审计（4 模态 finder + 逐批对抗核验 + 完整性 critic）定位 9 类回归，按归因分两组——依赖层数的规则失配（①⑤⑥⑦）与重组漏扫的旧路径字面量（②③⑨），另有嵌套 `.gitignore` 搬移丢失（④）与链接重写剥 `../`（⑧）各一：① `.gitignore` 的 `episodes/*/video/public/audio/` 与 `*-end.png` 规则只匹配一层，#1220 因此把 1120 个 TTS 元数据（manifest/.sha/.engine）提交进库；② lab2 日志白名单仍写旧路径，6 份一级证据日志被记成 D 而非 R；③ 两集 archify html 忽略规则仍写旧路径；④ dream-rsi 嵌套 `.gitignore` 被根级裸 `.gitignore` 规则吞掉，版权 PDF 与 html-split 不再被忽略；⑤ pre-commit 空白钩子的 exclude 只匹配一层，multiagent 13 份 archify html 被剥掉 195 行行尾空白；⑥ influence ruff `files:` 只匹配一层，115 个分集脚本脱离 lint/format 门；⑦ 4 个 `patch-archify-html.py` 的 `parents[5]` 落到 `apps/`，脚本必崩；⑧ 二十讲 60 个 md 的 287 条相对链接被剥光前导 `../`；⑨ 11 个 README 的 `P=`、horizon README 的 `--project`、multiagent 脚本 docstring 的 cd 路径、29 个 `.mmd` 首行 source 指针与 issue.md 一条链接仍指旧路径。另修复 1 项非同根因缺口：#1220 squash 新增 chapters-02–20 共 19 份 `series-intro.tsx` 副本未登记孪生门（登记缺口，非层数问题），本批扩至 26 路径三面同步。

**根因**：仓内路径约束有三类按「层数」编码——gitignore 的 `*` 只吃一级目录名、pre-commit 正则写 `[^/]+`、脚本写 `parents[N]`；重组只改了部分路径字面量，既没有枚举依赖层数的规则，也没有全仓 grep 旧 slug/旧路径字面量（含 `$W/episodes/<slug>` 与反引号形态）扫残留。被忽略的文件在作者工作区仍留盘，规则 5 只查磁盘存在性，于是作者本地全绿、提交树却丢件；git 对新路径上被忽略的文件记为删除，搬移在 `git status` 里看不出丢失。加深链接的步骤误把 `../` 全部剥掉，而规则 5 只认 `./`、`../` 开头的链接，裸链接整体漏检，CHANGELOG 记下「死链 312→0」的假绿。

**处理方式**：分四批提交。① 忽略与钩子：audio/`*-end.png` 规则改 `**`（与 vibe-video 工作区模板同形），白名单与 archify html 忽略改新路径，dream-rsi 两条忽略改由根 `.gitignore` 承载；pre-commit 空白 exclude 与 ruff `files:` 改 `(?:[^/]+/){1,2}`；自 `c30489f9c^` 逐字节复原 6 份日志（blob 逐一比对）与 13 份 html（`git diff --ignore-space-at-eol` 为空）；1120 个 TTS 元数据 `git rm --cached` 退出跟踪（文件留盘）；孪生组 `series-intro-seed` 扩至 26 路径、三面同步。② 4 个脚本改为向上找 `.git` 定位仓库根，临时 worktree 实跑 4/4 exit 0。③ 287 条链接按 git 跟踪目标重算（零未解析/零歧义）并同步四集链接适配说明；README 复现命令、`.mmd` 首行指针、issue.md 链接改新路径；influence README 与 knowledge-map 去写死集数。④ 本条与 CHANGELOG 勘误。本机 tts-store 另建 13 个软链（链接名=新 slug、目标=原 `*-video` 目录、目录本体不动，未拉取 #1220 的主仓 checkout 仍可命中），ep1 新 slug 命中 57/57。

**后续防范**：目录重组前后逐目录比对 `git ls-tree -r --name-only` 的旧/新文件清单，任何 D 无对应 R 即停；重组后全仓 `git grep` 旧 slug 与旧路径字面量必须清零（冻结记录除外）；路径规则优先写与深度无关的形式（gitignore `**`、正则 `{1,2}` 两档、向上找哨兵或 `.git`）；结构性变更的门禁必须在全新 worktree 跑，防本地被忽略文件掩盖死链。vibe-video 侧盲区（规则 5 漏查裸链接且只查磁盘存在性、同名组目录 orphan 扫描不下钻、source-archive 测试 glob 单层、tts-store 以叶名为键）经 RSI 回流机制仓。

**同类问题影响**：任何把「层数」写死的路径规则在下一次归组时都会再次静默失效；`series-intro.tsx` 一类逐字节副本若新增集而不登记，孪生门同样静默；仓库根定位写 `parents[N]` 的脚本（含 `.temp/` 搬入的）应一并改为哨兵查找。

**注意事项**：1120 个 TTS 元数据退出跟踪后，其他已检出 #1220 的 worktree 拉取时会从磁盘删除这些文件——拉取前先备份 `chapters-*/video/public/audio/{manifest.json,.engine,*.sha}`，或拉取后重跑 tts.py 由 tts-store 恢复。`patch-archify-html.py` 全量重跑会让 concurrency 的 two-waiting-deaths 与 multiagent 的 five-layer-dependency 跟进 canonical 新内容，属录制输入变更、需重录 QA，空白类修复只从 git 复原。冻结保留不改：issue.md 历史条目中的旧路径、CHANGELOG 链接文字、17 条 `%% derived` 标签、lab2 日志内容（含写死的 12 分母）；vibe-video.toml 与 storyboard 中「七路径」为带日期的挂载记录。mermaid README 110–114 行的单横线文件名死链在 #1220 之前即存在，不属本条。


<a id="I-247"></a>
## I-247：Jev 精读 200 换代重写

- **问题描述**：旧稿 12,389 字（超 6000 硬门一倍）、按已废止规约承载总类比剧场/遴选纪要/费曼考评实录；上游 typesafe.ai 已换代到 Jev 1.14.0（2026-10-14：模型版本化、实验性 images/Box/262k、60/30 天弃用预警），第三方基准面同步演进（JevBench v1.4 密封集退役、laya 钉版 `55cf4c4` 从上游历史消失）。
- **表因根因**：字数门为本次新增交付硬门；旧规约产物与现行 guided-learn 模板（禁总类比、零脚手架外泄）冲突；上游实质换代触发 §7 再精读协议。
- **处理方式**：完整 Phase 0–5 换代重写——新快照 + Wayback 对照摄取（旧口径 8 组锚点逐字核）、四桶继承审计 21 单元零未分类、原型复跑（selftest/B1–B5 与旧稿逐字一致）、Checker 三路对账 35/36（唯一 FAIL 项按核验事实删改）、保真核对五检、盲评（吸收比较结构、拒绝不可溯源断言回退）与外行四测 T1–T4 出闸、final-polish §4.4 入站引用扫描零 STALE；机制章编号 §3–§6 保持不动使 mapping/mermaid/.mmd 钉点零漂移。
- **后续防范**：演进型信源（版本化 docs 站、基准活站）再精读先跑新鲜度探针再动笔；钉版修订可能被上游 force-push 抹除（laya 先例），重要实测结果须随仓归档；子代理转述的断言（如「1.13 对 Box 400」）必须落快照可 grep 才准入正文。
- **同类问题影响**：mapping-negentropy.md 版本钉与 §7→§9 指针已刷新；`jev_laya_replica.py` 注释 §9→§8；knowledge-map/readme 登记行更新并声明字数门 6000（5924）。

<a id="I-248"></a>
## I-248：知识库平台图文混合索引进范围 + 三项扩展能力预留

- **问题描述**：用户对知识库平台方案提出四项范围调整——文档内图片与文本一起索引/检索/召回（原列非目标）；知识图谱联邦、源系统（工单/Notion）回写 hook、云厂商知识源接入需作为后续扩展能力预留。
- **表因根因**：原方案将「多模态知识语义索引」一刀切列为非目标，未给图文检索路径；且既有数据模型按纯文本设计——version_key 不含媒体内容、派生物缓存键不含图片语境、合规级联清单不含媒体资产，图文直接叠加会产生换图被「未变即短路」吞掉、同图异语境陈旧 caption 命中、截图 PII 经 caption 转写进可检索文本三类断链。
- **处理方式**：多模态不新增第五路索引——图片 chunk 复用四路（caption/alt 走 BM25 字段加权、CLIP 族跨模态嵌入独立模型空间走向量路、RRF 名次融合）；version_key 纳入媒体清单哈希、LLM/VLM 派生物缓存键泛化（caption 键=hash(图片哈希+alt+邻接语境+源侧 metadata)）、§2.2 级联清单增图片资产与 caption 并接 PII 脱敏；新增 §9 扩展能力章（KG 联邦锚仓内 037 参考件、回写 outbox+权威策略联动、云厂商知识源一类 Source）与 M2 起步/M3 演进里程碑；实施计划补 P2-8/P2-9；architecture/roadmap 两图重渲过 archify showcase 四门；新增 CLIP/ColPali/VisRAG/GraphRAG 四条实测 IEEE 引用。改动前经 10 代理对抗核验（21 条发现全存活），版本键/缓存键/合规面三处 blocker 级缺陷先行并入设计。
- **后续防范**：为既有不变量扩展新模态时，先核对该不变量键形/级联清单是否覆盖新输入（version_key、缓存键、擦除级联三处是本次实测踩点）；候选缺陷断言须经证据复核再采纳（本轮 consistency 镜头半数论据系误读被复核剔除）。
- **同类问题影响**：主方案 §0/§1/§2.2/§2.4/§3.1/§3.3/§4.2/§4.4/§7/§8/§9/参考文献与定位段、实施计划 P1-1/P1-7/P2-2/P2-8/P2-9/P3-4/§0/§1/§8/§9/§11/§12、ADR-0001 D1/D3/范围/否决表/验证、两张 archify 图 candidate+HTML+PNG+回执、mermaid README 与 knowledge-map 登记行同步。

<a id="I-249"></a>
## I-249：Physical AI monograph 精读入库（251）：新分组、双图、原型与登记面

- **问题描述**：需对《Physical AI: Concepts, Techniques, and Challenges》（arXiv 2610.27045v1，4.6MB LaTeXML 快照、12 章、135 万字符）做全文精读交付，正文硬门 ≤6000 字，且该领域无既有分组。
- **表因根因**：无（新篇交付，非缺陷修复）。
- **处理方式**：13 reader 并行分块通读（Ch1 正文 reader 缝隙由 Mentor 亲读补齐）+ 覆盖表 16 单元门禁全绿；零类比直讲 + Learner 裸讲终检通过；四测题库 10 题 + 15 备题；原型 336 行 11 断言 + D1–D5 实测；39 行 Checker 源稿对账（14 行返工复判 + 2 轻措辞改毕）；2 张 archify 图 finalize showcase 四门全过；新分组 physical-ai/（position 12）全套登记；追加原图增补轮（Figure 1.1/1.5/4.2/5.3，CC BY 4.0，K51–K54 增量对账）。
- **后续防范**：超大型 monograph 的 reader 分块须显式对齐单元边界（本篇 Ch1 正文落在两 reader 缝隙）；LaTeXML 快照 References 截断应预检（本篇截断至字母 B，转引经 arXiv API 外核）。
- **同类问题影响**：后续 ≥100 万字符信源的精读可直接复用「分块 reader + 覆盖表门禁 + Checker 逐行对账」链路。
- **处理注意事项**：字数门以 lab `--count` 为准（CJK 字符+ASCII 词）；archify candidate 入库后 pre-commit 补 EOF 换行致 sha256 与 finalize 回执不同为本仓既知形态（250 先例），回执钉 .archify 冻结件。

<a id="I-250"></a>
## I-250：Agent-Reflex 精读入库（252）：双图、原型、四原图与登记面

- **问题描述**：`/guided-learn https://arxiv.org/html/2610.17953v1` 触发的完整六阶段精读：Agent-Reflex（RUC-NLPIR 等 12 人，RSD→ReSFT→ORPO 三阶段训练框架）入库 `docs/research/agent-harness/252-agent-reflex.md`，要求保留信源有价值原图、正文总字数 ≤6000、遵循 AGENTS.md。
- **表因根因**：无（新篇交付，非缺陷修复）。
- **处理方式**：curl 快照全文（HTML v1，20 单元覆盖表门禁全绿；元数据双核——首取工具的「vLLM serving 层」概述与一作「Xinyu Yang」均为幻影，快照实证一作 Guanting Dong）；三阶段原型 `assets/agent_reflex_lab.py`（条件策略表贯穿 M4/M5，15 断言+六消融对齐论文 Table 3 序+D5 特权依赖对照+K2 注入率实验）；29 行 Checker 对账（返工 4 行经原 Checker 复判全过）+7 行补阙增量回执（1 行确定度升级已改「容易困在」）；盲评两轮（首轮三章判官均偏草稿——压字轮损伤 praised 措辞，返修恢复后 mech5 双判官转判成稿、laws8 平局、open 回退草稿版仅余协议件差异）；外行四测四项全过（D1/K1/K2/X1/X2/T1；D2/D3/T2/X3 闭卷先验可答留档不计入）；双 archify 图（pipeline 3 轮修复：route-preset 冲突→desktop-readability 5 列化→viewport-height 3 行化；three-samplings 首投全绿）；4 张原图自 e-print 矢量 PDF 经 pdftoppm 200dpi 渲染（fig1/3/4/5；fig2 与自制管线图同构不嵌、正文提及+链接）。
- **后续防范**：① 快照前完成回执终态化与 COUNTS 落盘（本篇 draft/sources.md 曾过早快照、Phase 4 尾重拷一次并记因）；② 转录官方门禁脚本须逐字符核对（两次多打/漏打一个 `_` 造成 rc() 变量错位与 ex 落列，假绿两轮）；③ 压字轮会系统性损伤判官称赞的措辞——压缩优先砍清单枚举与读法列，机制句的限定词与对仗结构留到最后再动。
- **同类问题影响**：后续精读的闭卷对照、盲评双轮协议、e-print 优先取图链路可直接复用；non-exclusive-distrib 1.0 类许可的入库路径已由本篇立例（用户明示授权 + source-figures README 注记 + 图注署名「版权归原作者，仅作学习引用」）。
- **处理注意事项**：字数门以 lab `count` 为准（CJK 字符+ASCII 词，终值 5959/6000）；许可 SSOT=abs 摘要页（HTML 全文页脚「perpetual non-exclusive」为页面样板行，与摘要页 nonexclusive-distrib/1.0 不一致时以摘要页为准，已记信源探针注）；用户对原图入库的明示决策记录于本条与 source-figures README 252 节。

<a id="I-251"></a>
## I-251：Omnimodal Embeddings 综述精读入库（253）

**问题描述**：多模态嵌入领域的统一化进程缺少一篇跨模态视角的精读底稿；本仓多模态模型组仅有 KTP 一篇（240），领域全景（碎片化诊断、收敛机制、统一路线图）无入库材料。

**表因根因**：该领域 2026 年 10 月底才出现首篇跨全模态的立场综述（arXiv:2611.00172v1），此前只有各模态孤岛综述，无从下手。

**处理方式**：按 guided-learn 完整流水线精读入库：`docs/research/multimodal-models/253-omnimodal-embeddings-survey.md`（3C×三桥框架、五规律三争议、五件套解剖）；配套 `assets/omnimodal_embeddings_lab.py`（纯标准库 26 断言 + E1–E5 破坏实验）；两张 archify 图（oe--anatomy-five-parts architecture、oe--3c-three-paths workflow，finalize showcase 四门全绿 + 视觉复审零建议）；四张信源原图 SVG 经无头 Chrome 渲 PNG 入 source-figures；登记面七处同步（category/readme/knowledge-map/CHANGELOG/mermaid README/source-figures README/本文件）。

**后续防范**：跨模态宣称的评估口径（3C 分立举证、Δcomp 判据）可复用于后续多模态模型的选型与验收；「正对构造=不变性声明」可作为审计任何对比学习系统的固定入口。

**同类问题影响**：后续再精读嵌入/多模态类论文时，编号顺延（下一篇 254）、Issue 编号顺延（I-252 起），lab 命名沿用 `<topic>_lab.py` + `--count` 字数门口径。

**处理注意事项**：252/I-250 已被并行分支的 Agent-Reflex 精读占用（开 PR #1231），合并顺序不影响编号大小关系；archify 图修改须回 `.mmd` 文本源重走管线，勿手改 HTML。

<a id="I-252"></a>
## I-252：知识库平台吸收 Omnimodal Embeddings 综述增强（golden set 举证纪律、modality gap 结构性上限、非目标边界）

- **问题描述**：评估精读 253（arXiv 2611.00172，PR #1232 在途）对知识库平台技术方案是否有助益——需判明哪些综述观点是真实增量、哪些只是背书、哪些属过度引申，并把成立者落进方案。
- **表因根因**：无（方案增强，非缺陷修复）。方案既有评测面存在三处隐性缺口：golden set 既当调参集（RRF k、geo 次序）又当回归门判过集，门禁基线可能被调参过拟合；图片腿证据只有单向（文→图）命中，无双向互检与留出纪律；「跨模态中文嵌入质量未证」把双塔 modality gap 造成的结构性偏差框成了可实测定夺的经验问题。
- **处理方式**：25 代理 Workflow（4 透镜映射 + 逐条对抗核验，不变量清单含版本库 SSOT/fail-closed/名次融合/空间隔离/最小干预等）处理 21 条映射——7 条存活、12 条降级（背书或措辞修正）、2 条驳回（「视觉细节查询两腿同时退化」与「名次是跨模态方向唯一安全比较量」均为笔记未言或与笔记相反的引申）。落笔：§4.4 新增 golden set 举证纪律（调参/留出子集固定拆分、图片腿双向互检且单向命中不作通过证据、期望标注圈定易混淆负例、标注口径变更入回归门、回归门加报融合相对最好单腿的 Δ 与新增腿采纳判据）、图片用例按域分组断言；§8 风险行补与语言无关的结构性上限（modality gap，常用低温配方下训练更久不可消除，图片腿阈值独立定标）；§7 M3 补「实证+判据」双锚与触发条件；§0 非目标补全模态融合嵌入不做预留（触发条件式）；§9 尾补版面/结构模态选路判据；新增 [24] Liang et al. NeurIPS 2022 与 [25] Zhang et al. arXiv:2611.00172 两条 IEEE 引用。
- **后续防范**：把「论文观点→方案增强」类映射照此走对抗核验（引用夹带、适用域扩张、与笔记 §9 未证明清单越界是三类高发误引）；「训练不可消除」类断言必须保留笔记的限定语（E5 实测换温度差距几乎收平，删限定即与所引证据相抵）。
- **同类问题影响**：后续其他精读产物反哺设计文档时可复用「透镜映射 + 对抗核验 + accept/modify/reject 三态裁决」链路；方案 §4.4 评测判据的变更会传导实施计划 M2 退出门的图片腿判据措辞（本单未动实施计划，留待下一轮联动）。

<a id="I-253"></a>
## I-253：Anthropic Agent 记忆精读入库（254）

**问题描述**：本仓认知与上下文组缺少对「Agent 记忆如何分层、写什么、如何离线整理」这一厂商一手工程经验的精读底稿（已有 014 OpenViking、016 PowerContext 偏产品实现，015 Memadapter 偏记忆使用）；Anthropic 2026-11-06 的工程博客给出可对照的四层结构与 dreaming 五动作。

**表因根因**：材料只有一篇博客，评测均为厂商自己运行的单任务小样本，直接转述会把自述数字讲成通则；另有 CL-Bench 题量口径（论文默认 40 题、文章图 3 画 30 题）、Harvey LAB 与并购 24 题被并成一个测试等易错点，须补读论文与官方文档对账。

**处理方式**：按 guided-learn 完整流水线精读入库 `docs/research/cognitive-context/254-anthropic-agent-memory-components.md`（四层×五动作、五规律三争议五批判边界，用户限定正文 ≤4000 字，实测 3862）；补读 CL-Bench 论文、Dreams 与 Claude Code memory 官方文档、knowledge-wiki 与 dreaming cookbook、sleep-time compute 共 7 个在用或锚点信源；独立 Checker 多轮对账（K 表共 137 行含 Phase 5 增量，改正全部落地）；配套原型 `assets/agent_memory_lab.py`（四机制、D1–D4 破坏实验、`--count` 字数门）；archify 图 `amc--five-dreams`；8 张信源原图（页面仅载 © 2026 Anthropic PBC、无开放许可，经用户「保留信源优质图」指令授权入库，仅原文图 4 含半透明像素烘底）；登记面同步（readme/knowledge-map/CHANGELOG/mermaid README/source-figures README/本文件）。

**后续防范**：厂商自述评测的引用须保留「谁运行、几次、几题」的限定（图上标注的运行次数只能从图读出，须先转录入快照再引）；字数硬门下起草即按章分预算，对账改正与四测补阙会回涨 100–250 字；原图提及同一测试的数字时须核明题集与任务归属。

**同类问题影响**：后续精读厂商工程博客类材料沿用「补读论文/官方文档对账 + 原图图内文字转录入快照」；下一篇精读编号 255、Issue 编号 I-254 起。

**处理注意事项**：archify 图修改须回 `.mmd` 文本源重走管线，勿手改 HTML；原型行号速查表在原型改动后须重算。

<a id="I-254"></a>
## I-254：013 沉淀轴吸收 Anthropic Agent 记忆精读（254）

- **问题描述**：013 蓝图的巩固回路（I-195）只设计了管道三件套（trigger/consumer/watermark），消费端「跑的时候做什么」无内容型参照；多消费者并发写记忆对象的写入拓扑、纠错对账源与沉淀判据缺厂商实证参照。
- **表因根因**：无（方案增强）。评估按 I-252 先例先分「已有/增量」：四层档位（§6.1）、常驻层预算（§4.3）、管道三件套（§8.2）、冲突裁决（§8.4）与安全时序（§5.5）均已覆盖，不重复吸收；增量集中在消费端设计面。
- **处理方式**：四处补入（§8.2 消费端五动作类型学＋三条写入纪律；§8.3 salience 行为判据；§4.3 降级而非截断形态；§8.5 指令面人工进化实例与 steering 引导原则），全部限定词随行；拟稿经独立对抗核验一轮，9 处表述按核验意见收紧（删「不可变」「同一评分表」「而非静默丢尾」等无据或易误读表述，补「笔记未载分别检验」「超出部分启动时不载」「每柱 1–3 次运行」）。未采纳：254 入 §11.4 范本矩阵（博客非可运行系统）、16+4 映射表加行（无本仓代码对应）、成本数字入 §6.1 预算带（口径不同语料）。评审轮修 5 处：as-of 戳同步 2026-11-08；纪律③「同一口径」改「确认先于生效」家族并标注「先评审」为本文引申；§8.3 互补切法改为 salience 管写入判据、CE2 时间权重与重要性管迁移判据；§8.5 补三项同改同评限定；「## 参考」补 L. Martin IEEE 条目（2026-11-08 访问）。
- **后续防范**：厂商博客类证据入设计 SSOT 时沿用「先分已有/增量 → 拟稿对抗核验 → 限定词随行 → 未采纳项显式登记」四步；「厂商自述」与「各一局/单例」类限定不得在转写中丢失。
- **同类问题影响**：后续其他精读反哺 013 时沿用本条四步；I-195 消费者实现时以 §8.2 三条写入纪律为验收判据。
<a id="I-255"></a>

## I-255：claude-code-harness 系列：片头空白压到约 1s、配音 atempo 提速 1.25×

- **问题描述**：`claude-code-harness`（20 集）每集第 18s 到第 23s 之间有约 5s 空白（系列片头口播 18s 收声，正文第一句 23.5s 才起）；正文配音语速偏慢，用户要求提到当前 1.25×。
- **表因 / 根因**：①`timing.json leadInSec=23.5` 是按片头动画 hold 到 691 帧定的，口播收声后还要定格约 5s。②story 档句间停顿固定（0.32s/句 + 0.9s/幕），语速由 TTS 合成决定，片头与正文同为 df=1.0，实测逐字语速接近（273 vs 266 字/分）。
- **处理方式**：①20 集 `timing.json leadInSec` 23.5→18.7（实测收声 17.98s、正文起声 19.02s，间隔 1.03s；片头组件只依赖 `INTRO_FRAMES` 派生的交棒渐出，不改 `series-intro.tsx`，26 路径孪生门与旧系列五集不受影响）。②提速走 atempo 后处理而非 `duration_factor` 重合成（后者 20 集重录约 10h+、df=0.8 超出文档推荐区间且需逐集听审句尾英文缺陷）：新增 `apps/negentropy-influence/scripts/tempo_audio.py`，以 tts-store raw take 为恒定源、Remotion 自带 ffmpeg `atempo=1.25`、幂等、raw 缺失拒绝覆盖、回写 manifest `durationSec`（TS 与 Python 两侧 timeline 自动一致），速率 SSOT 为各集 `timing.json narrationTempo`，`--check` 为渲染前门。③预算窗按提速后重标定：`chars_per_min` 254→318、`target_minutes` [4.4, 5.6]→[3.5, 4.7]（20 集离线投影总长 3.86–4.34 分全落窗）；各集 README/planning/storyboard 同步现行态。
- **验证（ch01）**：`tts --plan` 零待合成后纯缓存恢复；tempo 语音 242.7s→197.4s（含每句固定 ≈57ms 编码填充，内容本身严格 1.25×）；`--check` 绿且二次运行全跳过；`check --check-scenes` 估算 4.2/实测 4.0 分落窗；QA 全幕内容带/beat 头/尾幕渐黑 FAIL 0 WARN 0；tsc 通过；脚本 16 项单测通过；`check_twin_files` 26 份一致。
- **后续防范**：`tts` 复跑或新 worktree 恢复会带回 1.0× raw，须在 `tts` 后重跑 `tempo_audio.py`（各集 README 流水线已固化，`--check` 兜底）；`tts.py` 缺 store 条目时会把已加速文件按 raw digest 回填进 store 顶替 raw（此后恢复 1.0× 拿到的是加速音频且 `--check` 从污染源自洽判绿），而 `--plan` 命中句不查 store、探测不到缺档，故 store 缺档时禁跑非 `--plan` 的 `tts`（评审轮核验修正：原「先 `--plan` 确认零待合成」缓解无效）；`tts` 非 `--plan` 运行硬要求服务 `/health`，纯缓存恢复可用只应答 `/health` 的桩（`/synthesize` 一律 503，仅为过健康门，用后即停）。
- **收口（2026-11-08 全量）**：ch02–ch20 以批处理驱动脚本串行执行 tempo→check/tsc→草渲→QA 三门→间隔量化→接触表→终渲，19 集全部一次过零 FAIL：成片时长 3:51.30–4:19.46（投影 3.86–4.34 分内）、间隔 1.014–1.061s、QA 全 FAIL 0；20 张接触表（每幕中点+末句收声帧）经三个只读子代理按固定判据评审 18 张 + 主代理亲验 2 张与存疑帧连帧复核（ch12 P1 end 为设计内镜头推近），无截断/叠压/空帧。交付：`deliver --root ~/Documents/video` 归档 ch01 v4、其余 19 集 v2（旧版原样保留）。
- **评审修复轮（2026-11-08）**：9 条 findings 全修：mutagen 异常归一 TempoError（`--check` 增缺 mp3 的 FAIL 行，补 1 用例共 17 项全绿）；真 ffmpeg 用例容差对齐 RAW_TOL、补过零率主频断言守住保音高；docstring 撤「随时可恢复 1.0×」改写 store 缺档前置（见后续防范修正）；19 集 planning 片头段 23.5→18.7（ch01 补沿革括注、ch04/06/17 §四 补提速前存档口径括注）；ch01 README 删误插「v3 」前缀；ch03 README 状态行补 v2 交付记录（制作明细标注存量陈旧）；intro README leadInSec 条限定旧五集分档、取值下限改 0.4s+18.08s≈18.5s 公式口径。
- **同类问题影响**：19 集均无 archify 资产（零建图），playbackRate 区间风险本轮不适用；后续新集沿用「tts 后必跑 tempo_audio.py + --check」流水线。`tts.tempo` 一等配置键没有做，vibe-video 收编时沿用 `timing.json narrationTempo`。
- **实现归属（2026-12-26）**：上文的提速实现已归 vibe-video 一处（该仓 I-144，2026-12-04 收编），本仓 `scripts/tempo_audio.py` 只剩转发，17 项单测随实现撤掉；各集命令不变，要改提速去 vibe-video，经过见 [I-268](#I-268)。

<a id="I-256"></a>

## I-256：claude-code-harness ep01《Agent Loop》逐字稿、分镜与策划案公理化重构与声画咬合

- **问题描述**：claude-code-harness 系列第 1 集原逐字稿存在生造词与网络黑话（“牛马”、“一件家什”等）、核心解说不充分、部分比喻与数据突兀跳跃；分镜表动效与逐字稿出现画音脱节；视频顶部章节进度条标题过于文学化缺乏技术实体。
- **表因 / 根因**：文案起草时偏重单点实验碎片的转述，未构建自前向后、不借外部知识的完备公理化推演体系；且未将口播、分镜与底层 Remotion React 物理机件（LoopRing、P0ColdOpen ~ P5CoreAndRim）做视听一体化协同。
- **处理方式**：①逐字稿（`narration.md`）：全面公理化重构（P0 行动瓶颈与 Harness 定义 → P1 30 行 5 步循环与分工公理 → P2 清单走查因果验证 → P3 流式时序矛盾、出警比喻与消融实证 → P4 1700 行 query.ts 生产对照与保险丝哲学 → P5 系统规律升华与下期专业工具体系）；②进度条标题重塑：字数工整（8~9 字符），1920 宽安全留白 13%~56%，零截断；③分镜表（`storyboard.md`）全量同步：25 镜与口播逐句咬合，彻底清洗旧意象；④策划案（`planning.md`）同步最新 1.25× 语速规格与公理体系；⑤配音台本（`narration.cues.toml`）`say` 表演标点 100% 对齐；⑥管线全量编译（`build_narration.py`）与内容门质检（`check_script.py`，57 句 25 镜 `FAIL 0 WARN 0`）。
- **后续防范**：视频脚本创作必须坚持“逐字稿、分镜表、策划案三位一体”协同，口播词位必须与画面机件产生明确投影；严禁使用网络黑话与方言生造词。
- **同类问题影响**：后续 ep02~ep20 若有类似逻辑重构，沿用本次建立的公理化推演框架与声画咬合规范。

<a id="I-257"></a>

## I-257：OpenViking 本地 Ollama 迁移观察期检查：vlm 记忆抽取质量验收（到期 2026-11-13）

- **问题描述**：OpenViking 三模型槽（embedding / query_planner / vlm）已于 2026-11-10 晚从云端 LiteLLM 网关迁移到本机 Ollama（vlm 槽为 4B 档 `qwen3-vl:4b-instruct-q4_K_M`），vlm 承担记忆抽取（tool-calling 重负载，2026-11-11 实测抽取 prompt 最高 16091 tokens）、工作记忆压缩与语义工件生成，需以三天真实使用数据确认 4B 档抽取质量达标，达标后方可收口迁移。
- **表因 / 根因**：OpenViking 官方 setup wizard 对 vlm 槽推荐 9B 起、4B 仅为预设下限；本地小模型做结构化记忆抽取的输出形态可靠性是上游已知风险（volcengine/OpenViking#605，llama3.1 复现后 PR #618 修 parser，但生成质量仍取决于模型能力），单次手测通过不能代表持续负载下的稳定性。2026-11-11 观察期提前破线（迁移后累计 `Memory extraction failed` 12 次、`retry_vlm` 728 次），实测根因不是抽取质量而是超时：16k prompt 在 qwen3-vl（llamacpp runner，SWA/hybrid 结构致 KV 缓存频繁失效全量重算）上预填吞吐 260→139 tok/s 随上下文递减，仅预填充即 ~115s，撞穿 litellm `vlm.timeout=120`；超时重试再把同一巨型 prompt 重新排队，`NUM_PARALLEL=1` 下堵塞后续全部请求（人工探测 curl / ollama run 均被堵 3 分钟以上），队列排空后模型原生调用实测正常。
- **处理方式**：2026-11-11 已执行处置：`~/.openviking/ov.conf` 的 `vlm.timeout` 120→300（改前备份 `ov.conf.bak-20261111-timeout120`），`launchctl kickstart` 重启后零新增失败、在飞 16k 抽取在 300s 预算内正常运行，计数与根因已回写 [#1246](https://github.com/ThreeFish-AI/negentropy/issues/1246)。11-13 复查口径更新：若 300s 后仍新增 failed，下一步是压抽取 prompt 长度上限或换更快 runner；原「升档 `qwen3-vl:8b-instruct-q4_K_M`」预案针对质量不足场景（Q4 驻留 ~7GB，空闲时段 `ollama pull` 后改 `vlm.model` 再重启），预填充更慢，不解决超时。到期计数命令不变：`grep -c "Memory extraction failed" ~/.openviking/logs/server.log` 与 `grep -c "retry_vlm" ~/.openviking/logs/server.log`，只统计 2026-11-10 23:00 之后新增；新增 ≈ 0 → 观察通过，回写结果并关闭本条。
- **后续防范**：本地小模型承接结构化抽取类任务，上线后必须挂日志观察期以计数验收，禁止仅凭单次手测即判定就绪；升降档路径与内存红线（单模型 Q4 ≤6GB、三模型峰值 ≤8GB，24GB 统一内存）预先写入方案再动。vlm 失败先分诊「超时 or 质量」再选预案（升大模型只治质量不治超时）；重启 `ai.openviking.server` 前先 `lsof -nP -iTCP:18790 -sTCP:LISTEN` 查孤儿 gateway——kickstart 时在飞重试可让 vikingbot gateway 子进程逃逸成孤儿，占住 18790 令 KeepAlive 重拉循环内每个新实例报 `port 18790 is already in use` 退出（exit 1、1933 失联），`kill` 孤儿（对 TERM 无响应需 -9）后下一轮重拉自愈。
- **生命周期**：GitHub Issue [#1246](https://github.com/ThreeFish-AI/negentropy/issues/1246)（`chore` 标签）；执行结果与关闭状态以 Issue 为准，本条仅承载经验沉淀面，Issue 关闭后如有可沉淀经验在此增量更新。
- **同类问题影响**：今后 OpenViking 模型槽位调整沿用「选型在线核验 → 配置迁移 → reindex 重建 → 日志观察期 → 升降档」闭环；完整方案与执行实录见 OpenViking `viking://user/default/resources/openviking/ollama-local-migration-plan.md`，到期提醒挂云 routine trig_01D3A7RP4pr6vubVuFBhrZPB（2026-11-13 10:00 Asia/Shanghai）。
- **2026-11-12 增量**：观察期中止——11-11 22:2x 观察对象换为 `qwen3.5:2b-q4_K_M`、11-12 换 `qwen3:4b-instruct-2507-q4_K_M`（max_tokens 6144/timeout 900，零失败但单任务 15-30 分钟），当日 11:5x 用户裁决冻结（`launchctl bootout` + `AUTO_CAPTURE=0`）；11-13 到期检查按 [#1246](https://github.com/ThreeFish-AI/negentropy/issues/1246) 最新评论口径处置，全程治理与冻结依据沉淀于 [I-259](#I-259)。
- **2026-11-13 终态**：切云上线（[I-260](#I-260)），vlm/embedding 槽云端运行、planner 保持本地，本机 GPU 归零；`AUTO_CAPTURE=1` + semantic 模式恢复，冻结期防御解除，观察期正式终结——「本地化观察」目标被「云端运行」取代，到期检查随之关闭。

<a id="I-258"></a>

## I-258：OpenViking 迁移备份件清理：旧 1536 维向量库与旧网关配置（到期 2026-11-17）

- **问题描述**：2026-11-10 迁移时留有两个备份件：`~/.openviking/data/vectordb/context.bak-1536d-20261110`（旧 1536 维向量库，62MB）与 `~/.openviking/ov.conf.bak-20261110-ollama`（旧云端网关配置），需在迁移满一周且确认稳定后清理释放，在此之前保留作为回滚保险。
- **表因 / 根因**：embedding 从 `text-embedding-3-small`（1536 维）换 `qwen3-embedding:0.6b`（1024 维）触发 `EmbeddingRebuildRequiredError`，源码无开关可绕过（`allow_metadata_override` 仅救同维换模型）、`ov reindex` 又依赖 server 起不来，只能先 `mv` 旧向量库备份再让 server 新建空库后全量 reindex（4925 条零失败）；备份件因此必须保留至观察期满，不可即用即删。
- **处理方式**：前置确认过去一周 `ov find` 中文检索正常、server 无维度/向量相关报错后，执行 `rm -rf ~/.openviking/data/vectordb/context.bak-1536d-20261110 ~/.openviking/ov.conf.bak-20261110-ollama` 并回写结果；若期间出现任何检索异常，先暂停清理交由排查，异常根因处置后再评估。
- **后续防范**：向量库 schema/维度变更类迁移统一遵循「备份 → 重建 → 观察期 → 到期清理」节奏，清理动作挂到期提醒并回写台账收口，防止备份件无限期堆积或被误提前删除。
- **生命周期**：GitHub Issue [#1247](https://github.com/ThreeFish-AI/negentropy/issues/1247)（`chore` 标签）；执行结果与关闭状态以 Issue 为准，本条仅承载经验沉淀面，Issue 关闭后如有可沉淀经验在此增量更新。
- **同类问题影响**：所有 SSOT 库结构变更（维度迁移、schema 演进）同样适用该节奏；到期事项备案见 OpenViking `viking://user/default/resources/openviking/notes/ollama-migration-followups.md`，到期提醒挂云 routine trig_01GFgxE8iX2a6kY6DNbeUuU1（2026-11-17 10:00 Asia/Shanghai）。

<a id="I-259"></a>

## I-259：OpenViking vlm 槽本地轻量化全程：三代模型切换、输出帽耦合根因、到达率死局与用户裁决冻结

- **问题描述**：OpenViking 三槽本地化（I-257）后 vlm 抽取在 MacBook Air M4 24GB（无风扇）上持续 GPU 满载致整机卡顿；2026-11-12 晨 192 条积压、任务面板大面积 failed/pending，用户最终裁决冻结服务待云端方案（见 [I-260](#I-260)）。
- **表因 / 根因**：多层叠加——①「到达率 > 服务率」死局：keyword 模式到达 ~100 条/天 vs 本地 4b 串行 15-30 分钟/条（积压 2-4 天）；② 多模态模型文本预算 = num_ctx/2（Ollama 给视觉预留，284 次/日截断全 `limit=8194` 铁证，prompt 中位 19.3k（五路调研全量日志口径，与 I-257 晨间诊断样本的最高 16091 属不同统计面，解冻后对账）被静默截掉 ~60% 尾部）；③ 输出帽与输入修复耦合：截断修复后 19-33k 输入合法产出 4-6k+ token 抽取结果，max_tokens 1024→2560→4096 三次顶帽全部伪装成 `parse_error`（`finish_reason=length` → ast 解析失败 → 4 轮修复迭代全撞同一顶帽）；④ 嵌套重试最坏 12 连发（内层 RetryVLM×3 × 外层 Phase2×4，TimeoutError 必重试）放大 GPU 占用；⑤ 热墙：持续 decode 仅 11-12 tok/s（冷机 28-32），无风扇机的物理天花板，换模型只能在「卡得久一点」与「卡得短一点」之间滑动；⑥ 机制面死路实证：nice/taskpolicy 治不了 GPU 争抢（d-inference #1116 最小复现）、macOS 无 per-process GPU cap、M4 无 ANE 路。
- **处理方式**：三代模型切换（`qwen3-vl:4b`→`qwen3.5:2b-q4_K_M` 1.9GB 线性注意力→`qwen3:4b-instruct-2507-q4_K_M` 2.5GB 质量地板）+ 配置卫生包（retries 1、双并发 1、`ollama_chat/` 前缀走原生 tools、num_ctx 65536→32768、max_tokens 6144、timeout 900、agent_evolution off、prefetch topn 3、客户端 `AUTO_CAPTURE=0`/`CAPTURE_TOOL_MAX_CHARS=50000`）。终态 4b 输出质量过关（合法 python 抽取、零 parse_error）但积压消化 2-4 天不可接受，用户裁决 `launchctl bootout` 冻结；另诊断出 45% 卡点根因=语义摘要与抽取共用单槽 vlm 车道的优先级倒置饿死（Semantic 队列当日完成数 0）。
- **后续防范**：实测值永远优先于子代理估算（max_tokens 1024 覆盖了当日已有实测 1600-1800 的记录，白烧 19 个任务）；改输入侧约束必须同步重估输出侧（截断修复 ↔ 输出帽耦合）；统计日志必须行首时间戳锚定——无前缀 traceback 行字典序恒大于时间戳串会混进任意时间窗、`1[0-9]:` 类正则会吞 10 点整段（同一陷阱踩 4 次，行数差分法免疫）；`memory.extraction_enabled=false` 在 Phase 2 运行时读取 = 在途任务完成但不抽取 = 静默丢 192 条记忆，不可作暂停手段；安全暂停 = 客户端 `AUTO_CAPTURE=0` + 停服，可逆停牌手术 = queue.db `pending→failed`（队列重启恢复仅从 queue.db 快照重建、task json 非独立重排源，源码已验证、未执行）；带 runner 级 options 的探测请求会驱逐重建生产 runner。
- **生命周期**：GitHub Issue [#1246](https://github.com/ThreeFish-AI/negentropy/issues/1246)（含 3 条评论承载全部时间线与基线变更）；完整调研（五路 workflow 56 万 token 证据链：模型盘点/runner/机制面/云混合量化等）与执行实录见 OpenViking `viking://user/default/resources/openviking/notes/2026-11-11-lighter-local-inference-research.md`（OV 服务冻结中，恢复后补写云端评估与 GLM 实证节）。
- **同类问题影响**：无风扇 Apple Silicon 承接持续 LLM 推理（记忆抽取/批量摘要）前先算「吞吐 × 热墙」账；GPU 争抢无软件优先级解，唯一零卡顿本地方案是 CPU-only（同质量 4-5 倍时长）；OV 队列无优先级/无闲时窗口，重负载与交互式任务（导入摘要）共享单槽必饿死后者。

<a id="I-260"></a>

## I-260：OV 云端 vlm 供应商现价评估与 GLM 免费档实证否决（终选公司平台 production 并于 11-13 执行上线，210 条排水 100% 挽回）

- **问题描述**：vlm 槽去云选型——识别「便宜且保证效果」的云端 API 并实证智谱 GLM-4.7-Flash「免费不限量」传闻是否可用。
- **表因 / 根因**：云成本必须按迭代重发计——单任务全链路 ~80k input（20k prompt × 4-6 轮 ReAct 迭代重发；本地 llama.cpp 有 KV 前缀复用近乎免费、云端每调用全量计费）而非单轮 20k；云端时代 7.3 天烧穿 llms.as-in.io 配额（13.8M input/天）的真相即此，单轮口径会低估 4-5 倍。
- **处理方式**：2026-11-12 两路官方页实核 10 档现价（用量底数：常规日 ~100 条 = 8M in/0.45M out）：**qwen-flash ¥0.15/¥1.5 → 常规日 ¥1.9**（缓存命中再省 90%、同源质量必过线，外部市场主推）、doubao-seed-2.0-mini 低优 ¥1.25/天、GLM-4.7-Flash/GLM-4.6V-Flash 免费档、Together Qwen3.5-9B $0.17/$0.25（IFEval 91.5 + VLM 恢复视觉）、Haiku 5.5 $0.10/$0.50（cache read $0.01、官方定位即抽取）。**GLM 免费档实证否决**：11 次真实调用 0 成功——老代免费档（4.5/4/4v/4.1v）`1309` 与已到期的 GLM Coding Plan 硬绑（顺带发现该账户套餐已过期），现行档（4.7/4.6v）全量瞬拒 `1305`（高峰挤兑与过期套餐降权不可区分），免费 ≠ 可用。
- **后续防范**：免费档选型必须真实调用验证——定价页「免费」与账户实际可用是两回事，套餐/权益等级会叠加门槛（限速数字仅控制台登录态可见）；云按量付费无配额焦虑（原网关烧穿的配额按市价仅值 ~¥14）；GLM 错峰复测留翻案窗口（22:00 后同 key 重跑实证组，若通过可作夜跑批处理专用档）。
- **生命周期**：待办挂 [#1246](https://github.com/ThreeFish-AI/negentropy/issues/1246)。终选（2026-11-12 晚，公司 platform-llm 实核后）改走平台 production 个人 key（testing $30/月硬限已被 OV 打爆 112% 停用；production $100/天/$3,000/月软限）：vlm 槽 gpt-5-nano（稳健起步 gpt-6-luna，$0.05/$0.40/$0.005 vs $0.10/$0.50/$0.01）、embedding 槽保持本地 qwen3-embedding:0.6b（回云 3-small 须过 I-258 维度迁移，收益仅 ~$0.02/天暂不值），Semantic ≈$2.0/天、Keyword ≈$0.6/天，完整比价见 [014 精读 §16](../research/cognitive-context/014-openviking.md)；外部百炼/豆包（qwen-flash ¥1.9/天）降为无平台 key 时的备选，接入方式不变（ov.conf vlm 槽一个配置块切换 + 18790 预检 kickstart）；回滚锚点 `ov.conf.bak-20261111-2b` 系列沿用。
- **同类问题影响**：OV 后续任何槽位上云沿用「迭代重发成本模型 → 官方页实核 → 真实调用实证」三步；报告类交付禁以子代理估算替代实测（GLM 案例中官方文档面全绿、实测一票否决）。
- **2026-11-13 执行终态**：选型落地——vlm 槽 `openai/gpt-5-nano`（用户裁定直接用 nano，跳过 luna 稳健起步）、embedding 槽回迁云端 `text-embedding-3-small`@1536（用户指示覆盖「留本地」预判，I-258 迁移流程走通：mv 旧 1024 维库备份 → 新库全量 reindex）、planner 保持本地 752M；全天实际花费 $1.30（210 条排水 + 四轮重投 + 三轮 reindex），远低于 $3/天预算线。
- **gpt-5 系配置三坑**（ov.conf 槽位，均已实测固化）：① `temperature` 必须为 1——OV base 层缺省 0.0 且恒发送（`models/vlm/base.py:73`），litellm 客户端对 gpt-5 系直接抛 UnsupportedParamsError；② `max_tokens` 可用——litellm 自动翻译为 `max_completion_tokens`（网关直传裸 max_tokens 会 400）；③ `extra_request_body.reasoning_effort: "none"` 必须显式——nano 是 reasoning 模型，不关思考则小 max_tokens 预算下思考吃光输出、content 为空，OV 解析必败（语义对齐旧 ollama `think:false`）。
- **失败重投方法**（v0.5.3 无 retry_archive、retry_archive 为上游 Unreleased）：Phase 1 已归档的 session 直接重发 commit 会因 `no_messages` 幂等跳过；正确做法＝把 `history/archive_NNN/messages.jsonl` 逐条经 `POST /sessions/{sid}/messages` 灌回活动区（保留 role/parts/peer_id/created_at/turn_id 等原字段）→ 再发 `POST /sessions/{sid}/commit`。存量 210 条首轮 175 成功（83%），35 条 parse_error 全部来自同一父会话的 subagent 会话（nano 对受限 DSL——仅 `sdk.create_*/set_*` 赋值与调用——遵循不足，4 轮迭代纠不回）；四轮重投后 210/210 = 100%，证明 parse_error 属采样运气而非能力死局（2 条顽固例第 4 轮通过）。
- **Azure 3-small 限速与防御**：`embedding.dense.max_concurrent` 缺省 10，对 Azure East US 2 档位触发 `429 RateLimitReached`（仅大批量 reindex 场景，日常个位数调用零触发）；已固化 `max_concurrent=1` + `max_retries=6`（429 指数退避 5s→120s，容忍窗 ~4.5 分钟）+ 每晚 22:10 launchd 差量 reindex 自愈（`ai.openviking.reindex-nightly`，幂等、只补失败差量）。预算看门狗（`ai.openviking.budget-watchdog`，10 分钟周期）读本机 usage_audit 按牌价计费：≥$2.5 macOS 通知预警、≥$5 自动 bootout 停服并清 18790 孤儿网关、未知云模型按 $10/M 高位警示防漂移到贵模型。
- **运维坑复现**：18790 孤儿网关在 bootout→bootstrap 循环中复现两次（kickstart 逃逸子进程占端口），每次启动前须 `lsof -nP -tiTCP:18790 -sTCP:LISTEN` 预检并 `kill -9`；`ov reindex` 全树 `viking://` 会超 CLI 等待窗（服务端异步继续），按子树分批或只看 `ov task list` 即可。执行实录全文见 OpenViking 笔记 `viking://user/default/resources/openviking/notes/2026-11-13-cloud-cutover-execution.md`。

<a id="I-261"></a>
## I-261：Slack「AI in Slack」精读：文档站 .md 导出缺代码块、返工行号错位与题面内嵌答案前提

- **问题描述**：256 号精读（[256-slack-ai-in-slack.md](../research/agent-infra/256-slack-ai-in-slack.md)）处理 32 页文档站材料时连续遇到四类问题：①同一页的 `.md` 导出比 HTML 正文内容少；②多轮返工后 Checker 回执出现三对重复行；③一道学通题闭卷即被答出；④用户给定 5000 字门下，模板固定件与内容争字数。
- **表因根因**：①`.md` 导出通道对含大段代码的页不给代码块，HTML 正文才是超集（实测 Agentforce 页 HTML 独有 1489 词、MCP 样例页 253 词，差额以代码标识符为主）；②返工表的 K 号由作者手填，三处对错了回执行号，Checker 照号覆盖了无关行；③题面直接点名「没有状态调用、没订阅停止事件」，把答案依赖的机制前提写进了题面；④草稿一度到 6616 字，压缩八轮才回到上限内，每次补阙都要另找地方抵扣。
- **处理方式**：①以 HTML 正文逐页拼接为 S0 快照，`.md` 只作阅读辅助；②按原判定把行搬回正确位置，被覆盖的两行与拆分后的新句交 Checker 重判；③该题三道改写为中性题面并补做一次闭卷；④按「先改事实错误、再补外行卡点、最后压非机制细节」的顺序处理，每轮改动重算字数，终稿 4893 字。
- **后续防范**：文档站类材料先用 `.md` 与 HTML 做词数比对再定快照通道；返工表派发前逐行核对句子与回执现行行一致；含场景描述的题面先做闭卷对照再入题库；用户给定上限不超过 5000 字时，草稿预算再压低一档，留给返工与四测补阙。
- **同类问题影响**：后续文档站、产品手册类材料的精读按①②处置；四测命题仍按 guided-learn 现行闭卷对照规约执行；规约层面的改进点已登记进 guided-learn 的 RSI 账本（`.temp/rsi/guided-learn/backlog.md`，RSI-20261129 起）排队。

<a id="I-262"></a>

## I-262：MoneyPrinterTurbo 精读入库（257）

- **问题描述**：视频与动效生产组只有一篇工具全景调研（160），缺少对「主题进、成片出」这类自动短视频流水线的机制底稿；MoneyPrinterTurbo 是该类工具里关注度很高的开源实现（约 14.6 万星标，README 自述四种用法，所钉提交有 297 个测试文件、2,466 个测试函数）。
- **表因 / 根因**：材料是约 13 万行的代码库，核心逻辑分散在任务编排、文案、配音、素材、合成五个模块，外围还有数十家厂商适配；只读 README 会把「一键生成」讲成黑盒，只读个别模块又会漏掉「配音时长决定下游取数」这条主线。
- **处理方式**：按 guided-learn 流水线精读入库 `docs/research/video-production/257-moneyprinterturbo.md`：钉 commit `86f89116f` 全量通读（Mentor 亲读主干，七个通读子代理分读配音、素材、文案、厂商适配、编排配置、入口文档、测试契约，断言带文件行号并抽核）；两位独立 Checker 分两批对账 113 行，返工行经复判全部判完整（回执 116 行：113 行现行、2 行实测拆出、1 行删除保留原号）；增量 Checker 核对 24 行外行补阙与实测叙述；外行四测由 LLM 代理出闸（读懂、学通第 2 轮通过，看会、听知第 1 轮通过）；配套纯标准库原型与九项破坏实验（正文报告五项）；archify 流水线总览图 1 张、仓库界面截图 2 张；登记面同步（readme、knowledge-map、CHANGELOG、source-figures README、mermaid README）。
- **后续防范**：① 代码库类材料用「行号 + 期望子串」的标记法从快照逐字节抽摘录并预跑门禁，Checker 手转写的摘录有 31 行门禁不中，换成生成器的字节保真摘录后归零；② 修正要对到源码的分支级，改写过的行一律重判：本轮两处「修过头」（里程碑只在一次出一条成片时成立；Whisper 校正在听写时间不够分给全部文案行时整份保留原听写）都是复判才抓出；③ `min`、条件表达式写成白话时逐支核对（`min(片段上限, 素材时长 ÷ 速度)` 只有素材时长一支除以速度）；④ 待核行出处定位至多 3 个锚点，长句按分句拆行；⑤ 实测数字在成稿定稿前对现行产物逐项复核（草稿带入一处原型早期版本的旧值 5.91 秒，现行产物为 5.59 秒）；⑥ 首个「实际运行日志」标注要说明数字来自原型与玩具数据；⑦ 复述题按整句 `grep -F` 判照读，LLM 代理会整句搬用白话主线；⑧ 「大模型只写文案与搜索词」须限定在做视频主流程，发布环节另有生成标题与话题标签的调用；⑨ 压字数只压导引句与重复措辞，事实句一句不删（本轮曾压掉三句事实，定稿前对照基线逐句核对后恢复），不含数字的事实句被删时保真门禁不会报，须人工核对；⑩ 笔记编号与 Issue 编号在推送前重查远程分支：并行会话从同一基线各自取号会撞号（本例与先推送的分支 `guided-learn-slack-ai` 同取 256 / I-261，后推送者改为 257 / I-262）。
- **同类问题影响**：后续精读代码库类材料沿用「Mentor 亲读主干 + 子代理分读外围 + 标记法抽摘录预检 + 改写行重判」；下一篇精读编号 261、Issue 编号 I-265 起，以推送前远程最大号为准。
- **处理注意事项**：archify 图改动回 `.mmd` 与 candidate JSON 重走 finalize（旧回执先挪走）；原型行号速查表在原型改动后须重算；理论锚点优先取到全文或摘要页（本例 Dijkstra 取 EWD 档案、Crash-Only 取 USENIX 页），只有书目记录的不用来支撑内容性论断。

<a id="I-263"></a>

## I-263：SkillCycle 精读入库（258）

**问题描述**：自进化与工具组缺少对「技能库怎样随模型一起修订」这一课题的一手论文精读；SkillCycle（arXiv:2610.09430v1）给出同权重师生概率差定位、冻结学生上的成对验证两道闸与交替冻结的完整机制。

**表因根因**：论文把代码、配置、技能库都写成「将发布」，没有官方实现可对照；头条成绩取自训练侧开发面板、基线数字取自另一篇论文，直接转述会把非同场比较讲成「超过 SOTA」；信源图 6 是分页 SVG，只嵌第 1 页时图注与图面对不上；正文题名与 arXiv 摘要页题名不一致；待核表的候选抽取只收带数字或比较级的句子，表格条件列、读法列与设计规格表这类判断句整批漏登。

**处理方式**：按 guided-learn 完整流水线精读入库 [258-skillcycle.md](../research/self-evolution/258-skillcycle.md)（五条规律、两争议、五条没有证明的事；补读 OPID、Skill0、Skill0.5、Skill1、WebShop、ALFWorld）。Phase 4 对账全绿后另派独立审计（四镜头找未核事实、错引、图文不符、原型数字不符，再逐条对抗核验），40 条候选里约 25 条已在三轮 Checker 返工中先行改正，其余有效项全部落改，其中待核表漏登约 30 句（6 处有事实问题）；八批独立 Checker 对账 144 行、Phase 5 增量核对 36 行。配套原型 `assets/skillcycle_lab.py`（五次破坏实验）、archify 图 `skillcycle--gates`、信源原图 3 张（图 6 两页）。成文精修：三镜头诊断 69 条、逐条对抗核验 61 条成立、落改 34 条；盲评 3 章六票全偏好成稿；外行四测 9 题通过 6 题，3 题记已知局限。登记面同步（readme、knowledge-map、CHANGELOG、mermaid README、source-figures README、本文件）。

**后续防范**：
- 对账门禁只核已登记的行，COUNTS 全绿不等于全稿已核：交 Phase 5 前对表格每个单元格、开篇三块与使用边界章做一次覆盖对账，或另派一轮独立审计。
- 多页信源图两页一起入文，或图注写明只嵌第几页；图注里出现的数字与符号要对着放大后的图面核（图 6 的三条证据读数是两正一负，「带增益」写错）。
- 独立审计与诊断的发现先逐条对照当前成稿再动手：审计对象多是快照，其中相当一部分已在返工里改过。
- 精读编号与 Issue 编号在提交前对远端分支重查一次（`git ls-tree origin/<分支> docs/research` 与各分支的 issue.md），不能只看基线分支。
- 字数硬门下起草要给精修与四测补阙留出余量；补阙优先靠删重复例证与原型细节腾字，不删作者自述的负面结果。
- 预测题的新输入若取决于「采样留下哪些个体」，文档原则上给不出方向，命题时应换成可由成稿数字推出的变式。

**同类问题影响**：后续精读在 Phase 4 对账后加一轮覆盖审计；下一篇精读编号与 Issue 编号以合并时仓内最大号为准（当前在途分支已占 255、256、257 与 I-261、I-262）。

**处理注意事项**：A/B 盲评的版本映射要由脚本写进回执再读回（本次映射字段写反，首读得到「两位判官都偏好草稿」的假象，靠判官理由里的原文引述才更正）；lab 归档先移动再清理（本次一条命令顺序写反，第 1 轮作答文件靠工作流日志恢复）；改动门禁脚本里的变量行要用单引号，双引号会让 `$L` 被提前展开成空，门禁读到不存在的文件而全绿。

<a id="I-264"></a>

## I-264：精读笔记 259（原 146，RSI Control）目录偏离固定九节模板：按 guided-learn 模板重组、校准字数门口径并改编号

- **问题描述**：[259](../research/self-evolution/259-rsi-control.md)（重组时编号 146）在 guided-learn 把精读笔记目录固化为固定九节（2026-11-12）三天后成稿，骨架仍是「三个机制各占一个 H2」的旧排法：缺「核心机制」总章、关键实证数据、使用边界（含成立条件）与文末「参考」。本篇原型 `rsi_control_lab.py` 也没有 `count` 子命令，字数门登记值 4659 出自临时口径。
- **表因 / 根因**：成稿时未按固定九节组织（原因未查证）。字数门口径没有单一事实源：各精读笔记原型各带一份 `count_words`，彼此并不一致（旧 lab 剥代码围栏、图片行、URL；254、256、258 的 lab 另分「全文件口径」与「去图片/链接/URL 口径」），本篇原型没有 `count` 子命令，登记值 4659 用的是「整文件不剥任何内容」的口径，同一篇文各口径相差 260 到 400 字。
- **处理方式**：2026-12-02 按模板重组，只动目录与编号、事实零增删：三个机制章并为 §3 的 3.1–3.3，三门裁决留 §2 编号 2.1，新增 §4 关键实证数据表与 §7.1 成立条件（只复述正文既有事实），原「四项批判边界」改挂 §7.2，文末补「参考」。独立核验 Subagent 查出新表把 57% 与 41% 标成「达成率」，对论文快照核实三数同为安装口径后改正，并同步勘误正文一处措辞。字数门按各 lab 的 count 口径复测：全文件口径 4402 → 4908、去图片/链接/URL 口径 4249 → 4754、旧 lab 口径 4387 → 4854，门 5000 均未破；原登记口径下重组后为 5134。同日因与 PR #1256 的 `146-no-second-run-pretraining-rsi.md` 同目录撞号改编号 259，`sidebar_position` 由 10 让位为 11，七处引用同步改链。
- **后续防范**：精读交付自检加两项：目录逐节对模板九节核对；字数门复测沿用登记时的同一口径并在登记处写明口径（原型缺 `count` 子命令先补再测）。拿一种口径的登记值当另一种口径的基线会误判超支，本篇各口径相差 260 到 400 字。精读分支开 PR 前对 origin 全部分支重查编号，被占即重编并全仓 grep 旧文件名清零。
- **同类问题影响**：2026-11-12 之后成稿的精读笔记都应回查目录是否符合九节；存量笔记对齐新模板时，缺位节只许复述文内既有事实，新写表格的指标名要回信源核对，不能把正文的动词短语直接当指标名。

<a id="I-265"></a>

## I-265：TradingAgents 精读入库（261）：源码数字写法、参考号 URL 前缀互串、否定性断言拆实测行、拆行顺延 K 号，与四测三项已知局限

- **问题描述**：[261](../research/agent-harness/261-tradingagents.md)（代码库类材料，用户字数上限 5000）入库时，源稿对账与成文精修各卡了一轮：成稿把源码常量写成 16384、4000，数字门报 NUMBER MISS；参考条目 [1] 用仓库首页地址，门禁把 [1] 同时映射到两条信源，REF MISS 与 REF UNANCHORED 轮流误报；「没有任何评测数字」「新版没有免责声明」两条否定性断言各只锚了两三个文件，Checker 指出撑不住；为补证据把两条待核行拆成五行，其后的 K 号整体后移，已到手的回执对不上号；首轮判定后改正过的句子，其覆盖对账的落点随之过期，5 行 LANDING MISS；成文阶段门禁报出两处裸露标签、三个模板栏目名标题与参考节空节；四测里读懂、听知的复述「难点」一条与看会的预测题未过。
- **表因 / 根因**：数字门按整词对摘录命中，源码里的千分位下划线是写法的一部分；[n] 与信源号的 URL 比对是子串匹配，仓库首页是仓库内文件地址的前缀；否定性断言靠全文检索成立，而多锚点联合定位至多 3 处锚点；待核表按行序编号，中途拆行必然后移；覆盖对账的落点逐字摘自草稿，草稿一改就失效；门禁的标签词表收了「一句话定位」「白话主线」，空节豁免只认标题恰为「参考」；答案键锚点预检按题登记，漏了逐要点核对（预测题 P1 的「答案内容不变」成稿本来没有）；读者代理复述开篇白话主线时，对其中压缩最紧的一句近似逐字复用，改文档两轮不改变。
- **处理方式**：2026-12-05 逐项处置。成稿照源码写法写 `16_384`、`4_000` 并加一句括注；[1] 钉到该信源独有的 commit 树地址；否定的部分各立实测行，前提写成可重跑的全快照检索脚本加日志，并在只读克隆上用 `git grep`、`git ls-tree` 核全树（排除 `.env*`、`credentials*` 等路径）；合并脚本按「K149 之后后移 3」的映射读三份回执；落点过期的 5 行 V 行交 Checker 重找落点；开篇两处标签去掉（栏目名移入 Callout 标题行），三个标题改成内容句，参考节标题改「参考」；预测题缺的「答案内容不变」补写后，增量 Checker 第 3 轮仍判部分，而四测派发已到 12 次上限，按规约删去该补阙、句子恢复原样；读懂、听知的复述两轮修文档后仍是照读，三项以已知局限闭合，交付总结首段逐项列明。
- **后续防范**：带数字的句子入待核表前先对源码原写法核对；信源之间 URL 有前缀关系时，参考条目先换成独有的地址；否定性断言单独成实测行并留下可重跑的检索日志；待核表定稿前不拆行，非拆不可时同步写好编号映射再去读旧回执；首轮判定后每改一句，查覆盖对账里落点落在这一句的 V 行并一并复判；答案键锚点预检按要点逐条核，预测题的新输入要能由成稿既有数字与规则定出方向；派发 Checker 时在派发说明里写明读面（不得打开被研究仓库的克隆与凭据类文件），摘录包按文件名排除凭据存储源码；读者代理的复述是否照读，用脚本量字覆盖率，不凭肉眼；增量 Checker 续接的每一轮都计入四测派发上限，补阙要一次写准，给续接实例发改动通知时要等它回执落盘后再改待核表。
- **同类问题影响**：代码库类材料的精读都会碰到源码数字写法与 URL 前缀两类门禁误报，三处门禁误报与一处判据缺口已入 RSI 账本 RSI-20261205-01 至 -04（入账未派发）。精读分支推送前除查远端编号，还要查本机其他 worktree 的同名尝试：本篇推送前，另一 worktree 里有一份同号 261 的本地提交（未推送、无 PR），用户 2026-12-05 裁定丢弃，分支已删。下一篇精读编号 262、Issue 编号 I-266 起，以推送前远程最大号为准。

<a id="I-266"></a>

## I-266：Pi 精读入库（262）：源稿对账返工四轮、编号标签与计数类论断、漏登的新鲜度句、答案键与压缩后主线失配，与四测一项已知局限

- **问题描述**：[262](../research/agent-harness/262-pi.md)（代码库类，默认字数上限 6000）入库时源稿对账走了首轮三批加四轮返工：首轮 175 行判完整 135、部分 38、不支持 2，暴露成稿的实质性错误（主循环续跑条件写成「没跑完的工具」、「只带四个工具」漏了「默认」、系统提示补丁标成推断而官方文档明写、把 Claude Sonnet 4.6 的标价说成「不是真实价目表」、「回合」一词前后指两件事、/tree 选中用户消息的行为写反）；加上 frontmatter 与图注后字数超界，几轮压缩才回到 6000 内；门禁整跑又报出编号标签（图 1、E1 至 E5、e2）当数字的 NUMBER MISS、「共 11 种」这类计数缺实测、文首版本新鲜度句漏登待核表（main 领先提交数早晚相差 85）、首轮时效格 175 行全填「是」、两对 V 行共用同一摘引；外行四测首测读懂未过（RB-1 要点 5 至 8 与压缩后的白话主线不一致，F1、F3、F6 缺落点或丢限定），补阙 16 处、两轮复测后只剩 F6 一题未过，三道同构题用尽，按已知局限闭合。
- **表因 / 根因**：frontmatter、图注与参考条目都计入机械字数，Phase 4 先压后加，没给它们留额度；组织策略排除文件名含 secret 或 credential 的文件，行数口径要重算；派发 Checker 的口径里「时效」太泛，被读成「仍然有效」，整批判是；数字重合门不区分编号标签，图号、实验编号与例子标签一律当数字，计数类论断（SessionEntry 联合类型 11 个成员）原文没写、首轮 Checker 已注明，却没有配实测日志；合成待核表只取候选正则命中的句子，文首「截至 2026-12-06，所据版本即最新发布版（main 另有 613 个未发布提交）」在候选里却被当成参考条目的尾巴漏登，而 main 领先提交数早晚就涨了 85（613 到 698）；答案键取自 Phase 1 较长的白话主线，Phase 4 为守字数界压缩成稿主线时丢了「技能和包」「能回到某一步另走一条路」「改动只追加补丁」「不靠逐次问人」，答案键锚点预检又只核到小节、没逐要点核；命题代理的变式沿用同一组答案要点，而 F6-A、F6-B 的题面只问其中一部分（一个没问项目信任的目的，一个没问扩展在哪里），grading 代理按「一个要点含多个子事实须全写对」判，两题各因题面没问到的子事实未过；增量 Checker 与 Phase 4 Checker 对同一句老话「写入价减命中价」的严格度不同（前者判条件丢失，后者判完整），成稿的写法确是简化。
- **处理方式**：2026-12-06 逐项处置。首轮 Checker 的错误逐条对照源文改正，限定词补回，术语统一为「一轮」；覆盖表要点据实测收窄并逐条登记覆盖表更正，改判不讲 2 个单元；待核表句子的边界避开编号标签，「共 11 种」另立实测行并留清点日志，「10 秒」按源码原文 ten seconds 写成「十秒」；文首新鲜度句补进待核表，用 gh api 复跑日志作实测，成稿改为「main 上另有尚未发布的提交」，不写会涨的具体数；合并脚本把首轮未返工行的时效格改为「否」；被复用的两对 V 行改摘各自的落点。四测首测后补外行补阙 16 处（出处逐字命中快照，增量 Checker 核对），主线拆成「一、二、三」三条并并入 harness 与终端，「决定有七步」拆成编号列表，WK-1-V2 的预算改 56 避开成稿自测里的 55；复测两轮，F6 的两道变式各缺一个题面没问的子事实，三道同构题用尽，按已知局限闭合，交付总结首段列明。作答由脚本从子代理转录逐字落盘，不手抄；成稿中「写入价减命中价」保持简化写法（有写入价取写入价，否则取普通输入价，差值下限 0），交付总结如实说明。
- **后续防范**：派发 Checker 时把「时效」写成可执行判据（句子含「目前、当前、最新、截至、主流」且是现状论断才判是）并要求逐句列清单；待核表的句子边界避开图号与实验编号，计数类论断单立实测行并留清点日志，句中不写会随时间涨的具体数，文首新鲜度句入表并以 gh api 复跑日志作实测；字数预算把 frontmatter、图注与参考条目先扣掉再分配；复述题的答案键随压缩后的主线同步，锚点预检逐要点核；命题代理的变式要么各带自己的要点，要么逐变式核对题面能诱导出全部要点；门禁整跑要 3 至 4 分钟，须后台跑；同一摘引被复用的 V 行在派 Checker 前先用脚本查重；增量待核表的句子只放本次新增的那一句，老句已有的判定不重判。
- **同类问题影响**：代码库类精读都会碰到编号标签与计数类论断两类数字门误报、首批 Checker 的时效误读，以及命题侧变式与答案键不匹配；四项已列入交付总结的 RSI 改进报告（尚未入账）。下一篇精读编号 263、Issue 编号 I-267 起，以推送前远程最大号为准；本篇推送前再查一次远端最大号。

<a id="I-267"></a>

## I-267：Wiki 发布改成只靠文件、不连数据库：演练和本地预览共用 `out/` 会把草稿推上线、token 会留在磁盘和钥匙串里、「不写 HOME」要量才知道、bash 3.2 吞变量名

- **问题描述**：发布 Wiki 的第一步要连主站的 PostgreSQL，库停用后整站都发不出去。改成从一个文章目录加 `docs/` 直接生成内容包（[`export_wiki_files.py`](../../apps/negentropy/scripts/export_wiki_files.py)、[`publish-wiki-pages.sh`](../../scripts/publish-wiki-pages.sh)），并要求能在一份临时克隆里跑完，克隆和临时目录之外什么都不写。下面这些坑，正常跑一遍发布都看不出来。
- **表因 / 根因**：
  1. **「不写 HOME」读代码读不出来**。第一版看着只写仓库，把 HOME 指到空目录、逐步数文件才查全：`next build` 会建遥测配置，`gh auth token` 会记设备号，`uv python find --script` 找不到解释器就当场下载一份，`pnpm install` 除了 store 还写缓存（只认 `XDG_CACHE_HOME`）和状态文件（只认 `XDG_STATE_HOME`，pnpm 12 也不收 `--cache-dir`）。其中遥测那处还被验收环境预设的 `NEXT_TELEMETRY_DISABLED` 盖住过。
  2. **token 拼进地址就会到处留**。`git clone` 把带 token 的地址写进工作副本的 `.git/config`，认证成功后又交给 `credential.helper`，macOS 上就是钥匙串。换成 `url.<带 token 的地址>.insteadOf` 也只清掉前一处：重写后的地址会出现在 `git remote-https` 的命令行参数里，同一台机器上 `ps` 就能看到。地址里不放 token 又有反作用：有人把 `https://github.com/` 配成一律改走 SSH，带 token 的地址匹配不上，干净的地址会被改写，token 就用不上了；留着用户名（`https://x-access-token@github.com/…`）能避开。演练推的是本地裸仓库，不走认证，这些都查不出来；要在本机起一个要密码的 git HTTP 服务、配一个假的凭证助手才看得到。
  3. **没提交的东西有好几种**。导出直接扫磁盘，跟 git 无关：没跟踪的文件 `git diff` 看不到，被 `.gitignore` 挡住的连 `git status --untracked-files=all` 也看不到，两种都会被发上公网。图也一样：文章提交了，它引用的图可能被忽略，或者放在 `docs/` 外面没提交。只在开头查一次也不够：查完到扫描之间，`uv` 第一次跑要下载依赖，可能有一分钟，这时候存下的草稿照样会收进去。
  4. **bash 3.2 会把全角标点并进变量名**。`$LOCK_PID），` 在 macOS 自带的 bash 里报 `unbound variable`，shellcheck 不提示。`publish-wiki-pages.sh` 和 `build-wiki-local.sh` 各有一处：已经有一个在跑时本该提示「跳过」并以 0 退出，实际是报错退出。
  5. **走包导入会带出整个后端**。`wiki_docs_ingest.py` 自己很轻，但导入它会先执行 `negentropy/knowledge/__init__.py`，把 SQLAlchemy、LiteLLM 都带进来。给后端单加一个依赖组也不行，重新 `uv lock` 会顺手把无关的 `microsandbox` 从 0.1.8 升到 0.8.7。
  6. **浅克隆里「最后改 `docs/` 的提交」永远是 HEAD**。页面上的源码链接钉在这个提交上，用 `--depth 1` 克隆来发布，仓库里改任何东西都会让全站链接跟着变。
  7. **脚本日志接管 stderr 后，`print` 的报错会消失**。它被记成 INFO，`NE_LOG_LEVEL=WARNING` 时失败一声不吭。
  8. **改写链接的正则不避开代码**。`wiki_docs_ingest.py` 把行内代码里的链接和图片也当真的改：文档里拿 `![说明](/assets/a/b.png)` 当示例，上线后成了 GitHub raw 的长地址，照着抄就错。看源码看不出来，构建出来看成品页才发现。
  9. **演练过的和要推的不是同一份**。演练和本地预览都写 `out/`：演练完再预览一次带草稿的，照文档推上去的就是带草稿的那份。只防住「不重新构建」不够，两次运行之间隔着人，中间那份得放在别人不写的地方。有没有人预览过，要在拷走之后查：先查再拷的话，419 MB 要拷十几秒，这时来一次预览照样混进去。只看 `content/` 变没变也不够：`cli.sh build` 没带文章目录时生成失败只打一行 WARN，`content/` 不动，`out/` 照样重建，会拷到半份。
  10. **「没推送」查的是远端引用，不是 GitHub**。`git log --not --remotes` 把任何远端都算上，克隆自本机目录时，本机那份也是远端，查了等于没查。
  11. **没演练过的也推得上去**。后端会把自己的环境传给发布脚本：文档教人带着 `WIKI_LIBRARY_DIR` 跑 `cli.sh restart`，后端就带着它起来，界面上点一下「发布」就没演练直接上线。只在 `cli.sh` 里去掉这个变量，手动启动的后端照样推得动。演练开关也只认 `1`，写成 `true` 会当成不是演练。
  12. **检查的和构建的可能不是同一个目录**。检查看的是 `content/`，前端却优先读 `WIKI_CONTENT_DIR`，终端里设过它的话，上线的是另一份。`NODE_ENV` 更隐蔽：设成 `test` 时 `next.config.ts` 不导出静态站点，构建照样成功，`out/` 里还是上次预览的那份。
  13. **引用式写法的图两头都漏**。地址单列在文末，按行内写法找缺图找不到它；写在 `docs/` 里，`wiki_docs_ingest.py` 还会把那个地址当链接改成 GitHub 的网页，图就坏了。
- **处理方式**：关掉 `next build` 的遥测，`uv` 和 `gh` 要写的改放仓库的 `.temp/`，`pnpm` 的两个变量写进 [部署指引 §3.5b](../reference/wiki/deployment.md#35b-发布到-github-pages)，按文档在只准写临时目录的沙箱里重跑，HOME 里是 0 个文件；token 只留在环境变量里，用 `GIT_CONFIG_COUNT` 清空本机的 `credential.helper`，再配一个读环境变量的，磁盘、参数、钥匙串里都不留；草稿检查加上 `git ls-files --others --ignored`，生成完再查一遍，打包进站的图逐张对 `git ls-files`；构建完在 `out/` 里放一个标记（`next build` 会先整个删掉 `out/`），站点拷进工作副本以后查 `content/` 变没变、标记还在不在，演练通过就把这份拷贝改名成 `.temp/wiki-pages-rehearsed/`，推送不收 `out/`；`origin` 是本机目录时打一行 WARN；没给 `WIKI_PAGES_OUT_DIR` 就不许推，指到演练目录以外时打一行 WARN（回滚要用，不拦），演练开关只收 0 和 1；构建前先删掉 `out/`，构建时固定 `WIKI_CONTENT_DIR` 和 `NODE_ENV`；引用式写法的图见到就点名停下；两处变量补花括号；按路径加载模块，依赖写进脚本头并单独上锁，后端的 `uv.lock` 不动；失败改走 `logger.error`；文档里的图片示例只写地址，不写整段图片语法。不该发的六种情况都停在推送之前，测试不连库、不联网，逐条把要防的那处改坏确认会红。
- **后续防范**：
  - 说一个脚本「不写某处」之前，用空 HOME 或沙箱量一遍；同时看一眼验收环境预设了哪些变量，它们会把问题盖住。
  - 演练走不到的那段（认证、推送）要单独搭一个能走到的环境，不能拿演练通过当证据。
  - Bash 脚本里变量后面紧跟中文标点时一律写 `${VAR}`，并在 macOS 的 `/bin/bash` 上实跑报错那条分支。
  - 扫磁盘收文件的导出，查「没进 git 的」要把未跟踪和被忽略两类都算上。
  - 测试写完先把要防的那处改坏再跑：这次有两处改坏后没红，说明用例没盖到，补了才算数。
  - 会上线的文档改完要构建一遍，看成品页，不能只看源码。
  - 文档里的命令也是代码：测试把部署指引、用户指引里的命令块原样取出来跑。推送目录指错、回滚命令里的 `$TMPDIR` 在 Linux 上没设，都是照着文档走才会踩到。
  - 分两次跑、中间隔着人的流程，前一次的产物要单独放，开跑先清掉旧的，没走完就不留。
  - 先检查、后使用的，要量一下两步之间隔多久。隔着下载、构建、大目录复制的，先拿到自己的一份再查，不要查完再拿。
- **同类问题影响**：主站的「发布」按钮和 [`wiki-content-export.yml`](../../.github/workflows/wiki-content-export.yml) 仍走数据库，都推不上线，现状见 [部署指引 §3.7](../reference/wiki/deployment.md#37-主站发布按钮和-ci-工作流推不上线)。后端 CI 只在 `apps/negentropy/**` 有改动时触发，单改 `scripts/*.sh` 不会跑到这批测试，改发布脚本时要在本地跑 `tests/unit_tests/knowledge/test_wiki_publish_script.py`。行内示例被改写的还有 [`sso.md`](../concepts/design/sso.md) 9 处、[`perceives/issue.md`](../reference/perceives/issue.md) 5 处，没有动。

<a id="I-268"></a>

## I-268：配音提速脚本在本仓与 vibe-video 各留一份实现：收编后原处没换成转发，两份并存 22 天

- **问题描述**：`apps/negentropy-influence/scripts/tempo_audio.py` 是 322 行的完整实现，而 vibe-video 2026-12-04 已把同一个脚本收编进去（该仓 I-144，PR #105），12-21 又接上 HyperFrames 的 ffmpeg 分派（该仓 I-146，PR #129）。本仓这份停在 11-08，两份按行比有 85% 相同。`claude-code-harness` 二十集 README 的命令跑的是本仓这份，vibe-video 的改动到不了；工作区 [README](../../apps/negentropy-influence/README.md) 却写着机制改动只去 vibe-video，照它改完，这二十集的命令跑的还是旧代码。
- **表因 / 根因**：收编只做了「搬进 vibe-video」，没有回到原处把旧脚本换成转发，该仓 I-144 的处理方式里没有这一步。本仓也没有哪道检查会发现 `scripts/` 里混进了实现，旧单测测的又是本仓副本，两边走偏了照样全绿。
- **处理方式**：脚本换成 54 行转发，找 vibe-video 的函数与 `pipeline.py`、`check_series.py` 逐字节相同，不抽公共模块。各集命令不带 `--with`，所以 PEP 723 头留着 `mutagen`，再用 `sys.executable` 拉起 vibe-video 那份，依赖才带得过去。转发后这条命令还要装 vibe-tts，没装会退出并打印安装命令（前一步 `tts` 本来就要它）。17 项旧单测换成 2 项，只盯转发：参数、退出码与解释器原样传，没装 vibe-video 时大声退出。
- **验证**：删旧单测之前先拿它跑 vibe-video 的实现，17 项过 16 项（真 ffmpeg 一项用集里锁定的 Remotion 4.0.529 跑），不过的一项见末条。用合成音跑 README 原命令，两份实现写出的 manifest 与 `.tempo` 标记逐字节相同；旧实现提速过的音频，换成转发后 `--check` 通过、再跑全部跳过、文件不动。只有从 raw 重做时，约两成句子的输出码率会高一档（只算这二十集：本机 tts-store 里它们的 1403 条 raw 有 282 条，整个库不止这些；两边估码率的算法不同），时长不变。二十集的 40 条命令逐条跑过，输出与退出码同旧实现一致（本机这些集没有音频，都停在缺 Remotion 或缺 manifest 的报错上）。
- **后续防范**：① 脚本收编进 skill 时，同一轮就把原处换成转发，并实跑一遍原来的命令；② 删旧实现之前，先拿旧单测跑新实现看行为有没有变，再把新实现逐处改坏，看新仓的测试抓不抓得住；③ 转发脚本替目标声明的依赖自己并不 import，要写明原因并用测试盯住：把 `mutagen` 删掉，没有音频的集报错一模一样，要到有音频的集才会报 `ModuleNotFoundError`。
- **同类问题影响**：工作区里受版本控制的 `.py`（第三方源码快照除外）逐个拿内容跟 vibe-video 比过，其余的不是转发就是分集自己的脚本，没有第二份这样的副本。留给 vibe-video 的有两件：① 任何一句 mp3 损坏它都抛 traceback，tts-store 的 raw 和 `public/audio` 里的都算，渲染前跑 `--check` 也一样；报错里看不出是哪一句，旧实现是一行带文件名的 `ERROR`（退出码都是 1）；② 旧单测盯过、它的测试没盯的六处行为，眼下都对，只是以后改坏了没人报：换速率后重算、缺标记时 `--check` 报错、manifest 其余字段保留、不留临时文件、路径越界拦截、真 ffmpeg 变速不变调。另外 raw 的 `.sha` 对不上要拒绝，vibe-video 自己也没测，靠 vibe-tts 的 `tests/test_store.py` 盖着。

<a id="I-269"></a>

## I-269：高危以上安全告警一轮升完（后端、转换程序、前端与 30 个视频子工程）：地板写闭区间、下架的 microsandbox 钉直链、pypdf 跨到 7、Remotion 写死的 ws 与 zod 用 override 抬

- **问题描述**：GitHub 上开着 519 条告警，高危以上 180 条，只扫默认分支 master。拿同一批漏洞比 `feature/1.x.x` 的全部锁文件，还有 207 条有修复版却没升：后端 `uv.lock`（authlib、certifi、joserfc、litellm、pyasn1）、转换程序 `uv.lock`（dnspython、docutils、joserfc、litellm、mail-parser、pyasn1、pypdf）、根 `pnpm-lock.yaml`（brace-expansion 两条线、browserslist、compression、cross-spawn、dompurify、es-toolkit、postcss、undici、vite）、30 个视频子工程各自的 `pnpm-lock.yaml`（cross-spawn、ws、zod）。开着的告警之外，拿 33 个锁文件里的 1,849 个版本直接查 OSV，不跨大版本就能修的高危以上还有三个包：`claude-code-harness` 20 集的 `source-map-js@1.2.1`（GHSA-68fv-2mgg-jv7q，1.2.2 修），这 20 集不在 master，所以没报；根锁文件的 `nanoid@3.3.12`（GHSA-28wg-ghj8-5hjv、GHSA-2v37-7h3g-55p8，3.3.18 修），两条告警（#671、#672，范围标的是开发依赖）2026-11-13 被 GitHub 自动关掉了；还有 pnpm 自己（见处理方式 ⑤）。转换程序 CI 的 pip-audit 另因 filelock、lxml-html-clean、opentelemetry-api 变红，三个包在 OSV 里共中 33 条，都是中低危（30、2、1）。
- **表因 / 根因**：锁文件只在有人重锁时才动，地板没有跟着告警抬；视频子工程一集一份锁文件，同一个传递依赖要改 30 处。另有四处结构性原因：① microsandbox 0.1.8 已从 PyPI 索引下架（现存版本从 0.4.6 起），任何一次 `uv lock` 都会把它推到 0.8.7，那是换了接口的新 SDK，没有 `PythonSandbox`，[microsandbox_runner.py](../../apps/negentropy/src/negentropy/engine/sandbox/microsandbox_runner.py) 一 import 就报错，`execute_code` 会断；② 父包把小版本写死：Remotion 写死 ws 与 zod，serve 写死 compression 1.8.1，等不到上游就只能 override；③ litellm 的 GHSA-7hp6 在每条小版本线上各有一段受影响区间（1.101.0 到 1.101.2、1.102.0 到 1.102.1、1.103.0 都中），只写下限会落回受影响的版本；④ uv 的 `override-dependencies` 会整条替换上游自己的声明：lxml-html-clean 0.4.5 声明 `lxml>=6.1.1`，被 `lxml>=6.1.0` 盖掉后锁在 6.1.0，GHSA-4jhm-jv67-739f（高危）的修复没生效，`<a xlink:href="javascript:…">` 原样留下，而漏洞库只看 0.4.5 这个版本号，算它已修。
- **处理方式**：地板都写在原来的地方，每条带告警号和取这个版本的理由，除 certifi 外都封上界。① 后端 `constraint-dependencies` 与直接依赖：authlib 1.9.12、certifi 2026.11.20、joserfc 1.7.7、litellm 1.101.6、pyasn1 0.6.5、soupsieve 4.1.6；microsandbox 留在 0.1.8，用 `[tool.uv.sources]` 钉官方文件服务器上的 wheel 直链（sha256 与原锁文件一致），重锁只动这 6 个包；直链只在仓库里 `uv sync`、`uv run` 时生效，装 Release 的 wheel，不管用 pip 还是 uv，都会拿到 0.8.x，`execute_code` 会断。② 转换程序 `override-dependencies` 与直接依赖：pypdf 从 6.21.2 跨到 7.4.2（#1451 在 6.x 没有修复版，Dependency Review 又按新版本判），另升 dnspython 2.9.2、docutils 0.23.2、filelock 4.3.3、joserfc 1.7.7、litellm 1.101.6、lxml 6.1.3、lxml-html-clean 0.4.9、mail-parser 4.6.5、opentelemetry-api 1.45.3、pyasn1 0.6.5、soupsieve 4.1.6，只动这 12 个包；lxml-html-clean 在漏洞库里 0.4.7 就算修完，地板取 0.4.9，因为 0.4.8、0.4.9 的更新日志里还有三条 XSS 修复没进漏洞库。③ 根 `pnpm-workspace.yaml` 的 `overrides` 抬 11 个包：问题描述里那 9 个，加 zod 的 4.x 那条线（4.4.3 升到 4.6.7，只有 `eslint-plugin-react-hooks` 在用）和 parse5（7.3.0、8.0.1 都收到 8.1.1）。parse5 7.x 没有修复版，靠先抬两个父包：hast-util-from-html 2.1.0、hast-util-raw 9.2.2 改认 `^8`，都没跨大版本。重锁另带动 8 个清单外的包（browserslist 带 baseline-browser-mapping、caniuse-lite、electron-to-chromium、node-releases、update-browserslist-db，compression 带 destroy，postcss 带 nanoid 3.3.20（它那两条高危因此修掉），parse5 带 entities 9），除 entities 外都没跨大版本。④ 30 份视频 `pnpm-workspace.yaml` 各加三条 override，`claude-code-harness` 的 20 集再补 source-map-js（解到 1.3.0）与 fast-uri（解到 3.1.9）两条，另外 10 集原来就有；30 份现在用同一份标准文本，跟 vibe-video 的骨架模板共用，注释只写漏洞编号和修复版，`agent-skills` 那集末尾多一段 `minimumReleaseAgeExclude`，指纹登记在 [vibe-video.toml](../../apps/negentropy-influence/vibe-video.toml)；`fast-uri` 的地板在根清单和 30 集里都是 3.1.9，因为 3.1.8 只修掉一条中危，另两条（GHSA-w74x-v6f9-j3xg、GHSA-wjr9-j795-jxcr）要 3.1.9；用 `pnpm install --lockfile-only` 逐份重锁，每次核对根锁文件哈希没变（I-175 的坑）。⑤ pnpm 从 12.2.1 升到 12.30.1（GHSA-jg5c-8mvg-5wph，严重，12.10.0 修），升级顺序和新踩的坑写在 [I-175](#I-175)。⑥ 转换程序 CI 的 pip-audit 加两条豁免：pillow 的 `CVE-2026-137940` 没有修复版，transformers 的 `CVE-2026-145808` 被 marker-pdf 1.10.2 限死；核实过都碰不到，全仓和装着的依赖里没有谁引用 `PIL.ImageMath`，也没有哪里启动 `transformers serve`，把 docling 管线、marker、surya 和转换程序自己的 361 个模块导入一遍，这两处代码都没被加载（另有 7 个缺可选依赖导不进，是 marker 与 surya 的演示脚本、分块脚本和 flash_attn，源码里也没引用）。验证：后端单测与集成测试全跑，引擎单测与集成测试另做新旧两版对照，没有只在新版失败的；转换程序不含慢的测试、ruff、mypy、bandit 通过，慢测试 55 条里 53 条跳过（多数缺本地样本 PDF），`test_network_latency_efficiency` 新旧两版都失败（mock 没盖住内层，会真去访问假域名）；两篇公开论文加三份自造 PDF（表格、旋转页、中文字体）用 pypdf 6.21.2 与 7.4.2 各走一遍四处兜底，都成功，页数和元数据相同，71 页文本里 54 页只差空白、3 页是旧版认错的符号新版认对了、14 页一字不差；另外两份加密的（AES-256、RC4）只验了带密码能过预处理、页数对，后三处没走；原来的用例里 pypdf 全是 mock，补了一条真的提取的 [test_pypdf_real_extraction.py](../../apps/negentropy-perceives/tests/unit/test_pypdf_real_extraction.py)；7 个真实网页用 lxml 与 lxml-html-clean 新旧两版各提取一遍，trafilatura、readability、justext 的结果逐字相同；ui 与 wiki 的类型检查、lint、测试、`next build` 通过，wiki 的 mermaid 图和 gzip 响应实看过；parse5 这条线管着两个站渲染 Markdown，wiki 的渲染链（不含净化和高亮）拿 `docs/` 下 183 份文档新旧各渲染一遍，只差表格前的空行，ui 用的是同一份父包，没有逐份对，靠测试和本机冒烟；挑两集视频装依赖、类型检查、出一帧，新旧锁文件的帧逐字节相同。
- **后续防范**：① 地板写闭区间：上界封在父包认的大版本，0.x 封次版本，litellm、authlib、joserfc、mail-parser 封在修复版所在的小版本线；cross-spawn 必须限 `<8`，8.0.0 已发布而 execa 5 只认 7.x；certifi 例外，版本号是日期、没有大版本，封上界会挡住新的根证书，而且不报错。② 查 GitHub 公告接口时包名大小写要精确，`Authlib` 与 `authlib` 是两批告警，两种写法都要带。③ 在工程目录里 `uv pip install 包==旧版` 会被本工程的 `override-dependencies` 改成新版，做新旧对照要到工程目录外装，装完先看 dist-info 的版本号。④ pnpm 的 override 选择器写 `brace-expansion@^1`，写成 `@1` 会被按行扫锁文件的脚本当成版本 1。⑤ 往 `override-dependencies` 里写或抬一个包，先看上游各自声明的下限，override 比它低时扫描器不会提醒。⑥ GitHub 告警只扫默认分支，开着的清单也不全：自动关掉的（nanoid）和以前手动关过的（transformers 4 条）都不在里面。收尾时拿全部锁文件直接查一遍 OSV，再照 CI 的参数跑一次 pip-audit。⑦ 视频工程的 `pnpm-workspace.yaml` 在 vibe-video 里是逐字节冻结档：要改先定一份标准文本，模板和 30 集一起换，改完在 `apps/negentropy-influence` 下跑它的 `verify_skeleton.py`；只改一边，门会按系列报 `STALE`。⑧ 说一个包「升不了」，要按版本写，还要查父包的最新版。只写包名，同名的另一条大版本线会跟着被放过，zod 4.4.3 和 parse5 8.0.1 就这么漏过一轮；只看锁着的父包，会把上游已经放开的当成卡住，hast-util-from-html 和 hast-util-raw 2026-11-06 就改认 parse5 8 了。
- **同类问题影响**：没升的高危以上告警还剩 5 条：transformers（#1423，高危）卡在 marker-pdf 1.10.2 的 `transformers<5.0.0`，marker-pdf 2.2.1 已放开 pillow，下一步是跨 marker-pdf 2.x；zod（#1221、#1049，都是高危）剩 3.x 两个版本，3.24.4 卡在 `@ag-ui/client`、`@ag-ui/core` 0.0.47（client 到 1.0.4 才认 4，自家代码也按 3 写），3.25.76 卡在 `@copilotkitnext/core`、`@copilotkitnext/react` 1.51.3（react 到最后一版 1.54.1 还声明 `^3.25.75`，两个包都已弃用）；orjson 一条严重（#1418，`orjson.dumps` 写嵌套数组时会越界写内存）、一条高危（#1419，`orjson.loads` 会认错键名），没有修复版，最新的 3.13.0 也中，后端日志在用它，写 JSON 走的就是 `orjson.dumps`。开着的告警里没有、直接查 OSV 才看到的高危以上还有 6 条，CI 里都已登记豁免：transformers 5 条都是高危，都要跨到 5.x 才甩得掉（4 条的告警以前手动关过：#492、#499、#678、#769），其中 2 条漏洞库没写修复版，只标到 5.0.0-rc0 和 5.8.1 为止；torch 1 条（PYSEC-2026-139，即 CVE-2026-4538，按 CVSS 3.1 是高危 7.8，GitHub 的记录写中危 5.3）抬版本也修不掉：漏洞库的区间标到 2.10.0，只因为报告时最新版就是它；上游的修复 PR（pytorch/pytorch#176791）没合并就关了，2.10.0、2.11.0、2.14.0、2.16.0 四个标签的 `torch/_export/serde/serialize.py` 都还是先用 `weights_only=True` 读，失败就退回 `weights_only=False`，抬上去只是躲出区间，漏洞还在。要用 `torch.export.load` 读一份恶意的 `.pt2` 文件才会中，转换程序的源码和装着的依赖（除 torch 自己）里没有谁调用它。真要抬，torchvision 0.25.0 写死 `torch==2.10.0`，得一起动：只试过 torch 2.14.0 配 torchvision 0.29.0，跟 transformers 4.57.6 在 docling 的 worker 里不兼容，`parse-pdf` 会失败（[I-092](#I-092)），2.11 到 2.13 没试。vibe-video 的骨架模板也在换同一份标准文本，那边的 PR 合并、本机更新之前，新建的集仍会带回旧版本，漂移门也会对 4 个系列各报一条 `STALE video/pnpm-workspace.yaml`（拿换好标准文本的模板副本试过，这 4 条会消）。转换程序 CI 的 pip-audit 变绿靠的是豁免，到时候要撤：pillow 13.1.0 发布后抬地板、删 `CVE-2026-137940`；换到 marker-pdf 2.x、transformers 升到 5.25.0 以上后删 `CVE-2026-145808`（就是 #1423）；litellm 的 `CVE-2026-114612` 豁免已用不上。
- **处理注意事项**：视频工程里 Remotion 每次启动都会提示 zod 版本不符，`remotion versions` 会以 1 退出，出图不受影响；别照提示执行 `remotion add zod`，那会装回有漏洞的版本。pypdf 7 提取的文本在空格和符号上跟 6 不同（表格同一行的单元格连成一行，误认成 `P` 的求和号变回 `∑`），拿旧文本做逐字比对的地方要重取基准。soupsieve 4 起选择器不再匹配 `<template>` 里的元素，自定义选择器指到那里会取空。microsandbox 迁到新 SDK 后删掉直链。

<a id="I-280"></a>

## I-280：点名 mineru 转 PDF：按页段转换每段多一页，正文引用的图一张都没交出来（2026-12-27）

- **问题描述**：`parse-pdf -m mineru` 转《Attention Is All You Need》第 4 页，出来的正文带着第 5 页，引用的图 2 是死链。整篇按段转时，每个接缝都会重复一页。经 MCP 点名时 `image_assets` 恒为空，客户端一张图都拿不到。转换失败时更糟：命令行把 `-o` 指的文件写空，还打「Output saved」、退出码 0；加 `--remote` 又给 `-o` 时必定抛 TypeError。平时走 `auto` 看不出来：正文和图默认用别的引擎，只有公式阶段默认用 mineru。
- **表因 / 根因**：六处，互不相干。① 自家 `page_range` 不含结束页，MinerU 的 `--end` 与 `end_page_id` 含结束页，两处传参都没减一；这条约定也没写给调用方，`parse_pdf_to_markdown` 的示例还写着「[1, 10]提取第 1-10页」，照着填会漏掉第 1 页。② `_extract_images` 从输出根目录起找图，MinerU 3.x 却把产物放在 `<输出>/<文档名>/<后端目录>/` 下，[模块说明](../../apps/negentropy-perceives/src/negentropy/perceives/pdf/engines/mineru.py)里写的目录结构也是错的；找不到时不吭声，条目照样返回，只是 `local_path` 为空。③ 引擎只收 `type` 为 `image` 的条目，MinerU 3.x 却把图表、印章、没认出内容的表格与公式截图归在别的 `type` 下，表格格子里嵌的图连条目都没有。④ 点名引擎走 [`ops/pdf.py`](../../apps/negentropy-perceives/src/negentropy/perceives/ops/pdf.py) 的传统路径，它组装响应时没填 `image_assets`，只有 `auto` 路径填了。⑤ [`parse_pdf.py`](../../apps/negentropy-perceives/src/negentropy/perceives/cli/commands/parse_pdf.py) 从来不看 `success`，失败时也照常存盘。⑥ 远程拿回来的是 MCP 结果对象，它的 `content` 是列表，不是正文。
- **处理方式**：① 换算收进 `_to_inclusive_range`，两条路共用；空范围在启动 MinerU 之前就返回，因为减一后的 -1 会被 Python API 当成「转到最后一页」。工具说明、命令行帮助和[使用手册](../reference/perceives/user-guide.md)都写明结束页不算在内；命令行只给 `--page-start` 或 `--page-end` 一个时直接报错，以前会悄悄转全本。② 图从 `content_list.json` 所在目录找（`img_path` 本来就相对于它），不按文档名和后端名拼路径：MinerU 会把过长的文档名截短；找不到时打 warning。③ 再扫一遍正文，凡是引用了又确实在 `images/` 里的图都交出来，没被引用的整表截图不跟着交，引用了却找不到文件的打 warning；正文来自 PDF、不可信，文件名不许带路径分隔符。④ 传统路径也填上 `image_assets`，但只有真正转换的是 mineru、pymupdf、pypdf 时才填（它们每次转换都用新的图目录），docling、marker 的原因见「同类问题影响」⑥。主应用按次序给图命名，所以第 i 项对应正文第 i 处引用：同一张图引用几次就列几次，引用了却没有文件的留一项占位（`image_path` 为空），没被引用的排在最后。`mime_type` 按扩展名算。`image_path` 不做 `resolve()`，跟引擎给的路径逐字一致，命令行才不会把同一张图抄两份。⑤ 转换失败时退出码 1、讲清原因，不写文件、不搬图；没给 `-o` 时照样把结果打出来。⑥ 从 `structured_content` 取回 `PDFResponse`，后面跟本地走同一段；图名由远程给，不可信，落盘前只取最后一段，且必须是图片扩展名。每次转换用独立输出目录的约定（[I-094](#I-094) 第三轮 Q4）没有动。
- **验证**：第 4 页真转（`parse-pdf attention.pdf -m mineru --page-start 3 --page-end 4 -o doc.md`），正文 2621 字，不带第 5 页的字，引用 1 张、落盘 1 张，就是图 2。两份样例用 PyMuPDF 画。`three.pdf` 三页：第 1 页是带坐标轴的柱状图（2021 到 2024 年依次为 12、19、31、44）和图注；第 2 页是带边框的三列表格，Logo 列插三个 200×200 的圆形图标（PIL 画，红、绿、蓝）；第 3 页是红色圆章。`twins.pdf` 两页版式完全一样，柱子数值一页是 12、19、31、44，另一页倒过来。`MinerUEngine(backend="pipeline").convert("three.pdf")`：第 ③ 处修之前（提交 `c69c34f97`）正文引用 3 张、交出 0 张，之后交出 3 张。当时引用的是哪 3 张没有记下来，样例脚本也没入库。照上面的描述重画一份（不是原样例，字节数与下面记的对不上）用同一调用跑（MinerU 3.0.9），正文只引用 2 张：柱状图和圆章。另外 3 张是表格里的图标，在表格 HTML 里被认成了 `?`、`●`、`.`，没有作为图交出来；整表截图落在 `images/` 里，正文没引用，按第 ③ 处的约定不交。同一份用 `fastmcp.Client` 调 `parse_pdf_to_markdown(method="mineru")`：`image_assets` 有 3 项，次序与正文引用一致，按 `resource_uri` 读到 36340、5526、5190 字节，都是 `image/jpeg`；换成 `method="docling"`，`image_assets` 为 None。docling 用命令行转同一份，引用 1 张、落盘 1 张（16154 字节），不受影响。`parse-pdf twins.pdf -m mineru --page-start 0 --page-end 1 -o twins/p0.md`，再用 `--page-start 1 --page-end 2` 转到 `twins/p1.md`：同一个 `images/` 里落下 `59bc8448….jpg`（md5 `544d22c2…`）和 `333960e7….jpg`（md5 `c42804cd…`），没有互相盖掉，文件名由整页像素的哈希算出。[引擎单测](../../apps/negentropy-perceives/tests/unit/test_mineru_engine.py)里放了一个假的 `mineru` 命令，按真的目录结构与含尾规矩产出，不装 MinerU 也走完整条 `convert()`，再从 MCP 工具出口和命令行各验一遍；[命令行单测](../../apps/negentropy-perceives/tests/unit/test_parse_pdf_cli.py)把本地与 `--remote` 各跑一遍，远程连的是进程里的服务。把修复拆成 34 处逐个退掉，每次都有测试变红，什么都不退时 136 项全过；退修复的脚本没有入库。跑过，没留输出：本机的 vlm 后端起不来，自动降级到 pipeline 后引用 3 张、交出 3 张。没跑：marker 要先确认 GPL 许可证；vlm 与 hybrid 的目录只对过 MinerU 源码和假命令。
- **后续防范**：① 接外部工具的页码范围，先查清含不含结束页，再写一条「两段接起来不重不漏」的测试，只测单段发现不了。② 引擎交出来的图要拿正文里的引用去对，不能拿条目数去对：条目在、文件不在，数目照样对得上。③ 给外部命令写测试替身时，目录结构和边界规矩照真的来；原先的测试把 `content_list.json` 放在根目录，64 项全绿也没发现图丢了。④ 响应模型加了字段，每条组装响应的路径都要跟着填：漏填只会得到默认的 `None`，类型检查看不出来。⑤ 把落盘文件的地址交给调用方之前，先查这个目录会不会被下一次转换重写；引擎实例跨请求复用，只转一份看不出来，要连转两份再回头读第一份。⑥ 单篇的收尾（判空、落图、点名缺图）要写成批量、`--remote`、长文档共用的函数；只改单篇入口，另外几条路会一直带着同一个毛病。
- **同类问题影响**：下面几件是顺着走查看到的，没有一起改。① 主应用还点不了 mineru：`tool_options` 只会填进工具的 `options` 参数，perceives 的工具没有这个参数，`method` 传不过去，用的总是默认的 `auto`。`auto` 路径填了 `image_assets`，但图的次序不保证跟正文引用一致，主应用按次序给图命名，可能贴错图。② MinerU 3.x 的字段还有几个没对上：`page_count` 恒为 0，表格提不出来（内容在 `table_body`），图的页码与图注恒为空。③ 公式的 `page_number` 从这一段的首页数起，`bbox` 是 0 到 1000 的归一化值，`auto` 的装配阶段却当成原文页号和 PDF 点坐标用。④ 批量入口 `parse_pdfs_to_markdown` 的正文和 `image_assets` 都是空的：它取 `content`，处理器返回的是 `markdown`，与引擎无关；单篇入口点名引擎又要 `output_format="text"` 时正文也是空的，处理器那时只返回 `text`。⑤ `smart` 模式的 pymupdf 与 pypdf 分支把页码当成从 1 数起：`page_range=(3, 5)` 转出原文第 3、4、5 页，别处转出的是第 4、5 页。⑥ docling、marker 的 `image_assets` 先不填：[引擎进程](../../apps/negentropy-perceives/src/negentropy/perceives/infra/_engine_worker_entry.py)跨请求复用同一个实例，没指定输出目录时图一直存进同一个临时目录，指定了也不分子目录。docling 的图名只有页码和序号，同一个进程里先转 `three.pdf` 再转 `twins.pdf`，前一份的 `img_p0_0.png` 就变成了后一份的图（md5 从 `7778ae84…` 变成 `aee899b1…`）。根治要让这两个引擎像 mineru 那样每次转换用新目录。⑦ `auto` 也有这个毛病，只是范围小些：没指定 `output_dir` 时图存进 `<当前目录>/output/<PDF 文件名>/images/`，位图的名字带时间戳，矢量图渲染出来的 `fig_p<页>_<序号>.png` 不带。两份同名的 PDF 先后转，实测前一份的 `fig_p1_1.png` 变成了后一份的图。⑧ marker 的图名会变成 `.jpeg.png`：库给的是 `_page_0_Picture_1.jpeg`，引擎存盘时又补了 `.png`，正文里的引用对不上，是死链，图另外追加在文末。⑨ marker 不收页码范围，给了也转全本，工具和命令行的说明已写明。
