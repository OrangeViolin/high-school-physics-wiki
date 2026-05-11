#!/usr/bin/env python3
"""扫描所有页面，检查 frontmatter 中缺少 type 字段的页面，推断其类型并生成报告。

ai-history 类型体系：
  person / system / concept / theory / event / organization / era / overview / list / chapter

用法:
    python3 wiki/scripts/scan_missing_type.py wiki/public/pages
    python3 wiki/scripts/scan_missing_type.py wiki/public/pages --out wiki/logs/butler/missing_type_report.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---", re.DOTALL)


def parse_frontmatter(text: str) -> dict:
    m = FRONTMATTER_RE.match(text)
    if not m:
        return {}
    fm: dict = {}
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        key, _, val = line.partition(":")
        fm[key.strip()] = val.strip().strip("\"'")
    return fm


def infer_type(front: dict, pid: str) -> str | None:
    """根据 frontmatter 字段推断 ai-history 页面类型。"""
    # 人物：有生卒年、国籍、机构、职位等
    if any(front.get(f) for f in ('born', 'died', 'nationality', 'affiliation')):
        return 'person'

    # 系统/程序：有版本、开发者等字段
    if any(front.get(f) for f in ('developer', 'version', 'release_year')):
        return 'system'

    # 组织：有成立年、总部等
    if any(front.get(f) for f in ('founded', 'headquarters', 'founder')):
        return 'organization'

    # 事件：有日期、地点等
    if any(front.get(f) for f in ('date', 'location', 'participants')):
        return 'event'

    # 时代：有时间范围
    if any(front.get(f) for f in ('start_year', 'end_year')):
        return 'era'

    # 理论：包含「理论」「定律」「假说」关键词的 description
    desc = front.get('description', '')
    if re.search(r'理论|定律|假说|原理|法则', desc):
        return 'theory'

    # 章节：ID 模式
    if re.match(r'^第\d+[章版前]', pid):
        return 'chapter'

    # 综述/列表页
    if re.match(r'^(目录|参考文献|人名对照|About)', pid):
        return 'overview'

    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pages_root", help="wiki/public/pages 目录路径")
    ap.add_argument("--out", default="wiki/logs/butler/missing_type_report.json",
                    help="报告输出路径")
    args = ap.parse_args()

    root = Path(args.pages_root)
    if not root.is_dir():
        print(f"[error] 不是目录: {root}", file=sys.stderr)
        sys.exit(1)

    results = []
    total_with_type = 0
    missing = 0

    for md_file in sorted(root.rglob("*.md")):
        text = md_file.read_text(encoding="utf-8")
        m = FRONTMATTER_RE.match(text)
        if not m:
            continue
        front = parse_frontmatter(text)
        pid = md_file.stem

        if "type" in front:
            total_with_type += 1
            continue

        missing += 1
        inferred = infer_type(front, pid)

        rec = {
            "id": pid,
            "front_keys": list(front.keys()),
            "inferred_type": inferred,
            "description": front.get("description", "")[:80],
        }
        results.append(rec)

        if inferred:
            print(f"[suggest] {pid:<30s} → {inferred}  (fields: {list(front.keys())})")
        else:
            print(f"[unclear] {pid:<30s}  无法推断  (fields: {list(front.keys())})")

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    type_counts: dict[str, int] = {}
    for r in results:
        t = r["inferred_type"] or "unclear"
        type_counts[t] = type_counts.get(t, 0) + 1

    report = {
        "generated": datetime.now().isoformat(),
        "total_pages": total_with_type + missing,
        "missing_type": missing,
        "by_inferred_type": type_counts,
        "pages": results,
    }
    out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"\n报告已写入 {out_path}")
    print(f"总页面: {total_with_type + missing}，缺 type: {missing}")
    print(f"推断汇总: {json.dumps(type_counts, ensure_ascii=False)}")


if __name__ == "__main__":
    main()
