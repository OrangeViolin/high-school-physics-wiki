#!/usr/bin/env python3
"""page_utils — 页面路径解析工具，兼容平铺和分桶两种 pages/ 结构。

使用方式（在 wiki 根目录运行脚本时）：
    import sys, pathlib
    sys.path.insert(0, str(pathlib.Path(__file__).parent))
    from page_utils import find_page_file, iter_pages

或者从同级脚本直接 import：
    from page_utils import find_page_file, iter_pages

测试：wiki/tests/test_page_utils.py（find_page_file/iter_pages 单元测试）
      wiki/tests/test_crud_python.py（CRUD 集成场景）
"""
from pathlib import Path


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
