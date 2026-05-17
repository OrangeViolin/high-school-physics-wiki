#!/usr/bin/env python3
"""
refman.py — 通用参考文献管理器

功能：
  1. 从语料中提取正式参考文献列表，解析为结构化数据
  2. 在全书正文中搜索引用上下文（精确引用句子）
  3. 生成标准化的 wiki 页面内容（通过 add_page.py 写入）
  4. 输出 JSON 供 butler 队列使用

可适配不同学术著作，通过命令行参数指定语料路径、
参考文献起止行号、引用标记格式等。

用法:
    # 解析并输出 JSON
    python3 wiki/scripts/refman.py parse --corpus corpus/xxx.txt \\
        --ref-start 6282 --ref-end 6539

    # 生成所有参考页面并写入 wiki
    python3 wiki/scripts/refman.py build --corpus corpus/xxx.txt \\
        --ref-start 6282 --ref-end 6539

    # 批量生成但丁队列条目（追加到 queue.md）
    python3 wiki/scripts/refman.py queue --corpus corpus/xxx.txt \\
        --ref-start 6282 --ref-end 6539
"""
from __future__ import annotations

import argparse
import json
import re
import string
import subprocess
import sys
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Optional


# ─── 项目路径 ─────────────────────────────────────────────
from page_utils import get_wiki_root, get_pages, get_logs_butler, get_corpus

WIKI_ROOT = get_wiki_root()
_SCRIPTS_DIR = Path(__file__).resolve().parent
CORPUS_DEFAULT = get_corpus(WIKI_ROOT) / "人工智能简史3版定_fixed.txt"
PAGES_DIR = get_pages(WIKI_ROOT)
ADD_PAGE = _SCRIPTS_DIR / "add_page.py"
QUEUE_FILE = get_logs_butler(WIKI_ROOT) / "queue.md"


# ─── 数据结构 ─────────────────────────────────────────────
@dataclass
class Reference:
    id: str                      # 页面 slug（英文标题的 slug 化，或中文名）
    label: str                   # 显示名（中文译名优先）
    original_title: str          # 原标题（英文）
    aliases: list[str] = field(default_factory=list)
    tags: list[str] = field(default_factory=lambda: ["参考文献"])
    description: str = ""        # 一句话描述（中文）

    # 完整引用信息
    authors: list[str] = field(default_factory=list)
    year: str = ""
    full_citation: str = ""      # 完整引用格式
    citation_type: str = ""      # book / article / chapter / arxiv / interview / thesis / other

    # 出版信息
    journal: str = ""
    publisher: str = ""
    volume: str = ""
    issue: str = ""
    pages: str = ""

    # 链接
    url: str = ""
    doi: str = ""
    arxiv: str = ""
    download: str = ""

    # 中文版本
    chinese_translation: str = ""  # 中文译本信息
    has_chinese: bool = False

    # 摘要与内容提要
    abstract_zh: str = ""        # 中文内容提要

    # 本书引用上下文
    citations: list[dict] = field(default_factory=list)  # [{"context": "...", "pn": "XXX-YYY"}]


# ─── 语料读取工具 ────────────────────────────────────────
def read_book_text(corpus_path: Path) -> str:
    """读取语料全文。"""
    return corpus_path.read_text(encoding="utf-8")


def read_ref_section(corpus_path: Path, start: int, end: int) -> str:
    """读取参考文献章节内容。

    用 \\n 分割保持与 wc -l 一致，避免 \\f 干扰。
    """
    text = corpus_path.read_text(encoding="utf-8")
    lines = text.split('\n')
    return '\n'.join(lines[start-1:end])


def read_chapter_page_refs(page_path: Path = PAGES_DIR / "参考文献.md") -> list[str]:
    """从已整理的章节页面读取参考文献列表。

    格式：
        [017-001]AARONSON S, 2013. Quantum Computing since Democritus.
        [017-002]...
    """
    content = page_path.read_text(encoding="utf-8")
    entries = []
    for line in content.split('\n'):
        line = line.strip()
        # 匹配 [017-NNN] 开头的行
        m = re.match(r'^\[\d{3}-\d{3}\]\s*(.*)', line)
        if m:
            entry_text = m.group(1).strip()
            if entry_text:
                entries.append(entry_text)
    return entries


# ─── 参考文献解析器 ──────────────────────────────────────
# 参考文献条目的起始模式：全大写作者名 + 逗号 + 首字母缩写
# 例如: "AARONSON S," "BENNETT C H," "CHOMSKY N,"
ENTRY_START_RE = re.compile(
    r'(?:(?<=\n)|(?<=\n\n)|(?<=\.\n)|(?<=\.  )|^)'
    r'((?:[A-Z][A-Z -]+)(?:, (?:[A-Z][A-Za-z]?(?:\.| ))+| [A-Z]\.))'
    r'(?:, | )(\d{4})[.,]'
)

# 新条目的检测模式（同一行内也可能有多个条目）
# 模式: 大写作者名(大写字母+空格+连字符) + 逗号 + 大写首字母缩写
NEW_ENTRY_RE = re.compile(
    r'(?<=[.})\d])\s*(?='
    r'(?:[A-Z][A-Z -]+(?:, [A-Z][A-Za-z]?(?:\.| )+))'
    r'(?:, | )\d{4}[.,]'
    r')'
)

# 中文条目起始检测
CN_ENTRY_RE = re.compile(
    r'(?<=[.})\d])\s*(?='
    r'[一-鿿]{2,}[，,]\s*\d{4}[，.]'
    r')'
)

# 中文译名模式：（中文译名，出版社，年份）
CHINESE_TRANS_RE = re.compile(r'[（\(]([^）\)]*?(?:出版社|出版|印书馆|书店|教育)[^）\)]*)[）\)]')

# arXiv ID
ARXIV_RE = re.compile(r'arxiv:\s*(\d+\.\d+)', re.IGNORECASE)

# DOI
DOI_RE = re.compile(r'doi:\s*(10\.\S+)', re.IGNORECASE)


def clean_text(text: str) -> str:
    """清理 PDF 提取产生的格式垃圾。"""
    # 使用 chr() 或非 raw 字符串 + raw 字符串拼接来解决转义问题
    # \f 和 \n 是 Python 字符串转义（用非 raw），\d 是 regex 转义（用 raw）
    FF = '\f'       # form feed
    NL = '\n'       # newline
    text = re.sub(FF + r'\d+' + NL, NL, text)       # 页眉页码
    text = re.sub(FF, NL, text)
    text = re.sub('//  ' + r'\d+' + NL, NL, text)    # 居中页码
    text = re.sub(NL + '+//  .*?' + NL, NL, text)    # 其他格式垃圾
    text = re.sub('\x0c', NL, text)                  # 额外 form feed
    # 修复连字
    text = text.replace('ﬁ', 'fi').replace('ﬂ', 'fl').replace('ﬀ', 'ff')
    text = text.replace('ﬃ', 'ffi').replace('ﬄ', 'ffl')
    text = re.sub(r'  +', ' ', text)                 # 多个空格合为一个
    return text.strip()


# 英文条目作者-年份起始模式
# 匹配: "AARONSON S, 2013." / "BENNETT C H, 1982." / "CHOMSKY N, 1953."
ENTRY_AUTHOR_RE = re.compile(
    r'[A-Z]{2,}(?: [A-Z]\.?)*'               # 姓(>=2大写) + 名缩写
    r'(?:, [A-Z]{2,}(?: [A-Z]\.?)*)*'         # 其余作者
    r'(?:,? et al\.?)?'                       # 可选 et al.
    r', \d{4}[.,]'                            # , YYYY.
)

# 混合大小写作者名（如 "Schuster M"、"Chen Z"、"Voronkov A"）
MIXED_AUTHOR_RE = re.compile(
    r'[A-Z][a-z]{2,} [A-Z]\.?'               # 驼峰姓 + 名缩写（单作者）
    r'(?:, [A-Z][a-z]{2,} [A-Z]\.?)*'         # 其余驼峰作者
    r'(?:,? et al\.?)?'
    r', \d{4}[.,]'
)

# 中文作者模式：冯志伟，2008.
CN_AUTHOR_RE = re.compile(r'[一-鿿]{2,4}[，,]\s*\d{4}[，.]')


def find_entry_boundaries(text: str) -> list[int]:
    """找出所有条目的起始位置（字符偏移量）。

    先用英文作者模式（ALL-CAPS 姓 + 首字母 + 年份），
    再用中文作者模式（中文名 + 年份）补充。
    """
    boundaries = set()

    def _pre_is_allowed(t: str, p: int) -> bool:
        """检查位置 p 之前的字符是否允许作为条目边界。

        跳过空白，需要前面是句号、右括号等终止符。
        """
        if p == 0:
            return True
        i = p - 1
        while i >= 0 and t[i] in (' ', '\t', '\n', '\r'):
            i -= 1
        if i < 0:
            return True
        return t[i] in ('.', '?', '!', '"', "'", '）', ')', '》', ']', '；', ';')

    # 扫描英文作者模式（全大写）
    for m in ENTRY_AUTHOR_RE.finditer(text):
        if _pre_is_allowed(text, m.start()):
            boundaries.add(m.start())

    # 扫描混合大小写作者模式（如 "Schuster M"）
    for m in MIXED_AUTHOR_RE.finditer(text):
        if _pre_is_allowed(text, m.start()):
            boundaries.add(m.start())

    # 扫描中文作者模式
    for m in CN_AUTHOR_RE.finditer(text):
        if _pre_is_allowed(text, m.start()):
            boundaries.add(m.start())

    return sorted(boundaries)


def split_entries(raw_text: str) -> list[str]:
    """将整个参考文献列表拆分为独立的条目。"""
    # 清理
    text = raw_text
    FF = '\f'
    NL = '\n'
    text = re.sub(FF + r'\d+' + NL, NL, text)        # 页眉页码
    text = re.sub(FF, NL, text)
    text = re.sub('//  ' + r'\d+' + NL, NL, text)     # 居中页码
    text = re.sub(NL + '+//  .*?' + NL, NL, text)     # 其他格式垃圾
    text = re.sub('\x0c', NL, text)                   # 额外 form feed
    # 修复连字
    text = text.replace('ﬁ', 'fi').replace('ﬂ', 'fl').replace('ﬀ', 'ff')
    text = text.replace('ﬃ', 'ffi').replace('ﬄ', 'ffl')
    text = re.sub(r'  +', ' ', text)
    text = text.strip()

    # 移除 "参考文献" 标题
    text = re.sub(r'^\s*参考文献\s*', '', text)
    # 移除页码标记
    text = re.sub(r'// \d+\s*', '', text)
    # 所有行合并
    text = re.sub(r'\n+', ' ', text)

    # 找条目边界
    boundaries = find_entry_boundaries(text)

    if not boundaries:
        return []

    entries = []
    for i, start in enumerate(boundaries):
        end = boundaries[i+1] if i+1 < len(boundaries) else len(text)
        entry = text[start:end].strip()
        if entry and len(entry) > 15:
            entries.append(entry)

    return entries


def parse_entry(entry_text: str) -> Optional[Reference]:
    """解析单条参考文献文本为结构化数据。"""
    text = entry_text.strip()
    if not text:
        return None

    # --- 用年份锚定：找 ", YYYY" 模式 ---
    # 年份通常在作者名后
    year_match = re.search(r',\s*(\d{4})[.,]', text[:80])
    if not year_match:
        year_match = re.search(r'[，,]\s*(\d{4})[，.]', text[:60])  # 中文条目

    if year_match:
        year = year_match.group(1)
        author_text = text[:year_match.start()].strip()
        rest = text[year_match.end():].strip()
        authors = parse_authors_v2(author_text)
    else:
        # --- 无年份容错：全大写作者名 + 标题 ---
        # 吃尽全大写作者段，遇到 CamelCase 标题词停止
        pos = 0
        while pos < len(text):
            m = re.match(r'[A-Z]{2,}(?:\s+[A-Z]\.?)?', text[pos:])
            if not m:
                break
            pos += m.end()
            sep = re.match(r'\s*,\s*', text[pos:])
            if sep:
                pos += sep.end()
                # 下一词不是全大写 → 标题开始
                if not re.match(r'[A-Z]{2,}', text[pos:]):
                    break
            else:
                # 可能有个句点（如 AARONSON S.）然后空格接标题
                sep = re.match(r'\s*\.\s+', text[pos:])
                if sep:
                    pos += sep.end()
                break

        author_text = text[:pos].rstrip(',. ').strip()
        rest = text[pos:].strip() if pos < len(text) else ""
        authors = parse_authors_v2(author_text) if author_text else []
        year = ""

    if not authors:
        return None

    # --- 提取中文译名 ---
    chinese_info = ""
    chinese_match = CHINESE_TRANS_RE.search(rest)
    if chinese_match:
        chinese_info = chinese_match.group(1).strip()
        rest = rest[:chinese_match.start()].strip()

    # --- 提取标题（第一个句号之前的内容，或 // 之前的内容） ---
    title = ""
    after_title = rest

    # 查找标题结束位置：遇到句点+空格+大写字母（出版社/期刊）
    # 或是 //
    title_end = -1
    slash_match = rest.find('//')
    if slash_match > 0:
        title = rest[:slash_match].strip()
        after_title = rest[slash_match:].strip()
    else:
        # 尝试找第一个句点
        dot_pos = rest.find('.')
        if dot_pos > 0:
            title = rest[:dot_pos].strip()
            after_title = rest[dot_pos+1:].strip()
        else:
            title = rest
            after_title = ""

    # 清理标题
    title = title.strip().rstrip('.')
    title = re.sub(r'\s+', ' ', title)

    # --- 判断引用类型 ---
    citation_type = "other"
    is_chapter = "//" in entry_text
    is_arxiv = bool(ARXIV_RE.search(entry_text))
    is_thesis = "PhD" in entry_text or "Master's" in entry_text or "Thesis" in entry_text
    is_interview = "Interview" in entry_text or "Oral History" in entry_text

    if is_arxiv:
        citation_type = "arxiv"
    elif is_chapter:
        citation_type = "chapter"
    elif is_thesis:
        citation_type = "thesis"
    elif is_interview:
        citation_type = "interview"
    elif re.search(r'(?:Nature|Science|Proceedings|Journal|Communications|Transactions|Magazine|Review|Letters?)', after_title):
        citation_type = "article"
    elif re.search(r'(?:Press|Publisher|Books|Company|Wiley|Springer|Elsevier|MIT|Cambridge|Oxford)', after_title):
        citation_type = "book"

    # --- 提取期刊信息 ---
    journal = ""
    volume = ""
    issue = ""
    pages = ""

    if citation_type == "article":
        # 期刊名通常在第一个句点后、逗号前
        # 或者前面是 // 之后的内容
        journal_match = re.match(r'\s*(.+?)(?:,\s*(\d+))?(?:\((\d+)\))?[:\s,](\d+[–-]\d+)', after_title)
        if journal_match:
            journal = journal_match.group(1).strip()
            volume = journal_match.group(2) or ""
            issue = journal_match.group(3) or ""
            pages = f"{journal_match.group(4)}"
        else:
            # 简单提取
            parts = after_title.split('.')
            if parts:
                journal = parts[0].strip()

    # --- 提取 arXiv ID ---
    arxiv_match = ARXIV_RE.search(entry_text)
    arxiv_id = arxiv_match.group(1) if arxiv_match else ""

    # --- 生成 slug 和 label ---
    # 用英文标题生成 slug
    slug = title_to_slug(title)
    if not slug:
        # 回退：用作者+年份
        first_author = authors[0] if authors else "unknown"
        slug = f"{first_author.split(',')[0].lower()}{year}"

    label = title
    if not chinese_info:
        # 如果没有中文译名，检查是否是中文条目
        if re.search(r'[一-鿿]', title):
            pass  # 已经是中文
        else:
            # 生成简洁标签
            label = title[:60] + "…" if len(title) > 60 else title
    else:
        label = chinese_info.split("，")[0] if "，" in chinese_info else chinese_info
        label = label.split("：")[0] if "：" in label else label

    # --- 构建引用字符串 ---
    if not chinese_info and citation_type == "book" and re.search(r'[一-鿿]', entry_text):
        # 中文书
        full_citation = entry_text
        has_chinese = True
    else:
        full_citation = entry_text
        has_chinese = bool(chinese_info)

    return Reference(
        id=slug,
        label=label,
        original_title=title,
        aliases=[title] if title and title != label else [],
        tags=["参考文献"],
        description=title[:80] + "…" if len(title) > 80 else title,
        authors=authors,
        year=year,
        full_citation=full_citation,
        citation_type=citation_type,
        journal=journal,
        volume=volume,
        issue=issue,
        pages=pages,
        arxiv=arxiv_id,
        chinese_translation=chinese_info,
        has_chinese=has_chinese,
        abstract_zh=f"（待补充：{title} 的内容提要）",
    )


def parse_authors_v2(text: str) -> list[str]:
    """从作者字符串中提取作者名列表。

    格式：作者的姓全大写，名缩写跟在姓后
    例如: "AARONSON S" → 一位作者
          "ALAMMAR J, GROOTENDORST M" → 两位作者
          "BENNETT C H, GACS P, LI M, VITANYI P" → 四位作者
    """
    text = re.sub(r'\s*et\s+al[.,]?\s*$', '', text)
    text = text.strip()

    if not text:
        return []

    parts = text.split(',')

    authors = []
    buffer = ""

    for part in parts:
        part = part.strip()
        if not part:
            continue

        # 检测是否为新作者：
        # 全大写如 "AARONSON", "GROOTENDORST", "LI"
        # 驼峰如 "Schuster", "Voronkov"
        is_new_author = re.match(r'^(?:[A-Z][A-Z -]{2,}|[A-Z][a-z]{2,})', part)

        if is_new_author:
            if buffer:
                authors.append(buffer.strip())
            buffer = part
        else:
            # 这是前一个作者的 extra initials
            buffer += " " + part

    if buffer:
        authors.append(buffer.strip())

    return authors




def title_to_slug(title: str) -> str:
    """将标题转换为 slug（用于页面 ID）。"""
    if not title:
        return ""
    slug = title.lower()
    slug = slug.replace("'", '').replace('"', '')
    slug = slug.replace('ł', 'l').replace('é', 'e')
    # 如果包含中文，直接用中文作 slug
    if re.search(r'[一-鿿]', slug):
        slug = re.sub(r'[^a-z0-9一-鿿]+', '-', slug)
    else:
        slug = re.sub(r'[^a-z0-9]+', '-', slug)
    slug = slug.strip('-')
    slug = slug[:80]
    return slug


# ─── 引用上下文查找 ─────────────────────────────────────
def find_citation_contexts(corpus_path: Path, reference: Reference, max_contexts: int = 5) -> list[dict]:
    """在全书正文中搜索该参考文献被引用的上下文。"""
    text = read_book_text(corpus_path)
    results = []

    # 搜索关键词：作者姓 + 标题关键词
    keywords = []
    if reference.authors:
        # 取第一作者姓氏（中文或英文）
        first = reference.authors[0]
        # 处理 "BENNETT C H" → "BENNETT"
        lastname = first.split(',')[0].strip()
        if lastname.isupper():
            keywords.append(lastname.title())
        else:
            keywords.append(lastname)

    if reference.year:
        keywords.append(reference.year)

    # 用标题关键词辅助搜索
    title_words = reference.original_title.split()[:5]
    for w in title_words:
        if len(w) > 4 and w[0].isupper():
            keywords.append(w)

    # 只取前2个关键词防止误匹配
    search_terms = keywords[:3]
    if not search_terms:
        return results

    # 搜索正文段落
    lines = text.split('\n')  # 用 \n 分割以保持行号一致性
    current_chapter = ""
    current_para = []
    chapter_lines = []

    for line in lines:
        line = line.strip()
        # 检测章节标题
        chapter_match = re.match(r'第(\d+)章', line)
        if chapter_match:
            if current_para:
                chapter_lines.append((current_chapter, '\n'.join(current_para)))
            current_chapter = f"第{chapter_match.group(1)}章"
            current_para = [line]
        elif '[001-' in line or '[002-' in line or '[003-' in line or '[004-' in line or '[005-' in line or '[006-' in line or '[007-' in line or '[008-' in line or '[009-' in line or re.match(r'\[\d{3}-\d{3}\]', line):
            if current_para:
                chapter_lines.append((current_chapter, '\n'.join(current_para)))
            current_para = [line]
        else:
            if line:
                current_para.append(line)

    if current_para:
        chapter_lines.append((current_chapter, '\n'.join(current_para)))

    # 在每个段落中搜索
    for ch, para in chapter_lines:
        matched = False
        for term in search_terms:
            if term and len(term) > 2 and term in para:
                matched = True
                break

        if matched:
            # 提取段落引用标记
            pn_match = re.match(r'\[(\d{3}-\d{3})\]\s*(.*)', para[:50])
            pn = pn_match.group(1) if pn_match else ""

            # 提取完整句子（去掉标记后的文本）
            para_text = para
            para_text = re.sub(r'\[[\d-]+\]\s*', '', para_text)
            para_text = re.sub(r'^\s*\d+\s*$', '', para_text)
            para_text = para_text.strip()

            if para_text and len(para_text) > 20:
                results.append({
                    "context": para_text[:300] + "…" if len(para_text) > 300 else para_text,
                    "pn": pn if pn else f"（{ch}）",
                    "chapter": ch
                })

    # 去重，限制数量
    seen = set()
    unique = []
    for r in results:
        key = r["context"][:50]
        if key not in seen:
            seen.add(key)
            unique.append(r)

    return unique[:max_contexts]


# ─── 页面生成 ────────────────────────────────────────────
def build_alias_map(pages_dir: Path = PAGES_DIR) -> dict[str, str]:
    """扫描现有 wiki 页面，构建 {英文姓氏: 页面slug} 映射。"""
    import yaml  # lazy import to avoid dependency for basic parsing
    mapping = {}
    for f in pages_dir.rglob('*.md'):
        content = f.read_text(encoding='utf-8')
        m = re.match(r'^---\n(.*?)\n---', content, re.DOTALL)
        if not m:
            continue
        try:
            fm = yaml.safe_load(m.group(1))
        except Exception:
            continue

        # 从文件名提取 slug：[[name|display]].md → name
        stem = f.stem
        slug_match = re.match(r'\[\[(.+?)(?:\|.+?)?\]\]', stem)
        slug = slug_match.group(1) if slug_match else stem

        # 收集所有可用的英文名
        names = set()
        aliases = fm.get('aliases', [])
        if isinstance(aliases, list):
            for a in aliases:
                if a and isinstance(a, str):
                    names.add(a.strip())
                    parts = a.split()
                    if len(parts) > 1:
                        names.add(parts[-1].strip())  # 姓
        label = fm.get('label', '')
        if label and isinstance(label, str):
            names.add(label.strip())

        for name in names:
            key = re.sub(r'[^a-z]', '', name.lower())
            if key and len(key) >= 2:
                mapping[key] = slug

    return mapping


def add_author_wikilinks(ref: Reference, alias_map: dict[str, str]) -> list[str]:
    """为参考文献的作者查找已有 wiki 页面，返回 wikilink 列表。"""
    links = []
    for author in ref.authors:
        # 提取姓（仅第一个词，忽略名缩写）
        surname = author.split(',')[0].strip().split()[0]
        # 清理标点
        surname = re.sub(r'[^A-Za-z]', '', surname)
        if not surname or len(surname) < 2:
            continue

        key = surname.lower()
        if key in alias_map:
            slug = alias_map[key]
            links.append(slug)

    # 也试试标题关键词
    for word in ref.original_title.split()[:5]:
        word = re.sub(r'[^A-Za-z]', '', word)
        if len(word) >= 4 and word[0].isupper():
            key = word.lower()
            if key in alias_map and alias_map[key] not in links:
                links.append(alias_map[key])

    return list(dict.fromkeys(links))  # 去重保持顺序


def generate_page_content(ref: Reference, alias_map: dict[str, str] | None = None) -> str:
    """生成参考页面的完整 wiki 内容。"""
    lines = []

    # Frontmatter
    lines.append("---")
    lines.append(f"id: {ref.id}")
    lines.append(f"type: reference")
    lines.append(f'label: "{ref.label}"')
    if ref.aliases:
        aliases_str = ", ".join(f'"{a}"' for a in ref.aliases)
        lines.append(f"aliases: [{aliases_str}]")
    else:
        lines.append("aliases: []")
    lines.append(f"tags: [参考文献]")
    lines.append(f'description: "{ref.description}"')

    # 元数据扩展字段
    lines.append(f"year: {ref.year}")
    lines.append(f"citation_type: {ref.citation_type}")
    if ref.has_chinese:
        lines.append(f"has_chinese: true")
    if ref.arxiv:
        lines.append(f"arxiv: {ref.arxiv}")
    lines.append("---")
    lines.append("")

    # 标题
    lines.append(f"## {ref.label}")
    lines.append("")

    # 原标题
    if ref.original_title:
        lines.append(f">{ref.original_title}")
        lines.append("")

    # 完整引用
    lines.append("### 完整引用")
    lines.append("")
    lines.append(ref.full_citation)
    lines.append("")

    # 链接
    has_links = ref.url or ref.doi or ref.arxiv
    if has_links:
        lines.append("### 链接")
        lines.append("")
        if ref.url:
            lines.append(f"- **官方链接**: [{ref.url}]({ref.url})")
        if ref.doi:
            lines.append(f"- **DOI**: [{ref.doi}](https://doi.org/{ref.doi})")
        if ref.arxiv:
            lines.append(f"- **arXiv**: [{ref.arxiv}](https://arxiv.org/abs/{ref.arxiv})")
        lines.append("")

    # 内容提要
    lines.append("### 内容提要")
    lines.append("")
    lines.append(ref.abstract_zh)
    lines.append("")

    # 本书引用
    if ref.citations:
        lines.append("### 本书引用")
        lines.append("")
        for cit in ref.citations:
            lines.append("> " + cit["context"])
            lines.append(">")
            lines.append(f"> （{cit['pn']}）")
            lines.append("")

    # 关联页面（wikilinks）
    if alias_map:
        linked_pages = add_author_wikilinks(ref, alias_map)
        if linked_pages:
            lines.append("### 关联页面")
            lines.append("")
            for slug in linked_pages:
                lines.append(f"- [[{slug}]]")
            lines.append("")

    return '\n'.join(lines)


def save_page(ref: Reference, content: str, summary: str = "", dry_run: bool = False) -> bool:
    """通过 add_page.py 写入页面。"""
    if dry_run:
        print(f"[DRY RUN] 页面: {ref.id} → {ref.label}")
        print(f"  内容预览: {content[:100]}...")
        return True

    result = subprocess.run(
        [sys.executable, str(ADD_PAGE), ref.id, "-",
         "--summary", summary or f"新增参考文献: {ref.label}",
         "--author", "refman"],
        input=content,
        capture_output=True, text=True,
        cwd=ROOT
    )
    if result.returncode == 0:
        print(f"✓ {ref.id} — {ref.label}")
        return True
    else:
        print(f"✗ {ref.id} — {ref.label}: {result.stderr.strip()}")
        return False


# ─── 队列生成 ────────────────────────────────────────────
def add_to_queue(refs: list[Reference], queue_path: Path = QUEUE_FILE) -> str:
    """生成 butler 队列条目（添加到 P2 区域），自动去重。"""
    # 批次内去重（保留首次出现的条目）
    seen = set()
    unique_refs = []
    for ref in refs:
        if ref.id not in seen:
            seen.add(ref.id)
            unique_refs.append(ref)

    lines = []
    for ref in unique_refs:
        label_clean = ref.label.replace('"', "'").replace('|', '-')
        lines.append(f"- [ ] `create-reference-page | {ref.id} | 创建参考文献：{label_clean}`")

    content = '\n'.join(lines) + '\n'
    dup_count = len(refs) - len(unique_refs)

    if not queue_path.exists():
        queue_path.write_text(
            "# 人工智能简史 Wiki 任务队列\n\n"
            "## P1 优先任务\n\n"
            "## P2 普通任务\n\n" + content +
            "## P3 低优先级\n",
            encoding="utf-8"
        )
        msg = f"✓ 已写入 {len(unique_refs)} 条参考文献到队列"
        if dup_count:
            msg += f"（跳过 {dup_count} 条重复）"
        print(msg + f": {queue_path}")
        return content

    existing = queue_path.read_text(encoding="utf-8")

    # 对已有条目去重
    existing_slugs = set()
    for line in existing.split('\n'):
        if 'create-reference-page | ' in line:
            slug = line.split('|')[1].strip()
            existing_slugs.add(slug)

    new_lines = []
    dedup_count = 0
    for ref in unique_refs:
        if ref.id in existing_slugs:
            dedup_count += 1
            continue
        label_clean = ref.label.replace('"', "'").replace('|', '-')
        new_lines.append(f"- [ ] `create-reference-page | {ref.id} | 创建参考文献：{label_clean}`")

    if not new_lines:
        print(f"− 所有 {len(unique_refs)} 条均已存在队列中，跳过")
        return ""

    # 在 ## P2 普通任务 区域末尾插入
    marker = "## P2 普通任务"
    p2_pos = existing.find(marker)
    if p2_pos == -1:
        new_content = existing.rstrip() + "\n\n" + "\n".join(new_lines) + "\n"
    else:
        after_p2 = existing[p2_pos + len(marker):]
        next_marker = after_p2.find("\n## ")
        if next_marker == -1:
            new_content = existing + "\n" + "\n".join(new_lines) + "\n"
        else:
            insert_pos = p2_pos + len(marker) + next_marker
            new_content = (
                existing[:insert_pos] + "\n" +
                "\n".join(new_lines) + "\n" +
                existing[insert_pos:]
            )

    queue_path.write_text(new_content, encoding="utf-8")
    total_new = len(new_lines)
    summary_parts = []
    if dup_count:
        summary_parts.append(f"批次内去重 {dup_count} 条")
    if dedup_count:
        summary_parts.append(f"跳过队列中已有 {dedup_count} 条")
    summary = "（" + "，".join(summary_parts) + "）" if summary_parts else ""
    print(f"✓ 新增 {total_new} 条参考文献到队列 {summary}".strip())
    return content


# ─── 主流程 ──────────────────────────────────────────────
def cmd_parse(args) -> list[Reference]:
    """解析参考文献并输出 JSON。"""
    if args.from_chapter_page:
        entries = read_chapter_page_refs()
        print(f"从章节页面读取 {len(entries)} 条参考文献", file=sys.stderr)
    else:
        raw = read_ref_section(args.corpus, args.ref_start, args.ref_end)
        entries = split_entries(raw)
        print(f"发现 {len(entries)} 条参考文献条目", file=sys.stderr)

    refs = []
    for entry in entries:
        ref = parse_entry(entry)
        if ref:
            refs.append(ref)
        else:
            print(f"⚠ 无法解析: {entry[:60]}...", file=sys.stderr)

    print(f"成功解析 {len(refs)} / {len(entries)} 条", file=sys.stderr)

    # 查找引用上下文
    if args.contexts:
        print(f"查找引用上下文...", file=sys.stderr)
        for i, ref in enumerate(refs):
            ref.citations = find_citation_contexts(args.corpus, ref, max_contexts=3)
            if (i + 1) % 20 == 0:
                print(f"  进度: {i+1}/{len(refs)}", file=sys.stderr)

    # 输出 JSON
    if args.output:
        data = [asdict(r) for r in refs]
        output_path = Path(args.output)
        output_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"✓ 输出 JSON: {output_path}", file=sys.stderr)
    else:
        print(json.dumps([asdict(r) for r in refs], ensure_ascii=False, indent=2))

    return refs


def cmd_build(args):
    """生成参考页面并写入 wiki。"""
    if args.from_chapter_page:
        entries = read_chapter_page_refs()
        print(f"从章节页面读取 {len(entries)} 条参考文献")
    else:
        raw = read_ref_section(args.corpus, args.ref_start, args.ref_end)
        entries = split_entries(raw)
        print(f"发现 {len(entries)} 条参考文献条目")

    # 如果指定了 --slug，只构建特定页面
    if args.slug:
        matching = []
        for entry in entries:
            ref = parse_entry(entry)
            if ref and ref.id == args.slug:
                matching.append(entry)
                break
        entries = matching
        if not entries:
            print(f"⚠ 未找到 slug 为 '{args.slug}' 的条目")
            return 0, 0, 0
        print(f"单页模式: {args.slug}")

    print(f"发现 {len(entries)} 条参考文献条目")

    # 过滤已存在的页面
    existing_ids = {f.stem for f in PAGES_DIR.rglob("*.md")}

    # 载入别名映射（用于 wikilink）
    alias_map = build_alias_map() if args.link_existing else None
    if alias_map:
        print(f"已加载 {len(alias_map)} 个别名映射")

    success = 0
    fail = 0
    skipped = 0

    for i, entry in enumerate(entries):
        ref = parse_entry(entry)
        if not ref:
            print(f"⚠ [{i+1}] 无法解析: {entry[:60]}...")
            fail += 1
            continue

        # 检查是否已存在
        if ref.id in existing_ids:
            print(f"− [{i+1}] 跳过（已存在）: {ref.label}")
            skipped += 1
            continue

        # 查找引用上下文
        if args.contexts:
            ref.citations = find_citation_contexts(args.corpus, ref, max_contexts=3)

        # 生成页面内容（含 wikilink）
        content = generate_page_content(ref, alias_map=alias_map)

        # 写入
        if save_page(ref, content, dry_run=args.dry_run):
            success += 1
        else:
            fail += 1

    print(f"\n结果: {success} 成功, {fail} 失败, {skipped} 跳过")
    return success, fail, skipped


def cmd_queue(args):
    """生成 butler 队列条目。"""
    refs = cmd_parse(args)
    if not refs:
        print("⚠ 没有解析到参考文献，无法生成队列")
        return

    content = add_to_queue(refs)
    if content:
        print(f"✓ {len(refs)} 条已加入队列")
    else:
        print("− 队列未变更")


def cmd_find_context(args):
    """为已有的参考页面补充引用上下文。"""
    raw = read_ref_section(args.corpus, args.ref_start, args.ref_end)
    entries = split_entries(raw)

    for entry in entries:
        ref = parse_entry(entry)
        if not ref:
            continue

        # 检查页面是否存在
        page_file = PAGES_DIR / f"{ref.id}.md"
        if not page_file.exists():
            continue

        # 查找引用上下文
        citations = find_citation_contexts(args.corpus, ref, max_contexts=5)
        if citations:
            print(f"\n## {ref.label}")
            for cit in citations:
                print(f"> {cit['context']}")
                print(f">")
                print(f"> （{cit['pn']}）")
                print()


def cmd_enrich(args):
    """为单个已存在的参考页面补充引用上下文（编辑模式）。"""
    # 读取目前的 JSON 文件或直接查找
    pass


# ─── CLI ──────────────────────────────────────────────────
def _shared_parent() -> argparse.ArgumentParser:
    """共享参数父解析器。"""
    p = argparse.ArgumentParser(add_help=False)
    p.add_argument("--corpus", type=Path, default=CORPUS_DEFAULT,
                   help=f"语料路径（默认: {CORPUS_DEFAULT}）")
    p.add_argument("--ref-start", type=int, default=6282,
                   help="参考文献起始行号（1-indexed，默认: 6282）")
    p.add_argument("--ref-end", type=int, default=6539,
                   help="参考文献结束行号（默认: 6539）")
    p.add_argument("--output", "-o", type=str, default="",
                   help="输出 JSON 文件路径")
    p.add_argument("--contexts", action="store_true", default=True,
                   help="查找引用上下文（默认开启）")
    p.add_argument("--no-contexts", action="store_false", dest="contexts",
                   help="跳过引用上下文查找")
    p.add_argument("--dry-run", "-n", action="store_true",
                   help="仅预览，不写入文件")
    p.add_argument("--from-chapter-page", action="store_true",
                   help="从已整理的章节页面（参考文献.md）解析，而非 PDF 语料")
    return p


def main():
    shared = _shared_parent()
    parser = argparse.ArgumentParser(
        description="通用参考文献管理器 — 解析、生成、队列",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        parents=[shared],
        epilog=__doc__
    )

    sub = parser.add_subparsers(dest="command", required=True)

    # parse
    p = sub.add_parser("parse", parents=[shared], help="解析并输出 JSON")

    # build
    p = sub.add_parser("build", parents=[shared], help="生成并写入所有参考页面")
    p.add_argument("--slug", type=str, default="",
                   help="只构建指定 slug 的单页")
    p.add_argument("--link-existing", action="store_true", default=True,
                   help="为已有 wiki 页面的作者添加 wikilink（默认开启）")
    p.add_argument("--no-link-existing", action="store_false", dest="link_existing",
                   help="跳过 wikilink")

    # queue
    p = sub.add_parser("queue", parents=[shared], help="生成 butler 队列条目")

    # find-context
    p = sub.add_parser("find-context", parents=[shared], help="查找引用上下文")

    args = parser.parse_args()

    if args.command == "parse":
        cmd_parse(args)
    elif args.command == "build":
        cmd_build(args)
    elif args.command == "queue":
        cmd_queue(args)
    elif args.command == "find-context":
        cmd_find_context(args)


if __name__ == "__main__":
    main()
