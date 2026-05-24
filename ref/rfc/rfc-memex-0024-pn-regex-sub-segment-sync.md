# RFC-memex-0024: 同步 PN 正则支持 NNN-PPP-SSS 子段格式

- **Status**: implemented
- **Date**: 2026-05-24
- **Issue**: https://github.com/baojie/memex/issues/140
- **Source wiki**: memex
- **Target**: `wiki/scripts/pn_patterns.py` + `build_pn_source.py` + `pn_structure_verify.py` + `pn_coverage_mapping.py`

---

## Problem

RFC-memex-0023 在 `ref/spec/data-pn.md` 中定义了 `NNN-PPP-SSS` 子段 PN 格式，但脚本层的 PN 正则未同步更新。全库审计发现 4 个脚本存在问题：

1. **`wiki/scripts/pn_patterns.py`**（中央正则库）：`PN_ANCHOR_RE` 只匹配 `[NNN-PPP]`，`RE_BARE_PN` 只匹配 `NNN-PPP`，均不识别 `-SSS` 后缀
2. **`wiki/scripts/build_pn_source.py`**：依赖 `pn_patterns.PN_ANCHOR_RE` 的 group 索引，若中央库调整捕获组则需同步适配
3. **`wiki/scripts/pn_structure_verify.py`**：FIX24 脚本定义了自己的 `_RE_PN_ANCHOR` 和 `_RE_BLOCK_PN`，同样不匹配 `-SSS`；D1（编号连续性）和 A5（遗漏 PN）检查也未考虑子段
4. **`wiki/scripts/pn_coverage_mapping.py`**：独立定义了兼容性不同的三段 PN 格式 `(\d+)-(\d{2,4})-(\d{3})`，与标准 `NNN-PPP-SSS` 不一致

当前子段 PN 尚无实际使用场景，但脚本未同步意味着一旦开始使用就会出 bug（build_pn_source 遗漏子段段落，FIX24 对子段误报）。

## Root cause

RFC-memex-0023 只更新了规范文档（`data-pn.md`）和基因定义（`FIX26.md`），未同步检查脚本层的正则实现。

## Proposed change

### 1. 更新 pn_patterns.py（中央正则库）

`PN_ANCHOR_RE` 和 `RE_BARE_PN` 新增可选子段组 `(?:-(\d{3}))?`：

- `PN_ANCHOR_RE` 的捕获组从 3 组变为 4 组：`(CH)-(PP)(?:-(SS))?(.*)` → group(3)=SSS(optional), group(4)=rest
- 新增 `SS = r'\d{3}'` 片段常量供其他脚本引用
- `IMAGE_PN_RE`、`RE_PN_FULL` 等引注/块模式不做修改（子段无引注场景）

### 2. 更新 build_pn_source.py

同步适配 `PN_ANCHOR_RE` 的 group 索引变化：
```
# 旧: ch, pp, rest = m.group(1), m.group(2), m.group(3).strip()
# 新: ch, pp, rest = m.group(1), m.group(2), (m.group(4) or '').strip()
```
`current_pn` 拼接逻辑增加子段：`f'{ch}-{pp}' + (f'-{m.group(3)}' if m.group(3) else '')`

### 3. 更新 pn_structure_verify.py（FIX24）

- `_RE_PN_ANCHOR` 同步更新为可选 `-SSS` 格式
- D1（编号连续性）检查：子段 `NNN-PPP-SSS` 的连续性与父段 `NNN-PPP` 各自独立追踪
- A5（遗漏 PN）检查：行首 `[NNN-PPP-SSS]` 也视为有效 PN，不报遗漏

### 4. 评估 pn_coverage_mapping.py

此脚本独立定义了 `(\d+)-(\d{2,4})-(\d{3})` 格式，其语义为 `[VOL-PAGE-PARAGRAPH]`（与标准 `NNN-PPP` 不兼容）。建议：
- 若不再使用，删除或标记废弃
- 若仍需维护，迁移至 `pn_patterns.py` 共享正则

---

## 影响范围

| 文件 | 变更 |
|------|------|
| `wiki/scripts/pn_patterns.py` | `PN_ANCHOR_RE` + `RE_BARE_PN` 增加可选 `-SSS`；新增 `SS` 常量 |
| `wiki/scripts/build_pn_source.py` | 同步 group 索引，`current_pn` 拼接待含子段 |
| `wiki/scripts/pn_structure_verify.py` | `_RE_PN_ANCHOR` 更新；D1/A5 子段感知 |
| `wiki/scripts/pn_coverage_mapping.py` | 评估后清理或迁移 |

## 不涉及

- 不修改引注相关模式（`RE_PN_FULL`、lint patterns 等）——子段 PN 当前无引注场景
- 不修改 `fix_bad_pn.py`、`pn_verify.py`、`pn_format_lint.py`——均为引注格式，无关
- 不影响 `data-pn.md` 和 `FIX26.md`——规范层面已在 RFC-0023 完成

## Implementation

**Review**: faithful
**Date**: 2026-05-24
**Commits**:
- baojie/memex@df6b33833dd35289e4d46516eae31d097aba1bb7: feat — 同步 PN 正则支持 NNN-PPP-SSS 子段格式（RFC-memex-0024）
