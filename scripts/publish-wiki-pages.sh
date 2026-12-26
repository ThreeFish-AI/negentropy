#!/usr/bin/env bash
# publish-wiki-pages.sh — 本地一键把 Wiki 发布到独立 GitHub Pages 仓库
#
# 链路：文章目录 + docs/ → content/ → next build → 推 out/ 到 Pages 仓库分支。
# 只读文件，不连数据库；可以在一份临时克隆里跑完，除了克隆和临时目录哪里都不写。
# 六种会停的情况、演练和回滚见 docs/reference/wiki/deployment.md §3。
#
# 手动执行。主站的「发布」按钮也会 spawn 本脚本，但后端没有 WIKI_LIBRARY_DIR，会停在 Step 1。
#
# 前置：
#   - 文章目录（WIKI_LIBRARY_DIR）；docs/ 的改动都已提交并推送
#   - 装了 uv、pnpm，且跑过 pnpm install
#   - 对目标 Pages 仓库有 push 权限（SSH key、或 WIKI_PAGES_TOKEN/gh CLI 的 HTTPS token）
#   - 目标仓库 Settings → Pages 已选 source = 目标分支 / root
#
# 配置（环境变量）：
#   WIKI_LIBRARY_DIR   文章目录。必填，除非给了 WIKI_PAGES_OUT_DIR。
#   WIKI_PAGES_OUT_DIR 可选；一份构建好的站点。给了就跳过生成和构建，直接推这一份。
#   WIKI_PAGES_REMOVED_OK
#                      可选；确认过可以从线上消失的网址清单，一行一个（如 negentropy/foo）。
#                      默认一个都不许消失；跟实际消失的要逐条对上，多一条少一条都停。
#   WIKI_PAGES_REPO    目标仓库（默认 ThreeFish-AI/threefish-ai.github.io）。可为
#                      git@github.com:owner/repo.git（SSH）或 https://github.com/owner/repo.git。
#   WIKI_PAGES_BRANCH  目标分支（默认 master —— GitHub user/org pages 默认分支）
#   WIKI_PAGES_TOKEN   可选；GitHub PAT/token。提供则用 HTTPS + token 推送（x-access-token），
#                      无需 SSH key。缺省时回退 `gh auth token`（若装了 gh CLI），再缺则用
#                      WIKI_PAGES_REPO 原样（SSH 凭证由本机 ssh-agent 提供）。
#   WIKI_PAGES_BACKUP  覆盖前是否在目标仓库备份当前分支为 <branch>-archive-<ts>（默认 1=备份）。
#   WIKI_PAGES_DRY_RUN 设为 1 则构建+同步到工作副本但不 commit/push（验证用）。
#
# 用法：
#   WIKI_LIBRARY_DIR=<文章目录> WIKI_PAGES_DRY_RUN=1 ./scripts/publish-wiki-pages.sh   # 演练
#   WIKI_PAGES_OUT_DIR=apps/negentropy-wiki/out ./scripts/publish-wiki-pages.sh        # 推演练过的那一份

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")/.." && pwd)"

# ── 配置 ──────────────────────────────────────────────────────────────────────
WIKI_PAGES_REPO="${WIKI_PAGES_REPO:-https://github.com/ThreeFish-AI/threefish-ai.github.io.git}"
WIKI_PAGES_BRANCH="${WIKI_PAGES_BRANCH:-master}"
WIKI_PAGES_DRY_RUN="${WIKI_PAGES_DRY_RUN:-0}"
WIKI_PAGES_BACKUP="${WIKI_PAGES_BACKUP:-1}"

OUT_DIR="$REPO_ROOT/apps/negentropy-wiki/out"
WORK_DIR="$REPO_ROOT/.temp/wiki-pages-repo"   # 目标仓库的本地工作副本（gitignored .temp/）
LOG_FILE="$REPO_ROOT/.temp/wiki-pages-publish.log"   # 全流程日志（后端 spawn / 手动运行统一入口）
LOCK_DIR="$REPO_ROOT/.temp/wiki-pages-publish.lock"  # 并发锁目录（mkdir 原子操作）
mkdir -p "$(dirname "$LOG_FILE")"

# 日志落盘：手动运行（stdout 为终端）时同时落盘 + 终端；被后端 spawn 时 stdout/stderr
# 已由 _maybe_spawn_pages_publish 重定向到同一 LOG_FILE，此处不再 tee（避免重复写）。
if [ -t 1 ]; then
  exec > >(tee -a "$LOG_FILE") 2>&1
fi

log() { printf '\033[34m[publish-wiki-pages]\033[0m %s\n' "$*"; }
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
trap 'rm -rf "$LOCK_DIR" 2>/dev/null || true' EXIT
log "已获取发布锁（pid $$）→ $LOCK_DIR"

# 解析推送 URL：优先 WIKI_PAGES_TOKEN（或 gh auth token）→ HTTPS+token；否则原样（SSH）。
# token 仅注入到 remote URL，不落盘日志（git remote 存于 .git/config，工作副本在 gitignored .temp/）。
_resolve_push_url() {
  local path token="${WIKI_PAGES_TOKEN:-}"
  case "$WIKI_PAGES_REPO" in
    git@github.com:*)     path="${WIKI_PAGES_REPO#git@github.com:}" ;;
    https://github.com/*) path="${WIKI_PAGES_REPO#https://github.com/}" ;;
    *) printf '%s' "$WIKI_PAGES_REPO"; return ;;   # 不在 GitHub 上（如演练用的本地裸仓库）：不给 token
  esac
  if [ -z "$token" ] && command -v gh >/dev/null 2>&1; then
    # gh 会在状态目录里记一个设备号，改放进仓库，不写 HOME。
    token="$(XDG_STATE_HOME="$REPO_ROOT/.temp/gh-state" gh auth token 2>/dev/null || true)"
  fi
  if [ -n "$token" ]; then
    printf 'https://x-access-token:%s@github.com/%s' "$token" "$path"
  else
    printf '%s' "$WIKI_PAGES_REPO"
  fi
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
  local unpushed
  unpushed="$(git -C "$REPO_ROOT" -c core.quotePath=false log --format='%h %s' --name-only HEAD --not --remotes -- docs)"
  [ -z "$unpushed" ] && return
  err "docs/ 有没推送的提交，页面上指向源码的链接会打不开，停止："
  printf '%s\n' "$unpushed" >&2
  exit 1
}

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

if [ -n "${WIKI_PAGES_OUT_DIR:-}" ]; then
  # 演练时看过哪一份，推的就是哪一份：不重新生成，也不重新构建。
  OUT_DIR="$WIKI_PAGES_OUT_DIR"
  [ ! "$OUT_DIR" -ef "$WORK_DIR" ] \
    || { err "WIKI_PAGES_OUT_DIR 不能是 ${WORK_DIR}：Step 3 会先把它删掉重新克隆"; exit 1; }
  log "跳过 Step 1、2，直接用构建好的站点：$OUT_DIR"
else
  # ── Step 1: 从文件生成内容包 ──────────────────────────────────────────────────
  log "Step 1/3 文章目录 + docs/ → content/"
  _check_docs_committed
  _check_docs_pushed
  bash "$REPO_ROOT/scripts/sync-wiki-content.sh" || { err "内容生成失败，原因见上"; exit 1; }

  # ── Step 2: 构建静态产物 ──────────────────────────────────────────────────────
  log "Step 2/3 next build → out/（含 assets/ + pagefind/）"
  # 关掉遥测：Next.js 会为它在 HOME 里建一份配置文件。
  (cd "$REPO_ROOT" && NEXT_TELEMETRY_DISABLED=1 pnpm --filter negentropy-wiki build) \
    || { err "wiki 构建失败"; exit 1; }
fi
[ -f "$OUT_DIR/index.html" ] || { err "站点目录里没有 index.html：$OUT_DIR"; exit 1; }

# ── Step 3: 同步 out/ 到目标 Pages 仓库并推送 ───────────────────────────────────
log "Step 3/3 同步到 $WIKI_PAGES_REPO ($WIKI_PAGES_BRANCH)"

PUSH_URL="$(_resolve_push_url)"   # 含 token（若有）；仅存于 remote，不打印
if [ "$PUSH_URL" != "$WIKI_PAGES_REPO" ]; then
  # 地址里带了 token，git 用完会交给本机的凭证助手存起来（macOS 上就是进钥匙串），所以清空助手。
  export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=credential.helper GIT_CONFIG_VALUE_0=
fi

# 每次重新浅克隆（避免复用副本残留旧 token；.temp 已 gitignored）。
rm -rf "$WORK_DIR"; mkdir -p "$(dirname "$WORK_DIR")"
git clone --depth=1 --branch "$WIKI_PAGES_BRANCH" "$PUSH_URL" "$WORK_DIR" 2>/dev/null \
  || { err "克隆目标仓库失败（仓库/分支 $WIKI_PAGES_BRANCH 存在？凭证就绪？）"; exit 1; }

_check_removed_pages

# 覆盖前备份目标分支（可逆兜底）：把当前 HEAD 推到 <branch>-archive-<ts>。
# 适用「目标分支原本有内容（如既有站点）」——一次性覆盖前留存，可随时恢复。
if [ "$WIKI_PAGES_BACKUP" = "1" ] && [ "$WIKI_PAGES_DRY_RUN" != "1" ]; then
  ARCHIVE_BRANCH="${WIKI_PAGES_BRANCH}-archive-$(date -u +%Y%m%d%H%M%S)"
  if git -C "$WORK_DIR" push origin "HEAD:refs/heads/${ARCHIVE_BRANCH}" 2>/dev/null; then
    log "已备份目标分支当前内容 → ${ARCHIVE_BRANCH}"
  else
    log "备份分支推送跳过（无变更/权限不足，不阻断发布）"
  fi
fi

# 全量覆盖：out/ → 工作副本；--delete 使目标仅含当前快照（连同旧站点文件一并清理）；
# 保留 .git 与 CNAME（自定义域名标记，若有）。
rsync -a --delete \
  --exclude='.git/' \
  --exclude='CNAME' \
  "$OUT_DIR/" "$WORK_DIR/"

# .nojekyll：禁用 GitHub Pages 的 Jekyll（legacy 构建模式同样读取），
# 否则 _next/ 等下划线开头目录会被忽略（致 JS/CSS 404）。
touch "$WORK_DIR/.nojekyll"

if [ "$WIKI_PAGES_DRY_RUN" = "1" ]; then
  log "DRY_RUN=1：跳过 commit/push。工作副本已就绪：$WORK_DIR"
  git -C "$WORK_DIR" status --short | sed -n '1,10p'   # 不用 head：它提前退出，pipefail 会把 SIGPIPE 当成失败
  log "要推这一份：去掉 WIKI_PAGES_DRY_RUN，加上 WIKI_PAGES_OUT_DIR='$OUT_DIR'，其余变量不变，再跑一次。"
  exit 0
fi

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
