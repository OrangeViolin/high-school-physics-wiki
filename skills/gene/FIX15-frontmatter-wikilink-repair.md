---
id: FIX15-frontmatter-wikilink-repair
group: FIX
wu: 10
diff_limit: 每轮全库扫描一次
sources: [shiji-kb]
scope: general
applicable: true
origin: ai-history wiki 修复18个页面frontmatter纯文本字段（label/description/aliases）中被错误包裹[[...]]的wikilink污染；edit_page.py写入防护；2026-05 实践
tags: [fix, wikilink, frontmatter]
---

# FIX15 frontmatter-wikilink-repair — Frontmatter 纯文本字段 Wikilink 污染修复

**定义**：检测 frontmatter 中纯文本字段（`label`、`description`、`aliases` 等）被错误注入 `[[wikilink]]` 语法的情况，批量清除并在 `edit_page.py` 中添加写入防护。

## 问题特征

```yaml
# 错误状态
---
label: "[[第9章 语言等于思维吗？]]"
description: "[[约翰·麦卡锡]]在1956年提出的[[人工智能]]概念..."
aliases: ["[[AI]]", "[[人工智能]]"]
---

# 正确状态
---
label: 第9章 语言等于思维吗？
description: 约翰·麦卡锡在1956年提出的人工智能概念...
aliases: [AI, 人工智能]
---
```

## 检测与修复

```python
import re, yaml, pathlib

# Frontmatter 纯文本字段（不应含 wikilink）
PLAIN_TEXT_FIELDS = ['label', 'description', 'id', 'aliases']

WIKILINK_PATTERN = re.compile(r'\[\[([^\]|]+)(?:\|([^\]]+))?\]\]')

def has_wikilink_in_frontmatter(content: str) -> bool:
    """快速检测 frontmatter 是否含 wikilink"""
    fm_match = re.match(r'^---\n(.*?)\n---', content, re.DOTALL)
    if not fm_match:
        return False
    return '[[' in fm_match.group(1)

def fix_frontmatter_wikilinks(content: str) -> tuple[str, int]:
    """修复 frontmatter 纯文本字段中的 wikilink"""
    fm_match = re.match(r'^---\n(.*?)\n---(.*)$', content, re.DOTALL)
    if not fm_match:
        return content, 0
    
    frontmatter_text = fm_match.group(1)
    body = fm_match.group(2)
    
    if '[[' not in frontmatter_text:
        return content, 0
    
    count = 0
    
    def clean_wikilink(m):
        nonlocal count
        count += 1
        # 保留显示文本
        return m.group(2) if m.group(2) else m.group(1)
    
    cleaned_fm = WIKILINK_PATTERN.sub(clean_wikilink, frontmatter_text)
    return f'---\n{cleaned_fm}\n---{body}', count

def scan_all_pages(pages_dir: str, dry_run: bool = True) -> dict:
    report = {'total': 0, 'contaminated': 0, 'fixed': 0}
    
    for page_file in pathlib.Path(pages_dir).rglob('*.md'):
        content = page_file.read_text()
        report['total'] += 1
        
        if not has_wikilink_in_frontmatter(content):
            continue
        
        report['contaminated'] += 1
        fixed, count = fix_frontmatter_wikilinks(content)
        
        if not dry_run and count > 0:
            save_via_edit_page(page_file.stem, fixed)
            report['fixed'] += 1
    
    return report
```

## edit_page.py 写入防护

修复后，在 `edit_page.py` 的 frontmatter 写入环节添加校验：

```python
PLAIN_TEXT_FIELDS = ['label', 'description', 'id']

def validate_frontmatter(frontmatter: dict) -> list:
    """校验 frontmatter 字段，返回错误列表"""
    errors = []
    for field in PLAIN_TEXT_FIELDS:
        value = frontmatter.get(field, '')
        if isinstance(value, str) and '[[' in value:
            errors.append(f'字段 {field} 含有 wikilink 语法，frontmatter 纯文本字段不支持 wikilink')
    return errors
```

## WU 说明

10 WU（全库扫描 3 WU + frontmatter 解析 3 WU + 批量修复 + 防护注入 4 WU）。
