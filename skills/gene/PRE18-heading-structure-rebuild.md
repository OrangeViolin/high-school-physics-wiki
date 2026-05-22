---
id: PRE18-heading-structure-rebuild
group: PRE
wu: 25
diff_limit: 一次性完成全书标题层级映射
sources: []
scope: general
applicable: true
origin: ai-history PDF corpus 准备实践；ppx 工具将所有标题扁平化为 ##，需在 PN 赋号前恢复四级结构；2026-05 沉淀
tags: []
born: 2026-05-18
---

# PRE18 heading-structure-rebuild — 标题层级重建

**定义**：将 ppx 等 PDF 提取工具生成的扁平化标题结构（全部为 `##`）恢复为语义正确的四级层次，对照 PDF 目录页逐章映射，并将标题级别决策记录到 wiki BIRTH.md。是 PRE7（PN 全量标注）的前置步骤。

> 适用范围：PDF 提取工具（ppx 等）将标题扁平化的情况。若提取工具已正确识别标题层级，可跳过本步骤。

## 目标层次结构

```
# 书名（仅 1 处，通常是文件首行）
## 章（chapter）
### 节（section）
#### 小节（subsection）
```

具体层级数由本书结构决定，在 BIRTH.md 4-B 节确认。

## 执行步骤

> **执行前**：在 BIRTH.md 3-C 节确认本项目的语料底稿路径，赋值给 `CORPUS_FILE`。
> 底稿文件名因书而异，以下命令中的 `$CORPUS_FILE` 均指该路径。

### 步骤一：提取 PDF 目录页

从语料底稿中找到目录页区域，提取所有标题条目和缩进层级：

```bash
# 确认底稿路径（BIRTH.md 3-C 节已记录）
CORPUS_FILE="corpus/raw/<project>/<底稿文件名>"

# 在底稿中定位目录页（通常含大量数字和缩进）
grep -n "目录\|Contents\|CONTENTS" "$CORPUS_FILE"

# 手动复制目录区域到临时文件
# 目录格式通常为：  章节名称 ... 页码
```

### 步骤二：定位底稿中所有现有标题

```bash
# 列出所有 ## 标题及行号
grep -n "^#" "$CORPUS_FILE" | head -100
```

### 步骤三：逐章映射并替换

对照目录层级，将每个 `##` 替换为正确级别：

```python
# 半自动映射辅助脚本
# CORPUS_FILE 在执行前由操作者填写（对应 BIRTH.md 3-C 节记录的底稿路径）
import re, os

CORPUS_FILE = os.environ.get('CORPUS_FILE', 'corpus/raw/<project>/<底稿文件名>')

HEADING_MAP = {
    # '原标题文字': 目标层级（1-4）
    '第一章 引言': 2,          # ## 章
    '1.1 背景': 3,             # ### 节
    '1.1.1 起源': 4,           # #### 小节
    # ... 逐章填写
}

with open(CORPUS_FILE, 'r') as f:
    content = f.read()

def replace_heading(m):
    title = m.group(2).strip()
    for key, level in HEADING_MAP.items():
        if key in title:
            return '#' * level + ' ' + title
    return m.group(0)  # 未匹配则保持原样

content = re.sub(r'^(#{1,6}) (.+)$', replace_heading, content, flags=re.MULTILINE)

with open(CORPUS_FILE, 'w') as f:
    f.write(content)
```

### 步骤四：核验

```bash
# 检查各级标题数量是否合理
grep -c "^## " "$CORPUS_FILE"    # 应等于书中章数
grep -c "^### " "$CORPUS_FILE"   # 应等于节数
grep -c "^#### " "$CORPUS_FILE"  # 应等于小节数

# 检查是否有遗漏（仍为 ## 但应为更低层级的标题）
grep -n "^## " "$CORPUS_FILE"
```

### 步骤五：记录映射决策

在 wiki `BIRTH.md` 3-C 节记录：
- 本书的实际标题层次数（2级/3级/4级）
- 各层级的典型格式（如"第X章"/"X.X"/"X.X.X"）
- 特殊情况（如附录单独处理）

## 产出检验

- [ ] corpus.md 中 `# ` 标题仅 1 处（书名）
- [ ] `## ` 标题数量等于书中章数（含前言/附录）
- [ ] `### ` 和 `#### ` 标题数量与目录吻合
- [ ] 无遗留的扁平化标题（全部已映射）
- [ ] BIRTH.md 4-B 节已记录本书标题层次决策
