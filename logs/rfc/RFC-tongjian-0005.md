# RFC-tongjian-0005 处理日志

**RFC 标题**: PN 颗粒度全书反思 — 词条发现 Gene 标准化
**Source wiki**: tongjian
**创建日期**: 2026-05-22

---

## ADM1 评审（2026-05-22）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 13,467 PN 反思、8,007 待建实体、977 mislink 的真实数据支撑；"每卷 0-3 处"→"每 PN 平均 2-3 个"的量级跃升已在 tongjian 验证 |
| R 根因准确性 | 2/2 | 三层根因（匹配盲区/粒度太粗/无标准流程）定位准确；"发现是语义理解问题，不是字符串匹配问题"是核心判断 |
| S 方案正确性 | 2/2 | Gene 三要素（工作规范/输出格式/陷阱清单）来自实战沉淀；7 条陷阱均有具体表现和纠正方式 |
| I 影响范围   | 2/2 | 适用于所有有原始语料的 wiki；作为 memex 标准 gene 后 honglou/aima/investor 等均可复用 |
| X 变更风险   | 2/2 | 纯新增（新 skill 文件 + CONSTITUTION.md 追加），不修改已有 gene；butler 集成为可选行动类型 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: tongjian 实战数据充分，根因分析正确，方案以标准化 gene 解决跨 wiki 可复用性问题，变更为纯追加，无风险。
**规范预检**: OK（butler 规范目标文件 ADM2 实施时核实具体路径）
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/126

---

## ADM2 实施（2026-05-22）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 新建 PN 反思 gene 规范文件 | ✅ | `skills/gene/SCN29-pn-reflect-discover.md`（RFC 提议 SKILL_W11，按 SCN 前缀规范纠正） |
| 2 | CONSTITUTION.md gene 规范新增 | ✅ | §3.3 追加"已升格 memex 通用 gene"表 |
| 3 | butler 规范新增 pn-reflect 行动类型及 WU 成本 | ✅ | SKILL_W2 WU 成本表新增 SCN29 50 WU/PN |

**Commits**:
- `868c9c923fe7840e67e38ccfe33167338a7064d3`: implement RFC-tongjian-0005: PN 颗粒度反思发现 gene 标准化（SCN29）

---

## ADM3 Review（2026-05-22）

**结论**: faithful（含规范纠正：SKILL_W11 → skills/gene/SCN29，SKILL_W 系列为 butler 框架文件，gene 定义应在 skills/gene/ 目录）
**差异说明**: 路径纠正有据，按项目规范落地
**Issue 关闭**: 是
**RFC Status 更新**: implemented

---
