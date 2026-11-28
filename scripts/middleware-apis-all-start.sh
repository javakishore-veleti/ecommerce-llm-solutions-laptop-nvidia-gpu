#!/bin/bash
# Start all FastAPI microservices in the background

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(dirname "$SCRIPT_DIR")"
APIS_DIR="$REPO_ROOT/Middleware/API-Services"
LOG_DIR="$REPO_ROOT/.middleware-logs"

mkdir -p "$LOG_DIR"

echo "=== Starting all API services ==="

for svc_dir in "$APIS_DIR"/*/; do
  svc_name=$(basename "$svc_dir")

  # Determine the startup script
  if [ -f "$svc_dir/run_db_mgmt.sh" ]; then
    start_script="$svc_dir/run_db_mgmt.sh"
  elif [ -f "$svc_dir/run_app.sh" ]; then
    start_script="$svc_dir/run_app.sh"
  else
    echo "  Skipping $svc_name (no run_db_mgmt.sh or run_app.sh)"
    continue
  fi

  # Check if already running
  pid_file="$LOG_DIR/$svc_name.pid"
  if [ -f "$pid_file" ]; then
    old_pid=$(cat "$pid_file")
    if kill -0 "$old_pid" 2>/dev/null; then
      echo "  $svc_name: already running (PID: $old_pid)"
      continue
    fi
  fi

  echo "  Starting $svc_name..."
  bash "$start_script" > "$LOG_DIR/$svc_name.log" 2>&1 &
  echo $! > "$pid_file"
  echo "    PID: $(cat "$pid_file") — Log: $LOG_DIR/$svc_name.log"
done

echo "=== All API services started ==="
