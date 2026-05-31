---
id: BLK4-semantic-wikilink-pass
group: BLK
wu: 80
diff_limit: 每页≤30行
sources: [shiji-kb]
scope: general
applicable: true
tags: [edit]
born: 2026-05-11
---

# BLK4 semantic-wikilink-pass — 语义实体链接化

**定义**：用语义判断逐句识别 wiki 页面正文中的实体，对未标注者补充 `[[wikilink]]`。无论该实体是否已有页面，均建立链接。

## 与 BLK3 的区别

| 维度 | BLK3 | BLK4 |
|------|------|------|
| 匹配方式 | 字典硬匹配（pages.json） | 语义判断（LLM 逐句阅读） |
| 覆盖范围 | 仅已有页面的实体 | 所有应被链接的实体，含无页面者 |
| 漏标原因 | 别名不全、字典缺失 | — |
| 输出 | 直接写入 | 直接写入 |

BLK3 先跑可减少 BLK4 工作量，但 BLK4 可单独运行。

## 前置条件

- 目标页面已存在于 `docs/wiki/pages/`
- 目标明确（单页或指定页面列表）

## 执行步骤

### Step 1 — 读取页面

```bash
cat $(find docs/wiki/pages -name "<slug>.md" | head -1)
```

### Step 2 — 确定 prose 行范围

跳过以下行，**不做任何修改**：

- frontmatter（`---` 之间）
- 标题行（`#` 开头）
- blockquote 行（`>` 开头）——**原文引用，绝对不改**
- 表格行（`|` 开头）
- 无序/有序列表的项目符号（`-`/`*`/数字 开头）但列表**正文**部分（bullet 后的文字）可识别
- `## 参见` / `## 相关词条` 节之后的全部内容
- frontmatter 字段值

### Step 3 — 逐句语义实体识别

对每一条 prose 行，用语义判断识别以下类别的实体：

| 类别 | 示例 |
|------|------|
| 人名（含英文、中文、缩写） | 图灵、Herbert Simon、卡尔纳普 |
| 系统/程序名 | 逻辑理论家、深蓝、LISP |
| 机构名 | 兰德公司、卡内基-梅隆大学、贝尔实验室 |
| 理论/假说名（有专有名词性质的） | 物理符号系统假说、边界理性 |
| 重要事件（有专有名词性质的） | 达特茅斯会议 |
| 著作/论文名（书名号/斜体形式的） | 《感知机》 |

**不链接**以下类型（同 BLK3 黑名单逻辑，但语义判断，不依赖列表）：

- 通用名词：框架、方法、算法、系统、知识、模型、搜索、结构……
- 形容词性短语：重要的、核心的……
- 已有 `[[]]` 包裹的实体

**长度规则**：实体名 ≥ 2 字（字符）才链接。

### Step 4 — 判断链接目标 slug

对每个识别出的实体：

1. **查 pages.json**：用 label 和 aliases 匹配，找到 slug。
   - 若找到且 slug ≠ 显示文字：写 `[[slug|显示文字]]`
   - 若找到且 slug = 显示文字：写 `[[slug]]`
2. **未找到**：直接写 `[[显示文字]]`（成为 wanted page，由 SCN1 后续收集）

```bash
# 快速查已有 slug
python3 -c "
import json
from pathlib import Path
data = json.loads(Path('docs/wiki/pages.json').read_text())
pages = data['pages']
# 构建 label+aliases → slug 映射
m = {}
for slug, meta in pages.items():
    if meta.get('type') == 'chapter': continue
    lb = meta.get('label', slug)
    m[lb] = slug
    for a in meta.get('aliases', []):
        m.setdefault(a, slug)
entity = '<实体名>'
print(m.get(entity, '未找到'))
"
```

### PN 引注格式约束

> **禁止范围写法**：不支持 `（001-008~001-009）`、`（001-008、001-009）`、`（001-008到001-009）` 等任何范围或列举格式。如需引用多个段落，应重复全括号：`（001-008）（001-009）`（来源：RFC-liangjing-0021）。

### Step 5 — 写入（铁律）

> ⚠️ **禁止用 `p.write_text()` / Edit / Write 直接写文件。** 直接写会绕过 record_revision.py，导致 recent 和 history 界面看不到修改。

构造修改后的完整页面内容，必须通过 `edit_page.py` 写入（它会自动调用 record_revision.py）：

```bash
python3 wiki/scripts/edit_page.py <slug> - \
  --summary "wikify: BLK4 语义补全实体链接" \
  --author butler \
  --allow-citation-edit << 'EOF'
[修改后的完整页面内容]
EOF
```

**批量处理时**：在脚本内部对每个页面调用 `edit_page.py`，而不是循环 `p.write_text()` 后补跑 `record_revision.py`（后者是亡羊补牢，容易遗漏）。

`--allow-citation-edit` 仅为通过安全检查，**不得修改 blockquote 内容**。

## 质量控制

执行完成后，在原行上验证：

- 新增的 `[[]]` 是否指向正确实体（非错误匹配）
- blockquote 内容是否完全未改动
- frontmatter 是否完整保留
- 原有 `[[]]` 是否未被破坏（不得出现 `[[[` 或 `]]]`）

若发现错误匹配（如将"认知"链到"认知科学"导致语义偏差），手动回退该链接并不再链接。

## 幂等性

同一页面多次执行结果相同（已有 `[[]]` 的实体不重复包裹）。

## 后置检查

```
[BLK4] <slug>：识别实体 X 个，新增链接 Y 个，已有页面 A 个，wanted page B 个
```
