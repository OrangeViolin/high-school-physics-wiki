---
id: QLT12-random-sample-diagnosis
group: QLT
wu: 20
diff_limit: 0行（只写队列，不修改 wiki 页面）
sources: [shiji-kb]
scope: general
applicable: true
priority: H-P3（每13轮）
tags: [detect, audit, quality, sample]
born: 2026-05-18
---

# QLT12 random-sample-diagnosis — 随机抽样诊断

**定义**：随机抽取 5 个 wiki 页面，对照 8 项标准化诊断清单逐项检查，发现的问题按类型写入对应队列，本轮不直接修复任何页面。

与 QLT1 的区别：QLT1 也做随机抽样，但侧重 Q-check（引文可追溯性、无据断言）；QLT12 是更全面的结构诊断，覆盖链接/标签/符号/Stub 等8个维度，每项写入不同队列。与 HKP62 的区别：HKP62 是全库脚本扫描，发现系统性问题；QLT12 是轻量人工随机采样，发现工具漏检的问题。

## 抽样方法

```bash
# Linux
ls docs/wiki/pages/*.md | shuf | head -5

# macOS
ls docs/wiki/pages/*.md | sort -R | head -5
```

**排除**：`type: list`、`type: redirect` 页面（无实质内容）。

## 8 项诊断清单

对每个抽到的页面，逐项检查：

| 编号 | 检查项 | 问题归入队列 |
|------|--------|------------|
| D1 | frontmatter 完整（id/type/label 三字段均有值） | housekeeping_queue.md P1 |
| D2 | 正文中人名/地名是否已链接（有 `[[wikilink]]`） | housekeeping_queue.md P1（走 BLK3/LNK2） |
| D3 | tags 字段非空且 ≥2 个 | housekeeping_queue.md P2（走 FLD3） |
| D4 | 有史料引文节，且引文有 PN 引注 | housekeeping_queue.md P1（走 QUO2） |
| D5 | 有无红链（`[[词]]` 目标页不存在） | housekeeping_queue.md P1（走 LNK2/LNK1） |
| D6 | 正文有无残留标注符号（`〖`、`⟦`、`〘`） | housekeeping_queue.md P1（走 LNT13） |
| D7 | stub 页是否长期无内容扩展（quality=stub 且 >7天未更新） | housekeeping_queue.md P2（走 HKP2） |
| D8 | 是否缺少与相关页面的交叉链接 | housekeeping_queue.md P3（走 LNK9） |

## 写入队列

每轮 5 页诊断完毕后，按优先级择优写入，**每轮最多 3 个新队列条目**（避免刷屏）：

```markdown
<!-- housekeeping_queue.md 追加格式 -->
- [ ] D2 | P1 | [[页面名]] | 正文有5处人名未链：X、Y、Z
- [ ] D4 | P1 | [[页面名]] | 史料引文节存在但无PN引注
- [ ] D6 | P1 | [[页面名]] | 正文第23行残留〖◆〗符号
```

**选择策略**：优先写 P0/P1 的发现；同轮 P2/P3 发现 ≥3 条才写一条。

## 执行步骤

1. 抽取 5 个随机页面
2. `head -50 docs/wiki/pages/页面名.md` 快速浏览
3. 逐项执行 D1–D8 检查（每页约 2 分钟）
4. 选取优先级最高的 ≤3 个发现写入队列
5. 本轮不执行任何修复

## 后置检查

- 5 页均已检查（可记录"本轮无发现"）
- 新增队列条目 ≤ 3 条
- 未修改任何 wiki 页面
