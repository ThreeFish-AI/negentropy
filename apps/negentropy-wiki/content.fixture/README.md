# Wiki 静态内容包 —— 开发种子 fixture（`content.fixture/`）

本目录是 **negentropy-wiki 的开发种子 fixture**（手写，固定一个动态 `wiki` publication
与保留 `negentropy` 目录），用于**全新 clone / CI build-smoke 的构建兜底**——保证在没有
真实导出内容时 `next build` / `pnpm dev` 也能产出可用站点，并复现生产顶栏拓扑（动态一级
菜单 + 保留「Negentropy」二级目录并存）。

## 内容根二元结构与 git 策略（Single Source of Truth）

wiki 纯静态化后，站点内容来自「内容根目录」下的静态内容包；`content-source.ts` 按
三级优先解析内容根：

| 目录 | 角色 | git |
| --- | --- | --- |
| `content/` | **真实内容落点**（`sync-wiki-content.sh` 生成，整份覆盖） | **整体 gitignored** |
| `content.fixture/`（本目录） | **开发种子 fixture**（构建兜底） | **入 git** |
| `WIKI_CONTENT_DIR` | 显式覆盖（单测 / 自定义部署） | — |

> **解析优先级**（见 `content-source.ts` 的 `resolveContentDir`）：
> `WIKI_CONTENT_DIR` > `content/`（存在 `index.json` 时）> `content.fixture/`。
> 即：有真实内容用真实内容，否则回退本 fixture。生成脚本只覆盖 `content/`，不碰本 fixture。

真实内容由 [`export_wiki_files.py`](../../negentropy/scripts/export_wiki_files.py) 从文件生成：`WIKI_LIBRARY_DIR` 指向的文章目录，加本仓库的 `docs/`。生成、预览、发布的步骤见 [`docs/reference/wiki/deployment.md` §3](../../../docs/reference/wiki/deployment.md#3-内容同步与发布)。

> **请勿手改 `content/`**：下次生成会整份覆盖。要改内容就改文章目录或 `docs/`。本 fixture 只作兜底。

## Schema

顶层索引 + 扁平 entry 存储 + 按 publication 分目录（`content/` 与 `content.fixture/` 同构）：

```
<内容根>/
├── index.json                              顶层索引（slug/id/版本 + 倒排映射）
├── publications.json                       listPublications() → { items, total }
├── entries/[entryId].json                  getEntryContent() → WikiEntryContent
│                                           （entryId 为全局唯一 UUID，扁平存储）
├── assets/…                                图片（正文里引用为 /assets/…；docs/ 的图在 assets/repo/ 下）
└── publications/[pubSlug]/
    ├── publication.json                    getPublication() → WikiPublication
    ├── nav-tree.json                       getNavTree() → { publication_id, nav_tree:{items} }
    ├── entries-index.json                  getEntries() → { items, total } + slug_to_id 倒排
    └── graph.json                          getPublicationGraph() → WikiGraphResponse（可选）
```

字段形状与原主站 wiki API 响应**逐字段对齐**（导出端复用了路由层序列化逻辑，DRY），
故 `apps/negentropy-wiki/src/lib/content-source.ts`（`LocalContentClient`）可保持与
历史 HTTP 客户端完全一致的接口，所有页面零改动。
