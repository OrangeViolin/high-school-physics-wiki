---
id: FIX21-formula-qa
group: FIX
wu: 15
diff_limit: 每章 20 行
sources: [shiji-kb]
scope: general
applicable: true
priority: F-P2
tags: [detect, fix, format]
born: 2026-05-17
---

# FIX21 formula-qa — 公式/数学排版 QA

**定义**：检查 wiki 中所有数学公式的渲染质量——KaTeX 兼容性、LaTeX 符号是否需要转义、inline 公式括号规范性、公式编号。

## 前置条件

- wiki 页面可能包含 LaTeX 数学公式（$...$ 或 $$...$$ 标记）
- 渲染引擎使用 KaTeX

## 执行步骤

1. 扫描所有包含 $ 或 $$ 标记的 wiki 页面
2. 对每个公式执行以下检查：
   - 美元符号是否成对闭合
   - 括号是否配对（( ) [ ] \{ \}）
   - LaTeX 命令是否合法（在 KaTeX 支持范围内）
   - 是否需要反斜杠转义（如 _ % & #）
   - inline 公式与 display 公式使用是否得当
   - 公式编号格式是否统一
3. 记录所有格式问题（定位到具体行）
4. 逐条修复格式问题
5. 输出 QA 报告（检查页面数、问题数、修复率、常见错误排行榜）

## 后置检查

- 修复后渲染零报错
- 全部公式在预览环境中显示正常
