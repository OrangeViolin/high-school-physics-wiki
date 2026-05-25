# RFC-memex-0030: BIRTH.spec.md Phase 2 补充 local.css 主题配色步骤

- **Status**: implemented
- **Date**: 2026-05-25
- **Source wiki**: memex
- **Target**: `BIRTH.spec.md` Phase 2
- **Issue**: https://github.com/baojie/memex/issues/164

---

## Problem

BIRTH.spec.md Phase 2（Wiki 配置）目前包含 2-A（JS 配置）→ 2-B（About 页）→ 2-C（Hero 视觉）→ 2-D（验证）→ 2-E（提交），但缺失了一个重要步骤：从 `wiki/themes/` 选择配色方案并写入 `local.css`。

该步骤已存在于 `ref/spec/workflow-book-to-wiki.md §2.3`（local.css 主题），但从未被纳入 BIRTH.spec.md，导致按 BIRTH 流程启动新 Wiki 时会跳过主题配色，网站以默认（无主题）样式呈现。

## Root cause

BIRTH.spec.md 最初编写时，`wiki/themes/` 主题库尚未建立；主题库完成后未回头补入 BIRTH.spec.md，形成了规范间的 gap。

## Proposed change

在 BIRTH.spec.md Phase 2 的 **2-C（Hero 视觉设计）之后、2-D（验证）之前** 新增以下小节：

```markdown
### 2-C-2 local.css 主题配色

项目根目录 `wiki/themes/` 提供了 50 套配色方案（含深色/浅色/纸色系），
覆盖 `:root` CSS 变量、首页 Hero、Knowledge 面板、文章正文、实体卡片类型色、
质量徽章等全部视觉元素。

- [ ] 浏览 `$MEMEX_ROOT/wiki/themes/README.md`，了解配色方案分类
- [ ] 选择一个适合本 Wiki 主题的方案，复制为 `docs/wiki/local/local.css`：

  ```bash
  cp "$MEMEX_ROOT/wiki/themes/31-xuan-paper-classic.css" docs/wiki/local/local.css
  ```

- [ ] 编辑 `docs/wiki/local/local.css`，按需调整 Section 2（页面类型边框色）和 Section 6（list 页标题链接）
- [ ] 本地验证：`./wiki-daemon.sh start`，页面颜色正确渲染，控制台无报错
```

### 编号说明

2-C 之后插入此节（编号 2-C-2），后续 2-D（验证）、2-E（提交）编号不变。2-D 的验证范围应包含 local.css 的渲染确认。

## Implementation

**Review**: faithful
**Date**: 2026-05-25
**Commits**:
- baojie/memex@8f239a6: implement RFC-memex-0030 — BIRTH.spec.md Phase 2 补充 local.css 主题配色步骤
