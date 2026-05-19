---
id: BLK5-batch-from-datasource
group: BLK
wu: 200
diff_limit: 每页≤80行；单次 ≤50页（超则分批）
sources: [shiji-kb]
scope: general
applicable: false
origin: shiji-kb 对话记录分析，2026-05（侯国页355页批量建页经验）
tags: []
born: 2026-05-17
---

# E5 batch-from-datasource — 结构化数据源批量建页

**定义**：从外部结构化数据（年表 JSON、制度表、人名录、索引库等）批量生成 wiki 页面，而非从 corpus 逐一搜索。

> **ai-history 当前不适用**（无同类结构化数据源），收录为迁移参考。

## 与 NEW1-create-page 的区别

| | NEW1-create-page | BLK5-batch-from-datasource |
|---|---|---|
| 来源 | corpus 搜索 + 人工判断 | 结构化数据库（JSON/CSV/KG）|
| 规模 | 单页，逐一执行 | 批量，一次 ≥ 50 页 |
| 内容结构 | 灵活，随 corpus 命中 | 统一模板，字段来自数据源 |
| 人工介入 | 每页需确认 | 仅首页模板验证后自动执行 |

## 前置条件

1. 存在结构化数据源（JSON/CSV），字段可映射到 wiki frontmatter
2. 数据源条目 ≥ 50 个（否则逐一 NEW1 更合适）
3. 已设计好**页面模板**：确定必要的 frontmatter 字段和正文节结构
4. 已通过 SCN6 质量门验证数据源无明显错误

## 执行步骤

### 阶段一：模板设计（每个数据源仅一次）

1. 从数据源抽取 3–5 个典型条目，人工建页（使用 NEW1）
2. 归纳共性结构 → 写页面模板（frontmatter + 正文节骨架）
3. 确定**歧义处理规则**（见下文陷阱）
4. 写生成脚本 `wiki/scripts/butler/batch_generate_<topic>.py`

### 阶段二：批量生成

```bash
# 生成（dry-run 先检查）
python3 wiki/scripts/butler/batch_generate_<topic>.py --dry-run --limit 10

# 确认无误后执行（分批，每批 ≤50 页）
python3 wiki/scripts/butler/batch_generate_<topic>.py --batch-size 50

# 每批完成后立即重建注册表
python3 wiki/scripts/add_page.py  # 通过 add_page.py 批量写入（脚本内调用）
python3 wiki/scripts/build_registry.py
```

### 阶段三：后效扫描

- 完成后立即运行 SCN7（wanted-pages-scan），发现批量建页带来的新红链
- 对生成页面抽查 10%，验证内容正确性

## 陷阱与对策

### 陷阱 1：单字/短名歧义

- **问题**：数据源中"壮"可能指"壮侯"也可能是其他实体
- **对策**：单字名须以复合形式（"壮侯"、"壮国"）建页；生成脚本中加 `expand_short_names()` 函数

### 陷阱 2：全文检索误报

- **问题**：在正文中检索国名时，"燕"字可能出现在不相关上下文中
- **对策**：`is_relevant()` 过滤——多字名须在 20 字窗口内与关键词共现；单字名须紧跟"侯"/"国"

### 陷阱 3：数据源本身的错误

- **问题**：数据源可能有录入错误（如人名混淆、年份偏差）
- **对策**：生成前用 SCN6 质量门预检；生成后记录置信度字段 `confidence: auto_generated`

### 陷阱 4：页面写入历史缺失

- **问题**：批量脚本若直接写文件，record_revision.py 不会自动调用
- **对策**：生成脚本必须**内部调用** `add_page.py`（而非直接写文件），确保修订历史完整

## 后置检查

```bash
# 检查新建页面数量
git diff --name-only HEAD | grep "docs/wiki/pages/" | wc -l

# 检查注册表完整性
python3 wiki/scripts/build_registry.py --check

# 抽查 5 个页面的修订历史
for slug in 页A 页B 页C; do
  python3 -c "import json; d=json.load(open(f'docs/wiki/history/{slug}.json')); print(d['latest_rev_id'])"
done
```

## WU 说明

200 WU 为单批次（≤50页）。分批执行时每批计 200 WU。
