#!/usr/bin/env python3
"""
normalize_pandoc_spans — 将 Pandoc epub→Markdown 生成的扩展 span 语法转为 CommonMark。

来源: RFC-aima-0003

转换表:
  [text]{.italic}         → *text*
  [text]{.bold}           → **text**
  [text]{.underline}      → <u>text</u>
  [text]{.under}          → <u>text</u>
  [[n](url)]{.superscript}→ <sup>n</sup>  （剥离 epub 死链）
  [text]{.superscript}    → <sup>text</sup>
  [text]{.subscript}      → <sub>text</sub>
  [text]{.program}        → `text`
  [text]{.small}          → <small>text</small>
  [text]{.}               → text            （空 class，剥除包装）
  [text](url){.inherit}   → [text](url)     （剥除链接属性）
  [text](url){#id}        → [text](url)     （剥除链接属性）
  [text]{.fig-num}        → 保留原样，由 normalize_fig_blocks.py 处理

使用平衡括号扫描处理嵌套 span。

用法:
    python3 wiki/scripts/normalize_pandoc_spans.py docs/wiki/pages/
    python3 wiki/scripts/normalize_pandoc_spans.py docs/wiki/pages/Chapter-1.md
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from page_utils import get_pages

FRONTMATTER_RE = re.compile(r'\A---\s*\n.*?\n---\s*\n', re.DOTALL)


def find_matching_bracket(text: str, start: int, open_ch: str, close_ch: str) -> int:
    """从 start 位置（open_ch 处）向后扫描，返回匹配的 close_ch 位置，找不到返回 -1。"""
    depth = 0
    i = start
    while i < len(text):
        if text[i] == open_ch:
            depth += 1
        elif text[i] == close_ch:
            depth -= 1
            if depth == 0:
                return i
        elif text[i] == '\\':
            i += 1  # 跳过转义字符
        i += 1
    return -1


CLASS_MAP = {
    'italic': lambda t: f'*{t}*',
    'bold': lambda t: f'**{t}**',
    'underline': lambda t: f'<u>{t}</u>',
    'under': lambda t: f'<u>{t}</u>',
    'superscript': lambda t: f'<sup>{t}</sup>',
    'subscript': lambda t: f'<sub>{t}</sub>',
    'program': lambda t: f'`{t}`',
    'small': lambda t: f'<small>{t}</small>',
    '': lambda t: t,  # 空 class
}

# 匹配 {.class} 或 {#id} 或 {.class .class2}
ATTR_RE = re.compile(r'\{([^}]*)\}')


def get_class(attr: str) -> str | None:
    """从 {.xxx} 提取 class 名；{#id} 返回 '#id'；无法识别返回 None。"""
    attr = attr.strip()
    if attr.startswith('.'):
        return attr[1:].split()[0]  # 取第一个 class
    if attr.startswith('#'):
        return '#id'
    if attr == '':
        return ''
    return None


def normalize_spans(text: str) -> str:
    """对正文（非 frontmatter、非代码块）递归替换 Pandoc span。"""
    result = []
    i = 0
    while i < len(text):
        # 检测代码块（行级 ``` 由外层处理，这里处理行内 ` ）
        if text[i] == '`':
            # 行内代码，原样保留
            j = text.find('`', i + 1)
            if j == -1:
                result.append(text[i:])
                break
            result.append(text[i:j + 1])
            i = j + 1
            continue

        if text[i] != '[':
            result.append(text[i])
            i += 1
            continue

        # 找到 [，尝试平衡扫描
        bracket_end = find_matching_bracket(text, i, '[', ']')
        if bracket_end == -1:
            result.append(text[i])
            i += 1
            continue

        inner = text[i + 1:bracket_end]
        after = text[bracket_end + 1:]

        # 检测 {.class} 或 {#id} 紧跟在 ] 后
        attr_match = ATTR_RE.match(after)
        if attr_match:
            attr_str = attr_match.group(1)
            cls = get_class(attr_str)
            rest_after = after[attr_match.end():]

            # 保留 {.fig-num}（由 normalize_fig_blocks 处理）
            if cls == 'fig-num':
                result.append(text[i:bracket_end + 1])
                result.append(attr_match.group(0))
                i = bracket_end + 1 + attr_match.end()
                continue

            # [text]{.inherit} 或带 {#id} 的链接 → 剥除属性
            if cls in ('#id', 'inherit'):
                result.append(normalize_spans(inner))
                i = bracket_end + 1 + attr_match.end()
                continue

            if cls is not None and cls in CLASS_MAP:
                # 检查是否是 [[n](url)]{.superscript}（剥离 epub 死链）
                if cls == 'superscript':
                    link_m = re.match(r'^\[([^\]]+)\]\([^)]+\)$', inner)
                    if link_m:
                        result.append(f'<sup>{link_m.group(1)}</sup>')
                        i = bracket_end + 1 + attr_match.end()
                        continue

                converted_inner = normalize_spans(inner)
                result.append(CLASS_MAP[cls](converted_inner))
                i = bracket_end + 1 + attr_match.end()
                continue

        # 检测 [text](url){.inherit} 或 [text](url){#id}
        url_match = re.match(r'\(([^)]*)\)', after)
        if url_match:
            url = url_match.group(1)
            after2 = after[url_match.end():]
            attr_match2 = ATTR_RE.match(after2)
            if attr_match2:
                attr_str2 = attr_match2.group(1)
                cls2 = get_class(attr_str2)
                if cls2 in ('#id', 'inherit'):
                    result.append(f'[{normalize_spans(inner)}]({url})')
                    i = bracket_end + 1 + url_match.end() + attr_match2.end()
                    continue

        # 不匹配任何规则，原样保留 [
        result.append('[')
        i += 1

    return ''.join(result)


def fix_file(path: Path) -> int:
    """处理单个文件，返回发生变化的行数（近似）。"""
    text = path.read_text(encoding='utf-8')

    # 分离 frontmatter
    fm_match = FRONTMATTER_RE.match(text)
    if fm_match:
        frontmatter = fm_match.group(0)
        body = text[fm_match.end():]
    else:
        frontmatter = ''
        body = text

    # 按代码块分段处理
    segments: list[str] = []
    in_code = False
    current: list[str] = []
    for line in body.splitlines(keepends=True):
        if line.startswith('```'):
            if current:
                if in_code:
                    segments.append(''.join(current))
                else:
                    segments.append(normalize_spans(''.join(current)))
                current = []
            in_code = not in_code
            current.append(line)
        else:
            current.append(line)
    if current:
        if in_code:
            segments.append(''.join(current))
        else:
            segments.append(normalize_spans(''.join(current)))

    new_body = ''.join(segments)
    new_text = frontmatter + new_body

    if new_text != text:
        path.write_text(new_text, encoding='utf-8')
        # 近似统计变化行数
        old_lines = text.splitlines()
        new_lines = new_text.splitlines()
        return sum(1 for a, b in zip(old_lines, new_lines) if a != b)
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target', nargs='?',
                        help='目标目录/文件（默认: $WIKI_ROOT/docs/wiki/pages/）')
    args = parser.parse_args()

    target = Path(args.target) if args.target else get_pages()
    files = sorted(target.rglob('*.md')) if target.is_dir() else [target]

    total_files = 0
    for f in files:
        n = fix_file(f)
        if n:
            print(f'[fix] {f.name}: ~{n} 行')
            total_files += 1

    print(f'[ok] normalize_pandoc_spans 完成，共修改 {total_files} 个文件')


if __name__ == '__main__':
    main()
