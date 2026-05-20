#!/usr/bin/env bash
# gene_lookup.sh — 按优先级查找基因文件，输出绝对路径到 stdout
#
# 用法（从 wiki 实例根目录执行）:
#   bash "$MEMEX_ROOT/wiki/scripts/gene_lookup.sh" <GENE-ID>
#
# GENE-ID 支持前缀匹配：NEW1 可匹配 NEW1-create-page.md
#
# 优先级（高→低）:
#   1. $WIKI_ROOT/local/gene/       本 wiki 独有扩展基因
#   2. $MEMEX_ROOT/skills/gene/local/  本 wiki 对共享基因的覆盖
#   3. $MEMEX_ROOT/skills/gene/     memex 共享基因库
#
# 路径从 local/config.md 读取（CWD 须为 wiki 实例根目录）
#
# RFC-memex-0016

set -euo pipefail

ID="${1:?需要提供基因 ID，例如: NEW1 或 NEW1-create-page}"

# 从 local/config.md 解析路径
CONFIG="local/config.md"
if [ ! -f "$CONFIG" ]; then
    echo "gene_lookup: 找不到 $CONFIG，请在 wiki 实例根目录下运行" >&2
    exit 1
fi

MEMEX_ROOT_CFG=$(grep '^MEMEX_ROOT=' "$CONFIG" | cut -d= -f2 | tr -d '[:space:]')
WIKI_ROOT_CFG=$(grep '^PROJECT_ROOT=' "$CONFIG" | cut -d= -f2 | tr -d '[:space:]')

if [ -z "$MEMEX_ROOT_CFG" ] || [ -z "$WIKI_ROOT_CFG" ]; then
    echo "gene_lookup: local/config.md 缺少 MEMEX_ROOT 或 PROJECT_ROOT 字段" >&2
    exit 1
fi

# 前缀匹配：精确匹配优先，再匹配 ID-*.md
_find_gene() {
    local dir="$1"
    [ -d "$dir" ] || return 1
    # 精确匹配
    [ -f "$dir/${ID}.md" ] && echo "$dir/${ID}.md" && return 0
    # 前缀 + 连字符匹配（NEW1 → NEW1-create-page.md）
    local f
    f=$(ls "$dir/${ID}-"*.md 2>/dev/null | head -1)
    [ -n "$f" ] && echo "$f" && return 0
    return 1
}

for dir in \
    "$WIKI_ROOT_CFG/local/gene" \
    "$MEMEX_ROOT_CFG/skills/gene/local" \
    "$MEMEX_ROOT_CFG/skills/gene"
do
    if _find_gene "$dir"; then
        exit 0
    fi
done

echo "gene_lookup: 未找到基因 ${ID}" >&2
exit 1
