#!/usr/bin/env python3
"""
scan_dash_density.py — 扫描 wiki 页面中破折号滥用和过长段落

从 HKP31-fix-dash-density 的扫描逻辑提取为独立 CLI 工具。

用法：
  python3 scripts/atomic/scan_dash_density.py                     # 批量扫描全库
  python3 scripts/atomic/scan_dash_density.py PAGE_ID             # 单页检查
  python3 scripts/atomic/scan_dash_density.py --min-dashes 3      # 调整阈值
  python3 scripts/atomic/scan_dash_density.py --json              # JSON 输出
"""

import argparse
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
if not (REPO_ROOT / "wiki").is_dir():
    for c in [Path.cwd(), Path.cwd().parent]:
        if (c / "wiki").is_dir():
            REPO_ROOT = c
            break

PAGES_DIR = REPO_ROOT / "wiki" / "public" / "pages"

EXCLUDE_SECTIONS = re.compile(
    r"^(> |#|\||```|---|\+ )", re.MULTILINE
)


def scan_page(filepath: Path) -> dict:
    """分析单页，返回破折号统计。"""
    text = filepath.read_text(encoding="utf-8")

    # 按空行分段落
    paras = re.split(r"\n\n+", text)

    prose_dashes = 0
    long_paras = 0
    para_details = []

    for para in paras:
        stripped = para.strip()
        # 跳过非 prose 块
        if not stripped or stripped.startswith((">", "#", "|", "```", "---", "+ ")):
            continue

        # 只统计 prose 中的破折号
        dashes = len(re.findall("——", para))
        prose_dashes += dashes

        length = len(stripped)
        if length > 150:
            long_paras += 1

        if dashes or length > 150:
            # 截取前 80 字作为上下文预览
            preview = stripped[:80].replace("\n", " ")
            para_details.append({
                "dashes": dashes,
                "length": length,
                "preview": preview + ("…" if len(stripped) > 80 else ""),
            })

    return {
        "file": filepath.name,
        "prose_dashes": prose_dashes,
        "long_paras": long_paras,
        "details": para_details,
    }


def main():
    parser = argparse.ArgumentParser(description="扫描破折号滥用和过长段落")
    parser.add_argument("page_id", nargs="?", help="页面 ID（不指定则批量扫描全库）")
    parser.add_argument("--min-dashes", type=int, default=2,
                        help="最小破折号数阈值（默认 2）")
    parser.add_argument("--min-long-paras", type=int, default=0,
                        help="最小长段落数阈值（默认 0）")
    parser.add_argument("--json", action="store_true", help="JSON 格式输出")
    parser.add_argument("--top", type=int, default=0,
                        help="只输出前 N 页（0=全部）")
    args = parser.parse_args()

    if args.page_id:
        # 单页模式
        fp = PAGES_DIR / f"{args.page_id}.md"
        if not fp.exists():
            # 模糊匹配
            candidates = list(PAGES_DIR.glob(f"{args.page_id}*.md"))
            if not candidates:
                print(f"✗ 未找到页面: {args.page_id}", file=sys.stderr)
                sys.exit(1)
            fp = candidates[0]

        result = scan_page(fp)
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return

        print(f"\n=== {result['file']} ===")
        print(f"prose 破折号: {result['prose_dashes']}")
        print(f"超长段落(>150字): {result['long_paras']}")
        if result["details"]:
            print()
            for d in result["details"]:
                marker = ""
                if d["dashes"] >= 3:
                    marker = " ⚠️"
                elif d["dashes"] >= 1:
                    marker = " △"
                print(f"  ——×{d['dashes']}  {d['length']}字{marker}")
                print(f"    {d['preview']}")
                print()
        return

    # 批量模式
    results = []
    for fp in sorted(PAGES_DIR.glob("*.md")):
        r = scan_page(fp)
        if r["prose_dashes"] >= args.min_dashes or r["long_paras"] >= args.min_long_paras:
            results.append(r)

    results.sort(key=lambda x: (x["prose_dashes"], x["long_paras"]), reverse=True)

    if args.top > 0:
        results = results[: args.top]

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return

    # 文本输出
    if not results:
        print("✓ 未发现违规页面（prose 破折号全部达标）")
        return

    total_dashes = sum(r["prose_dashes"] for r in results)
    total_long = sum(r["long_paras"] for r in results)
    print(f"\n发现 {len(results)} 页违规  (prose 破折号共计 {total_dashes}，超长段共计 {total_long})")
    print(f"{'破折号':>6}  {'长段':>4}  页面")
    print(f"{'------':>6}  {'----':>4}  ----")
    for r in results:
        marker = " ⚠️" if r["prose_dashes"] >= 5 else ""
        print(f"{r['prose_dashes']:>6}  {r['long_paras']:>4}  {r['file']}{marker}")


if __name__ == "__main__":
    main()
