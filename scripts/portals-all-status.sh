#!/bin/bash
# Check status of all Angular portals

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(dirname "$SCRIPT_DIR")"
PORTALS_DIR="$REPO_ROOT/Portals/Angular-Apps"
LOG_DIR="$REPO_ROOT/.portal-logs"

echo "=== Portal Status ==="
echo ""

for portal_dir in "$PORTALS_DIR"/*/; do
  portal_name=$(basename "$portal_dir")
  pid_file="$LOG_DIR/$portal_name.pid"

  if [ -f "$pid_file" ]; then
    pid=$(cat "$pid_file")
    if kill -0 "$pid" 2>/dev/null; then
      echo "  $portal_name: RUNNING (PID: $pid)"
    else
      echo "  $portal_name: STOPPED (stale PID file)"
    fi
  else
    echo "  $portal_name: NOT STARTED"
  fi
done

echo ""
