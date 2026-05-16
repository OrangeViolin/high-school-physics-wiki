#!/usr/bin/env python3
"""Add sources column to all README tables."""
import re
from pathlib import Path
from collections import Counter

ATOMIC_DIR = Path(__file__).resolve().parent.parent.parent / "skills" / "atomic"
README_PATH = ATOMIC_DIR / "README.md"

# ── 1. Build scope + sources map from all atomic files ──
info_map = {}
for f in sorted(ATOMIC_DIR.glob("*.md")):
    if f.name == "README.md":
        continue
    content = f.read_text(encoding="utf-8")
    scope_m = re.search(r"^scope:\s*(\S+)", content, re.MULTILINE)
    src_m = re.search(r"^sources:\s*(\[.*?\])", content, re.MULTILINE)
    scope = scope_m.group(1) if scope_m else ""
    sources = src_m.group(1) if src_m else ""
    info_map[f.stem] = (scope, sources)

# ── 2. Read current README ──
text = README_PATH.read_text(encoding="utf-8")
lines = text.split("\n")

# ── 3. Process each line ──
output = []
i = 0
in_table = False  # True when we're inside any action table

while i < len(lines):
    line = lines[i]

    # Detect section header
    if line.startswith("### "):
        in_table = False

    # Match table headers (scope, sources, or 本项目)
    # | 文件 | WU | 说明 | scope |
    # | 文件 | WU | 说明 | scope | sources |
    # | 文件 | WU | 说明 | 本项目 |
    header_match = re.match(r"^\| 文件 \| WU \| 说明 \| (scope|本项目) \|( sources \|)?$", line.strip())
    if header_match:
        in_table = True
        output.append("| 文件 | WU | 说明 | scope | sources |")
        i += 1
        if i < len(lines) and lines[i].startswith("|---"):
            output.append("|------|-----|------|-------|---------|")
        i += 1
        continue

    # Skip the old separator if we already output a new one
    if in_table and line.startswith("|---"):
        # We've already output the separator above; just skip
        i += 1
        continue

    # Data rows in tables
    if in_table and line.startswith("|"):
        cols = [c.strip() for c in line.split("|")[1:-1]]
        if len(cols) >= 4:
            slug = cols[0].strip()
            wu = cols[1].strip()
            desc = cols[2].strip()
            scope, sources = info_map.get(slug, (cols[3].strip() if len(cols) >= 4 else "", ""))
            output.append(f"| {slug} | {wu} | {desc} | {scope} | {sources} |")
        else:
            output.append(line)
        i += 1
        continue

    output.append(line)
    i += 1

# ── 4. Write ──
README_PATH.write_text("\n".join(output), encoding="utf-8")
print("Done! Sources column added.")

# Verify
text2 = README_PATH.read_text(encoding="utf-8")
# Count tables with correct header
scope_headers = len(re.findall(r"\| 文件 \| WU \| 说明 \| scope \| sources \|", text2))
print(f"Tables with 'scope | sources' header: {scope_headers}")
# Count remaining old-style headers
old_headers = len(re.findall(r"\| 文件 \| WU \| 说明 \| scope \|$", text2, re.MULTILINE))
print(f"Tables still missing sources column: {old_headers}")
