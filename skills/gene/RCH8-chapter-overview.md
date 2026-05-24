---
id: RCH8-chapter-overview
group: RCH
wu: 60
diff_limit: 每次 1 个章节页
sources: [shiji-kb]
applicable: true
scope: classical-chinese
origin: shiji-kb W10q 章节语义块建设（2026-05 史记章节页实践）
tags: [edit]
born: 2026-05-14---

# RCH8 chapter-overview — 章节概览表建设

**定义**：为 `type=chapter` 页面补充结构化概览表格（`## 章节概览` 节），包含篇章类型、时段、主角、核心主题、关键事件、段落数、字数等元数据，作为整章导航摘要。

## 适用场景

- `type=chapter` 页面缺少 `## 章节概览` 节
- 周期性章节页巡检（每 20 轮扫描一次）
- 用户要求完善特定章节页

## 与 RCH1-enrich-content 的区别

RCH1 追加叙述性正文内容；RCH8 只建立结构化概览表格（属性/值对），不扩充叙述正文。

## 章节概览节格式

```markdown
## 章节概览

| 属性 | 内容 |
|---|---|
| **篇章类型** | 章/节/卷 类型标识 |
| **时段** | 起止年代或时间跨度 |
| **主角** | 主要人物（1-3 人）|
| **核心主题** | 一句话概括（不超过 20 字）|
| **关键事件** | 3-5 个关键事件名（可加 wikilink）|
| **段落数** | N 段 |
| **字数** | 约 N 字 |
```

### 项目自定义字段

各项目可在 `skills/gene/local/RCH8-chapter-overview.md` 中定义专属扩展字段：

| 项目 | 额外字段 |
|------|---------|
| shiji-kb | 对应章节 `[[NNN_X列传]]` |

## 数据来源

| 数据项 | 来源 |
|---|---|
| 篇章类型 | frontmatter `type` 或页面命名惯例 |
| 时段 | 知识图谱事件数据的时间范围 |
| 主角 | frontmatter 或正文首段 |
| 核心主题 | 基于引文内容概括（需理解后手写）|
| 关键事件 | 知识图谱事件数据筛选高权重事件 |
| 段落数 | `wc -l` 估算 |
| 字数 | `wc -c` 估算 |

## 执行步骤

### Step 1：确定目标

扫描 `type=chapter` 页中缺少 `## 章节概览` 的页面，按项目约定的优先级排序。

```bash
find docs/wiki/pages -name "*.md" | while read f; do
    if grep -q "^type: chapter" "$f" && ! grep -q "## 章节概览" "$f"; then
        echo "$f"
    fi
done | head -10
```

### Step 2：收集概览数据

逐项收集填入表格的数据。**核心主题**需读完引文内容后手写。

### Step 3：插入概览表

`## 章节概览` 节位于页面正文**第一节**（frontmatter 之后、其他 `##` 节之前）。

### Step 4：写入

```bash
python3 wiki/scripts/edit_page.py SLUG /tmp/with_overview.md \
    --summary "rch8: 补充章节概览节" --author butler
```

## 成功标准

- [ ] 概览表格格式正确（所有预定义字段有值）
- [ ] 关键事件加了 wikilink（若有对应页面）
- [ ] 核心主题是有意义的概括（非空洞描述）
- [ ] 每轮处理 ≤ 3 个章节页
