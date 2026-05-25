---
id: QRY3-query-block-lint
group: QRY
wu: 15
diff_limit: 只读，不修改内容
sources: []
applicable: true
scope: general
tags: [lint, check, query, list]
born: 2026-05-25
---

# QRY3 query-block-lint — query 块完整性与语法检查

**定义**：对 wiki 页面中的 `::: query` 块执行语法合规性、字段有效性、
空结果预检等检查，防止 query 块静默失效。

对应脚本：`wiki/scripts/lint_query_blocks.py`

## 背景：已知错误类型

从实际 wiki 运维历史（honglou/ggs/ai-history）中归纳的 `::: query` 常见故障：

| 编号 | 错误名称 | 错误示例 | 后果 |
|------|---------|---------|------|
| Q1 | 空格缺失 | `:::query` | **静默失效**，整块不渲染，无报错 |
| Q2 | 关闭符缺失 | 无结尾 `:::` | 后续内容被吃入块，页面结构破坏 |
| Q3 | 字段名拼写错误 | `affliation:` | 过滤无效，返回全量或空结果 |
| Q4 | 空结果预测 | 字段覆盖率 < 5% | 渲染出空表格，视觉噪声 |
| Q5 | display 值非法 | `display: card` | 回退到默认渲染，与预期不符 |
| Q6 | fields 列含未知字段 | `fields: [label, foo]` | foo 列静默空白 |
| Q7 | YAML 格式错误 | 缩进不一致/缺冒号 | 整块解析失败，静默不渲染 |
| Q8 | `NOT NULL` 格式错误 | `birthday: not null` | 大小写不敏感，但建议统一大写 |

**最高频问题**：Q1（空格缺失）在 ggs 项目对话历史中出现 24 次以上，
是所有 query 块故障中最普遍的根因。

## 执行步骤

```bash
# 检查单页
python3 wiki/scripts/lint_query_blocks.py docs/wiki/pages/列表·人物.md

# 检查全库所有 type=list 页面
python3 wiki/scripts/lint_query_blocks.py docs/wiki/pages/ --type list

# 检查并列出字段有效性（需要 pages.json）
python3 wiki/scripts/lint_query_blocks.py docs/wiki/pages/ --validate-fields docs/wiki/pages.json
```

## 检查规则详述

### Q1 空格缺失

```python
import re
def check_q1(content: str) -> list[dict]:
    issues = []
    for i, line in enumerate(content.splitlines(), 1):
        if re.match(r'^:::[a-zA-Z]', line.strip()):
            issues.append({'line': i, 'code': 'Q1', 'severity': 'error',
                           'msg': f'缺少空格: {line.strip()!r} → 改为 ::: {line.strip()[3:]!r}'})
    return issues
```

### Q2 关闭符缺失

```python
def check_q2(content: str) -> list[dict]:
    issues = []
    lines = content.splitlines()
    in_block, start_line = False, 0
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        if re.match(r'^:::\s+query', stripped):
            in_block, start_line = True, i
        elif stripped == ':::' and in_block:
            in_block = False
    if in_block:
        issues.append({'line': start_line, 'code': 'Q2', 'severity': 'error',
                       'msg': f'line {start_line}: ::: query 块未关闭（缺少结尾 :::）'})
    return issues
```

### Q3 字段名拼写（需 pages.json）

```python
KNOWN_FILTER_FIELDS = {
    'type', 'type_any', 'tags', 'quality',
    'born', 'died', 'year', 'era', 'field',
    'affiliation', 'nationality', 'region',
    'birthday', 'fate', 'cat', 'dynasty', 'event_type',
    # 计算字段（只读，可在 fields 列表中使用，不可作过滤键）
    # 'total_refs', 'total_chapters', 'quality_score'
}
COMPUTED_FIELDS = {'total_refs', 'total_chapters', 'quality_score'}

def check_q3(block_yaml: str, block_line: int) -> list[dict]:
    issues = []
    DISPLAY_KEYS = {'display', 'fields', 'field_labels', 'sort',
                    'order', 'limit', 'title'}
    for line in block_yaml.splitlines():
        m = re.match(r'^(\w+)\s*:', line.strip())
        if not m:
            continue
        key = m.group(1)
        if key not in KNOWN_FILTER_FIELDS | DISPLAY_KEYS | COMPUTED_FIELDS:
            issues.append({'line': block_line, 'code': 'Q3', 'severity': 'warning',
                           'msg': f'未知字段名: {key!r}（可能拼写错误）'})
    return issues
```

### Q4 空结果预检（需 pages.json）

```python
def check_q4(block_params: dict, pages_json: dict, block_line: int) -> list[dict]:
    issues = []
    target_type = block_params.get('type') or (block_params.get('type_any') or [None])[0]
    if not target_type:
        return issues

    entries = [v for v in pages_json['pages'].values()
               if v.get('type') == target_type]
    if not entries:
        issues.append({'line': block_line, 'code': 'Q4', 'severity': 'warning',
                       'msg': f'type={target_type!r} 无词条，query 结果为空'})
        return issues

    # 检查过滤字段覆盖率
    for key, val in block_params.items():
        if key in ('type', 'type_any', 'display', 'fields', 'field_labels',
                   'sort', 'order', 'limit', 'title', 'tags'):
            continue
        if str(val).upper() == 'NOT NULL':
            filled = [e for e in entries if e.get(key)]
            rate = len(filled) / len(entries)
            if rate < 0.05:
                issues.append({'line': block_line, 'code': 'Q4', 'severity': 'error',
                               'msg': f'字段 {key!r} 覆盖率仅 {rate*100:.0f}%，query 结果近乎为空'})
            elif rate < 0.30:
                issues.append({'line': block_line, 'code': 'Q4', 'severity': 'warning',
                               'msg': f'字段 {key!r} 覆盖率 {rate*100:.0f}%（建议先用 FLD9 补全至 ≥30%）'})
    return issues
```

### Q5 display 值合法性

```python
VALID_DISPLAY = {'table', 'list'}

def check_q5(block_params: dict, block_line: int) -> list[dict]:
    issues = []
    display = block_params.get('display')
    if display and display not in VALID_DISPLAY:
        issues.append({'line': block_line, 'code': 'Q5', 'severity': 'error',
                       'msg': f'非法 display 值: {display!r}，合法值: table / list'})
    return issues
```

### Q6 fields 列有效性

```python
def check_q6(block_params: dict, block_line: int) -> list[dict]:
    issues = []
    fields = block_params.get('fields', [])
    valid = KNOWN_FILTER_FIELDS | COMPUTED_FIELDS | {'label', 'aliases', 'description'}
    for f in fields:
        if f not in valid:
            issues.append({'line': block_line, 'code': 'Q6', 'severity': 'warning',
                           'msg': f'fields 列含未知字段: {f!r}（该列可能静默空白）'})
    return issues
```

## 输出格式

```
lint_query_blocks: docs/wiki/pages/列表·人物.md

  [ERROR]  line 12  Q1  缺少空格: ':::query' → 改为 '::: query'
  [ERROR]  line 47  Q2  ::: query 块未关闭（缺少结尾 :::）
  [WARNING] line 23  Q4  字段 'era' 覆盖率 12%（建议先用 FLD9 补全至 ≥30%）

3 issues (2 errors, 1 warnings)
```

## 与 comply 的关系

- **Q1（空格）** 已由 CHK6 C9 覆盖；QRY3 将其合并为更具体的描述
- **Q2–Q8** 是 QRY3 独有的 query 语义检查，不在 comply 范围内
- 在 QRY2 执行后应立即运行 QRY3 验证新建页面

## WU 说明

15 WU（块解析 5 WU + 规则检查 5 WU + 报告生成 5 WU）。
单次可检查全库所有 list 页面。
