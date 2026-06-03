# RFC-memex-0037: ADM2 和其他创建基因的流程不得擅自添加新基因前缀

- **Status**: implemented
- **Date**: 2026-06-04
- **Issue**: https://github.com/baojie/memex/issues/265
- **Source wiki**: memex
- **Target**: `skills/gene/ADM2-rfc-implement.md` + `skills/SKILL_W2_Butler基因表达.md`

---

## Problem

ADM2 实施 RFC 时，若 RFC 提议新建基因（gene），ADM2 会自行决定前缀（如 `HGN`）并直接更新 `SKILL_W2_Butler基因表达.md` 的前缀表、`ls` 模式匹配表达式以及基因编号。但：

1. 基因前缀是共享命名空间的资源，不应由单次 ADM2 实施独自决定——前缀的增删涉及所有基因的编号、W2 前缀含义表、ls 发现模式等多个维度，需要整体审视。
2. 当前 ADM2 流程中没有"前缀需提前审批"的门控——实施者可能随意选取一个缩写，可能与其他基因前缀冲突或含义重叠。
3. ADM2 的 scope 是"忠实实施 RFC"，但添加前缀实质上是**元操作**（修改基因体系本身），超出了 RFC 提案通常的范围。

## Root cause

`ADM2-rfc-implement.md` §4（按 memex 规范落地）中规定"新基因文件须用正确前缀 + 编号"，但未规定前缀本身需要经过怎样审批流程。实际执行时 ADM2 直接选取、直接写入，跳过了"前缀命名需协商"这一环节。

## Proposed change

### 1. 在 ADM2-rfc-implement.md 增加前缀审批门控

在 §4 新建基因文件部分，增加一步前置检查：

```
**基因前缀审批门控**：在创建新基因文件前，必须：
1. 列出所有已使用的前缀（从 SKILL_W2 前缀含义表 + gene/ 目录下实际文件）
2. 检查 RFC 提议的基因是否能归入现有前缀（ADM/AFF/BLK/...）——如果可以，使用该现有前缀，不新建
3. 只有确无现有前缀可归入时，才允许新建前缀
4. 新建前缀前，必须先在 RFC issue 评论中说明提议的前缀、含义、归入理由，等待 24 小时静默期或用户明确批准
```

### 2. 禁止 ADM2 直接修改 SKILL_W2 元数据

ADM2 不得在实施 commit 中直接修改：
- `SKILL_W2.md` 的前缀含义表
- `SKILL_W2.md` 的 `ls` 模式匹配表达式
- 基因 `_README.md` / `_KEYWORDS.md` 索引

这些元数据的更新应：
- 由 ADM2 在 RFC issue 评论中提出并标记为"需补充元数据更新"
- 由单独的 housekeeping 流程（或用户在合并后手动）统一更新
- 或由 ADM4-commit（butler 定期提交基因）在下轮循环中自动补充

### 3. 基因编号应由已有最大编号 +1 自动决定

当前 ADM2 自行决定编号。改为：从该前缀下已有文件的最大编号 +1 取编号。

## Implementation priority

P2 — 不影响现有 wiki 功能，但影响基因体系长期可维护性。

## Implementation

**Review**: faithful
**Date**: 2026-06-04
**Commits**:
- [b146cae](https://github.com/baojie/memex/commit/b146cae): implement RFC-memex-0037: ADM2 新增基因前缀审批门控 + 禁止直接改元数据
