---
id: IMG5-fetch-book-cover
group: IMG
wu: 5
diff_limit: 每轮≤20本书
sources: [ai-history, general]
applicable: true
origin: ai-history wiki 从Open Library/Google Books获取书封图片URL注入type=reference词条frontmatter，supersedes未编号的IMG2-fetch-book-cover.md；2026-05 实践
scope: general
tags: []
born: 2026-05-17
---

# IMG5 fetch-book-cover — 书封图片获取注入

**定义**：通过 Open Library / Google Books API，根据 ISBN 或书名查询书封图片 URL，注入 `type=reference` 词条的 `image` 字段。

## API 查询策略

```python
def fetch_book_cover(isbn: str = None, title: str = None, 
                     author: str = None) -> str | None:
    """
    返回书封图片 URL，优先级：Open Library ISBN > Open Library 搜索 > Google Books
    """
    # 策略1：Open Library ISBN 直查（最精确）
    if isbn:
        url = f'https://covers.openlibrary.org/b/isbn/{isbn}-L.jpg'
        if image_exists(url):
            return url
    
    # 策略2：Open Library 书名搜索
    if title:
        search_url = f'https://openlibrary.org/search.json?title={quote(title)}&limit=1'
        result = fetch_json(search_url)
        if result and result.get('docs'):
            cover_id = result['docs'][0].get('cover_i')
            if cover_id:
                return f'https://covers.openlibrary.org/b/id/{cover_id}-L.jpg'
    
    # 策略3：Google Books（备用）
    if title or isbn:
        query = isbn or f'intitle:{title}'
        if author:
            query += f'+inauthor:{author}'
        gb_url = f'https://www.googleapis.com/books/v1/volumes?q={query}&maxResults=1'
        result = fetch_json(gb_url)
        if result and result.get('items'):
            image_links = result['items'][0].get('volumeInfo', {}).get('imageLinks', {})
            thumbnail = image_links.get('thumbnail', '')
            if thumbnail:
                return thumbnail.replace('http:', 'https:')
    
    return None

def image_exists(url: str) -> bool:
    """快速HEAD请求检查图片是否存在"""
    try:
        resp = requests.head(url, timeout=5)
        return resp.status_code == 200 and int(resp.headers.get('content-length', 0)) > 1000
    except:
        return False
```

## 批量注入流程

```python
def bulk_inject_book_covers(
    pages_dir: str, pages_json: dict,
    dry_run: bool = True
) -> dict:
    """为缺少封面的书籍词条批量注入封面URL"""
    report = {'checked': 0, 'found': 0, 'injected': 0, 'not_found': 0}
    
    for slug, info in pages_json.items():
        if info.get('type') != 'reference':
            continue
        if info.get('citation_type') != 'book':
            continue
        if info.get('image'):  # 已有封面跳过
            continue
        
        report['checked'] += 1
        
        # 提取 ISBN 和书名
        content = read_page(slug, pages_dir)
        isbn = extract_isbn_from_bibtex(content)
        label = info.get('label', slug)
        
        # 尝试获取封面
        cover_url = fetch_book_cover(isbn=isbn, title=label)
        
        if cover_url:
            report['found'] += 1
            if not dry_run:
                update_frontmatter_field(slug, 'image', cover_url)
                report['injected'] += 1
        else:
            report['not_found'] += 1
    
    return report

def extract_isbn_from_bibtex(content: str) -> str | None:
    """从 BibTeX 块提取 ISBN"""
    m = re.search(r'isbn\s*=\s*[{"]([0-9X-]+)[}"]', content, re.IGNORECASE)
    return m.group(1).replace('-', '') if m else None
```

## WU 说明

5 WU（API 查询 2 WU + ISBN 提取 1 WU + URL 注入 2 WU）。此文件 supersedes 目录中未编号的 `IMG2-fetch-book-cover.md`。
