# RFC-buffett-0005 处理日志

**RFC 标题**: 首页插件 book card 支持 volume 过滤
**Source wiki**: buffett
**创建日期**: 2026-05-26

---

## ADM3 Review（2026-05-26）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | BOOK_META 增加可选 volume 字段 | ✅ | buffett hero.js 各卷均有 volume |
| 2 | renderBookCard volume 过滤 | ✅ | `^${volume}-\d{3,8}$` 正则匹配 |
| 3 | renderBookStrip 降级路径 | ✅ | 支持 volume 风格 ID |
| 4 | buffett 配置切换 | ✅ | BOOK_DISPLAY=card, BOOK_META 含 volume |

**结论**: faithful
**差异说明**: 无（排序用 chapter 而非 year，与 hero.js 配置一致）

**Commits**:
- baojie/memex@61bd3cf: feat(home): renderBookCard/renderBookStrip 支持 volume 过滤
- baojie/buffett@11267d5: feat: 页面 ID 从年份改为章节号 NNN 体系 + home 插件 volume 过滤

**Issue 关闭**: 是
