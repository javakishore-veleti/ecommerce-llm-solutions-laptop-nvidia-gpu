#!/bin/bash
# Stop all Angular portals

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(dirname "$SCRIPT_DIR")"
LOG_DIR="$REPO_ROOT/.portal-logs"

echo "=== Stopping all portals ==="

if [ ! -d "$LOG_DIR" ]; then
  echo "No portals running (no .portal-logs directory)"
  exit 0
fi

for pid_file in "$LOG_DIR"/*.pid; do
  [ -f "$pid_file" ] || continue
  portal_name=$(basename "$pid_file" .pid)
  pid=$(cat "$pid_file")

  if kill -0 "$pid" 2>/dev/null; then
    echo "Stopping $portal_name (PID: $pid)..."
    kill "$pid" 2>/dev/null
    # Also kill child processes
    pkill -P "$pid" 2>/dev/null
    rm -f "$pid_file"
    echo "  Stopped."
  else
    echo "$portal_name not running (stale PID: $pid)"
    rm -f "$pid_file"
  fi
done

echo "=== All portals stopped ==="
