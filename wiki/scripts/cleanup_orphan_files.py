#!/usr/bin/env python3
"""
cleanup_orphan_files.py — 孤立文件清理

检测 pages 目录中文件名与 frontmatter id 不一致的文件。
安全模式：--dry-run 只列出不修改，--delete 删除残留副本，--rename 重命名。

从 shiji-kb cleanup_orphan_files.py 移植，泛化为通用 wiki 工具。

用法：
  python3 wiki/scripts/cleanup_orphan_files.py --dry-run
  python3 wiki/scripts/cleanup_orphan_files.py --delete --rename
  python3 wiki/scripts/cleanup_orphan_files.py --pages-dir wiki/public/pages --registry wiki/public/pages.json
"""

import argparse
import json
import os
import re
import shutil
import sys
from pathlib import Path
from page_utils import get_wiki_root, get_pages, get_registry

WIKI_ROOT = get_wiki_root()
DEFAULT_PAGES_DIR = get_pages(WIKI_ROOT)
DEFAULT_REGISTRY = get_registry(WIKI_ROOT)


def load_registry(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict) and "pages" in data:
        return data["pages"]
    return data


def get_cleanup_issues(pages_dir: Path, pages: dict) -> list[tuple[str, str, str]]:
    """获取所有孤立文件信息。返回 [(fname, issue_type, detail)]。"""
    issues = []
    for fname in sorted(os.listdir(pages_dir)):
        if not fname.endswith(".md"):
            continue
        fp = pages_dir / fname
        if not fp.is_file():
            continue

        try:
            content = fp.read_text(encoding="utf-8")
        except Exception as e:
            issues.append((fname, "READ_ERROR", str(e)))
            continue

        id_m = re.search(r"^id:\s*(.+)", content, re.MULTILINE)
        if not id_m:
            continue

        fid = id_m.group(1).strip().strip("\"'")
        expected = fid.replace("/", "_") + ".md"

        if fname == expected:
            continue  # 文件名匹配，没问题

        proper_path = pages_dir / expected
        proper_exists = proper_path.exists()
        in_registry = fid in pages

        if proper_exists:
            stem = fname[:-3] if fname.endswith(".md") else fname
            is_substring = stem in expected or expected in stem
            if is_substring:
                issues.append((fname, "STALE_COPY",
                              f"id='{fid}' 正确名={expected} 可删除"))
            else:
                issues.append((fname, "CONTENT_MISMATCH",
                              f"id='{fid}' 文件名合法但内容填错实体"))
        elif in_registry:
            issues.append((fname, "NAME_MISMATCH_IN_REG",
                          f"id='{fid}' 需要重命名"))
        else:
            sz = fp.stat().st_size
            issues.append((fname, "ORPHAN_NO_REG",
                          f"id='{fid}' 不在注册表中, 大小={sz}B"))

    return issues


def main():
    parser = argparse.ArgumentParser(description="孤立文件清理")
    parser.add_argument("--pages-dir", default=str(DEFAULT_PAGES_DIR))
    parser.add_argument("--registry", default=str(DEFAULT_REGISTRY))
    parser.add_argument("--dry-run", action="store_true", help="仅列出，不修改")
    parser.add_argument("--delete", action="store_true", help="允许删除残留副本")
    parser.add_argument("--rename", action="store_true", help="允许重命名")
    args = parser.parse_args()

    pages_dir = Path(args.pages_dir)
    registry_path = Path(args.registry)

    if not pages_dir.exists():
        print(f"[ERROR] 页面目录不存在: {pages_dir}", file=sys.stderr)
        sys.exit(1)

    pages = load_registry(registry_path) if registry_path.exists() else {}
    issues = get_cleanup_issues(pages_dir, pages)

    # 分组
    stale = [i for i in issues if i[1] == "STALE_COPY"]
    name_mismatch = [i for i in issues if i[1] == "NAME_MISMATCH_IN_REG"]
    orphans = [i for i in issues if i[1] == "ORPHAN_NO_REG"]
    content_mismatch = [i for i in issues if i[1] == "CONTENT_MISMATCH"]

    print(f"\n总计孤立文件: {len(issues)}")
    print(f"  STALE_COPY (改名残留, 可安全删除): {len(stale)}")
    print(f"  NAME_MISMATCH_IN_REG (需重命名): {len(name_mismatch)}")
    print(f"  ORPHAN_NO_REG (无注册信息): {len(orphans)}")
    print(f"  CONTENT_MISMATCH (内容填错实体, 保留待修): {len(content_mismatch)}")

    for label, group in [
        ("STALE_COPY — 可删除", stale),
        ("NAME_MISMATCH_IN_REG — 需重命名", name_mismatch),
        ("ORPHAN_NO_REG — 待审查", orphans),
        ("CONTENT_MISMATCH — 保留待修正", content_mismatch),
    ]:
        print(f"\n--- {label} ({len(group)}个) ---")
        for fname, itype, detail in group[:10]:
            print(f"  {fname}  {detail}")
        if len(group) > 10:
            print(f"  ... 还有 {len(group) - 10} 个")

    if args.dry_run:
        print("\n[Dry-run] 未执行修改")
        return

    deleted = 0
    renamed = 0
    errors = 0

    for fname, itype, detail in issues:
        fp = pages_dir / fname

        if itype == "STALE_COPY" and args.delete:
            try:
                fp.unlink()
                print(f"  DELETE {fname}")
                deleted += 1
            except Exception as e:
                print(f"  ERROR {fname}: {e}")
                errors += 1

        elif itype == "NAME_MISMATCH_IN_REG" and args.rename:
            content = fp.read_text(encoding="utf-8")
            id_m = re.search(r"^id:\s*(.+)", content, re.MULTILINE)
            if id_m:
                fid = id_m.group(1).strip().strip("\"'")
                expected = fid.replace("/", "_") + ".md"
                new_path = pages_dir / expected
                if new_path.exists():
                    print(f"  SKIP {fname} → {expected}: 目标已存在")
                    continue
                try:
                    shutil.move(str(fp), str(new_path))
                    print(f"  RENAME {fname} → {expected}")
                    renamed += 1
                except Exception as e:
                    print(f"  ERROR {fname}: {e}")
                    errors += 1

        elif itype == "CONTENT_MISMATCH":
            print(f"  ⚠ KEEP {fname} (内容填错实体，不可删除删除)")

        elif itype == "ORPHAN_NO_REG" and args.delete:
            try:
                fp.unlink()
                print(f"  DELETE ORPHAN {fname}")
                deleted += 1
            except Exception as e:
                print(f"  ERROR {fname}: {e}")
                errors += 1

    print(f"\n完成: 删除 {deleted}, 重命名 {renamed}, 错误 {errors}")


if __name__ == "__main__":
    main()
