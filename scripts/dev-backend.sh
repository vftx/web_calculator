#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
source "$ROOT_DIR/backend/.venv/bin/activate" 2>/dev/null || true
exec uvicorn backend.src.main:app --reload --port 8000
