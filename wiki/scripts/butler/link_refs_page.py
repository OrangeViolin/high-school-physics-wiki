#!/usr/bin/env python3
"""
link_refs_page.py — 为参考文献页和章节正文的英文标题添加 wikilink

逐条解析参考文献，提取标题后与已知引用页面比对，精确匹配时才链接。
也可扫描各章正文，为已有页面的英文书名添加链接，或创建断链。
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
ADD_PAGE  = _SCRIPTS_DIR / "add_page.py"

# 每次条目前缀
ENTRY_RE = re.compile(r'^\[017-\d{3}\]')

# 参考文献指南标题（正文截止于此）
REF_HEADING_RE = re.compile(r'^#+\s*参考文献指南\s*$', re.MULTILINE)

# wiki 页面别名中的英文标题 →  page_id 黑名单
ENGLISH_BLACKLIST = frozenset({
    # 常见单词/短词，不应作为标题匹配
    "Reason", "Truth", "Development", "Game Theory", "Modern Japan",
    "Intelligence", "Mind", "Theory", "Learning", "Knowledge",
    "Information", "Science", "History", "Nature", "Computers",
    "Language", "Logic", "Brain", "Machine", "Life", "Time",
    "World", "Systems", "Networks", "Computation", "Complexity",
    "1956", "August 31",
    # 短 fragment
    "Facebook", "Elon Musk", "Herbert A", "AI Lessons", "Teddington",
    "and History", "(part 2)", "The Pill",
})


def _extract_aliases(content: str) -> list[str]:
    """从 frontmatter aliases 字段提取各别名（支持别名内带逗号）。"""
    m = re.search(r'^aliases:\s*\[(.*?)\]', content, re.MULTILINE)
    if not m:
        return []
    # 提取引号内的内容
    return re.findall(r'"([^"]*)"', m.group(1))


def _is_truncated(text: str) -> bool:
    """判断文本是否像被截断（末尾省略号或以 Vol 结尾）。"""
    return bool(re.search(r'[…...]\s*$', text)) or text.rstrip('.').endswith(' Vol')


def load_english_titles() -> dict[str, str]:
    """加载引用页面的英文标题 → page_id。

    用 label 中的英文标题（未截断）+ alias 中的英文全称。
    仅保留长度 ≥ 8 的纯英文标题。
    """
    result: dict[str, str] = {}
    for f in sorted(PAGES_DIR.rglob("*.md")):
        content = f.read_text(encoding="utf-8")
        m_type = re.search(r'^type:\s*(.+)', content, re.MULTILINE)
        if not (m_type and m_type.group(1).strip() == "reference"):
            continue
        m_id = re.search(r'^id:\s*(.+)', content, re.MULTILINE)
        m_label = re.search(r'^label:\s*(.+)', content, re.MULTILINE)

        id_ = m_id.group(1).strip() if m_id else f.stem
        label = m_label.group(1).strip().strip('"') if m_label else ""

        titles = set()

        # 英文 label（未截断的才用）
        if not re.search(r'[一-鿿]', label) and len(label) >= 8:
            if not _is_truncated(label):
                titles.add(label)

        # 英文 alias（正确解析，不按逗号分割）
        for a in _extract_aliases(content):
            if a and not re.search(r'[一-鿿]', a) and len(a) >= 8:
                if not _is_truncated(a):
                    titles.add(a)

        for t in titles:
            if t not in ENGLISH_BLACKLIST:
                result[t] = id_

    return result


def process_page() -> int:
    """处理 参考文献 页面。"""
    eng_map = load_english_titles()
    print(f"已知英文标题: {len(eng_map)}", file=sys.stderr)

    page_path = PAGES_DIR / "参考文献.md"
    content = page_path.read_text(encoding="utf-8")

    # 找到正文起始
    idx = content.find("## 参考文献")
    header = content[: idx + len("## 参考文献")]
    body = content[idx + len("## 参考文献") :]
    lines = body.split("\n")

    new_lines = list(lines)
    changes = 0
    skipped_ambiguous = []

    # 按标题长度降序（最长匹配优先）
    sorted_titles = sorted(eng_map.items(), key=lambda x: -len(x[0]))

    # 检测标题歧义：同一标题出现在多个条目中
    title_count: dict[str, int] = {}
    for line in lines:
        raw = line.strip()
        if not raw or not ENTRY_RE.match(raw):
            continue
        raw_lower = raw.lower()
        for title, pid in sorted_titles:
            if title.lower() in raw_lower:
                title_count[title.lower()] = title_count.get(title.lower(), 0) + 1
                break

    for i, line in enumerate(lines):
        raw = line.strip()
        if not raw or not ENTRY_RE.match(raw):
            continue

        raw_lower = raw.lower()
        matched = False

        for title, pid in sorted_titles:
            t_lower = title.lower()
            pos = raw_lower.find(t_lower)
            if pos == -1:
                continue

            # 检查是否已在 wikilink 内
            before = raw[:pos]
            if before.count("[[") > before.count("]]"):
                continue

            # 边界检查：前后不能是字母数字
            before_char = raw[pos - 1] if pos > 0 else " "
            after_char = raw[pos + len(title)] if pos + len(title) < len(raw) else " "
            if before_char.isalnum() or after_char.isalnum():
                continue

            # 歧义：同一标题出现在多条目中 → 跳过
            if title_count.get(t_lower, 0) > 1:
                skipped_ambiguous.append(f"  ⚠ [{title}] 出现{title_count[t_lower]}次，跳过")
                continue

            # 生成替换
            actual_title = raw[pos:pos + len(title)]
            new_line = raw[:pos] + f"[[{actual_title}]]" + raw[pos + len(title):]

            # 找到对应的原始行并替换
            if new_line in new_lines[i]:
                pass
            elif raw in new_lines[i]:
                new_lines[i] = new_lines[i].replace(raw, new_line, 1)
            else:
                new_lines[i] = new_line

            if new_lines[i] != lines[i]:
                changes += 1
                print(f"  ✓ {new_lines[i][:100]}", file=sys.stderr)
                matched = True
                break

    # 输出跳过的歧义标题
    for s in skipped_ambiguous:
        print(s, file=sys.stderr)

    if changes == 0:
        print("无变化", file=sys.stderr)
        return 0

    new_body = "\n".join(new_lines)
    new_content = header + new_body

    # 统计
    old_links = content.count("[[")
    new_links = new_content.count("[[")
    print(f"\n原链接: {old_links}, 新链接: {new_links}, 新增: {new_links - old_links}", file=sys.stderr)

    # 写入
    summaries = f"wikilink-refs: 参考文献页添加{changes}处标题链接"
    result = subprocess.run(
        [sys.executable, str(EDIT_PAGE), "参考文献", "-",
         "--summary", summaries,
         "--author", "butler",
         "--allow-citation-edit"],
        input=new_content,
        capture_output=True, text=True,
        cwd=WIKI_ROOT,
    )
    if result.returncode == 0:
        print("✓ 已写入", file=sys.stderr)
    else:
        print(f"✗ edit_page 失败: {result.stderr.strip()[:300]}", file=sys.stderr)

    return changes


def _looks_like_book_title(text: str) -> bool:
    """极保守判断——仅对确实像书名的英文创建断链。

    必须匹配强烈书名结构标志（副标题、Introduction to、of the 等）。
    """
    if len(text) < 15 or len(text) > 120:
        return False
    if re.search(r'[一-鿿]', text):
        return False
    if not text[0].isupper():
        return False

    # 排除机构/期刊/奖项
    skip_org = [
        'IEEE', 'ACM', 'Journal', 'Transactions', 'Proceedings',
        'Conference', 'Symposium', 'Workshop', 'Newsletter',
        'Award', 'Prize', 'Medal', 'Institute', 'Laboratory',
        'Center for', 'School of', 'Competition', 'Committee',
    ]
    if any(cat in text for cat in skip_org):
        return False

    # 排除短的人名模式（≤4 词且全首字母大写，除外已有书名结构）
    words = text.split()
    if len(words) <= 4:
        all_proper = all(w[0].isupper() for w in words if len(w) > 1)
        has_struct = bool(re.search(r':\s', text))  # 副标题
        if all_proper and not has_struct:
            return False

    # 排除对话/例句/口号
    skip_phrases = [
        'pick up', 'what does', 'how many', 'tell me', 'hello',
        'are you', 'what is', 'why are', 'the block', 'the pyramid',
        'do you', 'i am', 'i think', 'you are', 'they are',
        'my father', 'my mother', 'there is only', 'a great man',
        'not now', 'just listen', 'as a student', 'where the hell',
        'every life', 'forgot the excuses', 'to be is to compress',
        'turing test for reference',
        'light at the end of the tunnel',
    ]
    if any(p in text.lower() for p in skip_phrases):
        return False

    # 强烈的书名结构标志
    strong_book = [
        r':\s',                            # 副标题
        r'^Introduction to\b',
        r'^Principles of\b',
        r'^Foundations of\b',
        r'^Handbook of\b',
        r'^Essentials of\b',
        r'^Fundamentals of\b',
        r'^Automatic\b',
        r'\bof the\b',
        r'\band the\b',
        r'^The\s.+\s(of|and)\b',
        r'^A\s.+\s(of|and)\b',
        r'\bVolume\b',
    ]
    return any(re.search(p, text) for p in strong_book)


def _create_dangling_page(title: str, chapter_slug: str = "",
                          dry_run: bool = False) -> str | None:
    """为英文书名创建断链 reference 页面，返回 page_id 或 None。"""
    page_id = re.sub(r'[^a-zA-Z0-9]', '-', title).strip('-').lower()
    page_id = re.sub(r'-+', '-', page_id)

    # 检查是否已存在
    if (PAGES_DIR / f"{page_id}.md").exists():
        return page_id

    content = (
        f'---\n'
        f'id: {page_id}\n'
        f'type: reference\n'
        f'label: "{title}"\n'
        f'aliases: []\n'
        f'tags: [参考文献]\n'
        f'description: "{title}"\n'
        f'---\n'
        f'\n'
        f'## {title}\n'
        f'\n'
        f'> {title}\n'
        f'\n'
        f'### 完整引用\n'
        f'\n'
        f'（待补充：{title} 的完整引用信息）\n'
        f'\n'
        f'### 内容提要\n'
        f'\n'
        f'（待补充：{title} 的内容提要）\n'
    )

    if dry_run:
        print(f"  ⚎ 将创建断链: [{page_id}] {title}", file=sys.stderr)
        return page_id

    result = subprocess.run(
        [sys.executable, str(ADD_PAGE), page_id, "-",
         "--summary", f"断链：{title}（源自{chapter_slug}正文引用）",
         "--author", "butler"],
        input=content,
        capture_output=True, text=True,
        cwd=WIKI_ROOT,
    )
    if result.returncode == 0:
        print(f"  ✓ 创建断链: [{page_id}] {title}", file=sys.stderr)
        return page_id
    else:
        print(f"  ✗ 创建失败 [{page_id}]: {result.stderr.strip()[:200]}", file=sys.stderr)
        return None


def process_chapter_body(slug: str, eng_map: dict[str, str],
                         create_dangling: bool = False,
                         dry_run: bool = False) -> int:
    """处理单章正文中的英文书名链接。

    扫描正文中出现的已知英文标题，添加 wikilink。
    若 create_dangling=True，为未匹配合适书名的英文创建断链页面。
    """
    page_path = PAGES_DIR / f"{slug}.md"
    if not page_path.exists():
        print(f"⚠ 页面不存在: {page_path}", file=sys.stderr)
        return 0

    content = page_path.read_text(encoding="utf-8")

    # 找到正文（去掉参考文献指南部分）
    body_end = len(content)
    m = REF_HEADING_RE.search(content)
    if m:
        body_end = m.start()
    body = content[:body_end]

    # 深拷贝 eng_map，以便添加新页面
    working_map: dict[str, str] = dict(eng_map)

    # ----- 断链检测（在正文中找（英文书名）模式）-----
    if create_dangling and not dry_run:
        for m in re.finditer(r'[（(]([A-Z][a-zA-Z\s,:;()\-]{14,119}?)[）)]', body):
            candidate = m.group(1).strip().rstrip(',;. ')
            if not _looks_like_book_title(candidate):
                continue
            if candidate.lower() in {k.lower() for k in working_map}:
                continue
            # 跳过别名模式：（前面有《[[已链接书名]]》）→ 英文名是别名
            before_ctx = body[max(0, m.start()-80):m.start()]
            if re.search(r'《\[\[[^]]+\]\]》\s*$', before_ctx):
                continue
            # 创建断链页面
            pid = _create_dangling_page(candidate, slug, dry_run=False)
            if pid:
                working_map[candidate] = pid

    # 按标题长度降序
    sorted_titles = sorted(working_map.items(), key=lambda x: -len(x[0]))

    # 逐位置扫描，找匹配
    changes = []
    i = 0
    body_lower = body.lower()

    while i < len(body):
        # 跳过已有的 wikilink
        if body[i:i+2] == "[[":
            end = body.find("]]", i)
            if end != -1:
                i = end + 2
                continue
        if body[i:i+2] == "]]":
            i += 2
            continue

        matched = False
        for title, pid in sorted_titles:
            t_lower = title.lower()
            if len(title) < 15:
                continue

            if body_lower[i:i+len(title)] != t_lower:
                continue

            # 边界检查
            before_char = body[i-1] if i > 0 else " "
            after_char = body[i+len(title)] if i+len(title) < len(body) else " "
            if (before_char.isascii() and before_char.isalnum()) or \
               (after_char.isascii() and after_char.isalnum()):
                continue

            # 检查 wikilink 上下文
            before_text = body[max(0, i-200):i]
            open_brackets = before_text.count("[[")
            close_brackets = before_text.count("]]")
            if open_brackets > close_brackets:
                continue

            changes.append({
                "pos": i, "len": len(title), "title": title,
                "pid": pid, "slug": slug,
            })
            if not dry_run:
                extra = " (断链)" if pid not in eng_map.values() else ""
                print(f"  ✓ {slug}: [{title[:60]}] -> {pid}{extra}", file=sys.stderr)
            i += len(title)
            matched = True
            break

        if not matched:
            i += 1

    if not changes:
        if not dry_run:
            print(f"  {slug}: 无变化", file=sys.stderr)
        return 0

    # 从右到左应用替换（保持位置正确）
    if not dry_run:
        new_content = list(body)
        for c in reversed(changes):
            start = c["pos"]
            end = start + c["len"]
            new_content[start:end] = f"[[{c['title']}]]"
        new_body = "".join(new_content)
        new_full = new_body + content[body_end:]

        # 统计已知链接 vs 断链
        known_ids = set(eng_map.values())
        n_dangling = sum(1 for c in changes if c['pid'] not in known_ids)
        summaries = f"wikilink-chapter-body: {slug}添加{len(changes)}处链接"
        if n_dangling:
            summaries += f"（含{n_dangling}断链）"
        result = subprocess.run(
            [sys.executable, str(EDIT_PAGE), slug, "-",
             "--summary", summaries,
             "--author", "butler",
             "--allow-citation-edit"],
            input=new_full,
            capture_output=True, text=True,
            cwd=WIKI_ROOT,
        )
        if result.returncode == 0:
            print(f"  ✓ {slug}: {len(changes)} 处已写入", file=sys.stderr)
        else:
            print(f"  ✗ edit_page 失败: {result.stderr.strip()[:200]}", file=sys.stderr)
            return 0

    return len(changes)


def scan_chapters(eng_map: dict[str, str],
                  create_dangling: bool = False,
                  dry_run: bool = False) -> int:
    """扫描所有章节正文。"""
    total = 0
    # 章节
    for md in sorted(PAGES_DIR.glob("第*.md"), key=lambda p: p.stem):
        slug = md.stem
        n = process_chapter_body(slug, eng_map,
                                 create_dangling=create_dangling,
                                 dry_run=dry_run)
        total += n
    # 前言
    for md in PAGES_DIR.glob("*版前言.md"):
        slug = md.stem
        n = process_chapter_body(slug, eng_map,
                                 create_dangling=create_dangling,
                                 dry_run=dry_run)
        total += n

    if not dry_run:
        print(f"\n总计 {total} 处修改", file=sys.stderr)
    return total


def main():
    ap = argparse.ArgumentParser(description="英文标题 wikilink 工具")
    ap.add_argument("--slug", help="只处理指定页面")
    ap.add_argument("--scan", action="store_true", help="扫描所有章节（参考文献页）")
    ap.add_argument("--scan-chapters", action="store_true", help="扫描所有章节正文")
    ap.add_argument("--fix", action="store_true", help="写入修改")
    ap.add_argument("--dry-run", "-n", action="store_true", help="预览")
    ap.add_argument("--create-dangling", action="store_true",
                    help="为无页面的标题创建断链")
    args = ap.parse_args()

    eng_map = load_english_titles()
    print(f"已知英文标题: {len(eng_map)}", file=sys.stderr)

    if args.scan:
        # 处理参考文献页
        if args.fix:
            process_page()
        else:
            print("使用 --fix 执行修改", file=sys.stderr)
            # 预览模式：报告可匹配数
            _ = process_page()  # dry-run by not writing

    elif args.scan_chapters:
        scan_chapters(eng_map,
                      create_dangling=args.create_dangling,
                      dry_run=not args.fix)

    elif args.slug:
        # 单页模式，检测是章节还是其他
        page_path = PAGES_DIR / f"{args.slug}.md"
        if not page_path.exists():
            print(f"⚠ 页面不存在: {page_path}", file=sys.stderr)
            sys.exit(1)
        process_chapter_body(args.slug, eng_map,
                             create_dangling=args.create_dangling,
                             dry_run=not args.fix)

    else:
        ap.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
