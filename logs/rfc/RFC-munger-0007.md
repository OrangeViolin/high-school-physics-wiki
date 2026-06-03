# RFC-munger-0007 处理日志

**RFC 标题**: edit_page.py 散文质量检查应跳过 fenced code block 内容
**Source wiki**: munger
**创建日期**: 2026-06-04

---

## ADM1 评审（2026-06-04）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 明确可复现，munger R207 实测 7/9 页被拦截，22 skill basic 无法升档，有具体 YAML 代码块示例 |
| R 根因准确性 | 2/2 | 根因定位精准：分段仅检查首字符，未跟踪 fenced code block 状态，YAML 空行导致段落被误判 |
| S 方案正确性 | 2/2 | 方案简洁有效：通过 fence count 奇偶追踪 code block 状态，跳过内部段落，不干涉正常 prose 检查 |
| I 影响范围   | 1/2 | 修改共享引擎 `edit_page.py`，影响所有 wiki，但实际拦截只出现在含长代码块（skill/list）的页面上 |
| X 变更风险   | 2/2 | 低风险、易回滚，改动局限在两个检查函数，fence 追踪逻辑简单可靠 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 问题明确、根因精准、方案简洁有效，且阻塞 munger Phase 5/6 升档冲刺，P1 优先级。

**规范预检**: OK
**安全预检**: OK  
**GitHub issue**: https://github.com/baojie/memex/issues/264

---

## ADM2 实施（2026-06-04）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 新增 `_split_paras_skip_code` 辅助函数 | ✅ | fence count 奇偶追踪 code block 状态 |
| 2 | `_check_para_length` 改用新分段 | ✅ | 替换 `re.split(r"\n\n+", text)` 为 `_split_paras_skip_code(text)` |
| 3 | `_check_emdash_density` 改用新分段 | ✅ | 同上 |
| 4 | `ref/散文质量强制规范.md` 添加 code block 例外 | ✅ | 在"三层强制体系"前添加例外说明 |

**Commits**:
- [51e4f1c](https://github.com/baojie/memex/commit/51e4f1c): implement RFC-munger-0007

---

## ADM3 Review（2026-06-04）

**结论**: faithful
**差异说明**: RFC 中目标函数误写为 `_check_emdash_per_para`（实际为 `_check_emdash_density`），实施时按正确函数名修改，忠实于 RFC 意图。
**Issue 关闭**: 是
**RFC Status 更新**: implemented
