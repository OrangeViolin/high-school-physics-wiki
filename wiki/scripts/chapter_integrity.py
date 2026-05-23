#!/usr/bin/env python3
"""章节完整性检查 — CHK12

检查项:
  C01: pages.json 含全部预期章节
  C02: 每个章节 entry 的 type 为 "chapter"
  C03: 每个章节 entry 含 chapter + book_seq 字段且数值连续
  C04: 每个章节 entry 的 label 与预期一致
  C05: 非章节页面不含 chapter 字段
  C06: 语料库中所有 H2 均被章节覆盖（无遗漏段落）
  C07: 章节页面文件 frontmatter 与 pages.json 一致

用法:
  python3 wiki/scripts/chapter_integrity.py
  python3 wiki/scripts/chapter_integrity.py --fix    # 自动修复 pages.json

前置：各 wiki 须在 local/chapter_list.py 中定义 EXPECTED_CHAPTERS 和 NON_CHAPTER_PAGES。
示例 local/chapter_list.py:
  EXPECTED_CHAPTERS = [
      (0, 'Preface', '前言'),
      (1, 'ch01-slug', '第一章　标题'),
      ...
  ]
  NON_CHAPTER_PAGES = {'About', '目录'}

返回码: 0 = 全部通过, 1 = 有检查项未通过
"""

import json, os, re, sys
from pathlib import Path

WIKI_ROOT = Path(os.environ.get('WIKI_ROOT', os.getcwd()))
PAGES_DIR = WIKI_ROOT / 'docs/wiki/pages'
PAGES_JSON = WIKI_ROOT / 'docs/wiki/pages.json'
CORPUS = WIKI_ROOT / 'corpus/raw/doc_final.md'


def _load_chapter_list():
    """从 local/chapter_list.py 加载章节列表。"""
    chapter_list_path = WIKI_ROOT / 'local/chapter_list.py'
    if not chapter_list_path.exists():
        print(
            f"[chapter_integrity] 错误：找不到 {chapter_list_path}\n"
            "请在 local/chapter_list.py 中定义 EXPECTED_CHAPTERS 和 NON_CHAPTER_PAGES。",
            file=sys.stderr,
        )
        sys.exit(2)
    ns = {}
    exec(chapter_list_path.read_text(encoding='utf-8'), ns)
    expected = ns.get('EXPECTED_CHAPTERS')
    non_ch = ns.get('NON_CHAPTER_PAGES', set())
    if not expected:
        print("[chapter_integrity] 错误：local/chapter_list.py 未定义 EXPECTED_CHAPTERS", file=sys.stderr)
        sys.exit(2)
    return expected, non_ch


def _parse_frontmatter(text: str) -> dict:
    m = re.search(r'(?m)^---\s*\n(.*?)\n---', text, re.DOTALL)
    if not m:
        return {}
    fm = {}
    for line in m.group(1).splitlines():
        if ':' not in line:
            continue
        key, _, val = line.partition(':')
        fm[key.strip()] = val.strip().strip('"').strip("'")
    return fm


def main():
    fix_mode = '--fix' in sys.argv
    expected_chapters, non_chapter_pages = _load_chapter_list()

    expected_map = {pid: (num, pid, label) for num, pid, label in expected_chapters}
    all_expected_ids = {pid for _, pid, _ in expected_chapters}

    errors = []
    warnings = []

    reg = json.loads(PAGES_JSON.read_text(encoding='utf-8'))
    pages = reg['pages']

    # ── C01 ──────────────────────────────────────────────────────────────────
    registered_ids = set(pages.keys())
    missing = all_expected_ids - registered_ids
    if missing:
        errors.append(f"C01 pages.json 缺失章节: {', '.join(sorted(missing))}")
    else:
        print(f"✓ C01 全部 {len(all_expected_ids)} 个预期章节均已注册")

    # ── C02 ──────────────────────────────────────────────────────────────────
    wrong_type = []
    for pid in sorted(all_expected_ids & registered_ids):
        entry = pages[pid]
        if entry.get('type') != 'chapter':
            wrong_type.append(pid)
            if fix_mode:
                entry['type'] = 'chapter'
    if wrong_type:
        errors.append(f"C02 type 非 chapter: {', '.join(wrong_type)}")
    else:
        print("✓ C02 所有章节 type 均为 chapter")

    # ── C03 ──────────────────────────────────────────────────────────────────
    missing_ch, wrong_ch, missing_seq, wrong_seq = [], [], [], []
    for pid in sorted(all_expected_ids & registered_ids):
        entry = pages[pid]
        expected_num = expected_map[pid][0]
        actual_num = entry.get('chapter')
        if actual_num is None:
            missing_ch.append(pid)
            if fix_mode:
                entry['chapter'] = expected_num
                entry['book_seq'] = expected_num
        elif actual_num != expected_num:
            wrong_ch.append(f"{pid}(expect {expected_num}, got {actual_num})")
            if fix_mode:
                entry['chapter'] = expected_num
        bs = entry.get('book_seq')
        if bs is None:
            missing_seq.append(pid)
            if fix_mode:
                entry['book_seq'] = expected_num
        elif bs != expected_num:
            wrong_seq.append(f"{pid}(expect {expected_num}, got {bs})")
            if fix_mode:
                entry['book_seq'] = expected_num
    for label, lst in [("C03 缺 chapter 字段", missing_ch), ("C03 chapter 数值错误", wrong_ch),
                        ("C03 缺 book_seq 字段", missing_seq), ("C03 book_seq 数值错误", wrong_seq)]:
        if lst:
            errors.append(f"{label}: {', '.join(lst)}")
    if not any([missing_ch, wrong_ch, missing_seq, wrong_seq]):
        print(f"✓ C03 所有章节均有 chapter + book_seq 字段且数值连续 (0–{len(all_expected_ids)-1})")

    # ── C04 ──────────────────────────────────────────────────────────────────
    wrong_label = []
    for pid in sorted(all_expected_ids & registered_ids):
        expected_label = expected_map[pid][2]
        actual_label = pages[pid].get('label', '')
        if actual_label != expected_label:
            wrong_label.append(f"{pid}: {actual_label!r} ≠ {expected_label!r}")
            if fix_mode:
                pages[pid]['label'] = expected_label
    if wrong_label:
        errors.append(f"C04 label 不匹配:\n  " + "\n  ".join(wrong_label))
    else:
        print("✓ C04 所有章节 label 与预期一致")

    # ── C05 ──────────────────────────────────────────────────────────────────
    wrong_non_ch = []
    for pid in sorted(non_chapter_pages & registered_ids):
        if 'chapter' in pages[pid]:
            wrong_non_ch.append(pid)
            if fix_mode:
                del pages[pid]['chapter']
    if wrong_non_ch:
        errors.append(f"C05 非章节页面含 chapter 字段: {', '.join(wrong_non_ch)}")
    else:
        print("✓ C05 非章节页面不含 chapter 字段")

    # ── C06 ──────────────────────────────────────────────────────────────────
    if CORPUS.exists():
        text = CORPUS.read_text(encoding='utf-8')
        h2s = re.findall(r'^##\s+(.+)', text, re.MULTILINE)
        label_set = {label for _, _, label in expected_chapters}
        unmapped = [h for h in h2s if h not in label_set]
        if unmapped:
            warnings.append(f"C06 语料库中 {len(unmapped)} 个 H2 未被章节覆盖:\n  " +
                            "\n  ".join(unmapped[:10]) +
                            (f"\n  ... 及另外 {len(unmapped)-10} 个" if len(unmapped) > 10 else ""))
        else:
            print("✓ C06 语料库所有 H2 均被章节覆盖")
    else:
        warnings.append("C06 跳过: 语料库 corpus/raw/doc_final.md 不存在")

    # ── C07 ──────────────────────────────────────────────────────────────────
    fm_mismatch = []
    for pid in sorted(all_expected_ids):
        entry = pages.get(pid)
        if entry and 'path' in entry:
            page_file = PAGES_DIR / entry['path']
        else:
            page_file = PAGES_DIR / pid[:2].lower() / f'{pid}.md'
        if not page_file.exists():
            fm_mismatch.append(f"{pid}: 页面文件不存在")
            continue
        raw = page_file.read_text(encoding='utf-8')
        if not raw.startswith('---'):
            fm_mismatch.append(f"{pid}: 文件开头有多余字符 (前 {raw[:20]!r})")
        fm = _parse_frontmatter(raw)
        if fm.get('type') != 'chapter':
            fm_mismatch.append(f"{pid}: frontmatter type={fm.get('type')!r}")
        if fm.get('id') != pid:
            fm_mismatch.append(f"{pid}: frontmatter id={fm.get('id')!r}")
        if fm.get('label') != expected_map[pid][2]:
            fm_mismatch.append(f"{pid}: frontmatter label={fm.get('label')!r}")
    if fm_mismatch:
        errors.append(f"C07 页面 frontmatter 异常:\n  " + "\n  ".join(fm_mismatch))
    else:
        print("✓ C07 所有章节页面 frontmatter 与 pages.json 一致")

    # ── Fix write ─────────────────────────────────────────────────────────────
    if fix_mode and errors:
        PAGES_JSON.write_text(
            json.dumps(reg, ensure_ascii=False, indent=2) + '\n',
            encoding='utf-8',
        )
        print("\n🔧 pages.json 已自动修复")

    # ── Summary ───────────────────────────────────────────────────────────────
    print()
    if errors:
        for e in errors:
            print(f"✗ {e}")
        print(f"\n结果: {len(errors)} 个错误")
    else:
        print("结果: 全部通过 ✓")
    for w in warnings:
        print(f"  ⚠ {w}")

    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
