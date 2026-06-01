# RFC 处理周期工作流

> 本文档定义 RFC 从 proposed → implemented 的完整处理流水线，
> 以及该流水线作为周期性动作的触发机制。

---

## 入口：ADM1

**RFC 处理的唯一入口是 `ADM1-rfc-evaluate`**。

ADM1 扫描 GitHub issues，对所有 `proposed` 状态的 RFC 做五维评审，输出决策后：
- `accept` / `accept-modified` → 触发 ADM2 实施 → ADM3 review
- `accept-pending-approval` → 标记为 `pending-approval`，**不触发 ADM2**，等待用户人工批准
- `reject` / `defer` → 关闭 issue，流程结束

**单次入口调用**（手动或 butler 触发）：

```
ADM1（扫描评审）
  └── 若 accepted → ADM2（实施）→ ADM3（review + 关闭）
```

---

## 周期性调度

RFC 处理应作为**低频周期性任务**加入 butler 调度，推荐频率：**每 29 轮一次**
（与 butler 的 W5 反思轮相同节奏，不干扰日常建设主线）。

### butler 触发条件

在 butler skill 的 W29 槽（或类似 housekeeping 扩展槽）加入：

```
W29: ADM1 — 扫描所有 open RFC issue，完成评审 → 触发 ADM2/ADM3
```

### 手动触发

任何时候发现积压的 RFC，可直接调用：

```
/adm1        # 扫描所有 open RFC，评审
/adm2 <rfc>  # 实施指定 RFC
/adm3 <rfc>  # review 指定 RFC 的实施
```

> **注意**：ADM1/ADM2/ADM3 的 scope 为 `memex-admin`，
> 必须在 `$MEMEX_ROOT` 工作区执行，不能在子 wiki 工作区调用。

---

## 插件 RFC 的额外验收门槛

当 RFC 修改或新建 `wiki/public/plugins/` 下的文件时，ADM2 实施**必须**同时完成：

1. **真实实例测试**：在至少一个 wiki 实例（非 mock）中验证改动功能正常
2. **测试记录随 commit 提交**：在 ADM2 实施清单中注明"已在 `<wiki>/<page-slug>` 验证"
3. **ADM3 review 核实**：ADM3 须确认测试记录存在，未验证的插件 RFC 不得标记为 `faithful`

如 RFC 本身缺少 `## Test case` 节，ADM1 评审时在 **S（方案正确性）** 扣 1 分，并在评审意见中要求提案方补充。

---

## 日志要求

**每次 RFC 处理必须在 `$MEMEX_ROOT/logs/rfc/` 留下日志。**

日志格式见下节。ADM1、ADM2、ADM3 各自负责写入对应阶段的日志内容。

---

## 日志格式

每个 RFC 对应一个日志文件，贯穿 ADM1→ADM2→ADM3 三阶段追加写入：

**文件路径**：`$MEMEX_ROOT/logs/rfc/RFC-<wiki>-NNNN.md`

**文件结构**：

```markdown
# RFC-<wiki>-NNNN 处理日志

**RFC 标题**: <原 RFC 标题>
**Source wiki**: <wiki 名>
**创建日期**: YYYY-MM-DD

---

## ADM1 评审（YYYY-MM-DD）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | N/2 | ... |
| R 根因准确性 | N/2 | ... |
| S 方案正确性 | N/2 | ... |
| I 影响范围   | N/2 | ... |
| X 变更风险   | N/2 | ... |
| **总分**     | **N/10** | |

**决策**: accept / accept-modified / accept-pending-approval / defer / reject
**理由**: <1-3 句话>
**GitHub issue**: https://github.com/baojie/memex/issues/N

---

## ADM2 实施（YYYY-MM-DD）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | ... | ✅ / ⚠️ / ❌ | ... |

**Commits**:
- `[<7位sha>](https://github.com/baojie/memex/commit/<sha>)`: <commit 描述>

---

## ADM3 Review（YYYY-MM-DD）

**结论**: faithful / partial / diverged
**差异说明**: <若有遗漏或偏差>
**Issue 关闭**: 是 / 否（原因）
**RFC Status 更新**: implemented / partial-implemented / rejected
```

---

## 与现有流程的关系

| 文件 | 角色 |
|------|------|
| `<wiki>/ref/rfc/rfc-<wiki>-NNNN-slug.md` | RFC 提案本体（在子 wiki 维护） |
| `github.com/baojie/memex/issues/N` | 跨 wiki 协调频道 |
| `$MEMEX_ROOT/logs/rfc/RFC-<wiki>-NNNN.md` | memex 侧处理记录（本文档规定） |

子 wiki 的 RFC 文件记录"提了什么"；memex 的日志记录"怎么处理的"。两者互补，不重复。
