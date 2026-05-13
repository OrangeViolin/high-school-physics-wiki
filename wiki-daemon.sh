#!/usr/bin/env bash
# wiki-daemon.sh — Memex 引擎本地开发服务器
#
# 用法:
#   ./wiki-daemon.sh start [port]   # 启动（默认端口 8000）
#   ./wiki-daemon.sh stop           # 停止
#   ./wiki-daemon.sh restart [port] # 重启
#   ./wiki-daemon.sh status         # 查看状态
#   ./wiki-daemon.sh log            # 实时查看日志

set -euo pipefail

WIKI_NAME="memex"
PORT="${2:-8000}"
PUBLIC_DIR="wiki/public"
SERVE_SCRIPT="wiki/server/serve.js"
PID_FILE="/tmp/${WIKI_NAME}-wiki.pid"
LOG_FILE="logs/wiki-server.log"

_is_running() {
  [[ -f "$PID_FILE" ]] && kill -0 "$(cat "$PID_FILE")" 2>/dev/null
}

_start() {
  if _is_running; then
    echo "[wiki] 已在运行 (pid=$(cat "$PID_FILE"))，使用 restart 重启"
    return 0
  fi
  if ! command -v node >/dev/null 2>&1; then
    echo "✗ 未找到 node" >&2; exit 1
  fi
  mkdir -p "$(dirname "$LOG_FILE")"
  echo "[wiki] 以守护进程启动 (端口 $PORT)..."
  nohup node "$SERVE_SCRIPT" "$PUBLIC_DIR" "$PORT" >> "$LOG_FILE" 2>&1 &
  echo $! > "$PID_FILE"
  sleep 0.5
  if _is_running; then
    echo "[wiki] 已启动 (pid=$(cat "$PID_FILE"))，日志: $LOG_FILE"
    echo "[wiki] 访问: http://localhost:$PORT"
  else
    echo "✗ 启动失败，查看日志: $LOG_FILE" >&2
    rm -f "$PID_FILE"; exit 1
  fi
}

_stop() {
  if ! _is_running; then
    echo "[wiki] 未在运行"; rm -f "$PID_FILE"; return 0
  fi
  local pid; pid=$(cat "$PID_FILE")
  echo "[wiki] 停止 (pid=$pid)..."
  kill "$pid" 2>/dev/null || true
  local i=0
  while kill -0 "$pid" 2>/dev/null && (( i < 10 )); do sleep 0.5; (( i++ )); done
  kill -0 "$pid" 2>/dev/null && kill -9 "$pid" 2>/dev/null || true
  rm -f "$PID_FILE"; echo "[wiki] 已停止"
}

_status() {
  if _is_running; then
    echo "[wiki] 运行中 (pid=$(cat "$PID_FILE"))，端口 $PORT"
    echo "[wiki] 日志: $LOG_FILE"
  else
    echo "[wiki] 未运行"; [[ -f "$PID_FILE" ]] && rm -f "$PID_FILE"
  fi
}

CMD="${1:-help}"
case "$CMD" in
  start)    _start ;;
  stop)     _stop ;;
  restart)  _stop; _start ;;
  status)   _status ;;
  log)      exec tail -f "$LOG_FILE" ;;
  *)
    echo "用法: $0 {start|stop|restart|status|log} [port]"
    exit 1 ;;
esac
