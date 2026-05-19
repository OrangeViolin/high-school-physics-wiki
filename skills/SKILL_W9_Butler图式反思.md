---
name: skill-butler-9
description: 页面图式反思——为特定类型词条发现最优节结构；通过 EVV 基因组执行分析与模板更新
---

# SKILL W9: 页面图式反思

> 当同类型页面积累到足够数量时，butler 对比高质量页面的节结构，发现共同模式，提炼推荐图式，写入各 wiki 实例的类型模板供后续页面参考。
> **实现层**：W9 是调度规范，具体执行由 EVV 基因组完成。

---

## 一、触发条件

| 条件 | 触发方式 |
|------|----------|
| 某类型页面数量首次达到 5 个 | 自动触发（在 W5 反思轮内） |
| 某类型新增 `featured`/`premium` 页面 | 建议触发（非强制） |
| 用户指令 `W9 <type>` | 手动触发（指定类型） |

类型页面计数通过 `page_utils.get_pages()` 按 `type` 字段统计。

---

## 二、执行流程（EVV 基因组）

W9 按顺序调度以下基因：

### Step 1 · EVV1-page-schema-reflection（分析）

对目标类型执行只读反思：统计 frontmatter 字段覆盖率、节结构分布（高频节/孤立节）、内容密度。**不修改任何页面文件。**

输出：反思报告写入 `logs/gene-express/`。

触发后续：
- 发现高频节与现有模板不符 → Step 2
- 发现字段缺口（覆盖率 < 40%）→ EVV3-schema-field-evolve
- 发现内容密度不均 → RFT3-segment-paragraphs

### Step 2 · EVV5-type-pilot-reflect（模板更新）

基于 EVV1 的分析结果和若干高质量示范页，更新 `local/template/<type>.md` 中的推荐图式。每种类型执行三轮（r1/r2/r3），每轮基于新增的高质量页面迭代。

### Step 3 · EVV6-type-template-meta-reflect（元反思，可选）

三轮 EVV5 完成后触发。跨轮次汇总模板演化趋势，检查模板是否收敛，输出元反思报告。

---

## 三、输出产物

| 产物 | 位置 | 写入基因 |
|------|------|---------|
| schema 反思报告 | `logs/gene-express/YYYY-MM-DD-EVV1-<type>-*.md` | EVV1 |
| 类型模板文件 | `local/template/<type>.md` | EVV5 |
| 元反思报告 | `logs/gene-express/YYYY-MM-DD-EVV6-*.md` | EVV6 |

> 各类型当前推荐图式见各 wiki 实例的 `local/template/<type>.md`，不在本 skill 中预填。

---

## 四、记账格式

```json
{
  "round": 87,
  "action": "W9-schema-analysis",
  "target": "person",
  "result": "accept",
  "genes_invoked": ["EVV1", "EVV5"],
  "written_to": "local/template/person.md",
  "timestamp": "2026-05-08T16:00:00"
}
```

---

## 五、边界条件

- **样本不足**：同类型 `featured`/`premium` 页面 < 2 个 → 跳过 EVV5，只运行 EVV1 出报告，记 skip。
- **图式不强求**：推荐图式是参考，不是强制。新建页面可以有额外节，只要满足 W4 质量标准即可。
- **动态更新**：同类型每新增 `featured`/`premium` 页面后，可重新触发 EVV5 迭代模板。

---

## 相关

- [W0 管家总则](SKILL_W0_Butler管家总则.md)
- [W4 评估检验](SKILL_W4_Butler评估检验.md)
- [W5 反思自改](SKILL_W5_Butler反思自改.md)
- [EVV1-page-schema-reflection](gene/EVV1-page-schema-reflection.md) — 只读 schema 分析
- [EVV5-type-pilot-reflect](gene/EVV5-type-pilot-reflect.md) — 模板更新
- [EVV6-type-template-meta-reflect](gene/EVV6-type-template-meta-reflect.md) — 元反思
