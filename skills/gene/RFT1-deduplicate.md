---
id: RFT1-deduplicate
group: RFT
wu: 50
diff_limit: 合并后页面行数不定
sources: [shiji-kb]
applicable: true
priority: H-P1
scope: general
tags: [evolve, fix, entity, batch]
born: 2026-05-10---

# RFT1 deduplicate — 去重合并

**定义**：合并内容高度重叠的两个页面（如同一概念有两个词条），副页改为重定向。

## 前置条件

- 两个页面内容明显重叠（> 60% 相同信息）
- 经用户确认或 HKP10 扫描发现
- 有明确的"主页"和"副页"判断（通常内容更丰富的为主页）

## 执行步骤

1. 对比两页内容，确认哪个为主页
2. 将副页的**独有内容**合并到主页（append-only）
3. 主页更新完成后，将副页内容替换为 REDIRECT：
   ```markdown
   #REDIRECT [[主页id]]
   ```
4. 更新 pages.json 的 alias_index（副页 id → 主页 id）
5. 重建注册表

## 后置检查

- 副页仅含 REDIRECT 行
- 主页包含了副页的独有信息
- 反链检查：原链向副页的 wikilink 能否正确重定向
