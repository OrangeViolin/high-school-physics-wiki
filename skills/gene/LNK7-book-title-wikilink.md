---
id: LNK7-book-title-wikilink
group: LNK
wu: 20
diff_limit: 每轮≤30个词条
sources: [shiji-kb]
scope: general
applicable: true
origin: ai-history wiki 在词条正文中为书名/论文名添加wikilink（不嵌套已有人名链接），仅链接type=reference页面存在的标题；2026-05 实践
tags: []
born: 2026-05-12
---

# LNK7 book-title-wikilink — 章节书名/论文名 Wikilink 标注

**定义**：在词条正文中识别未链接的书名（《...》）和论文名（"..."），为 wiki 中存在对应 `type=reference` 页面的标题添加 wikilink，并严格避免与已有人名链接产生嵌套。

## 标注规则

```python
# 规则1：只链接 type=reference 页面已存在的标题
# 规则2：不嵌套（wikilink 内不能有另一个 wikilink）
# 规则3：书名用《》界定，论文名用""界定
# 规则4：同一页面同一标题只链接第一次出现
# 规则5：代码块内不标注
```

## 标题提取

```python
def extract_book_titles_from_text(text: str) -> list[tuple[int, int, str]]:
    """
    提取文本中所有未链接的书名/论文名
    返回：[(start, end, title), ...]
    """
    results = []
    
    # 书名：《书名》（不含已有 wikilink）
    BOOK_TITLE = re.compile(r'(?<!\[)《([^《》]+)》(?!\])')
    for m in BOOK_TITLE.finditer(text):
        # 检查是否在现有 wikilink 内部
        if not is_inside_wikilink(text, m.start(), m.end()):
            results.append((m.start(), m.end(), m.group(1)))
    
    # 论文名：用中文双引号界定的短标题
    PAPER_TITLE = re.compile(r'(?<!\[)"([^""]{5,60})"(?!\])')
    for m in PAPER_TITLE.finditer(text):
        if not is_inside_wikilink(text, m.start(), m.end()):
            results.append((m.start(), m.end(), m.group(1)))
    
    return sorted(results, key=lambda x: x[0])

def is_inside_wikilink(text: str, start: int, end: int) -> bool:
    """检查位置是否在已有 [[...]] 内"""
    # 向前找 [[ ，向后找 ]]
    before = text[:start]
    last_open = before.rfind('[[')
    last_close = before.rfind(']]')
    return last_open > last_close
```

## 匹配与标注

```python
def wikify_book_titles(
    slug: str,
    content: str,
    pages_json: dict,
    dry_run: bool = True
) -> tuple[str, int]:
    """
    为正文中的书名/论文名添加 wikilink
    """
    # 构建 type=reference 标题查找表
    ref_title_map = {}  # label → slug
    for ref_slug, info in pages_json.items():
        if info.get('type') == 'reference':
            label = info.get('label', '')
            if label:
                ref_title_map[label] = ref_slug
            for alias in info.get('aliases', []):
                ref_title_map[alias] = ref_slug
    
    # 跳过代码块
    body_only = extract_body_without_code_blocks(content)
    titles = extract_book_titles_from_text(body_only)
    
    count = 0
    seen = set()  # 每个标题只链接第一次
    
    for start, end, title in titles:
        if title in seen:
            continue
        
        target_slug = ref_title_map.get(title)
        if not target_slug:
            continue
        
        # 生成 wikilink（如 slug != label 则加显示文本）
        if title == target_slug:
            wikilink = f'[[{title}]]'
        else:
            wikilink = f'[[{target_slug}|{title}]]'
        
        # 在原始 content 中替换第一次出现
        original = content
        content = content.replace(f'《{title}》', f'《{wikilink}》', 1)
        if content != original:
            count += 1
            seen.add(title)
    
    return content, count
```

## WU 说明

20 WU（reference 标题索引建立 5 WU + 书名提取 5 WU + 嵌套检查 5 WU + wikilink 写入 5 WU）。
