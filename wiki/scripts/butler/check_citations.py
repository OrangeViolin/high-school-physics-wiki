#!/usr/bin/env python3
"""
check_citations.py — Butler W6 离线质检：验证 wiki 页面引文可溯源到语料原文。

验证目标: corpus/人工智能简史3版定.md

用法:
  python3 wiki/scripts/butler/check_citations.py docs/wiki/pages/感知机.md
  python3 wiki/scripts/butler/check_citations.py --all
  python3 wiki/scripts/butler/check_citations.py --featured
"""

import re
import sys
import json
import argparse
import subprocess
from pathlib import Path
from datetime import datetime
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from page_utils import get_wiki_root, get_pages, get_corpus, get_logs_butler

WIKI_ROOT = get_wiki_root()
REPO_ROOT = WIKI_ROOT
CORPUS_FILE = get_corpus(WIKI_ROOT) / "人工智能简史3版定.md"
PAGES_DIR = get_pages(WIKI_ROOT)
ISSUES_LOG = get_logs_butler(WIKI_ROOT) / "citation_issues.jsonl"
RECORD_REV = Path(__file__).resolve().parents[1] / "record_revision.py"

MIN_FRAGMENT_LEN = 8


def load_corpus() -> str:
    return CORPUS_FILE.read_text(encoding="utf-8")


def clean_fragment(text: str) -> list[str]:
    text = re.sub(r"\*+", "", text)
    text = re.sub(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]", r"\1", text)
    text = text.replace("&nbsp;", " ")
    if "……" in text or "..." in text:
        parts = re.split(r"……|\.\.\.", text)
        parts = [p.strip() for p in parts if len(p.strip()) >= MIN_FRAGMENT_LEN]
        return parts
    text = text.strip()
    return [text] if len(text) >= MIN_FRAGMENT_LEN else []


def extract_quotes(md_text: str) -> list[dict]:
    """提取两种引文：blockquote（> ...）和行内全角引号 "…"。"""
    quotes = []
    lines = md_text.split("\n")

    blockquote_buf = []
    blockquote_start = 0

    def flush_blockquote(buf, start):
        if not buf:
            return
        merged = " ".join(buf)
        merged = re.sub(r"—\s*\[\[.+?\]\].*$", "", merged).strip()
        quotes.append({"raw": merged, "line_no": start, "quote_type": "blockquote"})

    for i, line in enumerate(lines):
        stripped = line.lstrip()
        if stripped.startswith(">"):
            content = stripped[1:].strip()
            content = re.sub(r"\*+", "", content).strip()
            if content:
                if not blockquote_buf:
                    blockquote_start = i + 1
                blockquote_buf.append(content)
        else:
            flush_blockquote(blockquote_buf, blockquote_start)
            blockquote_buf = []
    flush_blockquote(blockquote_buf, blockquote_start)

    # 只验证含引号的直接引语
    quote_re = re.compile(r'[""「『]')
    quotes = [q for q in quotes
              if q["quote_type"] != "blockquote" or quote_re.search(q["raw"])]

    # 行内全角引号
    inline_pattern = re.compile(r'[""]([^""]{8,})[""]')
    for i, line in enumerate(lines):
        if line.startswith("---") or line.startswith("#"):
            continue
        for m in inline_pattern.finditer(line):
            quotes.append({
                "raw": m.group(1),
                "line_no": i + 1,
                "quote_type": "inline_quote"
            })

    return quotes


def normalize(text: str) -> str:
    text = re.sub(r"\s+", "", text)
    # 去 PN 引用标记 （NNN-PPP）
    text = re.sub(r"（[P0][0-9][0-9]-[0-9]{3,4}[^）]*）", "", text)
    text = re.sub(r"\([P0][0-9][0-9]-[0-9]{3,4}[^)]*\)", "", text)
    text = re.sub(r"[^一-鿿\w]", "", text)
    return text


def verify_quote(fragment: str, corpus: str) -> bool:
    if fragment in corpus:
        return True
    norm_frag = normalize(fragment)
    norm_corp = normalize(corpus)
    if len(norm_frag) >= MIN_FRAGMENT_LEN and norm_frag in norm_corp:
        return True
    # 滑动窗口：8字子串
    window = 8
    step = 4
    hits = 0
    needed = max(1, len(norm_frag) // 20)
    for i in range(0, len(norm_frag) - window + 1, step):
        sub = norm_frag[i:i + window]
        if sub in norm_corp:
            hits += 1
            if hits >= needed:
                return True
    return False


def check_page(page_path: Path, corpus: str, verbose: bool = True) -> list[dict]:
    md_text = page_path.read_text(encoding="utf-8")
    page_id = page_path.stem
    quotes = extract_quotes(md_text)
    issues = []

    for q in quotes:
        fragments = clean_fragment(q["raw"])
        for frag in fragments:
            if len(frag) < MIN_FRAGMENT_LEN:
                continue
            found = verify_quote(frag, corpus)
            if not found:
                issue = {
                    "ts": datetime.now().isoformat(timespec="seconds"),
                    "page": page_id,
                    "issue_type": "FABRICATED_QUOTE",
                    "severity": "critical",
                    "content": frag,
                    "line_no": q["line_no"],
                    "quote_type": q["quote_type"],
                    "grep_result": "not_found",
                    "action": "delete_and_replace",
                    "status": "open",
                }
                issues.append(issue)
                if verbose:
                    print(f"  ❌ [{q['line_no']}] NOT FOUND: {frag[:50]}…")
            else:
                if verbose:
                    print(f"  ✅ [{q['line_no']}] ok: {frag[:40]}…")

    return issues


def append_issues_log(issues: list[dict]):
    if not issues:
        return
    ISSUES_LOG.parent.mkdir(parents=True, exist_ok=True)
    with ISSUES_LOG.open("a", encoding="utf-8") as f:
        for iss in issues:
            f.write(json.dumps(iss, ensure_ascii=False) + "\n")


def get_featured_pages() -> list[Path]:
    result = []
    for md in sorted(PAGES_DIR.rglob("*.md")):
        text = md.read_text(encoding="utf-8")
        if re.search(r"^quality:\s*featured", text, re.MULTILINE):
            result.append(md)
    return result


def main():
    parser = argparse.ArgumentParser(description="Butler W6 引文溯源质检")
    parser.add_argument("pages", nargs="*", help="页面路径")
    parser.add_argument("--all", action="store_true", help="检查所有页面")
    parser.add_argument("--featured", action="store_true", help="只检查精品页（quality: featured）")
    parser.add_argument("--quiet", action="store_true", help="不打印每条验证结果")
    args = parser.parse_args()

    if not CORPUS_FILE.exists():
        print(f"✗ 语料库不存在：{CORPUS_FILE}", file=sys.stderr)
        sys.exit(1)

    print("⏳ 加载语料库…")
    corpus = load_corpus()
    print(f"✅ 语料库已加载，共 {len(corpus):,} 字符\n")

    if args.featured:
        pages = get_featured_pages()
        print(f"📋 精品页：{len(pages)} 个\n")
    elif args.all:
        pages = [p for p in sorted(PAGES_DIR.rglob("*.md"))
                 if not p.stem.startswith("Special")]
        print(f"📋 全部页面：{len(pages)} 个\n")
    elif args.pages:
        pages = [Path(p) for p in args.pages]
    else:
        parser.print_help()
        sys.exit(0)

    total_issues = []
    for page_path in pages:
        if not page_path.exists():
            print(f"⚠️  文件不存在：{page_path}")
            continue
        print(f"🔍 检查 {page_path.stem}")
        issues = check_page(page_path, corpus, verbose=not args.quiet)
        total_issues.extend(issues)
        if issues:
            print(f"  → {len(issues)} 个问题\n")
        else:
            print(f"  → ✅ 通过\n")

    append_issues_log(total_issues)

    critical = [i for i in total_issues if i["severity"] == "critical"]
    print("=" * 60)
    print(f"📊 检查完成：{len(pages)} 页，{len(total_issues)} 个问题（{len(critical)} critical）")
    if total_issues:
        print(f"📄 问题已写入 {ISSUES_LOG.relative_to(REPO_ROOT)}")
    if critical:
        print("\n⚠️  Critical 问题列表：")
        for iss in critical:
            print(f"  [{iss['page']}:{iss['line_no']}] {iss['content'][:60]}")


if __name__ == "__main__":
    main()
