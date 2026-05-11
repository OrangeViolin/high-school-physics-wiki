---
id: HKP1-fix-links
group: H
wu: 10
diff_limit: 5行
sources: [three-body, shiji-kb, honglou, tongjian]
applicable: true
priority: H-P1
---

# HKP1 fix-links — 修复断链（内务版）

**定义**：H 任务调度版的断链修复——专门处理大小写错误、别名未对齐、目标页面已改名等导致的 broken link。

## 与 C2 的区别

- C2 fix-links：在 W2 内容任务框架中执行，可顺带触发 C1 stub
- HKP1 fix-links：在 W10 内务任务框架中执行，只修复链接本身，不新建页面

## 前置条件

- `discover_wanted.py` 报告 broken link
- 被 ≥ 3 个页面引用（H-P1）；1–2 个引用（H-P2，见 HKP5）

## 执行步骤

1. 确认 TARGET 是否已有对应页面（alias/大小写问题）
2. 若有对应 → 修正引用该 TARGET 的所有页面的链接写法
3. 若无对应 → 转交 C1 stub 或 A1 create-page（升优先级）

## 后置检查

- 修复后 discover_wanted.py 该条目消失
