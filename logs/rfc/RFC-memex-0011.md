# RFC-memex-0011: skills/atomic/ 代码示例 glob → rglob 适配分桶结构

- **Source wiki**: memex
- **Created**: 2026-05-17
- **GitHub issue**: https://github.com/baojie/memex/issues/50

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 25 个文件 43 处，静态分析已确认，与 RFC-aima-0037 对称的遗漏 |
| R 根因准确性 | 2/2 | spec 层与 scripts 层独立维护，0037 只修了脚本层 |
| S 方案正确性 | 2/2 | glob→rglob + Shell 改 find，与 RFC-aima-0037 一致 |
| I 影响范围   | 2/2 | 所有分桶 wiki 的 butler/建设者均受益 |
| X 变更风险   | 2/2 | 仅 spec 文档改动，不影响任何脚本行为 |
| **总分**     | **10/10** | |

**决策**: accept
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/50

---

## ADM2 实施（2026-05-17）

**实施清单**：

1. ✅ 25 个 spec 文件 Python `.glob("*.md")` → `.rglob("*.md")`
2. ✅ Shell `ls pages/*.md` → `find pages -name "*.md"`（LNT11 等）
3. ✅ Shell `for f in pages/*.md` → `find pages -name "*.md" | while read f`
4. ✅ 章节特定模式 `.glob('第???.md')` → `.rglob('第???.md')`（RFT3/RFT4）
5. ✅ grep/script patterns 手动处理（LNT11、HKP35 等）

**Commit**: 696137f  
**文件数**: 25 files changed, 34 insertions(+), 34 deletions(-)

---

## ADM3 Review（2026-05-17）

**结论**: faithful

对照 RFC Proposed change 全部 5 项实施完整，精确对应 RFC 中 25 个文件列表，无遗漏无偏差。

**Issue #50**: 已关闭  
**Status**: implemented
