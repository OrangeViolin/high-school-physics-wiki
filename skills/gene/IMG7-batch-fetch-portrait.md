---
id: IMG7-batch-fetch-portrait
group: IMG
wu: 3
diff_limit: 每轮≤50个人物
sources: [ai-history, general]
applicable: true
origin: ai-history wiki 通过Wikimedia Commons API批量下载type=person词条的人物肖像图片并注入image字段；2026-05 实践
scope: general
tags: []
born: 2026-05-12
---

# IMG7 batch-fetch-portrait — Wikimedia 人物肖像批量获取

**定义**：通过 Wikimedia Commons / Wikipedia API，根据人物英文名批量查询肖像图片 URL，注入 `type=person` 词条的 `image` 字段。

## API 查询流程

```python
def fetch_portrait_from_wikipedia(en_name: str) -> str | None:
    """
    通过英文 Wikipedia API 获取人物主图片 URL
    """
    # 步骤1：Wikipedia API 查询页面信息
    api_url = 'https://en.wikipedia.org/w/api.php'
    params = {
        'action': 'query',
        'titles': en_name,
        'prop': 'pageimages',
        'piprop': 'thumbnail',
        'pithumbsize': 400,
        'format': 'json',
        'redirects': 1,
    }
    
    result = fetch_json(api_url, params=params)
    if not result:
        return None
    
    pages = result.get('query', {}).get('pages', {})
    for page_id, page in pages.items():
        if page_id == '-1':  # 页面不存在
            return None
        thumbnail = page.get('thumbnail', {}).get('source')
        if thumbnail:
            return thumbnail
    
    return None
```

## 批量获取流程

```python
def bulk_fetch_portraits(
    pages_dir: str, pages_json: dict,
    dry_run: bool = True,
    overwrite: bool = False
) -> dict:
    """
    批量为 type=person 词条获取肖像
    """
    report = {'checked': 0, 'found': 0, 'injected': 0, 'not_found': 0}
    
    for slug, info in pages_json.items():
        if info.get('type') != 'person':
            continue
        if info.get('image') and not overwrite:
            continue  # 已有图片且不覆写则跳过
        
        report['checked'] += 1
        
        # 获取英文名（从 aliases 或 label 推断）
        aliases = info.get('aliases', [])
        en_name = extract_english_name(aliases, info.get('label', ''))
        
        if not en_name:
            report['not_found'] += 1
            continue
        
        image_url = fetch_portrait_from_wikipedia(en_name)
        
        if image_url:
            report['found'] += 1
            if not dry_run:
                update_frontmatter_field(slug, 'image', image_url)
                report['injected'] += 1
        else:
            report['not_found'] += 1
    
    return report

def extract_english_name(aliases: list, label: str) -> str | None:
    """从 aliases 中提取英文名"""
    for alias in aliases:
        # 英文名特征：仅含 ASCII 字母、空格、点
        if re.match(r'^[A-Za-z\s.\-]+$', alias) and len(alias) > 3:
            return alias
    return None
```

## 注意事项

- Wikimedia API 速率限制：建议每秒≤1 请求
- 图片 URL 来自维基百科，仅作引用；生产环境建议下载到本地 `/images/` 目录
- 中国人名通常在英文维基百科有页面（汉语拼音或 Wade-Giles 转写）

## WU 说明

3 WU（API 查询 1 WU + 英文名提取 1 WU + URL 注入 1 WU）。
