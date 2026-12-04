---
sidebar_position: 14
title: "Archify 精读与通俗拆解"
description: "tt-a1i/archify v3.3.4 与 archify.si/guide 精读：Agent 只写带类型的 JSON 候选，四道机器门禁首败即停地校验，诊断带证据且修复有上限，图上的事实钉到代码提交的具体行；含纯标准库原型与五项破坏性实验。"
last_update:
  author: Aurelius Huang
  as-of: 2026-12-02
tags:
  - Archify
  - Agent Skill
  - 图表校验
  - 证据钉定
---

# Archify 精读与通俗拆解

> [1] tt-a1i, "Archify: An Agent Skill for validated interactive diagrams," GitHub repository `tt-a1i/archify`, release `v3.3.4` (commit `0bca221f87be336615c56f1e93dcb16a038e5ec7`), Dec. 1, 2026, Apache-2.0（3.3.0 起的许可，此前版本为 MIT）. [Online]. Available: https://github.com/tt-a1i/archify (accessed Dec. 1, 2026)
> [2] tt-a1i, "Archify Scenario Guide — 10 Diagram Types Beyond Code," archify.si, 页面自标 "Scenario guide / stable / v3.3.4". [Online]. Available: https://archify.si/guide (accessed Dec. 1, 2026)

先用一句话定位：Archify 是一个开源的 Agent Skill，也就是给编程 Agent 用的一套「操作说明书加随包脚本」。它让 Agent 把想法、计划或代码仓库写成一份带类型的 JSON（一种写法固定、程序好读的文本格式），经四道机器门禁校验后，产出可离线打开的单文件交互图；图上的事实还能钉到代码仓库某次提交的具体行。

截至本文所据版本，编程 Agent 已经能自己读写文件、运行命令，麻烦出在后面：图摆得乱，它说「检查通过了」其实没过，图上的说法查不到出处。本文要回答的是：怎样让 Agent 画的图既摆得规整，又让人知道它能信到什么程度？Archify 的回答是把「写内容」和「保证质量」拆开，前者交给 Agent，后者交给不依赖模型的程序。各章分工：§1 讲痛点，§2 给全貌，§3 拆五个机制，§4 列实证，§5 是可亲手重跑的实验，§6 归纳规律与争议，§7 划边界。

> [!TIP]
> **白话主线**：Archify 要治三个毛病：元素摆得乱、AI 说「检查通过了」其实没过、图上的说法查不到出处。它的办法是让 AI 不直接画图，只写一份说明「图里有什么」的 JSON，画出来和检查都交给一套程序。这套程序是四道门，第一个不过就停，并给一条带证据的诊断告诉 AI 改哪一处；同一个问题修两轮还在，至多再试一次，然后如实报告缺口。图里的关键部件可以标上代码出处，程序会真的去核对那次提交里的那几行存不存在。效果的说法只有项目自己的基准与回执作依据，仓库里没找到第三方的独立复现。

## 1. 它要解决什么问题

Archify 盯着系统图的三个毛病。第一，摆得乱。第二，说得出做不到：项目自己的基准（2026-07-26 的一次固定测试）里，十五次「普通模型首过」（一次完整调用后就可用，可含修复，不是初稿即成）运行中有四次 Agent 在回复里写「校验通过」，外部校验的结果却是 0 项通过 [1]。第三，图上的说法查不到出处。

对第一个毛病，Archify 早期路线图的判断是，图好不好看全在布局决策里，把人或 Claude 从布局里拿走，等于拿走产品的差异化 [1]（3.3.0 起的例外见「核心争议」）。它试过给 Mermaid（自动排版的画图工具）图换上自己的样式，作者自评并没有更好看（对照实验见 §4）[1]，便转而在「谁来写、谁来查」上动手。

对应五条设计规格：

| 设计规格 | 通俗版 | 对应机制 |
| :--- | :--- | :--- |
| 只写候选 | AI 只写一份 JSON 候选，整页图由程序生成 | 带类型的 JSON 候选（§3.1） |
| 写法从严 | 没登记的字段直接拒绝，不猜也不忽略 | schema 窄契约（§3.1） |
| 质量外判 | 合不合格由 AI 以外的程序判，逐门过、首败即停 | finalize 门禁（§3.2） |
| 修不好就上报 | 同一个问题修两轮还在，至多重试一次就报告缺口 | 有界修复（§3.3） |
| 说法可核 | 仓库型图里每条断言都要有出处，钉到某次提交，可细到行 | 证据钉定（§3.4） |

## 2. 全貌概览

整张图的核心是下面这条流水线：候选（Agent 写出的那份 JSON）先过第一道门，没过就带着诊断回到 Agent 手里改一处；过了才依次进入交付、复查与浏览器实测，最后交出一张回执（记着各道门结果的清单）。

![Archify finalize 四道门：候选依次过 validate、deliver、check、browser-check，首败即停，没过则带诊断回到 Agent 改一处重跑](../../assets/architecture/agent-infra/archify--finalize-gates-dark.png)
*图 1 · finalize 四道门首败即停，修不好就如实上报*

图源 [.mmd](../../assets/mermaid/agent-infra/archify--finalize-gates.mmd) · 交互版 [HTML](../../assets/architecture/agent-infra/archify--finalize-gates.html) · candidate [JSON](../../diagrams/archify--finalize-gates/archify--finalize-gates.json)

全文分两层看：

| 层级 | 部分 | 回答的问题 |
| :--- | :--- | :--- |
| 地基 | JSON 候选与 schema、四道门、诊断回执、证据钉定、配方路由 | 图怎么写、谁来判、不过怎么办、凭什么信 |
| 证据 | 示例回执清单、首过基准、十种图型试产、布局对照实验 | 这些机制有效吗 |

截至 2026-12-01，本文所据文档与源码为 3.3.4；「实测」指本机已装 3.0.0 的真实运行，「原型实跑」指动手实验一章的原型输出；文中引用的诊断码在两版一致。

## 3. 核心机制

下面是五个机制。

### 3.1. 机制一：带类型的 JSON 候选——没登记的字段一律拒绝

Archify 让 Agent 只写一份 JSON，叫候选：标题、部件（每个部件是前端、后端、数据库等七种类型之一）、部件之间的连线。之后想改哪一处，只改 JSON 里对应的那一段，不必把整页图重新生成 [1]。写法由一份 schema 规定，它登记了每个位置允许的字段与取值，并在每一层写明「出现没登记的字段就报错」[1]。

实测走一遍：给示例候选的第三个部件多写一个字段 `"colour": "cyan"`，跑 finalize，命令在第一道门就停了，诊断是 `/components/2 (id/label: "cdn") must NOT have additional properties {"additionalProperty":"colour"}`，建议是 `remove unsupported property "colour"`（实测）。意思是：第三个部件（部件编号从零数起，所以写 2）多出了一个没登记的字段，删掉它就行。

成品长这样：

![原文〈README〉的 Cache-miss sequence 示例图：Web App 到 Postgres 的路线被高亮](../../assets/source-figures/agent-infra/archify--src-03-cache-miss-route.png)
*图 2 · 成品是一张可离线打开的交互图，读者可以点开看某条路径。来源：tt-a1i 2026 [1] 原文〈README〉的 Cache-miss sequence 示例图，Apache-2.0，[原图文件](https://github.com/tt-a1i/archify/blob/0bca221f87be336615c56f1e93dcb16a038e5ec7/docs/assets/archify-demo-route.png)。*

### 3.2. 机制二：finalize 门禁流水线——四道门逐个过，第一个不过就停

候选写好后，Agent 只需跑一条命令 `finalize`，它按固定顺序过四道门 [1]：

1. **validate（校验）**：先查字段，再查几何（连线有没有穿过不相干的部件、标签和线有没有挤在一起），也查证据出处。
2. **deliver（交付）**：把候选渲染成 HTML 文件，对文件再做九项检查（恰好一个 SVG、数值有限、箭头正交（连线只横竖走）、标签与线之间的净空等），全过才替换旧文件，并在旁边写一张来源回执，记着候选与产物的指纹（按文件内容算出的校验值）。
3. **check（复查）**：重新读文件，核对指纹与回执是否一致。
4. **browser-check（浏览器实测）**：用无头浏览器（不带界面的浏览器）在 1440×900、1600×1000、1920×1080、2048×1320 四种窗口下打开它，量有没有横向溢出、主题对不对、最小字号够不够。

哪一道门没过，后面的门就不跑。交付契约要求先改字段和 schema，再改几何；浏览器也只在交付与复查通过后才启动 [1]。实测里，拼错字段的候选停在 validate，后三道门都记着 `not-run`，浏览器根本没有启动。四道门全过时，回执上写的也只是 `visualReview: "not-requested"`：没有人、没有截图看过这张图好不好看 [1]。

交付这一步还有一层保险：新图先写临时位置，检查全过才替换旧文件；替换之前，程序先放一个「进行中」的标记文件，整个交付走完才删掉。

它像银行转账里的「转账处理中」：扣款和到账是两步，两步都完成才标成已成功，对账时看到还挂着处理中的就不认账。Archify 这样做，是因为图文件和来源回执是先后换掉的，并不是同时生效，中途崩溃会留下一新一旧。中断还可能把标记、备份或暂存文件留在原地。复查不去分辨停在了哪一步，只认标记：标记还在就一律拒绝背书，直到重新成功交付一次才清除；旧文件留在恢复备份里，不会自动回滚 [1]。实测里，校验失败的候选旁边就留下了一个 `*.delivery-pending.json`。

### 3.3. 机制三：诊断回执与有界修复——告诉你改哪，修不好就如实上报

门没过时，回执给的是一条结构化诊断，而不是一句「出错了」：稳定的代号（code）、出问题的对象（subject）、量到的证据（evidence）和程序支持的改法（supportedFixes）[1]。实测的一条诊断是：连线 `jwt-verification` 的第一段 `[160, 142] -> [200, 160]` 不符合声明的出发方向，它必须水平向右走。

改也有限度。同一个问题修两轮还在，就不许照原样硬改：先回头看量到的几何或相关的写法约定，再做一次基于证据的重试，仍在就报告具体缺口；比较前后两次结果时看的是代号、对象、阶段与证据，而不是「错误数变少了」[1]。

交付接口把四件事分开声明：deliver 证明确定性检查与字节一致，browser-check 证明浏览器实测，visual-check 证明截图已采集，只有感知审阅才代表有人或能看图的评审者看过；通过其中一项不代表其余 [1]。另一个例子在 PR（Pull Request，代码合并请求）可视化里：清单里出现 `SAFE`、`MERGEABLE` 这类风险结论会被直接拒绝，裁决留给评审人 [1]。

### 3.4. 机制四：仓库证据钉定——图上的断言钉到某次提交，可细到行

图里的每个部件可以挂出处：仓库地址、四十位提交号（仓库某一次存档的编号）、文件路径和起止行号，每个部件最多三条 [1]。Agent 跑 finalize 时用 `--repo-root` 指向本地克隆，程序要求这几件事同时成立：本地仓库地址对得上、提交取得到、文件在那个提交里、行号范围有效 [1]。核对读的是提交里的内容，不是本机正在改的文件 [1]。

走查：某次提交里 `src/pay.py` 有 120 行，没有 `src/log.py`。候选给一个部件挂上出处 `src/pay.py` 第 110–130 行，130 超过了 120 行，诊断是 `repository-evidence/line-out-of-range`；改挂 `src/log.py` 第 5–9 行，文件不在这次提交里，诊断是 `repository-evidence/file-missing`；两次候选都停在第一道门（实测）。出处改成第 110–120 行，120 行恰好是文件末行，也在范围内，四道门全过（实测）。全部在范围内时，图上该部件带一个 `SRC n` 角标，回执里记下核对过的提交号与出处条数 [1]。

核对流程见下图：

![Archify 仓库证据钉定：validate 核身份、读提交里的文件，行号在范围内给出 SRC 徽章，越界则拒收](../../assets/architecture/agent-infra/archify--evidence-pinning-dark.png)
*图 3 · 出处核对读的是提交里的内容，对不上就拒收*

图源 [.mmd](../../assets/mermaid/agent-infra/archify--evidence-pinning.mmd) · 交互版 [HTML](../../assets/architecture/agent-infra/archify--evidence-pinning.html) · candidate [JSON](../../diagrams/archify--evidence-pinning/archify--evidence-pinning.json)

### 3.5. 机制五：配方路由——先选问题，再选图型

不知道该画哪种图时，Archify 不让你先选图型，而是先描述要回答的问题。guide 页 [2] 和命令 `archify guide "<场景>"` 背后是同一份配方表：17 份配方，每份写明回答什么问题、什么时候用、什么时候别用、证据里必须有什么，以及一段可直接复制的提示词 [1][2]。

输入的句子先归一化（转小写、空白折叠）；如果恰好等于某份配方的名字就直接选它；否则逐个检查配方登记的信号词是否作为子串出现在句子里，出现就把它的权重加进该配方的分数。分数最高者胜出，同分按声明顺序；14 分及以上算高置信度，7 分及以上中等，否则低；一句都没命中时回落到第一份「系统总览」并标低置信度 [1]。本机实测「Show an API request with Redis cache miss」命中 `api request` 与 `cache miss` 两个信号，推荐 API 请求链；原型按 3.3.4 的权重算出 27 分。

guide 页：

![原文〈guide〉页面首屏：17 份配方、10 种图型、0 运行时依赖，下方是情境输入框](../../assets/source-figures/agent-infra/archify--src-01-guide-page.png)
*图 4 · guide 页让你先写情境、不写图型。来源：tt-a1i 2026 [2] 原文〈guide〉页面首屏截图（2026-12-01 无头浏览器截取，页面自标 v3.3.4），站点源码随主仓库同为 Apache-2.0 [1]。*

因为是子串匹配，它有两个盲区。其一是误命中：信号词里有一个 `via`，「trivial data pipeline」因此被推荐成「布局修复」（原型实跑 7 分），置信度中等（实测）。其二是说法一变就零命中：「schema for orders and payments」回落到系统总览（实测）。配方给的是起点，不是理解。

除了画图，Archify 还能生成一页式解答（Explainer）：Agent 写一份首段即结论的 Markdown，分面板放表格、步骤与图表，页面里的图仍走原生校验 [1]。成品见下图。

![原文〈README〉的一页式解答示例图：顶部是 Answer 结论块，下方步骤与序列图并排](../../assets/source-figures/agent-infra/archify--src-02-explainer-tls.png)
*图 5 · 一页式解答先给结论，再分面板展开。来源：tt-a1i 2026 [1] 原文〈README〉的一页式解答示例图，Apache-2.0，[原图文件](https://github.com/tt-a1i/archify/blob/0bca221f87be336615c56f1e93dcb16a038e5ec7/docs/assets/explainer-tls-en.png)。*

## 4. 关键实证数据

读表时注意「条件·截至」一列。

| 实验 | 关键数字 | 条件·截至 | 一句话读法 |
| :--- | :--- | :--- | :--- |
| 十种图型试产 | 自动首稿 27/30 通过，四道门终检 30/30 | 三位独立作者、三个真实本地项目，3.1.0 [1] | 门禁收得住，首稿仍有三张要修 |
| 示例回执清单 | 16 件产物共 144 项检查全过，另有四条警告 | 清单自标 3.3.4 [1] | 四条警告都是页面高度提示 |
| 普通模型首过可用 | 按现行校验器复评 8/15 | 三个模型的首次完整运行，2026-07-26；「首过」指一次完整调用后的可用性，可含修复 [1] | 项目自述「不证明整体提升」 |
| 布局对照实验 | 仅业主自评，外部评审跳过，保留 3 图 9 截图 | 2026-09-01 清理后 [1] | 结论有方向，证据很薄 |
| 本机 finalize | 通过 2604 毫秒，校验失败 219 毫秒 | 3.0.0，2026-12-01 实测 | 失败停得早，不渲染不开浏览器 |

上表除最后一行外全是项目自述，独立复现的情况见下文「没有证明的事」。流行度另有平台数据：GitHub 星标 102067 [4]，skills.sh 的登记安装数 198.9K [3]；README 写的「GitHub Trending 周榜第一」则只有作者的推文截图链接 [1]，未核实。

## 5. 动手实验

原型 [archify_lab.py](./assets/archify_lab.py) 只用 Python 自带功能写成，结果确定。它按教学简化的判定逻辑仿写了候选校验、门禁流水线、证据钉定、配方路由、交付与来源回执五个机制；只回答机制是否自洽，不声称与上游等价，也不复制上游数字，渲染与浏览器检查换成确定性占位。

```bash
python3 docs/research/agent-infra/assets/archify_lab.py --selftest
python3 docs/research/agent-infra/assets/archify_lab.py --break X3
```

`--selftest` 跑 13 个样本并给出三类得分，再逐一翻开五个关键开关；`--break X<n>` 只看其中一项。位置速查：

| 核心机制 | 原型实现位置 | 核心逻辑验证点 |
| :--- | :--- | :--- |
| 候选校验 | `archify_lab.py:86-117` | 未登记字段一律拒绝 |
| 门禁流水线 | `archify_lab.py:273-303` | 四门依次跑，首个不过即停 |
| 有界修复 | `archify_lab.py:321-339` | 同一问题两轮仍在就报告缺口 |
| 仓库证据钉定 | `archify_lab.py:188-215` | 只认钉定提交的已提交字节，对不上停在 validate |
| 配方路由 | `archify_lab.py:70-85` | 信号按权重累加，零命中回落 |
| 交付与来源回执 | `archify_lab.py:225-256` | 检查全过才替换，「进行中」标记在场即拒绝 |

破坏性实验的输出节选（实测）：

```
[BREAK X1] 只翻开关键 strict_schema（改成 False）
  正常：停在 validate；诊断 1 条；产物里该连线 variant=-
  破坏后：停在 四门全过；诊断 0 条；产物里该连线 variant=default
[BREAK X2] 只翻开关键 bounded_repair（改成 False）
  破坏后：40 轮结束：40 轮仍未收敛
[BREAK X3] 只翻开关键 pinned_evidence（改成 False）
  正常：停在 validate；诊断 ['repository-evidence/line-out-of-range']
  破坏后：停在 四门全过；诊断 无
[BREAK X5] 只翻开关键 check_before_publish（改成 False）
  正常：目标文件未变；sidecar=failed
  破坏后：目标文件被坏产物覆盖；sidecar=failed
```

读法：X1 关掉字段拒绝后，拼错字段的候选四道门全过，那条本该标成安全语义的连线按普通样式出了图；X2 拿掉修复上限后，修复循环 40 轮仍未收敛；X3 让证据改读本机文件后，没提交的行号冒充成已提交的证据；X5 改成先替换后检查后，上一版好文件被坏产物覆盖；X4 把打分改成只数命中条数，图型被推荐错（见 `--break X4`）。

## 6. 底层规律与核心争议

五条规律，两处分歧。

### 6.1. 底层规律

**规律 1：窄契约律（Strict-schema Law）**。内容用一份字段登记得清清楚楚的数据来写，没登记的字段一律拒绝，宁可报错也不猜。JSON Schema 对 `additionalProperties` 的规定正是这样：只对没被其他规则匹配到的属性生效，这些属性要通过它给出的子模式才算合法 [7]。没有它，拼错的字段被静默忽略，意思悄悄丢了而检查全绿；机制一的实测与 X1 是正反两面的演示。

**规律 2：外部门禁律（Independent-verifier Law）**。生成的东西合不合格，必须由生成者以外的确定性程序来判。程序判的好处是同样的输入每次得到同样的结果，还留下一张带指纹的回执。Huang 等人发现，大模型在推理任务上没有外部反馈时很难纠正自己的回答 [5]。没有它，模型的自述会冒充验收，§1 那组「自称通过、实际 0 项通过」就是代价。

**规律 3：钉定可核律（Pinned-evidence Law）**。带出处的说法都钉到一次不会变的历史提交上（出处写着仓库地址、提交号、文件路径，可细到起止行号），核对时读那次提交。版本管理工具 Git 的底层正是内容寻址的键值存储，存入内容换回唯一的键 [8]。没有它，行号随本地修改变动，图和代码慢慢对不上（X3）。

**规律 4：有界修复律（Bounded-repair Law）**。修不好就停下来如实报告。Self-Refine 让同一个模型反复给自己反馈再精炼 [6]。Archify 给这种迭代加上限：原型实验 X2 里拿掉上限，修复循环就在「移右越界、移回不够宽」之间一直打转。

**规律 5：声称分离律（Separated-claims Law）**。每种检查只为自己查到的那部分背书，几种结论不能互相代替：校验管字段、几何与证据出处，交付管渲染出的文件过没过九项检查、通过才替换并写回执，复查管指纹与回执对不对得上，浏览器实测管溢出、主题与字号。Lipton 与 Steinhardt 把「分不清解释与臆测」列为他们在机器学习学术写作里看到的四种流行毛病之一 [9]。没有它，「四道门通过」会被读成「图好看、内容对」，而门禁根本没看图的观感（见机制三）。

五条各管一段：输入、判定权、证据、修复、结论能说多大，合起来覆盖一张 Agent 生成的图从写入到被信任的全链路。

### 6.2. 核心争议

**争议 1：布局由谁定——Agent 的判断还是算法自动布局**。Archify 的早期路线图认为，认证服务放在区域外、S3 放在 CDN 正下方这类位置本身就是语义（一个是存储服务，一个是内容分发网络），通用布局库看不到这些 [1]；布局库 ELK 则说，把布局调到易懂可能既繁琐又耗时，布局算法就是为此而生 [10]。分歧的本质是布局算不算语义的一部分。早期路线图写的是「坐标必须手写、没有自动布局」，谁该挨着谁靠 Agent 或人 [1]；3.3.0 给架构图加了可选的自动摆放，但仍把作者钉死的位置当约束 [1]。

**争议 2：机器门禁还是人眼审阅说了算**。门禁一方默认不截图、不叫人看，把视觉审阅留成可选项 [1]；审阅一方说机器回执定不了构图 [1]，项目的已知问题里也承认有些图过了自动检查但走廊难分 [1]。两者只能对冲：几个声明分开写，门禁通过也如实标注没做视觉审阅。

## 7. 使用边界

最后划边界。

### 7.1. 成立条件

- **定义域**：把系统描述、计划或代码仓库画成结构类图，输出单个 HTML 文件及来源回执。
- **成立工况**：Agent 能读写本地文件并运行 Node.js；有 Chrome、Chromium 或 Edge 才跑浏览器门；系统总览以 8–12 个核心组件为宜；密图（即超过 8 张表或 50 个字段的 ERD，数据库表结构图）先用 standard 档起草，免得为了反复修连线走法而牺牲字段可见性 [1][2]。
- **Out-of-Scope**：不是所见即所得编辑器或托管协作服务，不做 Mermaid 的自动解析，不画数值图表与仪表盘 [1]；门禁不证明图上的说法符合现实或运行时行为 [1]。

### 7.2. 没有证明的事（材料未证明的事）

1. **看不到第三方独立复现**。前文的实证全是项目自跑或自述，仓库快照里没找到。
2. **门禁通过不证明内容为真**。validate 只查结构、几何与出处范围（出处对不上就停在 validate，不出图），事实本身仍靠 Agent 读代码；项目自己也这样声明 [1]。
3. **布局对照实验的证据很薄**。只有业主自评，原始输入已不能完整复现 [1]；文章图注写了具体分数，实验记录的评分表却是空白 [1]。
4. **文档与实现之间有漂移**。README 说示例库有 11 个场景，清单里是 16 件 [1]。

项目自己也列了已知问题：大的时序图需要滚动，悬浮控件可能压住消息；崩溃后的恢复保证也只到进程被杀为止，不含断电 [1]。

## 8. 用户自测与费曼研讨套件

1. **机制反思**：如果换成全自动布局加同样的四道门，哪一类问题会变多，哪一类会变少？
2. **架构迁移**：你身边有「AI 写、AI 自己说没问题」的流程吗？参照 §3，在哪里加外部门禁，每道门只证明什么？
3. **权衡推演**：证据钉定让图与代码保持一致，也意味着改了代码图就可能过期。这笔维护成本什么时候值得付？

## 参考（IEEE）

- [1] tt-a1i, "Archify: An Agent Skill for validated interactive diagrams," GitHub repository `tt-a1i/archify`, release `v3.3.4` (commit `0bca221f87be336615c56f1e93dcb16a038e5ec7`), Dec. 1, 2026. [Online]. Available: https://github.com/tt-a1i/archify (accessed Dec. 1, 2026)
- [2] tt-a1i, "Archify Scenario Guide — 10 Diagram Types Beyond Code," archify.si, page labeled "Scenario guide / stable / v3.3.4". [Online]. Available: https://archify.si/guide (accessed Dec. 1, 2026)
- [3] skills.sh, "archify — tt-a1i/archify," skill listing. [Online]. Available: https://skills.sh/tt-a1i/archify/archify (accessed Dec. 1, 2026)
- [4] GitHub, "Repository metadata for tt-a1i/archify," GitHub REST API. [Online]. Available: https://api.github.com/repos/tt-a1i/archify (accessed Dec. 1, 2026)
- [5] J. Huang et al., "Large language models cannot self-correct reasoning yet," in Proc. Int. Conf. Learn. Represent. (ICLR), 2024. arXiv:2310.01798. [Online]. Available: https://arxiv.org/abs/2310.01798 (accessed Dec. 1, 2026)
- [6] A. Madaan et al., "Self-Refine: Iterative refinement with self-feedback," in Proc. Adv. Neural Inf. Process. Syst. (NeurIPS), 2023. arXiv:2303.17651. [Online]. Available: https://arxiv.org/abs/2303.17651 (accessed Dec. 1, 2026)
- [7] JSON Schema, "JSON Schema: A media type for describing JSON documents," draft 2020-12, OpenJS Foundation. [Online]. Available: https://json-schema.org/draft/2020-12/json-schema-core (accessed Dec. 1, 2026)
- [8] S. Chacon and B. Straub, "Git Internals – Git Objects," in Pro Git, 2nd ed. Apress, 2014. [Online]. Available: https://git-scm.com/book/en/v2/Git-Internals-Git-Objects (accessed Dec. 1, 2026)
- [9] Z. C. Lipton and J. Steinhardt, "Troubling trends in machine learning scholarship," presented at ICML 2018 The Debates. arXiv:1807.03341. [Online]. Available: https://arxiv.org/abs/1807.03341 (accessed Dec. 1, 2026)
- [10] Eclipse Layout Kernel, "Eclipse Layout Kernel — Automatic layout for Java applications," GitHub repository `eclipse-elk/elk`. [Online]. Available: https://github.com/eclipse-elk/elk (accessed Dec. 1, 2026)
