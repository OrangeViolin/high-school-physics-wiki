# RFC-memex-0032: SCN23 entity-type-survey 实践反馈与改进

- **Status**: implemented
- **Date**: 2026-05-26
- **Issue**: https://github.com/baojie/memex/issues/180
- **Source wiki**: memex
- **Target**: `skills/gene/SCN23-entity-type-survey.md`

---

## Problem

SCN23 已在三个 wiki（aima/ggs/investor）执行完毕，实践暴露了多个 gap：

### P1 输出路径冲突
spec line 113 要求输出到 `local/type-survey.md`，但 BIRTH.spec.md Phase 7-A 写的是 `logs/butler/type-survey.md`，三个 wiki 的实际产出也全部在 `logs/butler/type-survey.md`。两处 spec 互相矛盾，实例化者不知道该信哪个。

### P2 输出格式无约束
三个 wiki 的 `type-survey.md` 格式完全不同：
- aima：使用 `## Recommended Type System` 表格（最接近 spec 模板）
- ggs：散文报告，无结构化表格
- investor：prose + 自定义表格

无强制格式意味着产出无法跨项目对比，也无法被后续工具自动解析。

### P3 跨项目参考表未回补
spec 的 2-A ~ 2-D 四张参考表自创建后从未更新。实践中三次发现了不在参考表中的新类型：

| 发现来源 | 新类型 | 应属层 |
|---------|--------|--------|
| aima | `algorithm`, `model`, `dataset`, `misc` | 2-D 科技/学术层 |
| ggs | `species` | 新增 2-E 生物/地理层 |
| investor | `metric`, `strategy`, `company`, `index` | 新增 2-F 金融/商业层 |

### P4 `concept` 宽桶拆分模式未记录
aima 实践将宽泛的 `concept` 拆为 `algorithm / model / dataset / misc`，并建立了 `algorithm vs model` 区分指南。这对 CS/技术类 wiki 复用价值高，但 spec 没有捕获这个模式。

### P5 `misc` 兜底类型缺失
spec 2-A 通用基础层没有兜底类型。aima 实践显示，一定比例的实体无法归入任何具体 type，需要 `misc` 作为 fallback。

### P6 Schema 模板跟进缺口
aima 的 Next Actions 写明 `Update 3 schema templates to cover algorithm / model / dataset`，说明 SCN23 发现新类型后需要创建对应的 schema 模板。但 spec 的完成条件中没有要求。

### P7 优先级分配无统一方法
| wiki | 优先级方案 |
|------|-----------|
| aima | "priority 1/2/3" |
| ggs | P1/P2/P3 + 百分比 |
| investor | ★★★★★ + P1/P2/P3 |

没有统一的优先级计算方法，影响 butler 队列排序的可比性。

### P8 采样脚本不可用
spec line 35-37 的采样脚本：
```bash
find docs/wiki/pages -name "*.md" | xargs grep -l "^type: chapter" | sort | \
  awk 'NR==1,NR==int(NR*0.1) || NR==int(NR*0.45),NR==int(NR*0.55) || NR>=int(NR*0.9)'
```
问题：
1. `xargs grep` 对含空格的文件名会中断
2. `awk NR` 是对 `sort` 后的文件名行号，不是按章节编号排序
3. 三个 wiki 都未使用此脚本，全部手动采样

## Root cause

SCN23 是首批上线的 SCN 基因之一，制定时只有 shiji-kb/honglou/three-body/ai-history 四个旧 wiki 的经验，没有实际执行验证。导致：

1. **路径和格式约束在 spec 中过早放宽**——"格式仅供参考"的设计让各 wiki 各自发挥，丧失了一致性。
2. **跨项目回补机制未建立**——没有规定每次 SCN23 执行后必须更新参考表。
3. **采样脚本未经真实调用测试**——在 shiji-kb 等平铺结构上测试通过，未在分桶结构+含空格文件名上验证。
4. **完成条件未闭环**——只要求产出 type-survey.md 本身，未要求 schema 模板跟进和跨项目回补。

## Proposed change

### 1. 修正输出路径

将 `local/type-survey.md` 改为 `logs/butler/type-survey.md`，与 BIRTH.spec.md Phase 7-A 一致。

### 2. 标准化输出格式

在 spec 中新增 **必须遵守的表格模板**（不再允许自定义格式）：

```markdown
## Recommended Type System

| type | label | estimated count | example entities (≥3) | priority |
|------|-------|----------------|----------------------|----------|
| ...  | ...   | ...            | ...                  | P1/P2/P3 |

## Excluded Candidates

| type | reason |
|------|--------|

## Schema Template Status

| type | template exists? | location |
|------|-----------------|----------|
| ...  | ✅ / ✗          | local/template/<type>-schema.md |

## Cross-Project Reference

| wiki | # main types | distinctive types |
|------|-------------|-------------------|
```

同时增设 **`## Schema Template Status`** 节（覆盖 P6），要求 SCN23 完成后记录哪些类型的 schema 模板已就绪。

### 3. 跨项目参考表回补机制

在 spec 中新增 `### 2-E 跨项目反馈` 节，规定：
- 每次 SCN23 执行后，若发现 2-A~2-D 未覆盖的类型，必须在本 RFC 的 ref 表中记录
- 类型累计 3 条以上 → 向 memex 提 RFC 更新 spec 参考表

同时将现有实践发现回补到参考表：
- 2-A 新增 `misc`（兜底类型）
- 2-D 新增 `algorithm`、`model`、`dataset`
- 新增 2-E 生物/地理层（`species`）
- 新增 2-F 金融/商业层（`metric`、`strategy`、`company`、`index`）

### 4. 记录 `concept` 拆分模式

在 spec 中新增 ### 3-A 可选的类型拆分策略，记录 concept 拆分的判断条件和 aima 的 algorithm vs model 区分指南，作为可在执行时参考的模式库。

### 5. 补充 `misc` 兜底类型到 2-A

### 6. 优先级分配矩阵

用统一的三因素矩阵替代自由打分：

| 因素 | 权重 | 说明 |
|------|------|------|
| 估算数量 | 40% | ≥30 = 10分, ≥15 = 7分, ≥5 = 4分, <5 = 1分 |
| 信息密度 | 35% | 每实体可写≥300字 = 10分, ≥100字 = 7分, 仅定义 = 3分 |
| 用户价值 | 25% | 核心理解本书 = 10分, 扩展知识 = 6分, 参考备用 = 2分 |

总分 ≥8 = P1，≥5 = P2，<5 = P3

### 7. 修复采样脚本

替换为 Python 脚本：

```python
import re, sys, os
from pathlib import Path

pages_dir = Path(sys.argv[1])
chapters = sorted(
    [p for p in pages_dir.rglob("*.md") if re.search(r"^type: chapter", p.read_text(), re.M)],
    key=lambda p: p.stem
)
total = len(chapters)
sample = []
# 头 10%
sample.extend(chapters[:max(1, total // 10)])
# 中 10% (45%-55%)
mid_start = total * 45 // 100
mid_end   = total * 55 // 100
sample.extend(chapters[mid_start:mid_end])
# 尾 10%
sample.extend(chapters[-max(1, total // 10):])
print(f"Total chapters: {total}, sampled: {len(sample)} ({len(sample)*100//total}%)")
for p in sample:
    print(p)
```

### 8. 完成条件补充

在原有四条完成条件基础上，新增：

- [ ] Schema Template Status 节已填写
- [ ] cross-project 参考表已检查，新类型已记录
- [x] 优先级按三因素矩阵赋值，每个 P1 类型有 ≥5 个候选实体

## Implementation

**Review**: faithful
**Date**: 2026-05-26

**检查清单**：

- [x] 输出路径修正 `local/` → `logs/butler/`（全部 5 处）
- [x] 标准化输出格式（强制表格模板 + priority 列 + Schema Template Status 节）
- [x] 跨项目参考表回补（2-A misc, 2-D algorithm/model/dataset, 2-E species, 2-F metric/strategy/company/index）
- [x] 3-A 类型拆分策略记录（concept 拆分 + algorithm vs model 区分指南）
- [x] 优先级三因素矩阵（40%/35%/25%）
- [x] Python 采样脚本替换
- [x] 完成条件补充 3 项

## 影响范围

| 文件 | 变更 |
|------|------|
| `skills/gene/SCN23-entity-type-survey.md` | 上述全部变更 |

## 向后兼容

已有 `logs/butler/type-survey.md` 文件路径不变（spec 修正后与现有实践一致）。格式标准化只影响新的执行，已有报告无需回改。
