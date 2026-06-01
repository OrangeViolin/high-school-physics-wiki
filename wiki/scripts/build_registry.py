#!/usr/bin/env python3
"""
构建 pages.json 注册表（给浏览器端 wikilink 解析用）。

用法:
    python3 wiki/scripts/build_registry.py docs/wiki/pages --out docs/wiki/pages.json
"""
from __future__ import annotations

import argparse
import collections
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import yaml
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pn_patterns import RE_PN

FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
WIKILINK_RE = re.compile(r"\[\[([^\[\]|]+)(?:\|[^\[\]]+)?\]\]")
RE_H2 = re.compile(r'^## ', re.MULTILINE)
RE_BLOCKQUOTE_LINE = re.compile(r'^> ', re.MULTILINE)

# 语义链接 [[rel::target]] 中的 target 提取
SEMANTIC_TARGET_RE = re.compile(r"^[^:]+::(.+)$")


def compute_quality_score(front: dict, body: str) -> int:
    """简化版质量评分：正文长度 + 等级加分。"""
    score = len(body) // 100
    q = front.get('quality', 'stub')
    bonus = {'premium': 100, 'featured': 50, 'standard': 20, 'basic': 5}.get(q, 0)
    return score + bonus


def count_prose_chars(body: str) -> int:
    """统计散文字符数（跳过标题行、blockquote行、代码块、空行、纯图片行）。"""
    total = 0
    in_code = False
    for line in body.splitlines():
        stripped = line.strip()
        if stripped.startswith('```'):
            in_code = not in_code
            continue
        if in_code:
            continue
        if (stripped.startswith('#') or stripped.startswith('>')
                or stripped.startswith('|') or stripped.startswith('![')):
            continue
        if len(stripped) >= 10:
            total += len(stripped)
    return total


def count_blockquote_blocks(body: str) -> int:
    """统计连续 > 行组成的块数（段落级 blockquote）。"""
    count = 0
    in_bq = False
    for line in body.splitlines():
        if line.startswith('>'):
            if not in_bq:
                count += 1
                in_bq = True
        else:
            in_bq = False
    return count


def compute_metrics(body: str) -> dict:
    """计算正文的质量指标：prose_chars, h2_count, pn_count, wikilink_count, blockquote_count。"""
    return {
        'prose_chars': count_prose_chars(body),
        'h2_count': len(RE_H2.findall(body)),
        'pn_count': len(RE_PN.findall(body)),
        'wikilink_count': len(WIKILINK_RE.findall(body)),
        'blockquote_count': count_blockquote_blocks(body),
    }


def parse_frontmatter(text: str) -> dict:
    m = FRONTMATTER_RE.match(text)
    if not m:
        return {}
    try:
        return yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        return {}


def build_registry(pages_root: Path) -> dict:
    pages: dict = {}
    alias_index: dict = {}

    for md_file in sorted(pages_root.rglob("*.md")):
        rel = md_file.relative_to(pages_root)
        pid = md_file.stem.replace("[[", "").replace("]]", "")
        text = md_file.read_text(encoding="utf-8")
        front = parse_frontmatter(text)

        # body = everything after frontmatter
        m_fm = FRONTMATTER_RE.match(text)
        body = text[m_fm.end():] if m_fm else text

        # 处理 YAML 将未引号 [[name]] 解析为嵌套列表的问题
        raw_label = front.get("label", pid)
        if isinstance(raw_label, list):
            flat = ""
            for item in raw_label:
                if isinstance(item, str):
                    flat = item
                    break
                elif isinstance(item, list) and item:
                    flat = str(item[0]) if isinstance(item[0], str) else ""
                    break
            raw_label = flat
        raw_label = str(raw_label).replace("[[", "").replace("]]", "")

        entry: dict = {
            "type":    front.get("type", "unknown"),
            "label":   raw_label,
            "aliases": front.get("aliases", []),
            "tags":    front.get("tags", []),
            "path":    str(rel),
        }
        if front.get("description"):
            entry["description"] = front["description"]
        if front.get("featured"):
            entry["featured"] = True
        if front.get("image"):
            entry["image"] = front["image"]
            # 处理 image: true → 扫描 images/ 目录查找实际文件（RFC-liangjing-0010）
            if entry["image"] is True:
                images_dir = pages_root.parent / "images"
                for ext in (".png", ".jpg", ".jpeg", ".svg", ".gif", ".webp"):
                    candidate = images_dir / f"{pid}{ext}"
                    if candidate.exists():
                        entry["image"] = f"images/{pid}{ext}"
                        break
                else:
                    del entry["image"]
        # images 数组字段（批量图片）
        if front.get("images"):
            entry["images"] = front["images"]
        entry["prose_len"] = len(body.strip())
        entry.update(compute_metrics(body))

        if front.get("quality"):
            entry["quality"] = front["quality"]
            entry["quality_score"] = compute_quality_score(front, body)

        # AI 历史专有字段
        for field in ("era", "field", "affiliation", "nationality", "born", "died", "year"):
            if front.get(field):
                entry[field] = front[field]

        # 章节专有字段（chapter 供 home 插件过滤 book card chip，必须导出）
        for field in ("chapter", "chapter_num", "book_seq", "book"):
            if front.get(field) is not None:
                entry[field] = front[field]

        pages[pid] = entry

        # 自动补 book_seq（RFC-liangjing-0002）：type=chapter 且前端未显式提供时，用 chapter 字段
        if entry.get("type") == "chapter" and "book_seq" not in entry and "chapter" in entry:
            entry["book_seq"] = entry["chapter"]

        # lint：含 pn_prefix 的页面 type 必须为 chapter
        if front.get("pn_prefix") and entry.get("type") != "chapter":
            print(f"[warn] {pid}: 含 pn_prefix 但 type={entry['type']!r}，应为 chapter", file=sys.stderr)

        # alias index — chapter pages: only register by id, not label
        label_keys = [] if entry["type"] == "chapter" else [entry["label"]]
        for key in [pid] + label_keys + (entry["aliases"] or []):
            if not isinstance(key, str):
                continue
            if key in alias_index and alias_index[key] != pid:
                print(f"[warn] alias conflict: '{key}' → {alias_index[key]} vs {pid}", file=sys.stderr)
            else:
                alias_index[key] = pid

    # ── 第二遍扫描：统计 wikilink 引用 ──────────────
    for pid in pages:
        if pid not in alias_index:
            alias_index[pid] = pid

    def resolve_wikilink(target: str) -> str | None:
        t = target.strip()
        if t in pages:
            return t
        return alias_index.get(t)

    total_refs: dict[str, int] = collections.defaultdict(int)

    for md_file in sorted(pages_root.rglob("*.md")):
        src_pid = md_file.stem

        text = md_file.read_text(encoding="utf-8")
        m_fm = FRONTMATTER_RE.match(text)
        body = text[m_fm.end():] if m_fm else text

        seen_local: set[str] = set()
        for match in WIKILINK_RE.finditer(body):
            raw = match.group(1)
            if "::" in raw:
                m = SEMANTIC_TARGET_RE.match(raw)
                if m:
                    raw = m.group(1)
            resolved = resolve_wikilink(raw)
            if resolved and resolved != src_pid:
                if resolved not in seen_local:
                    total_refs[resolved] += 1
                    seen_local.add(resolved)

    for pid, entry in pages.items():
        entry["total_refs"] = total_refs.get(pid, 0)

    return {
        "_schema_version": 2,
        "pages":       pages,
        "alias_index": alias_index,
        "page_count":  len(pages),
        "generated":   datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }


def strip_lite(entry: dict) -> dict:
    """lite 版本仅保留 wikilink 解析和页面加载所需字段。"""
    return {k: entry[k] for k in ("type", "label", "aliases", "path") if k in entry}


def write_json(path: Path, data, timestamp_key: str = "generated") -> bool:
    """写 JSON；若与已有内容（去除 timestamp_key 后）一致则完全不写。

    返回 True 表示文件被实际写入（内容变了），False 表示跳过（内容未变）。
    跳过时既不更新文件 mtime，也不刷新时间戳——避免 git diff 噪音。
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        try:
            old = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(old, dict) and isinstance(data, dict):
                old_body = {k: v for k, v in old.items() if k != timestamp_key}
                new_body = {k: v for k, v in data.items() if k != timestamp_key}
                if old_body == new_body:
                    return False
        except (json.JSONDecodeError, OSError):
            pass
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pages_root", help="docs/wiki/pages directory")
    ap.add_argument("--out", default="docs/wiki/pages.json")
    ap.add_argument("--out-lite", default=None,
                    help="lite 输出路径（默认 --out 同目录下的 pages.lite.json）")
    ap.add_argument("--skip-lint", action="store_true",
                    help="跳过单词内部 wikilink 检查")
    args = ap.parse_args()

    if not args.skip_lint:
        from lint_partial_wikilinks import check_page as check_partial_wikilinks
        lint_root = Path(args.pages_root)
        all_issues = []
        for md_file in sorted(lint_root.rglob("*.md")):
            issues = check_partial_wikilinks(md_file)
            if issues:
                all_issues.append((md_file.stem, issues))
        if all_issues:
            total = sum(len(i[1]) for i in all_issues)
            print(f"[warn] {total} 处英文单词内部 wikilink，详见 lint_partial_wikilinks.py", file=sys.stderr)
            for slug, issues in all_issues[:5]:
                for lineno, linked, word, ctx in issues[:3]:
                    print(f"  [lint] {slug}.md:{lineno}: {word}", file=sys.stderr)
            if len(all_issues) > 5:
                rest = len(all_issues) - 5
                print(f"  [lint] ... 及 {rest} 个其他页面", file=sys.stderr)

    root = Path(args.pages_root)
    if not root.is_dir():
        print(f"[error] not a directory: {root}", file=sys.stderr)
        sys.exit(1)

    registry = build_registry(root)

    # ── 全量输出 ──
    out = Path(args.out)
    wrote = write_json(out, registry)
    suffix = "" if wrote else " (unchanged, skipped)"
    print(f"[ok] {len(registry['pages'])} pages → {out}{suffix}")

    # lint：chapter_map.json 键与 pn_prefix 一致性检查
    chapter_map_path = out.parent / "chapter_map.json"
    if chapter_map_path.exists():
        import json as _json
        chapter_map = _json.loads(chapter_map_path.read_text(encoding="utf-8"))
        pages_pn = {e["pn_prefix"] for e in registry["pages"].values() if e.get("pn_prefix")}
        map_keys = set(chapter_map.keys())
        extra = map_keys - pages_pn
        missing = pages_pn - map_keys
        if extra or missing:
            if extra:
                print(f"[warn] chapter_map 多余键（无对应 pn_prefix 页面）: {sorted(extra)}", file=sys.stderr)
            if missing:
                print(f"[warn] chapter_map 缺失键（有 pn_prefix 页面未映射）: {sorted(missing)}", file=sys.stderr)

    # ── lite 输出 ──
    lite_path = Path(args.out_lite) if args.out_lite else out.with_name("pages.lite.json")
    lite_registry = {
        "_schema_version": 2,
        "pages":       {pid: strip_lite(e) for pid, e in registry["pages"].items()},
        "alias_index": registry["alias_index"],
        "page_count":  registry["page_count"],
        "generated":   registry["generated"],
    }
    wrote_lite = write_json(lite_path, lite_registry)
    suffix_lite = "" if wrote_lite else " (unchanged, skipped)"
    print(f"[ok] {len(lite_registry['pages'])} pages → {lite_path} (lite){suffix_lite}")


if __name__ == "__main__":
    main()
