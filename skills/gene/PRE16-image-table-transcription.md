---
id: PRE16-image-table-transcription
group: PRE
wu: 30
diff_limit: 按实际需转录表格数量
sources: []
scope: general
applicable: true
origin: ai-history PN分配前预处理工作记录第六轮；2026-05 实践
tags: []
born: 2026-05-17
---

# PRE16 image-table-transcription — 图片即表格转录

**定义**：扫描所有 `:::image` 块，识别图片内容实为表格数据的情况，将其转录为 Markdown 表格并附在图片引用之后，保留图片作为视觉参照。

> 适用范围：PDF 来源 wiki。表格内容嵌入为图片是 PDF 排版的常见做法（尤其是含合并单元格的复杂表格）。epub 来源通常已有 HTML 表格，跳过此步骤。

## 判断标准：图片 vs 表格图片

| 情形 | 处理方式 |
|------|---------|
| 图片为示意图、照片、流程图、公式截图 | 保留 `:::image`，无需转录 |
| 图片内容为行列结构的数据（奖项表、对照表、人员表等） | 在 `:::image` 之后追加 Markdown 表格 |
| 图片含跨列/跨行合并单元格（spanning cell） | 标记 `<!-- TODO: complex table, manual transcription needed -->`，不强制自动处理 |

## 执行步骤

### 步骤一：列出所有图片引用

```python
import re
from pathlib import Path

def list_image_refs(pages_dir: str) -> list[dict]:
    """列出所有 :::image 块及对应图片路径"""
    refs = []
    for md_file in Path(pages_dir).rglob('*.md'):
        text = md_file.read_text()
        for m in re.finditer(r':::image[^\n]*fig="([^"]+)"[^\n]*', text):
            refs.append({
                'page': md_file.name,
                'fig': m.group(1),
                'line': text[:m.start()].count('\n') + 1,
                'has_table': bool(re.search(
                    rf':::image[^\n]*fig="{re.escape(m.group(1))}".*?\n(.*?:::table|.*?\|.*?\|)',
                    text[m.start():m.start()+500], re.DOTALL
                ))
            })
    return refs
```

### 步骤二：检查是否已有对应 Markdown 表格

```python
def check_missing_tables(refs: list[dict]) -> list[dict]:
    """找出有图片但无对应 Markdown 表格的候选"""
    candidates = [r for r in refs if not r['has_table']]
    print(f"候选图片（无配套表格）：{len(candidates)} 张")
    for r in candidates:
        print(f"  {r['page']} 第{r['line']}行: fig={r['fig']}")
    return candidates
```

### 步骤三：对照原始 PDF 判断内容类型

对每张候选图片：
1. 打开对应 PDF 页面（通过图片文件名推断页码，如 `87-1.png` → 第87页）
2. 判断内容类型（参考上方判断标准）
3. 记录决策：转录 / 保留 / 人工复查

### 步骤四：转录为 Markdown 表格

转录格式：

```markdown
:::image fig="87-1" caption="赫布兰奖历届获奖者" pn=NNN-PPP
:::

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


| 年份 | 获奖者 | 所属机构 |
|------|--------|---------|
| 1992 | … | … |
| … | … | … |
```

规则：
- `:::image` 块保留，作为视觉参照和 PN 锚定点
- Markdown 表格紧接 `:::` 结束行之后，无空行间隔
- 含跨行/跨列合并的表格：在 `:::image` 行内添加注释 `<!-- complex table -->`，仅保留图片，人工后续处理

### 步骤五：输出转录清单

```markdown
## 图片表格转录清单

| 图片 | 内容描述 | 行数 | 处理结果 |
|------|---------|------|---------|
| 87-1.png | 赫布兰奖（1992-2025） | 33行 | 已转录 |
| 327-1.png | 德雷弗斯批评4层分类表 | 4行 | 已转录 |
| 364-1.png | 麻省理工教授名单 | 8行 | 已转录 |
| 359-1.png | 教科书对照表（5本书） | 5行 | 已转录 |
| 222-1.png | 含合并单元格的架构图 | — | 人工复查 |
```

## 与相邻步骤的顺序关系

```
PRE15（图片质量修复）→ PRE16（图片表格转录）→ PRE9（文字校对）
```

PRE15 必须先完成（旋转错误的图片无法正确判断内容类型）。

## WU 说明

30 WU 基础（列出候选 5 WU + 逐图判断 10 WU + 转录 10 WU + 人工复查项 5 WU）。实际 WU 按需转录表格数量线性增加，每张复杂表格约增加 10 WU。