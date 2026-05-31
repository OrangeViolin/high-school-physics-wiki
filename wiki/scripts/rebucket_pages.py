#!/usr/bin/env python3
"""
rebucket_pages.py — 按 page_bucket 算法修正 pages/、history/ 等目录的桶名。

来源: RFC-liangjing-0004

当 page_bucket 算法因安装新依赖（如 pypinyin）或算法升级改变输出时，
页面文件和 history 文件可能滞留在旧桶中。本脚本扫描所有 .md 文件，
将位于错误桶的文件迁移到正确桶，同时同步迁移 history/ 的对应 .jsonl。

用法:
    # WIKI_ROOT 模式（推荐）
    WIKI_ROOT=/path/to/wiki python3 $MEMEX_ROOT/wiki/scripts/rebucket_pages.py

    # 直接指定目录
    python3 $MEMEX_ROOT/wiki/scripts/rebucket_pages.py \
        --pages docs/wiki/pages --history docs/wiki/history

    # 仅预览
    python3 $MEMEX_ROOT/wiki/scripts/rebucket_pages.py --dry-run

安全特性:
    - --dry-run 预览模式，不修改任何文件
    - 先 move pages，再 move history（pages 失败则 history 不动）
    - 跳过无法确定桶名的文件
"""
from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path

# 依赖 page_bucket（可能从任意目录调用，显式加入 wiki/scripts/）
_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))
from page_bucket import page_bucket  # noqa: E402


def migrate_file(filepath: Path, correct_bucket: str, dest_root: Path, dry_run: bool) -> bool:
    """Move file from filepath to dest_root/<correct_bucket>/filename."""
    correct_dir = dest_root / correct_bucket
    correct_path = correct_dir / filepath.name

    if correct_dir == filepath.parent:
        return False  # already in correct bucket

    if correct_path.exists():
        print(f"  冲突: {correct_path} 已存在，跳过 {filepath}")
        return False

    if dry_run:
        print(f"  DRY-RUN: {filepath} → {correct_path}")
        return True

    correct_dir.mkdir(parents=True, exist_ok=True)
    shutil.move(str(filepath), str(correct_path))
    print(f"  迁移: {filepath} → {correct_path}")

    # 清理空目录
    _cleanup_empty_dirs(filepath.parent)
    return True


def _cleanup_empty_dirs(dirpath: Path) -> None:
    """Remove dirpath and its empty parents."""
    for p in [dirpath] + list(dirpath.parents):
        try:
            if p.is_dir() and not any(p.iterdir()):
                p.rmdir()
        except (OSError, PermissionError):
            break


def main():
    parser = argparse.ArgumentParser(description='Rebucket pages, history, and mirrors.')
    parser.add_argument('--pages', default='',
                        help='pages 目录路径（默认: $WIKI_ROOT/docs/wiki/pages）')
    parser.add_argument('--history', default='',
                        help='history 目录路径（默认: $WIKI_ROOT/docs/wiki/history）')
    parser.add_argument('--dry-run', action='store_true',
                        help='预览模式，不修改文件')
    args = parser.parse_args()

    # 解析目录
    pages_dir = Path(args.pages) if args.pages else None
    hist_dir = Path(args.history) if args.history else None

    if not pages_dir:
        wiki_root = os.environ.get('WIKI_ROOT', '')
        if wiki_root:
            pages_dir = Path(wiki_root) / 'docs/wiki/pages'
            hist_dir = Path(wiki_root) / 'docs/wiki/history'
        else:
            print('ERROR: 请指定 --pages 或设置 $WIKI_ROOT', file=sys.stderr)
            sys.exit(1)

    if not pages_dir.is_dir():
        print(f'ERROR: pages 目录不存在: {pages_dir}', file=sys.stderr)
        sys.exit(1)

    if hist_dir and not hist_dir.is_dir():
        print(f'[warn] history 目录不存在: {hist_dir}', file=sys.stderr)
        hist_dir = None

    if args.dry_run:
        print('DRY-RUN 模式 — 不修改任何文件\n')

    # 扫描 pages
    md_files = sorted(pages_dir.rglob('*.md'))
    total = 0
    fixed = 0
    errors = 0

    for fp in md_files:
        slug = fp.stem
        correct = page_bucket(slug)
        if not correct:
            print(f"  跳过（无法确定桶名）: {fp}")
            continue

        total += 1
        if migrate_file(fp, correct, pages_dir, dry_run=args.dry_run):
            fixed += 1

    # 同步迁移 history
    hist_fixed = 0
    if hist_dir:
        hist_files = sorted(hist_dir.rglob('*.jsonl'))
        for fp in hist_files:
            slug = fp.stem
            correct = page_bucket(slug)
            if not correct:
                continue
            if migrate_file(fp, correct, hist_dir, dry_run=args.dry_run):
                hist_fixed += 1

    print(f'\n扫描 pages: {total} 文件, 迁移 {fixed} 个')
    if hist_dir:
        print(f'扫描 history: {len(hist_files) if hist_dir else 0} 文件, 迁移 {hist_fixed} 个')

    if errors:
        print(f'错误: {errors}')
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
