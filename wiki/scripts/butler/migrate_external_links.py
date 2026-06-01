#!/usr/bin/env python3
"""
migrate_external_links.py — 外部链接批量迁移为 wikilink

将 wiki 页面中指向旧 HTML 页面的链接（如 [显示名](../entities/*.html#entity-XXX)）
批量替换为 [[wikilink]] 格式，通过别名索引解析正确显示名称。

适用场景：
  - 从 HTML 静态网站迁移到 wiki 后的链接格式转换

数据依赖:
  reads: docs/wiki/pages/ 下的页面文件
  reads: docs/wiki/pages.json 或 wiki/alias_index.json（别名 → canonical slug 映射）
  writes: （--dry-run 只输出计划）；--apply 模式下直接修改文件

用法:
    python3 wiki/scripts/butler/migrate_external_links.py --dry-run --output plan.txt
    python3 wiki/scripts/butler/migrate_external_links.py --batch-size 100
    python3 wiki/scripts/butler/migrate_external_links.py --dry-run --json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from page_utils import get_wiki_root, get_pages, get_registry

WIKI_ROOT  = get_wiki_root()
PAGES_DIR  = get_pages(WIKI_ROOT)
PAGES_JSON = get_registry(WIKI_ROOT)


# ── 链接模式 ──────────────────────────────────────────────
# 模式 1: [显示名](../entities/*.html#entity-XXX)
PATTERN_ENTITY = re.compile(r'\[([^\]]+?)\]\(\.\./entities/[^)]+?\.html#entity-([^)]+)\)')

# 模式 2: [显示名](../chapters/*.html)
PATTERN_CHAPTER = re.compile(r'\[([^\]]+?)\]\(\.\./chapters/[^)]+?\.html\)')

# 模式 3: *外部索引*: [A](url), [B](url) 列表行
PATTERN_INDEX_LIST = re.compile(r'^\*外部索引\*:\s*\[([^\]]+)\]\([^)]+\)(?:,\s*\[([^\]]+)\]\([^)]+\))*')

# 黑名单：已知歧义词，无法自动解析
ALIAS_BLACKLIST: set[str] = set()


def load_alias_index() -> dict[str, str]:
    """加载别名索引（alias → canonical slug）。"""
    # 优先使用 pages.json 中的别名字段
    if PAGES_JSON.exists():
        pages = json.loads(PAGES_JSON.read_text(encoding="utf-8"))
        pages_data = pages.get("pages", {})
        alias_map: dict[str, str] = {}
        for slug, info in pages_data.items():
            label = info.get("label", "")
            if label:
                alias_map[label] = slug
            for alias in info.get("aliases", []):
                alias_map[alias] = slug
        return alias_map

    # fallback: 尝试 alias_index.json
    alias_path = WIKI_ROOT / "wiki" / "alias_index.json"
    if alias_path.exists():
        return json.loads(alias_path.read_text(encoding="utf-8"))

    print("警告: 未找到别名索引（pages.json 或 alias_index.json）", file=sys.stderr)
    return {}


def resolve_alias(display_name: str, alias_map: dict[str, str]) -> str | None:
    """解析显示名为 canonical slug。

    返回 None 表示无法解析（保留红链）。
    """
    if display_name in ALIAS_BLACKLIST:
        return None
    return alias_map.get(display_name)


def process_file(
    filepath: Path,
    alias_map: dict[str, str],
    dry_run: bool = True,
) -> list[dict]:
    """处理单个文件，返回替换计划列表。

    每条替换计划：{"file", "old_link", "new_link", "line", "status"}
    """
    text = filepath.read_text(encoding="utf-8")
    original = text
    changes: list[dict] = []

    # 处理模式 1：entity 链接
    for m in PATTERN_ENTITY.finditer(text):
        display_name = m.group(1)
        entity_id = m.group(2)
        slug = resolve_alias(display_name, alias_map)

        if slug:
            new_link = f"[[{slug}|{display_name}]]"
            status = "resolved"
        else:
            # 无法解析 → 保留红链
            new_link = f"[[{display_name}]]"
            status = "unresolved"

        line_num = text[:m.start()].count("\n") + 1
        changes.append({
            "file": filepath.name,
            "line": line_num,
            "old_link": m.group(0),
            "new_link": new_link,
            "status": status,
        })

    # 处理模式 2：chapter 链接（直接转为 wikilink）
    for m in PATTERN_CHAPTER.finditer(text):
        display_name = m.group(1)
        slug = resolve_alias(display_name, alias_map)

        if slug:
            new_link = f"[[{slug}|{display_name}]]"
            status = "resolved"
        else:
            new_link = f"[[{display_name}]]"
            status = "unresolved"

        line_num = text[:m.start()].count("\n") + 1
        changes.append({
            "file": filepath.name,
            "line": line_num,
            "old_link": m.group(0),
            "new_link": new_link,
            "status": status,
        })

    # 处理模式 3：*外部索引* 列表行（标记删除）
    for m in PATTERN_INDEX_LIST.finditer(text):
        line_num = text[:m.start()].count("\n") + 1
        changes.append({
            "file": filepath.name,
            "line": line_num,
            "old_link": m.group(0),
            "new_link": "",  # 整行删除
            "status": "delete_index_row",
        })

    if not dry_run and changes:
        # 从后往前执行替换
        replacements = []
        # 再次匹配（无法复用迭代器）
        for m in PATTERN_ENTITY.finditer(text):
            line_num = text[:m.start()].count("\n") + 1
            change = next((c for c in changes
                          if c["line"] == line_num and c["old_link"] == m.group(0)), None)
            if change:
                replacements.append((m.start(), m.end(), change["new_link"]))

        for m in PATTERN_CHAPTER.finditer(text):
            line_num = text[:m.start()].count("\n") + 1
            change = next((c for c in changes
                          if c["line"] == line_num and c["old_link"] == m.group(0)), None)
            if change:
                replacements.append((m.start(), m.end(), change["new_link"]))

        for m in PATTERN_INDEX_LIST.finditer(text):
            line_num = text[:m.start()].count("\n") + 1
            change = next((c for c in changes
                          if c["line"] == line_num and "delete_index_row" in c.get("status", "")), None)
            if change:
                # 删除整行
                line_start = text.rfind("\n", 0, m.start()) + 1
                line_end = text.find("\n", m.end())
                if line_end == -1:
                    line_end = len(text)
                else:
                    line_end += 1  # 包含换行符
                replacements.append((line_start, line_end, ""))

        # 按位置从后往前替换
        for start, end, new_text in sorted(replacements, key=lambda x: -x[0]):
            text = text[:start] + new_text + text[end:]

        if text != original:
            filepath.write_text(text, encoding="utf-8")

    return changes


def main():
    ap = argparse.ArgumentParser(description="外部链接批量迁移为 wikilink")
    ap.add_argument("--dry-run", action="store_true", help="预览模式（不修改文件）")
    ap.add_argument("--apply", action="store_true", help="执行迁移")
    ap.add_argument("--output", type=str, help="输出替换计划到文件")
    ap.add_argument("--batch-size", type=int, default=100, help="每批处理文件数（默认 100）")
    ap.add_argument("--json", action="store_true", help="JSON 格式输出")
    args = ap.parse_args()

    if not args.dry_run and not args.apply:
        print("错误: 请指定 --dry-run（预览）或 --apply（执行）", file=sys.stderr)
        sys.exit(1)

    if args.apply:
        args.dry_run = False

    alias_map = load_alias_index()
    if not alias_map:
        print("警告: 别名索引为空，所有链接将保留为红链", file=sys.stderr)

    files = sorted(PAGES_DIR.rglob("*.md"))
    all_changes: list[dict] = []

    for batch_start in range(0, len(files), args.batch_size):
        batch = files[batch_start:batch_start + args.batch_size]
        for f in batch:
            changes = process_file(f, alias_map, dry_run=args.dry_run)
            all_changes.extend(changes)

    resolved = len([c for c in all_changes if c["status"] == "resolved"])
    unresolved = len([c for c in all_changes if c["status"] == "unresolved"])
    deleted_rows = len([c for c in all_changes if c["status"] == "delete_index_row"])

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            for c in all_changes:
                f.write(f"{c['file']}:{c['line']}\t{c['status']}\t{c['old_link']}\t→\t{c['new_link']}\n")
        print(f"替换计划已写入: {args.output}")

    if args.json:
        print(json.dumps({
            "files_scanned": len(files),
            "total_changes": len(all_changes),
            "resolved": resolved,
            "unresolved": unresolved,
            "delete_index_rows": deleted_rows,
            "changes": all_changes,
        }, ensure_ascii=False, indent=2))
        return

    if args.dry_run:
        mode = "预览"
    else:
        mode = "已执行"

    print(f"外部链接迁移 {mode}")
    print(f"扫描文件: {len(files)}")
    print(f"总计替换: {len(all_changes)} 处")
    print(f"  已解析 (resolved):     {resolved}")
    print(f"  未解析 (保留红链):     {unresolved}")
    print(f"  外部索引行 (删除):     {deleted_rows}")
    print()

    # 展示示例
    for c in all_changes[:15]:
        print(f"  {c['file']}:{c['line']}  [{c['status']}]")
        print(f"    -: {c['old_link'][:80]}")
        print(f"    +: {c['new_link'][:80]}")
        print()

    if len(all_changes) > 15:
        print(f"  ...及另外 {len(all_changes) - 15} 处")


if __name__ == "__main__":
    main()
