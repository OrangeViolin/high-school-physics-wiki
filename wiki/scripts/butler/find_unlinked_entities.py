#!/usr/bin/env python3
"""
find_unlinked_entities.py — 扫描 wiki 页面正文，找出现了实体名但未加 [[]] 的位置。

输出：哪些页面含有最多"未链接实体"，优先处理高频实体、高质量页面。

用法:
    python3 wiki/scripts/butler/find_unlinked_entities.py
    python3 wiki/scripts/butler/find_unlinked_entities.py --max-pages 10 --max-entities 5
    python3 wiki/scripts/butler/find_unlinked_entities.py --write-queue   # 写入 housekeeping_queue.md
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from page_utils import get_wiki_root, get_pages, get_registry, get_logs_butler

WIKI_ROOT  = get_wiki_root()
PAGES_DIR  = get_pages(WIKI_ROOT)
PAGES_JSON = get_registry(WIKI_ROOT)
QUEUE_FILE = get_logs_butler(WIKI_ROOT) / "housekeeping_queue.md"

# 只把这些类型的页面当作"实体"候选
ENTITY_TYPES = {"person", "concept", "system", "theory", "organization", "event"}

# 名字长度限制
MIN_NAME_LEN = 2
MAX_NAME_LEN = 12

# 质量权重：优先扫描这些质量的页面（作为"被扫描的宿主页"）
HOST_PRIORITY = {"featured": 3, "standard": 2, "basic": 1, "stub": 0}

# CJK 表意文字范围 U+4E00-U+9FFF + U+3400-U+4DBF
_CJK_CHARS: frozenset[str] = frozenset(
    chr(cp) for cp in range(0x4E00, 0x9FFF + 1)
) | frozenset(chr(cp) for cp in range(0x3400, 0x4DBF + 1))
_NAME_SEP: frozenset[str] = frozenset("·‧•・")


def strip_frontmatter(text: str) -> str:
    if text.startswith("---"):
        end = text.find("---", 3)
        return text[end + 3:] if end > 0 else text
    return text


def remove_wikilinks(text: str) -> str:
    text = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", text)
    text = re.sub(r"\[\[([^\]]+)\]\]", r"\1", text)
    return text


def build_entity_index(pages_data: dict) -> dict[str, dict]:
    entities = {}
    for name, info in pages_data["pages"].items():
        if info.get("type") not in ENTITY_TYPES:
            continue
        if not (MIN_NAME_LEN <= len(name) <= MAX_NAME_LEN):
            continue
        if name[0].isdigit():
            continue
        entities[name] = info
    return entities


def _is_english_word_boundary(body: str, pos: int) -> bool:
    """检查 body[pos] 是否处于英文单词边界。"""
    if pos <= 0 or pos >= len(body):
        return True
    prev_char = body[pos - 1]
    next_char = body[pos]
    prev_is_letter = prev_char.isascii() and prev_char.isalpha()
    next_is_letter = next_char.isascii() and next_char.isalpha()
    return prev_is_letter != next_is_letter or not (prev_is_letter and next_is_letter)


def _is_cjk_boundary(body: str, start: int, end: int) -> bool:
    """检查 CJK 名是否被其他 CJK/分隔符包围（即作为更长词/人名的一部分）。"""
    if start > 0:
        prev = body[start - 1]
        if prev in _CJK_CHARS:
            return False
        if prev in _NAME_SEP and start >= 2:
            before_prev = body[start - 2]
            if before_prev in _CJK_CHARS:
                return False
    if end < len(body):
        nxt = body[end]
        if nxt in _CJK_CHARS:
            return False
        if nxt in _NAME_SEP and end + 1 < len(body):
            after_nxt = body[end + 1]
            if after_nxt in _CJK_CHARS:
                return False
    return True


def count_unlinked(body: str, entity_names: list[str], page_name: str,
                   entity_set: set[str]) -> list[tuple[str, int]]:
    results = []
    for name in entity_names:
        if name == page_name:
            continue
        if (f"[[{name}]]" in body or f"[[{name}|" in body or f"|{name}]]" in body):
            continue

        count = 0
        for m in re.finditer(re.escape(name), body):
            start, end = m.start(), m.end()
            before = body[max(0, start - 2):start]
            if "[[" in before:
                continue

            # 子串检查：若 name 是另一个实体的子串则跳过
            is_substring = False
            for extra_len in range(1, 4):
                if body[start:end + extra_len] in entity_set:
                    is_substring = True
                    break
            if not is_substring:
                for prefix_len in range(1, 3):
                    if body[max(0, start - prefix_len):end] in entity_set:
                        is_substring = True
                        break
            if is_substring:
                continue

            # 英文名：检查单词边界（防止 "intel" 匹配 "Intelligence"）
            if name[0].isascii() and name[0].isalpha():
                if not _is_english_word_boundary(body, start):
                    continue
                if not _is_english_word_boundary(body, end):
                    continue

            # CJK 名：检查不被其他 CJK 字符包围（防止 "艾伦" 匹配 "保罗·艾伦"）
            if '一' <= name[0] <= '鿿':
                if not _is_cjk_boundary(body, start, end):
                    continue

            count += 1

        if count > 0:
            results.append((name, count))

    results.sort(key=lambda x: -x[1])
    return results


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--max-pages", type=int, default=8)
    ap.add_argument("--max-entities", type=int, default=5)
    ap.add_argument("--host-types", nargs="+",
                    default=list(ENTITY_TYPES) + ["chapter", "overview"],
                    help="宿主页类型（被扫描的页面类型）")
    ap.add_argument("--write-queue", action="store_true",
                    help="将结果追加写入 housekeeping_queue.md")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if not PAGES_JSON.exists():
        print(f"✗ {PAGES_JSON} 不存在", file=sys.stderr)
        return 1

    pages_data = json.loads(PAGES_JSON.read_text(encoding="utf-8"))
    entity_index = build_entity_index(pages_data)

    if not entity_index:
        print("✓ 暂无实体页面可用于链接检测（entity 类型页面数为 0）")
        return 0

    entity_set_all = set(entity_index.keys())
    entity_names_filtered = [
        name for name, info in entity_index.items()
        if info.get("quality") not in ("stub",)
    ]

    host_pages = []
    for md_file in sorted(PAGES_DIR.rglob("*.md")):
        name = md_file.stem
        info = pages_data["pages"].get(name, {})
        ptype = info.get("type", "")
        quality = info.get("quality", "basic")
        if ptype not in args.host_types:
            continue
        priority = HOST_PRIORITY.get(quality, 1)
        host_pages.append((priority, name, md_file, info))

    host_pages.sort(key=lambda x: -x[0])

    today = date.today().isoformat()
    found: list[tuple[str, list[tuple[str, int]], str]] = []

    for priority, name, md_file, info in host_pages:
        if len(found) >= args.max_pages * 3:
            break
        try:
            raw = md_file.read_text(encoding="utf-8")
        except Exception:
            continue

        body = strip_frontmatter(raw)
        body = re.sub(r"```.*?```", "", body, flags=re.DOTALL)
        body = re.sub(r"^>.*$", "", body, flags=re.MULTILINE)

        unlinked = count_unlinked(body, entity_names_filtered, name, entity_set_all)
        if not unlinked:
            continue

        quality = info.get("quality", "basic")
        found.append((name, unlinked[: args.max_entities], quality))

    found.sort(key=lambda x: -max(cnt for _, cnt in x[1]))
    found = found[: args.max_pages]

    if not found:
        print("✓ 未发现需要链接化的实体（或所有高频实体已链接）")
        return 0

    print(f"# H2 词汇链接化候选（{today}）\n")
    queue_lines = []
    for page_name, entities, quality in found:
        desc_parts = [f"「{e}」×{c}" for e, c in entities]
        desc = "，".join(desc_parts)
        line = (
            f"- [ ] **H2** | [[{page_name}]] | "
            f"正文含未链实体：{desc} "
            f"（quality={quality}）→ 发现: {today} find_unlinked_entities"
        )
        print(line)
        queue_lines.append(line)

    print(f"\n共发现 {len(found)} 个宿主页需要链接化处理。", file=sys.stderr)

    if args.write_queue and not args.dry_run:
        queue_text = QUEUE_FILE.read_text(encoding="utf-8") if QUEUE_FILE.exists() else ""
        p1_match = re.search(r"^## P1", queue_text, re.MULTILINE)
        if p1_match:
            insert_pos = queue_text.find("\n", p1_match.start()) + 1
            new_block = "\n".join(queue_lines) + "\n"
            queue_text = queue_text[:insert_pos] + new_block + queue_text[insert_pos:]
        else:
            queue_text += "\n## P1（H2 链接化 自动扫描）\n\n" + "\n".join(queue_lines) + "\n"
        QUEUE_FILE.write_text(queue_text, encoding="utf-8")
        print(f"✓ 已写入 {QUEUE_FILE.name}（{len(queue_lines)} 条）", file=sys.stderr)

    return 0


if __name__ == "__main__":
    sys.exit(main())
