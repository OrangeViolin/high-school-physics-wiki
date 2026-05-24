---
id: FIX26-pn-index-repair
group: FIX
wu: 15
diff_limit: 每轮全库扫描
sources: [shiji-kb, ai-history]
scope: general
applicable: true
tags: [fix, pn, index, mapping]
born: 2026-05-24
---

# FIX26 pn-index-repair — PN 索引与父子关系完整性检查修复

**定义**：扫描已分配的 PN，检查父子关系完整性、PN→页面映射一致性、pn_prefix 与 chapter-order 对齐。**只报告不修复**（索引问题涉及全局重映射，需人工介入）。

> 执行时机：在 FIX24（定义格式检查）通过后、5-F（PN 检索源构建）之前执行。确认索引结构完好再构建检索源。
>
> **适用说明**：A 类（父子关系）和 C 类（pn_prefix 一致性）无需索引文件，适用于所有 wiki。B 类（PN 映射完整性）依赖 `pn-source.json` 索引文件，仅构建了该索引的 wiki 执行。

## 检查项

### A 类 — 父子关系完整性

检查 PN 父子段结构是否断裂（如子段 `[NNN-PPP-SSS]` 存在但父段 `[NNN-PPP]` 缺失）。

| 检查 | 检测方法 | 合格标准 |
|------|---------|---------|
| A1 父编号缺失 | 扫描所有带子缀的 PN（`NNN-PPP-SSS`），确认父段 `NNN-PPP` 存在 | 0 处缺少父编号 |
| A2 子编号不连续 | 同一父段下的子编号序列是否连续（001, 002, 003…） | 无跳号 |
| A3 子编号越界 | 子编号是否超出合理范围（如 100 可能异常） | 无异常值 |

**示例错误**：

```
行 224: 缺少父编号 [005-042]
  → 子编号: [005-042-001], [005-042-002], [005-042-003]
  → 建议：在行224之前插入 [005-042] 或将子段改为独立 PN
```

### B 类 — PN 映射完整性

检查各索引文件中 PN 条目的完整性和一致性。

| 检查 | 检测方法 | 合格标准 |
|------|---------|---------|
| B1 条目数一致 | `pn-source.json` 条目数 == 页面中 `[NNN-PPP]` 总数 | 数量一致 |
| B2 无重复条目 | PN 作为 key 在索引中唯一 | 0 重复 |
| B3 内容锚点可定位 | 索引中 PN 对应的段落内容在页面中存在 | 随机抽查 5 条通过 |

### C 类 — pn_prefix 一致性

检查 frontmatter pn_prefix 与 chapter-order 和实际编号是否一致。

| 检查 | 检测方法 | 合格标准 |
|------|---------|---------|
| C1 prefix 匹配 chapter-order | `ref/chapter-order.md` 中 NNN 与 frontmatter pn_prefix 逐条对照 | 100% 匹配 |
| C2 实际编号匹配 prefix | 页面中 `[NNN-` 的 NNN 与 frontmatter pn_prefix 一致 | 100% 匹配 |
| C3 无重复 prefix | 所有章节的 pn_prefix 唯一 | 0 重复 |

## 执行方法

### 索引扫描

```bash
# 检查父子关系（有脚本的话）
python3 wiki/scripts/lint_pn_parent_child.py --dir docs/wiki/pages/

# 检查 pn-source 与页面一致性
python3 wiki/scripts/verify_pn_source.py --source data/pn-source.json --dir docs/wiki/pages/

# 检查 pn_prefix 一致性
python3 wiki/scripts/lint_pn_prefix.py --dir docs/wiki/pages/ --order ref/chapter-order.md
```

### 人工核对

无脚本时逐项检查：

```bash
# 列出所有子段 PN
grep -rn '\[[0-9P][0-9P][0-9P]-[0-9][0-9][0-9]-[0-9][0-9][0-9]' docs/wiki/pages/

# 列出所有 pn_prefix
grep -rh 'pn_prefix:' docs/wiki/pages/ | sort | uniq -c

# 检查有无重复 prefix
grep -rh 'pn_prefix:' docs/wiki/pages/ | sort | uniq -d
```

## 验收标准

- A 类：0 处父子关系断裂
- B 类：索引条目数与实际 PN 数一致，无重复
- C 类：所有 pn_prefix 与 chapter-order 对齐，无冲突
- **全通过**后进入 5-F（构建 `pn-source.json`）

## 与现有基因的关系

| 基因 | 关系 | 说明 |
|------|------|------|
| PRE20-build-pn-source | 后继 | PRE20 构建 pn-source.json，FIX26 确保其原料完整 |
| QUO10-cross-chapter-pn-verify | 互补 | QUO10 检查编号连续性，FIX26 检查索引结构 |
| FIX24-pn-structure-verify | 前置 | FIX24 先确保定义格式正确，FIX26 再检查索引完整性 |
| PRE2-split-long-paragraph | 相关 | 拆分超长段落时可选择使用子段 PN（`NNN-PPP-SSS`）保留父子关系语义，FIX26 验证其结构完整性 |
