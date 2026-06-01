#!/usr/bin/env python3
"""
pn_format_lint.py — PN 引注格式全库巡检

检测所有违反 CONSTITUTION.md 第三节 PN 引注系统规则的模式。

用法:
  python3 wiki/scripts/butler/pn_format_lint.py              # 扫描所有页面，报告问题
  python3 wiki/scripts/butler/pn_format_lint.py --fix        # 扫描 + 自动修复
  python3 wiki/scripts/butler/pn_format_lint.py 词条名       # 只检查特定页面
  python3 wiki/scripts/butler/pn_format_lint.py --fix 词条名 # 只修复特定页面
  python3 wiki/scripts/butler/pn_format_lint.py --stats      # 只输出统计摘要

检测模式:
  A: 逗号分隔多 PN 在同一括号内  （001-038，003-001） → 自动修复
  B: PN 在 blockquote 外独立成行  → 需手工修复
  C: 多行 blockquote 末行 PN 未另起一行  > ...（NNN-PPP）→ 需手工修复
  D: "至"在括号内  → 自动修复
  E: 半角括号  → 自动修复
  F: 位数错误  → 自动修复
  G: 斜杠/顿号合并多 PN  （001-038/002-001） → 需手工修复
  H: 表格中裸 PN  → 自动修复
  I: PN 在 frontmatter description 中 → 需手工修复
  J: 裸 PN 独立成行（无括号）→ 需手工修复
  K: 非章节页中的方括号 PN [NNN-PPP]  → 自动修复（→ 半角 (NNN-PPP)）
  L: 相邻含 PN 的 blockquote 之间缺少空行  → 需手工修复
"""

import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from page_utils import get_wiki_root, get_pages, find_page_file
from pn_patterns import (
    RE_COMMA_IN_PAREN, RE_SPACE_AFTER_PAREN, RE_PAREN_SPACE,
    RE_RANGE_IN_PAREN, RE_HALFWIDTH_PAREN,
    RE_SHORT_CHAPTER, RE_SHORT_PARAGRAPH, RE_LONG_PARAGRAPH,
    RE_TABLE_BARE_PN, RE_FM_DESCRIPTION_PN,
    RE_BARE_PN_LINE, RE_SQUARE_BRACKET_PN,
    RE_PN_FULL, RE_BQ_PN_LINE, RE_STANDALONE_PN,
    RE_SLASH_IN_PAREN,
)


WIKI_ROOT = get_wiki_root()
PROJECT_ROOT = WIKI_ROOT

PATTERN_LABELS = {
    'A': '逗号分隔', 'B': 'BQ外PN', 'C': 'BQ末行PN',
    'D': '范围括号', 'E': '半角括号', 'F': '位数错误',
    'G': '斜杠合并', 'H': '表格裸PN', 'I': 'FM中PN',
    'J': '裸PN行', 'K': '方括号PN', 'L': 'BQ空行缺失',
}


# ── 路径 ──
def get_pages_dir(project_root: Path = PROJECT_ROOT) -> Path:
    return get_pages(project_root)


def check_page(md_file: Path, is_cjk: bool = True) -> list[tuple[str, int, str, str]]:
    """返回 [(pattern_id, lineno, matched_text, description)]"""
    text = md_file.read_text(encoding="utf-8")
    issues = []

    # ── 分离 frontmatter 和正文 ──
    fm_match = re.match(r'^---\s*\n(.*?)\n---\s*\n', text, re.DOTALL)
    fm_text = fm_match.group(1) if fm_match else ''
    body_text = text[fm_match.end():] if fm_match else text
    fm_line_offset = fm_text.count('\n') + (2 if fm_match else 0)

    # I: PN 在 frontmatter description 中
    for m in RE_FM_DESCRIPTION_PN.finditer(fm_text):
        line_no = 1 + fm_text[:m.start()].count('\n')
        issues.append(('I', line_no, m.group(), 'description 中包含 PN，应移至正文'))

    # 解析页面类型（用于 Pattern K）
    type_match = re.search(r'^type:\s*(.+)$', fm_text, re.MULTILINE)
    page_type = type_match.group(1).strip() if type_match else ''
    is_chapter = page_type == 'chapter'

    # ── 正文逐行检查 ──
    lines = body_text.split('\n')
    bq_line_count = 0  # 当前 blockquote 的行计数

    for i, line in enumerate(lines):
        lineno = i + 1 + fm_line_offset
        stripped = line.rstrip('\r')
        is_bq = stripped.startswith('>')
        bq_content = stripped[1:].strip() if is_bq else ''

        # 追踪 blockquote 内的行数
        if is_bq:
            bq_line_count += 1
        else:
            bq_line_count = 0

        # ── A: 逗号分隔多 PN 在同一括号内 ──
        m = RE_COMMA_IN_PAREN.search(stripped)
        if m:
            issues.append(('A', lineno, m.group(), '逗号分隔多 PN 在同一括号内，应拆分为独立括号（001-NNN）（002-NNN）'))

        # ── G: 斜杠/顿号合并多 PN ──
        m = RE_SLASH_IN_PAREN.search(stripped)
        if m:
            issues.append(('G', lineno, m.group(), '斜杠/顿号合并 PN，应拆分为 （001-NNN）（002-NNN）'))

        # ── D: "至"在括号内 ──
        m = RE_RANGE_IN_PAREN.search(stripped)
        if m:
            issues.append(('D', lineno, m.group(), '"至"在括号内，应改为（001-NNN）至（002-NNN）'))

        # ── E: 半角括号（仅 WIKI_LANG=zh 时报告）──
        if is_cjk:
            m = RE_HALFWIDTH_PAREN.search(stripped)
            if m:
                issues.append(('E', lineno, m.group(), '半角括号，应改为全角（NNN-PPP）'))

        # ── F: 位数错误 ──
        for pattern_id, regex, desc in [
            ('F1', RE_SHORT_CHAPTER, '章节号不足三位'),
            ('F2', RE_SHORT_PARAGRAPH, '段落号不足三位'),
            ('F3', RE_LONG_PARAGRAPH, '段落号超过三位'),
        ]:
            m = regex.search(stripped)
            if m:
                val = m.group()
                # 排除合法非数字章节号（P01-xxx 等）
                if pattern_id == 'F1' and re.match(r'（P\d{2}-\d{3}）', val):
                    continue
                issues.append((pattern_id, lineno, val, desc))

        # ── H: 表格中裸 PN ──
        m = RE_TABLE_BARE_PN.search(stripped)
        if m:
            h_msg = '表格中 PN 缺少括号，应为 | (NNN-PPP) |' if not is_cjk else '表格中 PN 缺少全角括号，应为 | （NNN-PPP） |'
            issues.append(('H', lineno, m.group(), h_msg))

        # ── J: 裸 PN 独立成行 ──
        m = RE_BARE_PN_LINE.search(stripped)
        if m:
            j_msg = '裸 PN 独立成行，缺少括号' if not is_cjk else '裸 PN 独立成行，缺少全角括号'
            issues.append(('J', lineno, m.group(), j_msg))

        # ── K: 非章节页中的方括号 PN ──
        if not is_chapter:
            for m in RE_SQUARE_BRACKET_PN.finditer(stripped):
                issues.append(('K', lineno, m.group(), '非章节页使用方括号 PN，应改为圆括号 (NNN-PPP)'))

        # ── B: PN 在 blockquote 外独立成行 ──
        if not is_bq and RE_STANDALONE_PN.match(stripped):
            # 排除：前面是空行或文件开头（非紧跟 blockquote 的独立 PN）
            prev_blank = i == 0 or lines[i - 1].strip() == '' if i > 0 else True
            if not prev_blank:
                # 检查上一行是否为 blockquote
                prev_is_bq = i > 0 and lines[i - 1].strip().startswith('>')
                if prev_is_bq:
                    issues.append(('B', lineno, stripped, 'PN 在 blockquote 外独立成行，应移入 blockquote 内部'))

        # ── C: 多行 blockquote 末行 PN 未另起一行 ──
        # 只检查 blockquote 的最后一行（下一行非 > 或空/行末）
        if is_bq and bq_line_count > 1:
            next_not_bq = i + 1 >= len(lines) or not lines[i + 1].strip().startswith('>')
            # 跳过纯 PN 行（已经是独立行）
            is_pure_pn = RE_BQ_PN_LINE.match(line)
            # 检查行末是否有 PN
            pn_match = RE_PN_FULL.search(bq_content)
            if next_not_bq and not is_pure_pn and pn_match:
                # 检查是否前一行已经是纯 PN 行（说明当前行是独立的空 > 行）
                prev_is_pure_pn = i > 0 and RE_BQ_PN_LINE.match(lines[i - 1])
                if not prev_is_pure_pn:
                    issues.append(('C', lineno, pn_match.group(), '多行 blockquote 末行 PN 应另起一行 > （NNN-PPP）'))

    # ── L: 相邻含 PN 的 blockquote 之间缺少空行 ──
    for i in range(len(lines) - 1):
        stripped_l = lines[i].rstrip('\r')
        if stripped_l.startswith('>') and RE_PN_FULL.search(stripped_l):
            j = 1
            while i + j < len(lines) and lines[i + j].strip() == '':
                j += 1
            if i + j < len(lines) and lines[i + j].startswith('>') and j == 1:
                lineno_l = i + 1 + fm_line_offset
                piece = stripped_l[:60] + '…' if len(stripped_l) > 60 else stripped_l
                issues.append(('L', lineno_l, piece, '相邻含 PN 的 blockquote 之间缺少空行'))

    # ── 额外 B 检测：blockquote 末尾空行后跟 PN ──
    for i, line in enumerate(lines):
        stripped = line.rstrip('\r')
        if i < len(lines) - 1:
            next_stripped = lines[i + 1].rstrip('\r')
            if stripped.startswith('>') and next_stripped and not next_stripped.startswith('>'):
                if RE_STANDALONE_PN.match(next_stripped):
                    # 检查中间是否有空行（算合法）
                    if i + 2 < len(lines) and lines[i + 2].strip() == '':
                        continue
                    lineno_b = i + 2 + fm_line_offset + 1
                    existing = any(e[0] == 'B' and e[1] == lineno_b for e in issues)
                    if not existing:
                        issues.append(('B', lineno_b, next_stripped, 'PN 紧跟在 blockquote 后，应移入 blockquote 内部'))

    return issues


# ── 自动修复 ──

def fix_issue(pattern_id: str, text: str, is_cjk: bool = True) -> str:
    if pattern_id == 'A':
        # （001-038，003-001） → （001-038）（003-001）
        text = RE_COMMA_IN_PAREN.sub(r'（\1）（\2）', text)
    elif pattern_id == 'D':
        text = RE_RANGE_IN_PAREN.sub(lambda m: m.group().replace('至', '）至（', 1), text)
    elif pattern_id == 'E':
        if not is_cjk:
            return text  # en: 半角是正确格式，跳过
        text = RE_HALFWIDTH_PAREN.sub(lambda m: '（' + m.group()[1:-1] + '）', text)
    elif pattern_id == 'F1':
        def fix_f1(m):
            inner = m.group()[1:-1]
            ch, para = inner.split('-')
            return f'（{ch.zfill(3)}-{para}）'
        text = RE_SHORT_CHAPTER.sub(fix_f1, text)
    elif pattern_id == 'F2':
        def fix_f2(m):
            inner = m.group()[1:-1]
            ch, para = inner.split('-')
            return f'（{ch}-{para.zfill(3)}）'
        text = RE_SHORT_PARAGRAPH.sub(fix_f2, text)
    elif pattern_id == 'H':
        paren_left, paren_right = ('（', '）') if is_cjk else ('(', ')')
        text = RE_TABLE_BARE_PN.sub(lambda m: m.group()[:1] + paren_left + m.group().strip(' |') + paren_right + m.group()[-1:], text)
    elif pattern_id == 'K':
        # [NNN-PPP] → (NNN-PPP)（半角；zh wiki 的全角转换由 Pattern E 接力处理）
        text = RE_SQUARE_BRACKET_PN.sub(r'(\1)', text)
    return text


def fix_page(md_file: Path, issues: list, is_cjk: bool = True) -> tuple[int, list[str]]:
    """对自动可修的模式做全文替换"""
    text = md_file.read_text(encoding="utf-8")
    original = text
    fixes = []

    auto_fixable = {'A', 'D', 'E', 'F1', 'F2', 'H', 'K'}
    seen_patterns: set[str] = set()
    for pattern_id, lineno, matched, desc in issues:
        if pattern_id not in auto_fixable or pattern_id in seen_patterns:
            continue
        seen_patterns.add(pattern_id)

        new_text = fix_issue(pattern_id, text, is_cjk)
        if new_text != text:
            fixes.append(f'{pattern_id}: 全文替换 → {new_text[:40]}...')
            text = new_text

    # 全局清理：括号内多余空格
    clean_text = RE_SPACE_AFTER_PAREN.sub(r'（\1）', text)
    if clean_text != text:
        fixes.append('cleanup: 括号内空格')
        text = clean_text

    if fixes:
        md_file.write_text(text, encoding='utf-8')
    return (len(fixes), fixes)


# ── 扫描 ──

def scan_all(pages_dir: Path, is_cjk: bool = True) -> dict[str, list]:
    results = {}
    for md_file in sorted(pages_dir.rglob("*.md")):
        issues = check_page(md_file, is_cjk)
        if issues:
            results[md_file.stem] = issues
    return results


# ── 报告 ──

def print_report(results: dict[str, list], fix_mode: bool = False):
    total_issues = sum(len(v) for v in results.values())
    pattern_counts: dict[str, int] = {}

    print(f"\nPN 格式巡检报告")
    print(f"{'='*60}")
    print(f"问题页面数: {len(results)}")
    print(f"发现问题数: {total_issues}")
    print()

    for slug in sorted(results.keys()):
        print(f"\n  {slug}.md ({len(results[slug])} 处):")
        for pattern_id, lineno, matched, desc in results[slug]:
            pattern_counts[pattern_id] = pattern_counts.get(pattern_id, 0) + 1
            tag = PATTERN_LABELS.get(pattern_id, pattern_id)
            print(f"    L{lineno:4d} [{tag:6s}] {matched[:50]:50s} {desc}")

    print(f"\n{'='*60}")
    print("按模式统计:")
    for pid in sorted(pattern_counts.keys()):
        tag = PATTERN_LABELS.get(pid, pid)
        auto = ' ✅' if pid in {'A', 'D', 'E', 'F1', 'F2', 'H', 'K'} else ''
        print(f"  {pid} [{tag}]: {pattern_counts[pid]} 处{auto}")

    if fix_mode:
        print(f"\n自动修复完成。")


# ── WIKI_LANG 检测 ──

def _detect_lang(wiki_root: Path) -> str:
    """从 local/config.md 读取 WIKI_LANG，默认 'zh'"""
    config = wiki_root / 'local' / 'config.md'
    if config.exists():
        for line in config.read_text(encoding='utf-8').splitlines():
            if line.startswith('WIKI_LANG='):
                return line.split('=', 1)[1].strip()
    return 'zh'


def main():
    args = sys.argv[1:]
    do_fix = "--fix" in args
    do_stats = "--stats" in args
    specific = None
    project_root = PROJECT_ROOT

    for a in args:
        if a and not a.startswith("--"):
            if a.startswith("--project="):
                project_root = Path(a.split("=", 1)[1])
            else:
                specific = a.replace(".md", "")

    lang = _detect_lang(project_root)
    is_cjk = lang == 'zh'
    pages_dir = get_pages_dir(project_root)
    if not pages_dir.is_dir():
        print(f"[error] pages 目录未找到: {pages_dir}")
        sys.exit(1)

    if specific:
        path = find_page_file(specific, pages_dir)
        if path is None:
            print(f"❌ {specific}.md not found in {pages_dir}（已扫描分桶子目录）")
            sys.exit(1)
        issues = check_page(path, is_cjk)
        if issues:
            print(f"{specific}.md — {len(issues)} 个问题：")
            for pattern_id, lineno, matched, desc in issues:
                print(f"  L{lineno:4d} [{pattern_id}] {matched} — {desc}")
            if do_fix:
                n, fixes = fix_page(path, issues, is_cjk)
                if n:
                    print(f"\n已修复 {n} 处:")
                    for f in fixes:
                        print(f"  {f}")
                else:
                    print("无自动修复项")
        else:
            print(f"✓ {specific}.md 无问题")
        return

    if do_stats:
        results = scan_all(pages_dir, is_cjk)
        print_report(results)
        return

    print("正在扫描 PN 格式问题...")
    results = scan_all(pages_dir, is_cjk)

    if not results:
        print("✓ 所有页面无 PN 格式问题")
        return

    print_report(results)

    if do_fix:
        print(f"\n--- 开始自动修复 ---")
        total_fixed = 0
        for slug, issues in results.items():
            path = find_page_file(slug, pages_dir)
            if path is None:
                print(f"  ⚠ {slug}: 文件丢失，跳过")
                continue
            n, fixes = fix_page(path, issues, is_cjk)
            if n:
                total_fixed += n
                print(f"  ✓ {slug}: 修复 {n} 处")
        print(f"\n共计修复 {total_fixed} 处")

        # 再扫描确认
        remaining = scan_all(pages_dir, is_cjk)
        if remaining:
            rem_total = sum(len(v) for v in remaining.values())
            print(f"\n⚠ 仍有 {rem_total} 处残留（需手工处理）：")
            for slug, issues in remaining.items():
                for pattern_id, lineno, matched, desc in issues:
                    tag = PATTERN_LABELS.get(pattern_id, pattern_id)
                    print(f"  {slug}.md:L{lineno} [{tag}] {matched}")
        else:
            print("\n✓ 全部修复完成，零残留")
    else:
        print(f"\n使用 --fix 自动修复可修模式（A/D/E/F/H）")


if __name__ == "__main__":
    main()
