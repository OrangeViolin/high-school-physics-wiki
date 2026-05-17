#!/usr/bin/env python3
"""Deduplicate and set `sources:` in all atomic file frontmatters.

Rule: if multiple projects, keep earliest chronologically.
Chronological order: shiji-kb < three-body < honglou < tongjian < ai-history < aima
"""
import re
from pathlib import Path

ATOMIC_DIR = Path(__file__).resolve().parent.parent.parent / "skills" / "atomic"

PRIORITY = {
    "shiji-kb": 1,
    "three-body": 2,
    "honglou": 3,
    "tongjian": 4,
    "ai-history": 5,
    "aima": 6,
}

SCOPE_TO_SOURCE = {
    "general": "shiji-kb",
    "classical-chinese": "shiji-kb",
    "literary-fiction": "three-body",
    "sci-fi": "three-body",
    "academic-text": "ai-history",
}

VALID_PROJECTS = set(PRIORITY.keys())

def pick_earliest(projects):
    """From a list of project names, pick the earliest by chronological order."""
    valid = [p for p in projects if p in PRIORITY]
    if not valid:
        return None
    valid.sort(key=lambda p: PRIORITY[p])
    return valid[0]

results = {"reduced": 0, "inferred": 0, "unchanged": 0, "weird": []}

for f in sorted(ATOMIC_DIR.glob("*.md")):
    if f.name == "README.md":
        continue
    content = f.read_text(encoding="utf-8")

    # Extract scope
    scope_m = re.search(r"^scope:\s*(\S+)", content, re.MULTILINE)
    scope = scope_m.group(1) if scope_m else ""

    # Extract current sources
    src_m = re.search(r"^sources:\s*(\[.*?\])", content, re.MULTILINE)
    had_sources = src_m is not None

    if src_m:
        raw_list = [s.strip() for s in src_m.group(1).strip("[]").split(",") if s.strip()]
    else:
        raw_list = []

    # Filter to valid projects only
    valid_list = [s for s in raw_list if s in VALID_PROJECTS]

    if len(valid_list) <= 1 and had_sources:
        # 0 or 1 valid project — already minimal, skip unless we need to infer
        if len(valid_list) == 0 and scope:
            # Had sources but no valid project — infer from scope
            if scope in SCOPE_TO_SOURCE:
                new_val = SCOPE_TO_SOURCE[scope]
                results["inferred"] += 1
            else:
                results["unchanged"] += 1
                continue
        else:
            results["unchanged"] += 1
            continue
    elif len(valid_list) >= 2:
        # Multiple valid projects — reduce to earliest
        new_val = pick_earliest(valid_list)
        results["reduced"] += 1
    elif not had_sources:
        # No sources field at all — infer from scope
        if scope in SCOPE_TO_SOURCE:
            new_val = SCOPE_TO_SOURCE[scope]
            results["inferred"] += 1
        else:
            results["unchanged"] += 1
            continue
    else:
        results["unchanged"] += 1
        continue

    # Write the new sources line
    new_sources_line = f"sources: [{new_val}]"

    if had_sources:
        # Replace existing sources line
        old_line = src_m.group(0)
        content = content.replace(old_line, new_sources_line, 1)
    else:
        # Insert sources after scope line or before end of frontmatter
        lines = content.split("\n")
        insert_at = None
        for i, line in enumerate(lines):
            if line.strip() == "---":
                if insert_at is not None:
                    insert_at = i
                    break
                else:
                    insert_at = i  # first ---, mark and continue
        if insert_at is not None:
            # Find scope line position
            for i, line in enumerate(lines):
                if line.startswith("scope:"):
                    lines.insert(i + 1, new_sources_line)
                    break
            else:
                # No scope line, insert before closing ---
                lines.insert(insert_at, new_sources_line)
        content = "\n".join(lines)

    f.write_text(content, encoding="utf-8")

print("Done!")
for k, v in results.items():
    print(f"  {k}: {v}")
