---
id: BLK6-external-link-migrate
group: BLK
wu: 100
diff_limit: 每页≤20行；全库一次性操作
sources: [shiji-kb]
scope: general
applicable: true
origin: shiji-kb 对话记录分析，2026-05（HTML网站→wiki迁移经验）
tags: []
born: 2026-05-12
---

# E6 external-link-migrate — 外部链接批量迁移为 wikilink

**定义**：将 wiki 页面中指向旧外部 HTML 页面的链接，批量替换为 `[[wikilink]]` 格式，并通过别名索引正确解析显示名称。

> **一次性迁移操作**：适用于从其他系统（HTML 静态网站、旧 CMS 等）迁移到 wiki 的项目启动阶段。ai-history 当前不适用，收录为迁移参考。

## 背景

shiji-kb 在 2026-04-22 从 HTML 静态网站切换到 wiki。切换前，章节页面中的人物/地名链接格式为：

```markdown
[始皇](../entities/person.html#entity-qin-shihuang)
```

迁移后需转换为：

```markdown
[[秦始皇|始皇]]
```

## 前置条件

1. wiki 已有 `alias_index`（别名 → canonical slug 的映射表）
2. 旧外链的 URL 模式已知（可用正则识别）
3. 已有部分 wiki 页面（别名解析不依赖全量页面）

## 识别模式

常见需要迁移的链接格式：

```
Pattern 1: [显示名](../entities/*.html#entity-XXX)
Pattern 2: [显示名](../chapters/*.html)
Pattern 3: *外部索引*: [A](url), [B](url)  （列表行）
```

## 执行步骤

### 阶段一：扫描并统计

```bash
# 统计需要迁移的链接数量
grep -r '\]\(\.\.\/entities\/' docs/wiki/pages/ | wc -l
grep -r '\]\(\.\.\/chapters\/' docs/wiki/pages/ | wc -l
```

### 阶段二：别名解析规则

对每个外链的**显示名**（如"高祖"、"始皇"），按优先级解析：

1. **alias_index 精确匹配**："高祖" → `[[刘邦|高祖]]`
2. **无歧义 surface 兜底**：显示名本身就是某页面的 label → `[[显示名]]`
3. **黑名单**：已知歧义词且无法在当前语境确认 → 保留为红链 `[[显示名]]`，不强行解析

> **关键原则：保留红链而非删除**。无法解析的链接应生成 `[[显示名]]` 红链，让 SCN7 将其纳入 WantedPages 发现体系，而不是删除——删除会丢失发现信号。

### 阶段三：列表行清理

```
*外部索引*: [A](url), [B](url)
```

→ 删除整行（此类行是 HTML 渲染时的导出产物，wiki 模式下改用 wikilink 正文内嵌）

### 阶段四：执行替换

```bash
# 生成替换计划（dry-run）
python3 wiki/scripts/butler/migrate_external_links.py --dry-run --output plan.txt

# 审查替换计划（抽查至少 20 条）
head -50 plan.txt

# 执行（分批，每批 ≤100 文件）
python3 wiki/scripts/butler/migrate_external_links.py --batch-size 100

# 每批后补录修订历史
git diff --name-only HEAD -- ':(glob)docs/wiki/pages/**/*.md' | while read f; do
  slug=$(basename "$f" .md)
  python3 wiki/scripts/record_revision.py "$slug" \
    --summary "migrate: BLK6 外链转wikilink" --author butler
done
```

### 阶段五：运行 SCN7

迁移完成后立即运行 SCN7，发现迁移产生的新红链排行。

## 后置检查

```bash
# 确认旧格式链接已清零
grep -r '\]\(\.\.\/entities\/' docs/wiki/pages/ | wc -l  # 应为 0

# 检查 wikilink 数量增加
python3 -c "
import re, pathlib
count = sum(len(re.findall(r'\[\[', p.read_text())) 
            for p in pathlib.Path('docs/wiki/pages').rglob('*.md'))
print(f'wikilink 总数: {count}')
"

# 重建注册表（alias_index 可能需要更新）
python3 wiki/scripts/build_registry.py
```

## 陷阱

- **批量替换前必须干跑（dry-run）**：别名解析错误会批量污染页面，难以回滚
- **不要等所有页面就绪再建链接**：先建红链，后由 butler 按优先级填充目标页
- **`*外部索引*:` 行删除前确认无有效信息**：某些列表行可能包含 wiki 页面尚未收录的实体名
