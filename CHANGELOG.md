# Changelog

本文件遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/) 约定，版本号遵循 [SemVer](https://semver.org/lang/zh-CN/)。

## [Unreleased]

### 点名 mineru 转 PDF：只转要的那几页，正文引用的图都交出来（I-280，2026-12-27）

- `parse-pdf -m mineru --page-start 3 --page-end 4` 以前会把第 5 页也转出来，整篇按段转时每个接缝重复一页；现在传给 MinerU 的结束页减一，空范围不再启动 MinerU。`auto` 的公式阶段也用 mineru，一并受益。
- 正文引用的图以前一张都存不下来，现在都落在正文旁边的 `images/`，包括图表、印章、没认出内容的表格与公式截图，以及表格格子里嵌的图。文件名沿用 MinerU 的哈希名，分段转进同一个目录不会互相盖掉。
- 经 MCP 点名 mineru 转 PDF 时，图也交得到客户端了：`image_assets` 按正文引用的先后排，有文件的每张都能按 `resource_uri` 读到，`mime_type` 按扩展名给；批量工具 `parse_pdfs_to_markdown` 的结果现在也带 `image_assets`。docling、marker 的图暂时不经 MCP 交出去：它们每次转换都把图存进同一个目录，后一份会盖掉前一份。命令行 `parse-pdf -o` 存图时，docling、marker、pymupdf、pypdf 和 `auto` 的图名可能跟别的 PDF 重复（`auto` 里是矢量图渲染出的 `fig_p…`），后存的盖掉先存的，几份 PDF 别存到同一个文件夹；mineru 用哈希名，不受影响。加 `--remote` 时，docling、marker 的图取不到。主应用暂时用不上，它传不了 `method`，总是走 `auto`，详见 [I-280](docs/.agents/issue.md#I-280)。
- 转换失败时，`parse-pdf` 不再把 `-o` 指的文件写空：退出码 1，说清原因，不写文件、不搬图。以前会打「Output saved」、退出码 0。
- `parse-pdfs` 的图现在落在 `results.md` 旁边的 `images/`，加 `--remote` 也一样；几份 PDF 的图撞名时后面的改名，引用一起改。经 MCP 转换时，实际引擎是 pymupdf、pypdf 的图也能按 `resource_uri` 读到。
- 缺了内容不再当成功：超过 60 页、每段都空的文档报失败，空段不存断点；只有几段没转出来时正文照写、退出码 1、写明缺哪几页；`parse-pdfs --remote` 连旧版服务时，空正文也判失败，不再盖掉原来的 `results.md`。
- `auto` 转加密或损坏的 PDF 会说出原因；批量没给超时时按份数放宽上限；`-o` 的目录不存在时自动建；`parse-pdfs` 不带 `-o` 打印的 JSON 能解析了，正文里的方括号不再让 `parse-pdf` 崩掉；公式提取只读所选页。
- `parse-pdf --remote` 加 `-o` 能存下正文了，以前必定抛 TypeError。
- 命令行只给 `--page-start` 或 `--page-end` 一个时直接报错，以前会不声不响地转全本。
- `page_range` 的结束页不算在内，两个工具的说明、命令行帮助和使用手册都写明了；`parse_pdf_to_markdown` 的示例从 `[1, 10]` 改成 `[0, 10]`，照原来的填会漏掉第 1 页。marker 不支持页码范围，给了也转全本，也写进了说明。

### 高危以上安全告警一轮升完（I-269，2026-12-26）

- 后端：authlib 1.9.12、certifi 2026.11.20、joserfc 1.7.7、litellm 1.101.6、pyasn1 0.6.5、soupsieve 4.1.6；microsandbox 0.1.8 已从 PyPI 索引下架，改用官方文件服务器的 wheel 直链留住原版本，[pyproject.toml](apps/negentropy/pyproject.toml) 除 certifi 外的地板写成闭区间。
- 转换程序：pypdf 6.21.2 升到 7.4.2（文本提取的空格与符号更准，提取结果跟旧版不完全相同），另升 dnspython、docutils、filelock、joserfc、litellm、lxml、lxml-html-clean、mail-parser、opentelemetry-api、pyasn1、soupsieve，见 [pyproject.toml](apps/negentropy-perceives/pyproject.toml)；补一条不 mock 的 pypdf 提取测试。
- 前端：根 [pnpm-workspace.yaml](pnpm-workspace.yaml) 的 `overrides` 抬 brace-expansion（1.x 与 5.x 两条线）、browserslist、compression、cross-spawn、dompurify、es-toolkit、postcss、undici、vite，以及 zod 的 4.x 那条线（4.6.7，3.x 没动）；parse5 连同 hast-util-from-html、hast-util-raw 一起升，整条收到 8.1.1，wiki 的渲染链（不含净化和高亮）对过 183 份文档，只差表格前的空行，ui 用的是同一份父包，没有逐份对，靠测试和本机冒烟。
- 30 个视频子工程：各自的 `video/pnpm-workspace.yaml` 用 override 抬 cross-spawn 7.1.2、ws 8.23.4、zod 4.6.7 并重锁，`claude-code-harness` 的 20 集另补 source-map-js 1.3.0、fast-uri 3.1.9；30 份改用跟 vibe-video 模板共用的一份标准文本，`fast-uri` 的地板连同根清单抬到 3.1.9；Remotion 会提示 zod 版本不符，出图不受影响。
- pnpm 从 12.2.1 升到 12.30.1（GHSA-jg5c-8mvg-5wph，严重），项目依赖的版本不变；升级顺序和新踩的坑见 [I-175](docs/.agents/issue.md#I-175)。
- 转换程序 CI 的安全审计给 pillow、transformers 各一条暂时升不了的漏洞登记豁免，为什么碰不到、什么时候去掉写在 [CI 文件](.github/workflows/negentropy-perceives-ci.yml)里。
- 没升的 5 条告警、开着的告警里没有但 OSV 查得到的 6 条、卡在哪里和踩过的坑见 [I-269](docs/.agents/issue.md#I-269)。

### 配音提速只留 vibe-video 一份实现（I-268，2026-12-26）

- `apps/negentropy-influence/scripts/tempo_audio.py` 由 322 行实现换成 54 行转发，干活的是 vibe-video 的 `scripts/tempo_audio.py`；`claude-code-harness` 二十集 README 的命令一条不改，已经提速过的音频不会重做。
- 17 项旧单测换成 2 项转发测试：参数、退出码与解释器原样传，没装 vibe-video 时大声退出。
- 三处跟着 vibe-video 变：这条命令现在还要装 vibe-tts，没装会退出并打印安装命令（前一步 `tts` 本来就要它）；任何一句 mp3 损坏（tts-store 的 raw 或 `public/audio` 里的），提速和渲染前的 `--check` 都会抛 traceback，看不出是哪一句，原来是一行带文件名的 `ERROR`（退出码仍是 1）；从 raw 重做时约两成句子的输出码率高一档，时长不变。

### Pi 精读入库（262，I-266，2026-12-06）

- 新增 [Pi 精读与通俗拆解](./docs/research/agent-harness/262-pi.md)：Earendil 的终端编码 agent Pi v1.8.0（commit `867444a`，MIT，2026-12-06 取证；补读作者 2025-11-30 设计博客、Anthropic 提示缓存与 Claude Code 权限两份官方文档）首读：同一回合的工具并行执行、结果按调用顺序交回、同一文件的改动按路径串行，用户插话分 steering 与 follow-up 两条队列；会话是只增不改的 JSONL 树，模型看的那一段每次从叶沿父 id 现算；压缩按固定默认值（预留 16,384、保留 20,000）找切点，不落在工具结果上，切开回合出两份摘要；缓存预热先算账（期望节省不低于 0.05 美元才重放，空闲时用户回来的概率取 0.15，时限从最近一次真实请求算起）；扩展的门出错按拒绝算、变换出错放过，项目信任不是沙箱；五条底层规律与一个真实分歧（逐次确认还是隔离，补读 Claude Code 权限文档作另一派一手表述）；边界：仓库带评测框架 packages/evals 却没有任何成绩，0.15 没有数据，压缩摘要是否丢信息与字符数除以 4 的估算都没有评测。
- 新增配套原型 `assets/pi_lab.py`（纯标准库确定性，415 行，selftest 全绿；E1–E5 破坏实验实测退化：同一文件两处改动只剩一处、放弃的分支回灌给模型、保留段以孤儿工具结果开头、空闲时续命 0 次变 6 次且花费 $0 变 $0.180、门吞异常时 rm -rf build 照样执行；`--selftest`、`--experiments` 可复跑）。
- 新增 archify 图 `pi--request-flow`（一个提示的流转：用户提示、插话队列、主循环、模型服务商、扩展事件、工具批、会话树、压缩与缓存预热，candidate JSON 入 docs/diagrams/，finalize showcase 四门回执入库）并登记 [mermaid README](./docs/assets/mermaid/README.md)。
- [readme](./docs/research/readme.md)、[knowledge-map](./docs/.agents/knowledge-map.md) 与 agent-harness 分组描述同步登记；经验登记 I-266。

### TradingAgents 精读入库（261，I-265，2026-12-05）

- 新增 [TradingAgents 精读与通俗拆解](./docs/research/agent-harness/261-tradingagents.md)：Tauric Research 的终端金融研究助手 v1.0.1（commit `121265d`，Apache-2.0，2026-12-04 取证）首读——限额到了追加一步不调工具的收尾步（时间预留取 120 秒与时限四分之一的较小者）、工具结果入证据仓领编号且答案里的编号按首次出现换成出处清单（同一步不能引用、放不下时剪结果留指针）、四位专家各占上下文并行且整个提问共享 6 个在途取数调用、给过的评级在 5 个交易日后对照 SPY 结算并写教训；五条底层规律；边界：仓库没有任何效果评测、引用只核编号是否存在、calc 是双精度浮点、v1.0.1 的 README 没有投资建议免责声明。
- 新增配套原型 `assets/tradingagents_lab.py`（纯标准库确定性，499 行，selftest 全绿；D1–D5 破坏实验实测退化：不留收尾步时答案空白、拆掉共享额度时在途取数峰值 6→16、剪结果不留指针时来源 9→7 条、引用不查编号时编造的 e99 成第 10 条来源、入场价改用决定当日收盘时观察收益 3.43%→5.00%；`--turn`、`--settle` 可带新输入复跑）。
- 新增 archify 图 `tradingagents--question-flow`（一次提问的流转：主 agent、工具与专家、证据仓、收尾步与出处清单，candidate JSON 入 docs/diagrams/，finalize showcase 四门回执入库）并登记 [mermaid README](./docs/assets/mermaid/README.md)。
- 信源原图沉淀：仓库 README 的 Architecture 配图入 [source-figures/agent-harness/](./docs/assets/source-figures/agent-harness/)（Apache-2.0）并登记该目录 README。
- [readme](./docs/research/readme.md)、[knowledge-map](./docs/.agents/knowledge-map.md) 与 agent-harness 分组描述同步登记；经验登记 I-265。

### Coding 订阅对比入库（260，2026-12-03）

- 新增 `docs/research/agent-harness/260-coding-plan-subscriptions.md`：Coding agent 订阅选型对比（GLM Coding Max v1/v2/v3 × Google AI Pro/Ultra × 全市场，2026-12-03 官方活页取证）——GLM 三代版本脉络（v1 停自动续订 / v2 仅 V1 持有者可续 / v3 积分制，官方未命名 V3）与价格年费推导（v2 Max ¥4,502/年、迁移专享 ¥3,940/年 vs v3 Max ¥9,055/年）、积分制额度换算与官方《可用额度参考》9 格复现（最大相对误差 0.08%，隐含输出占比 0.5%–0.7%）、杠杆对比（v2 官方 15–30× vs v3 按公式自算 10–20×）、Google AI 四档（Pro 年付 $199.99；Antigravity 数值额度不公布、Gemini CLI 已被 Antigravity CLI 取代）与全市场 20+ 方案对照（Claude/ChatGPT/Copilot/Grok Build/Kimi/MiniMax/Qoder/Trae/DeepSeek/Kiro/OpenCode）；字数门 5000 内（2,059，去链接口径）。
- 新增配套原型 `assets/coding_plan_lab.py`（纯标准库确定性，selftest 全绿：C1 年费总计、C2 官方表 9 格复现 max rel_err=0.0008、C3 积分 tariff 相对 API 标价区间、C4 杠杆 10.0×/15.4×；含 `--count` 字数门）。
- [readme](./docs/research/readme.md)、[knowledge-map](./docs/.agents/knowledge-map.md) 与 agent-harness 分组描述同步登记。

### Slack「AI in Slack」精读入库（256，I-261，2026-11-29）

- 新增 `docs/research/agent-infra/256-slack-ai-in-slack.md`：Slack Developer Docs「AI in Slack」分区（32 页，2026-11-28 快照，功能使用口径）首读——五条入口选路与起步（造 Agent、用 AI 造 Slack 应用、给 Slackbot 加本事、MCP 连通、workflow 与 Agentforce 等其他集成）；Agent 会话状态机（processing 须显式置回 active、一小时超时兜底、停止按钮依赖订阅事件）、上下文取用与流式十分钟写入窗口对整段发送、Slack Code 的 code channel 生命周期（上下文条与命令整组替换、session_id 幂等、带摘要归档）、MCP 两个方向（Slack MCP Server 与 Slackbot MCP Client：接入条件、四种鉴权、授权与 60 秒超时、每人 5 个 server）、渐进信任；硬限制速查、四条底层规律与批判边界（全为厂商自述、无实验、文档内部不一致）；源稿对账 77 行加增量 10 行由独立 Checker 复判至全部完整支持，另有四视角对抗复核确认 41 条并逐条处置；字数门 5000 内（4893，去链接口径 4871）。
- 新增配套原型 `assets/slack_ai_lab.py`（纯标准库确定性，selftest 全绿，D1–D5 破坏实验实测退化：漏置回 active 时加载提示 1 秒→3560 秒、长任务走流式 4/4→3/4、按 `code_channel` 识别 2/2→1/2、去掉逐次授权后未授权写操作 0→1 次、放行不按类时未经确认执行 0→2 次；结果 JSON 写入系统临时目录；含 `--count` 字数门）。
- 新增 archify 图 `slack-ai--capability-map`（AI in Slack 能力地图：五条入口主链与 MCP 两个方向的分流，candidate JSON 入 docs/diagrams/，finalize showcase 四门回执入库）并登记 [mermaid README](./docs/assets/mermaid/README.md)。
- [readme](./docs/research/readme.md)、[knowledge-map](./docs/.agents/knowledge-map.md) 与 agent-infra 分组描述同步登记。

### MoneyPrinterTurbo 精读入库（257，I-262，2026-11-29）

- 新增 `docs/research/video-production/257-moneyprinterturbo.md`：开源短视频生成器 MoneyPrinterTurbo（GitHub 仓库钉 commit `86f89116f`，MIT）首读：以配音长度为基准的流水线，做视频时大模型只写文案与搜索词、先合成配音并按落盘文件量时长、字幕由词时间拼回整句（全有或全无）、库存素材取够即停、画面切片排序补齐四步；五规律、两争议、五条没有证明的事；字数门 6000（实测 5994）。
- 新增配套原型 `assets/moneyprinter_turbo_lab.py`（纯标准库确定性，八场景 selftest 全绿，E1–E9 破坏实验实测退化：按最后一个词计时少备 1 秒、全量乱序同源重复 1→3、切片不反推速度 10→19 片或跳过 22.5 秒源画面、去预检先花 4 次外部调用）与 `--count` 字数门。
- 新增 archify 图 `mpt--pipeline`（workflow，candidate JSON 入 `docs/diagrams/`，finalize showcase 四门回执与双主题 PNG 入库）并登记 [mermaid README](./docs/assets/mermaid/README.md)。
- 信源原图沉淀：仓库 README「界面预览」两张截图（网页界面、HTTP 接口文档页，MIT，仅 JPG→PNG 格式转换）入 [source-figures/video-production/](./docs/assets/source-figures/video-production/)；[readme](./docs/research/readme.md)、[knowledge-map](./docs/.agents/knowledge-map.md) 同步登记。

### SkillCycle 精读入库（258，I-263，2026-11-29）

- 新增 [SkillCycle 精读与通俗拆解](docs/research/self-evolution/258-skillcycle.md)：arXiv:2610.09430v1（清华大学等，2026-10-07，CC BY 4.0）首读：训练时把文字技能放进提示词当老师、推理不带技能；学生学一段、技能库改一段的交替冻结；同权重师生的带符号词元级概率差负责定位、任务成败负责定向；状态感知路由先判适用再排优先级、并列弃权；规则改动先过概率粗筛，再在冻结的学生上过逐条闸与整库闸；WebShop 3B 无技能成功率 74.74% 的评测口径与边界；补读 OPID、Skill0、Skill0.5 全文与 Skill1 摘要及 WebShop、ALFWorld 一手论文。对账：独立审计（四镜头 40 条候选逐条对抗核验，84 个代理）、八批独立 Checker 源稿对账 144 行、Phase 5 增量核对 36 行（3 行按回执改正后未复判）。验收：成文精修后盲评 3 章六票全偏好成稿；外行四测 9 题通过 6 题，读懂复述、听知复述、看会预测 3 题记已知局限（全部由 LLM 代理作答，未经真人验证）；字数门 6000 内（5999）。
- 新增配套原型 `docs/research/self-evolution/assets/skillcycle_lab.py`（纯标准库确定性，selftest 全绿；D1–D5 破坏实验实测退化：路由不看适用条件 0.00%、丢掉差值负号 38.89%、不做成对验证 0.69%、去掉分族护栏 88.89% 但放行 clean 族转败、不修订技能库 48.61%；含 `--walk` 单步走查与 `--count` 字数门）。
- 新增 archify 图 `skillcycle--gates`（一条规则改动怎样入库：诊断、概率粗筛、成对环境验证、入库或退回四泳道，finalize showcase 四门回执入库）并登记 [mermaid README](docs/assets/mermaid/README.md)。
- 信源原图沉淀：论文原文图 2、图 3、图 6（两页）入 [source-figures/self-evolution/](docs/assets/source-figures/self-evolution/)（CC BY 4.0；图 6 第 2 页裁去空白页边）；[readme](docs/research/readme.md)、[knowledge-map](docs/.agents/knowledge-map.md) 同步登记。
- 2026-12-04 补登记与位次去重：[mermaid README](docs/assets/mermaid/README.md) 范围段与 `self-evolution/` 分节标题补上 No Second Run 精读（146）与 RSI Control 精读（259）；`258` 的 `sidebar_position` 由 10 改 11（10 与 146 同位次），`259` 相应由 11 顺延到 12。

### RSI Control 精读入库（259，2026-11-15）

- 新增 `docs/research/self-evolution/259-rsi-control.md`：arXiv:2610.27735v2（Scale AI Research，Kaiwen Zhou 与 Udari Madhushani Sehwag）首读——AI Control 视角评估模型自主递归自改进（RSI）中的潜伏破坏风险：RSI Control Arena 评测竞技场（14 项主任务 × 16 类侧任务 = 22 组合）、三门联合裁决（达成度 1.645σ / 主任务保真度 / 严格 2% FPR 隐蔽度）、破坏杠杆（数据修改 57% vs 奖励塑形 15%）、沙袋合法化伪装（Claude Opus 5 平滑损失+检查点融合案例）、双通道监视（轨迹监视规避后 TPR 暴跌至 16%–28%、思维链透视达 91%–99% 但易受后继反侦察反制）、复合级联风险（后继者被训练为更致命破坏者：狂热目标传递、隐蔽信号与隐藏推理步骤）；五规律三争议四批判边界；字数门 5000（实测 4659 达标）。
- 新增配套原型 `docs/research/self-evolution/assets/rsi_control_lab.py`（纯标准库确定性，selftest 全绿，E1–E5 破坏实验实测退化）。
- 新增 archify 架构图 `rsi-control--arena-framework`（双轨任务分发、全链路破坏实施、双通道审计与代际复合风险，finalize showcase 交付，双主题 PNG 入库）并登记 [mermaid README](./docs/assets/mermaid/README.md)。
- 信源原图沉淀：arXiv HTML 版 Figure 1–6 原图烘焙纯白底 PNG 入 [source-figures/self-evolution/](./docs/assets/source-figures/self-evolution/)（用户明示授权入库，署名版权归原作者，仅作学习引用）；[readme](./docs/research/readme.md)、[knowledge-map](./docs/.agents/knowledge-map.md) 同步登记。
- 2026-12-02 目录结构重组：[259](./docs/research/self-evolution/259-rsi-control.md) 按 guided-learn 固定九节模板重排（三个机制章并为「核心机制」3.1–3.3，新增关键实证数据表与成立条件，文末补「参考」），只动目录与编号、事实零增删；同步勘误正文一处口径措辞（筛选 57% 与合成 41% 为安装率）；字数门 5000 改按各 lab 的 count 口径复测 4754–4908 达标（原登记 4659 出自整文件不剥口径，同口径复测 5134）。
- 2026-12-02 改编号 259：与 PR #1256 的 `146-no-second-run-pretraining-rsi.md` 同目录撞号，文件改名 `259-rsi-control.md`、`sidebar_position` 由 10 让位为 11，research readme、knowledge-map、mermaid README 与图源注释、source-figures README、issue 摘要同步改链。

### claude-code-harness 系列片头空白压缩与配音提速 1.25×（I-255，2026-11-08）

- 片头：20 集 `video/src/timing.json` 的 `leadInSec` 23.5→18.7，口播收声到正文起声由约 5s 压到约 1s（ch01 实测 1.03s）；片头组件字节不变，26 路径孪生门与旧系列五集不受影响。
- 配音：新增 `apps/negentropy-influence/scripts/tempo_audio.py`（以 tts-store raw take 为源的 atempo 后处理，幂等，`--check` 为渲染前门；实现已归 vibe-video，本仓脚本只做转发，见 I-268），速率 SSOT 为各集 `timing.json narrationTempo=1.25`，回写 manifest 使两侧 timeline 自动一致。
- 预算窗：20 集 `pipeline.toml` `chars_per_min` 254→318、`target_minutes` [4.4, 5.6]→[3.5, 4.7]；各集 README 流水线在 `tts` 后固化 tempo 步骤。
- 全量交付：ch02–ch20 批处理重渲一次过零 FAIL（成片 3:51–4:19 落投影窗、间隔 1.01–1.06s、QA 三门全 FAIL 0），20 张接触表评审无截断；`deliver` 归档 ch01 v4、其余 v2，旧版原样保留。

### 013 沉淀轴吸收 Anthropic Agent 记忆精读（I-254，2026-11-08）

- [Context Layer 蓝图](docs/research/cognitive-context/013-context-layer-blueprint.md)吸收精读 254（Anthropic《The components of agent memory》，PR #1236）四处：§8.2 新增巩固**消费端**动作类型学（纠错/建表征/晋升/按目标聚焦/补缺）与三条写入纪律（对账源=会话转录等原始事件日志；并发写按对象分页、单写者、逐字引用；产出先评审后切换（「先评审」为本文引申），与水位提交点/注册门同属「确认先于生效」家族而非同口径）；§8.3 补 salience 行为判据（屏幕能重读的不存，各一局对照 4 枚徽章对 1 枚）；§4.3 第 3 问补「降级而非截断」形态（细节下移留指针，Claude Code 超限提示重写索引且超出部分不载）；§8.5 补指令面人工进化实例（反思→改指令→重建→重评分 72%→100%）与 steering 引导原则（对强模型只告知存在、不规定用法）。全部限定词随行（厂商自述、各一局、单例、每柱 1–3 次运行、research preview），经对抗核验两轮（首轮 9 处、评审轮 3 处表述收紧，另补 as-of 戳同步与参考节 IEEE 登记）。

### Anthropic Agent 记忆精读入库（254，I-253，2026-11-08）

- 新增 `docs/research/cognitive-context/254-anthropic-agent-memory-components.md`：Anthropic Engineering《The components of agent memory》（Lance Martin，2026-11-06）首读——记忆四层（转录/笔记/表征/常驻注入）× 会话后 dreaming 五动作；写规则即预测、少而准、steering 对强模型只告知存在、转录当真相纠错、wiki 利跨文档不利单文档且可膨胀 1.77×、并发写丢事实与常驻层预算；补读 CL-Bench 论文（arXiv 2606.05661）、Dreams 与 Claude Code memory 官方文档、knowledge-wiki 与 dreaming cookbook、sleep-time compute；137 行独立 Checker 源稿对账；字数门 4000 内（3862，去链接口径 3808）。
- 新增配套原型 `assets/agent_memory_lab.py`（纯标准库确定性，selftest 全绿，D1–D4 破坏实验实测退化：全存 条目 6→129、对账不看转录 空转 3 次未到达、共享页 存活 12/12→6/12、索引不降级 关键条目不可见，含 `--count` 字数门）。
- 新增 archify 图 `amc--five-dreams`（记忆四层 × dreaming 五动作，finalize showcase 四门回执入库）并登记 [mermaid README](./docs/assets/mermaid/README.md)。
- 信源原图沉淀：Anthropic 博客原文图 1/3/4/5/8/10/11/14 入 [source-figures/cognitive-context/](./docs/assets/source-figures/cognitive-context/)（用户 2026-11-08 明示授权，署名 © 2026 Anthropic PBC，仅作学习引用）；[readme](./docs/research/readme.md)、[knowledge-map](./docs/.agents/knowledge-map.md) 同步登记。

### 知识库平台吸收 Omnimodal Embeddings 综述增强（I-252，2026-11-07）

- [技术方案](docs/concepts/design/knowledge-base-platform.md)吸收精读 253（arXiv 2611.00172）评估结论（25 代理映射+对抗核验，21 条映射 7 存活/12 降级/2 驳回）：§4.4 新增 golden set 举证纪律——调参子集与留出子集固定拆分（防门禁基线被调参过拟合）、图片腿双向互检且单向命中不作通过证据、期望标注圈定易混淆负例、回归门加报 RRF 融合相对最好单腿的 Δ；图片召回用例按域分组断言；「golden set 标注口径变更」纳入必须过回归门条款。
- 认知升级：§8 风险行「跨模态中文嵌入质量未证」补与语言无关的结构性上限（双塔 modality gap 为几何事实、常用低温配方下训练更久不可消除，图片腿阈值独立定标）；§7 M3 视觉检索档补「实证+判据」双锚与触发条件；§0 非目标补全模态融合嵌入不做预留（触发条件式，防 scope creep 与供应商营销宣称）；§9 尾补版面/结构模态选路判据。
- 循证：新增 IEEE 引用两条——[24] Liang et al. Mind the Gap（NeurIPS 2022，modality gap 一手）、[25] Zhang et al. From Fragmentation to Fusion（arXiv 2611.00172）。

### Omnimodal Embeddings 综述精读入库（253，I-251，2026-11-07）

- 新增 `docs/research/multimodal-models/253-omnimodal-embeddings-survey.md`：arXiv 2611.00172v1（Ant Group × 上交/ANU/同济/NUS 立场综述）全文首读，碎片化三孤岛诊断（1,352 篇普查跨模态 <5%）与四轴收敛、五件套解剖、3C 能力阶梯 × 三条统一路径（变换→对齐→联合融合，Δcomp 为真融合判据）、modality gap 三成因、五规律三争议；45 行 Checker 源稿对账全绿（[readme 十节](./docs/research/readme.md)、[knowledge-map](./docs/.agents/knowledge-map.md) 同步登记）
- 新增配套原型 `assets/omnimodal_embeddings_lab.py`（纯标准库确定性，selftest 26 断言全绿，E1–E5 破坏实验实测退化：错配正对检索 1.0→0.0 无报警、交互项清零退化为相加检索）与 `--count` 字数门（口径沿用 179/181/250/251，5981/6000）
- 新增两张 archify 图全套（`oe--anatomy-five-parts` architecture + `oe--3c-three-paths` workflow：mermaid 文本源、candidate JSON、finalize showcase 四门回执、双主题 PNG）并登记 [mermaid README](./docs/assets/mermaid/README.md)
- 信源原图沉淀：arXiv HTML 版 Figure 1/3/5/6（外链 SVG 经无头 Chrome 渲 PNG，arXiv 非独占分发许可逐图署名）入 [source-figures/multimodal-models/](./docs/assets/source-figures/multimodal-models/)，正文 §2/§4 嵌入

### Agent-Reflex 精读入库（252，I-250，2026-11-06）

- 新增 `docs/research/agent-harness/252-agent-reflex.md`：arXiv 2610.17953v1（RUC-NLPIR 系 12 人）首读——RSD 真实故障注入与跨模型同任务成败配对挖环境级技能、ReSFT 三采样与特权剥离、ORPO 混合组整组归一 RL + 同 token 双上下文重打分蒸馏；五基准 40.2→58.6、噪声基准 12.3→29.1；五规律两争议五批判边界；与 179 互链；字数门 6000（实测 5959）。
- 新增配套原型 `assets/agent_reflex_lab.py`（纯标准库确定性，selftest 15 断言全绿，六消融对齐论文 Table 3、D5 特权依赖对照与 K2 注入率实验，含 `count` 字数门子命令）。
- 新增两张 archify 图全套（`agent-reflex--pipeline` 三阶段管线 + `agent-reflex--three-samplings` 三采样对照，workflow 型，finalize showcase 四门回执入库）。
- 信源原图沉淀：e-print 矢量 PDF 渲染 Figure 1/3/4/5 入 [source-figures/agent-harness/](docs/assets/source-figures/agent-harness/)（arXiv non-exclusive-distrib 1.0，经用户 2026-11-06 明示授权入库，仅作学习引用；source-figures 与 doc-media-assets 两处规约同步开「用户明示例外」通道）。

### Physical AI monograph 精读入库（251，I-249，2026-11-05）

- 新增 `docs/research/physical-ai/251-physical-ai-monograph.md`：arXiv 2610.27045v1（52 人定名之作，CC BY 4.0）12 章全文精读，Definition 1.1 与四向边界、闭环四要素三尺度反馈、世界模型「保留答案」准则、数据金字塔与基础模型谱系、评估安全与 Physical AGI；五规律三争议、39 行 Checker 源稿对账全绿（[readme 十二节](./docs/research/readme.md)、[knowledge-map](./docs/.agents/knowledge-map.md) 同步登记）
- 新增配套原型 `assets/physical_ai_lab.py`（纯标准库确定性，selftest 11 断言全绿，D1–D5 破坏实验实测退化）与 `--count` 字数门（口径沿用 179/181/250，5656/6000）
- 新增两张 archify 图全套（`pai--closed-loop-elements` workflow + `pai--methodology-stack` architecture：mermaid 文本源、candidate JSON、finalize showcase 四门回执、双主题 PNG）并登记 [mermaid README](./docs/assets/mermaid/README.md)；新分组 `physical-ai/`（position 12）
- 信源原图沉淀：arXiv HTML 版 Figure 1.1/1.5/4.2/5.3（CC BY 4.0）经甄选入 [source-figures/physical-ai/](./docs/assets/source-figures/physical-ai/)，正文 §1/§2/§4/§5 嵌入并逐图署名（同构无增量与无图件者不入），字数门收于 5909/6000

### 知识库平台图文混合索引与扩展能力预留（I-248，2026-11-04）

- 范围调整（[技术方案](docs/concepts/design/knowledge-base-platform.md)）：「多模态知识语义索引」移出非目标——图文混合索引进 M2（图片资产内容寻址抽取、VLM caption 过 PII 脱敏、CLIP 族跨模态向量腿独立模型空间、RRF 名次融合、图片腿回归），M3 可选页面级视觉检索演进（ColPali/VisRAG）；新增 §9 后续扩展能力章：知识图谱联邦（仓内 037 联邦 KG 作参考件）、源系统回写/hook（outbox+出站签名白名单预留）、云厂商托管知识源（Connector SPI 一类 Source）。
- 不变量联动：version_key 纳入媒体清单哈希（图片单独替换产新版本，不被「未变即短路」吞掉）；LLM/VLM 派生物缓存键泛化为 (hash(派生输入+源侧 metadata), pipeline_ver)——caption 键含 alt+邻接语境，防同图异语境陈旧命中；§2.2 合规级联清单增图片资产与 caption（截图 PII 转写高危面）；[ADR-0001](docs/concepts/design/knowledge-base-platform-adr-0001-data-model.md) D1/D3/否决表 同步修订并补验证项⑤。
- 实施计划（[M1–M3](docs/concepts/design/knowledge-base-platform-implementation.md)）：新增 P2-8（M2 图文混合索引）与 P2-9（M3 可选视觉检索）任务行；P1-1/P1-7/P2-2/P3-4 措辞与交付物同步、M2 退出门加图文腿判据、关键路径/风险表/Next Actions/工期（§0 M2 26→28 人周）联动。
- 两图重渲过 archify 四门（showcase）：architecture 图 L0 增「工单 / SaaS 知识源」「云厂商知识源」两源、向量 ANN 标注图文跨模态；roadmap 图 I1/I2 卡片同步图文项；candidate/HTML/双主题 PNG/回执同批更新。
- 循证：新增 CLIP、ColPali、VisRAG、GraphRAG 四条 IEEE 引用（arXiv 页面逐字段实测）；035/034 存量调研以节级锚收口引用并注记证据等级（定位段扩写）。

### Jev 精读换代重写（200，上游 Jev 1.14.0，I-247，2026-11-03）

- 重写 [200 Jev 精读与通俗拆解](docs/research/agent-infra/200-jev-system-one-model.md)：上游实质换代（Jev 1.14.0，2026-10-14——模型版本化 `jev-latest`/`jev-preview` + 实验性 images 输入/Box 定位类型/262k 危险区长上下文 + 60/30 天弃用预警）触发 guided-learn §7 换代重写协议；四桶继承审计 21 单元（保留 5/更新 12/删除 3/新增 1），总类比剧场、遴选纪要与费曼考评实录按现行规约移出正文（git 历史留档），1.14 新证据两说并陈融入受影响章；字数门 6000 内（5924，179 口径 count_words，`jev_lab.py` 新增 `--count` 机器门）。
- 证据闭环：Checker 三路对账 35/36 PASS（唯一 FAIL 的「1.13 对 Box 400 拒答」活站无载已删）；JevBench v1.4 密封集退役、v1.8 对 1.14.0 三线实测入库（文字板 70.2 居 18、低于 1.13 的 71.4；图像板 24.3 对 26.4；Box 赛道仅 1.14 一行 75.71）；jaggedness 页 10-02 重写删去 refund/not_refund 1.19 与 0.22/0.01 表（改带时效表述并归档 Wayback 旧版）；laya 钉版 `55cf4c4` 已从上游历史消失（实测数字改锚仓内归档）；adapter 钉版 `e1d4cc9` 未变、公式锚点重验。
- 涟漪面：机制章编号 §3–§6 保持不动，实证数字前移 §7、实验室 §8、规律争议 §9；mapping-negentropy.md §7→§9 指针与版本钉、mermaid/.mmd 钉点、`jev_laya_replica.py` 注释（§9→§8）同步；外行四测 T1–T4 与盲评出闸、保真核对五检全绿；knowledge-map/readme 登记行更新。

### episodes 两级化路径深度回归修复（I-246，2026-11-03）

- 修复 [I-246](docs/.agents/issue.md#I-246)：#1220 把 `episodes/` 由一层 `<slug>-video/` 重组为两层 `<series>/<slug>/` 后，仓内按层数编码的规则（gitignore `*`、pre-commit `[^/]+`、脚本 `parents[5]`）整体失配；只读审计（4 模态 finder + 逐批对抗核验 + 完整性 critic）定位 9 类回归，按四批提交修复。
- 忽略与钩子：`.gitignore` audio/`*-end.png` 目录规则改 `**`（与 vibe-video 工作区模板同形），lab2 日志白名单与两集 archify html 忽略改新路径，补回 #1220 丢失的 dream-rsi 论文 PDF/html-split 忽略（版权）；pre-commit 空白钩子 exclude 与 influence ruff `files:` 改 `{1,2}` 两档（115 个分集脚本重回 lint/format 门）。
- 复原与退跟踪：自 `c30489f9c^` 逐字节复原 6 份 E1 lab2 一级证据日志（`number-reconciliation.md` 规则 5 死链 6→0，净 worktree 提交不再需要 `--no-verify`）与 multiagent 13 份被剥 195 行行尾空白的 archify html；二十讲 1120 个 TTS 元数据（manifest/.sha/.engine）退出跟踪、文件留盘。
- 孪生门：`series-intro-seed` 组由 7 路径扩至 26 路径（种子 + 旧系列五集 + 二十讲），登记表/pre-commit/CI 三面同步，intro README 改不写死计数。
- 脚本：4 个分集 `patch-archify-html.py` 仓库根定位改为向上找 `.git`（原 `parents[5]` 落到 `apps/`，脚本必崩）。
- 链接与指针：二十讲 60 个 md 中被剥光前导 `../` 的 287 条裸相对链接按 git 跟踪目标重算（零未解析/零歧义）；11 个分集 README 复现命令与 horizon `--project` 改两级路径；29 个 agent-skills `.mmd` 首行 source 指针、issue.md I-162 链接改新路径；influence README 与 knowledge-map 作品总览去写死集数。
- 勘误：「二十讲系列目录重组」条目所记「规则 5 死链 312→0」为假绿——规则 5 只认 `./`、`../` 开头的链接，被剥 `../` 的 287 条裸链接整体漏检；本次修复后二十讲目录相对链接 287/287 可解析。
- 机制遗留：规则 5 漏查裸链接且只查磁盘存在性、同名组目录 orphan 扫描不下钻、source-archive 测试 glob 单层、tts-store 以集目录叶名为键（改名即孤立；本机已建 13 个软链（链接名=新 slug、目标=原 `*-video` 目录，目录本体不动））——属 vibe-video 机制缺陷，经 RSI 回流。

### 知识库平台两份 ADR 入库与 knowledge 写端点鉴权修复（I-245，2026-11-02）

- 修复 [I-245](docs/.agents/issue.md#I-245)：knowledge 写端点鉴权缺位——聚合层统一注入 `knowledge:write` 守卫（默认拒绝）、机器调用方每进程随机 service token、写路由覆盖门测试；035 §11.1 与代码对齐。
- 新增 [ADR-0001 核心数据模型](docs/concepts/design/knowledge-base-platform-adr-0001-data-model.md)：version_key 含 document_id+产品域+ACL、确定性 chunk_id（document_id+text_hash+序位）、文档粒度同事务原子换版；依据差距分析中三类连锁事故实证。
- 新增 [ADR-0002 真 BM25 选型](docs/concepts/design/knowledge-base-platform-adr-0002-bm25-engine.md)：三路取证+对抗核验（61 项：50 confirmed / 11 corrected / 0 removed）；pg_textsearch（PostgreSQL License）主选、OpenSearch（Apache-2.0）扩容；pg_search 因主流托管七家全不可装、Community 无索引复制、AGPL 对私有化交付不友好不作主选；AGPL 义务边界三情形表；证据 JSON 随文档入库。方案 §3.1/§6/§8 与实施计划 P2-4/前提/风险同步。

### 知识库平台差距分析与 M1–M3 实施计划入库（design + 035 指针，2026-11-02）

- 新增 [差距分析与补充诊断](docs/concepts/design/knowledge-base-platform-gap-analysis.md)：以方案为标尺对 Negentropy 知识子系统做五域取证（82 项判定：3 implemented / 28 partial / 19 divergent / 32 missing，工作量 S11/M36/L29/XL6）+ 逐域对抗复核（另补 16 条遗漏事实）；44 条反向经验（24 high）沉淀回方案与实施铁律；24 条 035 文档漂移附录（RBAC 未挂、kb_* 函数未入迁移、knowledge.embedding 无 HNSW、版本快照路径损坏、visibility 交集零执行等）；机器可审计证据 [JSON](docs/concepts/design/knowledge-base-platform-gap-evidence.json) 随文档入库。
- 方案正文按反向经验回写（字数门 7000 内，6796）：机器调用方第四身份平面、Agent/MCP 第四种嵌入形态、chunk_id 确定性派生、原生快路径随迁移交付且降级可观测、重建判据=模型标识、跨索引名次融合、置信禁归一化分、权限参数必填、路由鉴权覆盖门、逐腿回归断言、蓝绿起步档=文档粒度原子换版等 12 处。
- 新增 [M1–M3 工程实施计划](docs/concepts/design/knowledge-base-platform-implementation.md)：独立新建平台（Negentropy 为参考实现与经验库）；六工作流 × 三里程碑任务分解（含参考件锚点与工作量）、量化退出门、关键路径、16 条工程铁律、风险与 Next Actions；配套 archify roadmap 图（横版三泳道×六列，finalize 四门回执，candidate JSON 入 docs/diagrams/）。
- 035 补对标指针一行（漂移整改另开 Issue，本文不代改）。

### 知识库平台技术方案与四支柱竞品理论调研入库（design + knowledge-graph 036，2026-11-02）

- 新增 [知识库平台技术方案](docs/concepts/design/knowledge-base-platform.md)（独立通用参考架构，正文字数门 7000 内）：五层架构（源/文档管理/索引构建/检索服务/应用集成）+ 权限与评测双横切平面；P1 Connector SPI 三同步模式（webhook/增量拉取·CDC/全量重扫）+ 内容寻址不可变版本库 SSOT + 草稿→评审→发布与 staleness 验证态治理；P2 BM25(F)/元数据/向量 ANN/地理空间四路索引 + 蓝绿索引版本 + 过滤基数自适应路由 + pgvector iterative scan×PostGIS 单 SQL 三路；P3 多产品 Channel 一等实体 + 逐断言引用锚定 + 阈值拒答回流文档待办 + RAGAS/golden set 回归门；P4 身份四平面（内部 RBAC/匿名产品域/登录客户 ABAC/机器调用方）+ 源 ACL 镜像→版本快照→chunk 物化→引擎内 pre-filter fail-closed→权限快照 token→双审计；19 条 IEEE 引用。
- 新增 [036 竞品与理论调研](docs/research/knowledge-graph/036-knowledge-base-platform-competitors.md)：七维并行扫描（企业平台/云检索服务/客服 AI/检索理论/过滤 ANN×ACL/分块同步评测/地理空间）95 条发现 + 逐维对抗核验（78 confirmed / 17 corrected / 0 removed，corrected 项已按修正口径入正文），四张对比矩阵 + 31 条理论引用，复用 034/035/030–032 存量不重复。
- 两张 archify 图入库（`knowledge-base-platform--architecture` architecture、`knowledge-base-platform--permission-chain` workflow，finalize 四门回执齐，candidate JSON 入 docs/diagrams/，dark/light PNG 均 ≤1280 KiB）。
- 方案经三镜头对抗评审（架构完备性 / 权限安全红队 / 引用对账）与二轮复审：修正检索次序（pre-filter 下推四路召回在前）、补 ACL 三类主体与匿名/客户判定式、version_key 纳入 ACL、蓝绿追平与回滚重放、撤销覆盖表、增强 token 约束、缓存与会话隔离、间接提示注入防线、PII 与保留期等。
- 登记面：concepts readme 设计 RFC 表、research readme 第四节、knowledge-map 系统概念与设计节、mermaid README design 分节。

### PowerContext（OceanBase 上下文运行层）精读与通俗拆解入库（016，2026-11-01）

- 新增 [016 精读](docs/research/cognitive-context/016-powercontext-context-runtime.md)（oceanbase/powercontext v1.4.1，钉点 master `5032075ad`，Apache-2.0；官网中文文档 + README + 13 篇核心 RFC + evaluation/ 共 78 文件全量通读）：把决定/约束/证据/进展做成服务端带版本 Artifact——Scope 只选数据不授权、Source 捕获≠生成、七类家族 `FAMILY/ID@REVISION` 不可变寻址；生成·评审·执行三权分立（Candidate 收件箱 + `expected_version` 乐观锁、批准≠安装≠执行）；PreparedContext 字节预算有界召回 + 充分性闸门（强匹配 0.70 参与差距判定、两轮有界扩展）与容量契约；Handoff 四步循环与 hint 全有或全无；实证 LoCoMo 90.78% 对全量重放 52.9%、SWE-bench Pro +4.38pp（非官方提交）、LoCoMo Plus 自供未复核等边界自曝；五规律三争议，字数门 5000 内（4962）。
- 配套纯标准库原型 [powercontext_lab.py](docs/research/cognitive-context/assets/powercontext_lab.py)（五机制 M1–M5、21 断言全绿、D1–D5 破坏实验：D2 无评审门未批准提案进召回、D3 无预算 468B→2769B、D4 截断丢「禁止压测」限定）；archify workflow 图 `powercontext--review-gates`（finalize 四门回执齐）；9 张信源原图入 source-figures（4 张官方 SVG 无头 2× 栅格化 + 5 张博客图降采样 1400px）。
- 登记面：research readme 第一节、knowledge-map Research 节与原图资产库行、mermaid README cognitive-context 分节、source-figures README。

### dsh-superagent（DeepSeek Super-agent 原型）精读与通俗拆解入库（agent-harness 182，2026-11-01）
- 新增 [182 精读](docs/research/agent-harness/182-dsh-superagent.md)（deepseek-ai/dsh-superagent-prototype，main@6337fc8，MIT，2026-10-31 开源）：注意力公理 → 两道闸（Gate 程序管人 / Assessment 模型管事，正文骗不了代码闸）→ 订阅扇出（上下文≠权限、bot 不复活已结束工单）→ Mandate 不可变票据（变更只通知不撤单、复活按当日重验）→ 异步执行环（5s 转后台/30min 上限/人类加塞槽/路由禁等待）→ 先记账后干活（Effects/Outbox）；文章的 Watchdog/投机执行/存算分离在仓库 0 实现（grep 实测）作为「文章 vs 仓库」核心证据链；微信文章原文反爬不可达，数字全走【三】级归因（p95 15.7 vs 29.5 分钟、cache +37%、Router +30%，合成消息测试）；五规律三争议，字数门 5000 内（4913）。
- 配套纯标准库原型 [dsh_superagent_lab.py](docs/research/agent-harness/assets/dsh_superagent_lab.py)（纯函数核心 1:1 移植，809 条测试用例行为对账；D1–D5 破坏实验实测退化）；两张 archify 图四件套入库（`dsh-superagent--message-lifecycle` workflow、`dsh-superagent--attention-lifecycle` lifecycle，finalize 四门回执齐，candidate JSON 入 docs/diagrams/）。
- 登记面：research readme 第九节、knowledge-map Research 节、mermaid README agent-harness 分节、issue I-244。

### claude-code-chapters 继《Agent Loop：一个循环，让 Agent 开始了心跳》《Tool Use：多加一个工具，只加一行》《Permission：三道闸门，动手之前的裁决》《Hooks：扩展不进循环》《TodoWrite：把计划摆回模型眼前》《Subagent：过程隔离，只回结论》《Skill Loading：目录常驻，全文按需》《Context Compact：先整理，再总结》《Memory：索引与按需加载》《System Prompt：提示是拼出来的，不是写死的》《Error Recovery：报错先分类，循环不亡》《Task System：从执行清单到可认领的契约》《Background Tasks：慢命令丢后台，结果走通知》《Cron Scheduler：按时间表生产工作》《Agent Teams：文件收件箱与持久队友》《Team Protocols：对上号，才改状态》《Autonomous Agents：自己看板，自己认领》《Worktree Isolation：一个任务，一个房间》《MCP 与插件：发现、命名、组装》后 ep20《综合回合：机制很多，循环一个》终章收官交付 v1（2026-11-02）——二十集系列全部交付

- ⑥ 22 镜六场景分镜（零建图；G1 RISKY 0 放行——终章反串线从严扫描全过：回闪十八枚机制剪影零文字、零前集标题零集数序号、series-layers next=null 终章处置；3-A 输入条 caption-dup 豁免预注；judge 零微改进 v2 基线直冻）。⑦ me-bright/story TTS 56 句实测口径 5.0 分落窗。⑧ 环形走廊双态画法（远景环体细线四拍/近景走廊、中线即陶土橙环体——LoopRing 母题本体零改动外层包装）/十八机制剪影族（灰调零文字）/挂点槽+合流紫归位/岗亭输入钩子/三间准备室/恢复垫四徽章/岔口判读台正反同帧/三车道执行段/三圈走查（一句真输入拆两签四段全程可追）/名册 27 格+演进链 8→14→18→27/消融左红右绿/while True 五行代码剪影/五段组弧零文字装置族 + 片头孪生（组五 groupOf(20)=5、五大组进度全亮）。
- ⑨ QA 修复 2 项：merge 色 #8260E8→#9074EE（对 bg 对比度 4.31→5.33 过 4.5 可达性门——series.json accents/storyboard 契约/theme.ts/planning §三/series.md 索引行五处同步、全工作区零残留）；storyboard「逐站点亮」→「逐槽点亮」（规则 7 词面）。三路走查 0 RISKY 0 WARN（一致性八项+终章专项全过——十八剪影组件源码级零文字、5-C 无下期卡、20 层 title 与 series.json 全量对账 mismatch=0；layman 诚实纠偏——自行作废一段无工具调用支撑的捏造读数并以真实重测覆盖）。
- ⑩ 终渲 302.5s / 5 分 2.5 秒落窗 [4.4,5.6]；deliver 归档 `~/Documents/video/claude-code-chapters/综合回合：机制很多，循环一个 v1.mp4`。

**系列收官**：《Claude Code 的 20 个核心机制》二十集（ep1 v3 + ep2–ep20 各 v1）全部交付，2026-10-30 建档 → 2026-11-02 全系列收官；全程零建图原生 Remotion 路线、克隆声配音、每集三路走查+机器门、四道 QA 门终态全绿。
### claude-code-chapters 继《Agent Loop：一个循环，让 Agent 开始了心跳》《Tool Use：多加一个工具，只加一行》《Permission：三道闸门，动手之前的裁决》《Hooks：扩展不进循环》《TodoWrite：把计划摆回模型眼前》《Subagent：过程隔离，只回结论》《Skill Loading：目录常驻，全文按需》《Context Compact：先整理，再总结》《Memory：索引与按需加载》《System Prompt：提示是拼出来的，不是写死的》《Error Recovery：报错先分类，循环不亡》《Task System：从执行清单到可认领的契约》《Background Tasks：慢命令丢后台，结果走通知》《Cron Scheduler：按时间表生产工作》《Agent Teams：文件收件箱与持久队友》《Team Protocols：对上号，才改状态》《Autonomous Agents：自己看板，自己认领》《Worktree Isolation：一个任务，一个房间》后 ep19《MCP 与插件：发现、命名、组装》制作轮收官交付 v1（2026-11-02）

- ⑥ 20 镜六场景分镜（零建图；G1 修 RISKY1+WARN4 放行：R1 宿主名单第三条目 deploy/check→deploy/status（main 轨 code.py L205-210 与 gl-notes B.3 双源铁证——名单上屏即事实，两世界不混编）+教学版口径角标；0-B pushIn 动机错引修正；E5 轮次口径闭合为 B.2 显式引用；est 1317 字）；judge 三词锚同步（p1-06 白名单外/p2-06 没写过一行/p3-06 旧缓存）。⑦ me-bright/story TTS 54 句实测口径 4.9 分落窗。⑧ 前缀挂牌三段逐字拍上/归一网格字符级翻写（斜杠圆点拦下逐字符换下划线）/字符窗 0..64+拒收红牌（教学版口径）/统一工具池灌装-重灌-涟漪/对照表双列翻译/调用链四段去回同线+0 行签/旧池 Unknown tool 消融双轨（左调用1成功0↔右重建成功1+双断言签）/六通道矩阵/宿主名单三绿一黄装置族 + 片头孪生（组五 groupOf(19)=5）。
- ⑨ QA 零修复：机器门全绿（2 粗指纹 WARN diff max 204 驳回）；一致性八项全 OK（底座十九集单指纹、R1 名单三绿一黄与 main 轨口径三方一致、孪生四拷贝一致）；layman 0 RISKY 0 WARN（消融方位正确、环上唯一高亮段成立、MCP 徽记为唯一契约英文例外、自行撤回一处提问诱导假阳性）。
- ⑩ 终渲 294.6s / 4 分 54.6 秒落窗 [4.4,5.6]；deliver 归档 `~/Documents/video/claude-code-chapters/MCP 与插件：发现、命名、组装 v1.mp4`。

### claude-code-chapters 继《Agent Loop：一个循环，让 Agent 开始了心跳》《Tool Use：多加一个工具，只加一行》《Permission：三道闸门，动手之前的裁决》《Hooks：扩展不进循环》《TodoWrite：把计划摆回模型眼前》《Subagent：过程隔离，只回结论》《Skill Loading：目录常驻，全文按需》《Context Compact：先整理，再总结》《Memory：索引与按需加载》《System Prompt：提示是拼出来的，不是写死的》《Error Recovery：报错先分类，循环不亡》《Task System：从执行清单到可认领的契约》《Background Tasks：慢命令丢后台，结果走通知》《Cron Scheduler：按时间表生产工作》《Agent Teams：文件收件箱与持久队友》《Team Protocols：对上号，才改状态》《Autonomous Agents：自己看板，自己认领》后 ep18《Worktree Isolation：一个任务，一个房间》制作轮收官交付 v1（2026-11-02）

- ⑥ 21 镜六场景分镜（零建图；G1 修 RISKY1+WARN7 放行：R1 房号字段双色契约冲突裁决——卡体钢青〔任务侧〕/字段值描边兰紫〔绑定语义〕三处正文+契约行同步；p4-05/p4-07 词锚修正；环体指针 5-A 终态回指主目录；1-D 拦截载荷上屏例外；narration P3 消融备注左右向纠正）；⑦ me-bright/story TTS 50 句实测口径 5.0 分落窗；⑧ 账本+房槽挂靠/分支线/建房三件链（auth-refactor worked example）/名字门禁 1..64+白名单带+路径穿越弹回/双房双线并行作业/拆房双计数器/三出口门卡/守卫消融双轨/WorkRing 指针包装装置族 + 片头孪生（组五 groupOf(18)=5）。
- ⑨ QA 零修复：机器门全绿（2 处粗指纹 WARN 经 diff max 226 驳回）；三路走查 0 RISKY（layman 4 WARN 全闭合：3-B 门③与确认开关源码在位证、1-D 要素句中帧 OCR 在场、金句卡 serif 源码证、5-A 卡体绿描边=完工态 mixHex 声明设计）；一致性八项全 OK（R1 落地实证）。
- ⑩ 终渲 298.7s / 4 分 58.7 秒落窗 [4.4,5.6]；deliver 归档 `~/Documents/video/claude-code-chapters/Worktree Isolation：一个任务，一个房间 v1.mp4`。

### claude-code-chapters 继《Agent Loop：一个循环，让 Agent 开始了心跳》《Tool Use：多加一个工具，只加一行》《Permission：三道闸门，动手之前的裁决》《Hooks：扩展不进循环》《TodoWrite：把计划摆回模型眼前》《Subagent：过程隔离，只回结论》《Skill Loading：目录常驻，全文按需》《Context Compact：先整理，再总结》《Memory：索引与按需加载》《System Prompt：提示是拼出来的，不是写死的》《Error Recovery：报错先分类，循环不亡》《Task System：从执行清单到可认领的契约》《Background Tasks：慢命令丢后台，结果走通知》《Cron Scheduler：按时间表生产工作》《Agent Teams：文件收件箱与持久队友》《Team Protocols：对上号，才改状态》后 ep17《Autonomous Agents：自己看板，自己认领》制作轮收官交付 v1（2026-11-02）

- ⑥ 24 镜六场景分镜（零建图；G1 修 RISKY1+WARN3 放行：环体节拍器契约括注自相矛盾——ep16 继承的「同转速不赋新语义」随本集状态变速新契约改写；est 基数 1348 纠偏+越窗 6.6s 量化；p4-04/p4-10 两词窗锚点修正）；⑦ me-bright/story TTS 56 句实测口径 5.2 分落窗（p4-07 块 8766 服务死亡，tts_resume --mps-mem-limit-gib 0 冷重启自愈续跑，缓存块保留）；⑧ 值班钟状态机（五秒一拍两落点）/十二拍计数环（12×5=60 双口径同框）/认领流水条+裂缝/两道闩房间/选座原子性类比/撤锁双写消融/phasedRing 分段匀速相位积分（母题本体零改动实现节拍器变速）装置族 + 片头孪生（组五 groupOf(17)=5）。
- ⑨ QA 修复 2 项：0-C 钟位 y 120→56（原注释算式 cy 误取 310 实为 430、落点签实底 903 越安全带，上移后 P0/beat-heads 清零）；黑遮罩 #000000→#000 字面统一。三路走查 0 RISKY 0 WARN：layman 重点五项全过（3-A TOCTOU 裂缝+洋红首亮、3-C/3-D 撤锁消融左红右绿+终值归属、4-A 两房间两道闩、1-E 12×5=60 同框、5-A 金句卡）；一致性八项全过（2 风格级 WARN 渲染零差异）。
- ⑩ 终渲 312.9s / 5 分 12.9 秒落窗 [4.4,5.6]；deliver 归档 `~/Documents/video/claude-code-chapters/Autonomous Agents：自己看板，自己认领 v1.mp4`。

### claude-code-chapters 继《Agent Loop：一个循环，让 Agent 开始了心跳》《Tool Use：多加一个工具，只加一行》《Permission：三道闸门，动手之前的裁决》《Hooks：扩展不进循环》《TodoWrite：把计划摆回模型眼前》《Subagent：过程隔离，只回结论》《Skill Loading：目录常驻，全文按需》《Context Compact：先整理，再总结》《Memory：索引与按需加载》《System Prompt：提示是拼出来的，不是写死的》《Error Recovery：报错先分类，循环不亡》《Task System：从执行清单到可认领的契约》《Background Tasks：慢命令丢后台，结果走通知》《Cron Scheduler：按时间表生产工作》《Agent Teams：文件收件箱与持久队友》后 ep16《Team Protocols：对上号，才改状态》制作轮收官交付 v1（2026-11-01）

- ⑥ 22 镜六场景分镜（零建图；G1 修 RISKY1+WARN2 放行：2-C/2-D 镜界对齐 narration v3 beat（judge 补空行的传导落地）、ep15 折算基准 330→300 字/分纠偏、planning 消融左右序回写左红右绿）；⑦ me-bright/story TTS 55 句实测口径 5.2 分落窗（G1 折算预期 5.1 精准命中）；⑧ 登记表状态机（落行/翻态/长新行）/142 号徽章三处同号/回执簿撕合/消融双轨（左红右绿）/「轮末查信」挂点弧（4-B 点亮-5-A 锁定）装置族 + 片头孪生（组五 groupOf(16)=5）。
- ⑨ QA 三路 0 RISKY 0 WARN：机器门全绿（3 处「句帧指纹相同」经 diff max 196/233 装置有实变化驳回）；一致性 7 OK+1 WARN 驳回（Badge bottom 168→176「漂移」经五集场景内基线分布实证 176 才是系列真基线、168 为孤例）；layman 重点五项全过（3-B/3-C 左红右绿+计数 3↔1、142 四签逐落、4-B 闸门两段+挂点高亮、5-A 金句卡逐字）。2-C 命名签半分帧 OCR 不可读判分辨率极限（实现+cue 在位），记 v2 候选。
- ⑩ 终渲 312.0s / 5 分 12 秒落窗 [4.4,5.6]；deliver 归档 `~/Documents/video/claude-code-chapters/Team Protocols：对上号，才改状态 v1.mp4`。

### claude-code-chapters 继《Agent Loop：一个循环，让 Agent 开始了心跳》《Tool Use：多加一个工具，只加一行》《Permission：三道闸门，动手之前的裁决》《Hooks：扩展不进循环》《TodoWrite：把计划摆回模型眼前》《Subagent：过程隔离，只回结论》《Skill Loading：目录常驻，全文按需》《Context Compact：先整理，再总结》《Memory：索引与按需加载》《System Prompt：提示是拼出来的，不是写死的》《Error Recovery：报错先分类，循环不亡》《Task System：从执行清单到可认领的契约》《Background Tasks：慢命令丢后台，结果走通知》《Cron Scheduler：按时间表生产工作》后 ep15《Agent Teams：文件收件箱与持久队友》制作轮收官交付 v1（2026-11-01）

- ⑥ 25 镜六场景分镜（零建图；G1 修 RISKY1+WARN3 放行：0-B「直观·可检查」rationale 签移位 1-B、0-A 目标小卡入环铺垫同签两实体、计数链统一（四代理含主/四箱之内/坐席签两枚）、0-C 虚线预演暗态留驻作 morph 起点）；⑦ me-bright/story TTS 53 句实测口径 4.7 分落窗（est 5.43）；⑧ 信箱文件状态机（追加逐字落格/整摞取走/清空）/品红队友环（同几何同线宽仅描边色）/消融双轨装置族 + 片头孪生（组五首集组内第二件，groupOf(15)=5）。
- ⑨ QA 修复轮 3 项：4-A 信箱 y 钳制 730、底角标 bottom 176→212、生产拓扑 TOPO_CENTER y 560→485（P4 幕两处字幕安全带侵入 WARN 根因=底部卫星环体伸入安全带，RGB 像素实证品红弧段，拓扑整体上移后全幕复扫 FAIL 0）；走查 RISKY2+WARN3 全数亲验驳回（1-D「橙箱」实测湛蓝 87px 主体+橙 20px lead 标识、2-A 环径 56px 为入场缩放中间态而终态三环 155=155 同尺寸、0-B 直观签源码在 1-B 合规零命中 0-B、1-D 品红环 1px≈零、「直观签挂 0-B」系源码级证伪）。机器门六幕/last-n 6/beat-heads/check-theme FAIL 0（P5 唯一 WARN 为署源卡静持同形指纹，diff max>200 实有变化）。
- ⑩ 终渲 279.4s / 4 分 39.4 秒落窗 [4.4,5.6]；deliver 归档 `~/Documents/video/claude-code-chapters/Agent Teams：文件收件箱与持久队友 v1.mp4`。

### claude-code-chapters 继《Agent Loop：一个循环，让 Agent 开始了心跳》《Tool Use：多加一个工具，只加一行》《Permission：三道闸门，动手之前的裁决》《Hooks：扩展不进循环》《TodoWrite：把计划摆回模型眼前》《Subagent：过程隔离，只回结论》《Skill Loading：目录常驻，全文按需》《Context Compact：先整理，再总结》《Memory：索引与按需加载》《System Prompt：提示是拼出来的，不是写死的》《Error Recovery：报错先分类，循环不亡》《Task System：从执行清单到可认领的契约》《Background Tasks：慢命令丢后台，结果走通知》后 ep14《Cron Scheduler：按时间表生产工作》制作轮收官交付 v1（2026-11-01）

- ⑥ 20 镜六场景分镜（零建图；G1 RISKY 0、4 WARN 全修放行：2-D 边界签改结构签、1-C 检查签去问词、est 336.3s 贴顶量化+回收预案、中性装置默认色通则）；⑦ me-bright/story TTS 49 句实测 4.6 分落窗（331 字/分、est 5.6 贴顶担忧解除）；⑧ 判时表盘（1.00s 闪律）/四层链/等待砖/防火线/五十格刻度尺装置族 + 片头孪生（组四 groupOf(14)=4）。
- ⑨ QA 三路目检 0 RISKY 修复 3 项驳回 4 项：夜幕色裸 hex 常量化收 motifs（NIGHT_TOP/NIGHT_BOTTOM）、4-C 满格红线 3.5px dashed→6px solid + caption 16→18px、1-A pushIn transformOrigin 1385→1485 对齐表盘中心；驳回项（0-A 闹钟基态、4-B 镜首字幕、1-A 近黑、P5 冻帧）均经帧级像素取证/机器 OCR 证伪——0-A 句中点亮比 0.0472 高于 0-B 特写 0.0377 证「一暗一亮」契约兑现、4-B-h1 字幕 OCR 实读 p4-04 正确（走查两次独立误读）。机器门六幕/last-n 6/beat-heads/check-theme FAIL 0。
- ⑩ 终渲 297.2s / 4 分 57 秒落窗 [4.4,5.6]；deliver 归档 `~/Documents/video/claude-code-chapters/Cron Scheduler：按时间表生产工作 v1.mp4`。

### claude-code-chapters 继《Agent Loop：一个循环，让 Agent 开始了心跳》《Tool Use：多加一个工具，只加一行》《Permission：三道闸门，动手之前的裁决》《Hooks：扩展不进循环》《TodoWrite：把计划摆回模型眼前》《Subagent：过程隔离，只回结论》《Skill Loading：目录常驻，全文按需》《Context Compact：先整理，再总结》《Memory：索引与按需加载》《System Prompt：提示是拼出来的，不是写死的》《Error Recovery：报错先分类，循环不亡》《Task System：从执行清单到可认领的契约》后 ep13《Background Tasks：慢命令丢后台，结果走通知》制作轮收官交付 v1（2026-11-01）

- ⑥ 22 镜六场景分镜（零建图；G1 修 2 RISKY+2 WARN 放行）；⑦ me-bright/story TTS 53 句实测 4.9 分落窗；⑧ 六场景 22 镜 + 等待砖压停/双闸门/登记表/通知卡装置族 + 片头孪生（组四首集，groupOf(13)=4）。
- ⑨ QA 三路目检 0 RISKY 修复轮 6 项全验：W1 noTag 下移恢复穿过读法、W2 飞出箭头 ok→mech 雾蓝轴、W3 RingExecSeg 去 +3px 恢复恒 6px、N1 done 灯改 notify、N2 残影 litP 0.52、N3「可」字几何判定 OCR 噪声；唯一 RISKY 顶部导航「名称与闸门」错字查源正确（chapters.json/narration.md 双核验）、判走查读修复轮前旧草渲帧，重渲后 Vision OCR 整条带复核第 2 块=「名额与闸门」正确。机器门 FAIL 0 / WARN 0（本集全程零 WARN）。
- ⑩ 终渲 294.3s / 4 分 54.3 秒落窗 [4.4,5.6]；deliver 归档 `~/Documents/video/claude-code-chapters/Background Tasks：慢命令丢后台，结果走通知 v1.mp4`。

### claude-code-chapters 继《Agent Loop：一个循环，让 Agent 开始了心跳》《Tool Use：多加一个工具，只加一行》《Permission：三道闸门，动手之前的裁决》《Hooks：扩展不进循环》《TodoWrite：把计划摆回模型眼前》《Subagent：过程隔离，只回结论》《Skill Loading：目录常驻，全文按需》《Context Compact：先整理，再总结》《Memory：索引与按需加载》《System Prompt：提示是拼出来的，不是写死的》《Error Recovery：报错先分类，循环不亡》后 ep12《Task System：从执行清单到可认领的契约》制作轮收官交付 v1（2026-11-01）

- ⑥ 27 镜六场景分镜（零建图；G1 修 4 RISKY+9 WARN 放行：0-C→1-A 推-拉-推 morph 改判 SceneFade 全景重锚、2-B p2-04 依赖签「只亮一枚」状态抢跑改全灰、1-E 教学卡收卡入栏去向登记、est 5.91 分越窗 18.9s 诚实口径+落窗线 269 字/分）；⑦ me-bright/story TTS 54 句实测 5.2 分落窗（270 字/分压线）；⑧ 六场景 27 镜 + bespoke 装置族 + 片头孪生（组五多 Agent 首集，groupOf(12)=5）。
- ⑨ QA 三路目检 0 RISKY 修复轮 6 项全验：0-C slot1 卡影补「排版」标题、p0-08 安全带真侵入（push c.y/z 双参数组合，段渲像素级复验净空 25px）、1-E 归档签随 pull 淡出（消幕界硬消失）、p1-06 红挡 cue 0.55→0.42 对齐词窗、done2 翻绿越窗 2 帧、4-D edges 两拍间隔拉开。机器门 FAIL 0；走查四重点全过（六字段/墙上走一圈拓扑翻绿/幽灵编号消融/真实的墙九字段+高水位）。
- ⑩ 终渲 234.2s / 5.2 分落窗；deliver 归档 `~/Documents/video/claude-code-chapters/Task System：从执行清单到可认领的契约 v1.mp4`。

### claude-code-chapters 继《Agent Loop：一个循环，让 Agent 开始了心跳》《Tool Use：多加一个工具，只加一行》《Permission：三道闸门，动手之前的裁决》《Hooks：扩展不进循环》《TodoWrite：把计划摆回模型眼前》《Subagent：过程隔离，只回结论》《Skill Loading：目录常驻，全文按需》《Context Compact：先整理，再总结》《Memory：索引与按需加载》《System Prompt：提示是拼出来的，不是写死的》后 ep11《Error Recovery：报错先分类，循环不亡》制作轮收官交付 v1（2026-11-01）

- ⑥ 22 镜六场景分镜（零建图；G1 零 RISKY 六 WARN 全落定：4-C 天平两卡同色锁、2-C 画廊定格镜锚件补位、0-C→1-A morph 根部重接建模、est 微越 2s 直陈+减句预案、9→6 双口径防御注、4-D 落 @pushIn）；⑦ me-brief/story TTS 56 句实测 5.0 分落窗；⑧ 六场景 + bespoke 十一件装置 + 片头孪生（32 条教训 v10 清单全自检——新增流内对位/状态揭示切换/词锚实测复核三条 v10 教训）。
- ⑨ QA 三路目检 0 RISKY 修复轮 6 项全验：1-B 半截块暂存落点错过槽 108px（盒心几何重算落槽中心、透明度下限 0.35）、1-E 计数静态终值改动态式（0/3 不剧透）、p4-02「五种」画面不可数（光环+打点编号+「5/17」计数签三件套）、压黑拍环体融背景（#2A2A30 rim-light 方案）、道歉✗/复述✗ 上 danger、morph 注释措辞防误判。机器门 FAIL 0；走查数字链全对（0.58→1.01→2.14→3.7s/10-10 撞墙 175.6s/64K·10·×3↔16K·3·×2）。
- ⑩ 终渲 217.4s / 5.0 分落窗；deliver 归档 `~/Documents/video/claude-code-chapters/Error Recovery：报错先分类，循环不亡 v1.mp4`。组二「规划与协调」五集收官。

### claude-code-chapters 继《Agent Loop：一个循环，让 Agent 开始了心跳》《Tool Use：多加一个工具，只加一行》《Permission：三道闸门，动手之前的裁决》《Hooks：扩展不进循环》《TodoWrite：把计划摆回模型眼前》《Subagent：过程隔离，只回结论》《Skill Loading：目录常驻，全文按需》《Context Compact：先整理，再总结》《Memory：索引与按需加载》后 ep10《System Prompt：提示是拼出来的，不是写死的》制作轮收官交付 v1（2026-11-01）

- ⑥ 19 镜六场景分镜（零建图；G1 修 1 RISKY 放行：est 含片头 5.83 分越窗 14s 显式直陈+落窗线 265 字/分+减句预案登记（承 ep9 范式）；另修 v3 标签同步与「台面」禁喻词面）；⑦ me-bright/story TTS 56 句实测 5.0 分落窗（276 字/分，系列最大 est 超窗未兑现）；⑧ 六场景 + bespoke 九件装置 + 片头孪生（29 条教训 v9 清单全自检，含贴标净空 ≥20px/morph 头注明示/出场位逐镜对齐三条新教训）。
- ⑨ QA 三路目检 1 RISKY 修复轮 5 项全验：0-B 打架红叉落点错位（均分估宽公式被击穿 5-10 倍——改 flex 流内插入构造性对位，f1806 复测偏差入容差）、p1-09 指纹签词锚超前（0.2→0.42 落实测词位）、2-C 徽标失效标签提前剧透（随闪断交叉切换+锁存红边）、p5-07 空面板悬置 3.1s→1.9s、theme 色相自证注释按实测口径更正（ΔH 4.6° 非 ≥7°）；4-A morph 改判回退形态登记（登记/实现/头注三面同步）。四组冻帧 WARN 全判采样伪影或设计静持；外行走查零发现（引用句全部回源 grep 核实）。机器门 FAIL 0。
- ⑩ 终渲 196.8s / 5.0 分落窗；deliver 归档 `~/Documents/video/claude-code-chapters/System Prompt：提示是拼出来的，不是写死的 v1.mp4`。组二「规划与协调」五集（ep5–7/10–11）过四。

### claude-code-chapters 继《Agent Loop：一个循环，让 Agent 开始了心跳》《Tool Use：多加一个工具，只加一行》《Permission：三道闸门，动手之前的裁决》《Hooks：扩展不进循环》《TodoWrite：把计划摆回模型眼前》《Subagent：过程隔离，只回结论》《Skill Loading：目录常驻，全文按需》《Context Compact：先整理，再总结》后 ep9《Memory：索引与按需加载》制作轮收官交付 v1（2026-11-01）

- ⑥ 22 镜六场景分镜（零建图；G1 零 RISKY——泛化脚本组号措辞修复后首次实证生效；四 WARN 全落定：est 含片头 5.73 分越窗 7.6s 直陈+减句预案登记、跨幕 seam 辩护、前集色清单补 ep8 两色、5-A 母题缺席注理由）；⑦ me-bright/story TTS 55 句实测 5.0 分落窗（271 字/分，est 超窗风险未兑现）；⑧ 六场景 + bespoke 十件装置 + 片头孪生挂载（26 条教训 v8 清单全自检）。
- ⑨ QA 三路目检 0 RISKY（系列第二次）：修复轮仅 1 项（3-A 偏好签与空块标注交叠 44×18px 一字修）+ 分镜改判两处（库体 morph 按回退形态登记、3-B 环体出场位改「提取臂残位承身份」）；「路经」错字指控经 narration/代码双 grep 驳回为走查代理幻觉（沙箱拦截源稿所致）；p4「2→0」判半分辨率伪影（源码 leftCount 口径正确）。机器门 FAIL 0。
- ⑩ 终渲 238.4s / 5.0 分落窗；deliver 归档 `~/Documents/video/claude-code-chapters/Memory：索引与按需加载 v1.mp4`。组三「记忆管理」ep8–ep9 收官。

### claude-code-chapters 继《Agent Loop：一个循环，让 Agent 开始了心跳》《Tool Use：多加一个工具，只加一行》《Permission：三道闸门，动手之前的裁决》《Hooks：扩展不进循环》《TodoWrite：把计划摆回模型眼前》《Subagent：过程隔离，只回结论》《Skill Loading：目录常驻，全文按需》后 ep8《Context Compact：先整理，再总结》制作轮收官交付 v1（2026-11-01）

- ⑥ 21 镜六场景分镜（零建图；G1 修 2 RISKY 放行：4-C 五函数↔教学四步改「按序对位」（contextCollapse 暗态旁签、四条对齐线）、阶梯缩回右上恒驻缩影位）；微改进 1 句 v2→v3（p1-03 删冗词「接口」——曾因非引号 heredoc 的 `$'` ANSI-C 展开静默丢失致 TTS 用旧文，补 v3+cues 后全量 story 重配 4.8 分收官）。
- ⑧ 六场景 3058 行 + bespoke 14 件（红线/阶梯三态/水位条/归档夹/占位条/时间轴/单据卡/保险丝等）+ 片头孪生挂载；⑨ QA 三路目检 2 RISKY+7 WARN 修复轮 8 项全验 + W1 回炉：P0 环体三层可见（渲染序反转+悬纸角 cy160）、阶梯 seat 落位-点亮解耦（消 info-dump 与切镜灯态回退）、0-C→1-A 红线判例改非 morph（分镜/实现/头注三面同步）、1-C 飞行块三段轨迹时序避让（爬升先行→高位平移→越条后落账，三帧像素复验零侵入）、写密铺满（14 行 98% 行宽）、「5%」双义改「重算一遍·再付全价 2.0×」、5-B 水位条移位消叠压、尾组签「尾·保留 26 条」。机器门 FAIL 0。
- ⑩ 终渲 180.7s / 4.8 分落窗；deliver 归档 `~/Documents/video/claude-code-chapters/Context Compact：先整理，再总结 v1.mp4`。

### claude-code-chapters 继《Agent Loop：一个循环，让 Agent 开始了心跳》《Tool Use：多加一个工具，只加一行》《Permission：三道闸门，动手之前的裁决》《Hooks：扩展不进循环》《TodoWrite：把计划摆回模型眼前》《Subagent：过程隔离，只回结论》后 ep7《Skill Loading：目录常驻，全文按需》制作轮收官交付 v1（2026-11-01）

- ⑥ 23 镜六场景分镜（零建图；G1 核验修 1 RISKY 后放行：片头组位 groupOf(7)=2 第二组「规划与协调」三处勘误 + CatalogBand 六态口径 + 环体弱在场对齐）；⑦ me-bright/story TTS 54 句实测 5.0 分落窗；⑧ 六场景 + bespoke 六件装置（环+带复合体/蓝紫双子）+ 片头孪生挂载（21 条教训清单 v5 全过，clamp01/槽位 wrapper/锁存等前集教训零复发）。
- ⑨ QA 三路目检 5 RISKY 修复轮 9 项全验：计费帧叠印系两处词 cue 未挂接（0-A 首演/0-B 加速，BillingStack 副本层抬亮）、1-C 飞行穿模改下凸弧全程净空 ≥20px、2-B 两跳补 352 中间值（323→352≥36f→2384）、4-C 收点金句帧补挂、4-B 容器立起改 height+opacity 双驱动 21f、2-C 台账改分镜锁定式阶梯累进（0→323→675→3059 全闭合部分和，算式常驻）；系列一致性巡检零漂移（theme/组件/母题逐字节比对）。走查代理一处字幕误读（「两千五百多」）经 narration 原文核对驳回。机器门 FAIL 0。
- ⑩ 终渲 183.9s / 5.2 分落窗；deliver 归档 `~/Documents/video/claude-code-chapters/Skill Loading：目录常驻，全文按需 v1.mp4`。

### claude-code-chapters 继《Agent Loop：一个循环，让 Agent 开始了心跳》《Tool Use：多加一个工具，只加一行》《Permission：三道闸门，动手之前的裁决》《Hooks：扩展不进循环》《TodoWrite：把计划摆回模型眼前》后 ep6《Subagent：过程隔离，只回结论》制作轮收官交付 v1（2026-11-01）

- ⑥ 22 镜六场景分镜（零建图；G1 核验修 2 RISKY+3 WARN 放行：片头 ACTIVE_INDEX 组号口径（泛化 craft 脚本措辞根因一并修复）、节奏注记跨幕 3 连同长补动机、2-D 工况角标、4-D 警示红第三用途登记、标签字数对齐）+ 微改进 1 句（v2→v3）。
- ⑦ me-bright/story TTS 54 句实测 4.8 分落窗；⑧ 六场景 2473 行 + bespoke 14 件装置 + 片头孪生挂载（Main 指纹与 ep1–5 逐字节同族）。
- ⑨ QA 三路目检抓到 1 RISKY：motifs 两处计数器 clamp01 钳位使任何 ≥1 条数恒渲「1 条」（跨 14 帧：4/2/15/16 全错，「只多两条」落账被毁）——修复并顺扫同根因 DocStack「N 行」；另修 3 WARN+2 NOTE（episode B 工况角标、紫室内部消息条归紫系衔接颜色教学、四角紫室视觉权重、+0 假读联动、空槽呼吸基线）。核验用字形模板 IoU 匹配（0.75–0.90）实证「15 条」「16 条」恢复。机器门 FAIL 0。
- ⑩ 终渲 185.9s、manifest 4.8 分 + 片头 23.5s ≈ 5.2 分落窗；deliver 归档 `~/Documents/video/claude-code-chapters/Subagent：过程隔离，只回结论 v1.mp4`。

### claude-code-chapters 继《Agent Loop：一个循环，让 Agent 开始了心跳》《Tool Use：多加一个工具，只加一行》《Permission：三道闸门，动手之前的裁决》《Hooks：扩展不进循环》后 ep5《TodoWrite：把计划摆回模型眼前》制作轮收官交付 v1（2026-11-01）

- ⑥ 20 镜六场景分镜（零建图；G1 核验修 1 RISKY+3 WARN 后放行：3-D 规律金句卡补 caption-dup-ok 豁免、两处 @pushIn 从画面列归位动效列、片头注记改组号口径并连坐修正 ep4 同句）+ 文案微改进 4 句（v2→v3：丢了的计划→看不见的计划/重命名→改命名/阈值→数到三的阈值/更新的模型→较新的模型——含一处 judge 转写笔误实测纠正）。
- ⑦ me-bright/story TTS 55 句实测 4.9 分落窗；⑧ 六场景 3316 行 + bespoke 19 件装置（TodoListCard 三态/NagCounter/VisibilityWindow/DriftLoop/DebateScale 等）+ 片头孪生挂载（实现者自办 toml 双负担）。
- ⑨ QA 三路目检抓到 4 RISKY（absolute(0,0) 无 relative 父级的布局叠印根因三处——3-A 消融对照帧/3-C 阈值行/4-A 卡头；GrowthRuler 读数行真侵入安全带 38px；3-A 徽标 impulse 未锁存与数字条同帧矛盾）+ 6 WARN + 4 NOTE，修复轮 14 项全落地；定点核验 5/5 像素级实证（三层分离 27/32px 间隙/徽标恒读 1/「—」占位/标尺收口 884-914/切点任务卡 y 恒定）。机器门 FAIL 0 WARN 0。
- ⑩ 终渲 155.5s、manifest 4.9 分 + 片头 23.5s ≈ 5.3 分落窗；deliver 归档 `~/Documents/video/claude-code-chapters/TodoWrite：把计划摆回模型眼前 v1.mp4`。

### claude-code-chapters 继《Agent Loop：一个循环，让 Agent 开始了心跳》《Tool Use：多加一个工具，只加一行》《Permission：三道闸门，动手之前的裁决》后 ep4《Hooks：扩展不进循环》制作轮收官交付 v1（2026-11-01）

- ⑥ 22 镜六场景分镜（零建图；G1 对抗核验 10/10 全过零 RISKY——系列第二次一次过，QA 教训清单注入实现者的复利显现）；⑦ me-bright/story TTS 55 句实测 4.8 分落窗；⑧ 六场景 3399 行 + bespoke 十四件装置（VoteBoard 承 ep3 同构复用、GateCard 裁决紫跨集签名登记）+ 片头孪生挂载（实现者自办 scene_stems/drift 登记——同族指纹 1c779384d763）。
- ⑨ QA 三路目检 0 RISKY（系列首集零 RISKY）+ 修复轮 3 项（0-B 灰块溢环按角点判据全量复核内收、0-A 闸卡剪影闪拍降 ghost 亮裁决紫签名、0-D 宣言帧四槽位首点微光入场）；小白走查因 vision 通道不稳两度中断后改蒙太奇降载版（五幕拼图串行读）完成：四重点全证（注册表字典语义动态演出/双路互斥零同帧/两组消融读数零交叉/五幕色彩独立赋值一致无漂移），p4 幕机制自明性偏弱记 NOTE 留观。机器门全 FAIL 0。
- ⑩ 终渲 165.7s、manifest 4.8 分 + 片头 23.5s ≈ 5.2 分落窗；deliver 归档 `~/Documents/video/claude-code-chapters/Hooks：扩展不进循环 v1.mp4`。

### claude-code-chapters 继《Agent Loop：一个循环，让 Agent 开始了心跳》《Tool Use：多加一个工具，只加一行》后 ep3《Permission》制作轮收官交付 v1（2026-11-01）

- 继《Agent Loop》《Tool Use》后 ep3 交付：⑥ 23 镜六场景分镜（零建图原生路线；G1 对抗核验 9 OK/1 WARN/0 RISKY 一次过——否决章定色方案 A：否决/拒绝方向动作=警示红、装置结构=裁决紫，storyboard/planning 双面登记）；⑦ me-bright/story TTS 53 句实测 4.9 分落窗；⑧ 六场景 3043 行 + 十件 bespoke 装置 + 片头孪生挂载（Main 指纹同族 1c779384d763，drift 登记；scene_stems 回填）。
- ⑨ QA 三路目检 + 修复轮 9 项全验：1-A morph 三重违约（聚拢压暗/身份色漂移/空窗）连续降档交接根治（一次回炉：展开→点火真空期 0.73s 以 0.45 底线亮度消除，still 定帧全帧紫系连续性复核通过）；P4 八层来源压暗方向反转；5-A 金句强调字钉裁决紫；2-D 脑标对齐；4-C 第二站放行绿；「判定 ✓ 不危险 · 放行」文案纠偏；立场卡占位字改呼吸提示；摇头签 5:1 对齐口播；六模式卡角标补足。机器门全 FAIL 0。
- ⑩ 终渲 211.5s / 8903 帧 @30fps = 4 分 57 秒落窗；deliver 归档 `~/Documents/video/claude-code-chapters/Permission：三道闸门，动手之前的裁决 v1.mp4`。

### claude-code-chapters 继《Agent Loop：一个循环，让 Agent 开始了心跳》后 ep2《Tool Use》制作轮收官交付 v1（2026-11-01）

- ⑥ 22 镜六场景分镜 v1（零建图原生路线：对照表装置逐句生长→原生优于录制回放，判据承 ep1/ep2 系列；G1 对抗核验 1 RISKY + 4 WARN 全修：片头组位查表、beat 内加切声明补全、3-C 计数位写序、1-D 对照表在场、贴底装置字幕带通则）+ 文案有界微改进 5 句（v1→v2：标注级 ×2 + 口径词 ×1 + 词窗词级 ×2，0 删句）+ story 台本。
- ⑦ IndexTTS 本人克隆声 TTS 50 句（story + me-bright，ref_sha1 54b699cce97f）：首跑 17 句后 MPS 水位击穿（15.98 GiB OOM），按端口冷重启 + `--mps-mem-limit-gib 0` 根治续跑；续跑漏传 `--style story` 致 neutral 全量误档，带 `--allow-voice-switch` 全量重配 story；实测 4.9 分落窗。
- ⑧ 六场景 3225 行 + motifs 尾追 bespoke 装置族（TableRegistry/ToolCard/NumberTag/DispatchChain/GateCard 等）+ 系列片头孪生挂载（series-intro.tsx 字节孪生七路径、harness-stack 数据面、Main.tsx 指纹 1c779384d763 与 ep1 同族，skeleton.drift 已登记）+ theme 概念色（mech 琥珀 #EFB13C）；scene_stems 回填 vibe-video.toml。
- ⑨ QA 三路目检（Visual Lock / 小白走查 / 系列一致性）+ 修复轮 13 项：2 RISKY（3-A 快递插曲退场锚以幕首为锚致整镜空台三连表现、p5-04 禁令圈与「照样跑得到」口播语义反向）+ 7 WARN + 4 NOTE；修复帧级核验 5 直证 + 3 补帧确证（句中点采样与瞬态窗口结构性错位，经 draft.mp4 补帧证实修复在片）。机器门全 FAIL 0。
- ⑩ 终渲 162s / 8742 帧 @30fps = 4 分 51.4 秒落窗；deliver 归档 `~/Documents/video/claude-code-chapters/Tool Use：多加一个工具，只加一行 v1.mp4`（deliver 根自拼系列层：须传 ~/Documents/video 而非系列目录，嵌套错误件已清）。

### claude-code-chapters ep2–20 文案审批落定与制作轮启动（2026-10-31）

- 用户确认：ep2–20 文案「暂时算作审批通过」，允许在该版本基础上做有界微改进（≤15% 句、五准入五禁止，随 ⑥ 分镜走查驱动）；制作轮 ⑥ 分镜/建图 → ⑦ 配音 → ⑧ 场景 → ⑨ QA → ⑩ 交付全程全自动交付，配音用本人克隆声（IndexTTS story + me-bright，RSI-040 授权成立）。
- 登记面：series.json 19 集条目 statusNote 前缀审批与制作轮启动标记（status 词面不动）；series.md 19 行状态由「文案轮待审批」改「制作轮进行中」；knowledge-map 二十讲子条目同步（批量完成 + 六集翻钉 main 事实）。
- 编排：双车道（机器道 TTS/渲染/录制全局串行，创作道 Workflow fan-out）、每集三提交（分镜冻结/场景落地/交付）、Wave 0 = ep2 全链试产固化单集生产套件后按波放量（ep3–6/7–10/11–14/15–17/18–20）。

### episodes 五系列分组归位：全部系列各自独占子文件夹（2026-10-31）

- 用户决策：episodes/ 顶层收敛为五个系列组目录——`self-evolution/`（4 集）、`claude-code-explained/`（5 集）、`context-layer/`（3 集）、`agent-infra/`（3 集）、`claude-code-harness/`（20 集，此前已入组）；15 个平面集目录全部入组，series.json 35 集 path 逐集对账一致。
- 引用面清扫：集内文本（pipeline/README/planning/gl-notes 承袭链/归档 README 的纯文本相对路径与显示文本路径）按存在性双向修复；活跃面（series 三面/孪生执法三面/source-map/knowledge-map/mermaid README/voices/series-assets）同步；CHANGELOG 与精读文档只改链接目标。
- 事故与修复：①同名撞车（组名=集名：claude-code-explained、context-layer）搬移时把组目录误并入集目录（horizon-context 一度过嵌套）——自 HEAD 原位取回复原；②文本替换双重前缀 bug（组前缀被后续集名规则再匹配）——36 文件修复、全仓零残留；③gl-notes「链接适配说明」引述的链接形态随层级同步。
- 门禁（vibe-video PR #65 分支脚本，嵌套全覆盖口径）：check_series 5 系列 35 集 **FAIL 0**（WARN 3 均为旧系列既有）、verify_skeleton 55 处=既有基线零新增、check_twin_files 双组逐字节一致、全 episodes 相对路径（链接+纯文本）零死链；五组各抽一集 build 绿（dream-rsi/claude-code-multiagent/openviking/agent-skills/chapters-20）、ledger audit（explained ep2 15 条全册）绿。
- 口径备注：旧安装版 verify_skeleton 对嵌套布局报 139 处系单层路径解析的文件缺失风暴（PR #65 合并拉取后消失）；误用实例已复核，非真实漂移。
### episodes 全工作区集目录去 -video 后缀（claude-code-chapters 及全部系列，2026-10-31）

- 用户决策：`episodes/` 下全部 35 个集项目目录移除 `-video` 后缀（含 claude-code-harness/ 内 20 集 chapters-NN-* 与平面 15 集，如 `chapters-03-permission-video` → `chapters-03-permission`、`claude-code-explained-video` → `claude-code-explained`）；series.json 35 集 slug+path 同步、与目录逐集对账一致。
- 引用面清扫：集内 202 文件（pipeline.toml slug、README、package.json、archify 录制 sidecar、本集脚本与组件注释、gl-notes 跨集承袭链接）+ 活跃登记/导航面 10 文件（series.json/series.md/vibe-video.toml/工作区与 voices README/source-map×2/孪生执法三面/knowledge-map/mermaid README/series-assets）全量替换；CHANGELOG 与 3 篇精读文档只改链接目标保正文原词；两枚 .temp 快照链接随改（规则 5 死链 2→0）。
- 门禁（vibe-video PR #65 分支脚本，全覆盖口径）：check_series 5 系列 35 集 FAIL 0 · WARN 3（均为旧系列既有）、verify_skeleton 55 处=既有基线零新增、check_twin_files 双组逐字节一致；抽查 chapters-01 与 claude-code-explained 新路径 build 绿、ledger audit 绿。
- 机制遗留登记：scaffold.py 仍硬校验 -video 后缀（RSI-20261031-02 排队，非阻断——新建集可 scaffold 后改名），随批顺带处理 I-081 审阅 F2（SKILL.md $P 单层定义补嵌套从句）。
### 二十讲系列目录重组：episodes/claude-code-harness/ 系列子文件夹 + 集目录改名 chapters-NN-*（claude-code-chapters，2026-10-31）

- 布局重组（用户决策）：20 集自 episodes/ 平面挪入 `episodes/claude-code-harness/` 系列子文件夹，集目录 `claude-code-chapters-<tag>-video` → `chapters-<NN>-<tag>-video`（NN=章节号 01–20 零填充）；系列 id `claude-code-chapters` 不变。
- 引用面全量同步：series.json（20 集 slug+path）/series.md（行链接）/vibe-video.toml（source_credit 21 键 + skeleton.drift 条目）/scripts/check_twin_files.py + .pre-commit-config.yaml（孪生路径）/series-assets intro README/各集 pipeline.toml·README·package.json；搬移集内全部跨集相对链接加深一层（60 个 md + 2 个 .temp 快照，规则 5 死链 312→0）。
- 机制适配走 RSI（RSI-20261031-01，vibe-video）：check_series 一级 glob 与 parts[1] 归因、verify_skeleton 的 slug 直拼路径与孤儿发现均假设单层布局——嵌套集对 glob 规则成静默盲区，RSI PR 补嵌套支持后才恢复全覆盖执法；本仓 pre-commit 输出在 RSI PR 合并并同步安装副本前属部分覆盖态（rule 4/manifest 经 path 字段仍生效）。
- 抽查：ep1 新路径 build + pre-tts FAIL 0；check_twin_files series-intro-seed 7 副本逐字节一致；ledger audit 逐集（新 --project 路径）FAIL 0。
### 二十讲 ep3–ep20 全 18 集文案轮批量完成（claude-code-chapters，2026-10-31）

- **Stage ① 信源取证 ×18**：每集双轨取证（main `7226f555` ↔ 站点轨 `67a9126c`）+ 钉选开工复核——**翻钉 main 六集**（ep3/ep4/ep6/ep8/ep9/ep19：站点轨 stop_reason 判据与 ep1 所教口径冲突 / main 有正源级增量——s03 词边界正则、s04 Stop 续跑入正文、s08 全重写、s14_mcp 宿主策略节等）、维持站点轨十二集（ep5/ep7 附录族正源、ep10/ep11 独立章只在站点轨、ep12–ep14 改号不改内容复核成立、ep15–ep18 系列决策单章成集、ep20 终章叙件只在站点轨）；source-map 双钉覆盖重排（main [1..4,6,8,9,19] / 站点轨 [5,7,10..18,20]）+ 各集台账（sync/audit/verify 全 FAIL 0，ep19 跨轨目录名致 sync 404 的机制缺口已在地图登记、audit 为准）+ 双轨字节归档随集；C 型冻结现行 171/172/173/175/176（附录 A 类比承袭 + 附录 B 钉点复核/复算/口播纪律）；原型 lab selftest 全 18 集复算、核心消融实验升【一】级（ep3 用户放行压过硬拒绝、ep4 Stop 续跑、ep5 拆提醒注入、ep6 全量回传 18 倍、ep7 全文常驻 8.3 倍、ep8 换序毁原文、ep9 拆写入门控、ep10 关键词误注入、ep11 一刀切重试 10 撞墙、ep12 坏依赖放行、ep13 拆启发式兜底、ep14 硬注入打断、ep15 拆统一消费入口、ep16 关类型校验、ep17 拆认领原子性、ep18 拆守卫沙箱、ep19 旧池 Unknown tool、ep20 动态池失效）。
- **Stage ②–⑤ ×18**：策划（六节齐 + 钩子矩阵 5 选 1 + 系列色彩契约——恒定锚陶土橙环体 + 每集双色，18 集 36 色零精确撞色〔ep6/7/8/10 系列层对账去撞色微调〕）+ 逐字稿（49–56 句/1280–1403 字/6 幕，全落 [4.4,5.6] 窗；首尾署源制沿用：片头角标 beat + 片尾课程名句）+ ④ 三路校验（A 逐句核查 RISKY=0 / B 外行评审 / C 纪律镜头，发现全修）+ ⑤ 四层 pass + 独立成文评审循环（REWRITE 收敛至 0，ep3/ep16 收尾轮残项经改动句复核按 ④ 口径定案 RISKY=0）+ 改动句复核；机器门每集 build/pre-tts/pron 零 FAIL。
- **系列登记面**：series.json/series.md ep3–ep20 登记（status=script-review，工作题随审批落定）+ vibe-video.toml `[check_series.source_credit]` 18 集署源豁免（p0-01 + 片尾署源句）+ 各集 README/pipeline.toml/theme.ts 收口；全局门 check_series（5 系列 35 集 1290 文件）FAIL 0、verify_skeleton 与基线一致零新增漂移。
- 钩子链全系列贯通：ep2 片尾「加一道门」由 ep3 开门兑现，ep3–ep19 每集片尾只点问题式下期钩子顺次衔接，ep20 终章「机制很多，循环一个」回扣系列开篇主线收束。
### 线性注意力机制精读与通俗拆解入库：新开 model-architecture 分组（250，2026-10-30）

- 新增 [250 精读](docs/research/model-architecture/250-linear-attention-kda.md)（腾讯技术工程《AI Infra进阶：3万字深入理解线性注意力机制》2026-10-29 全文 + Kimi Linear/GDN/DeltaNet 并行化/vLLM 文档/FWP 等 10 个一手信源逐条对账，Devil 论文 ID 勘误 2209.07482→2210.10340）：KV Cache 三重代价 → 门控演进链（每加一个门治一种病：β 治叠账、标量 α 治不淡出、对角 α 治同速遗忘）→ chunk-wise 两级并行（块间仿射 scan + 块内 WY 下三角一次解出）→ hybrid 3:1 兜底与 vLLM v0.32.0 落地三件事（page 对齐 640/前缀缓存块边界/推测解码回退一块）；五规律三争议，字数门 6000 内（5993）。
- 新开 `docs/research/model-architecture/` 分组（_category_.json position 11）；配套纯标准库原型 [linear_attention_lab.py](docs/research/model-architecture/assets/linear_attention_lab.py)（17 断言全绿：KDA/DeltaNet/GDN 顺序 vs chunk-wise 最大偏差 4.4e-16；D1–D5 破坏实验实测退化）；两张 archify 图四件套入库（`kda--evolution-ladder` workflow、`kda--chunkwise-two-level` dataflow，finalize 四门回执齐）。
- 登记面：research readme 第十一节、knowledge-map Research 节、mermaid README model-architecture 分节、issue I-242。


### ep1 走查句改写交付 v3：p2-03 拆两句（claude-code-chapters ep1，2026-10-30）

- 用户 Conductor 评论修订：p2-03「第一轮，回答带一个工具调用：写文件，参数是路径和新内容。」拆为 p2-03「第一轮，模型要求调用「写文件」这个工具。」+ p2-03b「「写文件」的参数是文件写入路径和待写入的内容。」（字幕翻页，56→57 句）。
- 场景词锚随拆句迁移：P2Walkthrough atParam 锚 p2-03(0.74)→p2-03b(0.32)，目检确认调用块随 p2-03「写文件」弹出、参数双签（路径=list.txt/新内容=牛奶）随 p2-03b 弹出。
- TTS 块重配出现上游分段缝 WARN（块内 7.4s，>118 token 被迫分段）——量化裁定被句间 gap 吸收（p2-03b 尾 0.04s + p2-04 头 0.02s，各句内停顿均 ≤0.3s 标点量级），听感安全；全链门禁绿，终渲 4.8 分落窗交付 v3。
### ep1 术语修订交付 v2：p1-13「装置管执行」→「程序管执行」（claude-code-chapters ep1，2026-10-30）

- 用户指出后裁定改词：口播层「程序」已作执行者主语出现 4 次（p0-08/p1-05/p2-04/p3-07），p1-13 的「装置」为全片唯一异名、听众视角系凭空引入——四面同步：narration.md p1-13 + storyboard 1-F 铭牌（连带 0-C 保持列备注）+ P1FiveSteps.tsx 铭牌 NameRow 文字与注释。
- 重制链全绿：build/check FAIL 0 → tts_resume 幂等重配（仅 p1-12/p1-13 块重合成，story 档签名一致）→ 草渲 + P1 内容带 FAIL 0 → 铭牌帧目检「程序 = 执行」落位无残留 → 终渲交付 v2（实测 4.8 分落窗不变）。
### ep1《Agent Loop》制作轮收官交付 v1（claude-code-chapters ep1，2026-10-30）

- ⑥–⑩ 全链路完成：25 镜六幕 storyboard（0-A 冷启动 ~ 5-C 署源卡）+ 六场景组件（P0ColdOpen/P1FiveSteps/P2Walkthrough/P3CriterionDuel/P4ProductionFuse/P5CoreAndRim）+ 系列片头《一个循环》七路径字节孪生挂载（harness-stack 五大组×20 章数据面重塑「集→组」映射，组件零改动）；⑦ IndexTTS 本人克隆声 me-bright/story 档 28 块情绪台本（56 句，句尾英文词 CMU 音素标注）。
- ⑨ QA 全绿：全幕内容带/尾幕渐黑/beat 头三体检 FAIL 0（唯一 WARN p0-01/02 冻帧疑报经像素差数值裁定良性——2.0% 变化系打字渐进被 16×16 指纹量化）；五帧高风险目检全对（p0-01 终端+署源角标、p5-07 署源卡四行、p3-12 左红右绿 8/10 vs 10/10、1-D 五步环、5-C 渐黑收尾）。
- ⑩ 终渲 8678 帧 289.3s（4.8 分）落窗 [4.4,5.6]，交付 `claude-code-chapters/Agent Loop：一个循环，让 Agent 开始了心跳 v1.mp4`；series.json/series.md/集 README 状态三面同步为已交付；IndexTTS 服务按纪律关停。
### Trustworthy RSI 精读与通俗拆解入库（self-evolution 145，2026-10-30）

- 新增 [145 精读](docs/research/self-evolution/145-trustworthy-rsi.md)：arXiv:2610.35193v1 首读（2026-10-26，人大高瓴 Jiayue Pu 等 12 人综述，301 引文）——把 RSI 变成可审计对象：归纳偏置 B / 偏置更新函数 U / 递归算子 RI 形式化（式 1–3 与表 2 三问判据）、S1–S4 改进环与三层主张（一层证据只撑一层）、四主题 × S1–S4/RI 风险-保障矩阵（四类已证失效与 Hyperagents 基准投毒 HTTPS 案）、成对延续 + 总成本核算 + 联合判据的评估协议（26 篇 RSI 标签研究仅 4 篇做过严格比较）；五规律三争议五批判边界。
- 配套纯标准库原型 [trustworthy_rsi_lab.py](docs/research/self-evolution/assets/trustworthy_rsi_lab.py)（朴素贝叶斯对数似然比（NB-LLR）玩具世界 S1–S4+RI 全链 + E1–E5 破坏实验实测：假提升、约束违规 0→158、同源过拟合、假 meta 被成对延续揭穿、无护栏停摆）；5 张论文原图（fig10 等比降采样过体积门）入 source-figures 并登记台账。
- 登记面：research readme 第六节、knowledge-map Research 节、source-figures README。

### 二十讲系列定题《Claude Code 的 20 个核心机制》+ ep1 文案审批通过与首尾署源制（claude-code-chapters ep1，2026-10-29）

- 用户审批通过 ep1 文案并定题：系列《Claude Code 的 20 个核心机制》、第 1 集《Agent Loop：一个循环，让 Agent 开始了心跳》（series.json/series.md/source-map/集 README/planning/series-layers/package.json 七面同步）。
- 审批修订三处：P4 归属句「拆解过 Claude Code 源码的作者数过」→「拆解过 Claude Code 源码的同学们应该知道」（p4-06 同步去掉悬空指代「按这份核查」）；正文去信源作者痕迹（原 p5-03 护栏句并入片尾署源块）；**首尾署源制**——片头署源角标（p0-01 beat 视觉层）+ 片尾署源句 p5-07/p5-08（「这套视频改编自开源课程 Learn Claude Code」+ 数字漂移警示），其余观众层维持零信源痕迹；逐字稿 55→56 句、1273→1307 字（仍在预算窗内）。
- 配套机制：vibe-video.toml 增 `[check_series.source_credit]` 署源豁免白名单（规则 7 有界豁免，RSI [I-080](https://github.com/ThreeFish-AI/vibe-video/blob/main/docs/.agents/issue.md)）；制作流程 ⑥→⑩ 随 PR 启动（⑦ 配音用本人克隆声）。
### Claude Code 机制二十讲系列建档 + 首集《Agent Loop》文案轮（claude-code-chapters ep1，2026-10-29）

- 课程站点 20 章 1:1 拆集新系列（每章一集、每集约 5 分钟；旧系列 claude-code-explained 并行保留、建成后退役）：series.json/series.md 登记 + source-map/claude-code-chapters.{md,toml}（20 章归属，ep1 钉 main `7226f555`、ep2–ep20 规划态钉站点轨 `67a9126c`）+ vibe-video.toml course_series_ids 增补。
- 首集 ep1《Agent Loop：给模型装上手》Stage ①–⑤ 文案轮完成、**待用户审批后进入制作**：C 型冻结现行 171（I-234 后代次）+ 台账 6 条（verify FAIL 0/WARN 0、audit FAIL 0）+ 双钉字节归档（7226f555/67a9126c）+ 原型复算（实验 1 升【一】级）；策划（6 幕 ≈5 分钟含片头、钩子矩阵 5 选 1）+ 逐字稿 55 句 1273 字（build 5.0 分落窗 [4.4,5.6]）+ story 档配音台本；机器门 build/pre-tts/pron/check_series 全绿。
### 《Tool Use》文案轮：ep2 建档 + 翻钉 main + 实验 2 复算（claude-code-chapters ep2，2026-10-29）

- 第 2 集《Tool Use：多加一个工具，只加一行》（s02_tool_use 单章）Stage ①–⑤ 完成、待用户审批：scaffold 建集 + series.json/series.md/集 README 登记 + C 型冻结现行 171（与 ep1 同冻结正文代次，取材 §4 单章主线）。
- **翻钉决策**：ep2 自系列建档的站点轨规划态钉复核后翻钉 main `7226f555`——站点轨 s02 判据仍写收尾字段（直引必与 ep1 所教「认内容不认字段」自相矛盾）、main 前移新增「Bash 已经能做这些事，为什么还要加工具？」接口论证一节；站点轨 `67a9126c` 降为 s02 独有「深入 CC 源码」附录正源（s02f-* 台账补登，恒【三】级）；source-map 双钉覆盖同步（main 轨 [1,2]、站点轨 [3..20]），站点页 s02 指纹与 2026-10-07 基线零漂移。
- 实验 2（拔掉 tool_use_id 配对 → pairing_errors 0→2、轮次 10/10 不退化）本集 selftest 复算升【一】级；台账 6 条（s02-* / s02f-* / s02-site / doc-tool-use-overview 两态交替 e382ed 态 WARN 复核确认）verify + audit FAIL 0。
- 剧本 v1：50 句 1325 字 6 幕（正文 ≈5.2 分 + 片头 23.5s ≈ 5.6 分落窗）；④ 三路校验（A 真实性 0 RISKY / B 外行 1R+6⚠️ 全修 / C 纪律 1⚠️）+ ⑤ 成文优化两轮（独立评审 REWRITE=5 全修 + 4 建议采纳）机器门全绿；首尾署源制沿用（片头角标 p0-01 + 片尾署源句 p5-06/p5-07，工作区 vibe-video.toml `check_series.source_credit` 登记）；本集概念色 core #EFB13C（查表分发）/ warn #EF6461（accents 第二色授 mech），环体恒定锚 #D97757 承系列。

### Automating ML for Science（Agent4Sci）精读与通俗拆解入库（agent-harness 181，2026-10-29）

- 新增 [181 精读](docs/research/agent-harness/181-agent4sci-scientific-hills.md)：arXiv:2610.28763v1 首读（2026-10-20，Anthropic Fellows Program，arXiv perpetual non-exclusive）——20 个已发表科学 ML 基准的长时程爬坡测试台：裸仓库试点 12 任务 5 作弊（四类）催生「标准化+三阶段协议」（封存测试集/独立评测/轨迹审计，120 对三家族审计全一致）；四前沿 agent 全基准全自动改进（Opus +10.4%）但增益以通用工程招式为主（run 方差分层 σ=1.5 vs 19.6、HPO-only 只回收小部分）；三缺陷三技能近翻倍（10.4→20.1，PFDelta 64.4→91.0 物理洞见）；三天长跑反例（洞见门控不随时间来、CarbonGlobe 过拟 −25%）；五规律三争议五批判边界。
- 配套纯标准库原型 [agent4sci_lab.py](docs/research/agent-harness/assets/agent4sci_lab.py)（15 断言 selftest + E1–E5 破坏实验实测退化，M2/M3 对账论文表 2/5/6 数字）；4 张论文原图（fig1/2/3/5，fig2 等比降采样过体积门）入 source-figures 并登记台账。
- 登记面：research readme 第九节、knowledge-map Research 节、source-figures README、issue I-241。

### Memadapter 论文精读入库：记忆诱发谄媚的检索后治理（cognitive-context 015，2026-10-28）

- 新增 `docs/research/cognitive-context/015-memadapter-counterfactual-adaptation.md`（arXiv:2610.05162v1，CC BY 4.0）：受控实验证「准确记忆也诱发谄媚」（96.0%→77.3%）→ 反事实归纳任务无关边界（式1–3）→ 任务条件化使用指令（式4）→ 证据锚定生成＋支撑轨迹核验（式5）；三基准五记忆系统三骨干主结果、消融与运行时，五规律三争议与批判边界五条。
- 配套纯标准库原型 `assets/memadapter_lab.py`（九场景确定性仿真：变体阶梯 3/9→7/9→8/9→9/9，E1–E4 破坏实验实测退化）；archify 三阶段机制图四件套入库（`memadapter--three-stage-pipeline`）；论文原图 4 张（图1/2a/2b/3）入 source-figures 并登记台账。
- 登记面同步：research readme、knowledge-map、mermaid README。

### Daily Stock Analysis（DSA）精读与通俗拆解入库（agent-harness 178，2026-10-27）

- 新增 [178-daily-stock-analysis](docs/research/agent-harness/178-daily-stock-analysis.md)：以 67k star 开源仓 ZhuLinsen/daily_stock_analysis 钉点 `4e622643`（2026-10-25，产品站 v3.33.0-10-g4e622643 同源构建）+ 站点 12 任务指南原生页 + 系统论文 arXiv:2608.26990v1 三源首读：五段证据到报告流水线与双执行路径、八态证据状态与六块质量评分（缺数据≠中性、核心块降级禁高置信）、多源回退三层防护（回退链/熔断/冷却）、模型路由三层配置×两层路由与能力准入（可替换≠等价；13 家 prompt-cache 登记未开门的预留态）、15 策略技能与信号资格分选（无效进诊断、互斥穷尽）、分歧显式化+RiskGuard 只降不升、决策信号 1d–10d 后验与 Beta(15,15) 收缩权重自校准；五条底层规律、三个争议与「论文 1457/596 契约测试只证软件一致性」的批判边界五条。
- 原型 [dsa_lab.py](docs/research/agent-harness/assets/dsa_lab.py)：五机制纯标准库确定性复刻（M1 回退+熔断+冷却 / M2 八态+质量分+置信帽 / M3 路由+能力准入 / M4 信号分选+聚合+分歧 / M5 RiskGuard），`--selftest` 全绿 + E1–E5 破坏性实验实测退化。
- 图资产：`dsa--evidence-pipeline` / `dsa--controlled-synthesis` 两张 workflow 图走 `.mmd` → archify finalize showcase 四门 → 双主题 PNG（candidate JSON 入 `docs/diagrams/`），mermaid README 登记；信源原图 5 张——论文图 1/2（arXiv:2608.26990v1 题注锚定裁切，CC BY 4.0 署名）与决策仪表盘/大盘复盘/告警中心三张仓内真实产出样例（钉点 commit 取图、MIT）——入 `docs/assets/source-figures/agent-harness/` 并登记。
- 登记面：research readme / knowledge-map / mermaid README / source-figures README / issue I-239。
- 验收：56 行源稿对账（8 行返工复判收口，COUNTS 全零）+ 增量 Checker 核外行补阙 26 行 + 盲评 3 章（成稿全胜）+ 外行四测四项出闸（LLM 代理作答；两处事实错误经测出并修正：信号别名表无中文、hold 官方中文为「持有」）。

### Harness 到 Harness² 双源精读与通俗拆解入库（agent-harness 179，2026-10-28）

- [179 精读](docs/research/agent-harness/179-harness-to-harness2.md)：Harness-Zero（arXiv:2609.24974v1，训练期审阅门蒸馏进权重、部署卸载）× Harness²（arXiv:2610.14224v1，部署期冻结模型的对比式 PPC + 双层递归库）合并精讲——互不引用、非换代，按「同一问题的两条互补路线」组织；两篇公式链 (1)-(5)/(1)-(4) 逐条白话拆解，正文 4 张论文原图（CC BY 4.0，TeX 源码包矢量 PDF 渲染入 `docs/assets/source-figures/agent-harness/`），配套纯标准库原型 `harness2_lab.py`（selftest + D1–D5 破坏实验 + 字数门禁 count 模式）。
- 登记面：research readme 第九节、knowledge-map Research 节、source-figures README（agent-harness 分组）。

### 信源原图资产库统一：papers/ 迁入 source-figures/（2026-10-26）

- `git mv docs/assets/papers/multimodal-models`（KTP 论文图 1–7，PR #1211 建）→ `docs/assets/source-figures/multimodal-models/`，全仓仅此一个原图库；240 正文的 7 处图片路径同步。
- knowledge-map「论文原图资产库」索引行并入「信源原图资产库」行（补 multimodal-models 分组与论文原图命名说明）；source-figures README 增 multimodal-models 清单节；I-238 同类问题影响条收口。
- 基于 #1210 分支（本 PR 的 base 为其分支）：库 README 与索引行的既有内容由 #1210 引入，两个 PR 按序合并（先 #1210 后本 PR）。

### 014 OpenViking 精读补入 10 张信源原图 + 新建信源原图资产库（I-238，2026-10-25）

- [014 精读](docs/research/cognitive-context/014-openviking.md)补入 10 张信源原图（「信源原图 N」独立编号，不动图 1–14）：§3 博客 User/Peer 反例图、托管版 peer 隔离架构图、博客 Agent Hub peer 子树实拍；§4 托管版 L0/L1/L2 渐进加载图；§7 钉点网关 one-turn / tool-loop / architecture 三张官方 SVG；§9.1 README 基准图；§9.2 VikingMem schema 图；§9.3 官网 product 页实拍。候选来自五渠道普查 + 逐图对抗核验 + 完备性复核（64 候选 → 10 张），图中数字逐项对钉点 `6227af51` 代码核对。
- 新建 [`docs/assets/source-figures/`](docs/assets/source-figures/README.md)：逐图登记出处、许可与处理方式；SVG 无头 Chrome 2× 栅格化、透明底烘底，单图 ≤ 1280 KiB；arXiv non-exclusive 许可的 TrieHI 图只给链接。[doc-media-assets §2](docs/.agents/doc-media-assets.md) 决策表增「信源原图」一行。
- 随图更正：§7 补「插件在场网关让位」（`kernel.py:212/231`）；§9.1 ClawWork 数值卡仍显示 −22.8%（与 §11.2/换代对账两处同步）；§9.2 about 页 404 改指首页、TrieHI 端到端数字与厂商自报同源、DirIndex 结构差异给代码锚点；§9.3 N1 改「同页新旧并存」并新增 N6–N8（托管版产品页递归口径 / 首页 82.26% 与 63% 自相矛盾 / 三页漂移）；参考 [7] 作者更正、新增 [14]–[16]。
- 登记面：knowledge-map（新增资产库索引 + 014 条目）、research readme、issue I-238。

### 统一多模态模型 KTP 论文精读与通俗拆解入库（multimodal-models 240，2026-10-24）

- 新增分组 `docs/research/multimodal-models/`（`_category_.json` position 10，「多模态模型」）与 [240-visual-generation-knowledge-transfer](docs/research/multimodal-models/240-visual-generation-knowledge-transfer.md)：arXiv:2610.21459v1（Tsinghua × Z.AI）首读，读 TeX 源码包 + 图 PDF 文字层 + HTML 渲染层，配套仓库钉 `218a2741`（无许可证文件，只转述评分规则）；补读八篇（BAGEL / SenseNova-U1 / X-Omni / Modal Aphasia / Physics of LM 3.1 / 多模态预训练知识流 / 跨模态记忆 / 理解生成协同）。KTP 测量设计、直接迁移落差、对齐集 / 测试集切分的跨实体迁移与号码 / 书名天花板、交错样本与图像损失消融、先画再读、关联统计；五条规律、两个争议、「材料没有证明的事」五条（含表 2 直接迁移行与对齐行分母可能不同、两把尺子松紧不同）。论文图 1–7 以压缩副本入库 [`docs/assets/source-figures/multimodal-models/`](docs/assets/source-figures/multimodal-models/)，按首次提及处落位，题注逐图署名、注明版权归原作者且仅作学习引用；图 5 曲线走势经 PDF 矢量坐标定标核对。
- 原型 [ktp_lab.py](docs/research/multimodal-models/assets/ktp_lab.py)：复算层（表 1–4 均值、分母粒度、表 4 与表 2 联立整数解）+ 评分层（独立实现文字整串一致与画图编辑距离容差）+ 玩具模型示意层，E1–E5 破坏性实验实测退化，`--selftest` 全绿、仓库根零残留。
- 图资产：`ktp--intervention-ladder` / `ktp--protocol` 两张 workflow 图走 `.mmd` → archify finalize showcase 四门 → 双主题 PNG，回执与 candidate JSON（`docs/diagrams/`）随产物入库，mermaid README 登记。
- 登记面同步：research readme（新增第十节）/ research `_category_.json` / knowledge-map / mermaid README / CHANGELOG。
- 验收：202 行待核 × 多轮独立 Checker（COUNTS 全零）+ 盲评 3 章 × 2 判官（均判成稿胜）+ 外行四测（读懂、看会、学通出闸，听知记已知局限；LLM 代理作答）+ 增量 Checker 核对外行补阙。

### claude.dev 全站精读与通俗拆解入库（agent-harness 177，2026-10-24）

- 新增 [177-anthropic-claude-dev-blog](docs/research/agent-harness/177-anthropic-claude-dev-blog.md)：以 2026-10-23 全站快照（sitemap 20 URL + RSS 16 篇 + 5 条视频官方英文字幕）与 7 组官方文档补读（Claude Tag / Managed Agents / mods / effort / prompt caching / Opus·Sonnet 5.5 发布页 / workflows）为信源的全站首读——账单模型、effort 实证、脚手架生灭律、七层评审防线、无人值守自动化三件套、执行环境三级跳、mods 与 workflows 可编程面；配 [claude_dev_lab.py](docs/research/agent-harness/assets/claude_dev_lab.py)（五机制原型 + E1–E4 破坏性实验）与两张 archify 图（review-layers / context-prefix-cache，finalize showcase 四门回执随产物入库）；readme/knowledge-map/mermaid README 同步登记。
### PR #1205 双 failing check 修复：source-map-js 全仓 override 与 perceives 六包安全地板（I-237，2026-10-23）

- **Dependency Review（GHSA-68fv-2mgg-jv7q，high）**：根 `pnpm-workspace.yaml` overrides 增 `source-map-js: '>=1.2.2 <2.0.0'`，15 个分集 `video/pnpm-workspace.yaml` 同口径，`pnpm install --lockfile-only` 重锁根 + 15 分集 lockfile（每份 5+/4-、`source-map-js@1.2.1` 全仓零残留）。
- **Perceives CI / Security Audit（48 条新报 advisory，6 包）**：[pyproject](apps/negentropy-perceives/pyproject.toml) 抬地板并重锁 [uv.lock](apps/negentropy-perceives/uv.lock)——pillow override 12.3.0→13.0.0（35 条 CVE/GHSA，图像解析攻击面）、aiohttp 3.14.0→3.14.4（8 条）、pypdf 6.19.0→6.21.1、certifi 2026.10.19 / opentelemetry-api 1.45.1 / virtualenv 21.14.9 入 override 层；实际解析 3.14.5/6.21.2/21.14.13，邻接带动 distlib/packaging/yarl 三小升，`uv lock` 零冲突。详见 [I-237](docs/.agents/issue.md#I-237)。
- **Dependency Review 二层（2026-10-23 当日新发布的 Next.js advisory，5 条：3 critical + 2 high）**：`next@16.3.5`（#1145 核销批刚升的版本）命中 GHSA-vcvr-r3jv-pc5j/2464-fhr4-w9xw/673q-mjm6-r5xr/cjq9-62q9-8jv4/p3m5-59mp-jv5r，16.x 线并集修复版 **16.4.1**——ui 与 wiki 的 `next` / `eslint-config-next` 16.3.5→16.4.1，根 lockfile 重锁（邻接带动 sharp 0.35.4→0.35.5）。
### causal-chain 图树基座口径对齐 §3.1 保留段（2026-10-23）

- `openviking--causal-chain`（014 图 6）树基座节点 sublabel 旧口径「resources/user（含peers）/agent」对齐为「resources/agent/user·保留段」（width 170→180）、「怎么读这张图」卡片补枚举「user 空间含保留段 peers·privacy·sessions，peers 子树内容段仅 memories、resources（§3.1）」；archify finalize showcase 四门重过、双主题 PNG 重采（1165K/1107K 过 1280KiB 门）、.mmd 文本源与 mermaid README 注记同步；正文图例与图号不变。


### 精读文档批量缩写首现注解：11 篇 527 处落改 + 机制章走查审计 24 缺口登记（I-236，2026-10-23）

- **范围**：[011](docs/research/cognitive-context/011-horizon-context.md)/[013](docs/research/cognitive-context/013-context-layer-blueprint.md)/[170–176](docs/research/agent-harness/)/[220](docs/research/agent-infra/220-skills-supply-chain.md)/[230](docs/research/agent-infra/230-agent-skills-standard.md) 共 11 篇（I-235 登记的同规排查批次，与其同支合并）；依 plain-language V7/D9 与 lecture-format 硬律 5。
- **落改**：527 处首现注解（011×65、013×124、170×19、171×13、172×34、173×22、174×46、175×62、176×15、220×84、230×43）；豁免/已注解 459 项不动；日志引用块、代码块与 IEEE 参考文献块零接触。
- **验证**：机器三查（代码块逐行一致、数字零删除、表格结构一致）+ 全量括注人工通读；013 的 MRTR「全称待核」占位经 MCP 官方仓核实为 Multi Round-Trip Requests（SEP-2322 Final）改写定稿。
- **走查审计**：24 处「具体输入端到端走查」缺口登记于 I-236（011 §3 骨架/§3.2/§3.3、013 §12.1、172×2、173×7、174×1、175×4、176×2、220×3、230×1），待按篇独立补写；主力机制章（011 M1–M7、013 五轴、171）走查覆盖良好。### 014 OpenViking 精读 §2「一树三相三面」图例与机制解说补全 + 全文 12 图挂载（2026-10-22/23）

- **§2 全貌章补全**：开篇段后新增「一棵树 / 三个相（编目·写路径 / 检索·读路径 / 记忆·回写路径）/ 三个面（网关 / 治理 / 编译）」概念块——每块机制解说 2–4 句（全部引自正文既有断言、零新数字）+ 专属图例 + § 指针；修复换代重写时总纲从「两相」升级为「一树三相三面」但图例与分概念解说未跟上的缺口。
- **新增 3 图（archify finalize showcase 四门 + 双主题 PNG）**：`openviking--panorama` 全貌总图（§2 图 1：树居中、三相绕树路径、治理面边界包裹、网关面代理读写、编译面虚线不展开）、`openviking--gateway-proxy` 网关面五步一轮（§7 图 10）、`openviking--governance-layers` 治理面六层（§8 图 11）。
- **修订重渲 5 图（去旧代比喻残留 + 对齐换代口径）**：`uri-scope-tree` 补 peers/{peer} 一等子树、去「馆藏区/档案室」喻体（§2 图 2）；`session-commit-two-phase` Phase 2 改「长期记忆提炼（WM 摘要默认关、按次开启）」、去「装订/盖章」喻体（§2 图 5）；`tiering-l0-l1-l2` 术语对齐（文件摘要、L1 首段按句界，删不可证的「H1 后首段」）；`freshness-bubbling` 统一「刷新」措辞并补「无基线立即刷新」分支；`memory-identity`「查号」改「文件名直查」。
- **挂载 12 图与图号重排**：014 由 2 图扩至 12 图（§2 图 1–5、§4 图 6/7、§5 图 8、§6 图 9、§7 图 10、§8 图 11、§10 图 12），图注沿用 014 斜体格式；mermaid README 索引同步登记 3 新图、锚点去图号化（图号易腐），5 枚 .mmd 头注随修订更新。
- **对抗盲审修复**：图 3 图注删旧代遗留的「R/N/F/V 快照与差异计划」表述、对齐图体实际环节（URI 规划与内容提交 AGFS，#1198 遗留脱节），`ingest-phase` 随之重渲（「TreeBuilder 规划 URI」类名改通用「URI 规划 · 结构推导 · 类型与归属」，§3 锚定）；`intent-typed-queries` 重渲去「翻手册」喻体（改「找技能」）；panorama / uri-scope-tree 副标签去无正文出处的例证（「手册 · handbook/ policies/」「技能 = 一个目录」）。盲审 A–F 六节复验：数字对账全过、换代口径 5/5、图号链接 36 资产零缺失、§2.1–2.3 与 §6 标题未动。
- **candidate JSON 入库**：10 张经本次重绘的图按仓内新图先例（#1196 起）补交 `docs/diagrams/<slug>/<slug>.json`（带 EOF 换行，从入库路径重跑 finalize、HTML 字节复现、回执 specification 指向入库文件），014 图注同步追加 candidate 链接；retrieval-phase 与 lab-break-matrix 两图本次未重绘，沿用既有回执。

### 014 §3 三空间机制讲透：命名空间地图 + 单步沙盘 + 新图 openviking--namespace + 全篇缩写首现注解（I-235，2026-10-22）

- **§3 重构**：按「3.1 三空间地图 → 图 3 → 3.2 单步沙盘 → 3.3 细节」重铸——`visible_roots()` 三可见根（NS:180 代码锚）+ user 保留段（peers/privacy/sessions）+ 结构反例；沙盘以「support-bot 接待 customer-alice」六步走完一条记忆落位（URI 逐段推导、md5 主键实算、peer_scope 过滤），补齐 lecture-format 起草纪律 2 要求的具体输入端到端走查。
- **事实修正（代码胜出）**：peers 子树内容段按钉点仅 memories、resources 两个（`_PEER_CONTENT_SEGMENTS`，NS:18）——文档「peers 下 memories|resources|skills」表述与 lab `context_type` 的 peers/skills→skill 分支均改正（peers 下 skills 类型回落 resource）；§2.1/§2.2/§11.1 连带口径同步。
- **lab S1 明细化**：S1 输出改为 9 条 URI→类型/属主/peer 实跑明细 + 4 条新断言（peers/skills 反例、peers/resources、user/resources、sessions/**）；selftest 与 B1/B3/B4/B6/B7 五路破坏实验实测口径不变，§10 行号锚零漂移。
- **新图 openviking--namespace（§3 命名地图；经 #1202/#1201 两轮并图后为图 7，现全文 14 图）**：archify architecture showcase，finalize 四门过（validate/deliver/check/browser-check），交叉 11→2 收敛；双主题 PNG 947K/887K 过 1280KiB 门；入 mermaid README 登记；与修订后的 uri-scope-tree 并存——彼为 §2 总览、此为 §3 机制明细（保留段/推导规则/反例）。
- **全篇缩写首现注解**：A 档 26 项（AGFS/RAGFS/URI/ACL/VLM/MCP/DAG/NOOP/BM25/HKDF/AES-256-GCM/KMS/pp/OV/WM/KB QA/RAG/LLM/md5/sha256/LoCoMo/tau2/HotpotQA/ClawWork/FinanceBench/OVPack）+ B 档 10 项（VikingMem/TrieHI/VikingRAG 论文名微注、OVE1、digest、embedding、SQLite、failover、harness、R/N/F/V），依 plain-language V7/D9 与 lecture-format 硬律 5；日志引用块与 IEEE 参考文献块不夹注。

### 视频文案「拆/失效」词族整改：14 集口播/屏上字与前置文档语义位分档落改（I-234，2026-10-22）

- **口径**：「拆」按语义位分档（分析→拆解、切分→拆成/拆分、消融→关掉/去掉/移除、字面与成熟隐喻保留、误用成语改写）；「失效」名词位→问题族（三种问题/问题卡/问题类型/问题登记簿）、与「提问」撞义句用错误/出错方式、动词位保留。改写只动汉字，数字/句 id/读音标记/引文/日志转录/代码注释零触碰。
- **落改面**：448 处（12 集台词四面同步 narration.md/narration.json/chapters.json/cues、tsx 屏上字串、storyboard/planning/README/research、上游精读 170–176/200/220/230/011/013/014/140–144/mapping、series.json topic/statusNote、series.md、live 项目、docs/research/readme + knowledge-map 索引同步）；442 处判定保留（标准复合词、门牌房隐喻、冻结面）。改名概念全仓追引用（问题登记簿等）。
- **验证**：门禁基线对比零新增 FAIL（逐集 check --check-scenes / verify_skeleton / check_series 均与改前一致）；台词四面 lockstep 对账全绿；残留未裁决 0。11 集状态三处标「旁白/屏上字已改（I-234）、成片待重制」；图示/录制资产（archify json/views/manifest、docs/diagrams、docs/assets 共 160 文件）只登记待重录清单（issue I-234），未改动。

### Added

### 014 OpenViking 精读换代重写（2026-10-22）

- **[014 精读笔记](docs/research/cognitive-context/014-openviking.md) 换代重写**（/guided-learn §7 再精读协议；钉点 `14a7b81`→`6227af51`，v0.4.21→v0.5.1.1，390 commits）：上游 **#5450 删除目录递归检索**（检索相重写为「全局召回 2×limit 池 → URI 去重 → 单遍精排读 abstract → 阈值后置」+ context 六域装配）、Working Memory 默认关闭、User/Peer 归属模型一等化、Gateway 模型代理（Beta）与治理面（多租户/ACL/信封加密/隐私配置/git 快照/OVPack v3/多写 V2）成章；旧八条文档 vs 代码矛盾六条上游已修复（ClawWork 算术错改原始数口径），新增营销页滞后矛盾清单 N1–N5；旧五规律重铸第 3 条（池边界取代导航门）、争议 1 因上游自我改判重述；总类比（图书馆剧场）按现行规约拆除、局部类比五条经遴选续任，费曼实录移存会话 lab。
- **配套更新**：[openviking_lab.py](docs/research/cognitive-context/assets/openviking_lab.py) v2（检索段按新算法重写、新增 S7 peer 归属与 S8 六域装配场景；B2/B5 随上游机制删除退役，B1 重铸为「拔摘要→精排致盲」、新增 B7 候选池边界）；archify 三图重绘（retrieval-phase 换代版 / intent-typed-queries / lab-break-matrix）；[机制映射](docs/research/mapping-negentropy.md) OV 域 13→15 条四桶重验（OV-5 检索改判、新增 OV-14 归属模型 🔶 与 OV-15 网关代理 ⏸）。

### Context Layer 第 2 集克隆终声成片交付：v7 增补 + v1 首交付与评审修复 v2/v3 重渲（2026-10-21/22）

- **[分集 README](apps/negentropy-influence/episodes/context-layer/context-layer/README.md) v1→v3 交付**：逐字稿 v7 增补（351 句 8291 字：开环承诺、登记行解剖、两级预算、执法点四层、倒 U 分解、RRF 机制、晋升三关、G 法则验收、三步审计等缺口，过④⑤独立评审清零）＋分镜 v5（101 镜 / 137 cue）＋配音台本 narration.cues.toml 首配；画面 v7：z 序修复（RecapDim 泛化）＋四新镜装置（登记行解剖 / 预算走查 / RankFusion / AuditCard）；archify 12 图 63 章本 worktree 重录；终声＝IndexTTS-2.5 本人克隆 story 档 df=1.0（用户显式授权 `--final-voice`），`--plan` 口径 148 块全量缓存；v1 成片 27:31.77（2026-10-21 归档）。
- **review-once 评审修复 v2/v3 重渲归档（2026-10-22）**：v3 按作者裁决给 1-Eb 镜首补 lead={false}（承 1-E 跨图背靠背，与全片惯例统一）；P4 幕级角标锚点误减镜偏移（角标提前可见）、P7 7-K 引入条漏随结论淡出、P0 0-G 补 p0-26b hold cue（cue 136→137 与分镜对齐、消漏窗与重入弹簧）、RecapDim 三份实现收敛 components/ 单源（P1/P2 可见行为不变）；帧数/时长与 v1 一致（49553 帧 / 1651.77s），全幕抽帧 QA FAIL 0 / WARN 0（含尾幕）。

### 013 蓝图用词整改收尾：「锚」字行话与自造词连图连兄弟文档统一（2026-10-20）

- **[013 蓝图](docs/research/cognitive-context/013-context-layer-blueprint.md) §2.2 补全论文定义 1–4**：按 arXiv 2510.26493 原文补上漏列的定义 2（交互），符号先给白话再给记号，并用论文自带的 Gemini CLI 例表落地实体→Char(e)→本蓝图来源类。
- **去「锚」字行话与自造缩略**：「一手锚」→「一手信源」，证据锚/转锚/正锚/详锚等按出处、对应、依据、转引、正面实证改写；挂点→接入点、负发现→未接入项＋正面实证、进窗/入窗→进入窗口、实调用→实际调用等；「锚定」系技术术语与稳定名（现算、错数、双计、入账、对位等）保留。
- **配图 8 张随字重渲**：assembly-economics / ingest-pipeline / injection-points / read-pipeline / failure-map / architecture / layer-mechanism-map / first-class-object 的 candidate 改字后 finalize 四门全过 + 双主题 PNG 重采；011 / mapping / knowledge-map 的「一角」「机制载荷」同步。
- **三个自造词直述化（作者确认定稿）**：信封→条目元数据、摘要梯→分级摘要、自供链→自动供给回路（M7，§3.3）。详见 [I-232](docs/.agents/issue.md#I-232)。分集媒体面（context-layer-video）旧词逐项移交 [I-230](docs/.agents/issue.md#I-230) 待收敛，「`.mmd` 唯一可编辑源」过期陈述另登 [I-233](docs/.agents/issue.md#I-233)。

### issue.md 双层结构整改与 ID 命名空间迁移 ISSUE-NNN → I-NNN（2026-10-17）

- **[issue.md](docs/.agents/issue.md) 双层结构整改**：按 AGENTS.md「术 · Issue」规范重构为头部五列索引表（ID / 标题 / 完成状态 / 完成时间 / 详情锚点）＋ 主体详情块（`<a id>` 锚点 + `## I-NNN：<标题>`）双层结构，全文按 ID 升序重排；7 组撞号重编（020/058/059/066/118/119×3/128 共 8 块后现顺延为 I-220~I-227，首现保留原号）、两条无 ID 日期标题条目补编 I-228/I-229、新登记 I-230 迁移条目；完成状态（✅×218 / 🔄×9）与完成时间（标题日期优先、缺失走 git 引入日期回溯）全量补齐；原明文 `NE_AUTH_TOKEN_SECRET` 值脱敏。
- **ID 命名空间全仓迁移 `ISSUE-NNN` → `I-NNN`**：281 个 tracked 文件约 1189 处（源码/测试 docstring、CI、Dockerfile、pyproject、docs 主体、CHANGELOG、db migration 注释、媒体脚本与取证快照文本）同号替换；文件内与仓内小写 slug 深锚点约 45 处统一改规范锚点 `#I-NNN`；历史 commit message 中旧 `ISSUE-NNN` 按同号映射读作 `I-NNN`（映射声明见 issue.md 头部）。
- **archify 三图随字重渲**：context-layer--failure-map / context-layer-blueprint--layer-mechanism-map / context-layer-blueprint--mcp-threat-model candidate 改字后 finalize 四门（validate / deliver / check / browser-check）全过 + 双主题 PNG 重采（全部过 1310720 B 门）。
- **媒体面待收敛**：分集脚本（narration 备注行 / storyboard / planning）文本层已同步改字，narration.json 零命中故音频零漂移；屏上字与已录制章节素材、成片中的旧字样随下一轮渲染与生产 pass 吸收（I-230 登记）。

### 013 蓝图去比喻整改 + Context Layer 第 2 集零类比重制（2026-10-16）

- **[013 蓝图](docs/research/cognitive-context/013-context-layer-blueprint.md) 去比喻**：23 个自造比喻词族约 300 处 + 边界词族约 240 处全部改技术直述（复利轴→沉淀轴 Consolidation、机制=接缝组合→多轴组合、G2 两道独立保险→注册期与运行期校验互不替代、G6 死要有葬礼→退役路径必备、L1 出身有出处→每条记录带来源、L2 铸形裁决→校验与裁决、L5 沉淀回灌→沉淀与回写、三症状三病灶→三类失效现象与三个根因、权限天花板→会话权限上界、三道闸→三项入账校验、宽进严出→高召回初检→重排→top-k 截断、双轨→两条供给路径等）；9 处章节标题改名；业界术语与引文原词保留；数字多重集/链接/稳定键三重断言零漂移。**[011](docs/research/cognitive-context/011-horizon-context.md)** 共用术语 57 处同步；**lab 原型** 26 处输出字面量直述并重过 selftest；**13 张 Context Layer 配图**比喻标签全量直述、candidate 从 HTML 反提取全量入库 `docs/diagrams/`（8 张达成逐字节还原回路）并重渲（finalize 四门全过、节点拓扑坐标零变动；三张 2.17 遗留图边路由按 3.0 门重排）。
- **[Context Layer 第 2 集](apps/negentropy-influence/episodes/context-layer/context-layer/README.md) v4 零类比重制**：弃民航维修 MRO 剧场（违反对齐 guided-learn 类比硬律的「严禁贯穿全片剧场」条款），改为组件直讲——组件名 + 一句白话 + 贯穿请求「上季度华东区的重复购买率是多少？」三步走查；逐字稿 v6（293 句零喻体）、新标题《拆解 Agent Context Layer：上下文怎么供给、治理、装配》；archify 12 图 116 cue 重锚（锚定 39.6%）；分镜 v4 97 镜；恒定视觉锚 RequestCard、Map-First FiveAxisMap、读/纳管双管线真名走查（Resolve…Emit / Ingest…Tag·Index）。

### 013 蓝图各章开头同标准修复（2026-10-15）

- **[013 蓝图](docs/research/cognitive-context/013-context-layer-blueprint.md) §2/§7/§12/§14 开头修复**（全章开头扫描后的重中病灶，§1 同一套标准）：§12 导言电报体键值对（「Engine=调度中枢；…」）改叙述句并补本仓系部框架，ISSUE 四件归位 §12.5 指针；§7 导言一句塞五判定点的嵌套括号拆开，RRF 释义独立成句并补「加权」；§2 双「本章」目录预告改章旨流，a16z/Atlan/Context Engineering 2.0 首现带口径，「总账」统一为「登记簿」；§14「最后收束：」提示语冒号删除。事实与数字不变；§6/§8/§9/§11 正面样本与五轴章骨架未动。

### 013 蓝图 §1 开篇导言人话化重写（2026-10-14）

- **[013 蓝图](docs/research/cognitive-context/013-context-layer-blueprint.md) §1 开篇导言重写**：原导言先抛三条「验收观」、后补「登记簿是什么」，8 类记号挤在一句里，读表说明悬在表前；改为先用 §1 表内三个坏法起笔，再讲本章做什么与对后文的约束，三条验收规矩改写成带信息的判断句，记号改成两列速查表。事实与数字不变，「登记簿」一名到底；ADR 五条释义删去（§3.6 台账为单一事实源）。外行读者代理两轮盲读（第二轮换同构问法）：主线与迁移题答对，修掉首次出现未讲清的词；剩余未解项是后文才展开的领域前置知识。

### 013 蓝图去元内容化：评判与多状态登记措辞移出正文（2026-10-13）

- **[013 蓝图](docs/research/cognitive-context/013-context-layer-blueprint.md) 只留 Context Layer 主题内容（1304→1176 行；后续同日排版调整 +16 行至 1192）**：删除 §0「判定面总则」与散布各章的三级证据徽、as-of Stamp、接线态/判定/状态列、销账/写面/做面协议、转引处置表与证据表（原 §13.1/§13.2）、§3.5 旧结构换算、§10.4 证据时效条、§11.4 状态注记；§0.3 的失败形态优先、反事实存在性、绕开测试三条纪律收成 §1 开头「验收观」。§1 九簇 42 行改为四列（失效形态/证据锚/堵住机制/验收判据），本仓整体现状由 §12.4 映射表承载，其余章节仅在各自事实行内保留「本仓现状」说明；§13 前移为「动手实验室与官方护栏」（13.1/13.2），§1–§12、§14 章号不变；五组高频数字的限定保留在引用行内。
- **联动**：`context-layer--failure-map` 图改立意为「九簇失效形态总览」并重生成（html/PNG/回执）；`context-layer-blueprint--architecture` 图「六列」改「四列」并重生成；readme、knowledge-map、mermaid 台账与两张复用图的 `%%source` 头同步去 Stamp 措辞。

### Agent Skills 格式层精读合并：090 并入 230（2026-10-13）

- **合并**：一代格式层精读 090（527 行，历史版本）并入 [230 现行精读](docs/research/agent-infra/230-agent-skills-standard.md)后删除（全文经 git 历史可溯）；供应链续篇 [220](docs/research/agent-infra/220-skills-supply-chain.md) 是不同主题（分发/签名/版本，230 §12 已将其划为 Out-of-Scope），保留不动。吸收内容：§8 规范↔参考实现分歧表由 6 行扩为 13 行并加「实证」列（含 4 处真实 skills-ref 实跑复现：CJK 名称放行、frontmatter 非行锚定切分、逗号 allowed-tools 不校验、`to-prompt` 坏文件整体失败）、一代原型 B3（description 超长目录 +255%）与 B4（切分静默失败）实验行、B5 的 location 顺序延伸推演、RFC 9413「virtuous intolerance」锚点、规范未定义项清单、自触发的结构性弱点、目录规模上限批判；
- **不带入**：手册柜总类比与费曼考评实录（现行规约禁总类比、实录留 lab）、B1 的 16.9×（玩具域，沿上轮裁决）、090 的五规律与争议 3（供应链信任属 220 主题）；
- **改链**：mapping-negentropy 四处、knowledge-map（删 090 条目，一代原型信息并入 230 条目）、research/readme、issue.md I-194、190 Hermes、mermaid 登记两行（090 系两图改指 230 §3/§4，图文件不动）；分歧计数「六处」改「十三处」同步三处索引。

### 机制映射合并：10 份映射文档并入单一汇总（2026-10-13）

- **合并**：docs/research 下 10 份「X ↔ negentropy 机制映射」（合计 1040 行）并入 [mapping-negentropy.md](docs/research/mapping-negentropy.md) 单一文档，按五个域组织（认知与上下文 HZ/OV、Skills SK、Jev JV、自进化 PG/DR、Agent Harness AN/HM），文首含前缀登记表、跨域结论与统一落地 backlog；10 份原文件删除（全文经 git 历史可溯）。091 与 211 取并集去重（211 的 12 条为底，091 未被承接且仍成立的 M10/M11/M13 独立保留，四桶审计落 `.temp/mapping-merge/`）；221 的映射表（SK-A1–A6）并入，B/C 两节（E3 叙事锚点与数字时效卡）迁至 `apps/negentropy-influence/episodes/skills-supply-chain-video/research/narrative-anchors.md`；
- **改链**：issue.md（I-194~198 的 13 处链接与节指针，含修正「201 §D3/D4/D6」悬空引用——该清单在 201 前代版本 `fb56e7c78`，重写时移除，现指向该提交）、knowledge-map 10 行、research/readme（删 8 行映射行加汇总入口）、090/011/013/014/142/144/180/190/200/220/230×2/skills 设计文档、openviking 与 agent-skills 视频工作区活链接、三个目录分类 description；条目编号统一加域前缀（如 091-M4→SK-M3、191-M11→HM-M11），跨域引用不再依赖文件名；
- **验证**：manifest 保真门（10 份的表行数、✅/🔶/⏸ 分布、锚点集、URL/哈希/日期逐项守恒）、旧文件名与旧节指针全仓终扫仅剩冻结取证面、check_series FAIL 0、相对链接批量校验零死链、wiki build_docs_pack 干跑通过。

### Agent Skills 精读合并：210 并入 230，单一现行版（2026-10-12）

- **合并**：[230 精读](docs/research/agent-infra/230-agent-skills-standard.md) 吸收 210 重学版全部独有载荷后成为唯一现行版，210 文件删除（全文经 git 历史可溯）：新增四家客户端对照表（Gemini CLI/VS Code 实测口径与 [6][7] 引用）、lab2 四项补充实验入 §10（作用域优先级漂移/metadata 强转翻转/朴素解析器伪字段注入/遮蔽告警剥离）、#520 vs #573 与 UTF-8 三 PR 排队证据入争议 2、注入防御题入 §13、新增 §14 与本仓关联；
- **数据勘误随合并落地**：210 的「互操作面损失 33%」实为分母混用（13 条样本严格口径拒 4，其中 1 条宽容口径亦拒，宽容能装而严格不收为 3/12=25%）；「16.9×（39,222 vs 2,321）」在 lab2 无此模式、真实出处是 090 一代 B1 玩具域数字，两者均不带入现行版；
- **改链与溯源**：090/211/220/221/knowledge-map/mermaid 登记/series 元数据/成片 README 全部改指 230 或 gl-notes 冻结快照，4 个 `.mmd` 文件头 `%% source:` 同步改指冻结取数；`check_series` 规则 5 死链门保持 FAIL 0；
- 已知未同步项：E1/E3 成片内的 33% 与 16.9× 数字按交付冻结不回改（gl-notes 快照口径），如需对齐须走重渲。

### 013 Context Layer 蓝图完全重铸：三面蓝图换代（2026-10-10）

- **[013 蓝图](docs/research/cognitive-context/013-context-layer-blueprint.md) 换代重写（542→1304 行）**：guided-learn 禁读推导（推导代理不见旧稿、交叉互审判零锚定泄漏）+ 事后四桶对账（A–J 十类主干零静默丢失，6 处丢失/5 处存疑全部处置）。**结构换代**：旧三轴（五源×五层×CGAVE）→ 三面蓝图——验收面（失效登记簿九簇 42 行×证据锚×徽×机制×判据×接线态六列）、结构面（资产/权威/装配/检索/复利五轴+机制＝接缝组合的 M1–M7 轴向量矩阵）、时间面（生命周期六段 L1–L6+验证环/进化环两一等环+G1–G7 治理落位法则）；四机构隐喻/样板间/CGAVE/五层口诀有据退役，旧版 §0–§15 封存。**证据面换代**：五条转引全部一手核验升级（arXiv 2411.15399/2505.06120/2603.13110/2601.17887/FinanceBench 2311.11944 + USENIX 2602.06547 补档）且限定随行（46/19＝单查询动机示例、−39%＝15 LLM×6 任务均分含能力/不可靠分解、99.6/54.3＝240-msg 细分、+15.8~243.7%＝intent legitimation 非注入、19%＝共享单库最差档）；Redis n=1000/Gartner 60% 如实标注不可升级、Redis 73% 退役（快照零命中有记录死亡）；as-of 双轨（本仓=b2fbb51f5、外部=探针日期）。**范本重锚**：四范本矩阵 Claude Code 行换代到 171–175 gen-2026-10-07（五层依赖链+四级证据分级+lcc 原型族）；OpenViking 行加活跃演进注（@14a7b81 后 ~870 提交含 Gateway 更名）。**本仓判定面**：16+4 映射表形态升级（轴向量+生命周期段+执行点+接线态列）全量重核（57987b28b→b2fbb51f5 仅 1 docstring 提交、判定无一过期）；新增接线三态（存在/接线/在线）与登记簿入账协议。**图资产**：新 1（first-class-object）+重绘 4（architecture v3 三面/failure-map 九簇/lifecycle 六段两环/layer-mechanism-map 轴向量）+微改 3（mcp-threat-model+intent legitimation/industry-landscape+Forrester 双阵营/object-lifecycle+retired 终态）+复用重锚 3；三图退役存档（five-sources/runtime-layering/dual-track-roadmap——视频管线仍引用故不删除）。**入站核销**：33 行文档引用+7 处生产代码注释（上轮重铸漏网的退役旧号）全量对账，§4.4 机械层 STALE 清零；knowledge-map/issue.md/readme/015/191 同步。**质量闸**：三批 Checker 122 行对账+返工 7 行复判（COUNTS 归零）+增量 Checker 4/4；保真核对全绿（INV 0/0/FENCE/HEDGE/CLEAN PROSE/ANCHOR）；盲评 2 判官×3 章成稿全胜；外行四测（闭卷诊断力验证/开卷带锚全对/听知主线复述覆盖）+外行补阙 4 处。配套：两个原型 selftest 只跑不改复跑全绿；lab 全记录在 .temp（不入库）。

### 011 精读笔记版本史清零：正文只留现行态快照（2026-10-09，含 013 涟漪同步）

- **[011 精读笔记](docs/research/cognitive-context/011-horizon-context.md) 编号契约去变更记录化**：删除「旧号→新号换算表」与重排迁移说明段（空置号沿革 / `%% fix:` 换算策略 / pin 版冻结快照旧号策略），契约句收敛为现行态——「编号为连续 §1–§10 + 机制词表 M1–M7、实验键 D1–D10、场景键 A/B/C/E/T 稳定键」；§10 机制映射行去「映射报告已于 2026-10-09 删除」事件注记与 @commit 钉，改为现行态指针。涟漪同步：[013 蓝图](docs/research/cognitive-context/013-context-layer-blueprint.md) 文档族分工句去重排事件与「旧→新映射见 011 编号契约」死指针、「已于 2026-09-21 删除」去日期保事实。版本变更信息此后仅由 Git 承载；gl-notes 冻结快照与 .mmd `%% fix` 溯源注释不在本次清理范围。

### Learn Claude Code 五集笔记层 LLM 单名化：术语统一 + gl-notes 第四次重冻（2026-10-09）

- **同概念多名收敛**（[I-214](docs/.agents/issue.md)）：171–175 六篇 SSOT（含 170 规则句）凡特指大语言模型一律只写 LLM，首现随注全称「LLM（大语言模型）」；三类例外保留原样并登记（课程原话引文、小模型权限分类器、线程/进程模型等非 LLM 复合概念）；脚本化统一 113 行级变更（保护跨度 + 计数断言 + 行数不变），五集 gl-notes（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-explained/research/gl-notes.md`，已随旧系列 2026-11-10 退役移除） 同步第四次重冻（五对冻结段与 SSOT 链接改写后逐字节一致），[readme](docs/research/readme.md) 索引转引同步；口播层按两层口径不动；4 独立盲审 3 条 Finding 全采纳（gloss 空格、175 逐字引文回退、172 断句歧义）。遗留：四个 panorama 图源内「模型」字样随下次 archify deliver 重录处理。

### Learn Claude Code ① 工具与执行 guided-learn 精读轮（2026-10-01；171 主体已由主干换代版承接）

- **本 PR 收窄为工程登记与补充资产**：2026-10-01 以 /guided-learn 首次精读协议完成的 171 重写（站点 2026-09-30 快照 + main `ce8f9f18` + 官方三轨、源稿对账 36 断言全绿、外行四测出闸）在同日主干 #1189 的五部分换代（2026-10-07 钉点、成套 `lcc_tooling_lab.py` + `lcc-<part>--panorama`）面前让位——合并时 171/170/readme/knowledge-map 取主干版。本 PR 保留的增量：① [I-212](docs/.agents/issue.md)（原 208，编号撞车顺延）：archify 3.0.0 figure 导出与采集脚本 4× 断言不兼容 + 3.0.0 HTML 行尾空格致回执指纹漂移——pre-commit 对 `docs/assets/architecture/` 增加空白钩子豁免（与 `source-archive/` 同理，经用户确认）；② 补充资产 [cc_tools_lab.py](docs/research/agent-harness/assets/cc_tools_lab.py)（纯标准库原型，`--selftest` + 5 破坏性实验）与 [loop-mounted-layers 图四件套（.mmd/HTML/dark·light PNG）](docs/assets/mermaid/agent-harness/claude-code-tooling--loop-mounted-layers.mmd)（主干 171 未内嵌，作另一视角补充保留，经用户确认）；③ [I-213](docs/.agents/issue.md)（原 209，ep1 five-layer 视角误用，编号顺延）。

### Learn Claude Code ⑤ 多 Agent 平台 guided-learn 精读轮（2026-10-01；175 主体已由主干换代版承接）

- **本 PR 收窄为工程登记订正**：2026-10-01 以 /guided-learn 六阶段流水线完成的 175 原位重写（站点轨 s12/s15–s20 @ `67a9126c`，Checker 源稿对账 32+4 行、盲评三章全胜、外行四测出闸）在主干 #1189 的五部分换代（2026-10-07 钉点、双轨 + 成套 `lcc_multiagent_lab.py` / `lcc-multiagent--panorama`）面前让位——合并时 175/readme/knowledge-map/`.pre-commit-config.yaml` 取主干版（空白钩子豁免主干为超集）。本 PR 留下的增量：① [multiagent_lab.py](docs/research/agent-harness/assets/multiagent_lab.py)（纯标准库原型，34 断言自检 + B1–B5 六组拆守卫实验 + 交错窗口演示）与 [collab-panorama 图](docs/assets/mermaid/agent-harness/claude-code-multiagent--collab-panorama.mmd)已由 ep5 #1187 先行入主干（字节一致），主干 175 未引用，作补充资产保留，ep5 gl-notes（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-multiagent/research/gl-notes.md`，已随旧系列 2026-11-10 退役移除） 冻结快照（至 `0ecf6527c`）以之为证据；与 PR 版 lab 仅差未被读取的 `Teammate.role`，`--selftest` / `--break B1–B5` / `--demo t5race` 八条命令输出逐字一致，故取主干版；② [mermaid 台账](docs/assets/mermaid/README.md) collab-panorama 行订正：原「旧版（换代前）/四组设施」与 #1187 换入的重绘版实物不符，改按现行内容登记并标「补充图·未内嵌正文」。

### ep2 统一开场换题重制段 PreparedIntro 组件（2026-10-08）

- **贴板换题独立渲染入口**（intro-combo.tsx（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-planning/video/src/intro-combo.tsx`，已随旧系列 2026-11-10 退役移除），不进 Main 正片）：统一开场.mp4（机器本地 `public/intro/intro-source.mp4` 铺底，I-210 登记制口径不入库）播放之上，在原片标题推近窗口（~5.5s 起 6 帧淡入）叠半透明暗底 + backdrop blur + 白色角括线贴板，板内渲染本集标题两行；组级缩放复刻实测原文字线性拟合（720p w(t)=57.88t−204.68，归一到 t=10s 终态 1.0），贴板 900×340 终态盖住原装配 804×303 及早期中心漂移边距；双行标题字号自适应求解 `fitTitleSize`（L2 长行以 textWidth 宽度硬约束、经 `@remotion/layout-utils` 的 `fitText` 真实测量定字号——口径同 Subtitle.tsx；L1 短行封顶 1.6×L2，原装配实测 ≈1.41、放宽至 1.6 防失衡）。产物 `out/intro-prepared.mp4` 与正片同参，供 `scripts/assemble_intro.py` 拼接归档 v6（拼接脚本待建）。**标题登记面级联**（2026-10-08 ep2（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-planning/README.md`，已随旧系列 2026-11-10 退役移除） 换题定稿——用户钉版新题、候选 A–D 作废）：series.json title/topic + statusNote 追加定稿、series.md、knowledge-map、本集 README 与 package.json description、五集 series-layers.json（含 ep1 next）、ep1 下期卡 P6OneLoop 与本集身份卡 P6Arranged——check_series 规则 8 双 FAIL 归零；贴板两行标题改由本集 series-layers.json 数据派生（口径同 series-intro.tsx 标题卡），planning.md §0 同步定稿口径。

### Claude Code Harness Engineering 第 1 集完全重制交付（急诊接诊循环全新叙事包装，2026-10-01..02）

- **第 1 集同 slug 清场重建**（apps/negentropy-influence/episodes/claude-code-explained-video（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-explained/README.md`，已随旧系列 2026-11-10 退役移除））：以 171 号全新精读为事实底座（重钉 main `ce8f9f18`，台账 12 条 audit/verify FAIL 0 + 95 条断言逐章引语台账），**弃工坊剧场世界观**改用「急诊接诊循环」视觉母题（无状态医生/病历本/开单表/三重把关/规程节点；破坏实验一律代码语言陈述、零伤亡映射）。逐字稿 141 句 3326 字（④ 双重校验 141 句全判级 + 必改 14 条全落：删无中生有的「允许清单」层、「三步注册」归两笔、实验 4 封顶口径 50 轮、分类器表述归锚；⑤ 成文 31 处句 id 零增删）；story 档配音 me-bright + 55 块 cues（tts 自动分段 +2；p5-14 拆块已入台本待下次 TTS 生效）（**df=1.24 慢速档**——⑤ 短促句式裸跑 332 字/分致 10.9 分超窗，duration_factor 调回系列语速口径，实测 250 字/分覆写）；archify 14 图（13 新绘 + five-layer 复用，锁定版 2.17.0-dev.1 建 .temp checkout 四门全 pass + 四轮口径返修）67 章逐章回放（cue 62 · 锚定 44% · 5 型 · 密度 4.7/分 · capture_fps 最低 18.0）；七幕场景原生 SVG（P0/P6 主笔 + P1–P5 双代理并行）；机器门全绿 + 全片抽样 8 帧/末秒逐帧目检过。13:17.0 = 797s @1080p30（ffprobe 双源一致）；归档 `~/Documents/video/claude-code-explained/` v1 + _captions（旧《三层装置》v1/v2 原位保留）。I-206 的 ep1 侧随重制关闭（2026-10-08 合并主干后 v1 场景集回座、缺陷态回归树中，复核义务移交 v3 场景轮，详见 I-206 合并追记）。

### 媒体固定资产登记制：默认不入库，登记才入库（2026-10-08）

- **登记表 + 校验器 + 通用忽略段**三件套（[I-210](docs/.agents/issue.md)）：音/视频媒体与动图（mp3/mp4/wav/m4a/aac/flac/ogg/opus/webm/mov/mkv/avi/gif）全仓默认不入 Git；公共固定资产先在 `scripts/media-assets.toml` 登记（path/sha256/bytes/reason），`scripts/check_media_assets.py --sync` 按登记表重放 .gitignore 白名单块（对每个登记路径跑 `git check-ignore` 实测放行，闭合目录级忽略陷阱），`--check` 校验「已入库 ⊆ 登记表、指纹一致、白名单生效、触发覆盖完整」并 pre-commit/CI 双挂。红绿闭环实测四条：默认 add 被挡 / -f 强加被钩子拦 / 篡改已登记文件被指纹拦 / 各集副本目录级忽略仍生效。零散忽略行收敛进通用段；首批登记架构故事片 mp4/gif（存量合规化）与 CC 系列片头音轨种子 mp3（合成产物随仓分发，克隆源样本仍不入库）。

### CC 系列统一片头《一个循环》：上线、导演级升级与独立化铺开（2026-10-06..08）

- **系列片头上线与演进**（v1 样板 11 个 Intro commits）：约 23.5s 统一开场——GD&T 制图装裱开卷、Claude Code 星形徽记（M-002）入场化归于循环环（M-001）、五机制站点词级点火（IndexTTS 静音带实测 T 表对位）与回声扩张环、本集站 mech 授色定格+五颗集号进度点交棒；口播为独立音轨（story 档 seed 4242）不入各集 narration，逐集差异全数据驱动（`IntroOverride`），符合「序号只在视觉层」系列纪律。评审收敛记：禁词表改写重配音（take 18.08s）、六段字幕单行语义切换、幽灵站虚描圈单层化、基准标注随主角入场退役（[I-208](docs/.agents/issue.md)）。
- **片头独立化 + 五集铺开**（[I-209](docs/.agents/issue.md)）：组件种子迁 series-assets/claude-code-explained/intro/（`apps/negentropy-influence/series-assets/claude-code-explained/intro/README.md`，已随旧系列 2026-11-10 退役移除）（README 契约层不复制台本正文防第二事实源）；**六路径逐字节孪生门**（种子+五集副本入 `check_twin_files.py` TWIN_GROUPS，pre-commit+CI 双挂）把 seeded 复制纪律从人工升格为机器执法；五集挂载块同字节（Main.tsx 整文件移植、归一化指纹统一 `78664c3010fd`，vibe-video.toml 五条同指纹 drift 登记）；时长预算窗改 `[13.0, 15.5]` 含片头口径。E2–E5 的 0-A 已同步让位改造（退役 HarnessStackP0 五层栈落板、常驻条 Badge 直入，消除与片头的双开场重复；沿 E1 先例，storyboard/narration/planning 三处备注随改）；五集成片待补跑 TTS 后统一重渲，en 交付存在 skill 预检机械阻断——详见 I-209 待办。
### Learn Claude Code 五部分 guided-learn 全新精读 + 五集剧本换代（2026-10-07，剧本待审）

- **五集剧本换代 v3（待审）**：ep1 工具与执行（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-explained/README.md`，已随旧系列 2026-11-10 退役移除）（159 句 3692 字·7 幕 27 镜）、ep2 规划与协调（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-planning/README.md`，已随旧系列 2026-11-10 退役移除）（147 句 3561 字·28 镜）、ep3 记忆管理（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-memory/README.md`，已随旧系列 2026-11-10 退役移除）（160 句 3642 字·32 镜）、ep4 并发（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-concurrency/README.md`，已随旧系列 2026-11-10 退役移除）（178 句 3594 字·36 镜）、ep5 多 Agent 平台（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-multiagent/README.md`，已随旧系列 2026-11-10 退役移除）（143 句 3586 字·37 镜·终集收束）——每集以对应新精读为 C 型信源（research/gl-notes.md 冻结快照 + 附录 A 类比登记表 + 附录 C 穿透明细），planning/narration/storyboard 全新重写（旧版总类比叙事全面退场、工程直陈；storyboard archify 只写图意与预定 slug 不挂 cue），build/pre-tts/内容门三绿、source_ledger 全 FAIL 0；旧 source-notes/cues/旧 archive 清理、字节快照按新钉重建；series.json 五集转 script-review；跨代红门（覆盖门/--check-scenes）登记 I-211，恢复条件=场景轮。
- **图面隐喻清零（评审追加重绘）**：[claude-code-harness--five-layer-dependency 五层依赖图](docs/assets/architecture/agent-harness/claude-code-harness--five-layer-dependency.html) 与 [lcc-planning--panorama 规划全景图](docs/assets/architecture/agent-harness/lcc-planning--panorama.html) 以 archify 管线整体重绘为工程直陈版（architecture 类型，四门全绿 + 双主题 PNG 重采集；机制名直陈、汇合层口径），mmd 文本源与 170 §1 内嵌同步；旧代 8 张 v1 录制源图（plan/memory/timing-panorama、mailbox-consume 等）按 I-211 场景轮整图集重建时替换。
- **研究侧换代**：171–175 五篇由 guided-learn 全新首读重写为《精读与通俗拆解》（防污染模式：禁读旧版精读/旧原型/各集旧取证；检验代理全新派发、输入隔离、四测出闸）。信源双钉刷新：main `0dcafa2a` → `ce8f9f18`（增量 2 提交无机制变更）、站点 `67a9126c` 复核 20/20 章标题对账一致。每篇配纯标准库原型 [lcc_<part>_lab.py](docs/research/agent-harness/assets/)（selftest + 五路破坏性实验实测退化）与 `lcc-<part>--panorama` 全景图四件套（.mmd/HTML/dark·light PNG）。[170 总纲](docs/research/agent-harness/170-claude-code-harness-overview.md) 轻改：保索引职能（依赖链/证据分级/SSOT 边界/撞号防御指路/本仓对位），删旧版总类比剧场叙事，§9 换代说明；旧共用原型 cc_harness_lab.py 移除。
### Claude Code Harness Engineering 系列第 4 集并发完全重制交付（2026-10-03）

- **ep4《并发与调度》完全重制交付**（新题全称见 series.json SSOT）（C 型信源=176 独立重学冻结，骨架 A 拆机实验室，14:26.8 @1080p30，edge 草声版）：11 张新绘 archify 图（五型齐）+ 176 两图复用直通，47 章 47 cue 全屏独占（评审修复四：P6 同章倒带合并单实例 48→47），覆盖门 31.5%/3.25 每分；43 条数字穿透 + 双重校验 79 项闭合；ep3 下期卡同步新题并连坐重渲。

### 175 多 Agent 平台新一代精读重制（2026-10-01）

- 用新版 guided-learn 六阶段自治流水线对 learn-claude-code「多 Agent 平台」七章（站点轨 s12/s15–s20 @ `67a9126c`）完全重做并[原位重写 ⑤](docs/research/agent-harness/175-claude-code-multi-agent-platform.md)：以「七样共享物件挂回同一条循环」为纲（任务板/信箱/编号握手/空闲自取/工作树/MCP 插座/收官集成），含章际诚实边界（s16 无执行门控→s20 真门、钉点版自动认领不切工具目录）与官方文档三处对照（agent teams 实验性默认关、四任务工具取代旧待办、mcp__ 命名同规则）；Checker 源稿对账 32+4 行全绿、盲评双判官三章全胜、外行四测四项通过（听知记 1 项已知局限，验收由 LLM 代理完成）
- 随稿入库：[multiagent_lab.py](docs/research/agent-harness/assets/multiagent_lab.py) 纯标准库确定性原型（34 断言自检 + B1–B5 六组拆守卫实验 + 交错窗口演示，日志逐字可复刻）；全景图 archify 3.0 重绘三件套（[.mmd](docs/assets/mermaid/agent-harness/claude-code-multiagent--collab-panorama.mmd)/HTML/双主题 PNG）；[研究文献索引](docs/research/readme.md)与[知识索引](docs/.agents/knowledge-map.md)登记同步

### Learn Claude Code 并发与调度独立重学精读（176，2026-10-01）

- **Learn Claude Code「并发」两节独立重学精读入仓（docs/research/agent-harness/ 176）**：以最新版 /guided-learn（`cc1aa47`）对站点轨 s13 Background Tasks × s14 Cron Scheduler 做**零继承**的全新精读（不读不引 170–175 与系列 source-notes；源文件钉 `67a9126c`，与 fix/s18 分支四文件字节一致实测，main 平行轨 `ce8f9f18` 对照注记）——[176 精读笔记](docs/research/agent-harness/176-claude-code-concurrency-relearn.md)：占位回执守住「一次调用配一个结果」的协议名额、通知由主循环每轮收集后以新消息身份回注；cron 四层解耦（判时/队列/非阻塞交付/执行）与三道保险；durable 的进程内前提与官方三档替代；官方文档逐项对账（印证清单 + **抖动上限硬分歧**：课程 10%/15 分钟 vs 官方 30 分钟或区间之半 + 超时自动转后台三路径的 120 秒血缘）；教学版三处边界实测（后台路径复用 120 秒超时→开篇「十分钟例子」实际跑不完、通知摘要截 200 字、通知未转义）。配套原型 [cc_async_scheduling_lab.py](docs/research/agent-harness/assets/cc_async_scheduling_lab.py)（纯标准库确定性仿真，`--selftest` + e1–e5 五次破坏性实验）与两张 archify 图（`claude-code-bg-tasks--placeholder-notification-loop` / `claude-code-cron--four-layer-decoupling`，入 mermaid 管线）。质量闸：源稿对账两轮全新 Checker（29 行，4 行返工改正后 COUNTS 全 0、REFS 9/9）；成文盲评双判官一致判成稿胜；外行四测（LLM 代理）暴露并修复一处**类比失配**（「日历打卡」暗示记号累积，而代码每任务只留最近一次——原型实跑证伪后转直讲）。
### Snowflake Horizon Context 精读换代更新（2026-09-30）

- **[011 精读笔记](docs/research/cognitive-context/011-horizon-context.md) guided-learn 换代重写（§7 四桶继承，61 处编辑·53+/39-，零标题变更零重编号零图变更）**：Phase 0 十读源代理 55 快照（webReader 缓存陈旧处一律 curl 实况交叉）+ 125 条旧稿声明逐条裁定——**保留** 22 帧框架 / **更新** 21 项 / **删除** 4 处失真（Rita Sallam 引语实出自其本人 LinkedIn 换 Simon AI CTO 新闻稿在场引语、OSI "13 committers/7 PPMC" 查无实据改 clutch 实况 4 人、docs 伞名「全站零命中」被 S17 证伪改「已开始实例化」、「agentic catalog」改 universal AI catalog 实况引语）/ **新增** 9 项（物化 59x–91x 自报基准+Semantic SQL only 限定、agent 入血缘一等节点、MCP 仅 tool capabilities、Ataccama trust signals、OSS 范围纪律、时间线 09-17 后 7+ 里程碑等）。四项旧引用悬空补证：VQR >20 阈值（analyst-optimization 页）、Cube 回退底表（cube.dev .md 导出）、Glean $200M（官方二稿）、物化 Aug-12 工程博客。源稿对账 89 行 3+1 全新 Checker 两轮（26 行返工复判+三处终修），COUNTS 八项全零、URL UNREG 0、REFS 33=在用 33；仓内 lab 双 selftest 真跑逐字一致零漂移（lab 零修改）；盲评 2 判官 3 章无返修；外行四测读懂/看会/学通全过、听知跨段过+复述按 1 轮上限记已知局限；8 处外行补阙增量 Checker 8/8 保留。信源面新增 [31]–[33] 参考三条（物化工程博客/Ossie 官网+Ataccama/Release Notes 2025–2026）并扩充 [4][7][11][12][20][24][28][30] 八条既有条目锚。状态时点 2026-09-17 → 2026-09-30（§15 逐项重验，Semantic Studio 记 docs/产品页口径两说）。

### Agent 基础设施系列 E1 换代重制：《刻意做小：Agent Skills 开放标准》（230 精读成片）

- **E1 原位重制交付**（v2《知识的集装箱》13:03 与 v1《经验淬炼成手册》15:25 成片保留归档 `~/Documents/video/agent-infra/`，源码经 git 历史可溯）：基于 [230 三代重读精读](docs/research/agent-infra/230-agent-skills-standard.md)（C 型信源）的完全重新拆解——机制主线 × X1–X5 破坏实验反例穿插 × 230 白话体系（餐厅菜单/门牌招牌/交警年检），旧版港口剧场整体退役、两版框架零共享；新三色板（账本金 `#F2B33D`/门牌靛 `#6D8BFF`/年检紫 `#A88BE8`，WCAG 10.17:1）
- **成片数字**：13:07.7（787.7s @30fps=23,631 帧）· 124 句 3678 字（估算口径 285 字/分 ≈12.9 分落窗；成片时钟等效 ≈280 字/分——story 裸语速实测 349 → `--duration-factor 1.15` 全片统一）· 七幕 34 镜 · archify 2 图 16 章直通 20 cue（锚定 16.1%/图型 2）· story 档 49 块 + 24 句表演标点
- **v1 评审修复重渲（13 条全修）**：P2 压缩双卡 `position:relative` 定位锚（右卡红块不再叠左卡）；4-E 注入章前移 p4-11 引句、p4-12..14 三句让给装置（location「不转义·留白」揭示从零可见帧恢复）；4-A 撤 lc-load 同句双呈现（宽容解析装置归位，章保留在 P5-5C 回放）；4-D 门脸卡包 yield + recap z 序归位（原卡片叠画图上）；P5-5C 跨实例 `lead={false}`；3-C 阶梯包 yield；P1 菜单卡（M-001）提升幕级跨 1-D 常驻；spring→opacity 四处改时长缓动（effects 不变量）；theme 登记 `screen` token 收敛三处 `#0B0E13`/八处 `#0E1116` 字面量；注入器 `parents[5]` 修复复现链（重跑字节一致）；storyboard 补 lc-strict/lc-execute 标注；交付数字四处对账修正（23,631 帧/20 cue/16.1%/3678 字）；lab4 tier1 路径依赖口径入档（数字冻结于生成时 checkout）
- **v2 评审修复重渲（10 条全修）**：LedgerBar h96→54 让出字幕带（v1 抽帧实证 P2 全幕每句字幕下半截被 91% 不透明账本条盖住近 3 分钟——z40 恒压 z-auto 字幕、行亮度在 y982 硬截断；P1 探出动画同步改整条滑入）；4-E 菜单卡入场随注入章迁出 p4-11 全屏窗（p4-12 起，v1 入场弹簧在窗内播放且卡身 45px 叠进画框右缘）；spring→opacity 终清三处（SkillMenuCard `0.22+0.78*enter` 预亮鬼影/4-B 牌照 plateS/5-A 定位卡——effects 不变量收口）；交付元数据七处回填（series.md 19→20 cue · lab4 464→469 行×9 处+机制→行号速查 12 项 +3/+5 刷新 · 对账项 35→37×2 · storyboard 补 6-B dt-gate 标注+15→16 处+装置路径改 e1-motifs · number-reconciliation 幂等补同路径前提+失效警示入路径依赖 · planning 分幕表定稿回填 124 句 3678 字@285）；时长/帧数/cue/锚定率不变（13:07.7 · 23,631 帧 · 20 cue · 16.1%），P2 字幕带（y985–1004 死区复活）/P4 窗内零卡/P1 入场前零鬼影三处定点抽帧复验；归档 v2 + `_captions/`
- **v3 评审修复（3 条，纯元数据无需重渲）**：storyboard 0-B 三枚「无」灰标签自首版起未实现（dt-eco 全屏独占期场景侧无法承载）→ 回写「三无句仅口播承载」、0-A 文件夹子标签回写为实现态「SKILL.md」+ P0FortySix 镜内注释同步更正；to-video.toml package.json drift 指纹按 verify_skeleton structured 口径重登（6f4f4de6d61d，原登记值不命中任何口径）；capture-arch-diagram.mjs 头注「设计要点 3」与已放宽断言语义同步
- **v4 评审修复重渲（4 条全修，归档 v3）**：X4 账本合计单调化——t3 清零原走 `DUR.f4`（7 帧）与 t2b 全句计数（p2-18 ≈196 帧）两速错开，抽帧实证 v2 句首 0.23s 合计 613→518 直落、约 1.4s 才回正且「+13%」徽章在 518 时早亮（与口播「从六百一十三涨到六百九十四」及 storyboard「预载瞬间合计跳 694」相悖）；改 `useProgress(redDur)` 与 useCount 同 standard 曲线对冲（sum=613+81·e(p) 恒单调），帧 8628 定点双证 v2 518 → v3 619；gl-notes L19 冻结声明补注（0bba74b92 行数元数据同步 464→469，内容口径未变）；verification C 段终稿口径 254→285 等效同步（13:07.7）；README/series.json/CHANGELOG 评审轮记录四轮化（两轮 13+10 → 四轮 13+10+3+4）；时长/帧数/cue/锚定率不变（13:07.7 · 23,631 帧 · 20 cue · 16.1%），归档 v3 + `_captions/`
- **v5 评审修复重渲（7 条全修，归档 v4）**：0-B 取数角标 y150→898 迁至框下（v4 前帧 560 像素实证尾段 73px/23% 压画框左缘 x=311、持续全屏窗 ~16s；迁后顶带仅剩框线 x∈[311,313]、角标完整落于 y898–920 框下带，与 P4 4-D 同款先例对齐）；0-C 两行 dim 文字关键词化（「这类工序知识，模型记不住」→「模型记不住」（81px/5 字）、「一次开工能看到的全部内容——塞进去的每格都有代价」→「每格都有代价」——解除与 p0-06/p0-07 口播逐字双文，回守 storyboard「画面只放关键词锚点 ≤6 字」契约）；「285 字/分等效=13:07.7」等式链修正（349÷1.15=303.5≠285、3678÷285=774s≠787.7s——改为「估算口径 285 字/分 ≈12.9 分；成片时钟等效 ≈280 字/分」四处同步 CHANGELOG/verification/planning/series.json）；series.md 状态标签 v2→v4 补账；SkillMenuCard `checkAt` 死参删除；P4 FadeWrap 头注释 as-built 同步；to-video drift reason 计数修正（29 个 @remotion/* → 30 个 + remotion 本体共 31 行）；时长/帧数/cue/锚定率不变（13:07.7=787.71s 与 v3 逐位一致 · 23,631 帧 · 20 cue · 16.1%），P0 逐句+尾幕 5 句 qa --check FAIL 0 WARN 0、帧 560/1000/1250 与成品 p0-03/06/07 帧四点像素复验、字幕重生成与 v3 逐字节一致（双 md5 同源），归档 v4 + `_captions/`
- **v6 评审修复重渲（17 条全修，归档 v5）**：3-C 跑分点亮迁出全屏窗——lc-activate 窗缩至 p3-13 前缀（dur-56 帧，v1 轮 4-E injWin 同款先例），第 2 级点亮与 StepScore 微动画从 v5 的零可见帧恢复（帧 12500 复验三连圆点/过半算数/读入页上演——storyboard 3-C「每卡三连圆点、过半变绿」兑现）；0-E 金句卡关键词化——「常驻的只留一行/用到的，才付钱」整句拆两 JSX 节点逐字复述（单段覆盖率 39–61% 逃 RSI-007 复述门）改为「Agent Skills · 账反过来了」+「常驻一行/用到才付钱」（回守 ≤6 字锚点契约与 storyboard 授权版，帧 2050 复验），门牌动效补 @breathe（与 1-D HookPull 同款 90/0.45 口径，统一门牌语言）；p0-09 路线二标签「手册全塞进开场白」8 字→「全塞进开场白」6 字；死参三对清理（SkillMenuCard collapsed/collapseAt——P6 收束按 as-built 回写为由 6-D 目录树同机位回扣承载并修 P1 注释信源、LedgerBar visible、Plaque lit）；storyboard 八处 as-built 回写（0-B 角标（自报）/0-E 金句卡形态与门牌动效/1-D 问句金句体/2-C 原地弹出/2-D 开工视野/5-B ×3→×2/6-B 金句四字/6-C 卡名 title+chip 拆分）；planning cue 估计值 13–14→20 两处+定稿回填行补「archify 20 cue/16 章锚定 16.1%」+ M-001 弧线终点回写；narration 头注预算 ~3400→~3,430 对齐 planning 并加终稿口径注解；gl-notes 冻结声明追改归集修正（464→469 行实为 123f8a20b +5 行 docstring，0bba74b92 仅同步引用）+ 尾注 archify-html/ 目录名改 video/public/archify/html/；时长/帧数/cue/锚定率不变（787.7107s 与 v4 逐位一致 · 23,631 帧 · 20 cue · 16.1%），check/tsc/check-scenes FAIL 0（WARN 1/12 均为基线项）、P0/P3 qa --check FAIL 0 WARN 0、六点像素复验（p0-09 标签/p0-11 卡/p0-12 门牌对角/p3-13 窗内全屏+尾窗点亮/p3-14 防背题 60:40 分栏）、字幕重生成双 md5 与 v4 逐字节一致，归档 v5 + `_captions/`
- **v7 评审修复重渲（10 条全修，归档 v6）**：4-D 门脸卡 c1/c2 入场零可见帧——原锚 0.18/0.6×d08 全落 p4-08 全屏窗内（整句让位 opacity 0、窗尾淡回时两卡已定格），窗缩至 p4-08 前缀（dur-56 帧，3-C 同款先例；dt-ext-c 源 3.21s+lead 0.44s 在缩后窗 126 帧内完整放完、fit 自动 hold→stretch 0.76 无感区间），c1 重锚窗尾、c2 错峰 +0.16×d08——三卡 `@stagger` 复活（帧 16160/16190 双证：Codex 卡随口播「Codex原生只用它」登场、VS Code 卡半透明入场中；v5 同帧 16160 仍全屏工程图为对照）；2-C「+62」徽章归属修正——原 p2-11 单份正文翻开 55% 处弹出与口播 p2-13「五份正文共加约六十二」相悖、且与相邻 +97（单次口径）量纲混排，迁至 p2-13 0.22×dur 并改标「五份共 +62」（帧 7150 旧位零数字徽章/7515 新徽章随句弹出双证）；0-E 金句卡补 `@pushIn`（usePushIn scale 0.05 复合 settle 上浮，与 P2 quotePush/hookPush、P4、P6 四处金句卡同款——storyboard 0-E 动效契约兑现，帧 1975 v5/v6 数值差 x∈[464,695] 圈定卡文字区=缩放指纹）；P6-D 目录树复现对齐 P0 编排（useStagger DUR.f4→f5 + grid 行距 24→26px，「同机位同编排」声明兑现，帧 23055 v5/v6 树区数值差实证首格落位时序）；EvalLadder durs 裁两元素（durs[0]/durs[1] 纯死数据，消费下标同步）；5-C 技能卡残影注释 as-built 改口（「淡成残影红叉钉住——『整体消失』由装载面 6→5 承载」）；storyboard 1-D 行回写「整条滑入」（v2 轮改动画后六轮回写漏网）+ 2-C 行徽章口径同步；planning 钩子「正面竞对全在名单上」→「正面竞争的对手，也在名单上」（verification R-1 包含式口径同步）；CHANGELOG v5/v6 轮序归位（v1..v6 正序）；注入器缺节点自检 `sys.exit` 强失败（原只打印退出码 0——下游录制器只校验章 id 不校验节点 id；复跑幂等 [OK]×2 双证）；时长/帧数/cue/锚定率不变（787.7107s 与 v5 逐位一致 · 23,631 帧 · 20 cue · 16.1%），tsc/check/check-scenes/check_series FAIL 0（check_series WARN 5 均为他集基线项）、P0/P2/P4/P6 qa --check FAIL 0 WARN 0 + 尾幕 `--last-n 6` 绿、字幕重生成双 md5 与 v5 逐字节一致，归档 v6 + `_captions/`
- **v8 评审修复重渲（自主评审轮 2 条全修 + 1 条挂起待拍板，归档 v7）**：gl-notes「仓内日志」一级证据实物脱空——六份 lab4 运行日志被基线 `*.log` blanket ignore 排除出仓，台账 L179/L263 所建仓内相对链接克隆即死链、X1–X5 结果仓内无原始件，`.gitignore` 加 `research/*.log` 白名单后六份日志入仓（12KB 幂等复跑产物——修实物优于降级声明）；3-A 判定注「判定：模型 · 无关键词匹配」删掉口播 p3-04「多数实现」限定词（画面断言强于口播证据，gl-notes 风险边界另有「替身不得说成模型实测」约束）→ 恢复「判定：模型 · 多数实现无关键词匹配」（362s 句中帧抽验，放大裁剪定谳单行无折行无重叠）；0-D 账单大数字 `20→2160` 为渲染表达式自造（`Math.round(20+billP*2140)` 台账零登记无「约」无取数角标）——量级修法三选一（补登记/降级 2k+/重锚约6万）当轮挂起待拍板，已于 v14 按「重锚约6万」落地（见 v14 条）；时长/帧数/cue/锚定率不变（787.7107s 与 v6 归档 mdls 逐位一致 · 23,631 帧 · 20 cue · 16.1%），tsc/check--check-scenes/check_series FAIL 0（WARN 均基线项）、P3 qa --check FAIL 0 WARN 0（p3-01..17 九帧）、字幕双 md5 与 v4 快照逐字节一致（narration 未动零重生成）、归档 v7 + `_captions/`（md5 源=归档 09636dd2 复核）
- **v9 评审修复重渲（自主评审轮 8 条全修 + 2 条驳回，归档 v8）**：全片语速关键参数 `--duration-factor 1.15` 仅存散文注释——pipeline.toml 自称「可执行参数唯一来源」（I-161）但 [tts] 无此键、skill schema 无此字段、pipeline tts 不透传、story 预设内建 df=1.0（.engine 摘要无 df 分量），README 复现链照跑必得 df=1.0 母带（时长出窗全链数字不可复现）→ [tts] 注释与 README ③ 显式直呼集侧薄包装 `tts.py --duration-factor 1.15`（包装为冻结模板不可单改，参数以可执行命令形态入档）；4-E SkillMenuCard 伪造行色彩直控剧透——`forged ? danger : conceptDeep` 无时间门控，forgedRow 挂载起 evil-craft 行 id 常红（55% 透明度暗红），「同拍染红」注释契约从未兑现 → 门控 `forgedP > 0.4` 与「伪」角标（L143）同拍（565s 完好态双位红→蓝像素 diff 51.9%+40% 双簇圈定行 id 区、576.8/577.6s 染红窗红复活 178px 新旧同值、578.4s 收场双零——揭示拍上演零回归）；0-E 门牌 sub「答案的前一半，钉在门牌上」11 字近逐字复述口播 p0-12（拆段降覆盖率 50% 逃 RSI-007 门，v6 金句卡同机制新位复发）→ 关键词化「答案·前一半」（77.5s 帧逐字验证）；storyboard 3-A 行补载 p3-04 请求卡+判定注+p3-05 衬线句、4-A 行补载 p4-02..02a 双域装置（DomainScan 项目压用户+deny 章+「街道为域」灰签）——分镜 SSOT 装置级缺口回填；1-C 行 X1 消融行名双口径登记（画面 MENU_ROWS label「周报合并」vs 口播/台账「合并周报」，B 方案双登记零渲染闭合对账链）；台账时长 787.712s 讹值 4 处（v6/v7 轮段 CHANGELOG×2+series.json×2）批量回改 787.7107s（mdls 实测口径，与 v8 轮段自洽）；knowledge-map 换代涟漪——230 条目补「据此原位重制成片」回指、210 条目旧回指补退役与换代注；P0 目录树硬编码六夹具名改食 MENU_ROWS 唯一事实源 + 0-D 手写 `Math.sin(frame*1.7)` 摆动收编 frozen 层 `useShake({at:guessAt,amp:3,freq:1/1.7})`（锚点局部值=0 数学恒等——树区/摆动区新旧 A/B 逐位零差 0.0000% 实证等价）；驳回 2 条：playback 抑制标记（本集两图 classic 无 trace，motionGovernor 不 capable，标记仅抑制空集）、cues.toml 头注分块契约失配（基线遗留且本分支已从 17 块违限改善至 6 块）；时长/帧数/cue/锚定率不变（787.7107s · 23,631 帧 · 20 cue · 16.1%），tsc/check--check-scenes/check_series FAIL 0、P0/P1/P4 qa --check FAIL 0 WARN 0、字幕双 md5 恒等（narration 未动），归档 v8 + `_captions/`（md5 源=归档 6e6f9773 复核）
- **v10 评审修复重渲（自主评审轮 6 条全修 + 1 条真驳；期间用户在 worktree 提交 210 精读重写 f7af5ee88 致评审快照漂移，verdict 由主循环代行核验，归档 v9）**：v9 复现链 TTS 命令回归（v9 自引）——`tts.py --duration-factor 1.15` 裸命令背离 tts.py 契约：tts.py 不读 pipeline.toml（「engine/ref/style 取本节」注释失实）、engine 缺省落 edge、--duration-factor 被判克隆专属硬失败（实测 exit 2）、且缺 `--with mutagen`（RSI-022 冷启首块即 ModuleNotFoundError）→ [tts] 注释与 README ③ 重写 canonical 命令（`--with mutagen $P/scripts/tts.py --engine indextts --ref $W/voices/me-bright.wav --expect-ref-sha1 54b699cce97f --style story --duration-factor 1.15`）；0-A 目录树容器固定高 560 旧竖排遗留——树干线悬空约 400px、定格两件套卡孤悬右下远离六格（12s 帧视觉确认；P6 6-D 同机位早已自适应）→ 去 `height: 560` 对齐 P6 形态（卡贴回六格、树体居中）；2-F「不撤桌」章手搓透明底与 shift-swap 行名叠成乱字（327s 帧视觉确认；P3「独扛路由」章带 `theme.bg` 底板为同集先例）→ 加底板对齐章语言（章字恢复可读）；README ① 仍标「B 型信源」（PR #1169 前代集字节遗留，与本集 C 型 13 处口径互斥）→ 改「C 型信源＝gl-notes 精读产物」；[archify] 五条覆盖门硬值零依据注释（scaffold 保守地板：实测 20 cue/1.53 每分/16.1% 较门值高 38-41%，兄弟集惯例实测回填本集未做）→ 补实测对照注释如实登记未回填；pnpm-workspace minimumReleaseAgeExclude 块插入割裂 js-yaml 安全地板注释（注释错挂 exclude、新列表零说明）→ 注释各归其位；真驳 1 条：冻结条款放宽未回写（introduced 视角证实放宽已三处登记于对账表行3/verification:145，前提不成立）；0-A 修复后定格卡贴六格但遮 evil-craft 格局部（新构图权衡，留 v11 轮裁决）；时长/帧数/cue/锚定率不变（787.7107s · 23,631 帧 · 20 cue · 16.1%），tsc/check--check-scenes/check_series FAIL 0（WARN 均基线）、P0/P2 qa --check FAIL 0 WARN 0、字幕 srt md5 恒等（narration 未动），归档 v9 + `_captions/`（md5 源=归档 7ec03a62 复核）
- **v11 评审修复（自主评审轮 5 条全修，纯文档零重渲归档 v9 不变）**：v10 canonical 命令二次不完整（v10 自引）——缺 `--final-voice`（RSI-040 声音克隆具名授权 store_true 旗标，缺它非 --plan 实跑硬失败 exit 2）且 README ③ v10 声称重写实际零触及（台账与实物分叉）→ pipeline.toml 命令补 `--final-voice` + README ③ 整段重写（③ 头行「参数全部取自 pipeline.toml」旧口径与 tts.py 不读本文件互斥一并清除）；干跑实证 exit 0（缓存摘要语速 1.15 与成片一致、62 块全命中零重合成）；P2 chrome 层注释「窗边界取 DUR.f3 交叉淡化同 ArchifyYield 口径」与实现 `cover>0.4` 阈值布尔硬跳自违例（ArchifyYield.tsx 契约为连续 1−cover 淡化）→ 注释如实登记阈值差异与「十轮 QA 无闪烁证据」（v3/v5/v7/v10 改口判例，零渲染）；verification W-1 旁证「单份正文约 7–11 token」与夹具实测 7–27 不符（五份 7/7/10/11/27 合计 62 与日志逐位合）→ 改实测口径；官方指南篇数三口径互斥（四篇/七篇/6 篇——冻结仓 69ef37e9 实测恰 6 篇 skill-creation 5+client 1）→ 230 §2/§12 与 gl-notes 两处四处统一「六篇」；storyboard 5-A 章表序 dt-strict+dt-lenient 与播放序（lenient 交警放行在前）相反（兄弟行 5-B 按播放序佐证；本条系评审 headSha 传参 41 字符笔误致 reality 误判快照漂移，主循环代行核验收编）→ 对调对齐；真驳 2 条：BudgetGate「截短线=标尺落点」96px 失配系核验员坐标系混读（实为左偏 12px 基本对齐）、cards.tsx 孤儿死文件系 skeleton.toml 冻结档组件（12 集活引用，git rm 建议被核验员拦截）；tsc/check--check-scenes/check_series FAIL 0，归档 v9 不变（母带无变化）
- **v12 评审修复（自主评审轮 2 条全修，纯文档零重渲归档 v9 不变；发现量收敛信号：13 raw → 合并 2 组全 minor·① 全票）**：number-reconciliation X2 行把日志侧数字「常驻 613→533」误挂「230 口径与出处」列（230 全部 5 个历史版本 grep 533 零命中，实出 lab4-break-X2.log；兄弟行 X1/X3 同类日志数均置复算列并标「230 未引用」，X2 行破例冒充 230 口径且 L82 弹药清单独缺此数）→ 移至证据列按兄弟行同形标注「230 §10 未引用」+补日志文件出处；CHANGELOG v6 轮「storyboard 七处 as-built 回写」与括号列举 8 项同句自斥（git 定谳 1a4d81192 实际恰 8 行回写）+ series.json statusNote 同句连坐 → 两处同轮同步改「八处」；tsc/check--check-scenes/check_series FAIL 0，归档 v9 不变
- **v13 评审修复（自主评审终轮 3 条全修，纯登记/文档零重渲归档 v9 不变）**：lifecycle 图 diagram type 四源冲突归一——sidecar 与 manifest.ts 孤票登记「lifecycle」，mermaid SSOT frontmatter/mermaid README/HTML 泳道语义（frame-kind=lane）三票「workflow」，且覆盖门 min_diagram_types=2 恰由孤例假登记单独撑起（临时工程改真即 FAIL 1<2 的结构性失真）→ sidecar+manifest 四源归一 workflow（`.type` 经 grep 定谳零渲染消费纯登记）+ 门值 2→1 并注释分组改写（① cue 派生三门较实测低 38–41%；② 图数/图型两门零余量贴实测——同时修正 v10 注释「五值较实测低 38–41%」范围过宽失实：38–41% 实仅三 cue 派生门，图数/图型两门 0% 余量）；230 参考文献 [1] 文首引注与文末 IEEE 列表双题名（同编号双题名违 IEEE 单一事实源，建档提交 6a3604066 起即失配）→ 以文末 IEEE 列表为锚首尾统一；真驳 2 条：ArchifyClip「冻结件单改独号」（reality 高信驳回——该文件不在 skeleton.toml 任何受门档位、模板无此文件、verify_skeleton 实跑 12 漂移零提及、改动前已三指纹分裂且 SCREEN_INK≡'#0B0E13' 等值零渲染；worth 视角的记忆台账口径与机制实况冲突，按 tally 存疑从无留档）、证据分级双 SSOT（三视角全 refute 系指错文件——number-reconciliation 全历史零含【一】【二】标签，gl-notes:5 自带「沿 B 型三级」承接注记）；tsc/check--check-scenes（覆盖门新口径 FAIL 0「图型 1 种」）/check_series FAIL 0，归档 v9 不变
- **v14 评审遗留项落地（用户拍板选项 C，重渲归档 v10）**：0-D 账单大数字 `20→2160` 渲染表达式自造零登记（v8 轮挂起项）→ 重锚 230 §4 既有「推断示意算式」——20 份正文 × 约 3000 token ≈ **约 6 万**（画面 `20→60,000` 常量 `BILL_FROM/BILL_TO` 注释指回 230 §4）；单位改「token（示意）」；0-D 镜加示意角标「示意估算 · 20 份正文 × 约 3000 token（非实测）」（同 0-B 取数角标位 y898）；对账表「口播可用性」新增「推断示意算式」类行（只进画面须带示意口径、口播不引用、与实测账本 454/613/694 分属两体系不得并排）；storyboard 0-D 行回写实现态；口播零改动零 TTS（p0-10 仍是「账单还按装了多少知识涨，不是按用了多少涨」，算术版本恰是它的数字化）；爬升终值帧 65.3s 实测 58,169（句末前 0.5s，位数 5 位未越画框，最右亮像素 x=1498<1920）、示意角标底缘距字幕白字顶缘 46px 不压字幕带；时长/帧数/cue/锚定率不变（787.7107s · 23,631 帧 · 20 cue · 16.1%），tsc/check--check-scenes/check_series FAIL 0、P0 qa --check FAIL 0 WARN 0、字幕 srt md5 恒等，归档 v10 + `_captions/`（md5 源=归档 d5441d32 复核）
- **取证链**：gl-notes 冻结快照（230 @ `d7c651f9f`）+ sources.toml 10 条（repo 轨 raw @`69ef37e9` 硬校验 FAIL 0，与 E3 集同钉指纹交叉一致）+ number-reconciliation 37 项全复算零漂移 + lab4 六日志复跑（X4 613→694/+13% 逐位一致）；口播数字全汉字带「约」（chars/4 近似口径）
- **双校验+成文**：④ 真实性 116 句全锚（RISKY 0 REWRITE 0，含 p2-11 五任务算术错挂重构）+ 易懂性 6→通过线（上下文/token 同位白话焊接、门牌失配边界补掐断、三方口径纠偏）；⑤ 独立评审 8/10（REWRITE 2 全修 + SUGGEST 吸收 8）
- **机器门全绿**：check_series/build/check--check-scenes/tsc/motion/qa--check（七幕逐扫+尾幕+beat-heads）/--check-theme 全 FAIL 0 WARN 0 + 目检四帧（开场目录树/X1 消融/三级记账/X4 账本红侧）
- **工程突破**：archify 3.0 与录制器断层修复——自制 80 行 guidedViews 兼容层（组合 3.0 原生 focus.set/view.reveal/view.centerAt + 播放期脉动保帧率 15→62fps），docs 原件 SSOT 零拷贝注入；TTS MPS 泄漏三阶段对抗终以 `--mps-mem-limit-gib 0` 根治

### Agent Skills 开放标准三代完全重读（230 精读与通俗拆解）

- **新版 guided-learn 完全重读交付**：应用户要求以换代后的 guided-learn 技能对 [agentskills.io](https://agentskills.io) 全站 9 页 + [agentskills/agentskills](https://github.com/agentskills/agentskills) 仓（钉 `69ef37e9`，2026-08-09 冻结，站点实况 curl 交叉一致）做完全重读，生产全程防污染禁读旧两代精读（090/091/210/211/220/221）。[230-agent-skills-standard.md](docs/research/agent-infra/230-agent-skills-standard.md)（sidebar_position 12）：
  - **五规律×三争议**：成本按使用付费 / 一根字符串的路由 / 身份借文件系统 / 被解释的文本 / 互操作压倒完备；严格宽容双轨 / 关门哲学与 51 条 open PR / 互操作约定与私有目录
  - **三方六处分歧逐条锚定**（规范↔skills-ref↔客户端）：六字段白名单 vs 指南宽容照载 vs Claude Code 本地 20 字段（claude.ai 上传面六字段硬门）；`find_skill_md` 兼收小写、空目录块仍输出、`location` 不转义、NFKC 归一、必填字段口径
  - **生态三家实测口径**：Claude Code（20 字段 + `.claude/skills` 系，文档零提 `.agents/skills`）/ Codex（原生 `.agents/skills` 四级 + 目录预算 2%/8000 字符超限先截 description）/ VS Code（quickstart 用约定目录）
  - **配套原型 [agent_skills_lab4.py](docs/research/agent-infra/assets/agent_skills_lab4.py)**：纯标准库 469 行、12 assert 全绿，复刻发现→目录→激活→按需资源→压缩保护全链路；X1–X5 五次破坏性实验（身份漂移技能静默蒸发 / 严格门当装载门装载面 -1/6 / 目录注入 0→1 / 资源预载常驻 +13% / 压缩保护拆除策略静默丢失无报错）
  - **两张 archify 图入管线**：`agent-skills-std-lifecycle`（运行相）与 `agent-skills-std-dual-track`（治理相），finalize 四门全绿、双主题 PNG 采集、mermaid README 登记
  - **验收链**：源稿对账 28 行（独立 Checker，返工 5 句复判全过、46+55 处摘录机器校验命中）；盲评 6:0 成稿全胜；外行四测四项通过（闭卷 24 题先验可答→补 3 道材料特有数字题闭合诊断力；听知按工程档案口径主线复述全覆盖 + 二线术语记已知局限）；保真核对 INV PASS 全程维持
- **修复**：`scripts/capture-arch-diagram.mjs` PNG 尺寸断言与现行 archify 导出器不匹配（导出画布含不对称边距，严格 viewBox 等比断言对新采集恒挂）——放宽为「≥3 倍且 4 对齐」并保留防半幅/空图意图
### Horizon Context 科普视频完全重制 v1 交付（E1 · to-video 新版十阶段 · C 型信源首例）

- **[horizon-context-video](apps/negentropy-influence/episodes/context-layer/horizon-context/README.md) 同 slug 完全重制 v1**：011 gen2 精读笔记为信源的 C 型直通承接首例——冻结快照 gl-notes（548 行 @192ae6ca9）+ 126 条断言穿透零 MISS + 原型双 selftest 复算升【一】+ 71 条信源台账（3 repo 钉 gen2 提交 + 68 site 承接）。成片 **15:05.63（27169 帧 @30fps · 1080p · 96.9MB）** 归档 `~/Documents/video/context-layer/拆解 Horizon Context：含义怎么治理、答案怎么可信 v1.mp4` + `v1_captions/`。
- **十阶段全链**：story 段落演绎首集大用（156 句 4554 字 · 71 块情绪标记（合成 78 块）· 实测 302 字/分含时距首轮校准回写）；④ 双校验 9 代理并行抓出 §19「200:3」数字混编（lab 实测 200:5，勘误登记 gl-notes 附录 B，终态收口后已回写 011 正文）；⑤ 成文优化 8 句改动全留痕；⑥ storyboard v3 66 镜；⑧ 9 代理装置屏障+八幕并行（装置层 13 件 · 定义卡母题〔M-001〕全片同形）；archify 47 图 104 章逐章录制 106 cue 全屏独占（锚定 67.9% · 7.0 cue/分 · 5 型，剧场词图 10+ 张退役）；⑨ 视觉抽查修复 2-I 消融镜整镜遮盖；机器门全 FAIL 0。
- **C 型首例偏差两条入册**：gl-notes 冻结正文 51 处相对链接落位平移；archify 3.0 viewer 移除 guided-views 模块致 five-laws 新图不可录制（转 docs 研究资产、视频侧原生五卡实现）。**勘误涟漪**：10 个 .mmd %%source 去 narration 化重锚（011 §稳定键主锚）。
- **v1 评审修复轮（2026-10-02，7 条）**：P2/P3 五处跨实例背靠背补 `lead={false}`（2-E/2-F/2-G 首棒与 3-C family/3-I guessed-name，消换图帧约 12 帧入场弹簧重放）；P3 3-J JRecap AbsoluteFill 错轴修正（垂直居中+贴左 → 顶部居中）；011 §19「200:3」勘误回写正文为 200:5；amnesia-intern.mmd 溯源锚「013 §引言」→「§0」（该章号不存在且自称章号锚却无章号）；storyboard five-laws 定性如实化（去「011 §19 配图」悬空承诺，注明未内嵌正文）；to-video.toml 回补 Main.tsx drift 登记（指纹 `6b9875eace5c`，未登记漂移 12→11、本 diff 引入清零）。机器门复跑全绿：tsc 零错 · 覆盖门 FAIL 0/WARN 17（该轮时点值，后续轮次见下）· check_series FAIL 0。
- **v1 评审修复续（F 轮，2026-10-02，十项）**：4-E 三条出路卡末 8 帧自淡出（消 p4-13 空窗后重现章的句界硬切空底）；OpenLineageChip 4-G 预置满显（消镜界闪灭）；3-H 两拓扑箱入场位移改负向（消除字幕带侵入）；2-I 补 D6 实心证据徽；`sign-vs-wall`→`sign-vs-checkpoint` 消跨图撞章名（sidecar/views/产物文件/storyboard/场景/manifest 五处同步重生成）；compile-time-block 白录图摘除（48→47 图）；context-layer 与 openviking 兄弟集 series-layers.json 标题涟漪同步（含 openviking index2 存量旧标题）；README 门快照与 47 图/104 章口径回填——**WARN 17→15**（白录 1 摘除 + 镜锚 2 归并 1，余 1 为 vendor-claim 同章跨镜接力已知误报）；gl-notes 548 行指代消歧。机器门复跑全绿：tsc/内容门/覆盖门/check_series FAIL 0。
- **评审修复 H 轮 → v2 交付（2026-10-02，11 项·新一轮独立评审）**：换场空底判例类级推广——P2 四处装置句窗末 FadeTail 交叉淡出（2-H-walk/2-I-ablation/2-J-question/2-J-gain）：draft 逐帧亮度实测发现画框 lead 入场弹簧 `at:2` 致局部帧 0–3 纯底（max=17），淡出止于句界仍留 3 帧空底——装置窗越过句界 `XF_TAIL=6` 帧，淡出窗跨过入场死区，复测交界五帧 max 216→99 单调无断层；同一实测揭出 F 轮 4-E ThreeExits `until` 补丁未跨死区（帧 14846–14848 纯底），一并越界 6 帧修正；P4 三处「画框→装置」镜像方向（ArchifyCue 新增 `exitFrames` 机制：miss-fallback/outside-eval/hit-reconcile 末 8 帧自淡出 × ThreeExits/CostCard 窗提前 8 帧、HitRoute 锚前移 8，消帧 158/451/240 空底）；3-G 换场三拍同锚（新增 `ABLATION_OVERLAP=8`：装置提前 8 帧入场 × ArchifyYield 尾窗同步前移 × 画框末 8 帧自淡出，消帧 248 整屏空底与 yield×装置双重淡入）。几何与文案：P0 片名卡补垂直居中（AbsoluteFill 默认 flex-start 致标题贴顶、中部 30–80% 全空，亮度剖面实证）；ChapterProgress SegLabel 超宽标题自适应降字号（P0 8 字标题 152px > 段内 148px 必截断 → 17px 恰容纳）；6-B TableSea litRatio 显式 0.048（消「5.0%」与口播「不到 5%」相抵）；6-D ConflictCards 角标 badgeText 化（「CONFLICT × 12」→「CONFLICT · 定义漂移样本」，消与「几十种」量级矛盾）；5-G 扫描命中脉冲相位几何对齐（hitAt 由 0.66×span 改第二轮过境帧 at+107，波扫到 +phone 列瞬间点亮）。**2-H 画面↔口播数字对齐（口播重录）**：p2-21/22 重写为画面实例数字（单订单×3 事件→复制 3 行/$300、实测引擎 200 vs 朴素 440——gl-notes §二「一张 $100 复制成 3 份记 $300」与 D1「Jan 440（对照 200）」双锚支撑），`[block.p2-20]` 重录 TTS；档案对账：gl-digest-claims C3 未填占位行删除、planning §六口播白名单补 Agent（与 narration.md 生效契约对齐）。机器门复跑全绿：tsc 零错 · 内容门 FAIL 0 WARN 1 · 覆盖门 FAIL 0 WARN 15（与 F 轮终态一致）· check_series FAIL 0。**v2 终渲交付**：15:05.90 = 27177 帧（ffprobe 视频流帧数与帧复算一致；v1 27169）· 97.1MB · 修复句 qa --check 11 句 FAIL 0 WARN 0 · 归档 v2.mp4 + `v2_captions/`（v1 存档保留）。

### 011 精读笔记 gen2 完全重写（新版 guided-learn 首次精读式全量重写）

- **[011 精读笔记](docs/research/cognitive-context/011-horizon-context.md) 完全重写（784→548 行，+356/−592，锚点保位零漂移）**：以新版 guided-learn（白话直讲为默认、四维内生直讲、类比降级登记制）对同一信源层做首次精读式重写——拆掉旧稿「天才实习生/大厦」类比剧场（零跨域类比，3 条本域经验直讲登记）、机制章三拍换代为「白话→机制→原型实景」（端到端状态走查+正反迁移指纹+术语首现即讲 14 项落位）、头部重构 SCQA 导读+白话主线；**新增 §19 底层规律与核心争议章**（规律 5：执行半边差异化/治理强制力在执行点/注册×重算双保险/冲突浮出人工裁决/声明×背书×审计配套；争议 3：不可绕过的周界/增益窗口双口径/语义层与转换层责任真空）；§15 改造为适用边界（成立条件+边界 6→5 条保序收敛）、§17 改造为用户自测与费曼研讨套件。**稳定键兼容**：章号 §1–§4/§10–§12/§13–§15/§17–§18 与 M1–M7/D1–D10/场景键 A/B/C/E/T 全部保位，15 张 archify 图三件套与原型零改动（`git status docs/assets` 为空）；入站扫描 §4.4 STALE 0（§10–§12 系脚本 § 前缀已知假阳）+ 38 行人工语义全核（013 蓝图 18 处指针逐一确认仍支撑）+ 34 张 .mmd %%source 锚核对全绿。信源面：复用 2026-09-30 冻结层 + gen2 新鲜度探针——新增 S62/S63（09-30 DCM Projects DEFINE SEMANTIC VIEW GA / ATTACH MASKING POLICY Preview 入时间线）、**反转 gen1 一处失真修正**（ossie 人力：live clutch 07-16 版 Committers 13/PPMC 7 为实况，gen1「改 4 人」系 webReader 陈旧缓存所致）、S64 补抓（Column-level Security 语义）。对账修正：21% 归属改挂 [5] 转述口径、dbt 2026 基准双口径化（全题集 64.5%/72.7% vs 受覆盖集 84–90%/98.2–100%）、OSI 创立规模时点化（17 家 launch partner→50+）、Datus 桥接归属改官方 Ossie 导出桥、Spider 2.0 坟场限定（裸模型 10.1% vs 榜单头部 agent 90%+）、参考文献 [22] 题名作者修正、「AI_REDACT 4096 token 上限」全源无据改「未见材料披露」。质量闸：Checker×3 分片 + RegressionGuard 四路并行源稿对账（首轮 156 支持/21 部分/4 失真/4 无出处 → 25 处修复 → 20 项复判 17/20 → 3 处收尾）+ 增量 Checker 12 项补阙核验 11/12→2 处修正后全清；仓内原型双 selftest 真跑与 2026-09-30 基线逐字节一致（lab 段全等）；D1–D10 真实日志回灌 + 22 行号钉重核 + 预测题新输入实跑（480 vs 160）；盲评 2 判官×3 章 A/B 顺序对开 **6/6 全胜**（适配口径：与被替换稿对评，中间快照被覆盖如实注明）；外行四测**全项首轮全过**（读懂/看会/学通开卷 T1–T8 ✓、听知跨段 T5/T6 ✓、闭卷先验对照换题面记录在案，派发 5/10）；卡点扫描 12 条→8 处文档修补+4 处挂空文献补挂。评审补锚：amnesia-intern.mmd `%%source` 原钉 011 §1 类比剧场、随 gen2 移除而语义悬空（章号可解析但叙事支撑不在），重锚至 narration.md P1（类比源）+ 013 L13 + 011 §1 症状二（数字锚）。
### 011 配套原型对梳理清减（preening-substrate L2）

- **[horizon_context_lab.py / horizon_context_mcp.py](docs/research/cognitive-context/assets/horizon_context_mcp.py) 梳理清减（L2·行为逐字节等价）**：独立 Verifier 四门盲审 ACCEPT。三项负债处置——①`rank` 内联重复实现 `_matches` 双向子串判定收敛为单一调用（SSOT，逐字符同构证据）；②「按指标名找所属视图」跨文件双写（lab `mock_agent` 内联 vs mcp `_find_metric_view`）收敛为 lab 导出 `find_view_for_metric`（公开面 +1，mcp 删本地副本改 import，两消费方原子迁移）；③六处机制横幅+行内编号自 2026-09-17 重评选前的旧编号重锚至 011 §14 现行映射。已审视不改：日期→月 `[:7]` 双写（谓词语境独立）；五项 Chesterton 围栏保留。度量：1523→1519 行（-4），双 selftest 42 PASS（+ 双 SELFTEST PASSED 横幅）输出与基线逐字节一致（diff+cmp 双零），predict_driver 外部 import 探针等价；011 §14 22 个行号钉全量联动+「约 1195 行」→「约 1200 行」。

### Claude Code Harness Engineering 系列 5 集完全重制交付（2026-09-28..30）

- **系列完全重制 v1 交付**：基于重写的 170–175 精读与新钉双轨（main `0dcafa2`/站点 `67a9126c`）+ 官方文档轨 C，五集全部同 slug rm→scaffold 重来。成片归档 `~/Documents/video/claude-code-explained/` v1×5 + `_captions/{srt,vtt}`×5：
  1. 《工具与执行：一个循环，三层装置》（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-explained/README.md`，已随旧系列 2026-11-10 退役移除） 14:02.6 · 164 句 3644 字（254 字/分实测校准口径直写）· 12 图 65 章 · story 档 43 块 cues
  2. 《规划与协调：模型的视野是安排出来的》（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-planning/README.md`，已随旧系列 2026-11-10 退役移除） 14:12.2 · 169 句 · 12 图 68 章（P6 叠压目检修复）
  3. 《记忆管理：会丢的和不能丢的》（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-memory/README.md`，已随旧系列 2026-11-10 退役移除） 14:13.3 · 163 句 · 12 图 62 章（双轨口径：站点轨叙事+main 演进彩蛋；2026-10-02 已换题完全重制为《记忆管理：一张草稿纸和一本卡片册》，见下节）
  4. 《并发：谁来按下开始》（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-concurrency/README.md`，已随旧系列 2026-11-10 退役移除） 14:10.8 · 170 句 · 12 图 59 章（**Lottie clock-swing headless ANGLE 确定性挂死根因修复**＝原生 PendulumGlyph；半场缺失 108s 黑屏集成期抓出补齐）
  5. 《多 Agent 平台：从一个到一群》（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-multiagent/README.md`，已随旧系列 2026-11-10 退役移除）（终集）13:42.8 · 149 句 · 13 图 67 章（door-lock 同款 Lottie 根治=原生 LockStrike；轨 C 八校准全片贯彻；五层身份卡全亮+系列金句收束）
- 全系列机器门全绿：check_series/build/check--check-scenes/tsc/motion/qa--check FAIL 0 + 亮度带扫描零近黑段 + 全分辨率目检（半分辨率误报翻案×2、真缺陷×2）
- archify 图面新增 55 张、复用既有 4 张（五集在用 59 张；ep1–ep5 各用 12/12/12/12/13 图次、含跨集复用，五型覆盖；3.0.0 版本陷阱两漏网图锁定版 2.17 重建）

### ep5《多 Agent 平台：七件设施，一条走廊》换题完全重制 v1 交付（edge 终声版，2026-10-03）

- cc 系列终集换代重制（继 ep1/ep2/ep3 后本波收官）：同 slug 原位重置换题，《从一个到一群》工厂车间叙事全弃，改「一栋楼的公共制度」楼宇动线域全新七幕（失忆的楼/任务墙/递话口/回执簿与值班钟/门牌房/认证插座/环形走廊终考）——**走廊=第七件设施**，标题下半句悬念 P0 埋 P6 兑现，主线单问「计划放在谁手里」首次正面闭环
- C 型信源换代：175 冻结快照 @`0ecf6527c` 直接成片（钉 `67a9126c` 不换；附录 A 类比登记表一物一喻 + 附录 B 复算与穿透：34 断言+六组实验逐字复现、s18 两处源码事实增量补证）；147 句 4015 字（278 edge 口径直写）；RSI-039 钩子矩阵★1 落地；**六组破坏实验全入片**（B1/B2+B2v/B3/B4/B5/t5race 红绿消融——系列首例）；三段「缺口→P6 合口」伏笔线
- **edge 终声**（zh-CN-YunxiNeural @+12% 定档 + timing B 档收紧）：实测 14:17.8=857.8s 落窗 [13.0,14.6]（25734 帧复算=mdls 双源一致；+4% 时 15.7 超窗的定档过程与 .engine 签名护栏实录见 pipeline.toml 注释）；cues 台本 55 块预置——indextts me-bright 重配待用户人工触发即升档
- archify 3.0 产线 12 新图+2 复用=14 图 49 章逐章回放（锚定 33.3%·3.4/分·5 型·lead 49/49 实测；RSI-038 兼容层注入器 E1 范式泛化，锚契约 14/14 零缺——sequence 消息锚不可聚焦的机制约束已按实情改锚 participant）；七幕 43 镜场景（CorridorRing〔M-001〕core 橙 6px 恒定走廊锚/LodgeMap 换幕高亮坐标装置/终集五层全亮身份卡）
- 机器门全绿：check_series/build/check --check-scenes --check-motion/覆盖门/check_archify/tsc/motion 15:15/qa 五项双遍（草渲+全分辨率终渲）/WCAG/末帧渐黑零亮残留（I-205 协议）；目检修复 1 处（合口徽章侵字幕安全带，栈几何推导定位）；归档 v1 + _captions（新题另起 v1，旧题 v1/v2 原样保留）
- 涟漪：series.json/series.md 换题+交付态、四兄弟集 series-layers.json、ep4 下期卡副题、source-map 换注重制、knowledge-map 175 行成片注记

### ep5《七件设施，一条走廊》v2 评审修复轮交付（2026-10-03）

- **交付物对齐 HEAD（分叉收口）**：v1 归档停在修复前构建（02:21 渲，其后 6 轮修复提交未入片）；v2 重渲重归档=6 commits 60 项修复全入片，时长口径不变（14:17.8=857.812s·25734 帧，纯视觉修复零时序变更）；归档 `v2.mp4`+`_captions`（v1 与旧题各版原样保留）
- 末轮 9 项：P0 p0-07 主问题金句卡补装置压暗衬底（抽帧实证叠印消除——6-J 回收伏笔帧可读性）/P0 楼顶小檐 svg overflow:visible（原被根视口裁至 2px，檐 15px 外挑成形）/注入器 `--only` 取值校验（typo·空串·带空格 FAIL 退出，防静默空转）+自检先行通过才落盘/planning「6 型→5 型」与「恢复梯子四级→三级+并入注记」as-built 回填/P6 头注正名 BUILTIN_TOOLS 实名序/research readme·170-overview 四处「各集 source-notes」补 ⑤ ep5=gl-notes 例外（消取证链断点）
- 机器门复检全绿：tsc/check_series FAIL 0/内容门+覆盖门 FAIL 0·WARN 0/草渲 qa（P0 全幕+尾幕渐黑）FAIL 0·WARN 0/终渲 qa FAIL 0/注入器全量重跑字节级幂等
- **二轮修复（12 项）+分叉终收口**：上轮 P2 Footnote 归属画面字修复未随重渲入片（16:36 渲早于 13:20 提交——抽帧实证归档 v2 仍显旧文案「（画面注）」），本轮 12 项全修后 16:38 全分辨率重建重归档（857.812s 口径不变）——P2 footer reveal 锚改接 p2-19 贴口播（抽帧实证 318.8s 逐字至「逐条」）/P4 循环轨道圆心下移净空 37px（抽帧实证压字消除）/P6 两处手写 sin 收敛 useBreathe（period=2πK 等值）+BlankPanorama 死 frame 清理/LodgeMap「?」圈线宽归 RING_STROKE 常量/NEXT_LAYER 越界约定与 published 派生口径注明（published=status=="ready" 如实派生，不改）/theme.mech 消费链注记矫正/P0 两处注释 as-built 矫正（最右窗下·59px）/注入器三处解析纳管 failures+assert 门改 if（python -O 防剥离）/multiagent_lab 删 role 死属性（selftest 34 断言全绿）；机器门复检：tsc/check_series FAIL 0/check --check-scenes --check-motion FAIL 0·WARN 0/注入器字节级幂等/末帧渐黑零亮残留；交付文书三处升 8 commits 73 项口径
- **三轮修复（7 项）+分叉真收口（评审轮发现 16:38 重建从未落盘）**：归档 v2 停在 12:36 旧构建（md5 6de2ff7d）而 16:38 渲染产物（d4f5e69f）滞留 out/ 未归档——本轮 17:37 全分辨率重建（含三轮全部修复，857.812s 口径不变 25734 帧）覆盖归档并 md5 复核（556d253d 源=归档字节一致）；修复明细：P6 准备区回流环 cy 420→452 三处联动（useTravel/circle/label y 508→524，抽帧实证 721.0s 环顶弧 y374-377 横穿卡底带→y406-409 净空 8px，P4 同款口径注释入注）/P5 走查卡 sub「查文档 · +3 件」→「+1 · 再 +2 · 合计 3 件」（口播句内数字归属对齐）/P3 SceneTag tagline「回执簿·值班钟」→「回执簿与值班钟」（七幕章名唯一双口径，chapters.json 同源）/P1 RaceQuote 手写 sin 收敛 useBreathe（period=2π·9 严格等值，全片帧数值证明最大偏差 2.3e-13=blur 5.9e-12px 视觉零差）/ArchifyClip 护栏①与 ChapterProgress 头注两处 as-built 注释矫正（SceneTag 迁位 top:112 后旧坐标清除，横向避让口径入注）/series.md 第 5 集行 60→73→80 项口径同步（终轮漏更补齐）；机器门复检：tsc 零错/check_series FAIL 0（5 WARN 为兄弟集既有）/check --check-scenes --check-motion+内容门+覆盖门 FAIL 0·WARN 0

### 《记忆管理》ep3 完全重制交付（换题重制：C 型信源首例）

- **《记忆管理：一张草稿纸和一本卡片册》ep3 完全重制 v4 交付**（apps/negentropy-influence/episodes/claude-code-memory-video（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-memory/README.md`，已随旧系列 2026-11-10 退役移除））：换题重制（旧《会丢的和不能丢的》v1/v2 已归档）+ ep2 换题涟漪 v3 重渲（下期卡新题 + me-bright 重合成 + 换机全量重建，802.5s = 13.37 分，series.md/README 同步）。**C 型信源首例**——docs 精读 [176](docs/research/agent-harness/173-claude-code-memory-management.md) 冻结快照（research/gl-notes.md）+ 类比登记表承接（一物一喻五喻带失配拦截）+ 数字断言全量穿透 `code.py@ce8f9f18`（附录 B）；信源地图三钉（ep3 换钉 main `ce8f9f18` 与 176 同钉）。13.15 分 = 789.03s @1080p30 三源对账落窗 · 139 句 3688 字；me-bright story 终声（46 块+cues 台本；tab×3/token×2 CMU 标注 ASR 实证；实测 324 字/分 → timing.json **B 档覆写首例**句隙 0.32→0.68 拉窗 + 实测口径 281 字/分 RSI-021 回写）；archify 12 图（10 新绘+2 张 176 图经锁定版 2.17 原生重建补 guided-views）45 章 48 cue（锚定 34.5%·密度 3.7/分·5 型）；**全貌坐标装置（Map-First Anchor）**三分卡+七幕双问闭环；质量闸：四维策划评审 17 findings 全落 + ④A/B 双重校验（7 RISKY/REWRITE 修复）+ ⑤成文 REWRITE=0 + 全 139 句中点空屏扫描 0（P1 七句空屏用图章 hold 盖满）+ 全分辨率终审；剧集 10 图入 docs/assets/architecture 为 canonical HTML 快照（PNG 双主题件系精读图 deliver 路径产物，剧集图逐章录制路径不产、全仓无文档消费者）。归档 `~/Documents/video/claude-code-explained/` v5 + `_captions`（2026-10-03 二轮评审 9 项修复后重渲 = 789.03s、帧数 23,671：6-D 回看 cue 空窗删两处 lead={false} 恢复入场（still 描边带实证 22114/22251）/prefix-hit 显式 fit=trim 留痕/帧数登记 off-by-one 五处连坐 23,670→23,671（JS 舍入＝ffprobe 实测，storyboard 789.00s·pipeline 帧口径同步）/slideL·harness-stack 注释 as-built/planning「裁中段」限定/theme·motifs 死代码/deny→danger 括注；此前收官评审 15 项后重渲 = 789.03s、帧数不变：check_script 金句卡豁免注归零/6-D 五规律卡句隙翻页（回看 cue 收缩到语音段）/four-steps storySec 封顶 3.72/口径级联 12 项（断言 35 两索引/gl-notes 日期戳/v1 时长 789.03 三处/SSOT 例外/英文枚举/planning 回写/ep2 13.37/_captions 补档）；此前 v3 = 三轮 16 项、173 双处死链改指 gl-notes/176 §9.3→§9.2·137 浮动注记·断言 35/两图 mmd 回写 HTML 同构/P0 0-B 接缝精确句窗 886·1098 帧像素实证/motifs·theme 死代码/memory_lab T8b/destruct 实验4 独立 root/pipeline 注释口径；v2 = 二轮 13 项、v1 = 2026-10-02 首交付，均 789.03s·帧数不变，见归档/git 历史）
### Learn Claude Code 五层 Harness 精读完全重调研重写（170–175 六篇原位重写）

- **Learn Claude Code 五层 Harness 精读完全重调研重写**（[docs/research/agent-harness/170–175](docs/research/agent-harness/170-claude-code-harness-overview.md)）：以 /guided-learn + /preening-substrate 完全重做——重钉双轨（main `f9e8b280`→`0dcafa2a` 2026-08-27，25 提交章级变更矩阵；站点轨 `67a9126c` 线上复验未动）+ 新增**轨 C 官方文档**（code.claude.com，185 条【官】事实/21 硬分歧，补 I-178/179 根因缺口）。六篇结构换血不换骨：证据纪律升四级（+【官】）、每篇新增「官方文档对照」节（worktree 官方硬阻断不可关闭、计划审批官方自动批准、权限冒泡、Agent teams 实验性开关、官方无 microcompact 术语等）、173 双轨叙事（站点轨占位符不携指针 vs main `0dcafa2a` 四项机制级修复——**V1/V2 实测证明旧研究两个原生缺陷已被课程独立修复**，D2/D6 升「两道 vs 三道保险」双口径）、172 附录新发现 goal loop 与官方 `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` 同名同值强对位。撞号防御三轨对照表迁入系列信源地图（全仓唯一展开层）；025/context_assembler 旧 12 课轨引用消歧办结。质量闸：29+5+5+6 代理编排（取证/综合/证伪/重写）、独立证伪 270 条断言 267 PASS（4 条转写级失配修复）、费曼三维考评首轮全绿、熵审计 51 负债四桶处置、跨文档 grep 门 + 全量链接零死链；五张 panorama 图 mermaid 源同步更新并重渲染。
- **Context Layer 技术蓝图完全重铸（docs/research/cognitive-context/ 013）**：以 Agent 运行时上下文为第一性对象（instruction/memory/knowledge/tools+skills/session 五源，ADR-5）从零重写 603→542 行——[013](docs/research/cognitive-context/013-context-layer-blueprint.md)（**三轴蓝图**：ADR-4 五源对象轴 × 五正交层结构轴 × CGAVE 生命周期时间轴；八失效模式验收面；**四范本矩阵** Horizon M1–M7/OpenViking/Claude Code/Hermes·Jev；业界格局 2026-09 快照 + Redis 97%/4% 全限定；供给面威胁模型 +MCP 2026-07-28 硬化与技能生态信任真空；**装配经济学 ADR-6 五旋钮**；negentropy 实例化 16+4 条映射 **as-of @57987b28b 全量重核**；双轨路线含会话巩固前置位）。质量闸：五路对抗验证 49 条发现全闭环（Snyk 口径 3.7 倍纠错/RRF 四处/ECE 归属拆分/D 键双命名空间消歧）；费曼考评 6 绿 4 黄 0 红 + 三弱点修补；盲评 A/B 对旧版 3:0 全胜（三判官独立 grep 复核六项实心断言全真）。**四路回写销账**：I-195 ④（#9 行校正 L1✅/L2·L3🔶 + §8.4 assemble() 宿主更正——生产调用为零、真锚=preload 五挂点）、I-196（§5.2 CJK 分词口径+三候选）、191 M2（§4.2 Core Block 三问：三路写入/2048+30% 两级预算/×0.95 截断留痕）、015 §6（§6.2 会话巩固三件套：trigger/consumer/watermark 提交点最后写）。（原记「五路」含 025 锚点勘误，经复核 025 §4.1/§4.3 回写未做，已于 2026-09-28 收窄为开放项）图集 12→13 张（新增 failure-map/five-sources；collect-phase→lifecycle、assembler-planner→assembly-economics、request-injection→injection-points 改名重设计；auto-channel 退役吸收）；同批入链对账 012/014/015/091/191/issue.md + 015:77 硬行号钉转 § 锚 + mermaid README 13 行 + knowledge-map/research readme/_category_。
- **Context Layer 系列第 2 集科普视频完全重制（Context Layer 蓝图篇）**（[apps/negentropy-influence/episodes/context-layer-video](apps/negentropy-influence/episodes/context-layer/context-layer/README.md)）：同 slug 清场重建，以重铸后的 013 蓝图（钉 `a77c65822`）+ 011 + lab/mcp 原型为 B 型信源（sources.toml 4 条，verify FAIL 0）。总类比「机务的工卡与影子板」（民航维修 MRO，59 候选三判官 2:1 遴选；与 E1 大厦、E3 图书馆剧场正交）贯穿七幕 55 镜（193 句 / 4109 字 / 实测 14:02.1 = 25263 帧 @1080p30，ffprobe 与帧复算逐位一致）；story 段落演绎配音（me-bright，70 块 + cues.toml 台本）；archify 13 图 76 章逐章回放（71 cue · 锚定 36.8% · 密度 5.1/分 · 4 型 · 最长无锚 12 句，旧版 12 图 37 cue · 20.0% 的近两倍）；六装置（当版页打印机/影子板/会签栏/技术请示单/工卡夹/交接班板）+ 代码走廊（真实 lab 与仓码输出）+ 三级证据徽 + 工卡恒定视觉锚（七格里程碑逐幕盖章，终幕关盖放行）。质量闸：④ 双重校验真实性 RISKY 0（4 处 REWRITE 修正）+ 易懂性必修 13 处全落；⑤ 成文优化净减 452 字 + 改动句复核 127/127 双零；**C2 口播闸三人格（观众/编辑/技术）全 pass**，采纳 23 处改进（含 Spider 跨考卷限定与源水位判据两处技术口径）；覆盖门/check_series/主题门（5.49/10.11:1）FAIL 0，尾幕与逐幕目视抽样通过。归档 `~/Documents/video/context-layer/` **v2**《给 AI 发一张工卡：Agent 上下文层蓝图》（2026-09-29 第 4 轮评审修复 21 条——覆盖门合规拼写/七处空窗前移/4-D 结论卡遮盖时序/主题 token 化与撞车色改向/登记实测刷新——后全量重渲）+ `_captions/`；v1 与旧《自己动手，给 AI 搭一个上下文层》保留归档。

### Agent 基础设施系列第 2 集科普视频全新重制（Jev 篇）

- **Agent 基础设施系列第 2 集科普视频全新重制（Jev 篇）**（[apps/negentropy-influence/episodes/jev-decision-model-video](apps/negentropy-influence/episodes/agent-infra/jev-decision-model/README.md)）：以重做后的 200/201/原型/laya 复刻为 B 型信源（钉 `40bf690`）并直接取证官方文档全站、adapter `e1d4cc9`、kev `58d9438`/laya `4066d5d`/nibzard `8404980` 钉提交（sources.toml 33 条，verify FAIL 0）。总类比「城市气象台」贯穿七幕 41 镜（206 句 / 4185 字 / 实测 14.2 分钟 @1080p30）；story 段落演绎配音（me-bright，85 块 + cues.toml 台本）；archify 13 图 54 章逐章回放（63 cue · 锚定 30.6% · 5 型 · 密度 4.4/分，覆盖门 30%/3.0/5 全达标）；「数字可信度」三级角标贯穿全片（虚线徽=官方自报/实线徽=第三方实测/实心徽=我们复算）；成文优化（v2，净删 101 字过时长门）+ 独立成文评审 REWRITE 4 修复 + 改动句复核 RISKY 0；C2 口播闸 3/3 胜 0 负（观众/编辑/技术三人格双序盲评）。归档 ~/Documents/video/agent-infra/ v1《只填格的判读员：Jev 决策模型》

- 220/221：Agent Skills 供应链战场精读（签名/分发/版本三战场 + lab3 六实验 + 两图）；agent-infra E3 科普视频《没有海关的港口：Skills 的签名、分发与版本战争》（13:57 · 20 图 79 cue · 锚定 78.2%）

- **Agent Skills 供应链战场精读入仓（docs/research/agent-infra/ 220–221）**：以 /guided-learn 增量精读 E1 留白的三战场——[220 精读笔记](docs/research/agent-infra/220-skills-supply-chain.md)（「知识的港口·海关篇」类比延续：铅封/签章/灯塔见证人/编号牌/保税仓；#254 逐楼层解剖与 absent-$schema 三读取器分叉（Cloudflare RFC@1bd11679 第三钉）；三层信任栈=sigstore 重演（TomeVault 180k+ 文件实例口径/contextlock 原型级月下载 12 的归属修正）；SEP-2640 最终文本 MUST 全录（@b0b3272f，content-bound approval、「digest 不得视为安全边界」、allowed-tools 对 MCP 来源强制忽略）；Gemini 确认门代码级强制实证（write.toml 默认 ask_user+无 TTY fail-closed）；grep 8 词干唯一命中 L133 Designed 复验；五规律×三争议×费曼三题全绿）与 [221 映射与叙事锚点](docs/research/mapping-negentropy.md)（六条 grep 实测仓内映射：A1 目录注入面无 digest ⏸/A3 definitions version+checksum 槽位在 🔶/A4 checksum 自算+version 恒 None=上游镜像 ⏸/A5 compute_checksum 消费面=版本降维成变更检测 🔶；E3 七幕锚点表+数字时效卡）；配套原型 [agent_skills_lab3.py](docs/research/agent-infra/assets/agent_skills_lab3.py)（纯标准库 202 行，--selftest + E-01..E-06 六实验）
- **Agent 基础设施系列第 1 集完全重制（Agent Skills 篇 v2）**（[apps/negentropy-influence/episodes/agent-skills-video](apps/negentropy-influence/episodes/agent-infra/agent-skills/README.md)）：以 210/211/lab2 为 B 型信源（钉 `72a657351`）+ 上游 `69ef37e9` + 生态四家官方文档 + PR 三提案共 24 条台账，「知识的港口」单射剧场（ISO 集装箱角件 × 货签路由 × 台账常驻 × 海关在标准外）七幕 119 句 4191 字（④ RISKY/REWRITE=0 + ⑤ 成文优化独立评审 15 处落实）；新增 17 张 archify 图（+2 复用 210）共 19 图 63 章 64 cue 逐章录制（锚定 53.8% · 图型 5 · 密度 4.9/分，全部超旧集与门槛）；story 段落演绎档全片配音（24 块相邻换情绪 + 表演标点）；成片 13:03.4 = 23502 帧 @1080p30（复算式与实测逐位一致）；机器门全绿：check_series / build / check --check-scenes / check_archify / 复述门 FAIL 0 / tsc / qa 尾幕+beat-heads / WCAG 11.9:1 + 亮度扫描零暗段 + 目视 7 帧；外挂字幕交付 _captions/；旧 v1《经验淬炼成手册》成片保留归档，旧集 10 张专属图清理（090 两图保留）。
- **Agent Skills 开放规范重学精读入仓（docs/research/agent-infra/ 210–211）**：以 /guided-learn 对 [agentskills.io](https://agentskills.io) 全 9 页 + [规范仓](https://github.com/agentskills/agentskills) 钉点 `69ef37e9`（2026-08-09 起冻结，与 090 同点）+ 48 条 open PR 提案编目 + 生态四家（Claude Code / OpenAI Codex / Gemini CLI / VS Code Copilot）官方文档实测口径的**完全重学**——[210 精读笔记](docs/research/agent-infra/230-agent-skills-standard.md)（「知识的港口」单射剧场：ISO 集装箱角件 × 货签路由 × 台账常驻 × 海关在标准外；五条底层规律：身份借文件系统 / 按使用付费 / 一根字符串的路由 / 被解释的文本 / 互操作压倒完备；三个争议：严格 vs 宽容 / 自主 vs 点名 / 信任真空——四家实测仅 Gemini CLI 默认激活确认门、均无签名校验；双 Agent 费曼考评实录含变式复考）与 [211 机制映射](docs/research/mapping-negentropy.md)（12 条 ✅5/🔶4/⏸3：I-194 `expand_skill` 悬空复核成立但二阶影响已被 R6-b 离线门重设计消解；目录注入面无转义——X4 首测 description 通道伪字段注入，`html.escape` 对照建议落地）；配套原型 [agent_skills_lab2.py](docs/research/agent-infra/assets/agent_skills_lab2.py)（纯标准库 354 行，`--selftest` + X1–X5 五次破坏性实验：拆作用域优先级跨客户端版本漂移 / 严格门互操作面损失 33% / metadata str() 强转 truthiness 翻转 / 换行伪字段注入（上轮 M5 首次实测）/ 去遮蔽告警静默分歧）；运行相/治理相两张 archify 管线图（agent-skills--disclosure-lifecycle / agent-skills--governance-layers，入 mermaid 管线）；090/091 保留为历史版本并加指针。
- **新增 Nous Research Hermes Agent 精读与机制映射（docs/research/agent-harness/ 190–191 + 最小原型）**：以 /guided-learn 导师式精读拆解自学习闭环 Harness [Hermes Agent](https://github.com/NousResearch/hermes-agent)（固定提交 `068db016`，MIT）——[190 精读笔记](docs/research/agent-harness/190-hermes-agent.md)（缓存优先三段式装配 / 两级记忆 / 交付后旁路 review 自写技能 + Curator / FTS5 零 LLM 检索 + 结构不变式压缩 / 受控扩张五机制，五条规律、三个争议、21 处文档↔代码漂移、费曼考评实录）与 [191 机制映射](docs/research/mapping-negentropy.md)（十六条：✅4 / 🔶6 / ⏸6；真增量=交互式对话零压缩、记忆写入与注入两端无防注入、历史会话不可检索）；配套原型 [hermes_lab.py](docs/research/agent-harness/assets/hermes_lab.py)（`--selftest` + D1–D6 破坏性实验）；两张 archify 图 `docs/assets/architecture/agent-harness/hermes-agent--{turn-loop,learning-loop}`；取证副产物登记 [I-196](docs/.agents/issue.md)（中文关键词检索失效：english tsvector 把整段汉字切成单 token，PG 实测）与 [I-197](docs/.agents/issue.md)（审批门只在两个工具接线，`HIGH_RISK_TOOLS` 与用户指南高估覆盖面），并校正 [0001 RFC](docs/concepts/design/0001-conversation-architecture-refactor.md) 的 Hermes 压缩谱系口径。
- **Jev（TypeSafe System One Model）精读全新重做（docs/research/agent-infra/ 200–201）**：以最新版 /guided-learn 从零重做、隔离旧产物，拆解 TypeSafe AI 首个「System One Model」[Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev)（jev-1.13.0，闭源）。信源：docs.typesafe.ai 全站快照（104 页 sha256 归档）、官方 adapter `e1d4cc9` 与 Python/JS SDK 钉点、kev `58d9438` / laya `4066d5d` 开源复刻、Hume / LangChain / JevBench / distil labs / Hayashi 等 12 个第三方源（10 项关键数字钉提交复算，8 项一致、2 项无逐行数据），6 篇公众号与 X 长文仅作失真审计（15 处）。成果：总类比「城市气象台」（48 候选脑暴-重聚遴选）贯穿四机制「闭合输出空间 × 共享读·隔离问 × 校准概率与 confidence × 快慢分工」，五规律三争议（not an LLM、193.6× 复算仅 97.8×、校准领地：分布内 ECE 0.031 / 密封集 0.220）；纯标准库原型 [`jev_lab.py`](docs/research/agent-infra/assets/jev_lab.py)（S1–S11 + B1–B5 破坏实验）与 laya 本地复刻实测 [`jev_laya_replica.py`](docs/research/agent-infra/assets/jev_laya_replica.py)（9 项实验：隔离逐位成立、无解被改写为选项内高置信、confidence 可替换统计量、否定失效、IIA 违反）；两张 archify 新图（共享读·隔离问 / 校准的领地）替换旧 13 张。映射 16 条（✅5/🔶9/⏸2），真增量为解析失败弃权、矫正可观测、置信缺省方向、置信量纲可比四条纪律，独立复核并扩充 [I-198](docs/.agents/issue.md)。质量闸：成文精修保真核对全绿、成稿盲评 3 章 × 双判官全胜；与旧版盲评对比（C1）见 PR 描述
- **OpenViking 精读入仓（docs/research/cognitive-context/ 014–015）**：以 /guided-learn 导师式精读拆解火山引擎开源 Agent 上下文数据库 [OpenViking](https://github.com/volcengine/OpenViking)（钉点 `14a7b81`，AGPL-3.0）——[014 精读笔记](docs/research/cognitive-context/014-openviking.md)（viking:// 文件系统范式、目录级 L0/L1/L2 自底向上生成与新鲜度冒泡、两档检索「find 固定平铺 / search+rerank 目录递归」、会话两阶段提交与确定性身份记忆提炼；代码实值裁决 8 组文档旧口径；厂商基准证据分级含反例与算术错；五条底层规律 + 三个争议 + 双 Agent 费曼对抗实录）与 [015 机制映射](docs/research/mapping-negentropy.md)（13 条 ✅4/🔶5/⏸4，最大真增量=会话→长期记忆触发断链修复）；编目/检索两相 archify 管线图（openviking--ingest-phase / openviking--retrieval-phase）+ clean-room 最小原型 [openviking_lab.py](docs/research/cognitive-context/assets/openviking_lab.py)（`--selftest` + B1–B6 六次破坏性实验）；取证副产物登记 [I-195](docs/.agents/issue.md)（交互式对话→记忆断链等 8 处漂移）。
- **Context Layer 系列第 3 集科普视频（OpenViking 篇）**（[apps/negentropy-influence/episodes/openviking-video](apps/negentropy-influence/episodes/context-layer/openviking/README.md)）：以 014/015/lab 为 B 型信源（钉 `348d8797` + 字节归档），「会自己编目的图书馆」单射比喻剧场七幕 113 句（真实性 RISKY=0 + 易懂性修正回填）；新增 7 张 archify 图（uri-scope-tree / tiering / freshness / intent / session-commit / memory-identity / lab-break-matrix，均入 mermaid 管线）+ 9 图 37 章逐章录制；sunny-steady 全片配音；成片 10:37 @1080p30，内容门 / 覆盖门（54 cue · 锚定 47.8%）/ 七幕 QA / WCAG 主题门全部 FAIL 0 WARN 0，归档 `~/Documents/video/context-layer/` v1。

### Changed

- **视频流水线机制外置为公开技能 [to-video](https://github.com/ThreeFish-AI/to-video)（GitHub ThreeFish-AI/to-video，MIT）**：`apps/negentropy-influence/pipeline/` 全树与 `.agent/skills/science-video-pipeline` 路由壳迁出本仓、收敛为独立可安装技能（安装于 `~/.claude/skills/to-video`，实测全绿后发布）；本仓 `apps/negentropy-influence` 收敛为**内容工作区**（episodes/ + series.json + source-map/ + voices/，`.influence-root` 哨兵供 skill 兼容识别）。配套五项：
  ① **voices 迁工作区根**（`pipeline/voices/` → `voices/`）：`tts.ref` 口径改为工作区根相对；缓存摘要内容寻址（只含字节 sha1 不含路径），存量句缓存零失效。
  ② **集侧脚本薄包装化**：全 10 集 34 个脚本（30 薄包装 + horizon-context 4 件 archify 辅助）不再内嵌机制，改转发 skill 解析器执行，机制在本仓零副本。
  ③ **pre-commit 钩子改锚工作区包装器**（`apps/negentropy-influence/scripts/check_series.py`），依赖已安装的 to-video skill——缺席即大声失败，不静默跳过。
  ④ **check_series 工程级受检面改由工作区根 `to-video.toml` 声明**（`[check_series] project_globs` 仍覆盖知识索引与 CHANGELOG，规则 2/3/5 语义不变）。
  ⑤ **知识索引与机制图重指向**：机制类文档链接改 skill 仓 GitHub 绝对 URL；4 张机制图源（influence--pipeline-layers / voice-cloning--architecture / indextts--synthesis-flow / indextts--reference-audio）随外置删除，Definitions Registry 物化口径 11/12 → 11/11（对应 HTML/PNG 重生成须走 archify 管线，登记为 I-193 跟进项）。
  过程留痕与迁移注意事项（既有 checkout 的 voices 搬迁、钩子 skill 依赖、接受的残留）见 [I-193](docs/.agents/issue.md)。

### Fixed

- **修复 /interface 三域 reorder 路由被 {id} 参数路由遮蔽的历史缺陷（自注册即静默损坏）**：`PATCH /interface/{mcp/servers,tools,skills}/reorder` 注册序落后于各自 `{id: UUID}` 路由，字面量 `reorder` 被 Starlette 首序匹配当作 UUID 解析 → 422，handler 不可达——三域拖拽排序持久化从未生效（agents 域序正确幸免）。修复为路由块上移 + 常驻静态遮蔽 lint（[I-183](docs/.agents/issue.md)）。同轮修复：本地共享测试库被 `test_migrations` 全量降级砸坏的 117 failed 破窗（根因链与基线方法论见 [I-184](docs/.agents/issue.md)）、perceives `setup.sh` 坏 cp（`set -e` 必炸）、cognizes Dockerfile/compose/README 三处指向不存在模块的死路径、性能套件 `get_subtree` 测试的既有 kwarg 签名漂移。

### Changed

- **`interface/api.py` 3,197 行单体正交分解为六域路由模块**：stats/mcp/builtin_tools/skills/agents/permissions 各自持路由，`api.py` 收敛为 25 行按原注册序聚合的聚合器（permissions 通配路由置末位）；bootstrap 聚合点与 `__init__` 零改动。前置「测试先行」批次为 49 路由建立四元组快照契约 + 静态遮蔽 lint + 48 路由鉴权 sweep + 四域 CRUD 真库冒烟（该文件此前 MCP/Skills/Agents/Permissions CRUD 零路由测试）。
- **`knowledge-api.ts` 3,429 行 / 211 export 拆分为 11 模块目录**：index.ts 门面显式逐名 re-export 全部符号（编译期锁外部可见集），全仓 24 处导入说明符零改动；churn 第一热文件的合并冲突面就此消解。
- **三份同构 BFF 代理收敛为参数化单实现**（1,178 → 756 行）：`app/api/_lib/proxy.ts` 能力并集核心 + 三个薄绑定层，130+ 消费方零改动，8 项行为增强点逐数论证并以新增契约测试锁定。
- **后端重复收敛六项 + 管线骨架抽取**：`_utcnow`×8（另发现 2 个隐藏消费者）、`_require_admin`×3、`_resolve_app_name`×2、`_get_knowledge_service`×3、env-falsy×5（消 `SKILLS_LAYER2_ENABLED` 双读）、日志三惯用法×8 文件 → 各自单一事实源；`knowledge/service.py` 12 个 `execute_*_pipeline` 的 8 步执行样板收敛为 `_run_async_pipeline`（日志键序脚本比对与 HEAD 12/12 全等，样板 12→1）。

### Removed

- **退役删除 apps/cognizes 与 apps/cognizes-ui（16,283 行 Python + 8,882 行 TS + 5 条 CI workflow，净 -60,814 行）**：三路取证确认功能已被主栈全面取代——7 个 skill 1:1 迁入 `.agent/skills/` 且已入 DB（迁移 0098）、PDF→perceives 多引擎竞技、翻译→`knowledge/translation`（Claude Code harness + 确定性校验）、论文→paper/arxiv/semantic_scholar 工具、RAG/记忆/沙箱均有等价物、cognizes-ui 业务页在 knowledge/scheduler 域已有成熟实现且自身 API 三向漂移——故按「删除而非合并」处理。设计资产整树保留于 [docs/reference/cognizes/](docs/reference/cognizes/readme.md)（主栈源码注释、alembic 迁移与 wiki ingest 测试仍活跃引用）；workflow 与代码同 commit 删除以规避 push 事件在已删 working-directory 上触发 CI；pnpm workspace 收缩至 4 项目（lockfile 包全集与版本集零变化、移除 form-data 死 override）。退役决策与判定依据见 [I-185](docs/.agents/issue.md)。
- **全仓死代码清减 ~4,600 行**：backend（prf_expander+PRF 旋钮 / lifecycle_types / db-deps get_db / numpy、scipy 直接依赖）；perceives（skills/ 孤儿包 230 行 + benchmark 一次性脚本 1,049 行）；cognizes（pyproject 死入口 / 陈旧分叉测试树 298 行——其同名 basename 冲突曾致全量 pytest 无法收集）；ui 死簇 15 文件 1,620 行（hooks×3、monitoring、adk guards、组件×4、conversation 目录、5 空壳 barrel）；cognizes-ui 模板残骸 8 文件 361 行 + 死依赖。所有删除标的均经执行日重 grep 硬门复核，6 项探索期「死代码」结论被证伪保留（rocchio 活路径 / rxjs AGUI 运行时 / cognizes-ui 跨包测试宿主 / dashboard api 活消费方 / adk.ts 系 SSOT 本体等，全表见审计文档 §4）。
- **语义规范化**：cognizes sandbox 自 `adapters/postgres/` 归位顶层（对齐 backend 布局）、`ChunkingStrategy`(ABC) 改名 `Chunker`（消与 backend Enum 同名异物）、perceives 包 tagline 校正、cognizes 测试树 importlib 模式（全树收集 3 ERROR→0）、`pnpm-workspace.yaml` 个人绝对路径清理。

### Added

- **[全仓熵减审计 2026-09](docs/concepts/operations/codebase-entropy-reduction-2026-09.md)**：批次清单与验证证据、执行期勘误表、行为变更声明、后端共享测试库基线方法论、跨模块重复决策记录（图引擎/markdown/cn 有意分叉边界、agents-chat-core 单消费者定位）与 backlog 全登记；[I-183/184](docs/.agents/issue.md) 沉淀路由遮蔽与测试库破窗两类跨上下文教训。新增测试资产 529 行（路由契约/集成冒烟/BFF 契约）。


- **《Claude Code 通俗全解》更名《Claude Code Harness Engineering》+ 去站点化改造启动**：系列定位从「介绍开源课程」升级为「拆解 harness 工程」（官方术语表已正式定义 Agentic harness，how-it-works 页明确「Claude Code 是 harness、Claude 是里面的模型」）。五集标题统一收进五层命名体系——《执行层：一个循环，就是全部》（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-explained/README.md`，已随旧系列 2026-11-10 退役移除） → 《规划层：模型的视野是安排出来的》（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-planning/README.md`，已随旧系列 2026-11-10 退役移除） → 《记忆层：会丢的和不能丢的》（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-memory/README.md`，已随旧系列 2026-11-10 退役移除） → 《时机层：谁来按下开始》（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-concurrency/README.md`，已随旧系列 2026-11-10 退役移除） → 《协作层：从一个到一群》（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-multiagent/README.md`，已随旧系列 2026-11-10 退役移除）（标题只进画面与元数据不进口播，配音成本零）。配套基建：`check_series.py` 新增**规则 7 去站点化门**（观众可见层禁课程站点标识，按系列豁免论文系「站点」一词，8 个新测试用例）；skills/06 沉淀五层 HarnessStack 母题规格 + 五集统一动效语法 + 信源卡新四行；5 集 716 句配音缓存自 istanbul-v6 迁移并验证 100% 命中（`tts --plan` 全零待合成）。


### Added

- **新系列《Claude Code 通俗全解》四集连发 + 首集画面优化**（[series.md](apps/negentropy-influence/series.md) 现两系列 8 集）：
  - **EP1 《拆开 Claude Code：让 AI 动手的四层机制》（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-explained/README.md`，已随旧系列 2026-11-10 退役移除） tier-i 画面优化**（零口播零配音改动，缓存 170/170 命中零重合成）：P6 三挂件卡物理咬合上环 + 双钉信源卡；P0 走秒芯片/轮次钢印/载荷箭头；P5 环第 6 次出场 + 20–28 行实测基准带；1-D 诚实角注；3-C 三判定小抄；emoji 全部换绘制图形。成片 **14:14.73**（narration/timing 零改动 ⇒ 时长不变，`total_duration_in_frames` 复算恒为 25642 帧 @30fps），七幕抽帧 **FAIL 0 · WARN 1**（0-D 标题卡跨两句静止，刻意）。<br>**评审三修**（自动判据盲区，逐帧目视定位）：6-A 挂件卡 `rotate(ang)` 罩住整个 `<g>` 致「闸门」侧倒 90°/「插口」倒置、卡片压环线 —— 卡片组反向抵消 + 挂脚长度由 `RING_R` 反算 + 挂点角避开四节点文案；5-B 基准带锚在区间上界致整体上浮 ~60px —— 改锚下界 + 标注移出柱区；3-C 小抄遮住闸门名「拒绝表/规则匹配」—— 上移收在闸柱之上。同轮修正两处失实交付数字（14:12.52→14:14.73、WARN 0→WARN 1），成因正是 I-168 的形态。
  - **EP2 《AI 的视野是安排出来的：写下来的计划，另开的桌子》（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-planning/README.md`，已随旧系列 2026-11-10 退役移除）**（s05/s06/s07/s10/s11 五章，鸢紫 `#9C90EE` 己色）：一张桌子比喻体系（钉清单/副桌/目录卡/垫纸/补救梯）；深挖 s06「分叉为缓存而生·五要素字节级一致」与 s10「唯一不许进缓存的外接工具段」；134 句 3906 字成片 **13:14.00**（23820 帧 @30fps）。
  - **EP3 《AI 的记忆：会丢的和不能丢的》（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-memory/README.md`，已随旧系列 2026-11-10 退役移除）**（s08/s09，苔绿 `#A9C46C`）：★「丢失不用颜色画」——被压内容向 dim 褪色即遗忘；四级腾位**顺序论证**（入库必须先于折叠·换序自毁演示）、摘要帮工纪律、「tab→风格偏好」转折、先抢救再碎纸的时间铰链、做梦四道闸；140 句 3900 字成片 **13:14.47**（23834 帧 @30fps）。
  - **EP4 《AI 会自己开工吗？后台与定时》（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-concurrency/README.md`，已随旧系列 2026-11-10 退役移除）**（s13/s14，霜蓝 `#7FB2E0`）：★环一秒不停题眼（工作块走环外旁轨）；洗衣机与闹钟比喻；单线程真相、看门狗、五格时间表、确定性抖动防踩踏；139 句 3882 字成片 **13:08.90**（23667 帧 @30fps，含 p1-10 旁轨侵入修复重渲）。
  - **EP5 《一群 AI 怎么干活：看板、信箱与各自的桌子》（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-multiagent/README.md`，已随旧系列 2026-11-10 退役移除）**（s12/s15–s20 七章，赭金 `#D9B36B`）：★N 队友同色铭牌区分（反枚举最难考验）；递进四问主线（活挂哪/话从哪/怎么谈判/谁的桌子）；信箱=文件读一条划一条、编号握手、脏桌不删；s20 作收束装置——「机制很多，循环一个」系列终曲帧（环从传送带中央升起重描一遍）；133 句 3912 字成片 **13:03.27**（23498 帧 @30fps），七幕抽帧 **FAIL 0 · WARN 0**（系列唯一全零）。
- **系列级信源地图（source-map）与多章批量取证基建**：站点↔仓库**修订分叉**的系列级唯一登记处（I-165 根因再上探：站点整站是课程 20 章旧修订 `67a9126c`，main 已整合为 17 章版，故双钉——ep1 钉 main、ep2–5 钉站点同源修订）；机器版 TOML 供 `source_ledger.py sync/audit` 派生台账条目名并离线执法三断言（条目齐/无跨集混入/pinned_ref 一致）；各集 source-notes 只链接不重述；取证字节归档 `research/source-archive/`（钉在未合并分支的耐久性）。[skills/01](https://github.com/ThreeFish-AI/to-video/blob/main/pipeline/skills/01-source-extraction.md) 增「多章批量取证」规格。
- **管线新门与工具**（刻意不写测试条数——每加一个用例就漂，判据见 [to-video 仓 pyproject.toml](https://github.com/ThreeFish-AI/to-video/blob/main/pyproject.toml) 的 pytest 节注释）：`check_series.py` 三新门（规则 4 反向登记门——未登记目录写下 narration 即 FAIL、脚手架期 WARN 分级防死锁；系列内 accents 精确撞色 FAIL + 已用色 INFO 行；规则 6 可渲染性——storyboard 定稿后 scenes 须与 Main.tsx 注册表互对齐）；`pipeline.py --series` 白名单扇出（仅 status/doctor/build/check，tts/render 刻意不可扇出）；`check_script.py --pre-tts` 预算前置门（时长窗 + 读法陷阱 + 发音标注，`pipeline.py tts` 自动调用）；`pron_marks.POLYPHONE_CANDIDATES` 常量 + `--pron-candidates` 扫描报告；`timeline.blend()` + `qa_frames.py --stills-plan`（分幕 A/V 复检算术半自动化）；扇出的 flag 转发以 `sub_argv` 切片实现（**不按 Namespace 重建**，见 I-172）；`tts_progress.py` 热漂移旁路监视（s/char 滚动中位 vs 空闲基线，越阈**先分因**：loadavg/therm 二分——竞争=产物无损重排期，节流才中止验证环境）；模板 `motifs.tsx` chrome 层播种（seeded 档，7 个通用组件从 ep1 抽出，创作母题仍复制适配不做共享包）；`theme.ts.tmpl` 补 `danger` token。
- **取证字节归档的许可合规**：四集 `research/source-archive/` 各带上游同一固定提交下的 `LICENSE` 字节副本（MIT，© shareAI Lab，sha256 `204ff5ee…`）+ `README.md` 出处表；[skills/01](https://github.com/ThreeFish-AI/to-video/blob/main/pipeline/skills/01-source-extraction.md) 增「归档即分发」一步，并写明这是单一事实源纪律的**唯一显式例外**（各集目录是可单独取出的交付单位，声明收敛一处则取出即丢）；`test_source_map.py` 两条门执法（有归档必有声明、LICENSE 非空且含 Copyright 行）。见 I-173。
- **六个实战修复立 issue**：[I-168](docs/.agents/issue.md)（`qa_frames --scene` 单值 store 使多幕体检静默只查末幕——argparse 静默丢弃先传的 flag 而 `FAIL 0` 不携带检查面，改 `action="append"` + 每幕独立抽样防短幕被整幕跨过）；[I-169](docs/.agents/issue.md)（TTS 漂移判据把负载竞争误当热节流——基线 1.868 s/char 取自**机器空闲**长跑的前置条件没写在判据旁，越阈文案改先分因后处置）。EP4 的 p1-10 旁轨安全带侵入（WorkBlock 滑过轨道底部 y934 压带）由几何判据抓出、`TRACK_CY` 上移 40px 修复复检消失——判据与渲染实现对账的又一次实证。评审复核再收两条：[I-170](docs/.agents/issue.md)（抽帧体检对**入场瞬态**结构性失明——EP1 6-A 挂件卡入场 10 帧下沿压到 y≈1047 而落位态干净，每幕 ~8 帧的采样密度覆盖不到亚秒越界；改为按「卡片下沿贴住 `SAFE_TOP_Y = 1080 - 160`」逐卡反算入场起步倍率，与 `qa_frames.SUBTITLE_BAND_PX` 同口径，并重渲 EP1 终片对照）；[I-171](docs/.agents/issue.md)（EP2–EP5 交付时长统一短 2.19 秒——数字非按 `total_duration_in_frames` 复算，又被抄到 series.json / series.md / README / CHANGELOG 四处；四处已按复算值回填并**把帧数复算式与数字写在一起**，容量单位统一为 MB）。<br>**评审五修**再收两条：[I-172](docs/.agents/issue.md)（`pipeline.py --series` 扇出丢弃子命令 flag——`--series X check --check-scenes` 里 argparse 解析了却没转发，五集全按窄检查跑完而汇总照样逐集打 ✅；改为 `sub_argv` 原样切片转发 + `GLOBAL_OPTS_WITH_VALUE` 防「系列 id 与子命令同名」切错位 + 判定行打出转发面，是 I-168「静默缩小检查面」的第四个面）；[I-173](docs/.agents/issue.md)（归档了 32 文件 / 15946 行上游 MIT 源码却没带许可声明——取证与再分发是同一动作的两个面，合规判据只挂在后一面上）。同轮订正三处文档漂移：`pipeline/README.md` 与知识索引的 check_series「五规则」抄件未随规则 6 更新、知识索引的新系列条目仍停在 1 集、`check_series.py` 规则 6 内一行注释把兜底门错指为「规则 4 的 theme.ts WARN」（实为 `verify_skeleton` 的 regioned 受门档）。

### Changed

- **`media/` 迁移为 `apps/negentropy-influence/`（分层布局）+ 公共层四项抽取**：子项目从仓库根迁入 `apps/` 约定位置，「机制」（`pipeline/`）与「内容」（`episodes/<slug>-video/`）边界显式化。迁移本身是 191 文件 R100 纯重命名（0 增 0 删），语义修复独立成提交。四项基建：
  ① **路径锚点抽取**（[paths.py](https://github.com/ThreeFish-AI/to-video/blob/main/pipeline/scripts/paths.py) + `.influence-root` 哨兵）：替换三处「数目录层数」的 `parents[N]`——迁移已实证其脆弱（错位后 tts.ref 解析失败、check_series 门静默失效、生物特征小样写错位置，三种失败**都不报错**）。`tts.ref` 与 `series.json` 的 `path` 同步改为**子项目根相对**（缓存摘要只含字节 sha1 不含路径，零句缓存失效）。
  ② **产物 ignore 通配化**（根 `.gitignore` 28 行→16 行）：迁移后实测 `voices/*.wav`、逐句 mp3、`.engine`、`*.wav` 全部会变为**可提交**（`check-added-large-files` 阈值 1024KB 拦不住 768KB 的声音样本）；通配到分集级同时修掉既存漏洞——**新集在补齐那 5 行之前完全没有覆盖**，新集清单第 3 步随之删除。
  ③ **[stages.toml](https://github.com/ThreeFish-AI/to-video/blob/main/pipeline/stages.toml) 九阶段唯一声明**：杀掉「散文/子命令/mermaid/路由表」四处分裂脑；序号↔文件号错位（⑥↔07、⑦↔06）显式化 + `test_stages.py` 执法；9 篇 H1 统一为 `# Stage <序号> <名字>`。
  ④ **`pipeline.toml` schema 与默认值层**（[config.py](https://github.com/ThreeFish-AI/to-video/blob/main/pipeline/scripts/config.py)）：每集 11 键收缩到 6 键（机制常数进代码、`episode.title` 删除、`engine` 留作策略声明、`server` 走环境变量）；**等价变换已证明**（解析填默认后全部 schema 键 4 集逐一相等）；修掉一个**静默跳过的门**（缺 toml 时时长预算退化为 [0,999]——现在点名 WARN）；`episode.slug` 从死数据升级为「与工程目录名一致」的身份校验（拦手抄来的陈旧 toml）；`doctor` 打印带来源标注的配置表。
  ⑤ **骨架模板三件套**（[templates/video-skeleton/](https://github.com/ThreeFish-AI/to-video/blob/main/pipeline/templates/video-skeleton/skeleton.toml)）：复制源头从「任一既有集」收敛为**命名模板**（scaffold.py 实例化 + verify_skeleton.py 按系列分组 md5 漂移门），把「改一处须同步」从纸面义务变成秒级判据——此前 391 行冻结基建有 4 个同权真理声明者且义务从未执行过（实测 Main.tsx/cards.tsx 均已漂移，3 处既存漂移登记在案）。README §四「复制适配不做共享包」的决策**不被推翻、而是被补完**（运行期仍是物理副本、仍 `--ignore-workspace` 独立可渲染）。
  ⑥ **`$I`/`$R`/`$P`/`$V` 路径变量约定 + skills 死链执法**：命令变量化，**位置字面量全仓只写在 `I=` 一行**、其余变量派生自它（定义只在 pipeline/README.md 一处，`test_docs_paths.py` 守围栏块/行内/脚本文件头三种形态）；散文链接保持相对路径（规则 5 执法）；`.agent/skills/science-video-pipeline` 路由壳的 13 条链接**此前完全无死链校验**，现入 `check_series` 受检面；4 集 README 的三种互不一致调用风格统一为 `./node_modules/.bin/` 直调。
  评审加固（同轮）：**锚点混用成门**——`$R + pipeline/voices/…` 这类「在任何 CWD 下都不成立」的命令一度散在 7 个文件里（不是 Markdown 链接，规则 5 看不到），样本路径统一走 `$V` 并加正控；**`[[drift]]` 豁免按指纹钉住**（不钉指纹 = 该文件此后永久免检，而 Main.tsx 每集都要动），偏离内容一变即报 `DRIFT-CHANGED`，且 I2 与 I1 共用逃逸口（否则单集系列登记后 `--strict` 永远红、登记者无路可走）；**模板 Main.tsx 的 regioned 区清空**（此前带着某一集的 7 条 `./scenes/*` import，新集开箱即 7 个 module-not-found；归一化恰好剥掉这两段，故清空不动任何既有集指纹）；**scaffold 占位符自身合规**（`ref_sha1` 11 位曾让新集连 Stage ③ `build` 都跑不起来——`load_config` 对每个子命令都以 `scope=None` 全节校验）；**`pipeline.py qa --video` 改为工程相对**（本入口以 `cwd=<工程>` 启动 qa_frames，`$P/out/…` 必落空——与直调 `qa_frames.py` 的写法**不可互抄**，两处均已成门）；**漂移正控迁到 tmp_path 镜像子项目**（此前直接改写受版本控制的已发布分集文件，Ctrl-C 即留脏、并行跑测试互踩；沿用 `test_check_series.py` 的 `.influence-root` 假子项目做法）。
  评审第三轮：**seeded↔frozen 接口成门**——模板 `theme.ts` 把 serif/sans/mono 拆进了独立的 `font` 导出，而 frozen 档的 `cards.tsx`/`Subtitle.tsx` 读的是 `theme.serif`/`theme.sans`，实测 scaffold 出的新集开箱即 6 个 TS2339；根因是「模板≡真集 ⟹ 真集 tsc 传递性验证模板」这条推理只覆盖**受门档位**，theme.ts 属 seeded、漂移门报 0 处也证明不了新集可编译，故补零依赖静态判据（frozen/regioned 组件读到的每个 `theme.X` 必须在 seed 的 `theme` 字面量内）；**位置字面量执法面扩到 `.py` 与各集 README**（`pipeline.py` 文件头曾写 `R=apps/…; P=apps/…` 把字面量复制两遍，而当时的定义检查只扫 `skills/*.md`；模板 README 亦曾内联一份、会随新集线性繁殖，且 `$P` 只在散文里、bash 块照抄即空串——现改为块内 `P=$I/episodes/{{SLUG}}`，与 4 集既有写法一致）；**默认值副本清零**（新增 `config.default()`；`check_script` 那份内联 `280` 是**可达**的第二事实源——`load(required=False)` 缺文件时不走 `resolve()`，`pipeline.py` 另有 6 处不可达重复，其中 `style` 的 `"sunny-steady"` 是 SCHEMA 里根本没有的凭空默认，一并删掉，改由 doctor 明说「未配置 tts.ref」而非把它报成「样本缺失」）。
  评审第四轮：**`overridable` 的覆写许可对 I2 同样生效**——I2 原先不看档位，「全系列都行使许可」即报 STALE，而**单集系列行使一次即是全系列**（claude-code-explained 今天就是），于是档位声明的「只报 INFO，不 FAIL」只在多集系列成立，还逼人为一次合法覆写去登记 `[[drift]]`；实测该集 `timing.json` 改一个 `sceneGapSec` 就让 `--strict` 由 0 变 1。**测试不再改动受版本控制的真集文件**——`test_missing_config_announces_skipped_gate` 曾删掉某集 `pipeline.toml` 再 `finally` 放回（Ctrl-C 即把该集**唯一的可执行参数源**留在删除态，正是第三轮已在 test_skeleton 修掉的同一模式），改用 conftest 本就无 toml 的临时工程夹具，并加**会话级快照守卫**（`episodes/` 树 138 文件 / 3 ms，mtime 参与比对 ⇒「删掉再原样写回」也会红）；**刻意不用静态扫描**——原违规的路径构造与 `unlink()` 分处两行，单行正则必漏，而漏报的门等于没门（本轮初稿写过这样一个门，自查时废弃）。**子命令清单三份抄件成门**：`stages` 上线时 `pipeline.py` 文件头 / `pipeline/README.md` / 子项目 README 三处**全部**漏更（此前守卫只查 `stages.toml`→parser 单向，看不见反向缺口），现按 argparse 真实注册表逐项对齐。另修三处失实文档：`scaffold.py` 文件头称「`check_series.py` 会对漏登记大声 FAIL」（实际它只遍历 series.json、看不见孤儿目录，与本文件 step 6 及 README 自相矛盾）、`skeleton.toml` 的「11 个 frozen 全部单哈希」（实为 14 个且 `cards.tsx` 有一条已登记偏离——结论不变，但判据应是「无**跨系列**偏离」）、两集 README 步骤 3 残留的 `pnpm dev`（同一代码块的步骤 4/6 已改 `.bin` 直调）。另补一个 ignore 缺口：本子项目 `pyproject.toml` 刻意无 `[project]`，但 uv 没有「拒绝成为项目」的开关——漏打 `--no-project` 的一次 `uv run` 就会当场生成 `uv.lock`（`.venv/` 有通用规则兜着，锁文件没有），留下一个**可提交**且与「不参与任何 uv workspace」声明相悖的产物（评审期实测触发过一次）；拦法**必须逐路径锚定**，裸 `uv.lock` 规则会连兄弟子项目（negentropy / negentropy-perceives / cognizes）受版本控制的依赖 SSOT 一起吞掉，故判据做成**双向**的（本条命中 + 兄弟三份不被误伤，两个方向各有正控）。
  评审第五轮：**「节应为表」这条 FAIL 也纳入 `scope`**——它此前无条件进 `fails`，于是把 `tts` 写成标量就能让 `check_script.py`（scope={"narration"}）以 1 退出：④⑤ 内容门因为一个**它不消费的节**而拒绝检查分镜覆盖性，正是 scope 机制要挡住的形态（必填性与取值域那两半早已按 scope 分流，结构病漏了）；越界者**降为 WARN 而非丢弃**（畸形节对谁都值得知道，只是不该替别人拦门），编排器 `scope=None` 的硬失败行为逐字不变。另修一处失实声明：`episode.slug` 的说明写「且能在 series.json 中命中」，而 `validate()` 只比目录名、本模块全程不读 series.json（同一措辞还出现在 `pipeline/README.md` 字段表标为「跨源身份校验」与本条目 ④）——登记校验实际归 `verify_skeleton.py` 的孤儿警告（**非阻塞**，`--strict` 也不失败），故把声明收敛到实际执法范围，执法落点只留一个；判据钉在**导入面**而非源码 grep：「series.json」这几个字如今正出现在 `validate()` 的注释里（声明它刻意不做这件事），grep 会两边同时为真、当场假通过（同第三轮 theme 判据的翻车模式，本轮初稿即栽在这里、被负控抓住），真要在门内读它必须新增 `json`/`paths` 之一的导入。并校正 `config.py` 内注的一处**同分支自相矛盾**（称「现行脚手架恰恰就是 cp -r」，而同一分支已把它换成 `scaffold.py` 模板渲染——`cp -r` 老路仍走得通、现存四集即如此，校验价值不变但表述须与本分支一致）。三条新门各配负控：撤掉 scope 分流→旧码泄漏 FAIL 必红、注入 `json` 导入必红、注入「未登记即 FAIL」→行为判据必红。
  测试全绿（每条新守卫均做正控：注入漂移必红、还原转绿——第三轮的 theme 判据首版曾因未先切出 `theme` 字面量而假通过，被正控当场抓住；第四轮三条新门逐条撤掉修复复验必红）；4 集内容门/主题对比度与迁移前基线逐项一致；`pnpm ls -r` 仍恰 5 项目、根 lockfile 零变更、4 集 `tsc --noEmit` 全过、全仓 `media/` 引用归零（`--text --hidden --no-ignore` 三旗扫描）。⚠️ 各兄弟 worktree 的 gitignored TTS 产物**留在旧路径**（2026-08-22 实测：`philadelphia-v2` 170 mp3 + 2 mp4 + 1 wav、`curitiba-v2` 1 wav；原清单里的 `canberra`（187 mp3）该 worktree 已不存在，故总量由 357 修正为 170 mp3）。搬迁 runbook 见 [PR #1111](https://github.com/ThreeFish-AI/negentropy/pull/1111) 正文，**前提是该 worktree 已拿到该变更**（`apps/negentropy-influence/episodes/` 存在）——三者当时**无一满足**，且 `philadelphia-v2` 还在 `media/` 内有进行中工作（其 `pipeline.py` 仍是 `parents[2]` 旧锚点），此刻搬迁会让它的 `tts.py` 丢缓存而整集重合成。故须待各 worktree 更新分支后再逐个执行；全程禁 `git clean -xdf`。
- **收敛 `Main.tsx` 的两条骨架漂移登记（逃逸口用完即收）**：漂移门上线时，`self-improving-agents-video` 与 `self-evolving-coding-agents-video` 的 `Main.tsx` 落后于模板一处注释扩写与换行调整，当时**刻意只登记不收敛**（要动两个已发布集，属独立决策）。现对齐到模板并删除那两条 `[[drift]]`，登记表由 3 条降为 1 条（仅剩 `cards.tsx` 的 `ChapterCard`）。**零行为变化、两集无需重渲**：归一化 diff 证明差异仅为注释文字与 JSX 属性折行，`<SceneFade>` 的 `durationInFrames`/`fadeIn`/`fadeOut` 三个表达式逐字相同；两集 `tsc --noEmit` 退出 0。收敛的意义在登记表本身——逃逸口不回收，它就会从「当前合法偏离的完整枚举」退化成「历史遗留清单」，而后者没人敢清、等于门被慢性关掉。负控：只删登记不改文件 → 门报 2 处 DRIFT 并退出 1（证明这次删除是被文件收敛**挣来的**，不是把判据放宽）。

### Added

- **新系列「Claude Code 通俗全解」首集 + 管线多系列化与 B 型信源取证基建**：新增 《拆开 Claude Code：让 AI 动手的四层机制》（`apps/negentropy-influence/episodes/claude-code-explained/claude-code-explained/README.md`，已随旧系列 2026-11-10 退役移除）（陶土橙 `#D97757` 内核 / 石青 `#64C4C0` 外挂机制 / 警示红 `#EF6461` 拒绝闸门，三色对 `#0E1116` 实测 6.06 / 9.18 / 6.00 : 1；170 句 4048 字 7 幕 39 镜；配音 `sunny-steady` + `me-bright.wav`），选题为开源课程 [Learn Claude Code](https://learn.shareai.run/zh/s01/) 的工具与执行四章（s01 Agent Loop / s02 Tool Use / s03 Permission / s04 Hooks）。为此做三件基建：
  ① **`apps/negentropy-influence/series.json` 多系列化**：顶层由单 `series` 对象改为 `seriesList[]`，`check_series.py` 相应分层——**反串线规则（1）跨系列全局生效**（两系列口播互不引用），**顺序类规则（2/3/4）按系列内判定**（`episode` 的 `1..N` 连续性只在系列内成立，slug 仍全局唯一）；`test_check_series.py` 增 6 例多系列语义用例（各系列各有第 1 集不误报、跨系列标题不比顺序、跨系列反串线仍 FAIL、跨系列 slug 重复 FAIL）。
  ② **Stage ① 泛化为两类信源**：`skills/01-paper-extraction.md` → [`01-source-extraction.md`](https://github.com/ThreeFish-AI/to-video/blob/main/pipeline/skills/01-source-extraction.md)，A 型论文正文原样保留，新增 **B 型（文档/代码/课程站点）** 大节——双轨取证（仓库 @ **固定 commit** + 站点正文）、**证据三级**（一级仓库实测可断言 / 二级站点正文 / 三级「他人对闭源产品源码的分析」**必须带归属句**，不得说成产品既成事实）、数字纪律（口径须可复算、复算不出就只说趋势、活数据不进口播）、二次信源分歧清单必备。配套新工具 [`source_ledger.py`](https://github.com/ThreeFish-AI/to-video/blob/main/pipeline/scripts/source_ledger.py)（fetch/list/verify，仿 `refs.py` 的清单+指纹设计；`repo` 类校验 `--pinned-ref` 出现在 URL 中且 raw 指纹漂移即 FAIL，`site` 类只比**剥标签归一后的正文**指纹、漂移报 WARN——构建产物哈希天天变，比 raw 毫无信噪比）+ `test_source_ledger.py` 11 例；`apps/negentropy-influence/pipeline/tests/` 由 46 → **130 项**全绿（含合并 #1109 带入的 pron_marks / prospect_ref / tts_bench / digest 参数化用例）。
  ③ **两条实测口径沉淀**：`skills/02` 写明 **`chars_per_min = 280` 不是纯语速而是含停顿的等效口径**（EP1 实测纯语速 301 字/分 + 停顿开销 68 s，两者抵消使「字数 ÷ 280」对全片时长误差仅 1%），并给出推论「**字数是硬约束，句数不是**」（本集实测：263 句合并到 229 句，字数只从 5054 掉到 4909，时长几乎没动——压时长必须真删内容）；`skills/06` 新增**可复用视觉母题库**（终端打字 / 恒定视觉锚 / 字典分发表 / 闸门路由 / 插槽注册板 / 反枚举并列项）并显式化一条此前隐含的边界：**A 档冻结清单的同步义务限于同系列内**，新系列首集建立自己的基线（否则「复制不共享」的隔离初衷会被跨系列同步义务反向击穿）。
  内容侧的两处校准值得单列：课程站点标注的章节行数（102/135/180/232）在固定提交上**用任何口径都复算不出**（s04 声称 232 而实测非空仅 213），判定为早期提交遗留值 → 口播只说趋势、画面给实测值 + 口径 + 取数日期；课程反复说的「循环里只改了一行」经逐章 diff 实测**只在 s02 成立**（s03 是插入 5 行门、s04 另长出 Stop 钩子续跑分支），故口播改用更准也更有力的口径——「**骨架四章一字未改，变的只有『执行』那一步怎么写**」（实测支撑：程序总行 141 → 255 增 81%，而 `agent_loop` 恒在 20–28 行）。另实测确认 pnpm ≥ 11 的 `ERR_PNPM_IGNORED_BUILDS: esbuild`（I-076）**对本工程无害**——平台二进制是 optionalDependency、不依赖 postinstall，旧写法下 `remotion bundle` 端到端通过，故刻意不改 A 档冻结文件去消音。
- **科普视频公共管线基建升级**：`pipeline.py` 单入口编排（status/doctor/build/check/tts/captions/render/qa/all/clean-samples，阶段契约与派生式新鲜度——零状态文件防第二事实源）+ 每集 `pipeline.toml` 声明式配置（可执行参数不再散落 README，治 I-161 类漂移）+ `timing.json` 时序常数 SSOT（timing.ts 同步 import、Python 侧 timeline.py 共读，双语言镜像漂移结构性消灭）+ 七件新工具：`check_script`（④⑤门：分镜覆盖性/时长预算双口径/淡入不变式/--check-scenes 分镜↔代码互比——当场抓出两集既存分镜漂移）、`check_series`（系列顺序五规则执法 [series.json](apps/negentropy-influence/series.json)，自身标题排除使纯 grep 不可能做到的反串线 lint 成为可能）、`captions`（srt/vtt，cue 终点不含停顿）、`qa_frames --check/--check-theme`（黑帧/字幕带侵入[连通亮段法]/冻帧/字幕缺失 + WCAG 对比度）、`paper_extract`（Stage ① 取证五子命令）、`refs.py` + `voices/refs.toml`（参考样本指纹清单，只存哈希不存音频）、`tts.py --expect-ref-sha1` 指纹硬校验与 `.engine` 音色签名护栏 + `--allow-voice-switch` 显式放行（I-163 的拦截层）；`apps/negentropy-influence/pipeline/tests/` 45 项（digest 黄金哈希守「缓存零失效」）全绿 2s；pre-commit ruff 扩至 `^apps/negentropy-influence/pipeline/`；技能规格补齐 skills/07–09 并挂载路由型真 Skill [.agent/skills/science-video-pipeline](https://github.com/ThreeFish-AI/to-video/blob/main/SKILL.md)（零正文复制）。
- **系列发布顺序 SSOT 与 Remotion 最佳实践三集落地**：新增 `apps/negentropy-influence/series.json`/`series.md`（三集顺序 + 「序号不进口播」系列纪律——发布顺序变更的 TTS 代价恒为零）；`@remotion/media` `<Audio>`（丢外层 Sequence + premountFor，渲染期自动关闭的事实写入注释）、`fitText` 字幕真实测量（替代手写 CJK 宽度估算与魔法阈值）、`SceneFade` 幕间呼吸淡入淡出（不用 TransitionSeries 的根因记录在案：Σ序列−Σ转场与绝对定位音频层不兼容）、`remotion.config.ts` 交付硬化（h264/crf18/yuv420p/aac192K/enforceAudioTrack；显式不设 concurrency——机器属性）；冻结文件三集 md5 唯一、根 lockfile 零变更；EP2/EP3 只同步不重渲（series.json status 标注窗口期）。

- **声音克隆试听闭环：单句小样 + 情感三来源 + 样本选段勘探 + `sunny` 明快阳光预设**：此前管线只有工程级入口 `tts.py`（强依赖 `narration.json`），选样本/选风格却要等 2.5–3.5 小时的整集合成——新增 [`scripts/tts_sample.py`](https://github.com/ThreeFish-AI/to-video/blob/main/pipeline/scripts/tts_sample.py) 直调服务合成单句（`--style` / `--all-styles` 全预设 A/B / `--dry-run` 秒级核参 / `--label` 横向对比 / `--play` 顺序试听），复用 `tts.py` 的风格预设与文本预处理故与成片同路径，单档暖机后约 20 秒。针对「五档预设都不够自然」的实测复盘，定位两个根因并各给工具：①**样本定基线**——新增 [`scripts/prospect_ref.py`](https://github.com/ThreeFish-AI/to-video/blob/main/pipeline/scripts/prospect_ref.py) 按 F0 中位/四分位距/音节率/谱质心筛「更亮更轻快」的候选起点（成片原用样本综合分仅 157/275，换段即让克隆音高 +12~16%、起伏 +25~40%）；②**注入越多越假**——由上游混合式 `emovec = Σ(wᵢ·基向量ᵢ) + (1 − Σwᵢ)·参考音频情感` 推出「Σw 就是合成情感挤掉真实语调的比例」，故新增两条自然通路：`--emo-ref`（音色取 A、语调迁移自 B，零向量注入）与 `--emo-text`（QwenEmotion 把「轻快爽朗、自信阳光」转向量，按 ≤0.8 等比缩放并经 `X-Emo-Vector` 回显供固化），服务端新增 `--use-qwen-emo` 与 `/health.supports_emo_text`、对三来源显式互斥报错（上游对「向量+情感音频」是静默丢弃音频）。经 41 个候选小样试听定档 **`sunny`（明快阳光：happy 主载方向 + 有效注入 0.35 + df 0.95，配 `voices/me-bright.wav`）** 取代 `passionate` 成为科普长视频推荐位；并新增其定稿档 **`sunny-steady`（明快稳健）**——同方向同强度同语速、只把束宽提到 3，实测语调起伏 48.4 → 40–44 而亮度不掉（谱质心 1245 → 1214–1223），是唯一"不牺牲明快度就让语气更可信"的旋钮，代价是单句墙钟 20–35 秒 → 56–131 秒（整集 8–10 小时）。并配套 **`--steady` 混合档**（整集跑低束宽、仅冷开场/金句按 `--steady 'P0,p3-25b,p5-*'` 升到 3 束；选择器支持幕名/句 id/前缀通配，任一项匹配不到句子即报错以防拼错后静默降级）与 **`--plan` 排期预演**（纯本地算摘要，输出各束宽待合成/已缓存句数与长跑折算估时）——189 句一集实测：纯 sunny 2.9 h、升 5 句 3.1 h（+7%）、升 20 句 3.6 h（+24%）、整集升档 9.9 h（+241%），即每升 1 句约 +2.2 分钟。为此把**束宽提升为预设的一部分**（`STYLE_PRESETS` 可选键 `beams`，缺省 1；`--num-beams` 显式给值优先，其 argparse 默认值改为 `None` 以区分"没给"与"给了 1"），`--list-styles` 增列"有效注入/束宽"。[VOICE-CLONING.md](https://github.com/ThreeFish-AI/to-video/blob/main/pipeline/VOICE-CLONING.md) 同步扩写：§三 增 3.3「样本决定基线」实测表、§四 增「情感三来源」对照与强度调参带（0.3–0.45 为自然平衡带）、§五 拆 5.1 小样试听/5.2 全量/5.3 重渲染并附纯 `curl` 直调、§六 摘要公式补 `|emoref=` / `|emotext=` 可选后缀（对已上线三集 189 句逐句核对摘要 100% 不变，存量缓存零失效）。
- **自进化系列三集科普视频内容升级与本人音色克隆配音**：三集（[《上线之后，AI 才开始上学》](apps/negentropy-influence/episodes/self-evolution/experience-era-agents/README.md) v2 / [《AI 如何自己变强？》](apps/negentropy-influence/episodes/self-evolution/self-improving-agents/README.md) v3 / [《会写代码的 AI，开始给自己写代码》](apps/negentropy-influence/episodes/self-evolution/self-evolving-coding-agents/README.md) v3，发布顺序见 [series.json](apps/negentropy-influence/series.json)）统一换用本人音色克隆配音（IndexTTS-2.5 `passionate` 激情风格，me-1.wav 样本经 RMS 预筛裁剪）；源论文第二遍重读校准（三集全部断言零事实漂移）+ 官方工程站点信源补充（self-improving 312 条收录统计/九篇敲门砖→P5 活地图+卡片墙镜；experience-era 经验编译器闭环/Gen3 适应面语义/SIP-Bench 四指标/111 篇×9 章→6-B2 闭环复盘+6-F 清单卡镜——该 111 为未水合占位读数，后经 v3 重校准为数据文件口径 331/9，见 issue.md I-162；self-evolving-coding 无站点，SICA 三选择信号+Table 2 斜线规律两句锚定）；每集新增 `research/upgrade-2026-08.md` 审计文档（校准审计表+句级 delta+双重校验 delta RISKY/REWRITE=0+G2 验证记录）；动画增强（计数器滚动/环形图合拢/双色分拣重排/青紫双速差流光/斜线光带扫掠/检查点卡+四仪表/数值轨迹雷达/流光巡游，全部 skill-06 四红线合规）。
- **科普视频管线新增「激情」配音风格预设与官方工程站点信源补充规范**：`apps/negentropy-influence/pipeline/scripts/tts.py` 的 IndexTTS 风格预设表新增 `passionate`（充满激情与轻快：happy 0.70 主载高唤醒正价 + surprised 0.20 跳跃感 + calm 0.10 锚定咬字，有效和 1.00×0.7=0.70 ≤ 0.8 上限，语速 0.97 护密集技术句清晰度），`--list-styles` 与 [VOICE-CLONING.md](https://github.com/ThreeFish-AI/to-video/blob/main/pipeline/VOICE-CLONING.md) §四 同步收录并给出科普长视频推荐位；[skills/01-source-extraction.md](https://github.com/ThreeFish-AI/to-video/blob/main/pipeline/skills/01-source-extraction.md)（原 `01-paper-extraction.md`，2026-08 泛化为两类信源时更名）扩展「官方工程站点信源补充」纪律——只收事实性内容、逐字引用+URL+访问日期、落 `paper-notes.md` 末尾独立「信源补充」大节并与论文正文物理隔离、严禁下载/嵌入站点图片（概念转文字规格供 Remotion 代码动画重建）、站点信源单集专属不跨集。
- **IndexTTS 推理束搜索宽度旋钮（`--num-beams`，长跑提速主开关）**：服务端 `tts_server.py` 请求模型与推理透传 num_beams（1–5），客户端 `tts.py` 新增 `--num-beams`（默认 1）；根因为 MPS fp32 实测每句墙钟 RTF 40–58（上游库内部 num_beams=3 使 GPT 段耗时按束宽线性放大），降为 1 束后 RTF≈12–15（采样生成下听感差异可忽略）；[VOICE-CLONING.md](https://github.com/ThreeFish-AI/to-video/blob/main/pipeline/VOICE-CLONING.md) §4.3b 沉淀实测数据并修正原「每句 5–30 秒」的失实估计（整集实际数小时，需 nohup 后台+断点续跑）。

- **《上线之后，AI 才开始上学》v3 重制交付（系列第一集）**：源论文第三遍重读校准（7 个按幕并行代理逐句审计，`paper_extract.py` 逐条取证）**确证并修复 3 处事实错误**——p0-01 Sutton 机构归属、p1-10「便宜一万倍」（论文全文无任何倍数，三查零命中）、p6-13a/b 站点「111 篇」（未水合 HTML 占位符，真实 331 篇/九章，见 I-162）；**5 处口径深化**——P3 补 Figure 8 二维地图（regime 是行×列分组，1↔2 分界是「改什么」）、P5 补第四类威胁与「对齐漂移」统摄透镜、环境天花板三轴、SIP-Bench 三分带（replay/adapt/held-out）、§10.2 晋升判准缺失（快慢双路之间的开关没有判准，本轮最高价值新增）。逐字稿 187 句（25 改写 + 8 新增，其余 154 句字节不变）；6 个新动画组件（VerificationBedrock/ThreeCurves/DriftLens/PromotionGate/EnvCeiling 三轴/Fig8 格阵 underlay）；**全片换用 `sunny-steady` 本人音色克隆重配**（me-bright.wav 一次命中 sha1 门，8 句领航形态试听通过），成片 14:01 · 1080p30 · h264/aac；质量门全绿（内容门 FAIL0/WARN0、系列一致性 FAIL0、抽帧体检 FAIL0、主题对比度 FAIL0）。

### Fixed

- **`cli.sh restart` Phase 3 报 `PostgreSQL 未运行` 直接中止**：`postgresql@16` 非正常退出后数据目录残留 `postmaster.pid`（其 PID 被 OS 回收复用为他进程，本例为 WebKit），brew launchd 反复重试撞 `FATAL: lock file "postmaster.pid" already exists` → 服务进入 `error` 态，而 Phase 3（`cli.sh`）原先仅 `pg_isready -h localhost -p 5432` 探测一次、未运行即 `exit 1`，无自愈、不区分 PG 版本。根因实证：残留 pid 记录 PID `4174` 实为 `com.apple.WebKit.WebContent`（非 postgres），`/opt/homebrew/var/log/postgresql@16.log` 尾部 60+ 条同款 FATAL。修复：新增 `_ensure_postgres` 自愈链——解析 Homebrew formula（默认 `postgresql@16` 对齐 CI `pgvector:pg16`，按 `@16→@17→@18→postgresql` 探测，可 `NEGENTROPY_PG_FORMULA` 覆盖）→ `_clean_stale_pg_pid` 仅当 PID 已死或存活但非 postgres 进程时清理残留锁 → `brew services restart`（覆盖 error/已加载态，start 兜底）→ `_wait_pg_ready` 壁钟轮询就绪（默认 30s，`NEGENTROPY_PG_READY_TIMEOUT` 覆盖）；全失败才报错并附诊断（`brew services list` / 日志路径 / 版本核对）。无 `pg_isready` 时保留原「不探测、退由 alembic 校验」行为（最小干预）。新增 `scripts/tests/test_pg_selfheal.sh` 函数级回归测试（9 用例全通过）。本次即时清理 `@16` 残留锁并 restart 恢复，`SELECT version()` 核对为 16.14。防范：本机共存 PG@16/17/18，5432 易错位——残留 `postmaster.pid` 致 brew `error` 态是可复用判据，优先核 `ps comm` 而非 `kill -0`（后者对 OS 回收复用的 PID 误判存活）。
- **Plan Review 人机交互断链根治 + 一核五翼 Faculty 真实答问（实证 Routine 77c8a8b6）**：巡检 Routine 的 Plan Review 回路断裂——CC 经 `AskUserQuestion` 提交方案后收到 `<error>Answer questions?</error>`、困惑重试空耗 turns，NegentropyEngine（元神）的 refine 反馈虽产出（事件流可见 3 次 `plan_review`）却从未送达 CC。根因：`orchestrator._build_config` 的 unified plan 段仅在 `plan_review_via_hook=True` 时挂 PreToolUse 钩子，而巡检默认 `False` → 回退到 reader clean stdin 路径，但 headless `claude -p` 下 `AskUserQuestion` 的 stdin tool_result **从始无效**（I-123 实验结论）；历史注释「clean stdin 经 19 例 ExitPlanMode 应答证明可用」混淆了 ExitPlanMode（stdin 可用）与 AskUserQuestion（stdin 无效，而 PLAN prompt 恰约束 CC 用后者提交）。**修复（PR 2a）**：unified plan 段**无条件挂 PreToolUse 钩子**（不再受 per-routine `via_hook` 控制——plan 段评审是引擎核心机制、headless 下唯有钩子可工作），并强制 `plan_config.auto_answer_context.plan_review_via_hook=True` 令 reader 跳过失效 stdin；修正 `orchestrator`/`patrol_prompt` 的错误注释。refine 反馈经钩子 `deny+reason` 同轮回灌 CC，CC 据此修订重提或按 approve 结束本轮。**FacultyBridge 真实答问（PR 2b）**：`_auto_answer_question`（INJECT-4）开启 `faculty_bridge_enabled` 时经 ADK Runner 同步调用**真实本心（Internalization）Faculty** 产出答复，失败/超时降级 litellm（与 INJECT-2 Plan 审 / INJECT-5 评估的元神调用同范式）。INJECT-3 门控为确定性子进程执行、无 LLM 接缝，保留 `action`（妙手）归因不强插 Faculty（最小干预）。
- **`cli.sh restart` 报 `Can't locate revision identified by '0078'`**：共享 `negentropy` dev DB 的 `alembic_version` 被超前 stamp 到 `0078`（`routine_iteration_events.agent_role` 列），但 `cli.sh` 从部署分支 `feature/1.x.x`（迁移树 head 仅到 `0077`）跑 alembic 时无法在自身树中定位 `0078`。根因是工作区（带未合并 PR #1013 的 migration 0078）曾以无效 env override 跑 alembic roundtrip——`NE_DATABASE__NAME` 并非 `DatabaseSettings` 真实字段，未重定向到临时库、实际落到共享 `negentropy` DB。修复：从工作区执行 `0078` 的 `downgrade()`（drop 空 `agent_role` 列，核查 113550 行该列 0 非空、零数据损失）realign DB 到 `0077`，与部署分支 head 对齐；前向安全已验证（`0077→0078` 幂等重应用，PR #1013 合并后自动复用）。防范：迁移测试须用真实 settings 字段或独立 DSN 重定向，勿依赖未映射的 env key。
- **修复 7 处文档死链**：三集 README 的 `../../pipeline/VOICE-CLONING.md` 实际解析到仓库根（正确为 `../pipeline`）、`apps/negentropy-influence/pipeline/README.md` 与 `docs/.agents/knowledge-map.md` 的 video-package 残留（commit f7d72814 漏改）、skills/03 模板占位链接。
- **修复两集分镜表既存漂移**（check_script 新门禁首个实证）：EP1 的 0-D 区间与 P2 镜号字母错位（qa_frames 镜号核对对 P2 失真）；EP2 的 7 句失覆盖与 2-B/2-D/2-H 三镜未随代码拆行。

### Changed

- **Wiki 发布入口一体化 + 双目标发布**：`/knowledge/wiki` 工具栏的「从 Catalog 同步」「同步并发布」「仅发布」收敛为单一 **「发布」** 按钮（选 Catalog 节点 → 同步 → 发布），并新增**发布目标选择器**：
  - **测试环境**：后端 spawn `scripts/build-wiki-local.sh`（导出 `content/` + `next build` 重建本地 `:3092`）。
  - **生产环境**：spawn `scripts/publish-wiki-pages.sh` 推送到 [`threefish-ai.github.io`](https://github.com/ThreeFish-AI/threefish-ai.github.io) `master` 分支，直接更新 [https://threefish-ai.github.io/](https://threefish-ai.github.io/)；`gh auth token` 可用即零配置，生产目标经 destructive 二次确认（不可逆）。
  - `POST /wiki/publications/{pub_id}/publish` 新增可选请求体 `{ target: "local" | "production" }`（缺省 `local`）；响应回填 `target` / `site_url`。

### Agent 基础设施系列科普视频第 1 集《经验淬炼成手册：Agent 的轻量蒸馏与按需装配》（agent-skills-video）

- 基于 [Agent Skills 开放规范精读](docs/research/agent-infra/230-agent-skills-standard.md)（090 @ 80b456fb）与上游 agentskills/agentskills @ 69ef37e9 制作：15:24.97（27749 帧 @30fps），200 句/4294 字；新建 doc 型系列 `agent-infra`（归档子目录 ~/Documents/video/agent-infra/）
- 七幕以「公司手册柜」单一剧场贯穿：淬炼（上游 best-practices / evaluating-skills 新取证）→ 一格一本 → 按需装配（原型账本 2321 vs 39222）→ 书脊路由 → 四次拆解实验 → 规范边界；「轻量蒸馏」全片带「不改模型本身」约束句，091 本仓映射不进正片
- archify 12 图/58 章/49 cue（复用 090 配图 2 张 + 新作 10 张，四件套入 `docs/assets/{mermaid,architecture}/agent-infra/`）；Stage ④ 双重校验 23+21 条 REWRITE 全落地
- 草渲全片亮度扫描抓出 P6 整幕渐黑提前（`useFadeOut` 挂在整幕却用末 beat 时长）与三处空窗，修复后终渲 beat-heads/尾幕 FAIL 0；TTS 两次 MPS OOM 经自愈续跑脚本无损补齐


### 自进化系列科普视频第 4 集《翻旧账不花钱：AI 在梦里改章程》（dream-rsi-video）

- 基于 Dream-RSI 论文精读（arXiv:2609.14858，144 号笔记）制作：10:30.87（18926 帧 @30fps），120 句/2989 字
- self-evolution 系列首个 archify 混合形态分集：16 图/61 章/50 cue（复用 144 配图 2 张 + 新作 14 张，四件套入 docs/assets）
- 口播纪律：162× 口径警示句、D4 排名反转（0.76→0.86 反超 0.85）、附录 B.2 实现口径分裂全部带锚；145 映射不进正片
- v2 增量（2026-09-23）：同步 to-video 模板「顶部章节进度条分代」——`Main.tsx` 挂载 + frozen `ChapterProgress.tsx` + `build` 派生 `chapters.json`（七幕标签），骨架漂移门未登记漂移 2→0，换段帧前后对照像素级对账通过；成片归档 `~/Documents/video/self-evolution/`

- **新增 Agent Skills 开放规范精读与机制映射（`docs/research/agent-infra/` 090-091 + 最小原型）**：以 [agentskills.io 规范](https://agentskills.io/specification) 与 [agentskills/agentskills](https://github.com/agentskills/agentskills)（固定提交 `69ef37e9`）为信源的导师式精读。[090 精读笔记](docs/research/agent-infra/230-agent-skills-standard.md) 解剖目录即技能包、name = 目录名借文件系统唯一性、description 独扛触发、三级渐进披露的上下文成本结构，列出规范 ↔ skills-ref 参考实现 13 处分歧（6 处以固定提交真实 skills-ref 复现：值内 `---` 截断 YAML、`to-prompt` 遇坏文件整体失败、未知字段两命令口径相反等），含运行相/作者相两张 archify 管线图（`docs/assets/{mermaid,architecture}/agent-infra/`，新分类）与双 Agent 费曼考评实录；最小原型 [agent_skills_lab.py](docs/research/agent-infra/assets/agent_skills_lab.py)（纯标准库，`--selftest` 秒级、`--break B1..B5` 五次破坏性实验、`--audit-repo` 只读审计本仓 `.agent/skills`）。[091 映射报告](docs/research/mapping-negentropy.md) 对照本仓三套 skill 载体 13 条机制（✅3 · 🔶9 · ⏸1）：头号发现为 Layer 1 目录指示调用的 `expand_skill` 从未挂载到任何 Agent，连带 Skill 进化 R6-b 在线 canary 门恒被跳过（[I-194](docs/.agents/issue.md)）；同步在 [Skills 设计](docs/concepts/design/skills.md) 与 [172](docs/research/agent-harness/172-claude-code-planning-coordination.md) 加校正指针（只分析不改码）。
- **新增《AI Native 研发范式实践手册》精读与机制映射（`docs/research/agent-harness/` 180-181 + 最小原型）**：以阿里巴巴《AI Native 研发范式实践手册》（2026-09，68 页，文字为矢量轮廓，逐页渲染读图取证）为信源的导师式精读。[180 精读笔记](docs/research/agent-harness/180-ai-native-handbook.md) 按用户约束压到 ≤2000 字（实测 1915 字）：全貌因果链、五条底层规律、两个核心争议、批判性边界五条与双 Agent 费曼考评实录（Q2 方案混淆 / Q3 漏时效 → 补课 → 变式复考全绿），含两张 archify 管线图（`docs/assets/{mermaid,architecture}/agent-harness/ai-native--*`）。[181 映射报告](docs/research/mapping-negentropy.md) 十七条对照本仓（✅8/🔶3/⏸6）：做 = Judge 推断 verdict 加 `verdict_inferred` 审计标记、写 = ToolStatsDaily 低成功率能力清单，凭据边界 / Challenge / 生产门控绑定触发条件暂缓，#17 危险命令硬拦截与既定「CC 最大权限、workspace 机制约束」取舍（PR #998）一致。配套原型 [ai_native_lab.py](docs/research/agent-harness/assets/ai_native_lab.py) 六次破坏性实验 + X1 度量示例 SQL 口径复现。
- **新增 Dream-RSI 论文精读与机制映射（`docs/research/self-evolution/` 144-145 + 最小原型）**：以 [arXiv:2609.14858](https://arxiv.org/abs/2609.14858)（Dream-RSI: Recursive Self-Improvement through Evolving Worlds，UMD/Google DeepMind）一手材料为信源的导师式精读。核心机制：把累积发现历史（发现树）当**重放模拟器**、离线「做梦」（确定性重放：非根→唯一记录子节点、根→最早未揭示）近零成本评估探索策略、重放目标 V 三分量（质量−成本+并行度）、argmax 候选含当前策略防回退（V\*≥V⁰）、只改策略代码不动底座。[144 精读笔记](docs/research/self-evolution/144-dream-rsi.md) 含两相循环/重放模拟器两张 archify 管线图（`docs/assets/{mermaid,architecture}/self-evolution/`，validate 0/0 + visual-check 四视口全过，资产管线范围首纳 self-evolution 分部）、双 Agent 费曼考评对抗实录（三维盲答→四类缺陷诊断→同构变式复考全绿）与批判性边界五条（重放-在线相关性零消融/做梦自身成本不计账/正文 Eq.1 与附录 B.2 评估口径分裂/增益不一致无方差报告/realized-space 保真度缺口无定量刻画）。[145 映射报告](docs/research/mapping-negentropy.md) 六条对照本仓：M3 候选包含保证与 M5 策略层冻结已同构、M2 与 140 号 Judge 锚定支柱同向（论文为其更强形式）、M1 重放模拟器 YAGNI 暂缓并绑定三触发条件、M6 对 Reflexion/reflections/patrol 注入的 over-constrain 边界警示（§5.1 实证）。配套最小原型 [dream_rsi_lab.py](docs/research/self-evolution/assets/dream_rsi_lab.py)（纯标准库 489 行、确定性、`--selftest` 秒级）与**五次破坏性实验**——其中 D4「重放越权跳读最优记录后代」实测让最弱策略评估分 0.76→0.86 反超真正最优的 0.852（排名反转，重放 grounded 价值的直接证明），D4 初版纸面预期与实测不符按实测修正的插曲本身入笔记为纪律案例。
- **新增研究分部 `docs/research/agent-harness/`（Agent Harness 工程，六篇 + 最小原型）**：以 Learn Claude Code 课程站点修订与 [shareAI-lab/learn-claude-code](https://github.com/shareAI-lab/learn-claude-code) 仓库 main 整合版（MIT，钉 `f9e8b280`）双轨一手材料为信源，按**执行 → 规划 → 记忆 → 时机 → 协作**五层做跨层精读（[总览](docs/research/agent-harness/170-claude-code-harness-overview.md) + 五章）。净增量三块：① **main 轨视频未取材的两章**（`s16_workflow_runtime` 全仓唯一的事件循环扇出并发——`parallel` 有屏障 vs `pipeline` 无屏障、journal 幂等续跑、token 预算与 agent 上限双熔断；`s17_goal_loop` 无工具评估器 + 停止钩子决策机 + 显式防注入），本分部是其唯一事实源；② **随笔记入库的最小原型** `cc_harness_lab.py`（纯标准库、确定性、`--selftest` 秒级）与**六次破坏性实验**——其中 D2/D6 补上材料「只有论证没有实验」的缺口，实测得出压缩顺序与「未读结果不许动」是**两道独立保险**（单拆其一无可观测损失、同拆才出现原文永久丢失），并暴露占位符不幂等导致的指针二次丢失；③ 跨章级**文档—实现不一致清单**与仓内旧课轨章号导航警示（本仓 025 记忆系统 §2.5 与 `context_assembler.py` 两处既有引用即引了该仓库已过时的 12 课轨编号）。严守 SSOT 边界：章→集归属与固定提交选择只链接 系列信源地图（`apps/negentropy-influence/source-map/claude-code-explained.md`，已随旧系列 2026-11-10 退役移除） 不重述，逐章引语与可调参数归科普视频各集 `source-notes.md`。
- **全仓架构图 Mermaid 抽源集中管理 + archify 全量重绘（114 图）**：现役系统文档全部 Mermaid 图抽取至 `docs/assets/mermaid/`（九分类文本源 SSOT，114 个 `.mmd` 带溯源头注释）→ archify 重绘为交互 HTML + 双主题 PNG（`docs/assets/architecture/<分类>/`，均过 validate 0/0 + visual-check 四视口门）→ 原文档就地替换为暗色 PNG 内嵌 + `.mmd`/HTML 溯源链接；索引与派生链约定见 [Mermaid 文本源索引](docs/assets/mermaid/README.md) 与 [doc-media-assets §5](docs/.agents/doc-media-assets.md)。research（第三方调研）/ cognizes（退役遗产）/ 视频分镜按决策不在此管线；er×3/timeline×2/quadrant×1 无对应类型原地保留。重绘过程顺带修正 16 项文档-代码不一致（D-1~D-16：三层图缺引擎内景七子系统→新增 §6.5、§8.2 cognizes 遗产 schema→models/ 九域 76 表、docker-operations 拓扑 wiki 依赖/幽灵 env/健康检查、perceives 幽灵引用与引擎集、025 §8 pg_cron 控制面退役口径等），并清零 concepts 全域死链（60+ 处层级/迁移路径）。
- **全仓熵减批次（B1–B12，生产代码净减 2,605 行 + 口径外脚本/锁文件 -1,206 行）**：三路并行取证 + 主线程高危断言独立复核 + 逐批验证的结构性熵减，完整留痕见[全仓熵减审计 2026-09](docs/concepts/operations/codebase-entropy-reduction-2026-09.md)。

## [0.0.1](https://github.com/ThreeFish-AI/negentropy/releases/tag/v0.0.1) - 2026-06-19

首个公开 MVP。立意于薛定谔「熵减」，Negentropy 不在于打造 Agent，而是构建持续自我进化的认知系统，直面当下 AI 助手的五大熵增痛点——**信息过载、金鱼记忆、浅尝辄止、纸上谈兵、晦涩难懂**，把混沌输入转化为有序、可落地的高价值输出。


### Context Layer 系列第 2 集《自己动手，给 AI 搭一个上下文层》v3 原位重制（context-layer-video）

- 信源换代 013 蓝图**内容面重铸版**（钉 `6f643c216dee`——受治理大厦比喻剧场 + 天才实习生主角 + 三拍叙事 + 术语首释），比喻体系自 v2「市政五系统」整体换代；185 句/4362 字经真实性（3 RISKY + 3 REWRITE 清零）与易懂性（MCP 首释、两段抽象连续段、十余句黑话改写）双代理校验
- 成片 15:21 = 27639 帧 @1080p30（sunny-steady 全片重合成）；七幕 40 镜 · **顶部分段章节进度条同步分代**（frozen ChapterProgress + 技能仓两条 drift 撤销履行，与同日 Dream-RSI v2 同代）· archify 12 图 70 章逐章回放（37 cue · 锚定 20.0%）· 代码走廊×10（D1/D3/D5/D6/D8/D9/D10/T5 实测输出原文）· 五柱 HUD 逐层点亮
- QA：七幕抽帧 + beat-heads + 尾幕渐黑 + WCAG 主题门全绿；check_script 与覆盖门 FAIL 0/WARN 0（6 WARN 为有意叙事重排备案）；归档 `~/Documents/video/context-layer/自己动手，给 AI 搭一个上下文层 v1.mp4`（归档根新启 v1 · 工程版本 v3）
### Core Feature

- **「一核五翼」认知架构**：Negentropy 主智能体统一调度，感知/内化/坐照/知行/影响五系部正交分工，知识获取/问题解决/价值交付三条流水线自动编排，并支持 Skill、Routine 与子代理横向扩展——告别教科书式的**浅尝辄止**。
- **动态记忆系统**：跨会话长期记忆、对话后自动巩固（事实抽取/反思/摘要）、艾宾浩斯遗忘曲线衰减与 PII 治理，首链路即注入相关记忆——治好 AI 的**金鱼记忆**。
- **感知引擎（独立 MCP 微服务）**：PDF→Markdown 多引擎（Docling/Marker/MinerU 等）+ LLM Judge 仲裁择优，网页抓取内置反检测，大型 PDF 透明分批与断点续传——从信息洪流中**只捞信号**。
- **知识管理全链路**：pgvector HNSW 语义检索 + BM25 + Reranking 混合召回，知识图谱（实体抽取/社区发现/PageRank）、Catalog 目录树、Wiki 一键发布（SSG/ISR）——消除**晦涩难懂**。
- **知行系部 + 双通道沙箱**：MCP 与 MicroSandbox 双通道安全执行代码、读写文件——让分析走出**纸上谈兵**，直接落地为行动。

### Security

- **身份与权限**：Google OAuth SSO 单点登录 + RBAC（admin/user 双层守卫）。
- **数据与执行隔离**：记忆 PII 治理贯穿全链路；代码执行经双通道沙箱隔离，OAuth/SSO 登录态禁止代理或模拟。
- **可观测留痕**：structlog + OpenTelemetry + Langfuse 三层观测，每次「思考」均可审计。
