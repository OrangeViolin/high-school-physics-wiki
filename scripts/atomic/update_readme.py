#!/usr/bin/env python3
"""Update README.md: replace '本项目' with 'scope', add RCH8, fix counts."""
import re
from pathlib import Path

ATOMIC_DIR = Path(__file__).resolve().parent.parent.parent / "skills" / "atomic"
README_PATH = ATOMIC_DIR / "README.md"

# ── 1. Build scope_map from all atomic files ──
scope_map = {}
for f in sorted(ATOMIC_DIR.glob("*.md")):
    if f.name == "README.md":
        continue
    content = f.read_text(encoding="utf-8")
    m = re.search(r"^scope:\s*(\S+)", content, re.MULTILINE)
    if m:
        scope_map[f.stem] = m.group(1)

# ── 2. Read current README ──
text = README_PATH.read_text(encoding="utf-8")
lines = text.split("\n")

# ── 3. Process each line ──
output = []
i = 0
in_project_section = False

while i < len(lines):
    line = lines[i]

    # Detect section header
    if line.startswith("### "):
        in_project_section = False

    # Detect "本项目" table header → change to "scope"
    if line.strip() == "| 文件 | WU | 说明 | 本项目 |":
        in_project_section = True
        output.append("| 文件 | WU | 说明 | scope |")
        i += 1
        if i < len(lines) and lines[i].startswith("|---"):
            output.append("|------|-----|------|-------|")
        i += 1
        continue

    # Already correct "scope" sections — pass through, turn off our mode
    if line.strip() == "| 文件 | WU | 说明 | scope |":
        in_project_section = False
        output.append(line)
        i += 1
        if i < len(lines) and lines[i].startswith("|---"):
            output.append(lines[i])
        i += 1
        continue

    # Data rows in "本项目" sections: replace ✅/❌/⚠️ with actual scope
    if in_project_section and line.startswith("|"):
        cols = [c.strip() for c in line.split("|")[1:-1]]
        if len(cols) >= 4:
            slug = cols[0].strip()
            wu = cols[1].strip()
            desc = cols[2].strip()
            new_scope = scope_map.get(slug, cols[3].strip())
            output.append(f"| {slug} | {wu} | {desc} | {new_scope} |")
        else:
            output.append(line)
        i += 1
        continue

    # Fix RCH count in prefix table
    if re.match(r'^\| RCH \|.*\| 7 \|', line):
        line = re.sub(r'\| 7 \|', '| 8 |', line)

    output.append(line)
    i += 1

result = "\n".join(output)

# ── 4. Add RCH8 row after RCH7 ──
if "RCH8-chapter-overview" not in result:
    rch8 = "| RCH8-chapter-overview | 60 | 章节概览表建设——篇章类型/时段/主角/核心主题/关键事件/段落数/字数等元数据 | classical-chinese |"
    result = re.sub(
        r"(\| RCH7-reading-guide-build \| 80 \| [^|]+ \| \w+ \|)\n",
        r"\1\n" + rch8 + "\n",
        result
    )

# ── 5. Remove duplicate PRE3 row (keep first) ──
seen_pre3 = False
def dedup_pre3(m):
    global seen_pre3
    if not seen_pre3:
        seen_pre3 = True
        return m.group(0)
    return ""
seen_pre3 = False
result = re.sub(r"\| PRE3-entity-count-aggregate \| 30 \| [^|]+ \| \w+ \|\n", dedup_pre3, result)

# ── 6. Write ──
README_PATH.write_text(result, encoding="utf-8")
print("Done!")
print(f"  RCH8 present: {'RCH8-chapter-overview' in result}")
pre3_count = result.count("PRE3-entity-count-aggregate")
print(f"  PRE3 count: {pre3_count} (should be 1)")
remaining = len(re.findall(r"\| 文件 \| WU \| 说明 \| 本项目 \|", result))
print(f"  '本项目' headers remaining: {remaining} (should be 0)")
