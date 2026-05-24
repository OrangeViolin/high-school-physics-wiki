---
id: HKP35-orphan-pn-merge
group: HKP
wu: 15
diff_limit: 每轮≤60处
sources: [shiji-kb]
scope: general
applicable: true
origin: honglou 对话记录全量分析，2026-05（批量修复227处独占行PN引注的经验）
tags: [edit]
born: 2026-05-12
---

# H35 orphan-pn-merge — 孤独 PN 行合并修复

**定义**：检测 blockquote 引文块内部**独占一行**的 PN 引注（`（NNN-PPP）` 单独成行），将其合并到紧前一行的末尾，消除格式噪声。

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


## 问题现象

```markdown
# 错误格式（PN 孤独成行）
> 这是一段原文引用内容……
> （005-123）

# 正确格式（PN 在引文末尾）
> 这是一段原文引用内容……（005-123）
```

孤独 PN 行由 butler 在某些建页/深化操作中生成，不影响解析但影响排版美观。

## 触发条件

- HKP10（全库健康扫描）报告"孤独 PN 行"计数 > 20
- 批量建页后的收尾清理
- 随机质检发现某页有此问题

## 执行步骤

### 步骤一：扫描全库统计

```python
import pathlib, re

pages = pathlib.Path('docs/wiki/pages')
pattern = re.compile(r'^>\s*（\d{3}-\d{3}(?:/\d{3})?）\s*$', re.MULTILINE)
orphan_pages = []
for f in pages.rglob('*.md'):
    text = f.read_text()
    matches = pattern.findall(text)
    if matches:
        orphan_pages.append((len(matches), f.stem))

orphan_pages.sort(reverse=True)
print(f'共 {sum(c for c,_ in orphan_pages)} 处，影响 {len(orphan_pages)} 页')
for count, slug in orphan_pages[:20]:
    print(f'  {count:3d}处  {slug}')
```

### 步骤二：批量修复

```python
import pathlib, re

pages = pathlib.Path('docs/wiki/pages')
# 匹配：blockquote 正文行 + 换行 + 孤独 PN 行
fix_pattern = re.compile(
    r'(^>[^\n]+)\n(^>\s*（\d{3}-\d{3}(?:/\d{3})?）\s*)$',
    re.MULTILINE
)

for f in pages.rglob('*.md'):
    text = f.read_text()
    if not fix_pattern.search(text):
        continue
    fixed = fix_pattern.sub(r'\1（\2）', text)
    # 需要通过 edit_page.py 写入
    # ...
```

**注意边界情况**：
- 引文块末尾的 PN 行（前面无正文行）→ 保留不动
- 多行引文只有最后一行后跟 PN → 合并到最后一行末尾
- PN 格式变体（`（NNN-PPP/QQQ）`、`（NNN-PPP至QQQ）`）都需处理

### 步骤三：验证修复效果

```bash
# 验证无残留
python3 -c "
import pathlib, re
p = re.compile(r'^> *（\d{3}', re.MULTILINE)
for f in pathlib.Path('docs/wiki/pages').rglob('*.md'):
    m = p.search(f.read_text())
    if m: print(f.name, m.group())
" | head -20
```

## 注意事项

- **不处理非 blockquote 的 PN 行**：正文中的独立 PN 引注行不在此动作范围内
- **PN 格式多样性**：不同项目的 PN 格式不同（ai-history 为 `（001-123）`），需调整正则
- **通过 edit_page.py 写入**：直接写文件违反项目铁律

## WU 说明

15 WU（含扫描 5 WU + 批量修复 10 WU）。影响页面多时可分批执行，每批 30 页约 5 WU。