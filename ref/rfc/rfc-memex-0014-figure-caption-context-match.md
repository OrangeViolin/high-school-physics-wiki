# RFC-memex-0014: 基于图注+上下文语义的配图基因

- **Source wiki**: aima
- **Target**: `skills/gene/IMG10-find-fig-by-context.md`（新建）
- **Status**: implemented
- **Date**: 2026-05-19
- **Issue**: https://github.com/baojie/memex/issues/85

## Problem

2026-05-19 对 AIMA wiki 进行批量配图，两个阶段产生了截然不同的结果：

**Phase 1（错误方法）**：使用关键词匹配 + 章节级映射。对 337 个已有页面批量插入插图。结果大量页面配图与内容不相关——例如 AC-3（弧一致性算法）配上了博弈树图 Fig-074，Viterbi 配上了激活函数图 Fig-321。用户评价："插入的图很多都不太对。插入图的逻辑是完全错误的。"

**Phase 2（正确方法）**：改用图注 + 紧邻上下文匹配。从 29 个 chapter 文件中提取了 428 张图的完整索引（含图注 + 前后各 3-5 行上下文）。人工审核映射表，只为 58 个页面配了直接相关的插图，其余 278 个页面的错误配图全部清除。

核心问题：**如何可靠地为 wiki 页面找到书中插图？**

## Root cause

Phase 1 失败的关键原因：

1. **章节级映射太粗**：认为"某个概念出现在 Ch.N，所以 Ch.N 的所有图都相关"。但一章涵盖多个主题，图只配特定段落。
2. **关键词匹配不可靠**：图注文字短（通常 5-15 词），与页面内容共享的通用术语（search、learning、network）导致大量误配。
3. **忽略图的上下文**：图周围的 3-5 行正文往往包含关键限定信息（"Figure X shows..."），而这些信息不在图注中。

## Proposed change

在 `skills/gene/` 下新建 `IMG10-find-fig-by-context.md` 基因，封装基于图注+上下文的配图方法。

### 基因输入

| 字段 | 类型 | 说明 |
|------|------|------|
| `page_id` | string | wiki 页面 ID（slug） |
| `page_content` | string | 页面正文内容 |
| `chapter_files_path` | string | chapter 文件所在目录 |

### 算法流程

```
1. 解析页面内容，提取核心概念（排除停用词、通用 AI 术语）
2. 从 chapter 文件中提取所有插图索引（图注 + 上下文）
3. 对每张插图：
   a. 计算图注与页面概念的语义重叠
   b. 计算上下文（前 3 行 + 后 3 行）与页面概念的语义重叠
   c. 加权得分 = 图注得分 × 0.4 + 上下文得分 × 0.6
4. 按得分降序排列
5. 若最高分低于阈值（建议 0.3）→ 不配图
6. 返回匹配的插图列表（最多 3 张，需人工确认）
```

### 基因输出

```yaml
figures:
  - number: 168
    file: images/Fig-168.jpg
    caption: "The figure illustrates a simple Bayesian network."
    chapter: 13
    relevance_score: 0.85
    reason: "图注直接描述 Bayesian network 结构"
```

### 错误预防

- **无直接相关则不配图**：避免强行为每个页面找图（stub 页面不配图）
- **人工审核机制**：每次配图后输出映射表供人工审核
- **避免多义词误配**：`network`、`tree` 等通用术语需结合上下文判断
- **插图索引缓存**：`/tmp/fig_index.json` 格式可复用

## 与现有基因的冲突

| 基因 | 关系 |
|------|------|
| IMG1-fetch-image | 从 Wikimedia 获取配图，不冲突 |
| IMG8-batch-image-quality | 批量图片质量检查，可配合使用 |

## 适用范围

- **primary**: AIMA wiki（有完整结构化 chapter 文件 + 插图）
- **applicable**: 其他包含结构化教材章节的 wiki

## Implementation

**Review**: faithful
**Date**: 2026-05-19
**Commits**:
- baojie/memex@53e563ca7ac4172970aed191b54f94486e962a77: feat(gene): implement RFC-memex-0014 — IMG10 基于图注+上下文配图基因
