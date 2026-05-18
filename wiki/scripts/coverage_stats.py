#!/usr/bin/env python3
"""
coverage_stats.py — Wiki 内容覆盖度统计

从 shiji-kb SKILL_08b1 标注完成情况统计方法中提炼的通用 wiki 覆盖度统计。

输出指标：
  1. 页面统计（按类型、质量分布）
  2. 字段填充率（description, aliases, tags, image 等）
  3. 内容深度（字数、wikilink、引文、blockquote 密度）
  4. 趋势快照（追加到历史文件）

用法：
  python3 wiki/scripts/coverage_stats.py                         # 全量统计
  python3 wiki/scripts/coverage_stats.py --format json            # JSON 输出
  python3 wiki/scripts/coverage_stats.py --pages-dir PATH         # 指定页面目录
  python3 wiki/scripts/coverage_stats.py --registry path.json     # 直接读 pages.json
  python3 wiki/scripts/coverage_stats.py --save                   # 保存快照到历史
"""

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

from page_utils import get_wiki_root, get_pages, get_registry
from pn_patterns import RE_PN as _PN_RE

WIKI_ROOT = get_wiki_root()

# 默认路径
DEFAULT_PAGES_DIR = get_pages(WIKI_ROOT)
DEFAULT_REGISTRY = get_registry(WIKI_ROOT)
HISTORY_FILE = WIKI_ROOT / "docs" / "coverage-history.json"

# 关注的 frontmatter 字段
WATCHED_FIELDS = ["description", "aliases", "tags", "image", "status", "quality"]

# ── 核心统计函数 ─────────────────────────────────────────


def load_registry(registry_path: Path) -> dict:
    """加载 pages.json 注册表"""
    if not registry_path.exists():
        print(f"[ERROR] 注册表文件不存在: {registry_path}", file=sys.stderr)
        sys.exit(1)
    return json.loads(registry_path.read_text(encoding="utf-8"))


def count_pages_by_type(pages: dict) -> dict:
    """按 type 统计页面数量"""
    type_counts: dict[str, int] = defaultdict(int)
    redirects = 0
    for slug, info in pages.items():
        if info.get("redirect"):
            redirects += 1
            continue
        t = info.get("type", "unknown")
        type_counts[t] += 1
    type_counts["_redirect"] = redirects
    type_counts["_total"] = len(pages)
    return dict(type_counts)


def quality_distribution(pages: dict) -> dict:
    """统计质量等级分布"""
    QUALITY_LABELS = {
        "premium": "旗舰",
        "featured": "精选",
        "standard": "标准",
        "basic": "基础",
        "stub": "存根",
    }
    dist: dict[str, int] = defaultdict(int)
    unlabeled = 0
    for info in pages.values():
        if info.get("redirect"):
            continue
        q = info.get("quality")
        if q and q in QUALITY_LABELS:
            dist[QUALITY_LABELS[q]] += 1
        else:
            unlabeled += 1
    if unlabeled:
        dist["未标注"] = unlabeled
    return dict(dist)


def field_fill_rate(pages: dict) -> dict:
    """计算关键 frontmatter 字段的填充率"""
    total = sum(1 for info in pages.values() if not info.get("redirect"))
    result = {}
    for field in WATCHED_FIELDS:
        filled = sum(
            1 for info in pages.values()
            if not info.get("redirect") and info.get(field)
        )
        result[field] = {
            "filled": filled,
            "total": total,
            "rate": round(filled / total * 100, 1) if total else 0,
        }
    return result


def content_depth_metrics(pages_dir: Path, pages: dict) -> dict:
    """计算内容深度指标"""
    total_chars = 0
    total_links = 0
    total_citations = 0
    total_blockquotes = 0
    total_headings = 0
    page_count = 0
    empty_pages = 0

    WIKILINK_RE = re.compile(r"\[\[([^\]]+)\]\]")
    CITATION_RE = _PN_RE
    BLOCKQUOTE_RE = re.compile(r"^> ", re.MULTILINE)
    HEADING_RE = re.compile(r"^##\s", re.MULTILINE)

    for slug, info in pages.items():
        if info.get("redirect"):
            continue
        page_path = pages_dir / f"{slug}.md"
        if not page_path.exists():
            continue

        text = page_path.read_text(encoding="utf-8")
        # 去掉 frontmatter 只统计正文
        body = re.sub(r"^---.*?---\n*", "", text, flags=re.DOTALL)
        if not body.strip():
            empty_pages += 1
            continue

        total_chars += len(body)
        page_count += 1
        total_links += len(WIKILINK_RE.findall(body))
        total_citations += len(CITATION_RE.findall(body))
        total_blockquotes += len(BLOCKQUOTE_RE.findall(body))
        total_headings += len(HEADING_RE.findall(body))

    avg = lambda v: round(v / page_count, 1) if page_count else 0
    return {
        "pages_with_content": page_count,
        "empty_pages": empty_pages,
        "total_chars": total_chars,
        "avg_chars_per_page": avg(total_chars),
        "total_wikilinks": total_links,
        "avg_wikilinks_per_page": avg(total_links),
        "total_citations": total_citations,
        "avg_citations_per_page": avg(total_citations),
        "total_blockquotes": total_blockquotes,
        "avg_blockquotes_per_page": avg(total_blockquotes),
        "total_headings": total_headings,
        "avg_headings_per_page": avg(total_headings),
    }


def build_snapshot(pages_dir: Path, pages: dict) -> dict:
    """构建一次完整的覆盖度快照"""
    page_stats = count_pages_by_type(pages)
    quality = quality_distribution(pages)
    fields = field_fill_rate(pages)
    depth = content_depth_metrics(pages_dir, pages)

    # 计算有效页面数（排除 redirect）
    effective = sum(
        1 for info in pages.values()
        if not info.get("redirect")
    )

    snapshot = {
        "date": date.today().isoformat(),
        "total_pages": page_stats.pop("_total", 0),
        "redirect_count": page_stats.pop("_redirect", 0),
        "effective_pages": effective,
        "stub_count": quality.get("存根", 0),
        "stub_ratio": round(quality.get("存根", 0) / effective * 100, 1) if effective else 0,
        "type_distribution": page_stats,
        "quality_distribution": quality,
        "field_fill_rates": fields,
        "content_depth": depth,
    }
    return snapshot


# ── 报告生成 ─────────────────────────────────────────────


def format_report(snapshot: dict, prev: dict | None = None) -> str:
    lines = []
    lines.append("MEA1 覆盖度报告：wiki 内容统计")
    lines.append("━" * 45)
    lines.append(f"统计日期: {snapshot['date']}")
    lines.append("")

    # 页面统计
    lines.append("页面统计:")
    lines.append(f"  总页面: {snapshot['total_pages']}（含 {snapshot['redirect_count']} redirect）")
    td = snapshot["type_distribution"]
    for t, c in sorted(td.items()):
        lines.append(f"    {t}: {c}")
    lines.append(f"  存根比: {snapshot['stub_ratio']}%（{snapshot['stub_count']}/{snapshot['effective_pages']}）")
    lines.append("")

    # 质量分布
    lines.append("质量分布:")
    for q, c in snapshot["quality_distribution"].items():
        lines.append(f"  {q}: {c}")
    lines.append("")

    # 字段填充率
    lines.append("字段填充率:")
    for field, stats in snapshot["field_fill_rates"].items():
        lines.append(f"  {field}: {stats['rate']}%（{stats['filled']}/{stats['total']}）")
    lines.append("")

    # 内容深度
    depth = snapshot["content_depth"]
    lines.append("内容深度:")
    for key, label in [
        ("avg_chars_per_page", "平均字数/页"),
        ("avg_wikilinks_per_page", "平均 wikilink/页"),
        ("avg_citations_per_page", "平均引文/页"),
        ("avg_blockquotes_per_page", "平均 blockquote/页"),
        ("avg_headings_per_page", "平均小节/页"),
    ]:
        lines.append(f"  {label}: {depth.get(key, 'N/A')}")

    # 与上次对比
    if prev and prev.get("effective_pages"):
        lines.append("")
        lines.append("与上次比较:")
        diff = snapshot["effective_pages"] - prev["effective_pages"]
        pct = round(diff / prev["effective_pages"] * 100, 1) if prev["effective_pages"] else 0
        lines.append(f"  +{diff} 页面（+{pct}%）" if diff >= 0 else f"  {diff} 页面（{pct}%）")

        # 字段填充率变化
        for field in WATCHED_FIELDS:
            cur_rate = snapshot["field_fill_rates"].get(field, {}).get("rate", 0)
            prev_rate = prev.get("field_fill_rates", {}).get(field, {}).get("rate", 0)
            delta = round(cur_rate - prev_rate, 1)
            if delta != 0:
                lines.append(f"  {field} 填充率: {'+' if delta > 0 else ''}{delta}%")

        # wikilink 密度变化
        cur_wl = depth.get("avg_wikilinks_per_page", 0)
        prev_wl = prev.get("content_depth", {}).get("avg_wikilinks_per_page", 0)
        if cur_wl and prev_wl:
            wl_delta = round(cur_wl - prev_wl, 1)
            lines.append(f"  wikilink 密度: {'+' if wl_delta > 0 else ''}{wl_delta}/页")

    lines.append("━" * 45)
    return "\n".join(lines)


# ── 快照保存 ─────────────────────────────────────────────


def save_snapshot_to_history(snapshot: dict):
    """追加或创建历史记录文件"""
    history_path = HISTORY_FILE
    history = []
    if history_path.exists():
        history = json.loads(history_path.read_text(encoding="utf-8"))

    history.append(snapshot)
    history_path.parent.mkdir(parents=True, exist_ok=True)
    history_path.write_text(
        json.dumps(history, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"[SAVE] 快照已保存到 {history_path}")


def load_previous_snapshot() -> dict | None:
    """加载上一次快照用于对比"""
    history_path = HISTORY_FILE
    if not history_path.exists():
        return None
    history = json.loads(history_path.read_text(encoding="utf-8"))
    return history[-1] if history else None


# ── 主入口 ───────────────────────────────────────────────


def main():
    parser = argparse.ArgumentParser(description="Wiki 内容覆盖度统计")
    parser.add_argument("--pages-dir", default=str(DEFAULT_PAGES_DIR))
    parser.add_argument("--registry", default=str(DEFAULT_REGISTRY))
    parser.add_argument("--format", choices=["text", "json"], default="text")
    parser.add_argument("--save", action="store_true", help="保存快照到历史文件")
    args = parser.parse_args()

    pages_dir = Path(args.pages_dir)
    registry_path = Path(args.registry)

    if not pages_dir.exists():
        print(f"[ERROR] 页面目录不存在: {pages_dir}", file=sys.stderr)
        sys.exit(1)

    pages = load_registry(registry_path)
    snapshot = build_snapshot(pages_dir, pages)

    if args.format == "json":
        print(json.dumps(snapshot, ensure_ascii=False, indent=2))
    else:
        prev = load_previous_snapshot()
        report = format_report(snapshot, prev)
        print(report)

    if args.save:
        save_snapshot_to_history(snapshot)


if __name__ == "__main__":
    main()
