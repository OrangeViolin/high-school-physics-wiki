#!/usr/bin/env python3
"""
migrate_schema.py — Schema 版本迁移工具

将 wiki 页面中旧格式/旧字段批量迁移为新规范。
支持 dry-run 预览、分批执行、按规则选择。

迁移规则定义在 MIGRATION_RULES 表中，每条规则包含：
  - 描述
  - 正则（查找模式）
  - 替换模板
  - 置信度（HIGH / MED / LOW）

数据依赖:
  reads: wiki/public/pages/ 下的页面文件 (*.md)
  writes: （dry-run 模式只写 stdout）; --apply 模式下直接修改文件

用法:
    python3 wiki/scripts/migrate_schema.py --dry-run --rule type-rename
    python3 wiki/scripts/migrate_schema.py --apply --rule type-rename --batch-size 50
    python3 wiki/scripts/migrate_schema.py --list-rules
    python3 wiki/scripts/migrate_schema.py --dry-run --rule pn-fullwidth
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parents[1]
PAGES_DIR = ROOT / "wiki" / "public" / "pages"


# ── 迁移规则定义 ──────────────────────────────────────────
MIGRATION_RULES: dict[str, list[dict]] = {
    "type-rename": [
        {
            "desc": "type: organization → type: org",
            "pattern": r'\btype: organization\b',
            "replacement": "type: org",
            "confidence": "HIGH",
        },
    ],
    "pn-fullwidth": [
        {
            "desc": "PN 括号全角化： (NNN-PPP) → （NNN-PPP）",
            "pattern": r'\((\d{3}-\d{3})\)',
            "replacement": r'（\1）',
            "confidence": "HIGH",
        },
    ],
    "heading-level": [
        {
            "desc": "旧节标题 #### → ###",
            "pattern": r'^#### ',
            "replacement": "### ",
            "confidence": "MED",
        },
    ],
}

# ── 行级过滤：某些行不应被迁移 ────────────────────────────
SKIP_LINE_PREFIXES = ("#", ">", "```")


def should_skip_line(line: str) -> bool:
    """检查当前行是否应跳过迁移（注释、blockquote、代码块）。"""
    stripped = line.strip()
    for prefix in SKIP_LINE_PREFIXES:
        if stripped.startswith(prefix):
            return True
    return False


def apply_rule_to_file(
    filepath: Path,
    rules: list[dict],
    dry_run: bool = True,
) -> list[dict]:
    """对单个文件应用一组迁移规则。

    返回修改记录列表：[{"file", "line", "old", "new", "confidence"}]
    """
    text = filepath.read_text(encoding="utf-8")
    original = text
    changes: list[dict] = []

    for rule in rules:
        pattern = re.compile(rule["pattern"])
        for m in pattern.finditer(original):
            # 定位行号
            line_num = original[:m.start()].count("\n") + 1
            # 提取所在行
            line_start = original.rfind("\n", 0, m.start()) + 1
            line_end = original.find("\n", m.end())
            if line_end == -1:
                line_end = len(original)
            line_content = original[line_start:line_end]

            if should_skip_line(line_content):
                continue

            changes.append({
                "file": filepath.name,
                "line": line_num,
                "content": line_content.strip(),
                "old": m.group(0),
                "new": m.expand(rule["replacement"]),
                "confidence": rule["confidence"],
                "desc": rule["desc"],
            })

    if not dry_run:
        # 执行替换（从后往前避免 offset 问题）
        replacements = []
        for rule in rules:
            pattern = re.compile(rule["pattern"])
            for m in pattern.finditer(text):
                line_start = text.rfind("\n", 0, m.start()) + 1
                line_end = text.find("\n", m.end())
                if line_end == -1:
                    line_end = len(text)
                line_content = text[line_start:line_end]
                if should_skip_line(line_content):
                    continue
                replacements.append((m.start(), m.end(), m.expand(rule["replacement"])))

        # 从后往前替换
        for start, end, replacement in sorted(replacements, key=lambda x: -x[0]):
            text = text[:start] + replacement + text[end:]

        if text != original:
            filepath.write_text(text, encoding="utf-8")

    return changes


def main():
    ap = argparse.ArgumentParser(description="Schema 版本迁移工具")
    ap.add_argument("--dry-run", action="store_true", help="预览模式（不修改文件）")
    ap.add_argument("--apply", action="store_true", help="执行迁移（需要配合 --rule）")
    ap.add_argument("--rule", type=str, help="迁移规则名称（如 type-rename）")
    ap.add_argument("--batch-size", type=int, default=50, help="每批处理文件数（默认 50）")
    ap.add_argument("--list-rules", action="store_true", help="列出所有可用规则")
    ap.add_argument("--json", action="store_true", help="JSON 格式输出")
    args = ap.parse_args()

    if args.list_rules:
        print("可用迁移规则：\n")
        for name, rules in MIGRATION_RULES.items():
            print(f"  {name}")
            for r in rules:
                print(f"    - {r['desc']}（置信度: {r['confidence']}）")
            print()
        return

    if not args.rule:
        print("错误: 请指定 --rule（或使用 --list-rules 查看可用规则）", file=sys.stderr)
        sys.exit(1)

    if args.rule not in MIGRATION_RULES:
        print(f"错误: 未知规则 '{args.rule}'。使用 --list-rules 查看可用规则。", file=sys.stderr)
        sys.exit(1)

    if not args.dry_run and not args.apply:
        print("错误: 请指定 --dry-run（预览）或 --apply（执行）", file=sys.stderr)
        sys.exit(1)

    if args.apply:
        args.dry_run = False

    rules = MIGRATION_RULES[args.rule]
    files = sorted(PAGES_DIR.rglob("*.md"))

    # 分批处理
    total_files = len(files)
    batch = args.batch_size
    all_changes: list[dict] = []

    for batch_start in range(0, total_files, batch):
        batch_files = files[batch_start:batch_start + batch]
        for f in batch_files:
            changes = apply_rule_to_file(f, rules, dry_run=args.dry_run)
            all_changes.extend(changes)

        if args.apply:
            remaining = total_files - (batch_start + len(batch_files))
            if remaining > 0:
                progress = min(batch_start + batch, total_files)

    # 统计
    files_affected = len(set(c["file"] for c in all_changes))
    high_count = len([c for c in all_changes if c["confidence"] == "HIGH"])
    med_count = len([c for c in all_changes if c["confidence"] == "MED"])

    if args.json:
        print(json.dumps({
            "rule": args.rule,
            "files_affected": files_affected,
            "changes": len(all_changes),
            "high_confidence": high_count,
            "med_confidence": med_count,
            "details": all_changes,
        }, ensure_ascii=False, indent=2))
        return

    if args.dry_run:
        mode = "预览"
    else:
        mode = "已执行"

    print(f"规则: {args.rule}（{rules[0]['desc']}）")
    print(f"模式: {mode}")
    print(f"影响: {files_affected} 个文件, {len(all_changes)} 处修改")
    print(f"  HIGH 置信度: {high_count} 处")
    print(f"  MED 置信度:  {med_count} 处")
    print()

    # 展示前 20 条修改示例
    for c in all_changes[:20]:
        print(f"  {c['file']} 第{c['line']}行: {c['old']} → {c['new']}  [{c['confidence']}]")

    if len(all_changes) > 20:
        print(f"  ... 及另外 {len(all_changes) - 20} 处")

    if args.dry_run:
        print(f"\n确认无误后执行: python3 wiki/scripts/migrate_schema.py --apply --rule {args.rule}")


if __name__ == "__main__":
    main()
