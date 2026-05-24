---
id: BLK1-wiki-import
group: BLK
wu: 50
diff_limit: batch 5页
sources: [honglou]
applicable: true
scope: general
tags: [edit]
born: 2026-05-10
---

# BLK1 wiki-import — 外部百科导入

**定义**：从 Wikipedia 等外部来源广度优先爬取相关词条，导入 wiki。

## 入选标准（满足任一）

1. **项目特有实体**：在语料中出现的人物/机构/系统
2. **研究背景概念**：虽不在语料中但属研究领域的（如 AI 安全、对齐理论）
3. **人物补充信息**：语料 0 命中但有重要历史背景的人物

❌ **禁止导入**：非本项目领域的通用概念

## 爬取策略（广度优先）

1. 起始页：项目主题的 Wikipedia 页
2. 从起始页提取内链，筛选相关实体
3. 按"主题页 → 人物列表 → 具体实体"顺序入队
4. batch = 5，取队首 5 个候选执行

## 内容规范

- 语料有原文的实体 → 用 corpus_search 获取 + PN，Wikipedia 仅作补充
- 语料 0 命中的研究概念 → 可以 Wikipedia 为主源，标注 `quality: basic`
- 所有页面必须有 frontmatter + 参见节

## 写入铁律

> ⚠️ **所有页面必须通过 `add_page.py` 或 `edit_page.py` 写入，禁止直接写文件。**

- 新建页面：`python3 wiki/scripts/add_page.py <slug> - --summary "导入：..." --author butler << 'EOF' ... EOF`
- 更新已有页面：`python3 wiki/scripts/edit_page.py <slug> - --summary "..." --author butler << 'EOF' ... EOF`

两个脚本会自动调用 `record_revision.py`，确保 recent 和 history 有记录。

## 本项目适用性

可用于从 Wikipedia 补充 AI 历史研究者的传记背景（尤其是原书语料覆盖薄的人物）。需注意：原文有据的内容仍须 PN 标注。
