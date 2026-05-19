---
id: QUO9-empty-bracket-repair
group: QUO
wu: 10
diff_limit: 每轮≤30页修复
sources: [shiji-kb]
scope: general
applicable: true
origin: honglou batch_create.py bug（AI自链接避免逻辑过度激进导致空括号残留，2026-04 发现于22195695对话）
tags: []
born: 2026-05-12
---

# QUO9 empty-bracket-repair — 空括号引文修复

**定义**：扫描并修复因批量建页时 AI 自链接避免逻辑删除了括号内词汇后留下的空括号残留（如 `《》` `「」` `『』`），通过语料回溯补全缺失内容。

## 触发条件

- 批量建页操作（BLK 类）完成后
- 发现引文中出现 `《》` `「」` `『』` `''` `""` 等空括号
- 质检扫描发现某页面引文内容异常短

## 根因分析

AI 在生成页面时，为避免页面标题词汇在自身页面中产生自链接（`[[词条A]]` 出现在 `词条A.md` 中），会将括号内与页面同名的词汇删除，留下空壳。

**示例**：
```
原文：《红楼梦》第三回写道……
AI生成（词条为"红楼梦"）：《》第三回写道……
```

## 执行步骤

### 步骤一：全库扫描空括号

```python
import pathlib, re

pages = pathlib.Path('docs/wiki/pages')
empty_bracket_patterns = [
    re.compile(r'《》'),
    re.compile(r'「」'),
    re.compile(r'『』'),
    re.compile(r''''),
    re.compile(r'""'),
]

hits = {}
for f in pages.rglob('*.md'):
    text = f.read_text()
    found = []
    for pat in empty_bracket_patterns:
        matches = pat.findall(text)
        found.extend(matches)
    if found:
        hits[f.stem] = len(found)

print(f'发现 {len(hits)} 页，共 {sum(hits.values())} 处空括号')
for slug, count in sorted(hits.items(), key=lambda x: -x[1]):
    print(f'  {slug}: {count}处')
```

### 步骤二：逐处语料回溯修复

```python
# 对每处空括号，在原始语料中搜索包含该引文的段落
# 定位方式：取空括号前后各20字作为上下文锚点
# corpus_search(anchor_text, window=200)

def repair_empty_bracket(slug, context_before, context_after):
    """
    1. 用 corpus_search 查找包含 context_before + context_after 的段落
    2. 从找到的原文段落中提取括号内应有的内容
    3. 若找到 → 填入，更新页面
    4. 若未找到 → 用词条自身 label 填入（兜底）
    """
    pass
```

### 步骤三：验证修复

```bash
# 重新扫描，确认空括号归零
python3 -c "
import pathlib, re
pages = pathlib.Path('docs/wiki/pages')
pats = [re.compile(p) for p in ['《》','「」','『』']]
total = sum(len(p.findall(f.read_text())) for f in pages.rglob('*.md') for p in pats)
print(f'残留空括号: {total} 处')
"
```

## 已知陷阱

| 陷阱 | 说明 | 解决 |
|------|------|------|
| 合法的空括号 | 有些引文本身就是空括号（如作为省略符号）| 检查是否在 blockquote 内 |
| 语料无法定位 | 引文太短，corpus_search 返回多个候选 | 人工选择或用 label 兜底 |
| 批量建页脚本未修复 | 应在 batch_create.py 中加 `_fix_empty_brackets()` 后置步骤 | 修复脚本，防止再次发生 |

## 预防措施

在批量建页脚本中加入后置清理步骤：

```python
def _fix_empty_brackets(content, page_label):
    """将 AI 删除自链接后遗留的空括号恢复为 page_label"""
    for pattern in ['《》', '「」', '『』']:
        if pattern in content:
            filled = pattern[0] + page_label + pattern[-1]
            content = content.replace(pattern, filled)
    return content
```

## WU 说明

10 WU（含扫描 2 WU + 语料回溯 5 WU + 验证 3 WU）。规模每翻倍增加 5 WU。
