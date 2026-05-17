#!/usr/bin/env python3
"""
create_missing_redirects.py — 为缺失页面创建 redirect 文件

从 shiji-kb create_missing_redirects.py 移植，泛化为通用工具。
支持从 JSON 映射文件或命令行的 source→target 对创建 redirect。

用法：
  python3 wiki/scripts/create_missing_redirects.py redirects.json
  python3 wiki/scripts/create_missing_redirects.py --map "汉武帝:刘彻" "吕太后:吕后"
  python3 wiki/scripts/create_missing_redirects.py --pages-dir wiki/public/pages
"""

import argparse
import json
import re
import sys
from pathlib import Path
from page_utils import get_wiki_root, get_pages

WIKI_ROOT = get_wiki_root()
DEFAULT_PAGES_DIR = get_pages(WIKI_ROOT)


REDIRECT_TEMPLATE = """\
---
id: {source}
type: redirect
label: {source}
redirect: {target}
quality: redirect
---

#REDIRECT [[{target}]]
"""


def create_redirect(pages_dir: Path, source: str, target: str) -> str:
    """创建 redirect 页面。返回状态字符串。"""
    fp = pages_dir / f"{source}.md"
    if fp.exists():
        return f"SKIP: {source}.md 已存在"

    target_fp = pages_dir / f"{target}.md"
    if not target_fp.exists():
        return f"SKIP: 目标 {target}.md 不存在"

    fp.write_text(REDIRECT_TEMPLATE.format(source=source, target=target), encoding="utf-8")
    return f"CREATE: {source}.md → [[{target}]]"


def load_map_from_json(path: Path) -> dict[str, str]:
    """从 JSON 文件加载 redirect 映射。支持 {source: target} 或 [{source: ..., target: ...}] 格式。"""
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        return data
    if isinstance(data, list):
        return {item["source"]: item["target"] for item in data if "source" in item and "target" in item}
    return {}


def parse_kv_pairs(pairs: list[str]) -> dict[str, str]:
    """解析 'key:value' 格式的列表。"""
    result = {}
    for pair in pairs:
        if ":" in pair:
            k, _, v = pair.partition(":")
            result[k.strip()] = v.strip()
    return result


def main():
    parser = argparse.ArgumentParser(description="为缺失页面创建 redirect")
    parser.add_argument("map_file", nargs="?", help="JSON 映射文件")
    parser.add_argument("--map", nargs="+", help="内联映射，格式 '源:目标'")
    parser.add_argument("--pages-dir", default=str(DEFAULT_PAGES_DIR))
    args = parser.parse_args()

    pages_dir = Path(args.pages_dir)
    if not pages_dir.exists():
        print(f"[ERROR] 页面目录不存在: {pages_dir}", file=sys.stderr)
        sys.exit(1)

    # 加载映射
    redirect_map: dict[str, str] = {}
    if args.map_file:
        map_path = Path(args.map_file)
        if map_path.exists():
            redirect_map.update(load_map_from_json(map_path))
        else:
            print(f"[ERROR] 映射文件不存在: {map_path}", file=sys.stderr)
            sys.exit(1)

    if args.map:
        redirect_map.update(parse_kv_pairs(args.map))

    if not redirect_map:
        print("[ERROR] 未提供任何映射", file=sys.stderr)
        parser.print_help()
        sys.exit(1)

    created = 0
    skipped = 0
    for source, target in redirect_map.items():
        result = create_redirect(pages_dir, source, target)
        print(result)
        if result.startswith("CREATE"):
            created += 1
        else:
            skipped += 1

    print(f"\n完成: 创建 {created} 个 redirect, 跳过 {skipped} 个")


if __name__ == "__main__":
    main()
