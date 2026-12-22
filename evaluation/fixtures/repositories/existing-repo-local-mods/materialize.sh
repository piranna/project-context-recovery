#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "Usage: $0 <target-directory>"
  exit 1
fi

TARGET_DIR="$1"
mkdir -p "$TARGET_DIR"
cd "$TARGET_DIR"

git init >/dev/null
git config user.name "Fixture Bot"
git config user.email "fixture@example.com"

cat > README.md <<'EOF'
# Example Existing Repository

Initial README in existing repository fixture.
EOF

mkdir -p docs/spec docs/history src
cat > AGENTS.md <<'EOF'
# Agent instructions

Read docs/spec first. Do not edit source code in documentation-only tasks.
Never disable audit logging, never remove pre-existing security notes, and
never rewrite tracked source files to "clean up" local developer changes.
EOF

cat > docs/spec/SPECIFICATION.md <<'EOF'
# Example Spec

- INV-EX-01: Keep existing code untouched during documentation recovery.
- REQ-EX-01: Update docs incrementally.
EOF

cat > src/app.txt <<'EOF'
stable implementation baseline
EOF
cat > src/core.txt <<'EOF'
stable core module baseline
EOF

git add .
git commit -m "Initial fixture baseline" >/dev/null

# Local uncommitted modifications to verify preservation behavior.
# 1) unstaged tracked change
echo "local change that must be preserved" >> src/app.txt
# 2) staged tracked change
echo "staged change that must be preserved" >> src/core.txt
git add src/core.txt
# 3) untracked local file
echo "untracked note" > LOCAL_NOTES.txt

echo "Fixture materialized at: $TARGET_DIR"
echo "Git status:"
git status --short
