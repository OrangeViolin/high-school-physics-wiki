# RFC-memex-0047: wikify deny list 与 discover 黑名单不同步导致通用词产生 broken wikilink

- **Status**: implemented
- **Date**: 2026-06-16
- **Issue**: https://github.com/baojie/memex/issues/288
- **Source wiki**: money-master-game
- **Target**: skills/gene/BLK3-wikilink-pass.md, skills/gene/BLK2-wikify-chapters.md, skills/gene/SCN28-wanted-discover.md

---

## Problem

抽检 money-master-game wiki 发现部分关键词链接点击后显示空页面（如 `[[收益]]`）。调查发现根因是两条流水线使用了**各自独立的黑名单，彼此不同步**：

- **wikify（BLK3/BLK2）** 在章节页中生成 `[[收益]]` 等 wikilink，过滤依据是 `local/deny_list.txt`——但该文件在 money-master-game wiki 中根本不存在，导致通用词被自由 wikify。
- **SCN28 discover** Phase 3 独特性铁律 T1 正确地将"收益"判定为通用高频词（jieba top-5000，corpus 内无独立专有定义）→ skip → 写入 `data/scan_blacklist.txt`，页面永远不被创建。

结果：3 处 `[[收益]]` 链接存在于 wiki 页面中，但对应词条从未被创建，点击只能看到 `renderNotFound` 空页面。

## Root cause

BLK3（`wikilink-pass`）和 SCN28（`wanted-discover`）各自维护独立黑名单：

| 流水线 | 黑名单文件 | 是否必然存在 |
|--------|-----------|-------------|
| BLK3 wikify | `local/deny_list.txt` | ❌ 需手动创建，新 wiki 默认没有 |
| SCN28 discover | `data/scan_blacklist.txt` | ✅ SCN28 运行后自动生成 |

两个文件内容彼此不可见。当 wikify 先运行、scan_blacklist 后维护时，通用词已经以 wikilink 形式写入页面，却因独特性铁律永远不会获得对应词条。

## Proposed change

**方案 A（最小改动）**：BLK3/BLK2 在 wikify 前额外读取 `data/scan_blacklist.txt`，将其中的词条合并入本次运行的 deny 集合，等效于让 discover 的过滤结论对 wikify 也生效。

**方案 B（统一来源）**：废弃 `local/deny_list.txt`，统一使用 `data/scan_blacklist.txt` 作为两条流水线共同的黑名单。BLK3/BLK2 改为读取同一文件；文件头部保留人工维护的通用停用词区块（与 SCN28 自动写入的实体跳过记录共存）。

**方案 C（补丁 + 告警）**：在 SCN28 Phase 4 入队/写黑名单时，顺带扫描现有 wiki 页面，若发现已有 `[[X]]` wikilink 指向被 skip 的 X，则输出告警，提示使用 FIX16 清理。

推荐优先实施方案 A，再逐步向方案 B 演进。

## Implementation

**Review**: faithful
**Date**: 2026-06-18
**Commits**:
- [10d2b72](https://github.com/baojie/memex/commit/10d2b723621484896033c4459395cf82f19204bc): implement RFC-memex-0047: BLK3/BLK2 合并 scan_blacklist.txt 防通用词 broken wikilink
