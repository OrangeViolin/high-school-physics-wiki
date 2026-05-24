---
id: HKP38-soft-delete
group: HKP
wu: 5
diff_limit: 每次≤5页
sources: [shiji-kb]
scope: general
applicable: true
origin: shiji-kb 对话记录全量分析，2026-05（永不物理删除wiki页面的软删除策略）
tags: [edit]
born: 2026-05-12
---

# H38 soft-delete — 页面软删除

**定义**：对需要"删除"的 wiki 页面，通过**软删除**而非物理删除处理：将页面改为 `type: deleted` 空存根，或转为指向正确目标的 REDIRECT，永远保留文件以维护链接完整性。

## 为什么不物理删除

1. **链接完整性**：物理删除后，所有指向该页的 wikilink 变成断链
2. **历史可追溯**：git 历史保留了页面内容，但物理删除后更难找回
3. **SEO/书签**：已被外部引用或收藏的 URL 会变成 404
4. **误删风险**：软删除可随时撤销，物理删除不可逆

## 两种软删除模式

### 模式 A：空存根（type: deleted）

适用于：该页内容确实错误/重复，且无合适的重定向目标

```yaml
---
id: 错误词条名
type: deleted
label: （已删除）
description: 此页面已删除。
---

此词条已被删除。
```

### 模式 B：REDIRECT（指向正确词条）

适用于：该页是某词条的错误写法或别名，有正确目标

```yaml
---
id: 错误写法
type: redirect
redirect_to: 正确词条名
---

REDIRECT [[正确词条名]]
```

## 触发条件

- 发现意外建立的错误词条（typo、重复、不存在的概念）
- 词条合并（A 合并入 B）后 A 页需要处置
- queue.md 中某词条经过 SCN6 质量门判定不值得建页，但已有 stub 存在

## 执行步骤

```bash
# 模式 A：转为空存根
python3 wiki/scripts/edit_page.py 错误词条名 - --summary "HKP38: 软删除" --author butler << 'EOF'
---
id: 错误词条名
type: deleted
label: （已删除）
description: 此词条已被删除。
---

此词条已被删除。
EOF

# 模式 B：转为 REDIRECT（更推荐）
python3 wiki/scripts/add_page.py 错误写法 - --summary "HKP38: 软删除→REDIRECT" --author butler << 'EOF'
---
id: 错误写法
type: redirect
redirect_to: 正确词条名
---

REDIRECT [[正确词条名]]
EOF
```

## 注意事项

- **禁止 `rm` 或 `git rm` 删除页面文件**：这是项目铁律
- **优先选 REDIRECT**：只要有合理的重定向目标，REDIRECT 比空存根更好
- **从 queue.md 移除**：同步清理队列中对该词条的任务
- **backlinks 检查**：删除前用 `backlinks.json` 确认被引用次数，多次被引用时需先修复引用方

## WU 说明

5 WU / 页（含确认决策 2 WU + 写入 3 WU）。
