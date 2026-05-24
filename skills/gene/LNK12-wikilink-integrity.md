---
id: LNK12-wikilink-integrity
group: LNK
wu: 30
diff_limit: 自动修复
priority: H-P2
scope: general
applicable: true
sources: [shiji-kb]
tags: [detect, fix, wikilink]
born: 2026-05-11---

# LNK12 wikilink-integrity — 单词内部 wikilink 检测与修复

**定义**：扫描并修复英文单词内部的 wikilink，禁止 `TATTE[[RSA]]LL`、`GR[[OSS]]BERG`、`IJ[[CA]]I` 等将一个英文单词拆散的链接做法。

## 前置条件

- 页面文件位于 `docs/wiki/pages/`

## 执行步骤

1. 运行 `python3 wiki/scripts/lint_partial_wikilinks.py --fix`
2. 确认零残留

## 禁止规则

以下模式被永久禁止：

| 禁止模式 | 正确写法 | 示例 |
|----------|----------|------|
| 单词中间插 wikilink | 纯文本 | `SHRDLU` 而非 `SHR[[DL]]U` |
| 缩写嵌入另一单词 | 纯文本 | `IJCAI` 而非 `IJ[[CA]]I` |
| 首字母缩写拆分人名 | 纯文本 | `McCARTHY` 而非 `Mc[[CART]]HY` |

**判断原则**：如果 wikilink 的显示文本加上前后字母后形成有意义的英文单词，则该链接非法。例如 `S[[IC]]P` → SICP（存在）、`IJ[[CA]]I` → IJCAI（存在）。

## 例外

除非该单词本身就是 wikilink 目标词条的语义组成部分，且不破坏单词完整性：
- `cAMP` 中的 `AM` 是分子生物学概念，不作为 wikilink
- 技术缩写如 `TCP/IP` 中 `IP` 可作为独立 wikilink（`/` 分隔）

## 后置检查

- `python3 wiki/scripts/lint_partial_wikilinks.py` 报告零问题
- `build_registry.py` 无相关 lint 警告
