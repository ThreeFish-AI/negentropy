---
sidebar_position: 1
title: "Negentropy Wiki 独立部署与内容同步指引"
---
# Negentropy Wiki 独立部署与内容同步指引

> **适用对象**：部署 `negentropy-wiki`、把内容发到线上的工程师与运营。
>
> **一句话**：站点是纯静态的（`output: export`），内容全部来自文件，也就是一个文章目录加本仓库的 `docs/`。改完文件要重新生成 [`content/`](https://github.com/ThreeFish-AI/negentropy/tree/master/apps/negentropy-wiki)、重新构建、再推送才会上线。整条链路不连数据库，也不需要装后端。
>
> **相关文档**：[Wiki 运维指引](./ops.md) · [Wiki 知识发布](./user-guide/publishing.md) · [Docker 发布流水线](../../concepts/design/docker-release-pipeline.md) · [Wiki README](../../../apps/negentropy-wiki/README.md)

---

## 1. 架构前提

- **运行时零依赖**：无 Node 服务端、无后端 API 调用、无数据库访问。产物是纯静态 HTML/CSS/JS（`apps/negentropy-wiki/out/`），可由任意静态托管（nginx / static-web-server / CDN / GitHub Pages）提供服务。
- **构建时只读「内容根」**：`next build` 读取内容根里的静态内容包，烘焙成静态 HTML。内容根按三级顺序解析（`content-source.ts` 的 `resolveContentDir`）：
  - `WIKI_CONTENT_DIR`（显式指定）> `content/`（生成脚本写到这里，**整体 gitignored**，存在 `index.json` 时采用）> [`content.fixture/`](../../../apps/negentropy-wiki/content.fixture/)（仓库内的样例内容，**入 git**，兜底用）。
  - 生成脚本只覆盖 `content/`，不碰 `content.fixture/`。发布脚本构建时也固定读 `content/`，不认终端里设过的 `WIKI_CONTENT_DIR`。内容包的 schema 见 [`content.fixture/README.md`](../../../apps/negentropy-wiki/content.fixture/README.md)。
- **内容更新 = 重建**：没有运行时刷新。改了文章或 `docs/`，要重新生成 `content/` 并重新构建才会上线。

### 1.1 数据流（文件 → 上线）

![Wiki 生产拓扑：文章目录（WIKI_LIBRARY_DIR）和本仓库 docs/ 由 sync-wiki-content.sh 检查后生成 content/ 内容包，next build 加 pagefind 构建出纯静态的 out/，再从三个出口上线：publish-wiki-pages.sh 推到 GitHub Pages 供公网访客访问，本地 serve 在 :3092 预览，或打进 Docker 镜像、传到自己的静态托管。整条链路不连数据库、不装后端。](../../assets/architecture/wiki/deployment--production-topology-dark.png)

> 图源（可 diff 文本）：[`deployment--production-topology.mmd`](../../assets/mermaid/wiki/deployment--production-topology.mmd) · 交互版（下载到本地打开）：[`deployment--production-topology.html`](../../assets/architecture/wiki/deployment--production-topology.html)

> **边界**：`content/` 是发布边界。前面的生成脚本只读文件，后面的 wiki 构建和运行只认 `content/`，两边都不知道数据库的存在。

---

## 2. 独立部署 negentropy-wiki

### 2.1 前置：构建产物形态

| 产物 | 路径 | 说明 |
| --- | --- | --- |
| 静态产物 | `apps/negentropy-wiki/out/` | `next build`（`output: export`）输出，含全部预渲染 HTML |
| 搜索索引 | `out/pagefind/` | `postbuild`（`pagefind --site out`）生成，**必须随 `out/` 一起部署**，否则全文搜索失效 |
| 真实内容（构建输入） | `apps/negentropy-wiki/content/` | 由 `sync-wiki-content.sh` 生成，**整体 gitignored** |
| fixture（构建兜底） | `apps/negentropy-wiki/content.fixture/` | 开发种子，**入 git**；`content/` 缺失时构建自动回退（见 [§1 内容根解析](#1-架构前提)） |

构建命令（仓库根目录）：

```bash
pnpm install --frozen-lockfile
pnpm --filter negentropy-wiki build      # next build（export）+ postbuild pagefind
```

### 2.2 方式 A：Docker 全链路（推荐）

独立 Dockerfile：[`docker/wiki/Dockerfile`](../../../docker/wiki/Dockerfile)（多阶段：deps → builder 产出 `out/` → runtime 用 `static-web-server` 托管，**无 Node 运行时**）。

**① 本地构建镜像**（要带真实内容，先按 [§3.4](#34-手动快照部署镜像或自己的静态托管) 生成 `content/`）

```bash
# 仓库根目录；<tag> 例如 latest / 日期 / commit
docker build -f docker/wiki/Dockerfile -t threefishai/negentropy-wiki:<tag> .
```

**② 运行（单容器）**

```bash
docker run -d --name negentropy-wiki \
  -p 8080:80 --restart unless-stopped \
  threefishai/negentropy-wiki:<tag>
# 访问 http://<host>:8080/
```

**③ 独立 compose（验证独立性，无 backend/ui/postgres）**

```bash
docker compose -f docker/docker-compose.wiki.yml up -d --build
# 见 docker/docker-compose.wiki.yml：仅 wiki 服务，端口 3092:80
```

**④ 完整栈**：根 [`docker-compose.yml`](../../../docker/docker-compose.yml) 中 `wiki` 服务已**无 `depends_on`**，可与 backend/ui 同栈部署，也可独立拉起。

**配置要点**：

| 项 | 值 |
| --- | --- |
| 容器端口 | `80`（static-web-server），宿主机任意（如 `8080`/`3092`） |
| 环境变量 | **无需任何 env**（纯静态） |
| 健康检查 | HTTP `GET /` 返回 200 |
| 重启策略 | `unless-stopped` |

**镜像发布通道（CI）**：`reusable-negentropy-docker.yml` 在 release 流水线构建并推送多架构镜像到 `docker.io/threefishai/negentropy-wiki`。详见 [Docker 发布流水线](../../concepts/design/docker-release-pipeline.md)。CI 从仓库检出构建，而 `content/` 不入 git，所以这个镜像里只有 `content.fixture/` 的样例内容。

### 2.3 方式 B：通用静态托管（直接托管 `out/`）

不想用 Docker 时，把 `out/` 作为纯静态资源托管到任意静态服务器/CDN。

**① 构建产物**：`pnpm --filter negentropy-wiki build` → `apps/negentropy-wiki/out/`。

**② nginx 示例**（`trailingSlash:true` 已生成目录式 HTML，无需 SPA fallback）：

```nginx
server {
  listen 80;
  server_name wiki.example.com;
  root /var/www/negentropy-wiki/out;   # 指向 out/
  index index.html;                    # 显式声明：使 $uri/ 能解析到目录 index.html

  # 目录式 HTML：/pub/entry/ → /pub/entry/index.html。
  # try_files 的 $uri/ 分支使「无尾斜杠」请求（如 /pub/entry）也能内部命中目录 index，
  # 故无论链接是否带尾斜杠均可访问（静态导出不产出 .html，无需 $uri.html）。
  location / {
    try_files $uri $uri/ =404;

    # 可选 SEO 规范化：把无尾斜杠的目录型 URL 301 到尾斜杠（单一规范 URL）。
    # 启用后上述 try_files 的无尾斜杠兜底可移除。
    # rewrite ^([^.]*[^/])$ $1/ permanent;
  }

  # pagefind 搜索索引（随 out/ 一起部署）
  location /pagefind/ { add_header Cache-Control "public, max-age=3600"; }

  # 静态资源长缓存
  location /_next/static/ { add_header Cache-Control "public, max-age=31536000, immutable"; }

  gzip on;
  gzip_types text/css application/javascript application/json image/svg+xml;
}
```

**③ CDN / 对象存储**（Cloudflare / CloudFront / OSS）：上传 `out/` **全量**（务必包含 `out/pagefind/`）。设置默认根对象为 `index.html`。

**④ GitHub Pages**（本项目的线上站点走 [§3.5b](#35b-发布到-github-pages)，这里说的是部署到别的仓库）：把 `out/` 推到 `gh-pages` 分支（或用 [peaceiris/actions-gh-pages](https://github.com/peaceiris/actions-gh-pages)）。**注意 base path**：若部署在子路径（`user.github.io/repo/`），需在 `next.config.ts` 配 `basePath` 后重新构建。

### 2.4 反向代理 / HTTPS（可选）

前置 Caddy / Traefik / nginx 终止 TLS，反代到 wiki 容器的 `80`：

```nginx
server {
  listen 443 ssl http2;
  server_name wiki.example.com;
  # ... ssl 证书 ...
  location / { proxy_pass http://negentropy-wiki:80; }
}
```

---

## 3. 内容同步与发布

### 3.1 原理

wiki 构建时只读 `content/`，内容上线要两步：

1. **生成**：[`sync-wiki-content.sh`](../../../scripts/sync-wiki-content.sh) 调 [`export_wiki_files.py`](../../../apps/negentropy/scripts/export_wiki_files.py)，把文章目录和 `docs/` 写成 `content/`。文章目录发到 `/<slug>/…`（`slug` 写在目录里），`docs/` 发到 `/negentropy/…`。
2. **构建**：`next build` 把 `content/` 烘焙进 `out/`，`pagefind` 建搜索索引。之后推到 GitHub Pages，或者打进镜像。

生成脚本自己的几个小依赖写在脚本头里，版本锁在 `export_wiki_files.py.lock`，由 `uv` 在第一次跑时下载，不需要后端的 `.venv`。检查没通过时直接停，上一次生成的 `content/` 原样不动。

### 3.2 路径选型矩阵

| 要做的事 | 走哪条 | 详见 |
| --- | --- | --- |
| 发布到线上 `threefish-ai.github.io` | `publish-wiki-pages.sh`：先演练，再推演练过的那一份 | [§3.5b](#35b-发布到-github-pages) |
| 在本机看效果 | `build-wiki-local.sh` | [§3.5](#35-本地预览) |
| 打成镜像，或传到自己的静态托管 | `sync-wiki-content.sh` + 自己构建 | [§3.4](#34-手动快照部署镜像或自己的静态托管) |

### 3.3 文章目录的格式

`WIKI_LIBRARY_DIR` 指向的目录在仓库之外，仓库只认下面这个格式：

```text
<文章目录>/
├── _publication_.json      必须有：名称、网址前缀、版本
├── graph.json              必须有：知识图谱页的数据
├── assets/                 图片，原样上线到 /assets/…
└── paper/
    ├── _category_.json     可选：目录的显示名和序号
    └── attention.md        上线后是 /<slug>/paper/attention/
```

**`_publication_.json`** 必填 `id`（UUID）、`name`、`slug`、`version`，可选 `description`、`published_at`、`theme`（前端目前不读）。`slug` 是网址前缀，只能用小写字母、数字、点和连字符。

**`graph.json`** 的结构见 [`wiki-graph-types.ts`](../../../apps/negentropy-wiki/src/lib/wiki-graph-types.ts) 的 `WikiGraphResponse`。缺了它会停，因为前端遇到缺文件只会显示「暂未构建知识图谱」，不报错。确实没有图谱时放一行 `{"status": "no_kg"}`。

**`_category_.json`** 的 `label`、`position`、`description` 都可选，不写 `label` 就显示目录名；`description` 同样只有第一级目录用得到。

**文章**是带 front matter 的 `.md`，正文不能是空的：

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| `title` | 是 | 页面标题。含冒号时要加引号，否则整段 front matter 解析失败，会按「没有 title」停下 |
| `sidebar_position` | 否 | 数字，可以是小数 |
| `id` | 否 | UUID；不写就按路径算，文件改名后会变 |
| `document_id` | 否 | 来源文档的 id；不写就按路径算 |
| `description` | 否 | 首页卡片上的描述，只有根下第一级的文章用得到 |
| `author_name`、`author_url`、`source_url`、`published_at` | 否 | 文章页上方的作者、来源和日期 |
| `source_file` | 否 | 原始文件名；不写就用 `.md` 的文件名 |

- **网址**由目录名和文件名决定：转小写，空格和下划线变连字符，剩下的只保留 `a-z`、`0-9`、点和连字符。整个名字都是中文会变成 `untitled`，所以文件名用英文；中文标题写在 `title` 里。
- **排序**：同一级的文章和目录按 `sidebar_position` / `position` 从小到大，没写的排最后，一样大的按文件名自然序（`2-` 在 `10-` 前面）。
- **图片**放在根下的 `assets/`，正文里的图片地址写成站内地址 `/assets/a/b.png`，不支持相对路径。地址里有空格或括号时用尖括号包起来，写成 `</assets/a/图 1.png>`。只支持行内写法（说明和地址写在一起）和 `<img>` 标签。引用式写法（正文写 `![说明][图1]`，地址单列在文末）查不了缺图，见到就停，`docs/` 里的文章也一样。
- **忽略**点开头的文件和目录（`assets/` 里的也一样）、不是 `.md` 的文件；没有文章的目录不进导航。

### 3.4 手动快照部署（镜像或自己的静态托管）

```bash
# 仓库根目录：先生成 content/，再构建镜像
WIKI_LIBRARY_DIR=<文章目录> ./scripts/sync-wiki-content.sh
docker build -f docker/wiki/Dockerfile -t threefishai/negentropy-wiki:<tag> .
docker push threefishai/negentropy-wiki:<tag>      # 首次要先 docker login

# 远程主机：拉取运行，再确认能打开
docker run -d --name negentropy-wiki -p 80:80 --restart unless-stopped \
  threefishai/negentropy-wiki:<tag>
curl -s -o /dev/null -w "%{http_code}\n" http://<远程主机>/<slug>/   # 期望 200
```

先后顺序不能反。Dockerfile 里没有生成这一步：构建时仓库里有 `content/` 就带进去，没有就退回 `content.fixture/`，出来的镜像只有样例内容。

不用 Docker 时，把 `docker build` 换成 `pnpm --filter negentropy-wiki build`，再把 `apps/negentropy-wiki/out/` 整个传上去（见 [§2.3](#23-方式-b通用静态托管直接托管-out)）。

`sync-wiki-content.sh` 单独跑时只做内容本身的检查（图片、必填字段、空正文、`id` 和网址撞车），不查 `docs/` 和图有没有提交，也不跟线上比对网址。

### 3.5 本地预览

```bash
WIKI_LIBRARY_DIR=<文章目录> ./scripts/build-wiki-local.sh
pnpm --filter negentropy-wiki start      # http://localhost:3092
```

[`build-wiki-local.sh`](../../../scripts/build-wiki-local.sh) 只写本机的 `content/` 和 `out/`，所以不拦 `docs/` 里没提交的草稿，适合边写边看。演练也用这两个目录：演练还没跑完时，别预览，也别跑 `cli.sh` 的 `build` 和 `restart`。它们会重写 `out/`，那次演练会停下来，要重跑。

`./scripts/cli.sh restart` 也会生成并重建 wiki，再把主站一起重启。没设 `WIKI_LIBRARY_DIR` 时它只打一条 WARN，沿用上一次的 `content/`。这个变量只用来生成内容，不会传给它启动的后端。

### 3.5b 发布到 GitHub Pages

[`publish-wiki-pages.sh`](../../../scripts/publish-wiki-pages.sh) 把站点推到 [`threefish-ai.github.io`](https://github.com/ThreeFish-AI/threefish-ai.github.io) 的 `master`，数十秒后 <https://threefish-ai.github.io/> 更新。

![发布到 GitHub Pages 分两次跑。第一次是演练：检查文章目录、docs/ 和每一张图，生成 content/，构建 out/，跟线上仓库逐条比对网址，都对得上就另存一份到 .temp/wiki-pages-rehearsed，停下等人看。第二次用 WIKI_PAGES_OUT_DIR 指过去，推另存的那一份：不重新生成和构建，再比一遍网址，备份旧站后 rsync 覆盖并推送 master，由 GitHub Pages 上线。内容不对或网址对不上，都停在推送之前。](../../assets/architecture/wiki/deployment--local-build-dark.png)

> 图源（可 diff 文本）：[`deployment--local-build.mmd`](../../assets/mermaid/wiki/deployment--local-build.mmd) · 交互版（下载到本地打开）：[`deployment--local-build.html`](../../assets/architecture/wiki/deployment--local-build.html)

#### 前置

- 装了 `uv`、`pnpm`、`git`、`rsync`，仓库里跑过 `pnpm install`。
- 对目标仓库有 push 权限。凭证依次取 `WIKI_PAGES_TOKEN`、`gh auth token`，都没有就按 `WIKI_PAGES_REPO` 原样推（写成 `git@github.com:…` 时走 SSH key）。跑过 `gh auth login` 就不用再配。
- 目标仓库 Settings → Pages 的 Source 选 `Deploy from a branch`，分支 `master` / root。

#### 第一步：演练

```bash
WIKI_LIBRARY_DIR=<文章目录> WIKI_PAGES_DRY_RUN=1 ./scripts/publish-wiki-pages.sh
```

演练会生成、构建、克隆线上仓库、比对网址，停在提交和推送之前，整次一到两分钟。通过之后，这一份站点另存到 `.temp/wiki-pages-rehearsed/`，下一步推的就是它。不用 `apps/negentropy-wiki/out/`，是因为本地预览也写那里，里面可能有草稿。推之前打开看一遍：

```bash
pnpm --filter negentropy-wiki exec serve "$PWD/.temp/wiki-pages-rehearsed" -l 3092      # http://localhost:3092
```

有网址会从线上消失时，演练会停下来逐条列出，这一份也不会另存。确认该删的，原样存成一个文件，一行一个（比如 `negentropy/research/foo`），加上 `WIKI_PAGES_REMOVED_OK=<清单文件>` 再演练一次。

#### 第二步：推演练过的那一份

```bash
WIKI_PAGES_OUT_DIR=.temp/wiki-pages-rehearsed WIKI_PAGES_REMOVED_OK=<清单文件> \
  ./scripts/publish-wiki-pages.sh
```

推送只认 `WIKI_PAGES_OUT_DIR` 指的那一份，不给就停。给了就跳过生成和构建，推上去的跟演练时看的是同一批文件，`docs/` 和图的检查也随之跳过。它指到本仓库的 `apps/negentropy-wiki/out/` 会停；指到 `.temp/wiki-pages-rehearsed` 以外的别处，脚本不查那一份演练过没有，只打一行 WARN，因为回滚要靠它推旧站的备份。网址还会再比一遍，因为两次之间线上可能变了。没有要删的网址就不带 `WIKI_PAGES_REMOVED_OK`。推送成功后这份清单作废：里面的网址已经不在线上，下次还带着它会停。

#### 会停的六种情况

都停在推送之前，前四种停在构建之前。脚本以非零退出码结束，并列出具体是哪个文件、哪张图、哪个网址。

| 情况 | 报错里的关键一句 | 怎么办 |
| --- | --- | --- |
| 没给文章目录 | `环境变量 WIKI_LIBRARY_DIR 要指向文章目录` | 设好再跑。它没有默认值，因为少了这个目录，里面的文章会整批从线上消失 |
| `docs/` 里有没提交的草稿 | `docs/ 里有没提交的文件，发布会把它们一起公开` | 提交，或者挪出 `docs/`。`docs/` 是直接扫磁盘收的，没进 git 的、被 `.gitignore` 挡住的 `.md` 都会被发上公网 |
| `docs/` 有没推送的提交 | `docs/ 有没推送的提交` | 先推送。页面上指向源码的链接钉在最后一个改 `docs/` 的提交上，没推送就是一批 404 |
| 文章里的图打不开 | `N 处图片上线后打不开`，每行是 `文章 → 图片地址` | 补图或改地址。文件名大小写也要一致；站外的图不查，但指回本仓库 GitHub 地址的算打不开 |
| 少了一篇文章 | `没确认过、这次会消失的` | 不该删就把文章放回去；该删就写进清单 |
| 消失的网址跟清单对不上 | 同上，另有 `清单里有、这次没消失的` | 逐条核对。只有数量相同不算对上 |

生成时遇到下面这些也会停：`_publication_.json` 或 `graph.json` 缺失、文章没有 `title` 或正文是空的、图用了引用式写法、`id` 不是 UUID、两篇的 `id` 或网址相同、一篇文章都没有。演练时还多查两样：`docs/` 的文章用到的图，在 git 里没有、或者改过没提交，会逐张列出；跑到一半 `content/` 或 `out/` 被别的构建重写过，这一份作废，重跑一次。

#### 在临时克隆里发布

整条流程可以在一份临时克隆里跑完，不往 HOME 写任何文件：

```bash
T=$(mktemp -d)
export XDG_CACHE_HOME="$T/cache" XDG_STATE_HOME="$T/state"   # pnpm 的缓存和状态文件
git clone --single-branch --branch <分支> https://github.com/ThreeFish-AI/negentropy.git "$T/negentropy"
cd "$T/negentropy"
pnpm install --frozen-lockfile --filter 'negentropy-wiki...' --store-dir "$T/pnpm-store"
# 接着跑上面的两步；全部做完再 rm -rf "$T"
```

- 要从 GitHub 克隆，别图快去克隆本机已有的那一份：那样「没推送」只能对着本机那份查，提交在不在 GitHub 上看不出来。脚本会打一行 WARN，但不停。
- 依赖约 1.6 GB，第一次下载要几分钟。
- 不要用 `--depth 1`：浅克隆里「最后一个改 `docs/` 的提交」永远是最新那个提交，仓库里改任何东西都会让全站的源码链接跟着变，内容没动也会推一次。
- 脚本自己要写的都在克隆的 `.temp/` 里：`uv` 的缓存和它按需下载的 Python、`gh` 的状态、线上仓库的工作副本。推送用的 token 只留在环境变量里，不写进这个工作副本的 `.git/config`，不出现在日志和命令行参数里，也不会被本机的凭证助手存下来。

#### 关键细节

- **`.nojekyll`**：脚本自动写。没有它，GitHub Pages 会忽略 `_next/` 等下划线开头的目录，JS/CSS 全部 404。
- **全量覆盖**：`rsync --delete` 用要推的那份站点覆盖目标分支，只保留 `.git` 和 `CNAME`。
- **备份**：推送前把目标分支当前内容推到 `<branch>-archive-<时间戳>`，回滚就靠它（见 [§3.6](#36-内容刷新语义)）。这一步失败只记一行日志、不拦发布，推完看一眼日志里有没有「已备份」。
- **幂等**：内容没变时不提交，但备份分支照样会建一个。
- **并发**：用 `.temp/wiki-pages-publish.lock` 串行。已经有一个在跑时，后来的直接跳过并以 0 退出，所以看结果要看日志，不能只看退出码。
- **日志**：在终端里跑时同时写进 `.temp/wiki-pages-publish.log`，里面不含 token。

### 3.6 内容刷新语义

- **改了文件不会自己上线**：没有运行时 ISR，也没有定时任务，每次都要走 [§3.5b](#35b-发布到-github-pages) 或 [§3.4](#34-手动快照部署镜像或自己的静态托管)。
- **回滚 Pages**：把备份分支当成构建好的站点推回去，脚本会打一行 WARN，说没查过这一份是不是演练出来的，这里不用管。上次新增的网址会从线上消失，所以同样要先确认清单：

  ```bash
  T=$(mktemp -d)
  git clone --depth 1 --branch master-archive-<时间戳> \
    https://github.com/ThreeFish-AI/threefish-ai.github.io.git "$T/old-site"
  WIKI_PAGES_OUT_DIR="$T/old-site" WIKI_PAGES_REMOVED_OK=<清单文件> ./scripts/publish-wiki-pages.sh
  ```

- **回滚镜像**：重新部署旧 tag。

### 3.7 主站「发布」按钮和 CI 工作流推不上线

- **「发布」按钮**：主站 `/knowledge/wiki` 的按钮会在后台拉起脚本，生产环境是 `publish-wiki-pages.sh`，测试环境是 `build-wiki-local.sh`。前一个要 `WIKI_PAGES_OUT_DIR` 指明推哪一份站点，后一个要 `WIKI_LIBRARY_DIR`，按钮都不给，`cli.sh` 启动后端时也会去掉这两个变量。所以前一个一上来就停，后一个停在 Step 1，线上和本地站点都不变。后端不等脚本的结果，所以界面仍会提示「发布成功」；真实结果在 `.temp/wiki-pages-publish.log` 和 `.temp/wiki-local-rebuild.log`。按钮里勾选的 Catalog 节点只写进数据库，不会进站点。
- **CI**：[`wiki-content-export.yml`](../../../.github/workflows/wiki-content-export.yml) 走的是 [`export_wiki_content.py`](../../../apps/negentropy/scripts/export_wiki_content.py)，要连主站数据库，导出的 `content/` 又被 gitignore，提交不进仓库。不要给后端配 `NE_KNOWLEDGE_WIKI_REDEPLOY__URL` 去触发它。

---

## 4. 配置参考

### 4.1 发布脚本的环境变量

| 变量 | 默认 | 说明 |
| --- | --- | --- |
| `WIKI_LIBRARY_DIR` | 无，演练时必填 | 文章目录，格式见 [§3.3](#33-文章目录的格式)。给了 `WIKI_PAGES_OUT_DIR` 时不用 |
| `WIKI_PAGES_DRY_RUN` | `0` | `1` 是演练，停在提交和推送之前；`0` 是推送，要同时给 `WIKI_PAGES_OUT_DIR`。写成别的值会停 |
| `WIKI_PAGES_OUT_DIR` | 无，推送时必填 | 一份构建好的站点；给了就跳过生成和构建，直接推它。演练过的那一份在 `.temp/wiki-pages-rehearsed`，不能指到 `apps/negentropy-wiki/out`，指到别处会打一行 WARN |
| `WIKI_PAGES_REMOVED_OK` | 空，一个网址都不许消失 | 确认过可以消失的网址清单，一行一个，跟实际消失的逐条对上才放行 |
| `WIKI_PAGES_REPO` | `https://github.com/ThreeFish-AI/threefish-ai.github.io.git` | 目标仓库，SSH 或 HTTPS 地址 |
| `WIKI_PAGES_BRANCH` | `master` | 目标分支 |
| `WIKI_PAGES_TOKEN` | 空，取 `gh auth token` | HTTPS 推送用的 GitHub token |
| `WIKI_PAGES_BACKUP` | `1` | 推送前备份目标分支 |
| `UV_CACHE_DIR` | 仓库的 `.temp/uv-cache` | 生成脚本的依赖缓存 |

`sync-wiki-content.sh` 和 `build-wiki-local.sh` 只用到 `WIKI_LIBRARY_DIR` 和 `UV_CACHE_DIR`。

### 4.2 `docs/` 收录哪些文章

由 [`WikiDocsSyncSettings`](../../../apps/negentropy/src/negentropy/config/knowledge.py) 决定，跑脚本时用环境变量覆盖，前缀都是 `NE_KNOWLEDGE_WIKI_DOCS_SYNC__`。列表写成 JSON 数组，会整个替换默认值。有两项跟别的不一样：`EXCLUDE_SUFFIXES` 只认环境变量，写在 `~/.negentropy/config.yaml` 里的会被脚本的默认值盖掉，那里排除过的文章会发出去；`docs/` 固定取脚本所在的这份仓库，设 `DOCS_ROOT` 不管用。

| 后缀 | 默认 | 说明 |
| --- | --- | --- |
| `INCLUDE_DIRS` | `["concepts","reference","research"]` | 收录的一级子目录；`docs/README.md` 作首页 |
| `EXCLUDE_DIR_NAMES` | `["zh-CN"]` | 任意层级按目录名排除 |
| `EXCLUDE_SUFFIXES` | `[".zh.md","230-customer-domain-long-memory-2027-planning.md"]` | 按文件名结尾排除。默认不发的是 `.zh.md` 结尾的译本，和一篇还没定稿的规划草案。临时不发某一篇，就把它的文件名加进来，默认的两项要一起写上，漏写就会被发出去 |
| `GITHUB_REF` | 最后一个改 `docs/` 的提交 | 页面上指向源码的链接用哪个版本 |

### 4.3 图片去了哪里

| 图在哪里 | 线上地址 |
| --- | --- |
| 文章目录的 `assets/a/b.png` | `/assets/a/b.png` |
| `docs/` 用相对路径引用的仓库内图片，要提交过 | `/assets/repo/<仓库内路径>` |
| 站外的图 | 原样保留，不检查 |

前两种都打包进站点，线上不从 GitHub raw 取图，仓库转私有或文件挪了地方都不影响已经发布的页面。图片先写进 `content/assets/`，再由 `prebuild` / `predev` 钩子 [`sync-assets.mjs`](../../../apps/negentropy-wiki/scripts/sync-assets.mjs) 同步到 `public/assets/`；用 `pnpm dev` 预览时，重新生成后要重启才看得到新图。

### 4.4 发布幂等（buildId）

`next.config.ts` 的 `generateBuildId` 用内容包里各 publication 的 `(slug, id, version)` 算出 buildId，不掺时间戳。同一份内容换个目录重新克隆、重新构建，`out/` 一个字节都不差，推送时就会跳过提交。改了文章却忘了加 `version` 也照样会发：buildId 不变，页面内容变了。

---

## 5. 验证与故障排除

### 5.1 独立性铁证

```bash
# 完全断网运行，仍能渲染内容（证明零运行时后端/DB 依赖）
docker run --rm -p 8080:80 --network none threefishai/negentropy-wiki:<tag> &
curl -s http://localhost:8080/            # 200 + 含真实文章
```

### 5.2 内容不对时查哪里

| 现象 | 排查 |
| --- | --- |
| 线上没更新 | 看 `.temp/wiki-pages-publish.log` 停在哪一步，对照 [§3.5b](#35b-发布到-github-pages) 的六种情况；日志显示推送成功而页面没变，看目标仓库的 Pages 部署记录 |
| 从界面点了「发布」却没变化 | 按钮推不上线，见 [§3.7](#37-主站发布按钮和-ci-工作流推不上线) |
| 首页只有样例内容 | 构建时没有 `content/index.json`，用了 `content.fixture/`。先跑 `sync-wiki-content.sh` 再构建 |
| 某篇文章 404 | 网址由目录名和文件名决定（[§3.3](#33-文章目录的格式)），在 `content/publications/<slug>/entries-index.json` 里查它实际的 `entry_slug` |
| 图片不显示 | 站内的图在生成时全部查过，线上缺图先看 `out/assets/` 有没有一起上传；`pnpm dev` 预览要重启 |
| 搜索框无效 | `out/pagefind/` 是否一起部署（Docker 镜像已含；静态托管需手动上传） |

### 5.3 其他

- **端口/反代 404**：`trailingSlash:true` 生成目录式 HTML（`/pub/entry/`），静态层 `try_files $uri $uri/ =404` + `index index.html` 即可，无尾斜杠请求亦能命中目录 index，无需 SPA fallback。

---

> 编辑本文档时，同步检查 [`ops.md`](./ops.md) §5/§6 与 [`publishing.md`](./user-guide/publishing.md) §8 的指针是否一致（本文档为部署 + 内容同步的单一事实源）。
