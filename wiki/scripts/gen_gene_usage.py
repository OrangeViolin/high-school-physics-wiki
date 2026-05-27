#!/usr/bin/env python3
"""
gen_gene_usage.py — 生成 skills/gene/_USAGE.md

统计每个基因在全项目中（.md / .py / .sh，排除自身、元文件及 summary 目录）
被引用的文件数量，按降序输出表格。

用法：
  python3 wiki/scripts/gen_gene_usage.py

输出直接写入 skills/gene/_USAGE.md。
"""
import re, subprocess, sys
from pathlib import Path

GENE_DIR = Path(__file__).resolve().parent.parent.parent / "skills" / "gene"
PROJECT_ROOT = GENE_DIR.parent.parent

EXCLUDE_STEMS = {"README", "_README", "_CHANGELOG", "_USAGE", "_KEYWORDS", "CHANGELOG"}


def get_group(path: Path) -> str:
    txt = path.read_text()
    if not txt.startswith("---"):
        return ""
    raw = txt.split("---", 2)[1]
    for line in raw.splitlines():
        if line.startswith(("group:", "groups:")):
            val = line.split(":", 1)[1].strip().lstrip("- ").strip()
            return val.split(",")[0].strip()
    return ""


def get_desc(path: Path) -> str:
    """从 frontmatter 或标题提取 ≤10 字的中文描述。"""
    txt = path.read_text()
    if txt.startswith("---"):
        raw = txt.split("---", 2)[1]
        for line in raw.splitlines():
            if line.startswith("description:"):
                val = line.split(":", 1)[1].strip().strip("\"'")
                # Truncate to 10 Chinese chars (count CJK as 1, ASCII as 0.5)
                return _truncate(val, 10)
    # Fallback: first heading line after frontmatter
    body = txt.split("---", 2)[-1] if txt.startswith("---") else txt
    for line in body.splitlines():
        line = line.strip()
        if line.startswith("# "):
            title = line.lstrip("# ").strip()
            # Remove gene code prefix like "CHK5 genome-compliance — "
            if "—" in title:
                title = title.split("—", 1)[-1].strip()
            elif "—" not in title and "–" in title:
                title = title.split("–", 1)[-1].strip()
            return _truncate(title, 10)
    return ""


def _truncate(text: str, max_cjk: int) -> str:
    """截断到 max_cjk 个汉字，ASCII 不计。"""
    cjk = 0
    for i, ch in enumerate(text):
        if '一' <= ch <= '鿿':
            cjk += 1
            if cjk > max_cjk:
                return text[:i] + "…"
    return text


def main():
    genes = sorted(
        g for g in GENE_DIR.glob("*.md") if g.stem not in EXCLUDE_STEMS
    )
    results: list[tuple[int, str, str, str]] = []

    for g in genes:
        gid = g.stem
        cmd = [
            "grep", "-rl", gid,
            str(PROJECT_ROOT),
            "--include=*.md", "--include=*.py", "--include=*.sh",
        ]
        cp = subprocess.run(cmd, capture_output=True, text=True)
        files = [f for f in cp.stdout.splitlines() if f]
        # Exclude own file and gene meta files
        n = 0
        for f in files:
            if "/.git/" in f:
                continue
            p = Path(f).resolve()
            # Skip the gene's own file
            if p == g.resolve():
                continue
            # Skip gene meta files
            if p.parent == GENE_DIR and p.stem in EXCLUDE_STEMS:
                continue
            # Skip all README files project-wide
            if re.search(r'README', p.stem, re.IGNORECASE):
                continue
            # Skip root CHANGELOG.md (project-level log, same nature as _CHANGELOG)
            if p == (PROJECT_ROOT / "CHANGELOG.md").resolve():
                continue
            # Skip gene summary files (gene catalogs, not real references)
            if p.parent == (GENE_DIR / "summary"):
                continue
            n += 1
        grp = get_group(g)
        desc = get_desc(g)
        results.append((n, gid, grp, desc))

    results.sort(key=lambda x: (-x[0], x[1]))

    date = subprocess.run(
        ["date", "+%Y-%m-%d"], capture_output=True, text=True
    ).stdout.strip()

    lines = [
        "---",
        "id: _USAGE",
        "description: Gene 引用次数索引，按全项目引用文件数降序排列",
        "---",
        "",
        "# Gene Usage Index",
        "",
        "按基因在本项目中（`.md` / `.py` / `.sh`，排除自身/元文件/summary目录）被引用的文件数量降序排列。",
        "",
        "引用数 = 项目内直接引用该基因 ID 的文件个数。",
        "仅统计完整 ID 匹配（如 `CHK5-genome-compliance`），避免三字母前缀误报。",
        "",
        f"共 {len(results)} 个基因（统计日期：{date}）",
        "",
        "自动生成脚本：`wiki/scripts/gen_gene_usage.py`",
        "需更新时执行 `python3 wiki/scripts/gen_gene_usage.py` 即可。",
        "",
        "| # | 引用文件数 | 分组 | 基因 ID | 描述 |",
        "|---|-----------|------|---------|------|",
    ]
    for i, (n, gid, grp, desc) in enumerate(results, 1):
        lines.append(f"| {i} | {n} | {grp} | {gid} | {desc} |")
    lines.append("")

    out = GENE_DIR / "_USAGE.md"
    out.write_text("\n".join(lines) + "\n")
    print(f"Written: {out} ({len(results)} genes)")


if __name__ == "__main__":
    main()
