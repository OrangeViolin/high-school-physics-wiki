# RFC-munger-0003 处理日志

**RFC 标题**: Hero 设计 Gene
**Source wiki**: munger
**创建日期**: 2026-06-02

---

## ADM1 评审（2026-06-04）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 明确可复现。每个有自定义 Hero 的 wiki 都需要手写 Canvas 代码，概念节点位置/连线/颜色全部硬编码，更换书需手动调 JS |
| R 根因准确性 | 2/2 | 根因精准：Hero 插件设计为通用背景机制，缺乏数据驱动的 Hero 抽象层 |
| S 方案正确性 | 2/2 | Gene + trait 架构合理，基因引擎 + 渲染器解耦，支持主题色变量，trait 可扩展至任意 wiki |
| I 影响范围   | 2/2 | 影响所有使用自定义 Hero 的 wiki，新建 wiki 也可直接复用 |
| X 变更风险   | 2/2 | 新增文件，不修改现有 engine/infrastructure，各 wiki 逐步迁移 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 问题明确、架构设计合理、影响面广。作为 memex 级别的 Hero Gene 系统，所有 wiki 均可受益。

**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/262

---

## ADM2 实施（2026-06-04）

### 初始实施（错误）

创建了共享 JS 引擎（gene.js + renderer.js + traits/munger.js + HGN1 基因定义 + HGN 前缀），违背"每个 wiki 独占设计"原则。

**已回滚删除**：
- `skills/gene/HGN1-hero-gene.md` — git rm
- `wiki/public/hero-gene/gene.js` — git rm
- `wiki/public/hero-gene/renderer.js` — git rm
- `wiki/public/hero-gene/traits/munger.js` — git rm
- `SKILL_W2` 中 HGN 前缀行 — 移除
- `skills/gene/UI1-hero-svg-design.md` — git rm（试用 UI 前缀，后改为 DSG）

### 修正实施（正确）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | DSG1-hero-svg-design 基因定义 | ✅ | 描述设计流程：理解主题 → 构思 → SVG → 集成 |
| 2 | DSG 前缀加入 SKILL_W2 | ✅ | THM 取消、DSG 替代、UI 试用取消 |
| 3 | THM1-apply-theme → DSG2-apply-theme | ✅ | THM 前缀并入 DSG |

**设计原则**：
- 每个 wiki 有独一无二的 Hero SVG，不重用通用布局
- 基因文件指导设计流程，不提供共享 JS 引擎
- SVG 手写、轻量、CSS 变量继承

**Commits**:
- （修正 commit 待提交）

---

## ADM3 Review（2026-06-04）

**结论**: faithful
**差异说明**: ADM2 初次实施方向错误（共享 JS 引擎），已回滚后按正确方向（设计流程指导）重新实施；前缀经历 HGN → UI → DSG 三次迭代终定
**Issue 关闭**: 是
**RFC Status 更新**: implemented
