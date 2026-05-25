---
id: rfc-birth-phase2-localcss-theme
title: BIRTH.spec.md Phase 2 补充 local.css 主题配色步骤
status: proposed
date: 2026-05-25
---

## 问题描述

BIRTH.spec.md Phase 2（Wiki 配置）目前包含 2-A（JS 配置）→ 2-B（About 页）→ 2-C（Hero 视觉）→ 2-D（验证）→ 2-E（提交），但缺失了一个重要步骤：从 `wiki/themes/` 选择配色方案并写入 `local.css`。

该步骤已存在于 `ref/spec/workflow-book-to-wiki.md §2.3`（local.css 主题），但从未被纳入 BIRTH.spec.md，导致按 BIRTH 流程启动新 Wiki 时会跳过主题配色，网站以默认（无主题）样式呈现。

## 建议改动

在 BIRTH.spec.md Phase 2 的 **2-C（Hero 视觉设计）之后、2-D（验证）之前** 新增一节：

### 2-C-2 local.css 主题配色

- [ ] 浏览 `$MEMEX_ROOT/wiki/themes/` 下的配色方案，选择一个适合本 Wiki 主题的方案
- [ ] 将选中的 CSS 文件复制为 `docs/wiki/local/local.css`，或在 `docs/wiki/local/` 下创建 `local.css`，在 Section 1 解注释颜色变量、填入主题色
- [ ] 按需启用 Section 2（页面类型边框）和 Section 6（list 页标题链接）
- [ ] 本地验证：`./wiki-daemon.sh start`，确认页面颜色正确渲染

### 编号说明

现有 2-C 之后插入此节，2-D（验证）和 2-E（提交）编号不变。2-D 的验证范围应包含 local.css 的渲染效果。

## 理由

1. **完整性**：`wiki/themes/` 提供了 50 套完整配色方案，是开箱即用的基础设施，BIRTH 流程应引导用户使用
2. **一致性**：`workflow-book-to-wiki.md` 已有此步骤，BIRTH.spec.md 作为主流程文件不应缺失
3. **时机合理**：Hero 视觉设计（2-C）完成后再做 local.css 主题，视觉工作在验证（2-D）前集中完成
