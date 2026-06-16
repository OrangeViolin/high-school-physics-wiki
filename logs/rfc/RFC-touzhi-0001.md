# RFC-touzhi-0001

- **标题**: discover_by_broken_link.py — bucket 目录 wiki 的 slug 匹配缺陷
- **来源 wiki**: touzhi
- **创建日期**: 2026-06-16
- **GitHub issue**: https://github.com/baojie/memex/issues/275

## ADM1 评审（2026-06-16）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 具体数据佐证（16 候选中 14 误报 87.5%），可复现 |
| R 根因准确性 | 2/2 | `relative_to()` 返回 `ba/巴菲特`，wikilink 解析出 `巴菲特`，不匹配，根因定位精准 |
| S 方案正确性 | 2/2 | 仅加 `f.stem` / `f.stem.lower()` 两行，直接补漏，无副作用 |
| I 影响范围   | 2/2 | 引擎共享脚本，所有 bucket 目录 wiki 立即受益 |
| X 变更风险   | 2/2 | 纯增量（existing 集合只增不减），不可能引入假阴性 |
| **总分**     | **10/10** | |

**决策**: accept ✅
**理由**: 根因清晰，方案最简，零风险，直接修复87.5%误报问题。
**规范预检**: OK
**安全预检**: OK

## ADM2 实施（2026-06-16）

- ✅ `wiki/scripts/butler/discover_by_broken_link.py` — `load_pages()` 补加 `existing.add(f.stem)` / `existing.add(f.stem.lower())`，修复 bucket 目录 slug 不匹配

**commit**: 1cc679b

## ADM3 Review（2026-06-16）

```
✅ 1. load_pages() 新增 f.stem / f.stem.lower() — 完整实施，与 RFC Proposed change 一致
```

**结论**: faithful
**RFC Status**: implemented
