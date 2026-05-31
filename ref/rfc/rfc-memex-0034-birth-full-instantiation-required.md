# RFC-memex-0034: boot auto 模式必须完全实例化 BIRTH.md，禁止 check-only 折叠

- **Status**: implemented
- **Date**: 2026-06-01
- **Issue**: https://github.com/baojie/memex/issues/238
- **Source wiki**: memex
- **Target**: `BIRTH.spec.md`、`skills/boot/SKILL.md`

---

## Problem

liangjing wiki 在 `/boot` auto 模式下产出的 `BIRTH.md` 只有 **173 行**，把 spec 的每个 Phase 折叠成一行 check（如「- [x] WIKI_LANG=zh, TIMEZONE=Asia/Shanghai」「- [x] 工具链验证」），丢失了 spec 中所有子节结构、警告块、参数说明、关键代码示例。

对比同类历史小说 wiki：

| Wiki | BIRTH.md 行数 |
|------|--------------|
| aima | 1087 |
| lingao | 1598 |
| buffett | 1944 |
| shengjing | 2098 |
| hitchhiker | 2384 |
| **liangjing**（异常） | **173** |

### 后果

1. **追溯失效**：完成态 BIRTH.md 是该 wiki 启动历史的唯一档案，折叠后看不出实际选用了哪些参数、应用了什么主题、跳过了哪些可选步骤。
2. **复盘失效**：spec 顶部「Phase 实例化反思」要求「每个 Phase 完成后须对照 spec 检查实例化是否忠实」——check-only 版本失去对照面。
3. **错误隐藏**：liangjing 原 BIRTH.md 第 26 行写「端口 1510」，第 160 行写「端口 1425」，自相矛盾——折叠形式让此类错误难以察觉（真实端口为 1425，见 `local/config.md` 和 `LAW.md`）。
4. **示范污染**：后续 wiki 如果以 liangjing 为参照，会复制这种 check-only 风格，降级整个 BIRTH 体系。

## Root cause

`BIRTH.spec.md` 顶部「使用方式」段只说"做一步从此处复制对应内容、按实际参数填写，做完打勾"，未明确禁止把整个 Phase 折叠为一行 check。auto 模式 agent 在追求效率时倾向最小化输出，结果把 spec 信息压缩殆尽。

`skills/boot/SKILL.md`（auto 模式流程）收尾步骤也没有结构性校验——只检查"Phase 完成 = 所有 check 已勾"，未检查"BIRTH.md 是否保留了 spec 结构"。

## Proposed change

### 1. `BIRTH.spec.md` 顶部增补「完全实例化要求」段

在现有「使用方式」段之后插入：

> **完全实例化要求（auto 模式与手动模式均适用）**：
>
> 每个 Phase 复制到本地 BIRTH.md 时，必须保留 spec 的：
> - 子节标题（如 0-A、0-B、5-C-1、8-B2）
> - 所有警告块（`> ⚠️`、`> ℹ️`）
> - 关键参数表（NNN 格式表、结构类型表、质量目标表等）
> - MUST-COPY 标记包裹的段落（HTML 注释 `<!-- MUST-COPY: ... -->`）
>
> 只可将占位符（`{{Wiki Name}}`、`<wiki-name>`、模板片段）替换为本 wiki 实际值；
> **不可将整个 Phase 折叠为一行「- [x] 完成」**。
>
> **判定（auto 模式收尾自检）**：
> - **行数**：本地 BIRTH.md ≥ spec 60%（spec ~2400 行 → 本地 ≥ 1400 行）
>   - 例外：若整个 Phase 跳过（如方案 B 无 submodule 初始化），可在该 Phase 节首注明「整 Phase 跳过：<理由>」后省略详情
> - **子节覆盖**：spec 中每个三级标题（`### N-X`）在本地 BIRTH.md 中可被搜索到
> - **MUST-COPY 段**：原文出现，不得摘要
>
> 不达标视为 Phase 未完成，必须补全后再提交。

### 2. `skills/boot/SKILL.md` 配套修改

在 auto 模式收尾步骤（生成 end-summary 之前）增加一步「BIRTH 实例化自检」：

```bash
# 行数比
SPEC_LINES=$(wc -l < "$MEMEX_ROOT/BIRTH.spec.md")
LOCAL_LINES=$(wc -l < BIRTH.md)
RATIO=$(echo "scale=2; $LOCAL_LINES / $SPEC_LINES" | bc)
# 期望 RATIO >= 0.60

# 子节扫描
grep -oP '^### \d+-\w+' "$MEMEX_ROOT/BIRTH.spec.md" | while read h; do
  grep -qF "$h" BIRTH.md || echo "MISSING: $h"
done

# MUST-COPY 校验
grep -c '<!-- MUST-COPY:' "$MEMEX_ROOT/BIRTH.spec.md"
# 对比本地 BIRTH.md 中对应段落是否存在
```

发现不达标时**不进入 end-summary**，而是回到对应 Phase 补全。

## 触发案例

- **liangjing wiki**（2026-05-30 完成 `/boot` auto），2026-06-01 用户审阅时发现 BIRTH.md 仅 173 行，结构性问题确认。
- `liangjing/BIRTH.md` 已手工改造为 **750 行**完整实例化版本作为修复样例（保留 spec 结构、警告块、参数表、关键代码示例，所有 [x]）。改造过程中发现并修正了「端口 1510 / 1425」自相矛盾问题。

## 影响范围

- `BIRTH.spec.md`：顶部「使用方式」段增补「完全实例化要求」
- `skills/boot/SKILL.md`：auto 模式流程增加 BIRTH 实例化自检步骤
- 历史 wiki（aima/lingao/buffett/shengjing/hitchhiker 等）：已达标，无需改动
- 受影响 wiki：仅 liangjing（已手工修复至 750 行）

## Implementation

**Review**: faithful
**Date**: 2026-06-01
**Commits**:
- baojie/memex@80703b3fad82a70f780cbf6729d5365de82cf3d7: implement RFC-memex-0034

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | BIRTH.spec.md 顶部「完全实例化要求」段 | ✅ | 行数/子节/MUST-COPY 三判定 |
| 2 | boot SKILL.md auto 模式实例化自检 | ✅ | end-summary 前执行 |
