# Negentropy Wiki

Negentropy 的知识库发布站点（Next.js 16 / React 19），**纯静态导出**（`output: export`），
运行时无 Node 服务端、无后端、无数据库依赖，可由任意静态托管提供服务。

> 本包是 [negentropy monorepo](../../README.md) 的工作区成员，请优先在仓库根目录操作。

## 内容来源（纯静态）

站点内容全部来自文件：`WIKI_LIBRARY_DIR` 指向的文章目录，加本仓库的 [`docs/`](../../docs/)。[`sync-wiki-content.sh`](../../scripts/sync-wiki-content.sh) 把它们生成到 `content/`，`next build` 再烘焙成静态 HTML。**不调用主站 API，也不连数据库**。

`content/` 整体 gitignored，生成的内容勿提交。没有它时构建退回仓库里的样例内容 [`content.fixture/`](./content.fixture/README.md)，全新 clone 和 CI 冒烟用的就是这一份。

### 本地刷新

改了文章或 `docs/` 后，重新生成并重建：

```bash
# 仓库根目录；文章目录的格式见 docs/reference/wiki/deployment.md §3.3
WIKI_LIBRARY_DIR=<文章目录> ./scripts/build-wiki-local.sh
pnpm --filter negentropy-wiki start      # http://localhost:3092
```

`./scripts/cli.sh restart` 也会做这两步，再把主站一起重启；没设 `WIKI_LIBRARY_DIR` 时沿用上一次的 `content/`。

### 发布到线上

用 [`publish-wiki-pages.sh`](../../scripts/publish-wiki-pages.sh)，先演练再推演练过的那一份，步骤见 [部署指引 §3.5b](../../docs/reference/wiki/deployment.md#35b-发布到-github-pages)。主站界面上的「发布」按钮推不上线。

## 启动 / 开发

最简方式（仓库根目录，Docker 一键拉起全套，含 wiki 静态站点）：

```bash
./scripts/dev            # backend / ui / perceives / postgres + wiki
```

仅 wiki 开发（热重载，**零后端/DB 依赖**——读本地 `content/`）：

```bash
pnpm install             # 仓库根目录（pnpm workspace 单一 store）
pnpm dev:wiki            # → http://localhost:3092
```

构建纯静态产物 + Pagefind 搜索索引（`out/`）：

```bash
pnpm --filter negentropy-wiki build   # next build（export）+ postbuild pagefind
pnpm --filter negentropy-wiki start   # 用 `serve` 本地预览 out/（:3092）
```

独立部署验证（仅 wiki 容器，断网可用）：

```bash
docker compose -f docker/docker-compose.wiki.yml up --build
```

## 关键信息

| 项 | 值 |
| :--- | :--- |
| 端口 | `3092`（容器内 `80`，静态托管） |
| 构建产物 | `out/`（纯静态 HTML + `out/pagefind/` 搜索索引） |
| 内容来源 | `content/`（由 `sync-wiki-content.sh` 从文件生成；非运行时 API） |
| 运行时依赖 | **无**（静态托管即可，零后端/DB） |
| Dockerfile | [`docker/wiki/Dockerfile`](../../docker/wiki/Dockerfile)（static-web-server 托管 `out/`） |

## 架构要点

- 数据访问层 `src/lib/wiki-api.ts` 导出 `wikiApi` 单例（类型 + 导航纯函数，client-safe）；
  实现为 `src/lib/content-source.ts` 的 `LocalContentClient`（读 `content/`，`server-only`）。
  两者接口一致，页面/generate 零耦合数据源细节。
- 内容刷新：重新生成 `content/` 并重新构建，没有运行时 ISR。
- 已移除（纯静态化）：Agent 对话、SSO 登录、评论、标注、阅读统计；搜索改 Pagefind，
  知识图谱改静态烘焙。

## 相关

- 根 [README](../../README.md) · [Wiki 部署与发布](../../docs/reference/wiki/deployment.md) · [Wiki 运维指引](../../docs/reference/wiki/ops.md)
- 主聊天前端：[`negentropy-ui`](../negentropy-ui)
- 内容包生成：[`apps/negentropy/scripts/export_wiki_files.py`](../negentropy/scripts/export_wiki_files.py)
