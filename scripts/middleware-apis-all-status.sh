#!/bin/bash
# Check status of all FastAPI microservices

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(dirname "$SCRIPT_DIR")"
APIS_DIR="$REPO_ROOT/Middleware/API-Services"
LOG_DIR="$REPO_ROOT/.middleware-logs"

echo "=== API Service Status ==="
echo ""

for svc_dir in "$APIS_DIR"/*/; do
  svc_name=$(basename "$svc_dir")
  pid_file="$LOG_DIR/$svc_name.pid"

  if [ -f "$pid_file" ]; then
    pid=$(cat "$pid_file")
    if kill -0 "$pid" 2>/dev/null; then
      echo "  $svc_name: RUNNING (PID: $pid)"
    else
      echo "  $svc_name: STOPPED (stale PID file)"
    fi
  else
    echo "  $svc_name: NOT STARTED"
  fi
done

echo ""
