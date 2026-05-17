#!/usr/bin/env python3
"""page_utils — wiki 路径解析工具。

提供两类函数：
  1. wiki 根目录及标准子目录解析（get_wiki_root / get_public / get_pages / get_history）
  2. pages/ 目录内页面文件查找（find_page_file / iter_pages），兼容平铺和分桶结构

使用方式：
    # 同级脚本
    from page_utils import get_wiki_root, get_pages, get_history

    # butler/ 或 hooks/ 子目录脚本
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from page_utils import get_wiki_root, get_pages, get_history

测试：wiki/tests/test_page_utils.py
"""
import os
from pathlib import Path


def get_wiki_root(default: str | None = None) -> Path:
    """返回目标 wiki 的根目录。

    优先级：$WIKI_ROOT 环境变量 > default 参数 > 当前工作目录。
    """
    if "WIKI_ROOT" in os.environ:
        return Path(os.environ["WIKI_ROOT"])
    if default is not None:
        return Path(default)
    return Path.cwd()


def get_public(wiki_root: Path | None = None) -> Path:
    """返回 <wiki_root>/docs/wiki 目录（wiki 公共内容根）。"""
    return (wiki_root if wiki_root is not None else get_wiki_root()) / "docs/wiki"


def get_pages(wiki_root: Path | None = None) -> Path:
    """返回 <wiki_root>/docs/wiki/pages 目录。"""
    return get_public(wiki_root) / "pages"


def get_history(wiki_root: Path | None = None) -> Path:
    """返回 <wiki_root>/docs/wiki/history 目录。"""
    return get_public(wiki_root) / "history"


def find_page_file(slug: str, pages_root: Path) -> Path | None:
    """
    在 pages_root 下查找 {slug}.md，兼容平铺和分桶两种结构。

    平铺：pages_root/{slug}.md
    分桶：pages_root/{bucket}/{slug}.md（任意深度子目录）

    先检查平铺路径（零开销，向后兼容），再递归搜索桶子目录。
    返回找到的第一个匹配路径；未找到返回 None。
    """
    flat = pages_root / f"{slug}.md"
    if flat.exists():
        return flat
    matches = list(pages_root.rglob(f"{slug}.md"))
    return matches[0] if matches else None


def iter_pages(pages_root: Path, pattern: str = "*.md"):
    """
    遍历 pages_root 下所有匹配 pattern 的页面文件，兼容平铺和分桶。

    等价于 pages_root.rglob(pattern)，提供统一入口以便未来扩展。
    结果按路径字典序排列。
    """
    yield from sorted(pages_root.rglob(pattern))
