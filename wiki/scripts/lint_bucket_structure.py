#!/usr/bin/env python3
"""
lint_bucket_structure.py — LNT16 pages/history 分桶结构检查与修复

docs/wiki/pages/ 和 docs/wiki/history/ 根目录下不应有直接的 .md 文件，
所有文件必须放在按 page_bucket(slug) 计算的分桶子目录中。

用法:
  python3 wiki/scripts/lint_bucket_structure.py            # 只检查
  python3 wiki/scripts/lint_bucket_structure.py --fix      # 检查并修复
  WIKI_ROOT=/path/to/wiki python3 ... --fix                 # 指定 wiki 根

返回码:
  0 = 无分桶错误
  1 = 发现分桶错误（--fix 模式：修复后仍返回 0 表示已全部处理）
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from page_utils import get_wiki_root, get_pages, get_history, get_public
from page_bucket import page_bucket


def find_misplaced(directory: Path) -> list[tuple[Path, Path]]:
    """找出根目录下直接放置的 .md 文件，返回 [(当前路径, 正确路径), ...]"""
    if not directory.exists():
        return []

    misplaced = []
    for f in directory.iterdir():
        if f.is_file() and f.suffix == '.md':
            slug = f.stem
            correct_bucket = page_bucket(slug)
            correct_path = directory / correct_bucket / f.name
            misplaced.append((f, correct_path))
    return misplaced


def find_wrong_bucket(directory: Path) -> list[tuple[Path, Path]]:
    """找出放在错误分桶子目录的 .md 文件（B3 检查）"""
    if not directory.exists():
        return []

    wrong = []
    for subdir in directory.iterdir():
        if not subdir.is_dir():
            continue
        for f in subdir.iterdir():
            if not (f.is_file() and f.suffix == '.md'):
                continue
            slug = f.stem
            # history 文件名格式可能是 slug.vN.md，只取第一段作为 slug
            if '.' in slug:
                slug = slug.split('.')[0]
            expected_bucket = page_bucket(slug)
            if subdir.name != expected_bucket:
                correct_path = directory / expected_bucket / f.name
                wrong.append((f, correct_path))
    return wrong


def move_file(src: Path, dst: Path, dry_run: bool = False) -> bool:
    """移动文件到目标路径，自动创建父目录。目标已存在则报错跳过。"""
    if dst.exists():
        print(f'  [SKIP] 目标已存在，跳过: {dst}', file=sys.stderr)
        return False
    if not dry_run:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src), str(dst))
    print(f'  {"[dry-run] " if dry_run else ""}已迁移: {src} → {dst}')
    return True


def rebuild_registry(wiki_root: Path) -> None:
    """调用 build_registry.py 重建 pages.json 和 pages.lite.json"""
    pages_dir = get_pages(wiki_root)
    public_dir = get_public(wiki_root)
    registry = public_dir / 'pages.json'
    registry_lite = public_dir / 'pages.lite.json'

    script = Path(__file__).parent / 'build_registry.py'
    cmd = [
        sys.executable, str(script),
        str(pages_dir),
        '--out', str(registry),
        '--out-lite', str(registry_lite),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f'  [ERROR] build_registry.py 失败:\n{result.stderr}', file=sys.stderr)
    else:
        # 统计页面数
        import json
        try:
            data = json.loads(registry.read_text())
            count = len(data.get('pages', {}))
            print(f'  重建注册表: {registry}（共 {count} 页）')
        except Exception:
            print(f'  重建注册表: {registry}')


def main():
    parser = argparse.ArgumentParser(description='LNT16 分桶结构检查与修复')
    parser.add_argument('--fix', action='store_true', help='执行修复（移动文件 + 重建注册表）')
    parser.add_argument('--dry-run', action='store_true', help='只显示迁移计划，不实际移动')
    parser.add_argument('--skip-wrong-bucket', action='store_true',
                        help='跳过 B3 错误分桶检查（只检查根目录直接文件）')
    args = parser.parse_args()

    wiki_root = get_wiki_root()
    pages_dir = get_pages(wiki_root)
    history_dir = get_history(wiki_root)

    print(f'lint_bucket_structure: wiki_root={wiki_root}\n')

    # B1: pages 根目录直接文件
    b1 = find_misplaced(pages_dir)
    # B2: history 根目录直接文件
    b2 = find_misplaced(history_dir)
    # B3: 错误分桶（可选）
    b3 = [] if args.skip_wrong_bucket else (
        find_wrong_bucket(pages_dir) + find_wrong_bucket(history_dir)
    )

    total = len(b1) + len(b2) + len(b3)

    if not total:
        print('✅ 分桶结构正常：pages/ 和 history/ 根目录无直接 .md 文件')
        sys.exit(0)

    # 报告
    if b1:
        print(f'B1 pages 根目录直接文件（{len(b1)} 个）:')
        for src, dst in b1:
            print(f'  - {src} → 应移至 {dst}')
    if b2:
        print(f'\nB2 history 根目录直接文件（{len(b2)} 个）:')
        for src, dst in b2:
            print(f'  - {src} → 应移至 {dst}')
    if b3:
        print(f'\nB3 错误分桶文件（{len(b3)} 个）:')
        for src, dst in b3:
            print(f'  - {src} → 应移至 {dst}')

    print(f'\n总计: {total} 个文件分桶错误'
          f'（B1={len(b1)}, B2={len(b2)}, B3={len(b3)}）')

    if not args.fix and not args.dry_run:
        print('建议运行: python3 wiki/scripts/lint_bucket_structure.py --fix')
        sys.exit(1)

    # 修复
    print('\n--- 开始迁移 ---')
    moved = 0
    dry = args.dry_run
    for src, dst in b1 + b2 + b3:
        if move_file(src, dst, dry_run=dry):
            moved += 1

    if not dry and moved > 0:
        print('\n--- 重建注册表 ---')
        rebuild_registry(wiki_root)
        print(f'\n✅ 分桶修复完成，共迁移 {moved} 个文件')
        print('请执行: git add docs/wiki/pages/ docs/wiki/history/ docs/wiki/pages.json docs/wiki/pages.lite.json')
    elif dry:
        print(f'\n[dry-run] 将迁移 {moved} 个文件（未实际执行）')

    sys.exit(0 if (args.fix or args.dry_run) else 1)


if __name__ == '__main__':
    main()
