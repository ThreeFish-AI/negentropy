---
sidebar_position: 9
title: "「AI in Slack」精读与通俗拆解（五条入口 × Agent 会话 × Slack Code × MCP 双向）"
description: "Slack 官方文档 AI in Slack 分区（32 页，2026-11-28 快照）的功能使用精读：五条入口选路与起步（造 Agent、用 AI 造 Slack 应用、给 Slackbot 加本事、MCP 连通、workflow 与 Agentforce 等其他集成）；Agent 会话状态机（processing 须显式置回 active、一小时超时兜底、停止按钮依赖订阅事件）、上下文取用与流式（十分钟上限）对整段发送、Slack Code 的 code channel 生命周期、MCP 两个方向（Slack MCP Server 与 Slackbot MCP Client）、渐进信任；硬限制速查与 4 条底层规律；配套纯标准库原型 slack_ai_lab.py（五机制自测、D1–D5 破坏实验）"
last_update:
  author: Aurelius Huang
  as-of: 2026-11-28
---

# 「AI in Slack」精读与通俗拆解

> [1] Slack, "AI in Slack," *Slack Developer Docs*（活页；所据为截至 2026-11-28 的分区快照，共 32 页）. [Online]. Available: https://docs.slack.dev/ai/

**一句话定位**：AI in Slack 是 Slack 官方文档的一个分区，回答一个问题：想把 AI 接进工作对话，有哪几条路，每条路第一步做什么、会卡在哪。

**SCQA 导读**：Slack 是同事聊天协作的软件，AI 要帮忙就得进来。进来的办法有五条，接口、权限和坑各不相同，分散在 32 页里。该走哪条、怎么起步、哪里会卡？§1 选路，§2 全貌，§3 五个核心机制，§4 硬限制，§5 原型，§6 规律，§7 边界。

> [!TIP]
> **白话主线**：Slack 把接法归成五条路：自己造 Agent、用 AI 帮你造 Slack 应用、给自带的助手 Slackbot 加本事、用 MCP 连通 Slack 与外部 AI、把 AI 放进 workflow 等别处。最重的是造 Agent：收到消息，标成处理中，取上下文，调模型和工具，回复，最后标回可接话；状态要应用自己改，用户看得到进度，应用订阅了停止事件就能叫停。多步任务另开一个专用频道，叫 code channel，做完带摘要归档。MCP 分两个方向：Slack 当工具服务给外部 AI 用，或者 Slackbot 去用外部工具，第三方工具要先经用户点头。文档没有实验；本篇用一个小原型把这些规则跑了一遍，再逐条拆掉看坏在哪。

## 1. 它要解决什么问题：AI 接进 Slack 的五条路，怎么选、怎么起步

先说清几个词。Slack 应用是装进工作区（Slack 里一处独立的空间，成员在其中安装应用）的程序，安装时按 scope（权限项，形如 `chat:write`）拿权限 [1]。它再用 Web API 方法（程序调用 Slack 功能的接口，形如 `chat.postMessage`）往回写 [1]。Agent 是会自己决定下一步、会调用工具的 AI 程序，Slack 的定义是「部分自主」：边界内自己拿主意，越界就停下来问人 [1]。

五条路的用途与起步动作：

| 路线 | 你想要什么 | 起步动作 | 机制与去处 |
| :--- | :--- | :--- | :--- |
| 造 Agent | 能对话、会用工具、多轮干活的助手 | 装 Slack CLI（命令行工具），依次 `slack login`、`slack create agent`（样例起步）、`slack run`；框架可选 Claude Agent SDK、OpenAI Agents SDK 或 Pydantic AI（JavaScript 版只有前两个） | 响应环与会话（§3.1–§3.3） |
| 用 AI 造 Slack 应用 | 让编码助手懂 Slack 平台 | 在 Claude Code 或 Cursor 里装 Slack MCP and Skills Plugin（九个技能）；项目说明里加一句「先读 `llms.txt`」（给 AI 读的文档索引）；文档页网址加 `.md` 即得 markdown 源；Vercel 另有 Slack Agent Skill | 插件接入见 §3.4 |
| 给 Slackbot 加本事 | 让自带的助手按你们的规矩办事 | 技能（写给 Slackbot 的操作说明）四步：`slackbot.skills.create` 建、`slackbot.skills.update` 改、Enterprise 组织（企业版）的管理员用 `admin.slackbot.skills.publish` 发布、本人或管理员加进个人的库 | Slackbot 技能 |
| 连通外部工具与数据 | 外部 AI 读写 Slack，或 Slackbot 用外部工具 | 走 MCP（让 AI 程序发现并调用外部工具的开放标准），按谁提供工具选方向 | Slack MCP Server 与 Slackbot MCP Client（§3.4） |
| 其他集成 | 不写 Agent 也要 AI | workflow（Slack 里按步骤自动执行的流程）：开发者把 AI 功能做成一道自定义步骤，用户在 Workflow Builder（搭流程的界面）里把它加进流程；Salesforce Agentforce：用 Apex（Salesforce 的编程语言）写 Slack 动作；OpenClaw 与 OpenShell 各有连接样例 | 文档各集成页 |

## 2. 全貌概览

全貌分三层看。

| 层 | 部分 | 回答的问题 | 怎么读 |
| :--- | :--- | :--- | :--- |
| 入口层 | 五条路 | 走哪条，第一步做什么 | 精读（§1） |
| 机制层 | 会话状态、上下文与输出、code channel、MCP 双向、渐进信任 | 路上怎么走，哪里会卡 | 精读（§3） |
| 约束层 | 硬限制与门槛 | 何时成立，越线会怎样 | 速查（§4、§7.1） |

造 Agent 先在应用设置里把它声明为 agent，再订阅事件 [1]，之后每条消息走同一圈（文档叫响应环）：收输入、推理、调工具、出结果 [1]；任务不止一步，就另开一个 code channel。

![AI in Slack 能力地图](../../assets/architecture/agent-infra/slack-ai--capability-map-dark.png)

*图 1 · 五条入口最终都落到 Slack 平台上；MCP 两个方向按谁提供工具来区分（图源：[slack-ai--capability-map.mmd](../../assets/mermaid/agent-infra/slack-ai--capability-map.mmd) · 交互版 [HTML](../../assets/architecture/agent-infra/slack-ai--capability-map.html)）。*

## 3. 核心机制

### 3.1. 机制一：会话状态机（agents.sessions.setStatus），加载提示不会自己消失

用户发完消息最怕两件事：没反应，或者看着转圈，不知道它在不在干活、能不能叫停。Slack 把 Agent 的处境做成会话状态摆在界面上。Agent 与用户在一个线程（一条消息下面的回复串）里的对话叫会话（session），有四种状态：处理中（`processing`）、可接话（`active`）、等用户补充（`suspended`）、已结束（`closed`），主要由应用调用 `agents.sessions.setStatus` 改，会话不存在时首次调用即创建 [1]。

走一遍。用户问「上周的定价讨论定在哪」：① 收到消息立刻置 `processing`，Slack 显示「Working…」加载提示；② 用 `assistant.search.context` 搜工作区（§3.2）；③ 发出答案；④ 置 `active`，加载提示消失。第 ④ 步最容易漏。不置的话，加载提示要等处理中满一小时、Slack 自动转成可接话才消失；任务超过一小时，就隔一阵重设一次 `processing`，让计时重来 [1]。

停止按钮有前提：应用订阅了 `agent_session_stopped`（订阅就是事先告诉 Slack，这类事发生时推一份给应用），用户才看得到按钮，否则只有一个不能点的加载提示。点停之后 Slack 会停掉正在输出的流式消息并通知应用，手里的活要应用自己停，这种会话的状态要应用自己改 [1]。

原型里漏掉这步，加载提示要挂满一小时（实际运行日志，D1）。

### 3.2. 机制二：上下文与输出管道，少翻旧账，选对流式还是整段

要答得准，先得知道工作区里说过什么；每轮把整条线程重读一遍，又贵又吵。文档的口径是取与目标相关的一小片，存成结构化状态，之后每轮带着走 [1]。取法：先用 `assistant.search.context` 跨工作区搜（用自然语言问句提问会触发语义搜索），再用 `conversations.replies` 钻进线程、`conversations.history` 看频道前后文；订阅 `app_context_changed`（要先启用 agent_view，也就是新版 Agent 对话界面），Slack 会把用户正看着的频道、DM（私信）或 canvas（Slack 的协作文档）一并告诉应用。状态形如 `{ goal, constraints, decisions, artifacts }`：目标、约束、已定决策、已产出物；更早的交互压成摘要，每次请求另设 token（模型计量文字的单位）预算 [1]。

答案怎么发，看出字快慢和任务长短：

| 场景 | 用什么 | 为什么 |
| :--- | :--- | :--- |
| 出字慢，且整段回答十分钟内出得完 | 流式：`chat.startStream` 开流、`chat.appendStream` 续写、`chat.stopStream` 收尾 | 第一个字一到就能读，抵消等待 |
| 出字快，或任务很长 | 整段：`chat.postMessage` | 快的流式收益小，长的会熬过流的寿命 |

流是一条消息的写入窗口：自开流起最多 10 分钟，续写不延长；到点没收尾，Slack 用已流出的内容定稿，没完成的任务标 error [1]。长任务先发一条带计划块（把步骤和状态列在消息里）的消息，每做完一步用 `chat.update` 更新，别频繁到撞限速 [1]。原型里，15 分钟的四步任务走流式，第 600 秒被自动收尾，三步完成、一步 error；改走整段则四步全完成（实际运行日志，D2）。

### 3.3. 机制三：code channel（Slack Code），一个任务一个频道

「把定时任务迁到新队列」要改代码、跑测试、开 PR（提交代码合并请求），还要来回确认，挤在线程里谁都看不清。Slack Code 让你另开一个 code channel：一个任务一个频道，比普通频道多会话状态、顶部上下文条（仓库、分支、PR 链接）和视图标签页（diff 即代码差异、HTML 等）；任务结束就归档，归档后仍可查看、搜索、重开 [1]。

一条线走完：

1. 用户在频道里写「@Bot 把定时任务迁到新队列」，应用收到 `app_mention`，判断是多步活，调用 `agents.conversations.create`，带上来源频道和那条消息的时间戳。Slack 新建频道，公开或私有随来源，原对话里展开一张指向新频道的卡片；应用自己生成的 `session_id` 是幂等键，重发同一个值拿回同一个频道 [1]。
2. 用 `agents.sessions.setStatus` 置 `processing`（整个频道就是一个会话），再用 `agents.conversations.setProperties` 设上下文条，最多 5 项 [1]。
3. 在频道顶层用 `chat.postMessage` 回复，不必等用户 @；用 `agents.conversations.setView` 挂 diff 或报告标签页，最多 5 个，重设同一个即更新 [1]。
4. 用 `agents.conversations.setCommands` 注册斜杠命令（用户在输入框打 `/名字` 触发），如 `/create-pr`；一个频道里所有 Agent 合计最多 10 个 [1]。
5. 发总结，调用 `agents.conversations.archive` 带上总结消息的时间戳，Slack 记成频道摘要后归档 [1]。

三处易踩坑。上下文条和命令集每次都是整组替换：已有「仓库」「分支」，想加一项「PR」就三项一起发，只发新的，前两项会被替换掉 [1]。识别 code channel 看 `conversations.info` 的 `record_channel.record_type` 是否为 `agent_channel`，别看 `code_channel` 有没有内容，新建时它是空对象 [1]。开不开频道交给读用户消息的模型判断：一句话答得了的就地回复，多步或有来有回的才开 [1]。原型里整组重发，上下文条从 2 项加到 3 项、4 项；只发新增，从 2 项掉到 1 项；改按 `code_channel` 有无内容识别，两个 code channel 漏判一个（实际运行日志，D3）。

### 3.4. 机制四：MCP 两个方向，Slack 当工具，还是 Slackbot 用别人的工具

MCP 里，client 是替 AI 应用传话的一端，server 是包着工具或数据源的一端；client 在运行时问 server 有哪些工具，不必由开发者先读文档再写代码 [1]。Slack 用它有两个方向，本文按谁提供工具来区分。

外部 AI 要读写 Slack，工具由 Slack 提供，用 Slack MCP Server。地址是 `https://mcp.slack.com/mcp`，目前只支持 Streamable HTTP 这一种传输方式 [1]。接上要三件事：① 客户端背后必须挂一个已注册的 Slack 应用并写死其 app ID，目前只有上架 Marketplace（Slack 的应用市场）的或企业内部的应用能用；② 用户走一次 OAuth（在同意页点允许）拿用户令牌，每个工具各要自己的 scope；③ 工作区管理员批准 [1]。接入办法之一是在 Claude Code 或 Cursor 里装 Slack MCP and Skills Plugin，装上即自动配置 [1]。

反过来，Slackbot 要用别家的工具，应用做的是 Slackbot MCP Client 接入：manifest（应用配置清单）里加 `mcp:connect` 权限和 `mcp_servers` 块 [1]。鉴权（怎么核对是谁在调用）四选一：不鉴权、Slack 身份鉴权（签名请求里带用户与工作区 ID）、动态客户端注册（填地址即可）、手动 OAuth（自己填授权和令牌的网址）[1]。第三方工具调用前，用户要在 Allow once（只许这次）、Always allow（总是允许）、Deny（拒绝）里选，选过 Always allow 的工具不再问；一次调用 60 秒内没结果，Slackbot 就放弃并报错 [1]。

外部提供工具的这个方向，用户这样用：打开与 Slackbot 的私信，点工具栏的 Apps 按钮把应用加上，每人最多同时连 5 个 MCP server [1]。要求审批的工作区里，管理员可逐个 server 允许或拒绝 [1]。原型里第 6 个 server 加不上，75 秒才返回的工具调用在第 60 秒被放弃；拆掉逐次授权后，未授权即执行的写操作从 0 次变成 1 次（实际运行日志，D4）。

### 3.5. 机制五：渐进信任（progressive trust），先确认，再逐步放手

Agent 能动手之后，问题就从答得对不对变成敢不敢让它动。文档拆成三件事 [1]：透明，多步任务用任务卡（流式消息里逐步更新的步骤清单）亮出计划（`task_display_mode` 选 `plan` 或 `timeline`）；可控，App Home（应用在 Slack 里的主页）放暂停、恢复、停止，高影响动作（如发邮件、审批、改记录）应当明确确认；状态可查，用斜杠命令随时看 Agent 记下的目标、约束和决策。

权限一步步放：每个新能力先问，用户对某一类动作点了 Always allow 之后，这一类不再打扰；scope 从最小起步，要扩大应当由用户或管理员明确操作 [1]。原型里，「建 canvas」一类被 Always allow 后不再弹窗；把一类放行错写成全局放行后，有一次用户本会拒绝的高影响动作未经确认就执行了（实际运行日志，D5）。

## 4. 关键数字：硬限制与门槛速查

这些平台写死的限制能当证据用，全部截至 2026-11-28 [1]。

| 条目 | 数字 | 条件 | 读法 |
| :--- | :--- | :--- | :--- |
| 流式输出 | 10 分钟 | 自 `chat.startStream` 起，续写不延长 | 超了就改整段发送 |
| 处理中状态 | 一小时 | 超时自动转 `active` | 干完主动置回 |
| Slackbot 调工具 | 60 秒 | 超时放弃并报错 | 超时即失败 |
| 每人 MCP server | 5 个 | Slackbot 里同时活跃 | 再加先删 |
| code channel | 上下文条 5 项、视图 5 个、命令 10 个 | 命令按频道内全部 Agent 合计 | 上下文条与命令整组替换 |

## 5. 动手实验：原型与五次破坏实验

原型 [slack_ai_lab.py](./assets/slack_ai_lab.py)（不连 Slack 的脚本）只验证文档规则的逻辑，不复现平台行为或数字。在仓库根目录运行 `uv run --no-project python docs/research/agent-infra/assets/slack_ai_lab.py --selftest`，`--break D1` 至 `D5` 复现下表。

| 机制 | 实现单元（行号） |
| :--- | :--- |
| M1 会话状态机 | `Session`（36）、`handle`（52） |
| M2 输出管道与上下文 | `choose_pipe`（104）、`run_job`（110） |
| M3 code channel 生命周期 | `SlackChannels.create`（168）、`is_code_channel`（181）、`set_context_bar`（187） |
| M4 Slackbot MCP 客户端 | `SlackbotUser.add_server`（276）、`call`（288） |
| M5 渐进信任 | `TrustPolicy.ask`（329） |

五次破坏实验，箭头左为正常、右为拆掉后：

| 实验 | 改动 | 实测退化（实际运行日志） | 教训 |
| :--- | :--- | :--- | :--- |
| D1 | 应用发完回复不再置 `active` | 回复后加载提示再持续 1 秒 → 3560 秒（3600 秒减去干活的 40 秒） | 置回可接话这一步不能省 |
| D2 | 拿掉选管道规则，长任务也走流式 | 完成 4/4 → 3/4，error 0 → 1（第 600 秒自动收尾） | 流是写入窗口，长任务要整段发送 |
| D3 | 改用 `code_channel` 有无内容来识别 | 两个 code channel 命中 2/2 → 1/2，新建未写的漏判 | 判据要选创建时就有的字段 |
| D4 | 去掉第三方工具的逐次授权 | 未授权即执行的写操作 0 → 1 次 | 闸门拆了，没点允许照样写 |
| D5 | 一类动作的 Always allow 当成全局放行 | 高影响动作未经确认执行 0 → 2 次，其中用户本来会拒绝 0 → 1 次 | 放行要按动作类记账 |

## 6. 底层规律与核心争议

### 6.1. 底层规律

五次拆坏背后是四条规律。

**规律 1：状态要外显（Visibility of System Status）。** 把当前状态告诉用户，用户才有掌控感 [2]。Slack 把它落成处理中状态、任务卡和停止按钮 [1]。

**规律 2：长任务要有进度（Progress Indicators）。** 1985 年的实验显示，人们偏好带进度指示的程序 [3]。流式十分钟上限、一小时重设计时、计划块逐步更新，都是把「等多久、到哪了」摆上台面 [1]。

**规律 3：最小权限与逐步授权（Least Privilege）。** 每个程序只拿完成工作必需的最小权限，以缩小事故和错误造成的损害 [4]。对应到文档，是 scope 从最小起步、新能力先确认、某一类被放行后才减少打扰 [1]。

**规律 4：重试要幂等，更新讲明是替换（Idempotence and Replacement）。** 同一请求重复多次，对服务器的预期效果等于一次，所以通信失败后可以自动重发 [5]。`session_id` 幂等键、上下文条与命令集的整组替换，都把「重发会怎样」说在前面 [1]。

四条各管一个维度：怎么看它、等多久、敢不敢放、重发会不会出事（本文归纳）。

### 6.2. 核心争议：没有对立的两派，只有取舍

材料是单一厂商的使用文档，只有取舍：流式有十分钟上限，长任务要让位给整段发送；逐次授权安全但打扰，于是给 Always allow 留了口子。哪些动作必须逐次确认、有现实世界后果的动作能不能被 Always allow 永久放行，文档没有裁决（原型按「每次都确认」从严实现，是本篇的推断）。

## 7. 使用边界

### 7.1. 成立条件

定义域是这一分区 32 页所讲的功能使用。成立工况：部分 AI 功能要付费套餐，没有的可加入开发者计划领沙箱 [1]；会话只有声明为 agent 的应用能创建 [1]；仍在用旧版 Assistant 对话界面的应用，将来会被要求迁到新版 Agent 对话界面，切换不可逆 [1]；Slack 提供工具的 Slack MCP Server 目前只对上架 Marketplace 或企业内部的应用开放，并要管理员批准 [1]。Out-of-Scope（本文不讲）：API 方法的参数级细节、套餐与定价、各第三方产品自身的机制。

### 7.2. 没有证明的事

1. 全部内容出自 Slack 自家文档（含几页第三方工具的接入说明），没有任何实验或第三方数据；让人随时接管、渐进信任、上下文管理都只是建议，没有效果证据。
2. 各硬限制（流式 10 分钟、处理中一小时、工具 60 秒等）的来由没有说明，而且会随平台改动；本篇数字截至 2026-11-28。
3. 文档内部有不一致：讲治理与信任的那一页仍在教 `assistant.threads.setStatus`；会话页首段写 `agent_sessions.*`，方法表却是 `agents.sessions.*` [1]。Quickstart 两个语言标签页列出的框架数不同。第三方工具是否每次都要授权，同一页两处说法不同。
4. 样例和「开箱即用」的演示，本篇没有实际安装验证；Quickstart 样例用模拟数据，MCP 样例的 manifest 还停在旧版 Assistant 对话界面的写法 [1]。

## 8. 用户自测与费曼研讨套件

1. 你负责的 Agent 上线后被投诉「转圈不停」。不查代码，你会先问哪三个问题？
2. 同事说「Slackbot 接上 MCP 就什么都能干了」。按本文，他会先在哪三处碰壁？
3. 一个任务要跑两小时，还要让同事看得到进度、能叫停：输出与状态怎么设计？哪一步最容易做错？

## 参考（IEEE）

访问日期均为 2026-11-28。

[1] Slack, "AI in Slack," *Slack Developer Docs*（活页；所据为截至 2026-11-28 的分区快照，共 32 页）. [Online]. Available: https://docs.slack.dev/ai/

[2] A. Harley, "Visibility of System Status (Usability Heuristic #1)," *Nielsen Norman Group*, Jun. 3, 2018. [Online]. Available: https://www.nngroup.com/articles/visibility-system-status/

[3] B. A. Myers, "The importance of percent-done progress indicators for computer-human interfaces," *ACM SIGCHI Bulletin*, vol. 16, no. 4, pp. 11–17, Apr. 1985, doi: 10.1145/1165385.317459.

[4] J. H. Saltzer and M. D. Schroeder, "The protection of information in computer systems," *Proceedings of the IEEE*, vol. 63, no. 9, pp. 1278–1308, 1975, doi: 10.1109/PROC.1975.9939. [Online]. Available: https://web.mit.edu/Saltzer/www/publications/protection/

[5] R. Fielding, M. Nottingham, and J. Reschke, Eds., "HTTP Semantics," RFC 9110, IETF, Jun. 2022. [Online]. Available: https://www.rfc-editor.org/rfc/rfc9110
