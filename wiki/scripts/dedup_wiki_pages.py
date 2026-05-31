#!/usr/bin/env python3
"""
dedup_wiki_pages.py — Wiki 页面去重工具

检测同一主题的多个版本并合并为规范文件。支持两种模式：
  1. --groups JSON 文件：预定义的重复组 {group: [file1, file2, ...]}
  2. --detect：自动检测文件名相似度高的候选组

从 shiji-kb dedup_wiki_pages.py 移植，泛化为通用工具。

用法：
  python3 wiki/scripts/dedup_wiki_pages.py --groups dup_groups.json
  python3 wiki/scripts/dedup_wiki_pages.py --detect --dry-run
  python3 wiki/scripts/dedup_wiki_pages.py --pages-dir docs/wiki/pages --dry-run
"""

import argparse
import json
import re
import shutil
import sys
from pathlib import Path
from page_utils import get_wiki_root, get_pages

FRONTMATTER_RE = re.compile(r'\A---\s*\n(.*?)\n---\s*\n', re.DOTALL)
ID_RE = re.compile(r'^id:\s*(\S+)', re.M)

WIKI_ROOT = get_wiki_root()
DEFAULT_PAGES_DIR = get_pages(WIKI_ROOT)

total_groups = 0
total_deleted = 0
total_kept = 0


def file_quality_score(path: Path) -> tuple:
    """返回 (字节数, 行数, 章节数, 有引用, 有表格)，用于比较质量"""
    content = path.read_text(encoding="utf-8")
    lines = content.splitlines()
    sections = sum(1 for l in lines if l.startswith("##"))
    has_quotes = any(l.startswith(">") for l in lines)
    has_table = any("|" in l for l in lines)
    return (len(content), len(lines), sections, has_quotes, has_table)


def pick_best(files: list[Path]) -> Path:
    """选出质量最好的文件"""
    scored = [(f, file_quality_score(f)) for f in files]
    scored.sort(key=lambda x: x[1], reverse=True)
    return scored[0][0]


def read_id(path: Path) -> str | None:
    """从 frontmatter 读取 id 字段（RFC-liangjing-0026 P1）"""
    try:
        text = path.read_text(encoding="utf-8")
        m = FRONTMATTER_RE.match(text)
        if not m:
            return None
        m2 = ID_RE.search(m.group(1))
        return m2.group(1).strip() if m2 else None
    except Exception:
        return None


def canonical_target(best: Path, pages_dir: Path) -> Path:
    """规范目标路径 = pages_dir / <best 所在 bucket> / <id>.md（RFC-liangjing-0026 P2）"""
    canonical_id = read_id(best)
    if not canonical_id:
        canonical_id = best.stem
    rel = best.relative_to(pages_dir)
    if rel.parent == Path('.'):
        return pages_dir / f"{canonical_id}.md"
    return pages_dir / rel.parent / f"{canonical_id}.md"


def process_group(group_name: str, files: list[Path], pages_dir: Path, dry_run: bool):
    """处理一个重复组"""
    global total_groups, total_deleted, total_kept

    valid = [f for f in files if f.exists()]
    if len(valid) < 2:
        return

    total_groups += 1
    print(f"\n=== 组: {group_name} ({len(valid)} 个版本) ===")
    for f in valid:
        score = file_quality_score(f)
        print(f"  {f.name}: {score[0]}B, {score[1]}行, {score[2]}节, 引用={score[3]}, 表格={score[4]}")

    best = pick_best(files)
    canonical_file = canonical_target(best, pages_dir)
    canonical_id = read_id(best) or best.stem

    print(f"  最优: {best.name}")
    print(f"  规范名: {canonical_id}.md (-> {canonical_file})")

    if dry_run:
        print(f"  [DRY-RUN] 拟合并到 {canonical_file}，删除其余 {len(valid) - 1} 个")
        return

    # P3: best 已是规范目标时跳过覆盖写
    if best.resolve() != canonical_file.resolve():
        canonical_file.parent.mkdir(parents=True, exist_ok=True)
        canonical_file.write_text(best.read_text(encoding="utf-8"), encoding="utf-8")
        print(f"  [写入] {best.name} → {canonical_file}")
        if best.exists():
            best.unlink()
            print(f"  [删除] {best.name}")
        total_deleted += 1

    for f in valid:
        if f == canonical_file or not f.exists():
            continue
        f.unlink()
        print(f"  [删除] {f.name}")
        total_deleted += 1

    total_kept += 1


def auto_detect_groups(pages_dir: Path) -> list[tuple[str, list[Path]]]:
    """自动检测潜在的重复组（基于文件名相似度）"""
    import difflib

    files = sorted(pages_dir.rglob("*.md"))
    groups = []
    used = set()

    for i, f1 in enumerate(files):
        if f1.name in used:
            continue
        group = [f1]
        for f2 in files[i + 1:]:
            if f2.name in used:
                continue
            # 计算文件名相似度（不含 .md）
            s1 = f1.stem
            s2 = f2.stem
            ratio = difflib.SequenceMatcher(None, s1, s2).ratio()
            # 一个名称为另一个的子串也视为候选
            is_substring = s1 in s2 or s2 in s1
            if ratio > 0.6 or is_substring:
                group.append(f2)

        if len(group) >= 2:
            # 为组取个规范名
            names = [f.stem for f in group]
            common = min(names, key=len)
            for n in names:
                used.add(f"{n}.md")
            groups.append((common, group))

    return groups


def main():
    global total_groups, total_deleted, total_kept

    parser = argparse.ArgumentParser(description="Wiki 页面去重工具")
    parser.add_argument("--pages-dir", default=str(DEFAULT_PAGES_DIR))
    parser.add_argument("--groups", help="JSON 组定义文件")
    parser.add_argument("--detect", action="store_true", help="自动检测重复候选")
    parser.add_argument("--dry-run", action="store_true", help="仅列出不修改")
    args = parser.parse_args()

    pages_dir = Path(args.pages_dir)
    if not pages_dir.exists():
        print(f"[ERROR] 页面目录不存在: {pages_dir}", file=sys.stderr)
        sys.exit(1)

    # 收集组
    groups: list[tuple[str, list[Path]]] = []

    if args.groups:
        data = json.loads(Path(args.groups).read_text(encoding="utf-8"))
        for group_name, filenames in data.items():
            files = [pages_dir / fn for fn in filenames]
            groups.append((group_name, files))

    if args.detect:
        groups.extend(auto_detect_groups(pages_dir))

    if not groups:
        print("[ERROR] 未提供组定义。使用 --groups 或 --detect", file=sys.stderr)
        sys.exit(1)

    total_groups = 0
    total_deleted = 0
    total_kept = 0

    for group_name, files in groups:
        process_group(group_name, files, pages_dir, args.dry_run)

    print(f"\n{'=' * 50}")
    print(f"完成！共处理 {total_groups} 组")
    print(f"删除冗余: {total_deleted} 个")
    print(f"保留: {total_kept} 个")


if __name__ == "__main__":
    main()
