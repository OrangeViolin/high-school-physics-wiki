#!/usr/bin/env python3
"""lint_block_format.py — ::: 块格式检查与修复（LNT15 脚本实现）

用法:
  python3 wiki/scripts/lint_block_format.py --dir docs/wiki/pages/
  python3 wiki/scripts/lint_block_format.py --dir docs/wiki/pages/ --fix
  python3 wiki/scripts/lint_block_format.py docs/wiki/pages/ch/ch01.md
"""
import re
import sys
from pathlib import Path

# C1: 开启行前缺空行（前一行非空且非 :::）
RE_BEFORE_BLANK = re.compile(r'(?<!\n)\n(::: [a-z])')
# C2: 闭合行后缺空行
RE_AFTER_BLANK = re.compile(r'(::: *\n)(?!\n)')
# C3: ::: 后缺空格
RE_NO_SPACE = re.compile(r'^:::[a-zA-Z]', re.M)
# C4: ::: 后多余空格（两个以上）
RE_EXTRA_SPACE = re.compile(r'^:::  +', re.M)
# C5: TYPE 后多余空格
RE_TYPE_SPACE = re.compile(r'(::: \w+) +')
# C6: 行末尾随空格
RE_TRAILING = re.compile(r'[ \t]+$', re.M)

CHECKS = [
    ("C1", "开启行前缺空行", RE_BEFORE_BLANK),
    ("C2", "闭合行后缺空行", RE_AFTER_BLANK),
    ("C3", "::: 后缺空格",   RE_NO_SPACE),
    ("C4", "::: 后多余空格", RE_EXTRA_SPACE),
    ("C5", "TYPE 后多余空格", RE_TYPE_SPACE),
    ("C6", "行末尾随空格",   RE_TRAILING),
]


def scan(text: str) -> list[tuple[str, str]]:
    issues = []
    for code, desc, regex in CHECKS:
        for m in regex.finditer(text):
            lineno = text[:m.start()].count('\n') + 1
            ctx = text[max(0, m.start() - 15):m.end() + 15].replace('\n', ' ')
            issues.append((code, f"{desc} (L{lineno}: ...{ctx}...)"))
    return issues


def fix(text: str) -> str:
    t = text
    t = re.sub(r'(?<!\n)\n(::: [a-z])', r'\n\n\1', t)    # C1
    t = re.sub(r'(::: *\n)(?!\n)', r'\1\n', t)            # C2
    t = re.sub(r'^:::(?=[a-zA-Z])', '::: ', t, flags=re.M)  # C3
    t = re.sub(r'^:::  +', '::: ', t, flags=re.M)          # C4
    t = re.sub(r'(::: \w+) +', r'\1 ', t)                  # C5
    t = re.sub(r'[ \t]+$', '', t, flags=re.M)              # C6
    return t


def main():
    args = sys.argv[1:]
    do_fix = '--fix' in args
    targets: list[Path] = []

    for a in args:
        if a.startswith('--dir='):
            d = Path(a.split('=', 1)[1])
            targets.extend(sorted(d.rglob('*.md')))
        elif a.startswith('--'):
            continue
        else:
            targets.append(Path(a))

    if not targets:
        print("用法: lint_block_format.py --dir=docs/wiki/pages/ [--fix]")
        sys.exit(1)

    total = 0
    for p in targets:
        if not p.exists():
            continue
        original = p.read_text(encoding='utf-8')
        if do_fix:
            fixed = fix(original)
            if fixed != original:
                p.write_text(fixed, encoding='utf-8')
                issues = scan(fixed)
                n_fixed = len(scan(original)) - len(issues)
                print(f"✓ {p.name}: 修复 {n_fixed} 处, 残留 {len(issues)} 处")
                total += len(issues)
            else:
                issues = scan(original)
                for c, d in issues:
                    print(f"  {p.name}: {d}")
                total += len(issues)
        else:
            issues = scan(original)
            for c, d in issues:
                print(f"  {p.name}: {d}")
            total += len(issues)

    if total == 0:
        print("✓ 所有文件格式合规")
    else:
        msg = f"总计 {total} 处问题"
        msg += ", 已修复" if do_fix else ", 使用 --fix 修复"
        print(msg)


if __name__ == '__main__':
    main()
