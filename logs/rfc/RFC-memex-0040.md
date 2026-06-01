# RFC-memex-0040 处理日志

**RFC 标题**: [dskb] build_pn_source.py 崩溃：ImportError cannot import name 'CH'
**Source issue**: https://github.com/baojie/memex/issues/253（标题缺 RFC- 前缀，用户授权按 RFC 流程处理，编号顺延 0040）
**报告者 wiki**: dskb
**创建日期**: 2026-06-02

---

## ADM1 评审（2026-06-02）

### 问题分析

`build_pn_source.py:23` 从 `pn_patterns` 导入 `CH`，但 `pn_patterns.py` 最近重构中已将 `CH` 改为 `VOL`/`_LINT_CH`（RFC-memex-0039），未同步更新 `build_pn_source.py` → `ImportError` 直接崩溃。

此外，`_BLOCK_PN_RE`（行 40）只匹配两段式 PN（`pn=NNN-PPP`），未纳入三段式 volume PN（`pn=VVV-NNN-PPP`）支持。

### 五维评分

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | `ImportError` 直接使脚本崩溃，BIRTH Phase 5-F（PRE20）流程中断。明确可复现 |
| R 根因准确性 | 2/2 | `CH`→`VOL`/`_LINT_CH` 重构后 import 未同步，三处遗迹（import + `_FIRST` + `_BLOCK_PN_RE`） |
| S 方案正确性 | 2/2 | 替换为 `VOL`（同名同类型，Python 命名规范禁止外部 import `_` 前缀私有名）；简化冗余 alternation；扩展 `_BLOCK_PN_RE` 可选匹配第三段 |
| I 影响范围   | 2/2 | 影响所有 wiki 的 BIRTH Phase 5-F（pn-source.json 生成） |
| X 变更风险   | 2/2 | `VOL` 与旧 `CH` 正则一致；三段式扩展纯可选 group，不破坏既有关配；单文件改动，即时可验证 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: ImportError 导致 BIRTH 官方脚本完全不可用。修复路径明确（替换为 `VOL` + 扩展三段 PN），风险极低。
**规范预检**: OK（无违反项目规范项）
**安全预检**: OK（无敏感信息、无配置风险）
**GitHub issue**: https://github.com/baojie/memex/issues/253

---

## ADM2 实施（2026-06-02）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | import `CH` → `VOL` | ✅ | `pn_patterns` 的 `CH` 已不存在，改用公开的 `VOL`（`_LINT_CH` 是私有名不应外部 import）|
| 2 | 简化 `_FIRST` | ✅ | `_FIRST = rf'(?:{VOL}|{CH})'` → `_FIRST = VOL`（去除冗余 alternation） |
| 3 | `_BLOCK_PN_RE` 支持三段 PN | ✅ | 正则加 `(?:-({PP}))?` 可选第三段；handler 条件拼接 `blk.group(4)` |
| 4 | 语法验证 | ✅ | `python3 -m py_compile` 通过 |

**规范检查**: OK（`python3 -m py_compile` 通过）
**安全检查**: OK（无 memex 路径外写入，无凭据，无破坏性操作）

**Commits**:
- `[c276ee2](https://github.com/baojie/memex/commit/c276ee2)`: fix(pn): build_pn_source.py ImportError + 三段 PN 块级支持（RFC-memex-0040）
  > ⚠️ commit 尚未 push，URL 在 `git push` 后生效

---

## ADM3 Review（2026-06-02）

**结论**: faithful

| # | RFC 要求 | 实施状态 | 说明 |
|---|---------|---------|------|
| 1 | import `CH` → `VOL` | ✅ | `CH`→`VOL`，`_LINT_CH` 私有名未用 |
| 2 | 简化 `_FIRST` | ✅ | 去冗余 alternation |
| 3 | `_BLOCK_PN_RE` 三段 PN | ✅ | 可选第三段 group(4) |
| 4 | block handler 三段 PN | ✅ | 条件拼接 group(4) |

**差异说明**: 无。所有项按 ADM1 评估方向完整实施。
**回归风险**: 非 volume wiki（只有两段式 PN）因可选组不命中，行为完全不变。volume wiki 此前 `:::` block 中三段 PN 因不匹配被跳过→现在正确收录。
**Issue 关闭**: 是（commit `c276ee2`，push 后 URL 生效）
**RFC Status 更新**: implemented
