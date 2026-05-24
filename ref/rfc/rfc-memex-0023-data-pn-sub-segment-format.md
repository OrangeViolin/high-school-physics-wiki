# RFC-memex-0023: data-pn.md 新增 NNN-PPP-SSS 子段 PN 格式定义

- **Status**: implemented
- **Date**: 2026-05-24
- **Issue**: https://github.com/baojie/memex/issues/139
- **Source wiki**: memex
- **Target**: `ref/spec/data-pn.md §1` + `skills/gene/FIX26-pn-index-repair.md`

---

## Problem

`ref/spec/data-pn.md` 目前只定义了基础 `NNN-PPP` 格式（§1），以及三体 wiki 实际使用的 `VV-NNN-PPP` 卷-章-段格式。没有定义子段/子段落编号格式。

FIX26 A 类（父子关系完整性）假设了 `NNN-PPP.X`（dot 后缀）格式来检查父子段关系，但该格式在 `data-pn.md` 中不存在，属于系统中未定义的格式。合规审计发现此问题后标记为 L1 级逻辑错误——整个 A 类检查建立在不存在的基础上。

当超长段落按语义拆分为多个子主题时，简单位递增 PN（`NNN-001` → `NNN-002` → `NNN-003`）丢失了"这些段落原本属于同一父段"的语义信息。目前 PRE2 规定"拆分为新段，每段一个 PN"，即在编号层面不保留父子关系。但 FIX26 的设计意图表明存在保留父子关系的需求。

## Root cause

PN 格式设计初期只覆盖了"章-段"两层结构，未考虑段落级以下的细分需求。FIX26 起草时未经 RFC 扩展规范就直接假设了 `.X` 格式。

## Proposed change

### 1. 扩展 data-pn.md §1

在 §1（PN 格式）中新增子段 PN 格式定义：

- 格式：`NNN-PPP-SSS`，使用 hyphen 分隔（与 `VV-NNN-PPP` 一致），不引入 dot 后缀
- SSS 为子段序号，从 001 起步，零填充 3 位
- 子段仅用于需要保留父子关系的段落细分场景。一般情况下超长段落拆分仍使用递增的独立 PN，仅在语义上子段落属于同一父主题时使用 `NNN-PPP-SSS`

示例：
```markdown
[005-042-001]子段第一段内容……
[005-042-002]子段第二段内容……
[005-042-003]子段第三段内容……
```

### 2. 修正 FIX26 A 类

将 FIX26 A 类的 `NNN-PPP.X`（dot 后缀）替换为 `NNN-PPP-SSS`（hyphen 分隔），更新所有检测方法、示例和验收标准。

---

## 影响范围

| 文件 | 变更 |
|------|------|
| `ref/spec/data-pn.md §1` | 新增 NNN-PPP-SSS 子段格式定义 |
| `skills/gene/FIX26-pn-index-repair.md` | A 类 `.X` → `-SSS` 替换，示例更新 |

## 不涉及

- 不修改 `pn_structure_verify.py` 等脚本——子段格式尚无实际使用场景，脚本层面无需增加检查
- 不修改 PRE2——"超长段落拆分为独立 PN"仍是默认规则，子段仅在需要保留父子语义时使用

## Implementation

**Review**: faithful
**Date**: 2026-05-24
**Commits**:
- baojie/memex@8163cc03a40af1d2eb61b74079306e188732f5e0: feat — data-pn.md 新增 NNN-PPP-SSS 子段 PN 格式，修正 FIX26 A 类
