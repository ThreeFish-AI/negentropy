#!/usr/bin/env bash
# publish-wiki-pages.sh — 把 Wiki 发布到独立的 GitHub Pages 仓库
#
# 分两次跑。先演练：文章目录 + docs/ → content/ → next build → 跟线上比对，站点另存一份；
# 看过之后再推另存的那一份。推送时要用 WIKI_PAGES_OUT_DIR 指明推哪一份，不给就停；
# 指到别处时不查那一份演练过没有，只打一行 WARN：回滚要靠它推旧站的备份。
# 只读文件，不连数据库；可以在一份临时克隆里跑完，除了克隆和临时目录哪里都不写。
# 六种会停的情况、演练和回滚见 docs/reference/wiki/deployment.md §3。
#
# 手动执行。主站的「发布」按钮也会 spawn 本脚本，它不给 WIKI_PAGES_OUT_DIR，一上来就停。
#
# 前置：
#   - 文章目录（WIKI_LIBRARY_DIR）；docs/ 的改动都已提交并推送到 GitHub
#   - 装了 uv、pnpm，且跑过 pnpm install
#   - 对目标 Pages 仓库有 push 权限（SSH key、或 WIKI_PAGES_TOKEN/gh CLI 的 HTTPS token）
#   - 目标仓库 Settings → Pages 已选 source = 目标分支 / root
#
# 配置（环境变量）：
#   WIKI_LIBRARY_DIR   文章目录。演练时必填，除非给了 WIKI_PAGES_OUT_DIR。
#   WIKI_PAGES_OUT_DIR 一份构建好的站点。推送时必填：跳过生成和构建，直接推这一份。
#                      演练过的那一份在 .temp/wiki-pages-rehearsed；不能给 out/，本地预览也写那里。
#   WIKI_PAGES_REMOVED_OK
#                      可选；确认过可以从线上消失的网址清单，一行一个（如 negentropy/foo）。
#                      默认一个都不许消失；跟实际消失的要逐条对上，多一条少一条都停。
#   WIKI_PAGES_REPO    目标仓库（默认 ThreeFish-AI/threefish-ai.github.io）。可为
#                      git@github.com:owner/repo.git（SSH）或 https://github.com/owner/repo.git。
#   WIKI_PAGES_BRANCH  目标分支（默认 master —— GitHub user/org pages 默认分支）
#   WIKI_PAGES_TOKEN   可选；GitHub PAT/token。提供则用 HTTPS 推送（用户名 x-access-token），
#                      无需 SSH key。缺省时回退 `gh auth token`（若装了 gh CLI），再缺则用
#                      WIKI_PAGES_REPO 原样（SSH 凭证由本机 ssh-agent 提供）。
#   WIKI_PAGES_BACKUP  覆盖前是否在目标仓库备份当前分支为 <branch>-archive-<ts>（默认 1=备份）。
#   WIKI_PAGES_DRY_RUN 1 是演练：构建、比对都做，不备份、不 commit、不 push，站点留在 .temp/wiki-pages-rehearsed。
#                      0 是推送（默认），要跟 WIKI_PAGES_OUT_DIR 一起用。写成别的会停。
#
# 用法：
#   WIKI_LIBRARY_DIR=<文章目录> WIKI_PAGES_DRY_RUN=1 ./scripts/publish-wiki-pages.sh   # 演练
#   WIKI_PAGES_OUT_DIR=.temp/wiki-pages-rehearsed ./scripts/publish-wiki-pages.sh      # 推演练过的那一份

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")/.." && pwd)"

# ── 配置 ──────────────────────────────────────────────────────────────────────
WIKI_PAGES_REPO="${WIKI_PAGES_REPO:-https://github.com/ThreeFish-AI/threefish-ai.github.io.git}"
WIKI_PAGES_BRANCH="${WIKI_PAGES_BRANCH:-master}"
WIKI_PAGES_DRY_RUN="${WIKI_PAGES_DRY_RUN:-0}"
WIKI_PAGES_BACKUP="${WIKI_PAGES_BACKUP:-1}"

CONTENT_DIR="$REPO_ROOT/apps/negentropy-wiki/content"
OUT_DIR="$REPO_ROOT/apps/negentropy-wiki/out"
REHEARSED_DIR="$REPO_ROOT/.temp/wiki-pages-rehearsed"   # 演练过的站点。out/ 本地预览也会写，所以另存一份
WORK_DIR="$REPO_ROOT/.temp/wiki-pages-repo"   # 目标仓库的本地工作副本（gitignored .temp/）
BUILD_MARK="$OUT_DIR/.built-by-publish"   # 构建完放进 out/ 的标记。next build 会先整个删掉 out/，别人再构建一次它就没了
LOG_FILE="$REPO_ROOT/.temp/wiki-pages-publish.log"   # 全流程日志（后端 spawn / 手动运行统一入口）
LOCK_DIR="$REPO_ROOT/.temp/wiki-pages-publish.lock"  # 并发锁目录（mkdir 原子操作）
mkdir -p "$(dirname "$LOG_FILE")"

# 日志落盘：手动运行（stdout 为终端）时同时落盘 + 终端；被后端 spawn 时 stdout/stderr
# 已由 _maybe_spawn_pages_publish 重定向到同一 LOG_FILE，此处不再 tee（避免重复写）。
if [ -t 1 ]; then
  exec > >(tee -a "$LOG_FILE") 2>&1
fi

log() { printf '\033[34m[publish-wiki-pages]\033[0m %s\n' "$*"; }
warn() { printf '\033[33m[publish-wiki-pages] WARN:\033[0m %s\n' "$*" >&2; }
err() { printf '\033[31m[publish-wiki-pages] ERROR:\033[0m %s\n' "$*" >&2; }

# 并发锁：串行化多次 publish 触发的 spawn，避免目标 Pages 仓库 push 竞争（后写覆盖 /
# 分支冲突 / 备份分支污染）。用 mkdir 原子操作实现（portable；flock 仅 Linux，本地
# macOS 主站不可用）。拿不到锁则跳过本次——publish 幂等，下次会带上最新内容。
if ! mkdir "$LOCK_DIR" 2>/dev/null; then
  LOCK_PID="$(cat "$LOCK_DIR/pid" 2>/dev/null || true)"
  if [ -n "$LOCK_PID" ] && kill -0 "$LOCK_PID" 2>/dev/null; then
    err "另一发布进程正在运行（pid ${LOCK_PID}），跳过本次（下次 publish 会带上最新内容）。"
    exit 0
  fi
  err "检测到陈旧锁（pid ${LOCK_PID:-unknown} 已不在），清理后重试。"
  rm -rf "$LOCK_DIR"
  mkdir "$LOCK_DIR"
fi
echo "$$" > "$LOCK_DIR/pid"
trap 'rm -rf "$LOCK_DIR" "$BUILD_MARK" 2>/dev/null || true' EXIT
log "已获取发布锁（pid $$）→ $LOCK_DIR"

# 目标在 GitHub 上时用 WIKI_PAGES_TOKEN（或 gh auth token）走 HTTPS；都没有就按 WIKI_PAGES_REPO 原样推（SSH）。
# token 只留在环境变量里，git 要用时来问。拼进地址的话，.git/config 和 git 子进程的参数里都会有它。
# 前面那个空的 credential.helper 是清掉本机的凭证助手，不然用完会被存起来（macOS 上就是钥匙串）。
PUSH_URL="$WIKI_PAGES_REPO"
_use_github_token() {
  local path
  case "$WIKI_PAGES_REPO" in
    git@github.com:*)     path="${WIKI_PAGES_REPO#git@github.com:}" ;;
    https://github.com/*) path="${WIKI_PAGES_REPO#https://github.com/}" ;;
    *) return 0 ;;   # 不在 GitHub 上（如演练用的本地裸仓库）：不给 token
  esac
  if [ -z "${WIKI_PAGES_TOKEN:-}" ] && command -v gh >/dev/null 2>&1; then
    # gh 会在状态目录里记一个设备号，改放进仓库，不写 HOME。
    WIKI_PAGES_TOKEN="$(XDG_STATE_HOME="$REPO_ROOT/.temp/gh-state" gh auth token 2>/dev/null || true)"
  fi
  [ -n "${WIKI_PAGES_TOKEN:-}" ] || return 0
  # 带上用户名：有人把 https://github.com/ 配成一律改走 SSH（insteadOf），不带就会被改写，token 用不上。
  PUSH_URL="https://x-access-token@github.com/$path"
  # shellcheck disable=SC2016  # 变量名要原样交给 git，展开了就会出现在进程参数里
  export WIKI_PAGES_TOKEN GIT_CONFIG_COUNT=2 \
    GIT_CONFIG_KEY_0=credential.helper GIT_CONFIG_VALUE_0='' \
    GIT_CONFIG_KEY_1=credential.helper \
    GIT_CONFIG_VALUE_1='!f() { echo "password=$WIKI_PAGES_TOKEN"; }; f'
}

# docs/ 是直接扫磁盘收的，跟提交没提交无关：草稿也会被发上公网。未跟踪的文件要逐个列
# （只看 git diff 查不到，不带 -uall 只报到目录）；被 .gitignore 挡住的 .md 不在 git status 里，单独查。
_check_docs_committed() {
  local dirty
  dirty="$(git -C "$REPO_ROOT" -c core.quotePath=false status --porcelain --untracked-files=all -- docs \
    && git -C "$REPO_ROOT" -c core.quotePath=false ls-files --others --ignored --exclude-standard -- 'docs/*.md')"
  [ -z "$dirty" ] && return
  err "docs/ 里有没提交的文件，发布会把它们一起公开，停止："
  printf '%s\n' "$dirty" >&2
  exit 1
}

# 页面上指向源码的链接钉在 docs/ 的最后一个提交上，没推送就是一批 404。
_check_docs_pushed() {
  local origin unpushed
  origin="$(git -C "$REPO_ROOT" remote get-url origin 2>/dev/null || true)"
  case "$origin" in
    file://* | /* | .*)
      warn "origin 是本机目录（${origin}），没法确认 docs/ 的提交是不是已经在 GitHub 上。不在的话，页面上指向源码的链接会是 404。正式发布请从 GitHub 克隆。" ;;
  esac
  unpushed="$(git -C "$REPO_ROOT" -c core.quotePath=false log --format='%h %s' --name-only HEAD --not --remotes -- docs)"
  [ -z "$unpushed" ] && return
  err "docs/ 有没推送的提交，页面上指向源码的链接会打不开，停止："
  printf '%s\n' "$unpushed" >&2
  exit 1
}

# 打包进站的图也得是提交过的。被 .gitignore 挡住的、放在 docs/ 外面的，上面两道都看不到。
_check_images_committed() {
  local shipped tracked changed uncommitted
  [ -d "$CONTENT_DIR/assets/repo" ] || return 0
  shipped="$(cd "$CONTENT_DIR/assets/repo" && find . -type f | sed 's|^\./||')"
  tracked="$(git -C "$REPO_ROOT" ls-files -z | tr '\0' '\n')"
  changed="$(git -C "$REPO_ROOT" diff --name-only -z HEAD | tr '\0' '\n')"
  uncommitted="$(_only_in_first "$shipped" "$(_only_in_first "$tracked" "$changed")")"
  [ -z "$uncommitted" ] && return
  err "文章用到的这些图，git 里没有，或者改过没提交，发布会把它们一起公开，停止："
  printf '%s\n' "$uncommitted" >&2
  exit 1
}

# 这份 content/ 是哪一次生成的。每次生成都会重写 index.json，里面有时间。
_content_stamp() { cat "$CONTENT_DIR/index.json" 2>/dev/null || true; }

# 站点里的全部网址，一行一个；首页是空行。
_list_pages() {
  (cd "$1" && find . -name index.html -not -path './.git/*' | sed 's|^\./||; s|/*index\.html$||')
}

# $1 里有、$2 里没有的行。不用 diff <(…) <(…)：macOS 自带的 diff 在沙箱里读不了进程替换。
_only_in_first() {
  LC_ALL=C comm -23 <(printf '%s\n' "$1" | LC_ALL=C sort -u) <(printf '%s\n' "$2" | LC_ALL=C sort -u)
}

# 从线上消失的网址要跟 WIKI_PAGES_REMOVED_OK 逐条对上。只比数量不行：一增一减会骗过去。
_check_removed_pages() {
  local live built removed confirmed unconfirmed stale
  live="$(_list_pages "$WORK_DIR")"
  built="$(_list_pages "$OUT_DIR")"
  log "新增的网址："
  _only_in_first "$built" "$live"
  removed="$(_only_in_first "$live" "$built")"
  confirmed="$(cat "${WIKI_PAGES_REMOVED_OK:-/dev/null}")"
  unconfirmed="$(_only_in_first "$removed" "$confirmed")"
  stale="$(_only_in_first "$confirmed" "$removed")"
  [ -z "$unconfirmed$stale" ] && return
  err "从线上消失的网址跟确认过的清单（WIKI_PAGES_REMOVED_OK）对不上，停止"
  [ -z "$unconfirmed" ] || printf '没确认过、这次会消失的：\n%s\n' "$unconfirmed" >&2
  [ -z "$stale" ] || printf '清单里有、这次没消失的（上次已经删掉的，从清单里拿掉）：\n%s\n' "$stale" >&2
  exit 1
}

if [ -n "${WIKI_PAGES_REMOVED_OK:-}" ] && [ ! -f "$WIKI_PAGES_REMOVED_OK" ]; then
  err "WIKI_PAGES_REMOVED_OK 指的文件不存在：$WIKI_PAGES_REMOVED_OK"
  exit 1
fi

case "$WIKI_PAGES_DRY_RUN" in
  0 | 1) ;;
  *) err "WIKI_PAGES_DRY_RUN 只能是 0 或 1，现在是：$WIKI_PAGES_DRY_RUN"; exit 1 ;;
esac
# 「发布」按钮也停在这里：它带着后端的环境，就算里面有文章目录，也没说要推哪一份站点。
if [ "$WIKI_PAGES_DRY_RUN" = "0" ] && [ -z "${WIKI_PAGES_OUT_DIR:-}" ]; then
  err "没给 WIKI_PAGES_OUT_DIR，不能推，停止。先加上 WIKI_PAGES_DRY_RUN=1 演练，看过之后再推演练过的那一份：WIKI_PAGES_OUT_DIR='$REHEARSED_DIR'"
  exit 1
fi

if [ -n "${WIKI_PAGES_OUT_DIR:-}" ]; then
  # 演练时看过哪一份，推的就是哪一份：不重新生成，也不重新构建。
  [ ! "$WIKI_PAGES_OUT_DIR" -ef "$OUT_DIR" ] \
    || { err "WIKI_PAGES_OUT_DIR 不能是 ${OUT_DIR}：本地预览也写这里，里面可能有草稿。演练过的那一份在 ${REHEARSED_DIR}，没有就先演练一次"; exit 1; }
  OUT_DIR="$WIKI_PAGES_OUT_DIR"
  [ ! "$OUT_DIR" -ef "$WORK_DIR" ] \
    || { err "WIKI_PAGES_OUT_DIR 不能是 ${WORK_DIR}：Step 3 会先把它删掉重新克隆"; exit 1; }
  log "跳过 Step 1、2，直接用构建好的站点：$OUT_DIR"
else
  # ── Step 1: 从文件生成内容包 ──────────────────────────────────────────────────
  log "Step 1/3 文章目录 + docs/ → content/"
  rm -rf "$REHEARSED_DIR"   # 上一次演练作废：这一次没走到最后，就没有能推的
  _check_docs_committed
  _check_docs_pushed
  bash "$REPO_ROOT/scripts/sync-wiki-content.sh" || { err "内容生成失败，原因见上"; exit 1; }
  content_stamp="$(_content_stamp)"
  _check_docs_committed   # 再查一遍：上次查完到扫描 docs/ 之间，uv 可能要下载一分钟依赖
  _check_images_committed

  # ── Step 2: 构建静态产物 ──────────────────────────────────────────────────────
  log "Step 2/3 next build → out/（含 assets/ + pagefind/）"
  # 终端里设过的变量不能改变构建结果，所以固定住两个。
  # NODE_ENV：next.config.ts 只在 production 时导出静态站点，别的值也会构建成功，只是不写 out/。
  # WIKI_CONTENT_DIR：前端优先读它，设过的话，构建出来的就不是刚检查过的 content/。
  # 关掉遥测：Next.js 会为它在 HOME 里建一份配置文件。
  rm -rf "$OUT_DIR"   # 先清掉旧站点：万一构建成功却没写 out/，不能把上次预览的当成这次的
  (cd "$REPO_ROOT" && NODE_ENV=production WIKI_CONTENT_DIR="$CONTENT_DIR" NEXT_TELEMETRY_DISABLED=1 \
    pnpm --filter negentropy-wiki build) || { err "wiki 构建失败"; exit 1; }
  [ ! -d "$OUT_DIR" ] || touch "$BUILD_MARK"
fi
[ -f "$OUT_DIR/index.html" ] || { err "站点目录里没有 index.html：$OUT_DIR"; exit 1; }
if [ -n "${WIKI_PAGES_OUT_DIR:-}" ] && [ ! "$OUT_DIR" -ef "$REHEARSED_DIR" ]; then
  warn "WIKI_PAGES_OUT_DIR 指的不是 ${REHEARSED_DIR}，没查过它是不是演练出来的：$OUT_DIR"
fi

# ── Step 3: 同步 out/ 到目标 Pages 仓库并推送 ───────────────────────────────────
log "Step 3/3 同步到 $WIKI_PAGES_REPO ($WIKI_PAGES_BRANCH)"

_use_github_token

# 每次重新浅克隆，从线上现在的样子开始。
rm -rf "$WORK_DIR"; mkdir -p "$(dirname "$WORK_DIR")"
git clone --depth=1 --branch "$WIKI_PAGES_BRANCH" "$PUSH_URL" "$WORK_DIR" 2>/dev/null \
  || { err "克隆目标仓库失败（仓库/分支 $WIKI_PAGES_BRANCH 存在？凭证就绪？）"; exit 1; }

_check_removed_pages

# 全量覆盖：out/ → 工作副本；--delete 使目标仅含当前快照（连同旧站点文件一并清理）；
# 保留 .git 与 CNAME（自定义域名标记，若有）。
rsync -a --delete \
  --exclude='.git/' \
  --exclude='CNAME' \
  --exclude="/${BUILD_MARK##*/}" \
  "$OUT_DIR/" "$WORK_DIR/"

# 拷走的得是这次构建的，所以拷完再查。本地预览先重写 content/，再重建 out/；
# cli.sh 的 build 和 restart 没带文章目录时只重建 out/，content/ 看不出变化，要看标记还在不在。
if [ -z "${WIKI_PAGES_OUT_DIR:-}" ] && { [ "$(_content_stamp)" != "$content_stamp" ] || [ ! -f "$BUILD_MARK" ]; }; then
  err "演练途中有别的构建重写了 content/ 或 out/（本地预览、cli.sh build 或 restart？），拷走的可能不是检查过的那一份，停止。等它跑完再来一次"
  exit 1
fi

if [ "$WIKI_PAGES_DRY_RUN" = "1" ]; then
  log "DRY_RUN=1：跳过备份、commit 和 push"
  git -C "$WORK_DIR" status --short | sed -n '1,10p'   # 不用 head：它提前退出，pipefail 会把 SIGPIPE 当成失败
  if [ -z "${WIKI_PAGES_OUT_DIR:-}" ]; then
    # 刚拷好的这一份改个名留下，不用再拷一遍；线上的 .git 和 CNAME 不属于站点。
    rm -rf "$WORK_DIR/.git" "$WORK_DIR/CNAME"
    mv "$WORK_DIR" "$REHEARSED_DIR"
    OUT_DIR="$REHEARSED_DIR"
  fi
  log "要推这一份：去掉 WIKI_PAGES_DRY_RUN，加上 WIKI_PAGES_OUT_DIR='$OUT_DIR'，其余变量不变，再跑一次。"
  exit 0
fi

# 覆盖前备份目标分支（可逆兜底）：把当前 HEAD 推到 <branch>-archive-<ts>。
# 适用「目标分支原本有内容（如既有站点）」——一次性覆盖前留存，可随时恢复。
if [ "$WIKI_PAGES_BACKUP" = "1" ]; then
  ARCHIVE_BRANCH="${WIKI_PAGES_BRANCH}-archive-$(date -u +%Y%m%d%H%M%S)"
  if git -C "$WORK_DIR" push origin "HEAD:refs/heads/${ARCHIVE_BRANCH}" 2>/dev/null; then
    log "已备份目标分支当前内容 → ${ARCHIVE_BRANCH}"
  else
    log "备份分支推送跳过（无变更/权限不足，不阻断发布）"
  fi
fi

# .nojekyll：禁用 GitHub Pages 的 Jekyll（legacy 构建模式同样读取），
# 否则 _next/ 等下划线开头目录会被忽略（致 JS/CSS 404）。
touch "$WORK_DIR/.nojekyll"

# -f：不让本机的全局 gitignore 漏掉文件，推上去的就是 out/ 里的全部。
git -C "$WORK_DIR" add -A -f

# 幂等：无变更则跳过（buildId 绑定内容版本，内容未变则 out/ 无差异）。
if git -C "$WORK_DIR" diff --cached --quiet; then
  log "无内容变更，跳过提交。"
  exit 0
fi

git -C "$WORK_DIR" -c user.name="negentropy-wiki-bot" \
                   -c user.email="wiki-bot@threefish.ai" \
  commit -q -m "chore(wiki): sync static site $(date -u +%Y-%m-%dT%H:%M:%SZ)"
git -C "$WORK_DIR" push origin "$WIKI_PAGES_BRANCH" \
  || { err "推送失败（push 权限？分支保护？）"; exit 1; }

log "✅ 已发布到 $WIKI_PAGES_BRANCH 分支。GitHub Pages 将在数十秒内更新。"
