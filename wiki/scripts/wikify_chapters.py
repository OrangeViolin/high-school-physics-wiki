#!/usr/bin/env python3
"""
wikify_chapters.py — 为章节页面自动添加实体 wikilink。

从 pages.json 读取所有非章节词条的 label 和 aliases，对每个
type=chapter 页面正文中首次出现的实体名添加 [[wikilink]]。

规则：
  - 每个实体在每章首次出现时链接，后续出现不重复链接
  - 跳过标题行、代码块、引文行（>）、脚注行
  - 不在已有 [[...]] 内二次处理（幂等）
  - 英文词：检查单词边界（防止 "net" 匹配 "network"）
  - 中文词：检查叠词边界（防止 "黑洞" 匹配 "黑洞洞"）、长度 ≥ 2
  - 最长匹配优先，避免短别名误匹配长实体一部分
  - WIKI_LANG=zh 时跳过纯 ASCII alias（中文 wiki 避免误链英文片段）

用法：
    WIKI_ROOT=$PWD python3 $MEMEX_ROOT/wiki/scripts/wikify_chapters.py
    WIKI_ROOT=$PWD python3 $MEMEX_ROOT/wiki/scripts/wikify_chapters.py --dry-run
    WIKI_ROOT=$PWD python3 $MEMEX_ROOT/wiki/scripts/wikify_chapters.py --chapter ch01-introduction
    WIKI_ROOT=$PWD python3 $MEMEX_ROOT/wiki/scripts/wikify_chapters.py --lang en --dry-run
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from page_utils import get_wiki_root, get_pages, get_registry

WIKI_ROOT = get_wiki_root()
PAGES_DIR = get_pages(WIKI_ROOT)
PAGES_JSON = get_registry(WIKI_ROOT)
REC = Path(__file__).resolve().parent / 'record_revision.py'

# ── 拒绝词表 ──────────────────────────────────────────────────────────────────

def load_deny_set() -> frozenset[str]:
    """读取 local/wikify_deny.txt，返回不应自动链接的 alias 集合。"""
    deny_file = WIKI_ROOT / 'local' / 'wikify_deny.txt'
    if not deny_file.exists():
        return frozenset()
    lines = deny_file.read_text(encoding='utf-8').splitlines()
    return frozenset(line.strip() for line in lines if line.strip() and not line.startswith('#'))


# ── 语言检测 ──────────────────────────────────────────────────────────────────

def detect_lang() -> str:
    config = WIKI_ROOT / 'local' / 'config.md'
    if config.exists():
        for line in config.read_text(encoding='utf-8').splitlines():
            if line.startswith('WIKI_LANG='):
                return line.split('=', 1)[1].strip()
    return 'zh'


# ── 词边界检查 ─────────────────────────────────────────────────────────────────

def _is_english_word_boundary(text: str, start: int, end: int) -> bool:
    """确认 text[start:end] 前后均为非字母字符（单词边界）。"""
    if start > 0:
        c = text[start - 1]
        if c.isascii() and (c.isalpha() or c.isdigit()):
            return False
    if end < len(text):
        c = text[end]
        if c.isascii() and (c.isalpha() or c.isdigit()):
            return False
    return True


_CJK = frozenset(chr(cp) for cp in range(0x4E00, 0x9FFF + 1)) | \
       frozenset(chr(cp) for cp in range(0x3400, 0x4DBF + 1))
_SEP = frozenset('·‧•・')


def _is_cjk_boundary(text: str, start: int, end: int) -> bool:
    """确认 CJK 词前后不被其他 CJK 字符包围。"""
    if start > 0:
        p = text[start - 1]
        if p in _CJK:
            return False
        if p in _SEP and start >= 2 and text[start - 2] in _CJK:
            return False
    if end < len(text):
        n = text[end]
        if n in _CJK:
            return False
        if n in _SEP and end + 1 < len(text) and text[end + 1] in _CJK:
            return False
    return True


# ── 构建别名映射 ───────────────────────────────────────────────────────────────

def build_alias_map(pages: dict, lang: str,
                    deny: frozenset[str] | None = None) -> list[tuple[str, str, str]]:
    """返回 [(alias, page_id, display), ...] 按 alias 长度降序。"""
    deny = deny or frozenset()
    entries: list[tuple[str, str, str]] = []
    for pid, meta in pages.items():
        if meta.get('type') == 'chapter':
            continue
        label = meta.get('label', pid)
        aliases = list(meta.get('aliases', [label]))
        if label not in aliases:
            aliases.insert(0, label)
        seen: set[str] = set()
        for alias in aliases:
            if not isinstance(alias, str) or not alias:
                continue
            if lang == 'zh' and alias.isascii():
                continue          # 中文 wiki：跳过纯 ASCII 别名
            if len(alias) < 2:
                continue          # 过短别名极易误匹配
            if alias in deny:
                continue          # 拒绝词表
            if alias in seen:
                continue
            seen.add(alias)
            entries.append((alias, pid, alias))
    entries.sort(key=lambda e: len(e[0]), reverse=True)
    return entries


# ── 保护区（已有 wikilink、PN 标记等不应被替换的范围）────────────────────────

RE_PROTECT = re.compile(
    r'\[\[[^\]]*\]\]'           # [[...]]
    r'|\[[-\w]+-\d+\]'          # [NNN-PPP] PN 标记
    r'|`[^`]*`'                 # 行内代码
)


def _protected_ranges(text: str) -> list[tuple[int, int]]:
    return [(m.start(), m.end()) for m in RE_PROTECT.finditer(text)]


def _in_protected(start: int, end: int, ranges: list[tuple[int, int]]) -> bool:
    return any(ps <= start < pe or ps < end <= pe for ps, pe in ranges)


# ── 单行链接化 ────────────────────────────────────────────────────────────────

def wikify_line(text: str, alias_map: list[tuple[str, str, str]],
                linked: set[str], lang: str) -> str:
    protected = _protected_ranges(text)
    result: list[str] = []
    pos = 0
    while pos < len(text):
        matched = False
        for alias, pid, display in alias_map:
            if pid in linked:
                continue
            alen = len(alias)
            if text[pos:pos + alen] != alias:
                continue
            if _in_protected(pos, pos + alen, protected):
                pos += 1
                matched = True
                result.append(text[pos - 1])
                break
            # 词边界检查
            if alias[0].isascii() and alias[0].isalpha():
                if not _is_english_word_boundary(text, pos, pos + alen):
                    continue
            elif alias[0] in _CJK:
                # 叠词检查
                if pos + alen < len(text) and text[pos + alen] == alias[-1]:
                    continue
                if not _is_cjk_boundary(text, pos, pos + alen):
                    continue
            # 生成链接
            link = f'[[{pid}|{display}]]' if display != pid else f'[[{pid}]]'
            result.append(link)
            linked.add(pid)
            pos += alen
            protected.append((pos - alen, pos))
            matched = True
            break
        if not matched:
            result.append(text[pos])
            pos += 1
    return ''.join(result)


# ── 处理单个章节文件 ──────────────────────────────────────────────────────────

RE_FM = re.compile(r'^---\n.*?\n---\n', re.DOTALL)
RE_EXISTING = re.compile(r'\[\[([^\]|]+)(?:\|[^\]]*)?\]\]')


def _skip_line(line: str) -> bool:
    s = line.lstrip()
    return (s.startswith('#')
            or s.startswith('>')
            or s.startswith('|')        # 表格行
            or s.startswith('<sup>'))   # 脚注行


def process_chapter(path: Path, alias_map: list, lang: str,
                    dry_run: bool, author: str, round_n: str) -> int:
    text = path.read_text(encoding='utf-8')
    fm = RE_FM.match(text)
    if not fm:
        return 0
    frontmatter = text[:fm.end()]
    body = text[fm.end():]

    # 从现有 [[...]] 预填 linked，保证幂等
    alias_to_pid = {alias: pid for alias, pid, _ in alias_map}
    linked: set[str] = set()
    for m in RE_EXISTING.finditer(body):
        t = m.group(1)
        linked.add(alias_to_pid.get(t, t))

    new_links = 0
    lines_out: list[str] = []
    in_code_block = False

    for line in body.splitlines(keepends=True):
        stripped = line.rstrip('\n')

        # 代码块切换
        if stripped.startswith('```'):
            in_code_block = not in_code_block
            lines_out.append(line)
            continue

        if in_code_block or _skip_line(stripped):
            lines_out.append(line)
            continue

        before = len(linked)
        new_line = wikify_line(stripped, alias_map, linked, lang)
        new_links += len(linked) - before
        lines_out.append(new_line + ('\n' if not line.endswith('\n') else '\n'))

    if new_links == 0:
        return 0

    new_content = frontmatter + ''.join(lines_out)
    if not dry_run:
        path.write_text(new_content, encoding='utf-8')
        slug = path.stem
        prefix = f'R{round_n} ' if round_n else ''
        summary = f'{prefix}wikify: link pilot entities in chapter, +{new_links} links'
        subprocess.run(
            [sys.executable, str(REC), slug, '--summary', summary, '--author', author],
            capture_output=True, cwd=WIKI_ROOT
        )

    return new_links


# ── 主流程 ────────────────────────────────────────────────────────────────────

def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--dry-run', action='store_true', help='只打印，不写文件')
    ap.add_argument('--chapter', default=None, help='只处理指定章节 slug 前缀')
    ap.add_argument('--lang', default=None,
                    help='语言（zh/en），默认读取 local/config.md 中的 WIKI_LANG')
    ap.add_argument('--author', default='butler')
    ap.add_argument('--round', default='', dest='round_n', help='Butler 轮次号')
    args = ap.parse_args()

    lang = args.lang or detect_lang()

    with open(PAGES_JSON, encoding='utf-8') as f:
        pages = json.load(f)['pages']

    deny = load_deny_set()
    if deny:
        print(f'[wikify] 拒绝词表 {len(deny)} 条（local/wikify_deny.txt）')

    alias_map = build_alias_map(pages, lang, deny)
    print(f'[wikify] lang={lang}  别名表 {len(alias_map)} 条'
          f'（{len(set(pid for _, pid, _ in alias_map))} 个实体）')

    # 取全部 chapter 页
    chapter_files = sorted(
        p for p in PAGES_DIR.rglob('*.md')
        if pages.get(p.stem, {}).get('type') == 'chapter'
        and (not args.chapter or p.stem.startswith(args.chapter))
    )
    print(f'[wikify] 目标章节 {len(chapter_files)} 个'
          f'{" (dry-run)" if args.dry_run else ""}')

    total_links = 0
    changed = 0
    for path in chapter_files:
        n = process_chapter(path, alias_map, lang, args.dry_run,
                            args.author, args.round_n)
        if n > 0:
            changed += 1
            total_links += n
            tag = '[dry]' if args.dry_run else '[ok] '
            print(f'  {tag} {path.stem}: +{n}')

    note = '（dry-run，未写入）' if args.dry_run else '已写入'
    print(f'\n共 {changed}/{len(chapter_files)} 章有变更，'
          f'新增 {total_links} 个 wikilink {note}')


if __name__ == '__main__':
    main()
