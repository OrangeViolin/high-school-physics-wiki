#!/usr/bin/env python3
"""
pn_verify.py — 核验 wiki 页面 PN 引注正确性

提取 blockquote 中的 > 引文（NNN-PPP），在 pn-source.json 中回查，
比对声称的 PN 与实际位置，不一致则报告或自动修正。

用法:
    # 单页检查（只报告）
    python3 wiki/scripts/butler/pn_verify.py --slug 普雷斯泰

    # 单页检查 + 自动修复（高置信度）
    python3 wiki/scripts/butler/pn_verify.py --slug 普雷斯泰 --fix

    # 扫描所有页面
    python3 wiki/scripts/butler/pn_verify.py --scan

    # 预览，不写入
    python3 wiki/scripts/butler/pn_verify.py --slug 普雷斯泰 --fix --dry-run
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from page_utils import get_wiki_root, get_pages, get_data_dir, strip_wikilinks

WIKI_ROOT    = get_wiki_root()
_SCRIPTS_DIR = Path(__file__).resolve().parents[1]
PAGES_DIR    = get_pages(WIKI_ROOT)
EDIT_PAGE    = _SCRIPTS_DIR / "edit_page.py"
RECORD_REV   = _SCRIPTS_DIR / "record_revision.py"

# ── pn-source.json 加载（懒加载，首次使用时读入）─────────────────────────────
_PN_SOURCE: dict[str, str] | None = None

def _get_pn_source() -> dict[str, str]:
    global _PN_SOURCE
    if _PN_SOURCE is None:
        path = get_data_dir(WIKI_ROOT) / 'pn-source.json'
        if not path.exists():
            print(f"⚠ pn-source.json 未找到（{path}），请先运行 build_pn_source.py", file=sys.stderr)
            _PN_SOURCE = {}
        else:
            _PN_SOURCE = json.loads(path.read_text(encoding='utf-8'))
    return _PN_SOURCE

# 匹配 > 引文（NNN-PPP） 格式
BLOCKQUOTE_CITE_RE = re.compile(
    r'^>\s+(.*?)（(\d{3})-(\d{3})）\s*$',
    re.MULTILINE,
)

# 待清理的标点
PUNCT_RE = re.compile(r'[，。、；：！？\s""''「」【】《》〈〉〔〕…—·,.;:!?(){}]')
ENGLISH_RE = re.compile(r'[A-Za-z]+')


def clean_text(text: str) -> str:
    """去 wikilink、去标点，用于关键词提取"""
    t = strip_wikilinks(text, prefer="page")
    t = re.sub(r'[\[\]]', '', t)  # 去方括号（单独处理避免转义问题）
    t = PUNCT_RE.sub('', t)
    return t.strip()


def extract_keywords(text: str) -> list[str]:
    """从引文中提取最佳搜索关键词（多组回退方案）。

    引文可能含表格式内容（| 分隔），含英文专名和中文混合。
    结果按 specificity 排序：长连续中文 > 混合 > 英文。
    """
    t = strip_wikilinks(text, prefer="page")
    t_no_pipe = t.replace('|', ' ')

    # 1. 最长连续中文字段（不会被英文打断）
    cn_segs = re.findall(r'[一-鿿]{4,}', t_no_pipe)
    kw_cn = max(cn_segs, key=len)[:12] if cn_segs else None

    # 2. 前 12 个连续字符（去标点，保留字母汉字）
    cleaned = re.sub(r'[，。、；：！？""''「」【】《》〈〉〔〕…—·,.;:!?(){}]', '', t_no_pipe)
    cleaned = re.sub(r'\s+', '', cleaned)
    kw_mix = cleaned[:12] if len(cleaned) >= 4 else None

    # 3. 英文首词
    eng = ENGLISH_RE.findall(t_no_pipe)
    kw_en = eng[0] if eng else None

    # 4. 第一个中文人名/术语（2-6字连续）
    name_m = re.search(r'[一-鿿]{2,6}(?:[·一-鿿]{1,4})?', t_no_pipe)
    kw_name = name_m.group(0) if name_m else None

    scored = []
    for kw in [kw_cn, kw_name, kw_mix, kw_en]:
        if not kw or len(kw) < 4:
            continue
        cn_len = len(re.findall(r'[一-鿿]', kw))
        is_cn = bool(re.match(r'[一-鿿]', kw))
        score = cn_len * 3 + len(kw) * 0.3 + (10 if is_cn else 0) + (5 if kw == kw_cn and kw_cn else 0)
        scored.append((score, kw))
    scored.sort(key=lambda x: -x[0])
    return [kw for _, kw in scored]


def search_corpus(keyword: str) -> list[dict]:
    """在 pn-source.json 中按关键词搜索，返回 [{pn, text}]。"""
    pn_source = _get_pn_source()
    if not pn_source:
        return []
    kw = keyword.lower()
    results = []
    for pn, text in pn_source.items():
        if kw in text.lower():
            results.append({"pn": pn, "text": text[:80]})
        if len(results) >= 20:   # 取前 20 后再按章过滤
            break
    return results


def parse_citations(content: str) -> list[dict]:
    """提取页面中所有 > 引文（NNN-PPP）"""
    cites = []
    for m in BLOCKQUOTE_CITE_RE.finditer(content):
        cites.append({
            "quote_raw": m.group(1).strip(),
            "chapter": m.group(2),
            "pn": m.group(3),
            "old_cite": m.group(0),
            "line_no": content[:m.start()].count('\n') + 1,
        })
    return cites


def verify_single(entry: dict, dry_run: bool = False) -> dict | None:
    """核验单条引文的 PN，返回修正建议或 None"""
    quote = entry["quote_raw"]
    claimed_pn = entry["pn"]
    chapter = entry["chapter"]
    old_cite = entry["old_cite"]

    keywords = extract_keywords(quote)
    if not keywords:
        return None

    # 依次尝试各关键词，取最匹配本章的结果
    best_result = None
    best_keyword = None
    for kw in keywords:
        results = search_corpus(kw)
        if not results:
            continue
        # 优先同章结果
        ch_results = [r for r in results if r["pn"].startswith(f"{chapter}-")]
        if ch_results:
            best_result = ch_results[0]
            best_keyword = kw
            break
        elif not best_result:
            best_result = results[0]
            best_keyword = kw

    if not best_result:
        return None

    actual_pn_full = best_result["pn"]  # e.g. "002-116" or "002-104"
    parts = actual_pn_full.split("-")
    actual_chapter = parts[0]
    actual_pn = parts[-1]

    # PN 一致 → 通过
    if actual_pn == claimed_pn:
        return None

    # 章节都不同 → 置信度低
    if actual_chapter != chapter:
        confidence = 0.5
    else:
        confidence = 0.95 if len(best_keyword or "") >= 4 else 0.7

    # 构建修正后的引用
    new_cite = old_cite.replace(
        f"（{chapter}-{claimed_pn}）",
        f"（{actual_chapter}-{actual_pn}）",
    )

    return {
        "quote": quote[:60],
        "chapter": chapter,
        "claimed_pn": f"{chapter}-{claimed_pn}",
        "actual_pn": actual_pn_full,
        "confidence": confidence,
        "old_cite": old_cite,
        "new_cite": new_cite,
        "keyword_used": best_keyword,
    }


def check_page(page_path: Path, fix: bool = False, dry_run: bool = False) -> list[dict]:
    """检查单个页面，返回 issues"""
    content = page_path.read_text(encoding="utf-8")
    page = page_path.stem
    citations = parse_citations(content)
    issues = []

    for entry in citations:
        issue = verify_single(entry, dry_run=dry_run)
        if not issue:
            continue

        issues.append(issue)
        status = f"✗ {issue['claimed_pn']} → {issue['actual_pn']}" if issue["claimed_pn"] != issue["actual_pn"] else "✓"

        if issue["claimed_pn"] != issue["actual_pn"]:
            print(f"  [{status}] L{entry['line_no']}: {issue['old_cite']} → {issue['new_cite']}")
            print(f"          引文: {issue['quote']}…")
        else:
            print(f"  [{status}] L{entry['line_no']}: {issue['claimed_pn']} ✓")

    # 自动修复
    if fix and issues:
        _apply_fixes(page_path, content, issues, dry_run)

    return issues


def _apply_fixes(page_path: Path, content: str, issues: list[dict], dry_run: bool) -> int:
    """批量应用修正，所有修复合并为一次 edit_page.py 调用。"""
    high_conf = [i for i in issues if i["confidence"] >= 0.9]
    if not high_conf:
        print("  − 无高置信度问题可自动修复")
        return 0

    new_content = content
    applied = []
    for issue in high_conf:
        if issue["old_cite"] not in new_content:
            continue
        candidate = new_content.replace(issue["old_cite"], issue["new_cite"], 1)
        if candidate != new_content:
            new_content = candidate
            applied.append(issue)

    if not applied:
        return 0

    if dry_run:
        for issue in applied:
            print(f"  [dry-run] {issue['claimed_pn']} → {issue['actual_pn']}")
        return len(applied)

    # 一次 edit_page.py 写入所有修复
    summaries = "; ".join(f"{i['claimed_pn']}→{i['actual_pn']}" for i in applied)
    result = subprocess.run(
        [sys.executable, str(EDIT_PAGE), page_path.stem, "-",
         "--summary", f"pn-verify: {len(applied)}处修正 {summaries}",
         "--author", "butler",
         "--allow-citation-edit"],
        input=new_content,
        capture_output=True, text=True,
        cwd=WIKI_ROOT,
    )
    if result.returncode == 0:
        for issue in applied:
            print(f"  ✓ {issue['claimed_pn']} → {issue['actual_pn']}")
        return len(applied)
    else:
        err = result.stderr.strip()[:200]
        print(f"  ✗ edit_page 失败: {err}")
        return 0


def scan_all(fix: bool = False, dry_run: bool = False) -> int:
    """扫描所有页面"""
    total_issues = 0
    total_fixed = 0
    for md in sorted(PAGES_DIR.rglob("*.md")):
        content = md.read_text(encoding="utf-8")
        cites = parse_citations(content)
        if not cites:
            continue
        print(f"\n--- {md.stem} ---")
        issues = check_page(md, fix=fix, dry_run=dry_run)
        total_issues += len(issues)
        if fix:
            total_fixed += len([i for i in issues if i["confidence"] >= 0.9])
    if fix:
        print(f"\n总计 {total_issues} 个问题，{total_fixed} 处已修正")
    else:
        print(f"\n总计 {total_issues} 个问题")
    return total_issues


def main():
    ap = argparse.ArgumentParser(description="PN 引注核验工具")
    ap.add_argument("--slug", help="只检查指定页面")
    ap.add_argument("--scan", action="store_true", help="扫描所有页面")
    ap.add_argument("--fix", action="store_true", help="自动修正（高置信度）")
    ap.add_argument("--dry-run", "-n", action="store_true", help="预览，不写入")
    args = ap.parse_args()

    if args.slug:
        page_path = PAGES_DIR / f"{args.slug}.md"
        if not page_path.exists():
            print(f"⚠ 页面不存在: {page_path}")
            sys.exit(1)
        print(f"🔍 {args.slug}")
        check_page(page_path, fix=args.fix, dry_run=args.dry_run)

    elif args.scan:
        print("🔍 扫描所有页面...")
        total = scan_all(fix=args.fix, dry_run=args.dry_run)

    else:
        ap.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
