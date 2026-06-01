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

评估 3a：✅ 采纳。白名单追加本项目 memory 子目录（精确到项目级，不泛化 ~/.claude/ 整体）。

评估 3b：❌ 当前代码已正确处理。`_is_external()` 对路径和前缀都做了 `os.path.realpath()`，macOS `/tmp`→`/private/tmp` 自动展开。若仍有问题需提供复现步骤。

### 综合评分

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 建议 1 和 3a 明确真实；建议 2 场景极窄 |
| R 根因准确性 | 2/2 | 三条分析基本准确；3b 对现有代码评估不准确（已修复） |
| S 方案正确性 | 1/2 | 建议 1/3a 方案清晰；建议 2 不具体需另行研究 |
| I 影响范围   | 1/2 | 建议 1 影响 B 类；建议 2 极窄；建议 3 影响子 wiki |
| X 变更风险   | 2/2 | 采纳项低风险 |
| **总分**     | **8/10** | |

**决策**: accept-modified

**调整方向**:
1. ✅ BIRTH.spec 3-0：B 类补充多卷原始格式说明
2. ⏸ PDF 图片标题页 → 另开 issue 调研后单独 RFC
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
| 1 | `BIRTH.spec.md` 3-0 | B 类表格补充多卷原始格式说明 + 新增 checkbox + 拆解指引 | ✅ |
| 2 | `wiki/hooks/restrict_to_project.py` | 白名单追加本项目 memory 路径 | ✅ |

**规范检查**: OK（`python3 -m py_compile` 通过；BIRTH.spec 纯文案变更）
**安全检查**: OK（memory 路径精确到本项目子目录，不泛化 ~/.claude/ 整体）

**Commits**:
- `[96ce999](https://github.com/baojie/memex/commit/96ce999)`: fix(spec+hook): 采纳 RFC-memex-0045 建议 1/3a（语料类型补充 + hook 放行 memory）
  > ⚠️ commit 尚未 push，URL 在 `git push` 后生效

---

## ADM3 Review（2026-06-02）

**结论**: faithful

| # | RFC 要求 | 实施状态 | 说明 |
|---|---------|---------|------|
| 1 | BIRTH.spec 3-0 B 类多卷原始格式 | ✅ | 表格备注 + checkbox + bash 示例 |
| 2 | restrict_to_project.py 放行 memory | ✅ | 路径推导正确，语法验证通过 |
| 3 | 建议 2 PDF 图片标题页 | ⏸ 暂缓 | 另开 issue 调研后单独 RFC |
| 4 | 建议 3b macOS /tmp | ✅ 无需改动 | 当前代码已用 realpath 正确处理 |

**差异说明**: 无。accept-modified 范围内两项全实施，两项按 ADM1 处理。
**回归风险**: BIRTH.spec 新增内容仅指引无逻辑变更；memory 路径放行只影响本项目记忆目录，不影响其他 ~/.claude/ 子路径。
**Issue 关闭**: 是（commit `96ce999`，push 后 URL 生效）
**RFC Status 更新**: implemented
