#!/bin/bash
# Stop all FastAPI microservices

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(dirname "$SCRIPT_DIR")"
LOG_DIR="$REPO_ROOT/.middleware-logs"

echo "=== Stopping all API services ==="

if [ ! -d "$LOG_DIR" ]; then
  echo "No services running (no .middleware-logs directory)"
  exit 0
fi

for pid_file in "$LOG_DIR"/*.pid; do
  [ -f "$pid_file" ] || continue
  svc_name=$(basename "$pid_file" .pid)
  pid=$(cat "$pid_file")

  if kill -0 "$pid" 2>/dev/null; then
    echo "  Stopping $svc_name (PID: $pid)..."
    kill "$pid" 2>/dev/null
    pkill -P "$pid" 2>/dev/null
    rm -f "$pid_file"
    echo "    Stopped."
  else
    echo "  $svc_name not running (stale PID: $pid)"
    rm -f "$pid_file"
  fi
done

echo "=== All API services stopped ==="
