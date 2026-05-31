---
id: EVV7-type-fission-reflect
group: EVV
wu: 80
diff_limit: 每轮≤1个源 type 裂变，新 type 模板≤1个，迁移页面≤50页
sources: [wiki]
scope: general
applicable: true
tags: [evolve, detect, template, batch, type-system]
born: 2026-05-27
---

# EVV7 type-fission-reflect — 大型 type 裂变反思

**定义**：对页面数超过阈值的 type 执行内部异质性分析，判断是否应拆分出新 type；如需裂变，设计新 type 的 schema 模板，并批量迁移候选页面的 `type` 字段。每次调用只处理一个源 type。

## 与相关 gene 的边界

| Gene | 边界 |
|------|------|
| EVV4 | 纯规划层：分析并输出 CSV 方案，**不设计模板、不改文件** |
| ONT4 | 纯迁移层：按已知新 type 执行批量迁移，**不分析是否需要裂变、不设计模板** |
| EVV7 | 完整闭环：检测 → 审核 → 模板设计 → 迁移，每轮一个源 type |

## 触发条件

- Phase 6-F 开始时，对所有 type 扫描一次
- 手动指定某个 type 需要做裂变审查
- 触发阈值：源 type 页面数 ≥ 全库总页面数的 10%

## 执行步骤

### Step 1 — 扫描类型页面数分布

```python
import json
from collections import Counter

d = json.load(open('docs/wiki/pages.json'))
entries = {k: v for k, v in d['pages'].items()
           if v.get('type') not in ('chapter', 'overview', 'list')}
type_counts = Counter(v.get('type', '?') for v in entries.values())

print('类型页面数分布：')
for t, n in type_counts.most_common():
    threshold = max(1, round(sum(type_counts.values()) * 0.1))
    flag = f' ← 候选（≥{threshold}）' if n >= threshold else ''
    print(f'  {t}: {n}{flag}')
```

计算阈值 = `round(总页面数 × 10%)`（最小为 1）。列出所有达到阈值的 type 作为候选，**本轮选择其中一个**（优先选页面数最多的未审查 type）。

### Step 2 — 读取候选页面，分析内部异质性

读取源 type 下**全部页面**的 frontmatter（tags、description、aliases）和正文前 200 字，构建内容概貌矩阵。

**A. 标签聚类**

```python
from collections import Counter

slugs = [k for k, v in entries.items() if v.get('type') == TARGET_TYPE]
all_tags = []
for slug in slugs:
    tags = entries[slug].get('tags', [])
    all_tags.extend(tags)

tag_freq = Counter(all_tags).most_common(20)
print('高频标签：', tag_freq)
```

**B. 描述关键词聚类**

对所有页面的 description 做简单关键词提取，识别重复出现的主题词群（手动或用 jieba 分词）。

**C. 内容结构差异**

读取各页面的节标题列表，统计：
- 哪些节是全 type 共有的（→ 共性，不是分裂依据）
- 哪些节只在部分页面出现（→ 异质性信号）

**D. 分裂必要性判断**

满足以下条件时才建议分裂：

| 条件 | 说明 |
|------|------|
| 候选子群页面数 ≥ 8 | 新 type 须有足够体量 |
| 子群内容结构与母 type 其余页面差异明显 | 至少 3 个独有节标题，或描述主题词不重叠 |
| 子群有独立命名意义 | 能给出清晰的新 type 名称和一句话定义 |

**输出**：裂变方案草稿，含：
- 建议新 type 名称 + 定义
- 候选迁移 slug 列表（附理由）
- 预计迁移页面数
- 不分裂则说明原因，本 gene 终止

### Step 3 — 人工审核

将 Step 2 的裂变方案打印到屏幕，**暂停，等待人工确认**。

审核要点：
- 新 type 名称是否恰当
- 候选迁移列表是否有误判（需调整的从列表移出）
- 是否同意继续执行模板设计和迁移

**若否决** → 记录否决原因到日志，本 gene 终止。

### Step 4 — 设计新 type 模板

以审核确认的新 type 为目标，生成 `local/template/{new-type}-schema.md`：

**参考依据（按优先级）**：
1. 候选迁移页面中已有的共性节结构（从 Step 2-C 提取）
2. 同类型现有模板（如 `concept-schema.md`、`person-schema.md`）中可复用的框架
3. 必要的 frontmatter 扩展字段（该 type 独有的元数据）

**模板最低要求**：

```markdown
---
type: {new-type}
required_sections:
  - ## 简介
  - ## {新type专属节1}
optional_sections:
  - ## {可选节}
frontmatter_fields:
  required: [id, type, label, description]
  recommended: [{new-type专属字段}]
---

# {new-type} 模板

> 适用于：{一句话定义}

## 简介

（必填，100-300 字，说明此 {new-type} 的核心属性）

## {新type专属节1}

（节说明）
```

新模板写入 `local/template/{new-type}-schema.md`，**同时在对应 CLAUDE.md 的 Page Types 表中追加新 type 行**。

### Step 5 — 批量迁移元数据

对审核确认的候选迁移列表，逐页更新 frontmatter 中的 `type` 字段：

```python
import re, pathlib

MIGRATE_SLUGS = [...]  # 来自 Step 3 审核确认的列表
OLD_TYPE = '{source-type}'
NEW_TYPE = '{new-type}'

for slug in MIGRATE_SLUGS:
    # 找到页面文件
    matches = list(pathlib.Path('docs/wiki/pages').rglob(f'{slug}.md'))
    if not matches:
        print(f'  ⚠️  找不到 {slug}，跳过')
        continue
    path = matches[0]
    content = path.read_text()
    # 仅替换 frontmatter 中的 type 行
    new_content = re.sub(
        r'^(type:\s*)' + re.escape(OLD_TYPE) + r'\s*$',
        r'\g<1>' + NEW_TYPE,
        content,
        flags=re.MULTILINE
    )
    if new_content == content:
        print(f'  ⚠️  {slug} type 字段未变更，检查 frontmatter')
        continue
    path.write_text(new_content)
    print(f'  ✓  {slug}: {OLD_TYPE} → {NEW_TYPE}')
```

迁移完成后，重建注册表：

```bash
python3 wiki/scripts/build_pages_index.py
```

验证：统计新 type 的页面数是否等于迁移列表长度。

```python
d = json.load(open('docs/wiki/pages.json'))
new_count = sum(1 for v in d['pages'].values() if v.get('type') == NEW_TYPE)
print(f'{NEW_TYPE} 页面数：{new_count}（预期 {len(MIGRATE_SLUGS)}）')
```

### Step 6 — 写日志，打印核心结论

写入执行日志后，**立即将以下核心结论打印到屏幕**：

```
EVV7 — {source-type} 裂变反思完成
────────────────────────────────────────
新 type：{new-type}
定义：{一句话}
迁移：{N} 页（{source-type} 剩余 {M} 页）
模板：local/template/{new-type}-schema.md ✓
注册表：已重建
────────────────────────────────────────
日志：logs/gene-express/{filename}
```

## 输出清单

| 产出 | 位置 |
|------|------|
| 新 type 模板 | `local/template/{new-type}-schema.md` |
| 批量迁移后的页面文件 | `docs/wiki/pages/**/{slug}.md`（type 字段已更新）|
| 更新后的注册表 | `docs/wiki/pages.json` |
| CLAUDE.md Page Types 表（追加行）| 项目 `CLAUDE.md` |
| 执行日志 | `logs/gene-express/` |

## 后置检查

- [ ] 新 type 模板存在，结构完整
- [ ] 迁移页面数与确认列表一致
- [ ] 注册表已重建，新 type 条目出现
- [ ] CLAUDE.md Page Types 表已更新
- [ ] 源 type 剩余页面 frontmatter 无误（type 未被误改）

## 执行日志

**文件路径**：`logs/gene-express/YYYY-MM-DD-R{R}-EVV7-{source-type}-fission-{new-type}.md`

例：`2026-05-27-R42-EVV7-concept-fission-theory.md`
例：`2026-05-27-R42-EVV7-person-no-fission.md`（否决时）

**日志模板**：

```markdown
# EVV7 R{R} — {source-type} 裂变反思

- **日期**: YYYY-MM-DD
- **Wiki**: <wiki-name>
- **源 type**: {source-type}（原页面数 N）
- **结论**: 裂变 / 否决

## 内部异质性分析（Step 2）

### 标签聚类发现
{高频标签及其分布}

### 描述关键词聚类
{主题词群}

### 内容结构差异
{异质性节标题统计}

### 分裂必要性判断
- 候选子群页面数：N ≥ 8？{是/否}
- 内容结构差异明显？{是/否，列举证据}
- 新 type 有独立命名意义？{是/否}

**结论**：{建议裂变 / 不建议裂变，理由}

## 裂变方案（Step 2 草稿）

- 新 type 名称：{new-type}
- 定义：{一句话}
- 候选迁移列表（{N} 页）：
  - {slug1}：{理由}
  - {slug2}：{理由}
  - ...

## 人工审核结论（Step 3）

- 决定：{通过 / 否决}
- 调整：{从列表移出的 slug 及原因，或"无"}

## 新 type 模板设计（Step 4）

{新模板的核心结构说明，必选节列表}

## 迁移结果（Step 5）

| Slug | 结果 |
|------|------|
| {slug1} | ✓ / ⚠️ {问题} |
| ... | |

迁移成功：{N} 页
注册表验证：新 type {N} 页（预期 {M}）
```

## WU 说明

80 WU（扫描+异质性分析 20 / 裂变方案草稿 15 / 模板设计 20 / 批量迁移 15 / 验证+日志 10）。
