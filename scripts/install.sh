#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CODEX_DIR="${CODEX_HOME:-$HOME/.codex}"

mkdir -p "$CODEX_DIR"

for file in soul.md hooks.json; do
  dst="$CODEX_DIR/$file"
  [[ -f "$dst" ]] && cp "$dst" "${dst}.bak.$(date +%Y%m%d%H%M%S)"
  cp "$REPO_DIR/config/$file" "$dst"
  echo "[installed] $dst"
done

echo ""
echo "Done! Next: add the 3 keys from config/config.toml.example into ~/.codex/config.toml, then restart Codex Desktop."
