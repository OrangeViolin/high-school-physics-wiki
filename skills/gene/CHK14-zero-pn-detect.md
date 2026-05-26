---
name: CHK14-zero-pn-detect
group: CHK
description: 扫描 wiki pages 中所有非章节/非前置/非列表类页面，检出零 PN 引注页面，按类型分组输出并标注处理建议
wu: 10
scope: wiki
applicable: true
sources: [investor]
tags: [quality, pn]
born: 2026-05-27
rfc: RFC-investor-0031
---

# CHK14: 零 PN 引注检测

扫描 `docs/wiki/pages/` 下所有非 chapter、non-content、list 类页面，检测是否包含至少一条 PN 引注（格式 `（NNN-PPP）` 或双段 PN），输出零 PN 页面清单。

**只报告，不自动修改。** `--fix` 模式引导用户补注，不自动写入。

## 适用范围

- **scope: wiki** — 在各 wiki 子仓库中独立执行

## 使用方式

```bash
# 扫描并输出报告
python3 wiki/scripts/chk14_zero_pn_detect.py

# 交互式引导补注
python3 wiki/scripts/chk14_zero_pn_detect.py --fix
```

## 判断规则

| 分类 | 自动跳过? | 零 PN 时处理方式 |
|------|----------|----------------|
| chapter / 章节页 | ✅ 跳过 | — |
| 列表 / 索引 / 管理页 | ✅ 跳过 | — |
| 策略 / 流程页 | ❌ | 「可优化」— 不强制，但记录 |
| 实质内容页（person/concept/event/organization） | ❌ | 「建议补充」— 须补注 |
| 前置 / front-matter 页 | ✅ 跳过 | — |

## 输出

零 PN 页面清单，按类型分组，标注处理建议。`--fix` 模式对有明确原文出处但忘记标注的页面，引导用户补注。

## Phase 4 阈值

零 PN 实质内容页 ≥ 5 页 => GROW Phase 4 质检不通过，须修至低于阈值方可继续。
