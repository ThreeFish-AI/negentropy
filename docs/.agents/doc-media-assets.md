# 文档媒体资产规范（doc-media-assets）

> 适用范围：`docs/**` 与仓库根 `README.md` 内的图片 / 动效 / 视频 / 交互 HTML。
> **本文只写判据与决策，不复述实现**——所有行为描述均指向代码坐标，代码变更时以代码为准。

## 1. 先判一件事：这篇文档进不进 wiki

`docs/**` 有两条正交的渲染链路，媒体写法的选择完全由此决定。判据的单一事实源是
[`WikiDocsSyncSettings`](../../apps/negentropy/src/negentropy/config/knowledge.py)（`include_dirs` /
`include_root_readme` / `exclude_dirs` / `exclude_dir_names`）。

| 文档 | 进 wiki | 可用写法 |
| :--- | :---: | :--- |
| `docs/{concepts,reference,research}/**.md`、`docs/README.md` | ✅ | **仅**纯 markdown `![alt](相对路径)` |
| 根 `README.md`、`docs/i18n/**`、`docs/.agents/**` | ❌ | 可用 `<picture>` / `<img width>` 等 GitHub 富标签 |

原因：[`wiki_docs_ingest.py`](../../apps/negentropy/src/negentropy/knowledge/lifecycle/wiki_docs_ingest.py)
只重写 **markdown 图片语法**的相对路径（`is_image` 分支），发布时 [`export_wiki_files.py`](../../apps/negentropy/scripts/export_wiki_files.py)
再把这些图打包进站点的 `/assets/repo/<仓库内路径>`。**HTML 属性里的相对路径不在重写射程内**：`<source srcset>`
原样输出，在 wiki 静态站上按站内路径解析即 404；`<img src>` 会被发布前的图片检查拦下，整次发布停住。

## 2. 决策表

| 需求 | 写法 | 约束 / 证据 |
| :--- | :--- | :--- |
| 静态图（进 wiki 的文档） | `![alt]` + 指向 `docs/assets/<域>/x.png` 的相对路径 | 打包进站点，线上地址是 `/assets/repo/<仓库内路径>`；文件不存在时发布会停 |
| 信源原图（精读引用第三方材料自带的图） | 本地 PNG 副本落 [`docs/assets/source-figures/<分组>/`](../assets/source-figures/README.md)，`![alt]` 相对路径嵌入，题注写出处与许可 | 不热链外站（活体网页会改图失链）；SVG 栅格化、透明底烘底，单图 ≤ 1280 KiB；许可禁止再分发的默认只给链接（经用户明示决策入库的例外可入库，署名学习引用并在该目录 README 注明授权）；出处与许可登记在该目录 README |
| 双主题静态图（不进 wiki 的文档） | `<picture>` + `<source media="(prefers-color-scheme: …)">` | GitHub 官方支持；`<img>` 兜底必填 |
| 就地播放的动效 | **只有 GIF**（`![]()` 或 `<img>`） | `<video>` 在两条链路都被剥离：wiki 侧 [`MarkdownRenderer.tsx`](../../apps/negentropy-wiki/src/components/markdown/MarkdownRenderer.tsx) 只在 `hast-util-sanitize` 的 `defaultSchema` 上加白 `figure`/`figcaption`，而 `defaultSchema.tagNames` 本就不含 `video`/`audio`/`source`；GitHub 的 Markdown 渲染器同样不放行 |
| 高清视频 | 落盘 + markdown 链接，**不内嵌** | 非图片链接被改写为 GitHub blob 页（`_github_blob` 兜底分支），点击可播但不内联 |
| 折叠长文本 / 图示源码 | `<details>` + `<summary>` | 两条链路均放行（`defaultSchema.tagNames` 含二者）；折叠内的 ```mermaid 在 wiki 仍照常渲染（`MermaidDiagram` 在 `useEffect` 内渲染，与折叠态无关） |
| 交互 HTML | markdown 链接 | wiki 侧落到 GitHub 源码页，**无交互**，文案须如实说明「下载到本地打开」 |

## 3. 硬门限

- **单文件 ≤ 1,310,720 B（1280 KiB）**——[`check-added-large-files --maxkb=1280`](../../.pre-commit-config.yaml)。
  选型阶段就要估算，别等落盘才撞。动效类一律按「帧间差分失效」保守估。
- **`knowledge-map.md` / `CHANGELOG.md` 内引用的资产必须在盘**——`series-consistency-check` 规则 5
  的正则同时命中 `[]()` 与 `![]()`。**资产与索引必须同一次 `git add`**。
- **`docs/` 的改动必须已提交并推送才能发布**：图片跟着站点走，不受分支影响；页面上指向源码的链接钉在最后一个改
  `docs/` 的提交上，没推送就是 404，所以发布脚本会停（见 [部署指引 §3.5b](../reference/wiki/deployment.md#35b-发布到-github-pages)）。

## 4. 已知有界降级

- wiki 的暗色态由 `<html data-color-scheme>` 驱动（[`wiki-color-scheme.ts`](../../apps/negentropy-wiki/src/lib/wiki-color-scheme.ts)），
  而 `<img>` 内嵌 SVG 内部的 `@media (prefers-color-scheme)` 只读**系统**偏好、读不到该属性。
  读者手动把 wiki 主题拨到与系统相反时，双主题 SVG 配色会反向。因导出图自带不透明底色，
  仅是观感差异、不失可读性；**但进 wiki 的正文内嵌一律用单主题 PNG 规避**。
- wiki 与 ui 两个 MarkdownRenderer 的 sanitize 白名单**不对称**：
  [`DocumentMarkdownRenderer.tsx`](../../apps/negentropy-ui/features/knowledge/components/DocumentMarkdownRenderer.tsx)
  显式加白了 `video`/`audio`/`source`，wiki 侧没有，且 `check_twin_files.py` 未登记该对。
  新增媒体标签需求时须同时核两侧。

## 5. 架构图的派生链路（通用）

现役系统文档的全部架构图走同一条单向链路，顺序不可逆（完整图目与溯源清单见
[`docs/assets/mermaid/README.md`](../assets/mermaid/README.md)）：

1. 改 [`docs/assets/mermaid/<分类>/<slug>.mmd`](../assets/mermaid/README.md)——**唯一可编辑源**。
   `.mmd` 头部有 `%% source / %% slug / %% type / %% derived` 溯源注释，注释之后是图体；
2. 用 archify（Claude Code 的 `/archify` 技能）从该 Mermaid 重新生成
   `docs/assets/architecture/<分类>/<slug>.html`——整体替换，**严禁手改**（生成物无独立源规格，
   手改即造成文本源与呈现物分叉）；
3. 跑 [`scripts/capture-arch-diagram.mjs`](../../scripts/capture-arch-diagram.mjs) 采集
   `<slug>-dark.png` / `<slug>-light.png`（文档内嵌一律用暗色 PNG）；
4. 核对消费文档中的引用（图片 + `.mmd` / `.html` 溯源链接）。

**范围与例外**：`erDiagram / timeline / mindmap / quadrantChart / gantt` 等无 archify 对应类型的块
**原地保留**在原文档（不建 `.mmd`，避免文本源双份）；`docs/research/`、`docs/reference/cognizes/`、
分集分镜与测试 fixture 不进本管线。**字节一致断言**：不带 `%% fix:` 行的 `.mmd`，其图体必须与
原文档被替换掉的 mermaid 块逐字节一致（`git show <波前 commit>:<doc>` 抽块比对）；带 `fix:` 的图
体为修正后文本，PR 描述记录 delta。

**旗舰特例**（`core/negentropy-architecture`）：HTML 为
[`core/architecture-diagram.html`](../assets/architecture/core/architecture-diagram.html)（保名），
额外派生 SVG / MP4 / GIF，由 [`scripts/capture-arch-media.mjs`](../../scripts/capture-arch-media.mjs)
采集（引导叙事逐帧方案）；消费点三处：[README](../../README.md) · [中文 README](../i18n/zh-CN/README.md) ·
[framework.md §2.1](../concepts/framework.md)。

通用采集脚本的关键事实（改脚本前必读）：

- 静态图走产物内置的 `Archify.exportMenu.run()`（`RASTER_SCALE=4` 原生矢量栅格化），
  **不用整页截图**——页面内的图受 reader 宽度上限约束，整页截图有效像素远低于内置导出。
- 拦截导出 blob 必须「记录但**透传**」`URL.createObjectURL`：`rasterize()` 会先为中间态 SVG 建一次
  objectURL，吞掉它会让中间态 `Image` 永远 load 不了、导出**静默失败**。取 `seen[seen.length-1]`。
- PNG 尺寸断言按每图 viewBox 动态计算（archify 3.0 导出为「内容并集 + padding」，非 viewBox 整数倍）：两轴完整包含 viewBox ≥3× 且两轴缩放同量级（≤15% 差），防半幅/空图。

旗舰采集脚本（`capture-arch-media.mjs`）的关键事实（改脚本前必读）：

- 静态图走产物内置的 `Archify.exportMenu.run()`（`RASTER_SCALE=4` 原生矢量栅格化 → 5120×2880），
  **不用整页截图**——页面内的图受 reader 宽度上限约束，整页截图有效像素远低于内置导出。
- 拦截导出 blob 必须「记录但**透传**」`URL.createObjectURL`：`rasterize()` 会先为中间态 SVG 建一次
  objectURL，吞掉它会让中间态 `Image` 永远 load 不了、导出**静默失败**。取 `seen[seen.length-1]`。
- 内置 WebM 导出**不可用**（本产物 SVG 无 `data-animation="trace"`，`motion.canRecord()` 恒为 false）。
  真实动效是 `guidedViews` 引导叙事，MP4/GIF 由 CDP 逐帧截图 + ffmpeg 自行编码。
- `Archify.guidedViews.activate()` 实为 `activateById`，**收章节 ID 字符串**（`chat-request` /
  `knowledge-ingestion` / `static-delivery` / `model-and-sandbox`），传下标必然返回 `false`。
- 必须把 `prefers-reduced-motion` 仿真为 `no-preference`，否则动效被 CSS 全量关掉。
- 本机 PATH 无 ffmpeg；脚本按 semver 在 pnpm store 内探测 Remotion compositor 自带的 ffmpeg
  （唯一含 `libx264` + `mp4` muxer 的二进制），调用须带 `DYLD_LIBRARY_PATH`。可用 `NE_FFMPEG` 覆盖。
- GIF 体积由**分辨率**主导而非帧率：实测降帧率保住「全程叙事」比截短时长更划算。

## 6. 验收证据

浏览器实机渲染截图落 [`screenshots/architecture-diagram/`](./screenshots/architecture-diagram/)；
视频与静图的机读体检由采集脚本的交付收据打印（逐文件字节 + 1280 KiB 门判定）。
