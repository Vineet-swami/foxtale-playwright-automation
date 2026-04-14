#!/bin/zsh
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
TIMESTAMP="$(date +"%Y%m%d_%H%M%S")"
REPORT_DIR="$ROOT_DIR/reports"
ARTIFACT_DIR="$ROOT_DIR/artifacts/$TIMESTAMP"

mkdir -p "$REPORT_DIR" "$ARTIFACT_DIR"

cd "$ROOT_DIR"
source .venv/bin/activate
export RUN_ARTIFACT_DIR="$ARTIFACT_DIR"

pytest -m hourly \
  --html="$REPORT_DIR/hourly_report_$TIMESTAMP.html" \
  --self-contained-html \
  --junitxml="$ARTIFACT_DIR/junit.xml"
