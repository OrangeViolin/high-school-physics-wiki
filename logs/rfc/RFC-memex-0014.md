# RFC-memex-0014: 从 shiji-kb W0–W14 迁移 7 个新基因 + 2 个 workflow 文档

- **来源 wiki**: memex（跨项目迁移分析）
- **创建日期**: 2026-05-18
- **GitHub issue**: https://github.com/baojie/memex/issues/61

---

## 问题描述

对 shiji-kb 的 W0–W14（含 W10a–W10y 共 37 个子 skill）做全面审计，发现 7 个有价值的能力尚未进入 memex 基因库：

1. **QUO21 PN句子对齐检测**：PN 编号正确，但摘录的是 PN 块第一句而非含实体的正确句——现有 QUO6/QUO7/SCN15 均只验证 PN 号，不检测句内定位偏差。
2. **QUO22 断言PN密度修复**：正文断言句/PN引注比 >5:1 时批量溯源追注——QUO2 是"添加引文"，但没有"密度检测→断言筛选→溯源→追注"流水线。
3. **COR9 离线引文真实性检测**：用 grep 验证引文字符串在干净原文文件中是否真实存在（anti-hallucination）——memex 完全没有任何基因做字符串层面的引文可验证性检查。
4. **RCH9 历代评价四段式模板**：太史公叙述视角 + 同代史学定论 + 后世争议 + 历史影响的结构规范——RCH4 是通用多视角，没有古籍专用历代评价节格式。
5. **QLT12 随机抽样诊断**：随机取5页 × 8项诊断清单，只写队列不直接修复——HKP62 是全库巡检，QLT1 是质量审计，都没有"轻量随机采样"模式。
6. **LNT13 标注符号清理**：清理从 KG 标注文件泄漏到 wiki 页面的 `〖◆〗〖;〗⟦⟧〘〙` 等符号——LNT8 检查标注**文件**格式，不处理 wiki **页面**中的标注泄漏。
7. **SCN26 实体洞察生成**：8类关联洞察（COLLAB/CONFLICT/LINEAGE/COMPARE/CHAIN/BLANK/CROSSREF/ANOMALY）+ 3种生成方法（共现/时空重叠/孤立节点）——SCN18 是 `scope: literary-fiction`，不覆盖古籍场景。

另外，shiji-kb 的 **W8 精品页建设方法论** 和 **W13 史记全文覆盖查验** 不适合单个基因，应整理为 workflow 文档（含跨基因编排说明）。

---

## 根因分析

shiji-kb 是在 memex 基因库成熟前独立开发的。2026-05-10 基因库拆分时只迁移了"通用性已明确"的部分，W10 子 skill 的细粒度能力（PN 句子对齐、断言密度、引文可信性检测、标注符号清理）和 classical-chinese 专用方法论（历代评价模板、实体洞察生成）被遗漏。

---

## 方案

### A. 新建 7 个基因文件

| 基因 ID | scope | WU | 来源 skill |
|--------|-------|-----|-----------|
| `QUO21-pn-sentence-alignment-check` | classical-chinese | 30 | W10l §渠道4 |
| `QUO22-assertion-pn-density-fix` | classical-chinese | 40 | W10s (H19) |
| `COR9-offline-citation-integrity` | classical-chinese | 50 | W6 §2.1 |
| `RCH9-historical-evaluation-section` | classical-chinese | 40 | W8 历代评价模板 |
| `QLT12-random-sample-diagnosis` | general | 20 | W10g (H6) |
| `LNT13-annotation-symbol-cleanup` | classical-chinese | 30 | W10p (H15) |
| `SCN26-entity-insight-generate` | classical-chinese | 30 | W14 |

### B. 新建 2 个 workflow 文档

| 文件 | 对应 shiji skill |
|------|----------------|
| `ref/spec/workflow-premium-page-build.md` | W8 精品页建设方法论（去掉 KG 路径，保留方法论） |
| `ref/spec/workflow-corpus-sentence-coverage.md` | W13 史记全文覆盖查验（去掉 shiji 路径，保留设计思路） |

### C. 更新 README.md 基因统计行

更新 `skills/gene/README.md` 头部统计数字（classical-chinese +7）。

### D. 更新 RFC README 索引

在 `logs/rfc/README.md` 的"八、基因库扩充"分组追加本 RFC 条目。

---

## 影响范围

- 新增文件：7 个基因 + 2 个 workflow 文档（共 9 个新文件）
- 修改文件：`skills/gene/README.md`（统计行）、`logs/rfc/README.md`（索引行）
- 不修改：现有基因、W 系列 skill、shiji-kb 任何文件
- 适用项目：`classical-chinese` scope 覆盖 shiji-kb、tongjian；`general` scope 覆盖所有 wiki

---

## 风险评估

- **低**：全部为新增文件，不修改现有基因，无回归风险
- **低**：workflow 文档已去除 shiji-specific 路径，只保留方法论，不会误导其他 wiki

---

## ADM1 评审（2026-05-18）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 7 项能力缺口均有具体 shiji skill 来源和 memex 现有基因对比支撑，缺口清晰 |
| R 根因准确性 | 2/2 | 根因明确：2026-05-10 拆分时未做跨项目细粒度审计，shiji W10 子 skill 被整体忽略 |
| S 方案正确性 | 2/2 | 全部为新建文件，无修改现有基因；scope 分配合理（classical-chinese / general）；workflow 文档已去除 shiji 私有路径 |
| I 影响范围   | 2/2 | 7 基因覆盖 shiji-kb 和 tongjian（classical-chinese），QLT12 覆盖所有 wiki；workflow 为方法论参考 |
| X 变更风险   | 2/2 | 全部新增文件，零覆盖风险；workflow 为文档，不影响任何自动化流程 |
| **总分**     | **10/10** | |

**决策**: accept ✅
**理由**: 缺口真实、来源充分、方案保守（只新增不修改）、风险极低。7 个新基因直接填补 anti-hallucination 检测、古籍引文质量、洞察发现三个空白方向。
**规范预检**: OK（新基因沿用已有前缀命名约定，ID 不与现有序号冲突）
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/61

---

## ADM2 实施（2026-05-18）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 新建 `QUO21-pn-sentence-alignment-check.md` | ✅ | scope: classical-chinese，WU 30 |
| 2 | 新建 `QUO22-assertion-pn-density-fix.md` | ✅ | scope: classical-chinese，WU 40 |
| 3 | 新建 `COR9-offline-citation-integrity.md` | ✅ | scope: classical-chinese，WU 50 |
| 4 | 新建 `RCH9-historical-evaluation-section.md` | ✅ | scope: classical-chinese，WU 40 |
| 5 | 新建 `QLT12-random-sample-diagnosis.md` | ✅ | scope: general，WU 20 |
| 6 | 新建 `LNT13-annotation-symbol-cleanup.md` | ✅ | scope: classical-chinese，WU 30 |
| 7 | 新建 `SCN26-entity-insight-generate.md` | ✅ | scope: classical-chinese，WU 30 |
| 8 | 新建 `ref/spec/workflow-premium-page-build.md` | ✅ | W8 方法论，去除 shiji 专属路径 |
| 9 | 新建 `ref/spec/workflow-corpus-sentence-coverage.md` | ✅ | W13 架构设计，去除 shiji 专属路径 |
| 10 | 更新 `skills/gene/README.md` 统计行 | ✅ | 306→313，classical-chinese 64→71，general 203→204 |
| 11 | 更新 `logs/rfc/README.md` 索引 | ✅ | 八、基因库扩充 追加本 RFC 条目 |

---

## ADM3 Review（2026-05-18）

**检查清单**：

```
✅ 1. QUO21-pn-sentence-alignment-check.md — 含检测脚本、修复规则、后置检查
✅ 2. QUO22-assertion-pn-density-fix.md — 含候选扫描脚本、PN格式规范
✅ 3. COR9-offline-citation-integrity.md — 含验证目标说明、严重等级、自动修复流程
✅ 4. RCH9-historical-evaluation-section.md — 含四段式结构、写作原则、禁止操作
✅ 5. QLT12-random-sample-diagnosis.md — 含8项诊断清单、队列写入规则
✅ 6. LNT13-annotation-symbol-cleanup.md — 含符号规则表、clean_annotations.py脚本
✅ 7. SCN26-entity-insight-generate.md — 含8类洞察类型、3种生成方法、条目格式
✅ 8. ref/spec/workflow-premium-page-build.md — 5步流程、质量门槛、相关基因索引
✅ 9. ref/spec/workflow-corpus-sentence-coverage.md — 4阶段流程、句子ID格式、健康度指标
✅ 10. README.md 统计更新正确（+7基因，classical-chinese 64→70 +6，general 203→204 +1，总 306→313）
✅ 11. RFC README 索引已追加
```

**结论**: faithful
**Issue 关闭**: 待 GitHub issue 创建后关闭
**RFC Status**: implemented
