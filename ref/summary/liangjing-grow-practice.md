# 两京十五日 GROW 全周期实践沉淀

> **来源**: liangjing wiki（单部小说锚定）GROW Phase 0–10 全周期（R1–R301, 2026-05-30 ~ 06-01）
> **目的**: 将两京十五日运营中验证有效但不在 GROW.spec.md 的方法论沉淀为 memex 知识
> **性质**: 参考文档，不申请修改 GROW.spec.md
> **详见**: [RFC-liangjing-0027](https://github.com/baojie/memex/issues/242) 及原始实践文档

---

## 核心发现：单源锚定 wiki 的形态差异

两京十五日 wiki（单部小说锚定，封闭语料）在执行 GROW.spec.md 时多次暴露 spec 按通用 wiki 假定的设计偏差。核心差异：

| 维度 | 通用 wiki 假定 | 单源锚定 wiki 现实 |
|------|---------------|-------------------|
| 实体数 | 大量，持续新增 | 封闭集合（~744 页封顶） |
| 质量分布 | 长尾中大量 stub | stub 极少（<2%），featured+ 密集 |
| 用户参与 | AI 主导 | 用户对质量有强烈主观判断 |
| 操作规模 | 小批量滚动 | 单 Phase 可触发批量同质操作（613 agents） |

---

## 方法论层（Mechanism）— 8 条

### 1. 阈值现实化

GROW.spec.md 的 `stub<5%` / `featured>50%` 不适用于高密度封闭语料。实际校准：
- `stub% < 2%`（非零，因为背景实体必须评级但无法充实）
- `featured+% ≥ 30%`
- 替代锚定门槛：`pn_count ≥ 3 的页面 ≥ standard`

### 2. 6 档质量语义表（含 basic）

补充 GROW.spec.md 缺失的 `basic` 档：次要/背景实体，pn_count 1–2，骨架最小但 alias/description 齐全。

### 3. 跳过子任务的标准化

`- [ ] X-N 名称 — **跳过**（原因，分类：边际收益低/上游已覆盖/用户基调/工具缺失）`。总结报告聚合跳过明细。

### 4. 用户基调驱动的 Phase 精简

每 Phase-0 后插"用户基调确认"。用户表达"够了"时，允许标尺降级（只跑骨干+关闭检验）。实例：R288、R293、R299 三次触发。

### 5. "够了"的硬上限化

精品/洞察类基因需带硬上限，不等用户喊停：
- `featured+ ≥ 30%` 即停 5.Y 精品冲刺
- premium 单批 ≤ 25 页
- 洞察长文 5–7 篇封顶

### 6. 跨 Phase 入门复查门

每 Phase X 末尾加 `X+1-准入复查`：把上阶段关键 lint 再跑一次作为放行门。

### 7. 重型 lint 非阻断推迟

定义非阻断白名单（COR9/CHK8/FIX9/QUO10 等），工具未就绪时显式延期到下一 Phase housekeeping 轮。

### 8. Phase X-0 遗留扫描通用化

任一 Phase 启动第一步：扫上一 Phase 的"下一阶段启示/TODO/跳过"段，分桶 A/B/C/D。

---

## 执行层（Execution）— 9 条

### 9. 批量操作 Workflow 化

同质操作 ≥30 页 或 ≥100 PN 时默认 Workflow 并行。实例：613 agents 并行核验 2848 PN、420+387 页 wikify。

### 10. 类型错配反思

每 Phase 关闭前加类型错配抽检，FLD2 修正。实例：白漕/卫漕应是 place 非 concept。

### 11. List/Overview 去重门

同一数据 ≥2 处呈现必须留一弃多。Overview/list 元素上限建议 10 项。

### 12. Per-round commit

不依赖 17 轮一次的 ADM4-commit，每完成一轮 commit。

### 13. Author 保护

frontmatter `author: user` 标记，enrich/RFT/wikify 跳过标记页面。

### 14. 本地实验→RFC 闭环

子 wiki 发现共享代码缺陷的标准路径：本地 fork 验证 → /rfc 上行，禁止直接 patch memex。

### 15. 诊断先于修复

每个 Lint/EXIT-GATE FAIL 节先做 ≤4 步根因诊断再机械修复。

### 16. Route/coordinates 一致门

含 `## 路线` 或 route 区块的地点必须有 `coordinates` frontmatter。

### 17. Image 质量自检

image 基因 EXIT-GATE：比例尺合适、显示清晰、无多地点叠加。

---

## 对 memex 的启示

1. **wiki 类型标记**：是否将"单源锚定 wiki"识别为独立类型，给一套校准阈值
2. **硬上限机制**：精品冲刺类基因是否带硬上限，让 agent 自停而非等用户喊停
3. **Workflow 升级阈值**：≥30 页同质操作是否写入 spec 作为默认 Workflow 触发线
4. **Author 字段标准化**：frontmatter 是否加 `author: user` 字段跨 wiki 通用

---

## 终值（GROW 全周期结束）

两京十五日 wiki 全周期终值：744 页 / 712 词条 / 43.5% featured+ / 40,272 wikilink / 3008 行内 PN 100% 合规 / 339 引文 99.1% 命中。state: `grow_phase=mature`, `mode=maintenance`。
