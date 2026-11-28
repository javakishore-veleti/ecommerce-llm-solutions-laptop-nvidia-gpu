#!/bin/bash
# run_app.sh — Install dependencies and start the Angular admin-portal

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "=== Admin Portal — Installing dependencies ==="
npm install

echo "=== Admin Portal — Starting Angular dev server on http://localhost:4200 ==="
npx ng serve --host 0.0.0.0 --port 4200
