#!/usr/bin/env bash
# wiki-daemon.sh — 高中物理 Wiki 守护进程管理
#
# 用法:
#   ./wiki-daemon.sh start [port]   # 启动（默认端口 2019）
#   ./wiki-daemon.sh stop           # 停止
#   ./wiki-daemon.sh restart [port] # 重启
#   ./wiki-daemon.sh status         # 查看状态
#   ./wiki-daemon.sh log            # 实时查看日志

set -euo pipefail

# === 项目配置 ===
MEMEX_ROOT="${MEMEX_ROOT:-$HOME/memex}"
WIKI_NAME="gaozhong-wuli"
PORT="${2:-2019}"

PUBLIC_DIR="docs/wiki"
ENGINE_DIR="$MEMEX_ROOT/wiki/public"
REGISTRY_SCRIPT="$MEMEX_ROOT/wiki/scripts/build_registry.py"
SERVE_SCRIPT="$MEMEX_ROOT/wiki/server/serve.js"
PID_FILE="/tmp/${WIKI_NAME}-wiki.pid"
LOG_FILE="logs/wiki-server.log"

# ── 内部函数 ────────────────────────────────

_is_running() {
  [[ -f "$PID_FILE" ]] && kill -0 "$(cat "$PID_FILE")" 2>/dev/null
}

_start() {
  if _is_running; then
    echo "[wiki] 已在运行 (pid=$(cat "$PID_FILE"))，使用 restart 重启"
    return 0
  fi

  for f in "$PUBLIC_DIR" "$REGISTRY_SCRIPT" "$SERVE_SCRIPT"; do
    if [[ ! -e "$f" ]]; then
      echo "✗ 未找到: $f" >&2; exit 1
    fi
  done

  mkdir -p logs

  echo "[wiki] 启动在 http://localhost:$PORT"
  nohup node "$SERVE_SCRIPT" "$PUBLIC_DIR" "$PORT" --fallback "$ENGINE_DIR" \
    > "$LOG_FILE" 2>&1 &
  echo $! > "$PID_FILE"
  sleep 1
  if _is_running; then
    echo "[wiki] ✓ 已启动 (pid=$(cat "$PID_FILE"))"
  else
    echo "[wiki] ✗ 启动失败，检查 $LOG_FILE"
    rm -f "$PID_FILE"
    exit 1
  fi
}

_stop() {
  if _is_running; then
    kill "$(cat "$PID_FILE")" 2>/dev/null || true
    rm -f "$PID_FILE"
    echo "[wiki] 已停止"
  else
    echo "[wiki] 未在运行"
  fi
}

_restart() {
  _stop
  sleep 0.5
  _start
}

_status() {
  if _is_running; then
    echo "[wiki] 运行中 (pid=$(cat "$PID_FILE"), port=$PORT)"
  else
    echo "[wiki] 未运行"
  fi
}

# ── 主入口 ──────────────────────────────────

case "${1:-}" in
  start)   _start ;;
  stop)    _stop ;;
  restart) _restart ;;
  status)  _status ;;
  log)     tail -f "$LOG_FILE" ;;
  *)       echo "用法: $0 {start|stop|restart|status|log} [port]" >&2; exit 1 ;;
esac
