#!/usr/bin/env python3
"""
fetch_book_covers.py — 书封图片获取注入

通过 Open Library / Google Books API，根据 ISBN 或书名查询书封图片 URL，
注入 type=reference 词条的 image 字段。

数据依赖:
  reads: wiki/public/pages.json（词条索引）
  reads: wiki/public/pages/ 下的页面文件（提取 ISBN）
  writes: 修改页面的 frontmatter image 字段（--apply 模式）
  network: 调用 Open Library / Google Books API

用法:
    # 预览（不修改文件）
    python3 wiki/scripts/butler/fetch_book_covers.py --dry-run

    # 执行注入
    python3 wiki/scripts/butler/fetch_book_covers.py --apply

    # 指定 pages.json 路径
    python3 wiki/scripts/butler/fetch_book_covers.py --pages-json /path/to/pages.json

    # JSON 输出报告
    python3 wiki/scripts/butler/fetch_book_covers.py --dry-run --json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from page_utils import get_wiki_root, get_pages, get_registry

WIKI_ROOT = get_wiki_root()
PAGES_DIR = get_pages(WIKI_ROOT)
DEFAULT_PAGES_JSON = get_registry(WIKI_ROOT)

REQUEST_TIMEOUT = 10


def fetch_json(url: str) -> dict | None:
    """GET 请求并解析 JSON 响应。"""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "WikiScript/1.0"})
        with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        return None


def image_exists(url: str) -> bool:
    """快速 HEAD 请求检查图片是否存在。"""
    try:
        req = urllib.request.Request(url, method="HEAD")
        with urllib.request.urlopen(req, timeout=5) as resp:
            content_length = resp.headers.get("content-length", "0")
            return resp.status == 200 and int(content_length) > 1000
    except Exception:
        return False


def fetch_book_cover(isbn: str | None = None,
                     title: str | None = None,
                     author: str | None = None) -> str | None:
    """返回书封图片 URL。优先级：Open Library ISBN > Open Library 搜索 > Google Books。"""
    # 策略 1：Open Library ISBN 直查
    if isbn:
        url = f"https://covers.openlibrary.org/b/isbn/{isbn}-L.jpg"
        if image_exists(url):
            return url

    # 策略 2：Open Library 书名搜索
    if title:
        search_url = (
            f"https://openlibrary.org/search.json"
            f"?title={urllib.parse.quote(title)}&limit=1"
        )
        result = fetch_json(search_url)
        if result and result.get("docs"):
            docs = result["docs"]
            if docs:
                cover_id = docs[0].get("cover_i")
                if cover_id:
                    url = f"https://covers.openlibrary.org/b/id/{cover_id}-L.jpg"
                    if image_exists(url):
                        return url

    # 策略 3：Google Books（备用）
    if title or isbn:
        query = isbn or f'intitle:{urllib.parse.quote(title or "")}'
        if author:
            query += f'+inauthor:{urllib.parse.quote(author)}'
        gb_url = (
            f"https://www.googleapis.com/books/v1/volumes"
            f"?q={query}&maxResults=1"
        )
        result = fetch_json(gb_url)
        if result and result.get("items"):
            items = result["items"]
            if items:
                volume_info = items[0].get("volumeInfo", {})
                image_links = volume_info.get("imageLinks", {})
                thumbnail = image_links.get("thumbnail", "")
                if thumbnail:
                    return thumbnail.replace("http:", "https:")

    return None


def extract_isbn_from_bibtex(content: str) -> str | None:
    """从 BibTeX 块提取 ISBN。"""
    m = re.search(r'isbn\s*=\s*[{"]([0-9X-]+)[}"]', content, re.IGNORECASE)
    if m:
        return m.group(1).replace("-", "")
    return None


def read_page_content(slug: str) -> str:
    """读取页面文件内容。"""
    page_file = PAGES_DIR / f"{slug}.md"
    if page_file.exists():
        return page_file.read_text(encoding="utf-8")
    return ""


def update_frontmatter_field(slug: str, field: str, value: str) -> bool:
    """更新页面 frontmatter 字段。"""
    page_file = PAGES_DIR / f"{slug}.md"
    if not page_file.exists():
        return False

    text = page_file.read_text(encoding="utf-8")

    # 检查 frontmatter
    if not text.startswith("---"):
        return False

    end = text.find("---", 3)
    if end == -1:
        return False

    frontmatter = text[3:end]
    rest = text[end + 3:]

    # 替换已有字段或在 --- 前插入
    pattern = re.compile(rf'^{re.escape(field)}:.*$', re.MULTILINE)
    if pattern.search(frontmatter):
        frontmatter = pattern.sub(f"{field}: {value}", frontmatter)
    else:
        frontmatter = frontmatter.rstrip() + f"\n{field}: {value}\n"

    new_text = "---" + frontmatter + "---" + rest
    page_file.write_text(new_text, encoding="utf-8")
    return True


def bulk_inject_book_covers(
    pages_json_path: Path,
    dry_run: bool = True,
) -> dict:
    """为缺少封面的书籍词条批量注入封面 URL。

    返回统计报告。
    """
    pages_data = json.loads(pages_json_path.read_text(encoding="utf-8"))
    pages = pages_data.get("pages", {})

    report: dict = {
        "checked": 0,
        "found": 0,
        "injected": 0,
        "not_found": 0,
        "details": [],
    }

    for slug, info in pages.items():
        if info.get("type") != "reference":
            continue
        if info.get("citation_type") != "book":
            continue
        if info.get("image"):  # 已有封面
            continue

        report["checked"] += 1

        # 读取页面内容获取 ISBN
        content = read_page_content(slug)
        isbn = extract_isbn_from_bibtex(content)
        label = info.get("label", slug)

        # 尝试获取封面
        cover_url = fetch_book_cover(isbn=isbn, title=label)

        entry = {
            "slug": slug,
            "label": label,
            "isbn": isbn,
            "found": cover_url is not None,
        }

        if cover_url:
            report["found"] += 1
            entry["cover_url"] = cover_url
            if not dry_run:
                success = update_frontmatter_field(slug, "image", cover_url)
                if success:
                    report["injected"] += 1
                    entry["injected"] = True
                else:
                    entry["injected"] = False
        else:
            report["not_found"] += 1

        report["details"].append(entry)

    return report


def main():
    ap = argparse.ArgumentParser(description="书封图片获取注入")
    ap.add_argument("--dry-run", action="store_true", help="预览（不修改文件）")
    ap.add_argument("--apply", action="store_true", help="执行注入")
    ap.add_argument("--pages-json", type=str, default=str(DEFAULT_PAGES_JSON),
                    help="pages.json 路径（默认 wiki/public/pages.json）")
    ap.add_argument("--json", action="store_true", help="JSON 格式输出报告")
    args = ap.parse_args()

    if not args.dry_run and not args.apply:
        print("错误: 请指定 --dry-run（预览）或 --apply（执行）", file=sys.stderr)
        sys.exit(1)

    if args.apply:
        args.dry_run = False

    pages_json_path = Path(args.pages_json)
    if not pages_json_path.exists():
        print(f"错误: pages.json 不存在: {pages_json_path}", file=sys.stderr)
        sys.exit(1)

    report = bulk_inject_book_covers(pages_json_path, dry_run=args.dry_run)

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return

    mode = "预览" if args.dry_run else "已执行"
    print(f"书封注入 {mode}")
    print(f"检查词条: {report['checked']}")
    print(f"找到封面: {report['found']}")
    print(f"注入:     {report['injected']}")
    print(f"未找到:   {report['not_found']}")
    print()

    # 展示找到封面的词条
    found = [d for d in report["details"] if d.get("found")]
    if found:
        print("找到封面的词条:")
        for d in found[:10]:
            print(f"  {d['slug']} ({d['label']})")
            print(f"    ISBN: {d.get('isbn', 'N/A')}")
            print(f"    封面: {d.get('cover_url', 'N/A')}")
            print()

    if args.dry_run:
        print(f"确认无误后执行: python3 wiki/scripts/butler/fetch_book_covers.py --apply")


if __name__ == "__main__":
    main()
