---
id: RCH5-thematic-synthesis
group: RCH
wu: 120
diff_limit: 每页≤80行
sources: [three-body]
applicable: true
tags: [edit]
born: 2026-05-12
origin: three-body 对话记录分析，2026-05（纪元生活指南/跨册婚恋制度变迁综合页建设经验）
scope: general

# RCH5 thematic-synthesis — 跨章主题综合页

**定义**：建立以**主题维度**（而非单一实体）为中心的综合性页面，系统整合跨越多章/多册的同类信息。这类页面不是描述某个具体人物/事件/概念，而是对一个社会维度或叙事主题进行横向综合。

## 与 NEW1-create-page 的区别

| | NEW1-create-page | RCH5-thematic-synthesis |
|---|---|---|
| 组织轴 | 单一实体（谁/什么）| **主题维度**（某个侧面的横向综合）|
| 来源 | 单词条的 corpus 命中 | **多章节跨越**的分散信息汇集 |
| 发现方式 | discover_by_broken_link / corpus 频率 | **人工规划**（自动工具无法发现）|
| 典型例子 | 叶文洁（person）、黑暗森林法则（law）| 威慑纪元的日常生活、各纪元婚恋制度变迁 |

## 三类常见主题综合页

### 类型 A：纪元生活指南

以特定纪元的**社会生活形态**为主题，覆盖日常生活、居住、交通、科技普及、家庭制度、文化氛围等维度。

```yaml
---
id: 威慑纪元生活图景
type: concept
label: 威慑纪元生活图景
tags: [威慑纪元, 社会, 日常生活]
description: 威慑纪元（约2100-2270年）普通人的社会生活形态综述。
books: [三体II, 三体III]
---
```

**节结构**：
```markdown
## 社会背景
（简述该纪元的宏观历史背景，1段）

## 居住与城市
## 交通与出行
## 科技与日常器物
## 家庭与婚恋
## 文化与娱乐
## 公元人的文化错位

## 相关词条
```

### 类型 B：跨册制度变迁

以**某一社会制度**（婚恋制度、教育制度、政治制度等）为主题，按纪元或历史阶段展示其演变。

```yaml
---
id: 三体宇宙婚恋制度变迁
type: concept
label: 三体宇宙婚恋制度变迁
tags: [社会, 婚姻, 制度变迁]
description: 从公元纪元到威慑纪元再到掩体纪元，人类社会婚恋制度的演变。
books: [三体I, 三体II, 三体III]
---
```

**节结构**：
```markdown
## 公元纪元（1960s-2070s）
## 大低谷与重建期
## 执剑纪元（2270s-2400s）
## 威慑纪元社会风貌
## 威慑崩溃后的新秩序

## 原文片段
## 相关词条
```

### 类型 C：主题概念群页

以某个**叙事主题**或**核心概念**为聚合点，收录围绕该主题的所有相关词条，并加以解析。

```yaml
---
id: 黑暗森林法则相关词条
type: concept  
label: 黑暗森林法则主题群
tags: [黑暗森林, 宇宙社会学]
description: 与黑暗森林法则紧密相关的概念、人物、事件综合。
---
```

## 执行步骤

### 步骤一：选题与规划

此类页面无法被自动工具发现，必须人工规划：
1. 确认该主题在 wiki 中有 ≥ 5 个相关词条（说明主题已有基础）
2. 确认该主题在 corpus 中跨越 ≥ 3 章（说明值得综合）
3. 确认不与现有词条重复（如已有"威慑纪元"词条，则不建同名页，改为"威慑纪元社会生活"）

### 步骤二：分维度 corpus 搜索

```bash
# 对主题的每个维度分别搜索
python3 wiki/scripts/butler/corpus_search.py "婚姻" --max 20
python3 wiki/scripts/butler/corpus_search.py "家庭" --max 20
python3 wiki/scripts/butler/corpus_search.py "子女" --max 15
# ...

# 按书册和时间轴组织搜索结果
```

### 步骤三：建页并链接

```bash
python3 wiki/scripts/add_page.py 页面名 - --summary "thematic-synthesis: 页面名" --author butler << 'EOF'
[完整内容]
EOF

# 建页后向相关词条添加互链
python3 wiki/scripts/edit_page.py 相关词条 - --summary "cross-link: 添加主题综合页链接" --author butler --enrich << 'EOF'
[在相关词条的参见节添加新建页的链接]
EOF
```

## 注意事项

- **此类页面无法被自动发现**：依赖人工领域知识规划，不能从 discover_by_broken_link 或 discover_corpus 获取候选
- **建议入队方式**：在 queue.md 中手动加入（P2），标注"主题综合：XXX"
- **避免与现有词条重叠**：建页前确认该主题的中心词条不已存在（如"威慑纪元"页已有详细内容，主题综合页应聚焦不同角度）
- **跨册必须有 corpus 支撑**：每个时间段/维度的描述必须有 PN 引注，不能纯靠模型知识

## WU 说明

120 WU（含多维度 corpus 搜索 + 综合写作 + 建页 + 互链）
