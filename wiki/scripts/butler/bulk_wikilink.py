#!/usr/bin/env python3
"""
bulk_wikilink.py — 为所有非章节页面自动添加 [[wikilink]]。

数据依赖:
  reads: docs/wiki/pages/*.md（含分桶子目录）— 所有非章节页面
  reads: docs/wiki/pages.json — 词条标签/别名注册表
  writes: docs/wiki/pages/*.md（原地修改，绕过 edit_page.py 直写）
  known-issue: 直写 path.write_text() 不触发 record_revision，
               须在脚本运行后手动补录（见 BLK3 写入铁律）。
               长期方向：替换为调用 edit_page.py。

对每个实体页面，扫描正文，将已知词条标签/别名（来自 pages.json）
包裹为 [[wikilinks]]。

规则：
  - 保留 frontmatter、blockquote、标题、已有 [[wikilinks]]
  - 最长匹配优先，避免部分重叠
  - 不自链（不从页面链接到自身标签）
  - 不链接单字符词条（len < 2）
  - 跳过 "## 参见" / "## 相关词条" 之后的内容

分桶约束：
  - 从 pages.json 的 pages 键取 slug 列表，通过 page_utils.find_page_file()
    查找实际路径（兼容平铺和分桶两种结构），而非拼接 PAGES / f"{slug}.md"。
  - 写入时原地修改 find_page_file() 返回的路径。

用法：
    python3 wiki/scripts/butler/bulk_wikilink.py [--dry-run] [--limit N]
"""

import json, os, re, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from page_utils import get_wiki_root, get_pages, get_registry, find_page_file

_MEMEX = Path(__file__).resolve().parents[3]
WIKI_ROOT = get_wiki_root()
PAGES = get_pages(WIKI_ROOT)
REG_PATH = get_registry(WIKI_ROOT)


# ── 1. 加载注册表 ──────────────────────────────────────────────────
data = json.loads(REG_PATH.read_text(encoding="utf-8"))
all_pages = data["pages"]

# ── 2. 构建词条→slug 映射（排除章节页）──────────────────────────────
term_to_slug: dict[str, str] = {}
for slug, meta in all_pages.items():
    if meta.get("type") == "chapter":
        continue
    label = meta.get("label", slug)
    if len(label) >= 2:
        term_to_slug[label] = slug
    for alias in meta.get("aliases", []):
        if len(alias) >= 2 and alias not in term_to_slug:
            term_to_slug[alias] = slug

# ── 2b. 常见中文词黑名单（不自动链接）───────────────────────────────
# 来源1：local/deny_list.txt（人工维护，文件不存在时静默跳过）
# 来源2：data/scan_blacklist.txt（SCN28 自动维护，合并同步 RFC-memex-0047 方案A）
def _load_deny(path) -> list:
    if not path.exists():
        return []
    result = []
    for line in path.read_text(encoding="utf-8").splitlines():
        slug = line.split("|")[0].strip()  # 兼容 "slug | 日期 | 来源" 格式
        if slug and not slug.startswith("#"):
            result.append(slug)
    return result

for _deny in (_load_deny(WIKI_ROOT / "local" / "deny_list.txt") +
              _load_deny(WIKI_ROOT / "data" / "scan_blacklist.txt")):
    term_to_slug.pop(_deny, None)

terms = sorted(term_to_slug.keys(), key=len, reverse=True)

# ── 3. 编译正则 ────────────────────────────────────────────────────
if terms:
    LINK_PATTERN  = re.compile("|".join(re.escape(t) for t in terms))
else:
    LINK_PATTERN  = re.compile(r"(?!)")  # never matches

EXISTING_LINK = re.compile(r"\[\[([^\]]+)\]\]")
HEADING       = re.compile(r"^#{1,6}(?:\s|$)")
SEE_ALSO      = re.compile(r"^## (参见|相关词条)$")
FENCE_OPEN    = re.compile(r"^:::\s")   # ::: query/details/image 等语义块开头
FENCE_CLOSE   = re.compile(r"^:::$")    # fence 块结束


def _link_text(text: str, page_slug: str) -> str:
    """在无已有 wikilink 的文本段中添加链接。"""
    if not text.strip():
        return text
    parts = []
    last_end = 0
    for m in LINK_PATTERN.finditer(text):
        start, end = m.start(), m.end()
        if start > last_end:
            parts.append(text[last_end:start])
        matched = m.group(0)
        target  = term_to_slug.get(matched)
        if target and target != page_slug:
            parts.append(f"[[{matched}]]" if target == matched
                         else f"[[{target}|{matched}]]")
        else:
            parts.append(matched)
        last_end = end
    if last_end < len(text):
        parts.append(text[last_end:])
    return "".join(parts)


def _wikilink_line(line: str, page_slug: str) -> str:
    """保留已有 wikilinks，对其余部分添加链接。"""
    parts = []
    last_end = 0
    for m in EXISTING_LINK.finditer(line):
        before = line[last_end:m.start()]
        if before:
            parts.append(_link_text(before, page_slug))
        parts.append(m.group(0))
        last_end = m.end()
    after = line[last_end:]
    if after:
        parts.append(_link_text(after, page_slug))
    return "".join(parts)


def add_wikilinks(content: str, page_slug: str) -> tuple[str, bool]:
    """为页面正文添加 wikilinks，返回 (新内容, 是否有变化)。"""
    fm_match = re.match(r"^(---.*?---)\n", content, re.DOTALL)
    if not fm_match:
        return content, False

    body_start = fm_match.end()
    body  = content[body_start:]
    lines = body.split("\n")
    new_lines = []
    changed   = False
    in_see_also = False
    in_fence = False

    for line in lines:
        stripped = line.strip()

        # ── ::: fence 块内（::: query/details/image 等）───
        if FENCE_CLOSE.match(stripped) and in_fence:
            in_fence = False
            new_lines.append(line)
            continue
        if in_fence:
            new_lines.append(line)
            continue
        if FENCE_OPEN.match(stripped):
            in_fence = True
            new_lines.append(line)
            continue

        if SEE_ALSO.match(stripped):
            in_see_also = True
            new_lines.append(line)
            continue

        if in_see_also or stripped.startswith(">") or HEADING.match(line):
            new_lines.append(line)
            continue

        new_line = _wikilink_line(line, page_slug)
        if new_line != line:
            changed = True
        new_lines.append(new_line)

    if not changed:
        return content, False

    return content[:body_start] + "\n".join(new_lines), True


def main() -> None:
    dry_run = "--dry-run" in sys.argv
    limit   = None
    for i, arg in enumerate(sys.argv):
        if arg == "--limit" and i + 1 < len(sys.argv):
            limit = int(sys.argv[i + 1])

    slugs = [s for s, m in all_pages.items() if m.get("type") != "chapter"]
    if limit:
        slugs = slugs[:limit]

    print(f"[wikilink] {len(term_to_slug)} 个词条，处理 {len(slugs)} 个实体页面"
          f"{' (DRY RUN)' if dry_run else ''}…", file=sys.stderr)

    modified    = 0
    total_added = 0
    t0 = time.time()

    for slug in slugs:
        path = find_page_file(slug, PAGES)
        if not path:
            continue

        original    = path.read_text(encoding="utf-8")
        new_content, changed = add_wikilinks(original, slug)
        if not changed:
            continue

        old_count = len(EXISTING_LINK.findall(original))
        new_count = len(EXISTING_LINK.findall(new_content))
        added     = new_count - old_count
        if added <= 0:
            continue

        if not dry_run:
            path.write_text(new_content, encoding="utf-8")

        modified    += 1
        total_added += added

    elapsed = time.time() - t0
    print(f"[wikilink] 完成：{modified}/{len(slugs)} 页修改，"
          f"新增 {total_added} 个链接，{elapsed:.1f}s", file=sys.stderr)
    if dry_run:
        print(f"DRY-RUN: {modified} 页将新增 {total_added} 个 wikilinks")
    else:
        print(f"COMPLETED: {modified} 页已更新，新增 {total_added} 个 wikilinks")


if __name__ == "__main__":
    main()
