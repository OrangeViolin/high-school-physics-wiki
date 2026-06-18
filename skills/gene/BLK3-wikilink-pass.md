---
id: BLK3-wikilink-pass
group: BLK
wu: 50
diff_limit: 每页≤20行
sources: [honglou]
applicable: true
scope: general
tags: [edit]
born: 2026-05-10
---

# BLK3 wikilink-pass — 增量自动链接化

**定义**：扫描最近修改的页面，自动将正文中出现的实体名补充为 `[[wikilink]]`。

## 与 BLK2 的区别

BLK2 是对语料/章节原文的全量链接化；BLK3 是对 wiki 页面的**增量**链接化，每次只处理近期修改的页面，成本低。

## 前置条件

无（可随时运行，幂等）

## 执行步骤

```bash
# 增量处理（例行用，只处理近期修改页）
python3 wiki/scripts/butler/bulk_wikilink.py --since HEAD

# 全量处理（首轮或重建后用）
python3 wiki/scripts/butler/bulk_wikilink.py

# 预览（不写入）
python3 wiki/scripts/butler/bulk_wikilink.py --dry-run
```

## PN 引注格式约束

> **禁止范围写法**：不支持 `（001-008~001-009）`、`（001-008、001-009）`、`（001-008到001-009）` 等任何范围或列举格式。如需引用多个段落，应重复全括号：`（001-008）（001-009）`（来源：RFC-liangjing-0021）。

## 链接化规则

- 从 pages.json 构建 label+aliases → slug 映射
- **最长匹配优先**（避免嵌套）
- 保护区域：blockquote（不修改原文）、标题行、已有 `[[]]`、`::: query/details/image` 等 fence 块
- 跳过 `## 参见` / `## 相关词条` 之后的内容
- 不自链接（同页 label 不链自身）
- 不匹配 len < 2 的词
- 黑名单合并两个来源（RFC-memex-0047 方案A）：`local/deny_list.txt`（人工维护，不存在时跳过）+ `data/scan_blacklist.txt`（SCN28 自动维护，不存在时跳过）

## ⚠️ 作用范围：仅限 pages/*.md

wikify 标注**只允许**发生在 `docs/wiki/pages/（含分桶子目录）/*.md`（即 wiki 词条页面）上。  
其他一切文件均不得被 wikify，包括但不限于：

- `wiki/data/sentence_index/` — 书本原始语料
- `wiki/data/` 下其他数据文件
- `skills/` 技能文档
- `docs/wiki/history/` 历史记录
- BibTeX、引用块、frontmatter 字段值
- 任何非 `docs/wiki/pages/` 路径下的文件

## ⚠️ 写入铁律：bulk_wikilink.py 绕过了 record_revision.py

`bulk_wikilink.py` 内部使用 `path.write_text()` 直写文件，**不会**自动记录修订历史，运行后 recent 和 history 界面看不到变更。

**必须在脚本运行后立即补录历史**，对每个被修改的页面调用：

```bash
python3 wiki/scripts/record_revision.py <slug> \
  --summary "wikify: BLK3 增量自动链接化" \
  --author butler
```

或批量补录：

```bash
# 找出被修改的页面（与 HEAD 对比）
git diff --name-only HEAD -- ':(glob)docs/wiki/pages/**/*.md' | while read f; do
  slug=$(basename "$f" .md)
  python3 wiki/scripts/record_revision.py "$slug" \
    --summary "wikify: BLK3 增量自动链接化" --author butler
done
```

> 长期改进方向：将 `bulk_wikilink.py` 的写入逻辑替换为调用 `edit_page.py`。

## 后置检查

- 正文 wikilink 数量增加
- blockquote 中原文未被修改
- `recent.lite.jsonl` 中可见本次修改（验证历史已记录）
