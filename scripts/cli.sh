#!/usr/bin/env bash
# cli.sh — Negentropy 全套服务控制脚本
# Usage: ./scripts/cli.sh <command> [options]
# Commands: start | stop | restart | status | logs | build
set -euo pipefail

# ── 路径 ────────────────────────────────────────────────────────────────────────
# 使用 ${BASH_SOURCE[0]} 而非 $0 解析自身路径：被执行时二者等价，被 source（测试）
# 时 $0 为调用方 shell，唯有 BASH_SOURCE[0] 始终指向 cli.sh，保证 REPO_ROOT 正确。
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")/.." && pwd)"
RUN_DIR="$REPO_ROOT/.temp/run"

# ── 颜色 ────────────────────────────────────────────────────────────────────────
RED="$(tput setaf 1 2>/dev/null || echo '')"
GREEN="$(tput setaf 2 2>/dev/null || echo '')"
YELLOW="$(tput setaf 3 2>/dev/null || echo '')"
BLUE="$(tput setaf 4 2>/dev/null || echo '')"
BOLD="$(tput bold 2>/dev/null || echo '')"
RESET="$(tput sgr0 2>/dev/null || echo '')"

# ── 日志函数 ─────────────────────────────────────────────────────────────────────
_ts() { date '+%Y-%m-%d %H:%M:%S'; }

log_info()  { echo "${BLUE}[$(_ts)]${RESET} $*"; }
log_ok()    { echo "${GREEN}[$(_ts)]${RESET} $*"; }
log_warn()  { echo "${YELLOW}[$(_ts)]${RESET} $*"; }
log_error() { echo "${RED}[$(_ts)]${RESET} $*" >&2; }
log_phase() { printf '\n%s[%s] ── %s ──%s\n' "${BOLD}${BLUE}" "$(_ts)" "$*" "${RESET}"; }

# ── 服务注册表 ───────────────────────────────────────────────────────────────────
# 每个服务: name dir port start_cmd
SVC_BACKEND="backend"
SVC_UI="ui"
SVC_WIKI="wiki"
SVC_PERCEIVES="perceives"

svc_dir() {
  case "$1" in
    backend)   echo "apps/negentropy" ;;
    ui)        echo "apps/negentropy-ui" ;;
    wiki)      echo "apps/negentropy-wiki" ;;
    perceives) echo "apps/negentropy-perceives" ;;
  esac
}

svc_port() {
  case "$1" in
    backend)   echo 3292 ;;
    ui)        echo 3192 ;;
    wiki)      echo 3092 ;;
    perceives) echo 2992 ;;
  esac
}

svc_start_cmd() {
  case "$1" in
    backend)   echo "uv run negentropy serve --port 3292" ;;
    ui)        echo "node ./scripts/start-production.mjs" ;;
    # wiki 纯静态化后：`pnpm start` = `serve out -l 3092` 托管静态产物（无 Node 服务端）
    wiki)      echo "pnpm start" ;;
    perceives) echo "uv run negentropy-perceives" ;;
  esac
}

# 启动顺序遵循依赖链：perceives（MCP）→ backend（依赖 perceives）→ ui/wiki（依赖 backend）
ALL_SERVICES=("$SVC_PERCEIVES" "$SVC_BACKEND" "$SVC_UI" "$SVC_WIKI")

# ── 进程管理工具 ─────────────────────────────────────────────────────────────────
run_dir_init() { mkdir -p "$RUN_DIR"; }

pid_file() { echo "$RUN_DIR/$1.pid"; }
log_file() { echo "$RUN_DIR/$1.log"; }

# ── 日志滚动配置 ─────────────────────────────────────────────────────────────────
# 单个日志达到阈值即滚动（重命名为 .1/.2…，新建空 .log 续写），避免无限增长导致无法打开。
# 可经环境变量覆盖：NEGENTROPY_LOG_MAX_BYTES（默认 3MB）、NEGENTROPY_LOG_BACKUPS（默认 5）。
LOG_MAX_BYTES="${NEGENTROPY_LOG_MAX_BYTES:-$((3 * 1024 * 1024))}"
LOG_BACKUPS="${NEGENTROPY_LOG_BACKUPS:-5}"

# 跨平台文件字节大小：BSD(stat -f%z) → GNU(stat -c%s) → POSIX(wc -c) 三级兜底，缺文件返回 0。
_file_size() {
  [ -f "$1" ] || { echo 0; return; }
  stat -f%z "$1" 2>/dev/null || stat -c%s "$1" 2>/dev/null || wc -c < "$1" 2>/dev/null || echo 0
}

# 滚动 <logf>：删最旧 .N → 依次 .k→.k+1 右移 → .log→.1（logrotate 风格命名）。
# 末行 `|| true` 保证函数恒返回 0，避免在 set -e 下误杀调用方（_log_sink 长驻循环）。
_rotate_log() {
  local base="$1" i
  rm -f "${base}.${LOG_BACKUPS}" 2>/dev/null || true
  i=$(( LOG_BACKUPS - 1 ))
  while [ "$i" -ge 1 ]; do
    [ -f "${base}.${i}" ] && mv -f "${base}.${i}" "${base}.$(( i + 1 ))"
    i=$(( i - 1 ))
  done
  [ -f "$base" ] && mv -f "$base" "${base}.1" || true
}

# ── 日志滚动写入管道（统一承接所有服务的 stdout/stderr）──────────────────────────────
# 从 stdin 逐行读取，按行 `>>` 追加写入 <name>.log，累计字节达 LOG_MAX_BYTES 即滚动。
# 逐行 `>>`（每行按文件名重开）使滚动后下一行自动写入新建的 <name>.log，无需重启服务。
# add_ts=1：为 Node(ui/wiki) 注入与原 _ts_pipe 完全一致的时间戳列；add_ts=0：原样透传
# （Python 服务自带时间戳）。函数体置于子 shell：set +e 隔离 errexit，避免单行写入抖动
# 中断长驻日志泵；export LC_ALL=C 使 ${#out} 按字节计长（中文日志阈值判断准确），均不外泄。
_log_sink() {
  local name="$1" add_ts="${2:-0}" logf
  logf="$(log_file "$name")"
  (
    set +e
    export LC_ALL=C
    size="$(_file_size "$logf")"
    while IFS= read -r line || [ -n "$line" ]; do
      if [ "$add_ts" = "1" ]; then
        out="$(printf '%s | %8s | %32s | %s' "$(date '+%Y-%m-%d %H:%M:%S')" "INFO" "$name" "$line")"
      else
        out="$line"
      fi
      printf '%s\n' "$out" >> "$logf"
      size=$(( size + ${#out} + 1 ))
      if [ "$size" -ge "$LOG_MAX_BYTES" ]; then
        _rotate_log "$logf"
        size=0
      fi
    done
  )
}

# ── 日志生命周期 Banner ──────────────────────────────────────────────────────────
_log_banner() {
  local file="$1" service="$2" action="$3" detail="${4:-}"
  printf '\n%s | %8s | %32s | %s\n' \
    "$(date '+%Y-%m-%d %H:%M:%S')" "INFO" "$service" \
    "══════ ${action}${detail:+ (${detail})} ══════" >> "$file"
}

is_running() {
  local pid pf
  pf="$(pid_file "$1")"
  [[ -f "$pf" ]] || return 1
  pid="$(cat "$pf")"
  kill -0 "$pid" 2>/dev/null
}

port_in_use() {
  lsof -iTCP:"$1" -sTCP:LISTEN -t 2>/dev/null | grep -q .
}

# ── 健康检查预算 ─────────────────────────────────────────────────────────────────
# 冷启动实测：perceives 因 scraping 模块级 eager 导入 selenium 需 45~90s，backend
# （bootstrap 20+ 路由 + litellm）15~45s；原硬编码 attempts=60（≈60s）会在 perceives
# 仍在初始化时误判超时 → start_service 清理即将就绪的进程 → 启动失败、整链中止。
# 故按服务分级预算：perceives/backend 180s，ui/wiki 60s。可经环境变量整体覆盖：
# NEGENTROPY_HEALTH_TIMEOUT_SECONDS（未设则取按服务默认值）。
_svc_health_secs() {
  local override="${NEGENTROPY_HEALTH_TIMEOUT_SECONDS:-}"
  [ -n "$override" ] && { echo "$override"; return; }
  case "$1" in
    perceives|backend) echo 180 ;;
    *)                 echo 60 ;;
  esac
}

wait_for_health() {
  # 端口绑定 = 服务存活：去掉 `-f` 让任意 HTTP 响应（含 404/405/406）都视为就绪，
  # 兼容 FastMCP 等仅在 /mcp 子路径暴露端点、根路径 404 的服务；
  # 进程级活性仍由 `is_running` 兜底，崩溃可立即检出。
  # 返回码：0=就绪，1=进程异常退出（is_running 假），2=预算耗尽超时（进程仍存活）。
  # 预算按壁钟计（$SECONDS 截止）而非次数：每探针 curl 受 --connect-timeout/--max-time
  # 约束，拒绝连接即时返回，但极端下单次探针可耗数秒，按次数会漂移；壁钟保证预算即上限。
  local name="$1" port="$2" budget deadline
  budget="$(_svc_health_secs "$name")"
  deadline=$(( SECONDS + budget ))
  while (( SECONDS < deadline )); do
    # curl 作为 if 条件，非零退出被测试吸收，不触发 errexit。
    if curl -sLo /dev/null --connect-timeout 2 --max-time 5 \
        "http://localhost:${port}/" 2>/dev/null; then
      return 0
    fi
    is_running "$name" || return 1
    sleep 1
  done
  return 2
}

# 展示 <logf> 自字节偏移 <offset> 起新增的日志，最多取末 30 行。
# 偏移失效（文件已滚动/截断致当前大小 < offset）时退化为整文件末 30 行。
# `tail -c +N` 1-indexed：从第 N 字节起输出，故传 offset+1；管道尾 `|| true` 兜住
# pipefail 下 tail 的非零退出（文件缺失等），不干扰失败诊断路径。
_tail_this_attempt() {
  local logf="$1" offset="$2" cur
  cur="$(_file_size "$logf")"
  if [ "$offset" -gt 0 ] 2>/dev/null && [ "$cur" -ge "$offset" ] 2>/dev/null; then
    tail -c "+$(( offset + 1 ))" "$logf" 2>/dev/null | tail -30 || true
  else
    tail -30 "$logf" 2>/dev/null || true
  fi
}

start_service() {
  local name="$1" port cmd dir
  dir="$(svc_dir "$name")"
  port="$(svc_port "$name")"
  cmd="$(svc_start_cmd "$name")"

  if is_running "$name"; then
    log_info "${name} 已在运行 (PID $(cat "$(pid_file "$name")"))"
    return 0
  fi

  if port_in_use "$port"; then
    log_error "端口 ${port} 已被占用，请先停止占用进程"
    lsof -iTCP:"$port" -sTCP:LISTEN 2>/dev/null | head -5
    return 1
  fi

  log_info "启动 ${name} (port ${port})..."
  local logf
  logf="$(log_file "$name")"
  # 记录 spawn 前日志字节偏移：失败时仅展示本次启动新增日志（见 _tail_this_attempt）。
  local log_offset
  log_offset="$(_file_size "$logf")"
  _log_banner "$logf" "$name" "STARTING" "port $port"

  # 所有服务统一经 FIFO → _log_sink 落盘，由 sink 负责 3MB 滚动：
  #   Node(ui/wiki) 注入时间戳前缀(add_ts=1)；Python(backend/perceives) 自带时间戳原样透传(add_ts=0)。
  # 服务被杀 → FIFO 写端关闭 → sink 读到 EOF 自然退出（无新增孤儿）。
  local add_ts=0
  case "$name" in ui|wiki) add_ts=1 ;; esac
  local fifo="/tmp/.negentropy_${name}_log_fifo"
  rm -f "$fifo"; mkfifo "$fifo"
  _log_sink "$name" "$add_ts" < "$fifo" &
  # $! = `uv run`/node 进程；uv run 为同步包装器（随子进程退出并以子进程码退出），
  # 故服务崩溃 → 该 PID 退出 → is_running 即假，进程级活性检测有效。
  # unset：这两个只给手动发布用。后端会把自己的环境传给发布脚本，带着站点目录起来，界面上点「发布」就会把它推上线。
  (cd "$REPO_ROOT/$dir" && unset WIKI_LIBRARY_DIR WIKI_PAGES_OUT_DIR && exec $cmd) >> "$fifo" 2>&1 &
  echo $! > "$(pid_file "$name")"
  rm -f "$fifo"

  # 健康检查三态：用 `|| health_rc=$?` 捕获返回码（set -e 下 bare $? 会被 errexit 抢先）。
  local health_rc=0
  wait_for_health "$name" "$port" || health_rc=$?
  case "$health_rc" in
    0)
      log_ok "${name} 已就绪 (PID $(cat "$(pid_file "$name")"))"
      ;;
    1)
      sleep 0.3   # 等 _log_sink 排空 FIFO→文件，取到最近启动日志
      log_error "${name} 进程异常退出，本次启动日志（最近 30 行）："
      _tail_this_attempt "$logf" "$log_offset"
      # 清理失败的孤儿进程与陈旧 PID 文件，避免 is_running 误判导致后续重试被静默跳过
      stop_service "$name" >/dev/null 2>&1 || true
      return 1
      ;;
    *)
      sleep 0.3   # 进程仍存活，需排空最近日志以诊断"卡在哪一步"
      log_error "${name} 在 $(_svc_health_secs "$name")s 内未就绪（冷启动超预算，进程仍存活），本次启动日志（最近 30 行）："
      _tail_this_attempt "$logf" "$log_offset"
      stop_service "$name" >/dev/null 2>&1 || true
      return 1
      ;;
  esac
}

stop_service() {
  local name="$1" pid pid_path port
  pid_path="$(pid_file "$name")"
  port="$(svc_port "$name")"

  if [[ -f "$pid_path" ]]; then
    pid="$(cat "$pid_path")"
    if kill -0 "$pid" 2>/dev/null; then
      log_info "停止 ${name} (PID ${pid})..."
      kill "$pid" 2>/dev/null || true
      local waited=0
      while kill -0 "$pid" 2>/dev/null && (( waited < 10 )); do
        sleep 1
        ((waited++))
      done
      if kill -0 "$pid" 2>/dev/null; then
        log_warn "${name} 未响应 SIGTERM，发送 SIGKILL"
        kill -9 "$pid" 2>/dev/null || true
      fi
    fi
    rm -f "$pid_path"
    _log_banner "$(log_file "$name")" "$name" "STOPPED"
  fi

  # 端口兜底清理
  local pids
  pids="$(lsof -iTCP:"$port" -sTCP:LISTEN -t 2>/dev/null)" || true
  if [[ -n "$pids" ]]; then
    log_warn "清理端口 ${port} 上的孤儿进程: $(echo $pids | tr '\n' ' ')"
    echo "$pids" | xargs kill 2>/dev/null || true
  fi
}

# ── 子命令: stop ─────────────────────────────────────────────────────────────────
cmd_stop() {
  log_phase "停止所有服务"
  # 倒序停止：先停下游（ui/wiki），再停 backend，最后停 perceives，
  # 避免下游在依赖被回收期间发起新请求。
  local idx
  for (( idx=${#ALL_SERVICES[@]}-1; idx>=0; idx-- )); do
    stop_service "${ALL_SERVICES[idx]}"
  done
  log_ok "所有服务已停止"
}

# ── 子命令: status ───────────────────────────────────────────────────────────────
cmd_status() {
  for svc in "${ALL_SERVICES[@]}"; do
    local port pid uptime status
    port="$(svc_port "$svc")"
    if is_running "$svc"; then
      pid="$(cat "$(pid_file "$svc")")"
      uptime="$(ps -o etime= -p "$pid" 2>/dev/null | xargs || echo "?")"
      status="${GREEN}RUNNING${RESET}"
    else
      pid="-"
      uptime="-"
      status="${RED}STOPPED${RESET}"
    fi
    printf "  %-10s [%b]  PID %s  port %s  uptime %s\n" \
      "$svc" "$status" "$pid" "$port" "$uptime"
  done
}

# 尽力拉取：工作区干净才 `git pull --ff-only`；脏树直接跳过，避免触发 git 的惊吓性提示
# （"Your local changes would be overwritten by merge" / "run git reset --hard to recover"——
# 实为 --ff-only 安全中止，但易诱导破坏性操作）。任何失败均降级为 WARN，不阻断启动。
_git_pull_best_effort() {
  local dirty_rc=0
  git -C "$REPO_ROOT" diff --quiet HEAD || dirty_rc=$?   # || 兜住 rc=1（脏树），不触发 errexit
  if [ "$dirty_rc" -ne 0 ]; then
    log_warn "工作区有未提交改动，跳过 git pull（提交/暂存后重试，或加 --no-pull 显式跳过）"
    return 0
  fi
  git -C "$REPO_ROOT" pull --ff-only || log_warn "git pull 失败，继续使用当前代码"
}

# ── PostgreSQL 自愈 ──────────────────────────────────────────────────────────────
# Phase 3 的数据库探测原先仅 pg_isready 一次、未运行即 exit 1，无法应对本地最常见的两类失败：
#   ① postgresql@N 服务未起；② 非正常退出后数据目录残留 postmaster.pid（其 PID 被 OS 回收
#   复用为他进程，如 WebKit），brew launchd 反复重试撞 "lock file already exists" → 服务
#   标记 error。以下函数组实现「探测 → 解析 formula → 清残留锁 → brew 重启 → 轮询就绪」
#   自愈链，全失败才报错并附诊断。默认 formula postgresql@16 对齐 CI pgvector:pg16。

# 解析应启动的 Homebrew PostgreSQL formula：
#   1. 显式 NEGENTROPY_PG_FORMULA 覆盖（如 postgresql@17）；
#   2. 否则一次性 brew list --formula 后按 @16→@17→@18→postgresql 顺序匹配（@16 对齐 CI）；
#   3. 无 brew / 未装任何 postgresql formula → 输出空串（调用方据此报错）。
_resolve_pg_formula() {
  local pref="${NEGENTROPY_PG_FORMULA:-}"
  [ -n "$pref" ] && { echo "$pref"; return 0; }
  command -v brew &>/dev/null || return 0
  local installed f
  installed="$(brew list --formula 2>/dev/null || true)"
  for f in postgresql@16 postgresql@17 postgresql@18 postgresql; do
    grep -qx "$f" <<<"$installed" && { echo "$f"; return 0; }
  done
  return 0
}

# formula → 数据目录：$(brew --prefix)/var/<formula>（Apple Silicon /opt/homebrew/var、
# Intel /usr/local/var），不硬编码架构前缀。
_pg_datadir() { echo "$(brew --prefix 2>/dev/null)/var/$1"; }

# 清理残留 postmaster.pid（自愈链核心）。仅当 PID 已死、或虽存活但 ps comm 非 postgres
# （OS 回收复用为他进程）时判定残留锁并删除；存活且确系 postgres 时不动（避免误伤在途实例）。
_clean_stale_pg_pid() {
  local datadir="$1" pidfile pid
  pidfile="$datadir/postmaster.pid"
  [ -f "$pidfile" ] || return 0
  pid="$(head -1 "$pidfile" 2>/dev/null || true)"
  if [ -n "$pid" ] && kill -0 "$pid" 2>/dev/null \
     && ps -p "$pid" -o comm= 2>/dev/null | grep -qi postgres; then
    return 0   # 真·在途 postgres，勿动
  fi
  log_warn "发现残留 postmaster.pid (PID ${pid:-?})，清理后重试启动"
  rm -f "$pidfile"
}

# 轮询 PostgreSQL 就绪：壁钟预算（默认 30s，NEGENTROPY_PG_READY_TIMEOUT 覆盖），按 $SECONDS
# 截止而非次数——与 wait_for_health 同款，避免单次 pg_isready 探针漂移致预算失准。
_wait_pg_ready() {
  local host="$1" port="$2" budget deadline
  budget="${NEGENTROPY_PG_READY_TIMEOUT:-30}"
  deadline=$(( SECONDS + budget ))
  while (( SECONDS < deadline )); do
    pg_isready -h "$host" -p "$port" &>/dev/null && return 0
    sleep 1
  done
  return 1
}

# 确保 PostgreSQL 就绪的编排器（Phase 3 入口）。
_ensure_postgres() {
  local host="${NEGENTROPY_PG_HOST:-localhost}" port="${NEGENTROPY_PG_PORT:-5432}"
  # 无 pg 客户端工具：保留原行为（不探测），退由 alembic 校验连接——最小干预。
  command -v pg_isready &>/dev/null || return 0
  pg_isready -h "$host" -p "$port" &>/dev/null && return 0

  if ! command -v brew &>/dev/null; then
    log_error "PostgreSQL 未运行 (${host}:${port}) 且未找到 brew，请手动启动数据库"
    return 1
  fi
  local formula
  formula="$(_resolve_pg_formula)"
  if [ -z "$formula" ]; then
    log_error "PostgreSQL 未运行，且未检测到 Homebrew 安装的 postgresql formula，请手动启动"
    return 1
  fi
  log_warn "PostgreSQL 未运行 (${host}:${port})，尝试自愈启动 ${formula}..."
  _clean_stale_pg_pid "$(_pg_datadir "$formula")"
  # 服务已 Loaded（含 error 态）时 start 可能判「已启动」不重拉；restart 优先覆盖该态，
  # start 兜底未加载场景。失败不致命——_wait_pg_ready 才是最终裁判。
  brew services restart "$formula" &>/dev/null || brew services start "$formula" &>/dev/null || true
  if _wait_pg_ready "$host" "$port"; then
    log_ok "PostgreSQL 已就绪（${formula}，${host}:${port}）"
    return 0
  fi
  log_error "${formula} 自愈启动后仍未就绪，诊断信息："
  brew services list 2>/dev/null | grep -i postgres >&2 || true
  log_error "  日志：tail -50 \"$(brew --prefix 2>/dev/null)/var/log/${formula}.log\""
  log_error "  版本核对：psql -h ${host} -p ${port} -c 'SELECT version();'（本机共存多 PG 版本，5432 易错位）"
  return 1
}

# ── 子命令: start ────────────────────────────────────────────────────────────────
cmd_start() {
  local no_pull=false skip_build=false
  for arg in "$@"; do
    case "$arg" in
      --no-pull)    no_pull=true ;;
      --skip-build) skip_build=true ;;
    esac
  done

  run_dir_init

  # Phase 1 — 预检
  log_phase "Phase 1/5: 预检"
  for tool in uv pnpm; do
    if ! command -v "$tool" &>/dev/null; then
      log_error "${tool} 未安装，请先安装"
      exit 1
    fi
  done
  log_ok "$(uv --version 2>/dev/null | head -1), pnpm $(pnpm --version 2>/dev/null)"

  if ! $no_pull && git -C "$REPO_ROOT" rev-parse --is-inside-work-tree &>/dev/null; then
    log_info "拉取最新代码..."
    _git_pull_best_effort
  fi

  # Phase 2 — 依赖安装
  log_phase "Phase 2/5: 依赖安装"
  log_info "安装 backend + perceives 依赖 (并行)..."
  (cd "$REPO_ROOT/apps/negentropy" && uv sync --dev) &
  local backend_pid=$!
  (cd "$REPO_ROOT/apps/negentropy-perceives" && uv sync --dev) &
  local perceives_pid=$!
  local _rc=0; wait "$backend_pid" || _rc=$?; wait "$perceives_pid" || _rc=$?
  (( _rc )) && { log_error "backend/perceives 依赖安装失败"; exit 1; }
  log_ok "backend + perceives 依赖已安装"

  # pnpm workspace 为单一 lockfile + 单一 store：在任一成员目录执行 pnpm install
  # 都会触发全工作区安装（日志 Scope: all N projects）。原先并行的两个 member-dir
  # install（ui + wiki）实为对同一 workspace 的重复全量安装，且会并发向共享成员
  # （当时的 cognizes-ui / travel-agent-ui 成员，均已退役）的 node_modules/.bin 写同名 bin（vitest/eslint），
  # 引发 "Failed to create bin ... ENOENT chmod" 进程间竞态告警。改为根目录单次安装：
  # 覆盖面不变（仍是全部成员），消除竞态告警，且免去一次重复全量安装。
  log_info "安装前端依赖 (pnpm workspace)..."
  (cd "$REPO_ROOT" && pnpm install) || { log_error "前端依赖安装失败"; exit 1; }
  log_ok "前端依赖已安装"

  # Phase 3 — 数据库迁移
  log_phase "Phase 3/5: 数据库迁移"
  _ensure_postgres || exit 1
  (cd "$REPO_ROOT/apps/negentropy" && uv run alembic upgrade head)
  log_ok "数据库已迁移至最新版本"

  # Phase 4 — 前端构建
  if ! $skip_build; then
    log_phase "Phase 4/5: 前端构建"
    # 构建期零服务依赖：
    #   - sync-wiki-content.sh 只读文件（WIKI_LIBRARY_DIR 指的文章目录 + docs/），不连数据库；
    #   - wiki next build 读本地 content/（output:"export"，零 backend/DB）；
    #   - ui next build 不调用运行时 backend。
    # 故 perceives/backend 统一延后到 Phase 5 按依赖链启动，构建期不占端口、无孤儿风险。

    # agents-chat-core 仍是 ui 的工作区依赖（wiki 纯静态化后已移除该依赖）。
    # tsup 配置 clean:true（每次构建先清空 dist），故在此显式构建一次，并通过
    # NEGENTROPY_CORE_PREBUILT 让 ui 的 prebuild 跳过重建。
    log_info "构建 agents-chat-core..."
    (cd "$REPO_ROOT" && pnpm --filter @negentropy/agents-chat-core build) \
      || { log_error "agents-chat-core 构建失败"; cmd_stop; exit 1; }

    # wiki 构建独立于 backend（next build 读 content/ + postbuild pagefind 索引）。
    # 失败仅 WARN，不阻断构建：没设 WIKI_LIBRARY_DIR 或内容没过检查时 content/ 原样不动，
    # 沿用上一次的；从没生成过就用 content.fixture/。
    log_info "从文件生成 Wiki 内容到 content/..."
    bash "$REPO_ROOT/scripts/sync-wiki-content.sh" \
      || log_warn "Wiki 内容没更新（没设 WIKI_LIBRARY_DIR，或内容没过检查，原因见上），沿用既有 content/"

    log_info "构建 ui + wiki (并行)..."
    (cd "$REPO_ROOT/apps/negentropy-ui" && NEGENTROPY_CORE_PREBUILT=1 pnpm build) &
    local build_ui_pid=$!
    (cd "$REPO_ROOT/apps/negentropy-wiki" && pnpm build) &
    local build_wiki_pid=$!
    local _rc=0; wait "$build_ui_pid" || _rc=$?; wait "$build_wiki_pid" || _rc=$?
    (( _rc )) && { log_error "前端构建失败"; cmd_stop; exit 1; }
    log_ok "前端构建完成"
  else
    log_phase "Phase 4/5: 前端构建 (跳过)"
  fi

  # Phase 5 — 服务启动
  log_phase "Phase 5/5: 服务启动"
  # EXIT trap 兜底：启动未完成时，无论 errexit 失败还是收到中断信号，都清理已启动的服务。
  # 选用 EXIT 而非 INT/TERM：set -e 下前台命令失败时 shell 在命令边界前即 errexit 退出，
  # INT/TERM trap 不会被触发；唯有 EXIT trap 在 errexit 退出路径上仍保证执行（bash 语义）。
  _STARTUP_DONE=0
  _cleanup_on_exit() {
    trap - EXIT INT TERM          # 首行清空 trap，防 handler 重入
    [ "${_STARTUP_DONE:-0}" = "1" ] && return 0
    log_warn "启动未完成，清理已启动的服务..."
    cmd_stop >/dev/null 2>&1 || true
  }
  trap '_cleanup_on_exit' EXIT

  for svc in "${ALL_SERVICES[@]}"; do
    start_service "$svc" || { log_error "${svc} 启动失败，中止"; exit 1; }
  done

  _STARTUP_DONE=1
  trap - EXIT INT TERM            # 全部成功：清除兜底，避免脚本正常退出误杀刚启动的服务

  echo ""
  log_ok "所有服务已启动"
  echo ""
  printf "  %-10s %s\n" "backend"   "http://localhost:3292"
  printf "  %-10s %s\n" "ui"        "http://localhost:3192"
  printf "  %-10s %s\n" "wiki"      "http://localhost:3092"
  printf "  %-10s %s\n" "perceives" "http://localhost:2992"
  echo ""
  log_info "查看日志: ./scripts/cli.sh logs [backend|ui|wiki|perceives]"
}

# ── 子命令: restart ──────────────────────────────────────────────────────────────
cmd_restart() {
  log_phase "重启所有服务"
  cmd_stop
  cmd_start "$@"
}

# ── 子命令: logs ─────────────────────────────────────────────────────────────────
cmd_logs() {
  local target="${1:-all}"
  if [[ "$target" != "all" ]]; then
    local valid=false
    for svc in "${ALL_SERVICES[@]}"; do
      [[ "$target" == "$svc" ]] && valid=true && break
    done
    if ! $valid; then
      log_error "未知服务 '${target}'，可用: ${ALL_SERVICES[*]}"
      exit 1
    fi
  fi
  # tail -F（大写）按文件名跟随：日志滚动/截断后自动重开新建的 <name>.log，跨滚动不中断。
  if [[ "$target" == "all" ]]; then
    tail -F "$(log_file backend)" "$(log_file ui)" "$(log_file wiki)" "$(log_file perceives)" 2>/dev/null \
      || log_error "无日志文件，请先启动服务"
  else
    local lf
    lf="$(log_file "$target")"
    if [[ -f "$lf" ]]; then
      tail -F "$lf"
    else
      log_error "无 ${target} 日志文件，请先启动服务"
      exit 1
    fi
  fi
}

# ── 子命令: build ────────────────────────────────────────────────────────────────
cmd_build() {
  log_phase "仅构建（不启动）"
  run_dir_init
  # 构建期零服务依赖：sync-wiki-content.sh 只读文件（文章目录 + docs/），不连数据库；
  # wiki next build 读本地 content/（output:"export"，零 backend/DB），
  # ui next build 不调用运行时 backend —— 全程无需启动任何服务。
  # 内容没生成成功只 WARN：content/ 原样不动，沿用上一次的（与 cmd_start 一致）。
  log_info "从文件生成 Wiki 内容到 content/..."
  bash "$REPO_ROOT/scripts/sync-wiki-content.sh" \
    || log_warn "Wiki 内容没更新（没设 WIKI_LIBRARY_DIR，或内容没过检查，原因见上），沿用既有 content/"

  # agents-chat-core 是 ui 的工作区依赖（wiki 纯静态化后已移除该依赖）。
  # tsup 配置 clean:true（每次构建先清空 dist），故在此显式构建一次，并通过
  # NEGENTROPY_CORE_PREBUILT 让 ui 的 prebuild 跳过重建（与 cmd_start 一致）。
  log_info "构建 agents-chat-core..."
  (cd "$REPO_ROOT" && pnpm --filter @negentropy/agents-chat-core build) \
    || { log_error "agents-chat-core 构建失败"; exit 1; }

  log_info "构建 ui + wiki (并行)..."
  (cd "$REPO_ROOT/apps/negentropy-ui" && NEGENTROPY_CORE_PREBUILT=1 pnpm build) &
  local pid_ui=$!
  (cd "$REPO_ROOT/apps/negentropy-wiki" && pnpm build) &
  local pid_wiki=$!
  local _rc=0; wait "$pid_ui" || _rc=$?; wait "$pid_wiki" || _rc=$?
  (( _rc )) && { log_error "前端构建失败"; exit 1; }
  log_ok "前端构建完成"
}

# ── 帮助信息 ──────────────────────────────────────────────────────────────────────
cmd_help() {
  cat <<EOF
${BOLD}Negentropy 服务控制脚本${RESET}

${BOLD}用法:${RESET}
  ./scripts/cli.sh <command> [options]

${BOLD}命令:${RESET}
  start [--no-pull] [--skip-build]   全生命周期启动所有服务
  restart [--no-pull] [--skip-build] 停止后重新启动
  stop                               优雅停止所有服务
  status                             查看服务运行状态
  logs [backend|ui|wiki|perceives]   实时查看日志（默认全部）
  build                              仅构建前端（不启动）

${BOLD}选项:${RESET}
  --no-pull      跳过 git pull
  --skip-build   跳过前端构建

${BOLD}环境变量（Phase 3 PostgreSQL 自愈，均可选）:${RESET}
  NEGENTROPY_PG_FORMULA         覆盖启动的 formula（默认按 @16→@17→@18→postgresql 探测）
  NEGENTROPY_PG_HOST/PG_PORT    覆盖探测地址（默认 localhost / 5432）
  NEGENTROPY_PG_READY_TIMEOUT   就绪轮询预算秒数（默认 30）

${BOLD}示例:${RESET}
  ./scripts/cli.sh start              # 完整启动
  ./scripts/cli.sh restart --no-pull  # 不拉代码，直接重启
  ./scripts/cli.sh logs backend       # 查看后端日志
EOF
}

# ── 主入口 ────────────────────────────────────────────────────────────────────────
# 仅在「直接执行」时分发命令；被 source（如测试调用内部函数）时跳过，避免副作用。
if [[ "${BASH_SOURCE[0]:-}" == "${0}" ]]; then
  case "${1:-help}" in
    start)   shift; cmd_start "$@" ;;
    stop)    cmd_stop ;;
    restart) shift; cmd_restart "$@" ;;
    status)  cmd_status ;;
    logs)    shift; cmd_logs "${1:-all}" ;;
    build)   cmd_build ;;
    help|*)  cmd_help ;;
  esac
fi
