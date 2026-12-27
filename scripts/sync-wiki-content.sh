#!/usr/bin/env bash
# sync-wiki-content.sh — 从文件生成 Wiki 内容包到 apps/negentropy-wiki/content/
#
# wiki 是纯静态站，构建时只读 content/。内容有两个来源：WIKI_LIBRARY_DIR 指的文章目录，
# 和本仓库的 docs/。不连数据库，也不需要后端的 .venv。
# 文章目录的格式、整条发布流程见 docs/reference/wiki/deployment.md §3。
#
# 前置：装了 uv。首次运行要联网下载 export_wiki_files.py.lock 锁定的十个小包。
#
# 配置（环境变量）：
#   WIKI_LIBRARY_DIR  必填；文章目录。
#   UV_CACHE_DIR      可选；uv 的缓存，默认放仓库的 .temp/，不写 HOME。
#
# 用法：
#   WIKI_LIBRARY_DIR=<文章目录> ./scripts/sync-wiki-content.sh
#   # 之后重新构建 wiki：pnpm --filter negentropy-wiki build  （或 ./scripts/cli.sh restart）
#
# 注意：content/ 整体 gitignored，生成的内容勿提交；检查没通过时，原来那份 content/ 不动。

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")/.." && pwd)"

# 不给默认值，也不能只用 docs/ 凑合：少了这个目录，里面的文章会整批从线上消失。
if [ ! -d "${WIKI_LIBRARY_DIR:-}" ]; then
  printf '[sync-wiki-content] ERROR: 环境变量 WIKI_LIBRARY_DIR 要指向文章目录，现在是：%s\n' \
    "${WIKI_LIBRARY_DIR:-（没设）}" >&2
  exit 1
fi
LIBRARY_DIR="$(cd "$WIKI_LIBRARY_DIR" && pwd)"

# 本机可能有给后端用的 ~/.negentropy/config.yaml。里面已退役的 artifact_backend（如 gcs）、
# 写到别处的日志都跟这里无关，不能让它们挡住导出。
export NE_SVC_ARTIFACT_BACKEND="${NE_SVC_ARTIFACT_BACKEND:-inmemory}"
export NE_LOG_SINKS="${NE_LOG_SINKS:-stdio}"

# docs/ 只认这份仓库里的：别处配过 docs_root 的话，发出去的会是另一份 docs/。
export NE_KNOWLEDGE_WIKI_DOCS_SYNC__DOCS_ROOT="$REPO_ROOT/docs"

# 默认不发的：.zh.md 是配置里本来就排除的，另一篇是还没定稿的规划草案。外面设了就整个换成外面的。
if [ -z "${NE_KNOWLEDGE_WIKI_DOCS_SYNC__EXCLUDE_SUFFIXES:-}" ]; then
  export NE_KNOWLEDGE_WIKI_DOCS_SYNC__EXCLUDE_SUFFIXES='[".zh.md", "230-customer-domain-long-memory-2027-planning.md"]'
fi

# 页面上指向源码的链接钉到最后一次改 docs/ 的提交：不用等合并，docs/ 没变时链接也不变。
if [ -z "${NE_KNOWLEDGE_WIKI_DOCS_SYNC__GITHUB_REF:-}" ]; then
  NE_KNOWLEDGE_WIKI_DOCS_SYNC__GITHUB_REF="$(git -C "$REPO_ROOT" log -1 --format=%H -- docs)"
  export NE_KNOWLEDGE_WIKI_DOCS_SYNC__GITHUB_REF
fi

# uv 默认往 HOME 写缓存。本机没有 Python 3.13 时它还会自己下载一份，也改放进仓库。
# 版本号跟导出脚本头里的一致；不用 `uv python find --script` 去读：那种写法找不到就当场下载到 HOME。
export UV_CACHE_DIR="${UV_CACHE_DIR:-$REPO_ROOT/.temp/uv-cache}"
if ! uv python find '>=3.13,<3.14' >/dev/null 2>&1; then
  export UV_PYTHON_INSTALL_DIR="${UV_PYTHON_INSTALL_DIR:-$REPO_ROOT/.temp/uv-python}"
fi

cd "$REPO_ROOT/apps/negentropy"
uv run --locked --script scripts/export_wiki_files.py \
  --library "$LIBRARY_DIR" \
  --out "$REPO_ROOT/apps/negentropy-wiki/content"

cat <<'EOT'
[sync-wiki-content] content/ 已更新（含图片 content/assets/）。
  - wiki 用 pnpm dev 运行：请重启 pnpm dev 以加载新图片（predev 同步 public/assets/）；
  - wiki 用 serve out 托管：请重新 pnpm --filter negentropy-wiki build 后 pnpm start。
EOT
