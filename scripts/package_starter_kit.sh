#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUTPUT_PATH="${1:-"${ROOT_DIR}/../marketing-hub-kit.zip"}"

cd "$ROOT_DIR"

python3 scripts/scan_sensitive.py .

rm -f "$OUTPUT_PATH"

if git rev-parse --is-inside-work-tree >/dev/null 2>&1 && git rev-parse --verify HEAD >/dev/null 2>&1; then
  if [ -n "$(git status --porcelain)" ] && [ "${MARKETING_HUB_ALLOW_DIRTY_PACKAGE:-false}" != "true" ]; then
    echo "Refusing to package with uncommitted changes."
    echo "Commit or stash changes, or set MARKETING_HUB_ALLOW_DIRTY_PACKAGE=true for a local draft zip."
    exit 1
  fi

  git archive --format=zip --output="$OUTPUT_PATH" HEAD
else
  zip -r "$OUTPUT_PATH" . \
    -x ".git/*" \
    -x ".env" \
    -x ".env.local" \
    -x ".env.development" \
    -x ".env.test" \
    -x ".env.production" \
    -x ".env.*.local" \
    -x ".DS_Store" \
    -x "*/.DS_Store" \
    -x ".sensitive-terms" \
    -x "__pycache__/*" \
    -x "*/__pycache__/*" \
    -x "node_modules/*" \
    -x ".venv/*" \
    -x "venv/*" \
    -x "content/inbox/*" \
    -x "content/renders/*" \
    -x "content/review/index.html" \
    -x "content/review/state.json" \
    -x "content/review/assets/*" \
    -x "brand/assets/raw-private/*" \
    -x "brands/*/assets/raw-private/*" \
    -x "*service-account*.json" \
    -x "*credentials*.json" \
    -x "oauth*.json" \
    -x "token*.json" \
    -x "cookies*.txt" \
    -x "*.mp4" \
    -x "*.mov" \
    -x "*.m4v" \
    -x "*.wav" \
    -x "*.mp3" \
    -x "*.zip"
fi

echo "Packaged starter kit: $OUTPUT_PATH"
