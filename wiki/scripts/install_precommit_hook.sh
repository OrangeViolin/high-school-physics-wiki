#!/usr/bin/env bash
# install_precommit_hook.sh — 安装 git pre-commit hook（RFC-liangjing-0023）
#
# 在 .git/hooks/pre-commit 注册自动修复脚本，每次 git commit 前：
# 1. 调用 wiki/scripts/fix_pn_format.sh（若存在）修复非法 PN 格式
# 2. 重新 stage 被修复的文件
#
# 用法:
#   bash wiki/scripts/install_precommit_hook.sh
#   bash wiki/scripts/install_precommit_hook.sh --dry-run
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
WIKI_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
HOOK_FILE="$WIKI_ROOT/.git/hooks/pre-commit"
DRY_RUN="${1:-}"

if [[ "$DRY_RUN" == "--dry-run" ]]; then
  if [[ -f "$HOOK_FILE" ]]; then
    echo "[dry-run] 已存在: $HOOK_FILE"
    head -5 "$HOOK_FILE"
  else
    echo "[dry-run] 将创建: $HOOK_FILE"
  fi
  echo "[dry-run] hook 内容："
  cat << 'EOF'
#!/usr/bin/env bash
# pre-commit — 自动修复 PN 格式后 stage（由 install_precommit_hook.sh 安装）
set -euo pipefail

WIKI_ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
FIX_SCRIPT="$WIKI_ROOT/wiki/scripts/fix_pn_format.sh"

if [ -f "$FIX_SCRIPT" ]; then
  bash "$FIX_SCRIPT" >/dev/null 2>&1 || true
  git add -u "$WIKI_ROOT/docs/wiki/pages/" 2>/dev/null || true
fi
EOF
  exit 0
fi

mkdir -p "$(dirname "$HOOK_FILE")"

cat > "$HOOK_FILE" << 'SHELL'
#!/usr/bin/env bash
# pre-commit — 自动修复 PN 格式后 stage（由 install_precommit_hook.sh 安装）
set -euo pipefail

WIKI_ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
FIX_SCRIPT="$WIKI_ROOT/wiki/scripts/fix_pn_format.sh"

if [ -f "$FIX_SCRIPT" ]; then
  bash "$FIX_SCRIPT" >/dev/null 2>&1 || true
  git add -u "$WIKI_ROOT/docs/wiki/pages/" 2>/dev/null || true
fi
SHELL

chmod +x "$HOOK_FILE"
echo "[ok] pre-commit hook 已安装: $HOOK_FILE"
