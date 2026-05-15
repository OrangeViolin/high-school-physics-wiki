"""
LNT10: lint_footnote_position.py — 脚注位置与配对检查

检查并修复两类脚注错位问题：
  类型 A：epub/Pandoc 来源 —— <sup>N</sup> 脚注内容段落散落在正文段间，移至章末
  类型 B：原生 Markdown   —— [^N]: 定义散落在正文段间，移至章末；引用/定义不配对时报告

用法：
    python3 wiki/scripts/lint_footnote_position.py docs/wiki/pages/
    python3 wiki/scripts/lint_footnote_position.py docs/wiki/pages/ --check-only
    python3 wiki/scripts/lint_footnote_position.py docs/wiki/pages/Chapter-1.md
    python3 wiki/scripts/lint_footnote_position.py docs/wiki/pages/ --pairing-only
"""

import argparse
import glob
import os
import re
import sys

# --- 类型 A：epub <sup>N</sup> 开头的脚注内容段落 ---
# 匹配段落以 <sup>数字</sup> 开头（即脚注标号后跟注释文本）
EPUB_FN_PARA_RE = re.compile(r'^\s*<sup>\d+</sup>\s*\S')

# 上标用于正文内引用（不是脚注内容段落）：<sup>N</sup> 在行中间
EPUB_FN_REF_RE = re.compile(r'<sup>\d+</sup>')

# --- 类型 B：原生 Markdown 脚注 ---
FOOTNOTE_REF_RE = re.compile(r'\[\^([^\]]+)\](?!:)')   # [^N] 引用
FOOTNOTE_DEF_RE = re.compile(r'^\[\^([^\]]+)\]:', re.MULTILINE)  # [^N]: 定义

FRONTMATTER_SEP = '---'
FENCE_START = re.compile(r'^```|^:::')


def _split_paragraphs(content: str) -> list[str]:
    return content.split('\n\n')


def _is_in_fence_or_frontmatter(content: str, para_idx: int) -> bool:
    """简化判断：检查某段落是否在 frontmatter 或围栏块内。"""
    paras = _split_paragraphs(content)
    in_fm = False
    in_fence = False
    for i, p in enumerate(paras):
        first_line = p.strip().split('\n')[0]
        if i == 0 and first_line == FRONTMATTER_SEP:
            in_fm = True
        if in_fm:
            if i > 0 and first_line == FRONTMATTER_SEP:
                in_fm = False
            if i == para_idx:
                return True
            continue
        if FENCE_START.match(first_line):
            in_fence = not in_fence
        if i == para_idx:
            return in_fence
    return False


# ── 类型 A ────────────────────────────────────────────────

def repair_epub_footnotes(content: str) -> tuple[str, int]:
    """
    将以 <sup>N</sup> 开头的脚注段落从正文中提取到章末。
    返回 (修复后内容, 移动段落数)。
    """
    paras = _split_paragraphs(content)
    normal, footnote = [], []

    for para in paras:
        stripped = para.strip()
        first_line = stripped.split('\n')[0] if stripped else ''
        if EPUB_FN_PARA_RE.match(first_line):
            footnote.append(para.strip())
        else:
            normal.append(para)

    if not footnote:
        return content, 0

    # 章末追加脚注区（避免重复追加分隔线）
    last = normal[-1].strip() if normal else ''
    if not last.startswith('---'):
        normal.append('---\n\n**Notes**')
    normal.extend(footnote)

    return '\n\n'.join(normal), len(footnote)


# ── 类型 B ────────────────────────────────────────────────

def check_footnote_pairing(content: str) -> dict:
    """检查 [^N] 引用与 [^N]: 定义的配对情况。"""
    refs = set(FOOTNOTE_REF_RE.findall(content))
    defs = set(m.group(1) for m in FOOTNOTE_DEF_RE.finditer(content))
    return {
        'dangling_refs': sorted(refs - defs),
        'dangling_defs': sorted(defs - refs),
        'matched': sorted(refs & defs),
    }


def repair_inline_markdown_footnotes(content: str) -> tuple[str, int]:
    """
    将散落在正文中间的 [^N]: 定义移至章末。
    返回 (修复后内容, 移动定义数)。
    """
    lines = content.split('\n')
    inline_defs: list[str] = []
    clean_lines: list[str] = []
    moved = 0
    in_fm = False
    in_fence = False
    i = 0

    while i < len(lines):
        line = lines[i]

        # frontmatter
        if i == 0 and line.strip() == FRONTMATTER_SEP:
            in_fm = True
            clean_lines.append(line)
            i += 1
            continue
        if in_fm:
            clean_lines.append(line)
            if line.strip() == FRONTMATTER_SEP and i > 0:
                in_fm = False
            i += 1
            continue

        # 围栏块
        if FENCE_START.match(line.strip()):
            in_fence = not in_fence
            clean_lines.append(line)
            i += 1
            continue
        if in_fence:
            clean_lines.append(line)
            i += 1
            continue

        # 检测 [^N]: 定义行
        if FOOTNOTE_DEF_RE.match(line):
            block = [line]
            # 收集缩进续行
            while i + 1 < len(lines) and lines[i + 1].startswith('    '):
                i += 1
                block.append(lines[i])
            inline_defs.append('\n'.join(block))
            moved += 1
            i += 1
            continue

        clean_lines.append(line)
        i += 1

    if not inline_defs:
        return content, 0

    result = '\n'.join(clean_lines).rstrip()
    result += '\n\n' + '\n\n'.join(inline_defs) + '\n'
    return result, moved


# ── 主流程 ────────────────────────────────────────────────

def process_file(filepath: str, check_only: bool = False, pairing_only: bool = False) -> dict:
    """处理单个文件，返回处理结果摘要。"""
    with open(filepath, encoding='utf-8') as f:
        content = f.read()

    result = {
        'file': filepath,
        'epub_moved': 0,
        'md_moved': 0,
        'pairing': None,
    }

    if pairing_only:
        result['pairing'] = check_footnote_pairing(content)
        return result

    modified = content

    if not check_only:
        modified, epub_moved = repair_epub_footnotes(modified)
        result['epub_moved'] = epub_moved

        modified, md_moved = repair_inline_markdown_footnotes(modified)
        result['md_moved'] = md_moved

        if modified != content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(modified)
    else:
        # check-only：只统计问题数
        paras = _split_paragraphs(content)
        result['epub_moved'] = sum(
            1 for p in paras if EPUB_FN_PARA_RE.match(p.strip().split('\n')[0])
        )
        result['md_moved'] = len(
            [m for m in FOOTNOTE_DEF_RE.finditer(content)]
        )

    result['pairing'] = check_footnote_pairing(modified if not check_only else content)
    return result


def collect_files(path: str) -> list[str]:
    if os.path.isfile(path):
        return [path]
    return sorted(glob.glob(os.path.join(path, '**', '*.md'), recursive=True))


def main():
    parser = argparse.ArgumentParser(description='LNT10: 脚注位置与配对检查')
    parser.add_argument('path', help='目标文件或目录')
    parser.add_argument('--check-only', action='store_true', help='只检查，不修复')
    parser.add_argument('--pairing-only', action='store_true', help='只检查引用/定义配对')
    args = parser.parse_args()

    files = collect_files(args.path)
    if not files:
        print(f'未找到 .md 文件：{args.path}', file=sys.stderr)
        sys.exit(1)

    total_epub = total_md = 0
    all_dangling_refs: list[str] = []
    all_dangling_defs: list[str] = []

    for filepath in files:
        r = process_file(filepath,
                         check_only=args.check_only,
                         pairing_only=args.pairing_only)

        if r['epub_moved'] or r['md_moved']:
            tag = '[check] ' if args.check_only else '✓ '
            print(f"{tag}{os.path.relpath(filepath)}"
                  f"  epub={r['epub_moved']}  md={r['md_moved']}")

        if r['pairing']:
            p = r['pairing']
            if p['dangling_refs'] or p['dangling_defs']:
                rel = os.path.relpath(filepath)
                if p['dangling_refs']:
                    print(f'  ⚠ 悬挂引用（无定义）：{p["dangling_refs"]}  ({rel})')
                    all_dangling_refs.extend(p['dangling_refs'])
                if p['dangling_defs']:
                    print(f'  ⚠ 悬挂定义（无引用）：{p["dangling_defs"]}  ({rel})')
                    all_dangling_defs.extend(p['dangling_defs'])

        total_epub += r['epub_moved']
        total_md += r['md_moved']

    print(f'\n类型 A（epub 散落脚注）：{total_epub}')
    print(f'类型 B（内嵌 Markdown 定义）：{total_md}')
    if all_dangling_refs or all_dangling_defs:
        print(f'⚠ 需人工确认 — 悬挂引用：{len(all_dangling_refs)} 处，悬挂定义：{len(all_dangling_defs)} 处')
        sys.exit(1)


if __name__ == '__main__':
    main()
