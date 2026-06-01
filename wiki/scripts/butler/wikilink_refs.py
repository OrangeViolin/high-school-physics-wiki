#!/usr/bin/env python3
"""
wikilink_refs.py — 为各章参考文献指南中的已有页面添加 wikilink

识别参考文献中提及的人物/概念名，若已有对应 wiki 页面则添加 [[链接]]。
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from page_utils import get_wiki_root, get_pages

WIKI_ROOT = get_wiki_root()
_SCRIPTS_DIR = Path(__file__).resolve().parents[1]
PAGES_DIR = get_pages(WIKI_ROOT)
EDIT_PAGE = _SCRIPTS_DIR / "edit_page.py"

# 匹配参考文献指南标题行
REF_HEADING_RE = re.compile(r'^### 参考文献指南\s*$', re.MULTILINE)

# 匹配 wikilink [[...]] 或 [[...|...]]
WIKILINK_RE = re.compile(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]')

# 匹配引用标记（英文引文标记如 [Boden, 2008] 等不应被链接）
# 为避免误匹配，匹配中日韩统一表意文字
CJK_RE = re.compile(r'[一-鿿]')

# 黑名单：常见中文词或短语，不应作为 wikilink 名称
BLOCKED_WORDS = frozenset({
    "复杂", "目录", "参考文献", "入门", "导论", "指南", "概论",
    "原理", "简介", "基础", "教程", "手册", "丛书", "系列",
})


def load_page_names() -> dict[str, str]:
    """加载所有 wiki 页面的中文名变体 -> page_id 映射。

    只保留无歧义映射：同一名称只能对应一个非消歧页面。
    """
    # name -> set of (page_id, is_disambig)
    raw: dict[str, set[tuple[str, bool]]] = {}

    for f in sorted(PAGES_DIR.rglob("*.md")):
        content = f.read_text(encoding="utf-8")
        m_id = re.search(r'^id:\s*(.+)', content, re.MULTILINE)
        m_type = re.search(r'^type:\s*(.+)', content, re.MULTILINE)
        m_label = re.search(r'^label:\s*(.+)', content, re.MULTILINE)
        m_aliases = re.search(r'^aliases:\s*\[(.*?)\]', content, re.MULTILINE)

        id_ = m_id.group(1).strip() if m_id else f.stem
        type_ = m_type.group(1).strip() if m_type else ''
        label = m_label.group(1).strip().strip('"') if m_label else id_
        is_disambig = '消歧' in (label + id_)

        names = set()
        if CJK_RE.search(id_):
            names.add(id_)
        if CJK_RE.search(label):
            names.add(label)
        if m_aliases:
            for a in m_aliases.group(1).split(','):
                a = a.strip().strip('"[] ')
                if a and CJK_RE.search(a):
                    names.add(a)

        for n in names:
            if len(n) >= 2:
                raw.setdefault(n, set()).add((id_, is_disambig))

    # 过滤：只保留映射到唯一非消歧页面的名称
    name_map: dict[str, str] = {}
    for name, targets in raw.items():
        non_disambig = {(pid, d) for pid, d in targets if not d}
        if len(non_disambig) == 1:
            name_map[name] = next(iter(non_disambig))[0]

    return name_map


def is_inside_wikilink(text: str, pos: int) -> bool:
    """检查位置 pos 是否在某个 [[...]] 之内。"""
    before = text[:pos]
    # 从右向左找最近的 [[ 和 ]]
    last_open = before.rfind("[[")

    if last_open == -1:
        # 检查是否在 [[ 中（左括号在正匹配的位置）
        if text[pos:pos+2] == "[[":
            return False
        # 检查前面是否有未闭合的 [[
        # 同时也检查 ]] 的配对情况
        open_count = before.count("[[")
        close_count = before.count("]]")
        if open_count == close_count:
            return False
        # 如果 open > close，说明我们在一对 unclosed [[ 中
        return open_count > close_count

    # 有 [[ ... ]] 检查
    open_count = before.count("[[")
    close_count = before.count("]]")

    # 最简单的情况：open == close -> 不在 wikilink 中
    # open > close -> 可能在一个未闭合的 [[ 中
    return open_count > close_count


def add_wikilinks(text: str, name_map: dict[str, str]) -> str:
    """在文本中为已知页面名称添加 [[wikilink]]。"""
    # 按长度降序排列（最长匹配优先）
    sorted_names = sorted(name_map.keys(), key=len, reverse=True)
    # 只保留长度 >= 2 的
    sorted_names = [n for n in sorted_names if len(n) >= 2]

    # 一次扫描替换：对每个位置，尝试匹配最长的已知名称
    result = []
    i = 0
    while i < len(text):
        # 跳过已有的 wikilink
        if text[i:i+2] == "[[":
            end = text.find("]]", i)
            if end != -1:
                result.append(text[i:end+2])
                i = end + 2
                continue
            else:
                result.append(text[i])
                i += 1
                continue

        # 跳过 ]]
        if text[i:i+2] == "]]":
            result.append(text[i:i+2])
            i += 2
            continue

        # 找最长匹配的名称
        matched = False
        for name in sorted_names:
            if name in BLOCKED_WORDS:
                continue
            if text[i:i+len(name)] == name:
                # 边界检查：避免部分匹配更大词
                if (i > 0
                        and CJK_RE.match(text[i-1])
                        and text[i-1] + name in name_map):
                    continue
                next_pos = i + len(name)
                if (next_pos < len(text)
                        and CJK_RE.match(text[next_pos])
                        and name + text[next_pos] in name_map):
                    continue

                result.append(f"[[{name}]]")
                i += len(name)
                matched = True
                break

        if not matched:
            result.append(text[i])
            i += 1

    return "".join(result)


def process_chapter(chapter_path: Path, name_map: dict[str, str],
                    fix: bool = False, dry_run: bool = False) -> list[dict]:
    """处理单章参考文献指南。"""
    content = chapter_path.read_text(encoding="utf-8")
    slug = chapter_path.stem

    # 找到参考文献指南
    m = REF_HEADING_RE.search(content)
    if not m:
        return []

    ref_start = m.end()
    ref_text = content[ref_start:]

    # 计算参考文献部分的原始行号
    ref_line = content[:ref_start].count("\n") + 1

    # 找出所有已存在的 wikilink
    existing_links = set()
    for wl in WIKILINK_RE.finditer(ref_text):
        existing_links.add(wl.group(1))

    # 找出应该添加链接但尚未添加的名称
    changes = []
    for name, page_id in sorted(name_map.items(), key=lambda x: -len(x[0])):
        if len(name) < 2 or name in BLOCKED_WORDS:
            continue
        if name in existing_links:
            continue

        # 在 ref_text 中搜索 name
        pos = 0
        while True:
            pos = ref_text.find(name, pos)
            if pos == -1:
                break

            # 检查是否在已有 wikilink 内部
            if is_inside_wikilink(ref_text, pos):
                pos += 1
                continue

            # 边界检查：避免部分匹配更大词
            if (pos > 0
                    and CJK_RE.match(ref_text[pos-1])
                    and ref_text[pos-1] + name in name_map):
                pos += 1
                continue
            next_pos = pos + len(name)
            if (next_pos < len(ref_text)
                    and CJK_RE.match(ref_text[next_pos])
                    and name + ref_text[next_pos] in name_map):
                pos += 1
                continue

            changes.append({
                "name": name,
                "page_id": page_id,
                "pos_in_ref": pos,
            })
            pos += len(name)

    if not changes:
        return []

    # 应用替换
    new_ref = add_wikilinks(ref_text, {c["name"]: c["page_id"] for c in changes})
    new_content = content[:ref_start] + new_ref

    print(f"\n  {slug}: {len(changes)} 处可添加链接")
    for c in changes:
        print(f"    [[{c['name']}]] -> {c['page_id']}")

    if fix:
        _apply_fix(slug, content, new_content, changes, dry_run)

    return changes


def _apply_fix(slug: str, old_content: str, new_content: str,
               changes: list[dict], dry_run: bool):
    """通过 edit_page.py 写入修改。"""
    if dry_run:
        for c in changes:
            print(f"  [dry-run] {slug}: [[{c['name']}]]")
        return

    summaries = "; ".join(f"[[{c['name']}]]" for c in changes[:5])
    if len(changes) > 5:
        summaries += f" ... 共{len(changes)}处"

    result = subprocess.run(
        [sys.executable, str(EDIT_PAGE), slug, "-",
         "--summary", f"wikilink-refs: 参考文献添加{len(changes)}处链接 {summaries}",
         "--author", "butler",
         "--allow-citation-edit"],
        input=new_content,
        capture_output=True, text=True,
        cwd=WIKI_ROOT,
    )
    if result.returncode == 0:
        print(f"  ✓ {slug}: {len(changes)} 处已修改")
    else:
        err = result.stderr.strip()[:300]
        print(f"  ✗ edit_page 失败: {err}")


def scan_all(name_map: dict[str, str], fix: bool = False, dry_run: bool = False) -> int:
    """扫描所有章节。"""
    total = 0
    for md in sorted(PAGES_DIR.glob("第*.md"), key=lambda p: p.stem):
        changes = process_chapter(md, name_map, fix=fix, dry_run=dry_run)
        total += len(changes)
    # 也处理前言
    for md in PAGES_DIR.glob("*版前言.md"):
        changes = process_chapter(md, name_map, fix=fix, dry_run=dry_run)
        total += len(changes)
    # 处理 参考文献.md
    ref_page = PAGES_DIR / "参考文献.md"
    if ref_page.exists():
        changes = process_chapter(ref_page, name_map, fix=fix, dry_run=dry_run)
        total += len(changes)

    print(f"\n总计 {total} 处可添加链接")
    return total


def main():
    ap = argparse.ArgumentParser(description="参考文献 wikilink 添加工具")
    ap.add_argument("--slug", help="只处理指定页面")
    ap.add_argument("--scan", action="store_true", help="扫描所有章节")
    ap.add_argument("--fix", action="store_true", help="写入修改")
    ap.add_argument("--dry-run", "-n", action="store_true", help="预览")
    args = ap.parse_args()

    name_map = load_page_names()
    print(f"已加载 {len(name_map)} 个中文名称变体")

    if args.slug:
        page_path = PAGES_DIR / f"{args.slug}.md"
        if not page_path.exists():
            print(f"⚠ 页面不存在: {page_path}")
            sys.exit(1)
        print(f"\n处理 {args.slug}")
        process_chapter(page_path, name_map, fix=args.fix, dry_run=args.dry_run)

    elif args.scan:
        scan_all(name_map, fix=args.fix, dry_run=args.dry_run)

    else:
        ap.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
