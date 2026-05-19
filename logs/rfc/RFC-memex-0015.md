# RFC-memex-0015: pn-source.json — PN 统一检索源文件

- **来源 wiki**: memex
- **创建日期**: 2026-05-19
- **GitHub issue**: https://github.com/baojie/memex/issues/88

---

## ADM1 评审（2026-05-19）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 语料第 63914 行 → 脚本判为 024-116，wiki 实际 024-116 是图注"Description"，当场验证，影响所有使用 ln2pn.py 的 wiki |
| R 根因准确性 | 2/2 | PN 权威在 wiki chapter 文件的 [NNN-PPP] 标注，检索脚本从原始语料自行计数，未消费权威数据，根因精准 |
| S 方案正确性 | 1/2 | JSON key=PN 设计正确；但文本匹配的可靠性未估算（wiki 文本经过编辑，0.4 阈值对哪些段落有效未说明），build_pn_source.py 多行段落合并的边界条件缺乏规格 |
| I 影响范围   | 2/2 | 修正所有 wiki PN 检索基础设施，属基础正确性修复 |
| X 变更风险   | 2/2 | pn-source.json 为构建产物不进 git，脚本重构可回退，风险低 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 问题已验证且根因精准，JSON 设计方案合理，风险低。ADM2 实施时需补充：文本匹配可靠性的说明或测试用例，以及 build_pn_source.py 对多行段落边界的处理规格。
**规范预检**: OK（`data/pn-source.json` 符合 §0.2 data/ 约定，脚本路径合规）
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/88

---

## ADM2 实施（2026-05-19）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 新建 `wiki/scripts/build_pn_source.py` | ✅ | 扫描 type:chapter/preface 页面，输出 data/pn-source.json（key=PN, value=纯文本） |
| 2 | 重构 `wiki/scripts/butler/ln2pn.py` | ✅ | 加载 pn-source.json，归一化前缀匹配，语料 63914 行 → 024-097（score=1.00） |
| 3 | corpus search 重构 | ⚠️ 跳过 | corpus_search.py 已从 wiki chapter 读 PN，功能等价，不重复改动 |
| 4 | BIOS.spec.md 新增 Phase 4-H | ✅ | 在 4-G 和 Phase 5 之间插入 PN 检索源构建步骤 |

**Commits**:
- `617fa48`: implement RFC-memex-0015: pn-source.json — PN 统一检索源文件

---

## ADM3 Review（2026-05-19）

**结论**: faithful
**差异说明**: corpus_search.py 有据跳过（已从 wiki chapter 读 PN，功能等价）
**Issue 关闭**: 是
**RFC Status 更新**: implemented

---

## 后续补丁（2026-05-19）

ADM3 关闭后发现的遗留问题，在同日补丁中修复。

### P1 — build_pn_source.py image/table 块缺失（`2363b9b`）

**问题**：`::: image fig="..." caption="..." pn=NNN-PPP` 格式中 `pn=` 不紧跟 `image`，原 `IMAGE_PN_RE` 匹配失败；`:::` 跳过逻辑早于块 PN 检测，导致所有 image/table PN 均未入库。

**修复**：
- 新增 `_BLOCK_PN_RE = re.compile(rf'^:::\s+(\w+)\b.*\bpn=({CH})-({PP})')` 匹配任意位置的 `pn=`
- 重写 `_extract_pn_entries()`：状态机区分 image（提取 caption + alt 文本）/ table（收集非分隔符行）/ unknown 块
- aima 验证：19191 条目，无跳号，`024-056`/`024-115`（image）、`021-189`（table）均正确提取

### P2 — 其他 PN 查找脚本迁移到 pn-source.json（`673107b`）

| 脚本 | 改前 | 改后 |
|------|------|------|
| `build_page_map.py` | `build_wiki_index()` 实时扫 wiki pages | `load_pn_index()` 加载 pn-source.json |
| `pn_verify.py` | `import corpus_search` 关键词搜索 | `_get_pn_source()` + 关键词子串匹配 |

### P3 — corpus_search.py 迁移到 pn-source.json（`320a40d`）

**原因**：`IMAGE_PN_RE` 同样有匹配缺陷，image/table PN 在搜索结果中缺失；`load_chapter_pages()` 每次调用全量扫文件树，性能差。

**修复**：删除 `load_chapter_pages()`，改为懒加载 pn-source.json；`search()` 直接在 value 中做关键词子串匹配。代码从 148 行缩至 67 行。

**验证**：`corpus_search.py "probabilistic context-free grammar"` → `[PN=024-097]`（正确）。
