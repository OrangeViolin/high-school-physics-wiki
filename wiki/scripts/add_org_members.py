#!/usr/bin/env python3
"""
为所有 type: organization 页面添加"曾有成员" Semantic Query 小节。

在"发表文献"节（如果存在）之后或"参见"节之前插入。
```
::: query
type: person
affiliation: <机构名称>
display: table
fields: [label, aliases, field, era]
field_labels: {label: 姓名, aliases: 英文名, field: 领域, era: 活跃年代}
title: <机构名称>的成员
:::
```

用法:
  python3 wiki/scripts/add_org_members.py
  python3 wiki/scripts/add_org_members.py --dry-run
"""
from __future__ import annotations
import re, sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
PAGES_DIR = PROJECT_ROOT / "site" / "wiki" / "pages"

DRY_RUN = "--dry-run" in sys.argv


def get_frontmatter_field(text: str, field: str) -> str | None:
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.DOTALL)
    if not m:
        return None
    fm = m.group(1)
    m2 = re.search(rf"^{field}:\s*\"?(.*?)\"?\s*$", fm, re.MULTILINE)
    if m2:
        return m2.group(1).strip()
    return None


def add_members_section(filepath: Path) -> bool:
    text = filepath.read_text(encoding="utf-8")

    ptype = get_frontmatter_field(text, "type")
    if ptype != "organization":
        return False

    label = get_frontmatter_field(text, "label")
    pid = get_frontmatter_field(text, "id")
    org_name = label or pid or filepath.stem

    # 跳过已有"曾有成员"节的
    if re.search(r"^##\s+曾有成员", text, re.MULTILINE):
        return False

    query_block = f"""## 曾有成员

::: query
type: person
affiliation: {org_name}
display: table
fields: [label, aliases, field, era]
field_labels: {{label: 姓名, aliases: 英文名, field: 领域, era: 活跃年代}}
title: {org_name}的成员
:::

"""

    # 在 "发表文献" 之后插入，或在 "参见" 之前插入
    pubs = re.search(r"\n##\s+发表文献\n", text)
    if pubs:
        # 找到发表文献节的结束（下一个 ## 或文件尾）
        section_end = re.search(r"\n##\s+", text[pubs.end():])
        if section_end:
            pos = pubs.end() + section_end.start()
        else:
            pos = len(text)
        text = text[:pos] + "\n" + query_block + text[pos:]
    else:
        # 没有"发表文献"节，在"参见"前插入
        see_also = re.search(r"\n##\s+参见\n", text)
        if see_also:
            pos = see_also.start() + 1
            text = text[:pos] + "\n" + query_block + text[pos:]
        else:
            # 追加到末尾
            text = text.rstrip() + "\n\n" + query_block

    filepath.write_text(text, encoding="utf-8")
    return True


def main():
    modified = []
    for md_file in sorted(PAGES_DIR.rglob("*.md")):
        text = md_file.read_text(encoding="utf-8")
        ptype = get_frontmatter_field(text, "type")
        if ptype != "organization":
            continue
        pid = get_frontmatter_field(text, "id") or md_file.stem
        if re.search(r"^##\s+曾有成员", text, re.MULTILINE):
            print(f"  ⏭ {pid} — 已有曾有成员节")
            continue
        if DRY_RUN:
            label = get_frontmatter_field(text, "label")
            print(f"  📄 {pid} ({label}) — 待添加")
            modified.append(pid)
            continue
        if add_members_section(md_file):
            print(f"  ✓ {pid}")
            modified.append(pid)

    print(f"\n=== 完成: {len(modified)} 个页面 {'(DRY RUN)' if DRY_RUN else '已修改'} ===")


if __name__ == "__main__":
    main()
