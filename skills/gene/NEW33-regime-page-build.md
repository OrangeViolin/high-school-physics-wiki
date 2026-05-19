---
id: NEW33-regime-page-build
group: NEW
wu: 25
diff_limit: 每页+40行
sources: [shiji-kb]
scope: classical-chinese
applicable: true
priority: A-P2
tags: []
born: 2026-05-12
---

# A19 regime-page-build — 政权页面构建

**定义**：创建政权/朝代概览页——建国背景、起止时间、疆域范围、重大事件列表，包含君主世系表链接。

## 前置条件

- 目标政权在《资治通鉴》中已有充分记载
- 相关人物页面（君主、重臣）已存在或可同步创建
- 页面类型为 organization

## 执行步骤

1. 确定政权名称
2. 收集建国背景和灭亡原因（含《资治通鉴》卷次）
3. 整理在位君主列表及其世系
4. 按模板创建页面（frontmatter + 概览 + 建国背景 + 重大事件 + 君主世系 + 灭亡原因 + 参见）
5. 链接到相关人物页面

## 后置检查

- 起止时间在 frontmatter 中以 ISO 格式标注
- 君主列表含在位年份和世系关系
- 至少 3 条 wikilink 指向已有页面
- 重大事件列表覆盖政权存续期内最关键的 5-10 件大事
