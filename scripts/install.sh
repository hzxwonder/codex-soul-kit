#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CODEX_DIR="${CODEX_HOME:-$HOME/.codex}"

mkdir -p "$CODEX_DIR"

backup_and_copy() {
  local src="$1"
  local dst="$2"
  if [[ -f "$dst" ]]; then
    cp "$dst" "${dst}.bak.$(date +%Y%m%d%H%M%S)"
    echo "[backup] $dst -> ${dst}.bak.*"
  fi
  cp "$src" "$dst"
  echo "[installed] $dst"
}

backup_and_copy "$REPO_DIR/config/soul.md" "$CODEX_DIR/soul.md"
backup_and_copy "$REPO_DIR/config/AGENTS.md" "$CODEX_DIR/AGENTS.md"
backup_and_copy "$REPO_DIR/config/hooks.json" "$CODEX_DIR/hooks.json"

cat <<'EOF'

✅ soul.md, AGENTS.md, and hooks.json installed!

Next steps:
1. Merge the minimal conversation-style keys from config/config.toml.example
   into your ~/.codex/config.toml (do NOT change your existing theme or fonts;
   keep `personality = "none"` and `model_instructions_file = "soul.md"` ABOVE
   all [section] headers!).
2. Fully quit (Cmd+Q) and relaunch Codex Desktop, start a NEW chat, and approve
   the updated hooks.json prompt when asked.
EOF
