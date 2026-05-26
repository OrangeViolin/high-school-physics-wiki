#!/usr/bin/env python3
"""add_page.py — 新建 wiki 页面并自动记录修订历史。

用法:
    python3 wiki/scripts/add_page.py <slug> <content_file> \
        [--summary "新增词条: ..."] [--author butler]

    # 从 stdin 读取内容:
    echo "---\nid: foo\n---\n# foo" | python3 wiki/scripts/add_page.py foo - \
        --summary "新增词条: foo"

规则:
    - 若页面已存在则退出（用 edit_page.py）
    - 写入 docs/wiki/pages/<slug>.md
    - 自动调用 record_revision.py 记录初版修订
"""
from __future__ import annotations
import argparse, os, re, subprocess, sys
from pathlib import Path
from page_utils import get_wiki_root, get_pages, get_public, find_page_file
from page_bucket import page_bucket


def _detect_lang(wiki_root: Path) -> str:
    config = wiki_root / 'local' / 'config.md'
    if config.exists():
        for line in config.read_text(encoding='utf-8').splitlines():
            if line.startswith('WIKI_LANG='):
                return line.split('=', 1)[1].strip()
    return 'zh'

_MEMEX = Path(__file__).resolve().parents[2]
WIKI_ROOT = get_wiki_root()
PAGES  = get_pages(WIKI_ROOT)
REC    = _MEMEX / "wiki/scripts/record_revision.py"
REG    = _MEMEX / "wiki/scripts/build_registry.py"


def _rebuild_registry() -> None:
    r = subprocess.run(
        [sys.executable, str(REG), str(PAGES),
         "--out", str(get_public(WIKI_ROOT) / "pages.json"),
         "--out-lite", str(get_public(WIKI_ROOT) / "pages.lite.json")],
        capture_output=True, text=True, cwd=WIKI_ROOT
    )
    if r.returncode == 0:
        print("✓ pages.json + pages.lite.json 已更新")
    else:
        print(f"⚠ pages.json 更新失败: {r.stderr.strip()}", file=sys.stderr)


def _pn_validate(content: str, wiki_root: Path, mode: str) -> None:
    if mode == "off":
        return
    sid_dir = wiki_root / "data" / "sentence_index"
    if not sid_dir.is_dir():
        print("⚠ data/sentence_index/ 不存在，跳过 PN 校验", file=sys.stderr)
        return
    from pn_validator import validate
    issues = validate(content, sid_dir, mode)
    if issues:
        print(f"  → 共 {len(issues)} 个 PN 校验问题（mode={mode}）", file=sys.stderr)


def _sanitize_slug(slug: str) -> str:
    """规范化 slug：去除 [[ ]]、空格替换为连字符、转小写。"""
    clean = slug.replace('[[', '').replace(']]', '').strip()
    clean = re.sub(r'[^\w\-.()（）一-鿿]', '-', clean)
    return clean


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("slug", help="页面 slug（不含 .md）")
    ap.add_argument("content_file", help="内容文件路径，或 - 表示 stdin")
    ap.add_argument("--summary", default="")
    ap.add_argument("--author", default="butler")
    ap.add_argument("--pn-validate", choices=["off", "warn", "strict"], default="warn",
                    help="PN 引用校验模式（默认 warn）")
    args = ap.parse_args()
    args.slug = _sanitize_slug(args.slug)

    existing = find_page_file(args.slug, PAGES)
    if existing is not None:
        print(f"✗ 页面已存在: {existing}（请用 edit_page.py）", file=sys.stderr)
        sys.exit(1)

    target_dir = PAGES / page_bucket(args.slug)
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / f"{args.slug}.md"

    if args.content_file == "-":
        content = sys.stdin.read()
    else:
        src = Path(args.content_file)
        if not src.exists():
            print(f"✗ 内容文件不存在: {src}", file=sys.stderr)
            sys.exit(1)
        content = src.read_text(encoding="utf-8")

    # PN 引用校验（写入前执行，strict 模式可拒绝写入）
    _pn_validate(content, WIKI_ROOT, args.pn_validate)

    target.write_text(content, encoding="utf-8")
    print(f"✓ 写入 {target}")

    r = subprocess.run(
        [sys.executable, str(REC), args.slug,
         "--summary", args.summary or (f"add: {args.slug}" if _detect_lang(WIKI_ROOT) == 'en' else f"新增: {args.slug}"),
         "--author", args.author],
        capture_output=True, text=True, cwd=WIKI_ROOT
    )
    print(r.stdout, end="")
    if r.returncode != 0:
        print(r.stderr, file=sys.stderr)
        sys.exit(r.returncode)

    _rebuild_registry()


if __name__ == "__main__":
    main()
