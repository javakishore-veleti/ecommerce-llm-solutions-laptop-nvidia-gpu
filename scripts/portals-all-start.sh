#!/bin/bash
# Start all Angular portals in the background

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(dirname "$SCRIPT_DIR")"
PORTALS_DIR="$REPO_ROOT/Portals/Angular-Apps"
LOG_DIR="$REPO_ROOT/.portal-logs"

mkdir -p "$LOG_DIR"

echo "=== Starting all portals ==="

for portal_dir in "$PORTALS_DIR"/*/; do
  portal_name=$(basename "$portal_dir")
  if [ -f "$portal_dir/run_app.sh" ]; then
    echo "Starting $portal_name..."
    bash "$portal_dir/run_app.sh" > "$LOG_DIR/$portal_name.log" 2>&1 &
    echo $! > "$LOG_DIR/$portal_name.pid"
    echo "  PID: $(cat "$LOG_DIR/$portal_name.pid") — Log: $LOG_DIR/$portal_name.log"
  else
    echo "  Skipping $portal_name (no run_app.sh)"
  fi
done

echo "=== All portals started ==="
