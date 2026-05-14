#!/usr/bin/env python3
"""
git_lost_found_extract.py — Git 丢失 blob 提取与匹配

从 .git/lost-found/other/ 中提取 blob，按文件名模式匹配候选，
分类 dump 到 rescue 目录，为每类生成摘要。

应用场景：
  误删文件后，从 `git fsck --lost-found` 产生的 lost-found/other/ 找回。

从 shiji-kb git_lost_found_extract.py 移植，泛化为通用 git 救援工具。

用法：
  python3 wiki/scripts/git_lost_found_extract.py                          # 扫描 lost-found
  python3 wiki/scripts/git_lost_found_extract.py --pattern "*.md"         # 仅匹配 .md
  python3 wiki/scripts/git_lost_found_extract.py --output /tmp/rescue     # 指定输出目录
  python3 wiki/scripts/git_lost_found_extract.py --blob-dir .git/lost-found/other
"""

import argparse
import difflib
import re
import subprocess
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path


def git_show(blob_hash: str, repo_root: Path) -> bytes:
    r = subprocess.run(
        ["git", "cat-file", "-p", blob_hash],
        cwd=repo_root, capture_output=True
    )
    return r.stdout if r.returncode == 0 else b""


def git_head_version(rel_path: str, repo_root: Path) -> bytes:
    r = subprocess.run(
        ["git", "show", f"HEAD:{rel_path}"],
        cwd=repo_root, capture_output=True
    )
    return r.stdout if r.returncode == 0 else b""


def count_quotes(text: str) -> dict:
    return {
        "full_left": text.count("“"),
        "full_right": text.count("”"),
        "half": text.count('"'),
    }


def diff_linecount(a: bytes, b: bytes) -> int:
    la = a.decode("utf-8", errors="replace").splitlines()
    lb = b.decode("utf-8", errors="replace").splitlines()
    diff = list(difflib.unified_diff(la, lb, n=0, lineterm=""))
    return sum(1 for line in diff if line.startswith(("+", "-")) and not line.startswith(("+++", "---")))


def classify_blob(data: bytes) -> str:
    """基于首行内容对 blob 分类"""
    first = data.split(b"\n", 1)[0].decode("utf-8", errors="replace").strip()
    if re.match(r"^#\s+\S", first):
        return "heading_md"
    elif re.match(r"^---", first):
        return "frontmatter"
    elif first.startswith("<"):
        return "html"
    elif re.match(r"^[a-zA-Z]", first):
        return "text"
    return "other"


def main():
    parser = argparse.ArgumentParser(description="Git 丢失 blob 救援工具")
    parser.add_argument("--repo", default=".", help="Git 仓库根目录")
    parser.add_argument("--blob-dir", help="lost-found 目录（默认 .git/lost-found/other）")
    parser.add_argument("--output", help="输出救援目录")
    parser.add_argument("--pattern", default="*", help="文件 glob 模式过滤")
    parser.add_argument("--dry-run", action="store_true", help="仅列出不 dump")
    args = parser.parse_args()

    repo_root = Path(args.repo).resolve()
    if not (repo_root / ".git").exists():
        print(f"[ERROR] 不是 Git 仓库: {repo_root}", file=sys.stderr)
        sys.exit(1)

    blob_dir = Path(args.blob_dir) if args.blob_dir else repo_root / ".git" / "lost-found" / "other"
    if not blob_dir.exists():
        print(f"[ERROR] lost-found 目录不存在: {blob_dir}", file=sys.stderr)
        print("[HINT] 先运行: git fsck --lost-found", file=sys.stderr)
        sys.exit(1)

    out_dir = Path(args.output) if args.output else repo_root / "backups" / f"rescue_{datetime.now():%Y%m%d_%H%M%S}"

    pattern_re = re.compile(
        "(" + "|".join(re.escape(p.replace("*", ".*").replace("?", ".")) for p in args.pattern.split(",")) + ")"
    ) if args.pattern != "*" else None

    print(f"[i] 扫描 {blob_dir} ...")
    classified: dict[str, list[tuple[str, int, bytes]]] = defaultdict(list)

    for blob_file in sorted(blob_dir.iterdir()):
        blob_hash = blob_file.name
        data = git_show(blob_hash, repo_root)
        if not data:
            continue

        category = classify_blob(data)
        if pattern_re:
            first = data.split(b"\n", 1)[0].decode("utf-8", errors="replace")[:100]
            if not pattern_re.search(first):
                continue

        classified[category].append((blob_hash, len(data), data))

    total = sum(len(v) for v in classified.values())
    print(f"[i] 发现 {total} 个候选 blob, {len(classified)} 个类别")
    for cat, items in sorted(classified.items()):
        print(f"    {cat}: {len(items)}")

    if args.dry_run:
        return

    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"[i] 输出: {out_dir}")

    summary_lines = ["# Git Lost-Found 救援索引", ""]
    summary_lines.append(f"| 类别 | 候选数 | 总大小 |")
    summary_lines.append("|---|---|---|")
    total_size = 0
    for cat, items in sorted(classified.items()):
        sz = sum(s for _, s, _ in items) if items else 0
        total_size += sz
        summary_lines.append(f"| {cat} | {len(items)} | {sz:,}B |")

    summary_lines.append("")
    summary_lines.append(f"**总计**: {total} blob, {total_size:,}B")
    summary_lines.append("")

    for cat, items in sorted(classified.items()):
        cat_dir = out_dir / cat
        cat_dir.mkdir(parents=True, exist_ok=True)

        items_sorted = sorted(items, key=lambda x: -x[1])  # 大在前
        head_data = git_head_version("", repo_root)  # empty — won't match, but avoids crash

        cat_lines = [f"# {cat} 救援候选", ""]
        cat_lines.append(f"| # | hash | 大小 | 半角\" | 全角\" | 首行预览 |")
        cat_lines.append("|---|---|---|---|---|---|")

        for idx, (h, size, data) in enumerate(items_sorted, 1):
            short = h[:12]
            out_name = f"cand_{idx:02d}_{short}.bin"
            try:
                text = data.decode("utf-8")
                first_line = text.split("\n")[0][:60]
                ext = ".md" if cat == "heading_md" else ".txt"
                out_name = f"cand_{idx:02d}_{short}{ext}"
                (cat_dir / out_name).write_text(text, encoding="utf-8")
                q = count_quotes(text)
                cat_lines.append(
                    f"| {idx} | `{short}` | {size:,} | {q['half']} | "
                    f"{q['full_left']}/{q['full_right']} | {first_line} |"
                )
            except UnicodeDecodeError:
                (cat_dir / out_name).write_bytes(data)
                cat_lines.append(
                    f"| {idx} | `{short}` | {size:,} | - | - | (binary) |"
                )

        (cat_dir / "_SUMMARY.md").write_text("\n".join(cat_lines), encoding="utf-8")
        summary_lines.append("")
        summary_lines.append(f"## {cat} ({len(items)} blob)")
        summary_lines.append(f"见 `{cat}/_SUMMARY.md`")

    (out_dir / "_INDEX.md").write_text("\n".join(summary_lines), encoding="utf-8")
    print(f"[✓] 救援完成, 索引: {out_dir / '_INDEX.md'}")


if __name__ == "__main__":
    main()
