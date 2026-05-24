---
id: LNK6-corpus-volume-wikify
group: LNK
wu: 30
diff_limit: 每轮≤5卷页Wikify
sources: [shiji-kb]
scope: general
applicable: true
origin: tongjian wiki 对第NNN卷.md（只读语料卷页）执行专项Wikify——只允许追加wikilink到已有实体，绝不覆盖原始语料文本；Append-Only约束；2026-05 实践
tags: [edit]
born: 2026-05-12
---

# LNK6 corpus-volume-wikify — 语料卷页专项 Wikify

**定义**：对 wiki 中由语料导入生成的只读卷页（`第NNN卷.md`、章节原文页等）执行受限 Wikify：**只允许在已有实体名称外添加 wikilink 标记，绝对禁止修改原始语料文本**，遵守 Append-Only 约束。

## 与普通 Wikify（LNK1）的本质区别

| | LNK1 standard-wikify | LNK6 corpus-volume-wikify |
|--|---------------------|--------------------------|
| 目标文件 | docs/wiki/pages/**/*.md（可编辑页） | 语料卷页（只读原文页） |
| 内容修改 | 允许结构调整 | **绝对禁止**（原文神圣不可侵犯） |
| 操作范围 | 全文 | 仅实体名称处插入 `[[]]` |
| 失败处理 | 可回滚内容 | 任何非 wikilink 变化立即中止 |
| 写入工具 | edit_page.py | append_wikilinks_to_volume.py（专用） |

## Append-Only 约束

```python
def validate_volume_edit_safety(original: str, modified: str) -> bool:
    """
    验证卷页修改是否符合 Append-Only 约束：
    去除所有 [[...]] 后，两者应完全一致
    """
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'wiki/scripts'))
    from page_utils import strip_wikilinks

    # prefer="page"：[[page|surface]] → page，确保与原文 page 文本对齐
    original_stripped = strip_wikilinks(original, prefer="page")
    modified_stripped = strip_wikilinks(modified, prefer="page")
    
    if original_stripped != modified_stripped:
        # 找出差异位置
        for i, (a, b) in enumerate(zip(original_stripped, modified_stripped)):
            if a != b:
                context = original_stripped[max(0, i-20):i+20]
                raise ValueError(f'Append-Only 约束违反：位置 {i}，上下文：{repr(context)}')
        raise ValueError('Append-Only 约束违反：文本长度不一致')
    
    return True
```

## 卷页 Wikify 执行流程

```python
def wikify_volume_page(vol_num: int, pages_dir: str, pages_set: set,
                       vol_dir: str) -> dict:
    """
    对指定卷的原文页执行受限 Wikify
    """
    vol_slug = f'第{vol_num:03d}卷'
    vol_file = pathlib.Path(f'{vol_dir}/{vol_slug}.md')
    
    if not vol_file.exists():
        return {'error': f'卷页不存在: {vol_slug}'}
    
    original_content = vol_file.read_text()
    
    # 只 wikify 已在 pages 中的实体
    modified = apply_volume_wikilinks(original_content, pages_set)
    
    # 安全验证
    try:
        validate_volume_edit_safety(original_content, modified)
    except ValueError as e:
        return {'error': str(e), 'aborted': True}
    
    # 统计变更
    original_links = count_wikilinks(original_content)
    modified_links = count_wikilinks(modified)
    new_links = modified_links - original_links
    
    if new_links == 0:
        return {'vol': vol_num, 'new_links': 0, 'status': 'no_change'}
    
    # 写入（使用专用工具，不走 edit_page.py 的普通流程）
    vol_file.write_text(modified, encoding='utf-8')
    
    return {
        'vol': vol_num,
        'new_links': new_links,
        'status': 'success',
    }

def apply_volume_wikilinks(content: str, pages_set: set) -> str:
    """
    仅添加 wikilink，不做任何其他修改
    按词长从长到短处理（避免短词覆盖长词）
    """
    # 排序：长词优先（避免"节度使"被"节度"先匹配）
    sorted_entities = sorted(pages_set, key=len, reverse=True)
    
    result = content
    already_linked = set()
    
    for entity in sorted_entities:
        if entity in already_linked:
            continue
        
        # 精确边界匹配（中文不需要 \b，用上下文判断）
        pattern = re.compile(re.escape(entity))
        
        def replace_first(m):
            # 只替换正文中的首次出现（不替换已有 wikilink 内部）
            if already_linked_at_pos(result, m.start()):
                return m.group(0)
            already_linked.add(entity)
            return f'[[{entity}]]'
        
        result = pattern.sub(replace_first, result, count=1)
    
    return result
```

## 禁止操作清单

```
❌ 不修改标点
❌ 不删除任何字符
❌ 不添加空格或换行
❌ 不修改数字或年份
❌ 不修改引注格式（NNN-PPP）
❌ 不添加 wikilink 别名（|displayText 格式）
✅ 只在实体名称外侧加 [[]]
```

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


## WU 说明

30 WU / 5卷（含安全验证 10 WU + Wikify 执行 15 WU + Append-Only 验证 5 WU）。