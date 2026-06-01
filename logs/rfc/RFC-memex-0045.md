# RFC-memex-0045 处理日志

**RFC 标题**: [dskb] 多卷 + 受版权 wiki 建设的设计建议（PRE18 / 类型分类 / hook）
**Source issue**: https://github.com/baojie/memex/issues/258（标题缺 RFC- 前缀，用户授权按 RFC 流程处理，编号顺延 0045）
**报告者 wiki**: dskb
**创建日期**: 2026-06-02

---

## ADM1 评审（2026-06-02）

### 三条建议逐项分析

**建议 1 — BIRTH.spec 3-0 B 类不覆盖多卷原始格式** ✅ 采纳

> B 类「多文件」假定已是 MD，3-B epub 转换整体跳过。但多卷原始 epub/PDF 需逐卷转换。
> 建议 B 类细分或在 3-0 说明。

评估：缺口真实。当前 BIRTH.spec 3-0 只假设 B 类文件已是 MD。需补充"多卷原始格式"分支，提供循环执行各卷转换的指引。

**建议 2 — PDF 章节边界在图片标题页失效** ⏸ 暂缓（需更充分调研）

> PDF 标题页为图片时，PyMuPDF 提取文本无干净的章节标题行，PRE18 自动切分会漏切。
> 建议增加「PDF 标题页为图片」分支。

评估：问题真实但场景极窄（PDF 的章节标题全部以图片形式存在）。PRE18（`PRE18-heading-structure-rebuild.md`）的设计前提是"标题行存在但被展平"，而非"标题行不存在"。修复需要：
1. 先调研 PyMuPDF 能否检测图片式标题页（OCR? 布局分析?）
2. 再决定是改 PRE18 还是加新的预处理步骤
→ **建议另开 issue 做实验后再提 RFC**

**建议 3 — restrict_to_project.py hook** 

> 3a: Edit/Write 分支拦截项目级 memory 路径（`~/.claude/projects/<proj>/memory/`）
> 3b: macOS `/tmp`→`/private/tmp` symlink 导致 /tmp 白名单失效

评估 3a：✅ 采纳。Add `os.path.expanduser("~/.claude/projects/")/memory/` 到白名单（精确到项目的 memory 子目录，不泛化 ~/.claude/ 整体）。

评估 3b：❌ 当前代码已正确处理。`_is_external()` 对路径和前缀都做了 `os.path.realpath()`，macOS `/tmp`→`/private/tmp` 自动展开。白名单 `/tmp/` 的 `allowed_real` 为 `/private/tmp/`，匹配正确。*若用户仍有问题，需提供复现步骤。*

### 综合评分

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 建议 1 和 3a 明确真实；建议 2 真实但场景极窄 |
| R 根因准确性 | 2/2 | 三条分析基本准确；3b 对现有代码的评估不准确（已修复） |
| S 方案正确性 | 1/2 | 建议 1/3a 方案清晰；建议 2 方案不具体，需另行研究；3b 无需改动 |
| I 影响范围   | 1/2 | 建议 1 影响 B 类用户；建议 2 影响极窄 PDF 场景；建议 3 影响所有子 wiki |
| X 变更风险   | 2/2 | 采纳项低风险（spec 补充 + 白名单加路径） |
| **总分**     | **8/10** | |

**决策**: accept-modified

**调整方向**:
1. ✅ BIRTH.spec 3-0：B 类表格补充"多卷原始 epub/PDF"说明
2. ⏸ PDF 图片标题页 → 另开 issue 调研后单独提 RFC
3a. ✅ restrict_to_project.py：白名单追加本项目 memory 路径
3b. ✅ 无需改动（当前代码已正确处理）

**规范预检**: OK
**安全预检**: OK（memory 路径精确到项目子目录，不泛化）

**GitHub issue**: https://github.com/baojie/memex/issues/258

---

## ADM2 实施（2026-06-02）

**实施清单**：

| # | 文件 | 改动 | 状态 |
|---|------|------|------|
| 1 | `BIRTH.spec.md` 3-0 | B 类表格备注列补充多卷原始格式说明 | |
| 2 | `wiki/hooks/restrict_to_project.py` | 白名单追加本项目 memory 路径 | |

**Commits**:
- `[sha]`: fix(spec+hook): 采纳 RFC-memex-0045 建议 1/3a（语料类型补充 + hook 放行 memory）

---

## ADM3 Review（YYYY-MM-DD）

**结论**: faithful / partial / diverged
**差异说明**: 
**Issue 关闭**: 是 / 否
**RFC Status 更新**: implemented / partial-implemented / rejected
