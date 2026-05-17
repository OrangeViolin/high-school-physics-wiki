#!/usr/bin/env python3
"""page_utils — wiki 路径解析工具（目录约定的唯一权威来源）。

所有脚本必须通过本模块获取路径，不得在脚本内硬编码目录约定。
目录结构以 CONSTITUTION.md §0.2 为最终权威。

## 目录约定速查

    wiki-root/
    ├── corpus/               get_corpus()
    ├── docs/wiki/            get_public()
    │   ├── pages/            get_pages()
    │   ├── history/          get_history()
    │   ├── line_index/       get_line_index()
    │   ├── data/             get_wiki_data()
    │   ├── pages.json        get_registry()
    │   ├── pages.lite.json   get_registry_lite()
    │   ├── recent.lite.jsonl get_recent_lite()
    │   └── recent.diff.jsonl get_recent_diff()
    ├── logs/                 get_logs()
    │   ├── butler/           get_logs_butler()
    │   └── recent/           get_logs_recent()
    ├── data/                 get_data_dir()
    └── local/config/         get_local_config()

## 使用方式

    # 同级脚本（wiki/scripts/）
    from page_utils import get_wiki_root, get_pages, get_registry

    # butler/ 或 hooks/ 子目录脚本
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from page_utils import get_wiki_root, get_pages, get_registry

测试：wiki/tests/test_page_utils.py
"""
import os
from pathlib import Path


# ── wiki 根目录 ───────────────────────────────────────────────────────────────

def get_wiki_root(default: str | None = None) -> Path:
    """返回目标 wiki 的根目录。

    优先级：$WIKI_ROOT 环境变量 > default 参数 > 当前工作目录。
    """
    if "WIKI_ROOT" in os.environ:
        return Path(os.environ["WIKI_ROOT"])
    if default is not None:
        return Path(default)
    return Path.cwd()


# ── docs/wiki/ 公共内容树（对应 GitHub Pages 发布目录）────────────────────────

def get_public(wiki_root: Path | None = None) -> Path:
    """返回 <wiki_root>/docs/wiki 目录（wiki 公共内容根）。"""
    return (wiki_root if wiki_root is not None else get_wiki_root()) / "docs/wiki"


def get_pages(wiki_root: Path | None = None) -> Path:
    """返回 <wiki_root>/docs/wiki/pages 目录。"""
    return get_public(wiki_root) / "pages"


def get_history(wiki_root: Path | None = None) -> Path:
    """返回 <wiki_root>/docs/wiki/history 目录。"""
    return get_public(wiki_root) / "history"


def get_line_index(wiki_root: Path | None = None) -> Path:
    """返回 <wiki_root>/docs/wiki/line_index 目录（行哈希去重索引）。"""
    return get_public(wiki_root) / "line_index"


def get_wiki_data(wiki_root: Path | None = None) -> Path:
    """返回 <wiki_root>/docs/wiki/data 目录（构建产物：fts-index、page_map 等）。"""
    return get_public(wiki_root) / "data"


def get_registry(wiki_root: Path | None = None) -> Path:
    """返回 <wiki_root>/docs/wiki/pages.json（完整注册表）。"""
    return get_public(wiki_root) / "pages.json"


def get_registry_lite(wiki_root: Path | None = None) -> Path:
    """返回 <wiki_root>/docs/wiki/pages.lite.json（精简注册表）。"""
    return get_public(wiki_root) / "pages.lite.json"


def get_recent_lite(wiki_root: Path | None = None) -> Path:
    """返回 <wiki_root>/docs/wiki/recent.lite.jsonl（轻量全局修订日志）。"""
    return get_public(wiki_root) / "recent.lite.jsonl"


def get_recent_diff(wiki_root: Path | None = None) -> Path:
    """返回 <wiki_root>/docs/wiki/recent.diff.jsonl（差异修订日志）。"""
    return get_public(wiki_root) / "recent.diff.jsonl"


# ── wiki-root 级目录（宪法 §0.2）────────────────────────────────────────────

def get_corpus(wiki_root: Path | None = None) -> Path:
    """返回 <wiki_root>/corpus 目录（只读原始语料）。"""
    return (wiki_root if wiki_root is not None else get_wiki_root()) / "corpus"


def get_local_config(wiki_root: Path | None = None) -> Path:
    """返回 <wiki_root>/local/config 目录（本地插件配置）。"""
    return (wiki_root if wiki_root is not None else get_wiki_root()) / "local" / "config"


def get_logs(wiki_root: Path | None = None) -> Path:
    """返回 <wiki_root>/logs 目录（运行日志）。"""
    return (wiki_root if wiki_root is not None else get_wiki_root()) / "logs"


def get_logs_butler(wiki_root: Path | None = None) -> Path:
    """返回 <wiki_root>/logs/butler 目录（butler 队列、锁、计数器）。"""
    return get_logs(wiki_root) / "butler"


def get_logs_recent(wiki_root: Path | None = None) -> Path:
    """返回 <wiki_root>/logs/recent 目录（修订日志归档）。"""
    return get_logs(wiki_root) / "recent"


def get_data_dir(wiki_root: Path | None = None) -> Path:
    """返回 <wiki_root>/data 目录（核心数据资产：句子库、标注数据等）。"""
    return (wiki_root if wiki_root is not None else get_wiki_root()) / "data"


# ── pages/ 目录内页面文件查找 ─────────────────────────────────────────────────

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
