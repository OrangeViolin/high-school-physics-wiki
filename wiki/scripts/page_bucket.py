"""page_bucket.py — 按页面名拉丁化前缀计算分片子目录。

RFC-tongjian-0002: memex 共享模块，供所有 wiki 统一调用。

算法（通用"拉丁化后两字母"原则）：
  - ASCII 字母/数字开头 → 取前 2 个 ASCII 字母数字（小写）
  - CJK 汉字开头       → 取第一字拼音的前 2 字母（需 pypinyin）
  - 其他 Unicode 字符   → unicodedata NFD 正规化后取前 2 个 alpha 字符
  - 上述均失败          → fallback：UTF-8 编码前 2 字节 hex

用于 pages/ 目录下的文件分布（桶目录名如 "li"、"ab"、"e3"）。

测试：wiki/tests/test_page_bucket.py（算法单元测试）
      wiki/tests/test_bucket_consistency.py（与真实 wiki 端到端验证）
"""

from __future__ import annotations

import re
import unicodedata
import warnings
from pathlib import Path

LEADING_PUNCT_RE = re.compile(r"^[《》（）\"''。，、？！；：·—…‥‧\s]+")

try:
    from pypinyin import pinyin as _pinyin, Style as _Style
    HAS_PYPINYIN = True
except ImportError:
    HAS_PYPINYIN = False
    warnings.warn(
        "pypinyin 未安装，CJK slug 将使用 UTF-8 hex fallback 分桶。"
        "建议: pip install pypinyin",
        RuntimeWarning, stacklevel=2
    )


def page_bucket(name: str) -> str:
    """返回页面名对应的分片目录名（不含 /）。

    通用"拉丁化后两字母"算法，适用于任意语言 wiki。

    >>> page_bucket("刘备")
    'li'
    >>> page_bucket("曹操")
    'ca'
    >>> page_bucket("About")
    'ab'
    >>> page_bucket("AI")
    'ai'
    """
    raw = LEADING_PUNCT_RE.sub("", name)
    if not raw:
        raw = name
    if not raw:
        return "xx"

    first = raw[0]

    # ASCII 字母/数字开头
    if first.isascii() and first.isalnum():
        chars = [c.lower() for c in raw if c.isascii() and c.isalnum()]
        if len(chars) >= 2:
            return chars[0] + chars[1]
        elif len(chars) == 1:
            return chars[0] + "0"
        return "xx"

    # CJK 开头 → 拼音
    if _is_cjk(first):
        if not HAS_PYPINYIN:
            raise ImportError(
                "pypinyin is required for CJK slug bucket calculation. "
                "Install it with: pip install pypinyin"
            )
        return _cjk_bucket(raw)

    # 其他 Unicode 字符 → NFD 正规化取 alpha 字符
    nfd = unicodedata.normalize("NFD", raw)
    alpha = [c.lower() for c in nfd if c.isalpha() and c.isascii()]
    if len(alpha) >= 2:
        return alpha[0] + alpha[1]
    elif len(alpha) == 1:
        return alpha[0] + "0"

    # fallback：UTF-8 前 2 字节 hex
    enc = raw.encode("utf-8")
    return enc[:2].hex() if len(enc) >= 2 else enc.hex().ljust(2, "0")


def _is_cjk(ch: str) -> bool:
    cp = ord(ch)
    return (0x4E00 <= cp <= 0x9FFF or
            0x3400 <= cp <= 0x4DBF or
            0x20000 <= cp <= 0x2A6DF or
            0xF900 <= cp <= 0xFAFF)


def _cjk_bucket(name: str) -> str:
    """取第一字拼音的前 2 字母。"""
    try:
        py = _pinyin(name[0], style=_Style.TONE2)[0][0]
    except Exception:
        return _fallback(name)

    letters = "".join(c for c in py.lower() if c.isalpha())

    if len(letters) >= 2:
        return letters[:2]

    # 单字母拼音（如 "阿" → "a"），取第二字首字母补足
    if len(letters) == 1 and len(name) > 1:
        try:
            py2 = _pinyin(name[1], style=_Style.TONE2)[0][0]
        except Exception:
            return letters + "0"
        l2 = "".join(c for c in py2.lower() if c.isalpha())
        return letters + (l2[0] if l2 else "0")

    return letters.ljust(2, "0")


def _fallback(name: str) -> str:
    if len(name) >= 2:
        return name[:2]
    return (name + "0")[:2]


BASE62_ALPHABET = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'


def hash_bucket(h: str) -> str:
    """Base62 hash → 2-char bucket name (62×16=992 buckets)。

    用于 line_index/ 的子目录分配。首字符原样保留（62 种），
    次字符通过 ALPHABET 索引 %16 映射到 0-f（16 种）。
    """
    first = h[0]
    second = format(BASE62_ALPHABET.index(h[1]) % 16, 'x')
    return first + second


def page_path(slug: str) -> str:
    """返回页面在 pages/ 下的相对路径（含 .md）。

    >>> page_path("刘备")
    'li/刘备.md'
    >>> page_path("About")
    'ab/About.md'
    """
    bucket = page_bucket(slug)
    if bucket:
        return f"{bucket}/{slug}.md"
    return f"{slug}.md"


def resolve_page_file(pages_root: Path, slug: str) -> Path | None:
    """在 pages_root 下查找 slug.md（先查 bucket 子目录，再回退到根目录）。

    用于 edit_page / record_revision 等需要按 slug 找文件路径的脚本。
    """
    bucket = page_bucket(slug)
    candidate = pages_root / bucket / f"{slug}.md"
    if candidate.exists():
        return candidate

    # 兜底：扫描所有子目录（bucket 算法变更后的回退）
    for f in pages_root.rglob(f"{slug}.md"):
        return f

    return None
