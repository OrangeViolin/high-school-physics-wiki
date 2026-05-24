# RFC-memex-0029 处理日志

**RFC 标题**: 清理 `wiki/public/` 过时路径引用
**Source wiki**: memex
**创建日期**: 2026-05-25

---

## ADM2 实施（2026-05-25）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | Phase 1: 7 个 skill 文件路径修正 | ✅ | beaver/chapter-scan/editor/grow/serendipity/why + local/config 文件 |
| 2 | Phase 1: BIRTH.spec.md 数据路径 | ✅ | pages.lite.json + backlinks.json |
| 3 | Phase 2: 22+ 脚本 docstring 路径修正 | ✅ | 27 文件 47 处替换（含 butler/ + hooks/） |
| 4 | Phase 3: ref/spec/ 数据路径修正 | ✅ | 8 文件 23 处替换，引擎路径不动 |
| 5 | 额外: .claude/skills/README.md | ✅ | 3 处依赖路径 |
| 6 | 额外: skills/butler/SKILL.md | ✅ | 2 处路径 |

**Commits**:
- 3abd671a80f0a7a2c34d5c3ab2eaa5552f08dd86: implement RFC-memex-0029

---

## ADM3 Review（2026-05-25）

**结论**: faithful
**差异说明**: 无。全部 3 阶段按 RFC 要求完整实施，引擎路径保持不变。
**Issue 关闭**: 是
**RFC Status 更新**: implemented
