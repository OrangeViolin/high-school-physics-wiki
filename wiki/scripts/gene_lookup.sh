#!/usr/bin/env bash
# gene_lookup.sh — 按优先级查找基因文件，输出路径到 stdout
# 用法: bash wiki/scripts/gene_lookup.sh <GENE-ID>
# 示例: bash wiki/scripts/gene_lookup.sh NEW1-create-page
#
# 优先级（高→低）:
#   1. local/gene/<ID>.md          本 wiki 独有扩展基因
#   2. skills/gene/local/<ID>.md   本 wiki 对共享基因的覆盖
#   3. skills/gene/<ID>.md         memex 共享基因库
#
# RFC-memex-0016

set -euo pipefail

ID="${1:?需要提供基因 ID，例如: NEW1-create-page}"

CANDIDATES=(
    "local/gene/${ID}.md"
    "skills/gene/local/${ID}.md"
    "skills/gene/${ID}.md"
)

for f in "${CANDIDATES[@]}"; do
    if [ -f "$f" ]; then
        echo "$f"
        exit 0
    fi
done

echo "gene_lookup: 未找到基因 ${ID}" >&2
exit 1
