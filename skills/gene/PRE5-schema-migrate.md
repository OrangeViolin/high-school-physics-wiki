---
id: PRE5-schema-migrate
group: PRE
wu: 40
diff_limit: 每轮≤全库一次（分批执行）
sources: [shiji-kb]
scope: general
applicable: true
origin: shiji-kb logs/reflection/2026-03-20_batch_review_108_112_summary.md（旧格式⟦◈X⟧→〖[X〗的系统性迁移），CHANGELOG 2026-04-20（v2.5符号体系升级），2026-05
tags: []
born: 2026-05-12
---

# PRE5 schema-migrate — Schema 版本迁移

**定义**：当 wiki 规范（frontmatter 字段名、type 取值、内容格式约定）发生版本升级时，系统性地将全库已有页面从旧规范迁移到新规范，保持全库一致性，防止新旧混用。

## 典型触发场景

- **type 字段重命名**：`organization` → `org`，或新增 `landmark`/`failure` 等 type
- **frontmatter 字段变更**：新增必要字段（如 `affiliation`）、废弃旧字段
- **PN 格式变更**：从 `(001-123)` 改为 `（001-123）`（全角括号）
- **链接格式变更**：内联外链格式 → wikilink 格式
- **内容格式约定**：如"节标题必须用 ##，不用 ###"的全库统一

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


**shiji 案例**：动词标注格式 `⟦◈击⟧`（v2.7 旧格式）→ `〖[击〗`（v2.8 新格式），5章共431处旧格式残留，分批处理。

## 执行步骤

### 步骤一：评估迁移范围

```bash
# 统计旧格式出现次数和分布
python3 -c "
import pathlib, re

pages = pathlib.Path('docs/wiki/pages')
old_pattern = re.compile(r'OLD_FORMAT_REGEX')
hits = {}
for f in pages.rglob('*.md'):
    text = f.read_text()
    matches = old_pattern.findall(text)
    if matches:
        hits[f.stem] = len(matches)

total = sum(hits.values())
print(f'影响范围: {len(hits)} 页, 共 {total} 处')
for slug, count in sorted(hits.items(), key=lambda x: -x[1])[:20]:
    print(f'  {slug}: {count}处')
"
```

**决策依据**：
- < 20 处 → 手动修改，不需要脚本
- 20-500 处 → HKP40 三阶段修复法（自动 → TSV → 延迟）
- > 500 处 → 编写专用迁移脚本，分批执行

### 步骤二：建立映射规则

```python
MIGRATION_RULES = [
    # 规则格式：(描述, 正则, 替换, 置信度)
    ('type重命名', r'\btype: organization\b', 'type: org', 'HIGH'),
    ('PN格式全角化', r'\((\d{3}-\d{3})\)', r'（\1）', 'HIGH'),
    ('旧节标题', r'^#### ', '### ', 'MED'),  # 需要上下文判断
]
```

**置信度分级**：
- `HIGH`：正则精准匹配，无歧义 → 直接自动修复
- `MED`：需要上下文验证 → 生成 TSV 人工审查
- `LOW`：存在歧义 → 逐页手工处理

### 步骤三：干跑验证

```bash
# 先 dry-run，看到底会修改哪些内容
python3 wiki/scripts/migrate_schema.py --dry-run --rule type-rename

# 输出示例：
# 会修改 23 个文件
# 示例: 人工智能.md 第2行: type: organization → type: org
# 示例: 深度学习.md 第3行: type: organization → type: org
```

**dry-run 必须通过人工审查**，确认替换逻辑正确，再执行。

### 步骤四：备份 + 执行

```bash
# 自动备份（脚本应内置）
git add docs/wiki/pages/ && git commit -m "PRE5: 迁移前快照，schema v2.x→v3.x"

# 分批执行（每批 50 页，避免单次改动太大）
python3 wiki/scripts/migrate_schema.py --apply --rule type-rename --batch-size 50

# 每批完成后验证
python3 wiki/scripts/validate_pages.py --check-schema
```

### 步骤五：验证迁移完整性

```bash
# 确认旧格式已归零
python3 -c "
import pathlib, re
pages = pathlib.Path('docs/wiki/pages')
old_pattern = re.compile(r'OLD_FORMAT_REGEX')
remaining = [(f.stem, old_pattern.findall(f.read_text())) 
             for f in pages.rglob('*.md') 
             if old_pattern.search(f.read_text())]
print(f'残留旧格式: {sum(len(m) for _, m in remaining)} 处')
for slug, matches in remaining[:10]:
    print(f'  {slug}: {matches[:3]}')
"
# 目标：0 处残留
```

### 步骤六：更新 CLAUDE.md 文档

```bash
# 将新规范写入 CLAUDE.md 或相关规范文档
# 废弃的旧规范加注释：（已废弃，见 PRE5 执行记录 YYYY-MM-DD）
```

## 已知陷阱

| 陷阱 | 说明 | 解决 |
|------|------|------|
| 正则误匹配注释 | 注释中的旧格式示例被当成真实内容修改 | 检查行首是否以 `#` 开头 |
| blockquote 内容不应迁移 | 原文引用中的旧格式是 surface form | 跳过 `>` 开头的行 |
| 部分迁移更难维护 | 旧新混用比全旧更难追踪 | 每次迁移必须完整，不允许中途停止 |
| REDIRECT 页需同步更新 | 迁移 type 时 REDIRECT 页的 redirect_to 字段不受影响，但其他字段需同步 | 迁移后检查 REDIRECT 页 |

## 迁移记录

每次 schema 迁移后，在 `wiki/memory/schema-migration-log.md` 追加记录：

```markdown
## 2026-05-12: type-rename v1→v2

- 规则: organization → org
- 影响: 23 页
- 执行者: butler
- 验证: ✅ 旧格式归零
```

## WU 说明

40 WU（含范围评估 10 WU + 规则建立+干跑 15 WU + 执行+验证 15 WU）。规模每翻倍增加 10 WU。