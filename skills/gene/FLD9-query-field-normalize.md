---
id: FLD9-query-field-normalize
group: FLD
wu: 25
diff_limit: 每页1个字段
sources: []
applicable: true
scope: general
tags: [fix, frontmatter, content, edit]
born: 2026-05-25
---

# FLD9 query-field-normalize — QRY2 前置字段批量归一化

**定义**：在执行 QRY2 创建 query 聚合页之前，批量检查并回填目标过滤字段，
确保该字段在目标类型词条中的覆盖率 ≥ 30%，避免 query 块渲染空表格。

与 FLD7 的区别：FLD7 针对特定 wiki 的领域语义字段（dynasty/cat/event_type）；
FLD9 是通用的 QRY2 前置步骤，适用于任意字段和任意 wiki。

## 触发条件

在 QRY2 执行前，若目标字段覆盖率 < 30%，**必须先运行 FLD9**：

```python
import json
d = json.load(open('docs/wiki/pages.json'))
target_type = 'person'   # 替换为实际类型
target_field = 'era'     # 替换为 query 中使用的过滤字段

entries = [v for v in d['pages'].values() if v.get('type') == target_type]
filled = [v for v in entries if v.get(target_field)]
rate = len(filled) / len(entries) if entries else 0
print(f'{target_field} 覆盖率: {len(filled)}/{len(entries)} ({rate*100:.0f}%)')
# 若 rate < 0.30，运行 FLD9；否则可直接 QRY2
```

## 执行步骤

1. **确定目标字段和类型**：从 QRY2 计划中获取（如 `type: person, filter field: era`）
2. **扫描缺失页面**：列出 `target_type` 类型中 `target_field` 为空的词条
3. **逐页从正文提取字段值**：
   - 优先从页面正文关键句推断（日期、分类、机构名等）
   - 值必须在正文中有明确依据，禁止凭空填写
   - 每页只写1个字段（1行 diff）
4. **通过 `edit_page.py` 写入**（禁止直接 Edit）
5. **回填后重新计算覆盖率**，确认 ≥ 30% 再移交 QRY2

## 字段推断策略

| 字段类型 | 推断方式 |
|---------|---------|
| 年代/era | 从正文"XX年代"、"XX世纪"、生卒年区间推断 |
| 地域/nationality/region | 从出生地、机构归属、正文描述提取 |
| 分类/type_sub/cat | 从描述关键词分类匹配 |
| 机构/affiliation | 从正文"供职于"、"就读于"、"任职"提取 |
| 日期/born/died/year | 从正文年份数字提取 |

若无法从正文可靠推断，**跳过该页，不填写**（宁缺勿错）。

## 批量回填代码骨架

```python
import json, pathlib, re

def batch_fill_field(pages_dir: str, pages_json_path: str,
                     target_type: str, target_field: str,
                     dry_run: bool = True) -> dict:
    d = json.load(open(pages_json_path))
    pages = d['pages']
    report = {'filled': 0, 'skipped': 0, 'total_missing': 0}

    for slug, info in pages.items():
        if info.get('type') != target_type:
            continue
        if info.get(target_field):
            continue  # 已有值，跳过

        report['total_missing'] += 1
        content_path = pathlib.Path(pages_dir) / f'{slug}.md'
        if not content_path.exists():
            report['skipped'] += 1
            continue

        content = content_path.read_text()
        inferred = infer_field_from_content(content, target_field)

        if inferred is None:
            report['skipped'] += 1
            continue

        if not dry_run:
            inject_frontmatter_field(slug, target_field, inferred)  # edit_page.py
        report['filled'] += 1

    return report

def infer_field_from_content(content: str, field: str) -> str | None:
    """
    从正文推断字段值。
    子 wiki 应按领域覆盖此函数，添加领域专用规则。
    """
    if field in ('born', 'died', 'year'):
        m = re.search(r'\b(1[5-9]\d{2}|20[012]\d)\b', content)
        return m.group(1) if m else None
    return None  # 默认：无法推断
```

## 后置检查

- [ ] 目标字段覆盖率 ≥ 30%（QRY2 建议 ≥ 50% 以获得有意义的聚合视图）
- [ ] 新填值均有正文依据（无凭空断言）
- [ ] 未修改已有非空字段（append-only 原则）

## WU 说明

25 WU（覆盖率扫描 5 WU + 逐页推断 15 WU + 写入 5 WU）。
每轮上限：100 页；超出则分批，每批完成后重新计算覆盖率。
