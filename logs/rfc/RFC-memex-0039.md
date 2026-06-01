# RFC-memex-0039 处理日志

**RFC 标题**: [dskb→memex] 三段 volume PN 方案（VVV-NNN-PPP）端到端不被支持
**Source issue**: https://github.com/baojie/memex/issues/252（标题缺 RFC- 前缀，用户授权按 RFC 流程处理，编号顺延 0039）
**报告者 wiki**: dskb（Death Stranding 小说双卷）
**创建日期**: 2026-06-01

---

## ADM1 评审（2026-06-01）

### 复核 issue 中三项断言

| 断言 | 复核结果 |
|------|---------|
| `build_fts_index.py` 按 chapter 字段去重 → 跨卷碰撞 | ✅ 真实。`build_fts_index.py:236-257` `seen: set[int]` 以 `chap_info["n"]`（来自 `chapter_num`/`chapter`/`book_seq`，纯 int）去重。双卷各 1–8 章必然碰撞，后 8 章被丢弃 |
| `build_sentence_index.py` `normalize_pn` 截断到 2 段 | ⚠️ 部分误判。`normalize_pn:148-153` 截断到 `VVV-NNN` 是**设计行为**，`pn_validator.py:166-171` 配套以 sid 前缀匹配三段 PN。但若 `pn_prefix` 在两卷同章值相同（如均为 `001`），sentence_index 输出文件名仍碰撞——根因在 frontmatter `pn_prefix` 命名未带卷号，而非 `normalize_pn` 错误 |
| `pn_patterns.py` `VOL = [A-Za-z0-9]{3}` 强制 3 字符 | ✅ 真实且为根因。`pn_patterns.py:28` 写死 `{3}`，`LAW.spec.md` 三段 PN 节未声明此宽度约束。用户写 `[1-001-001]` 时 PN_ANCHOR_RE 不匹配 → 0 段落，无报错 |

### 五维评分

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 两项确认真实，且静默失效危险（无报错） |
| R 根因准确性 | 2/2 | 根因定位准确（FTS dedup key + VOL 宽度）；sentence_index 项需重述 |
| S 方案正确性 | 1/2 | 方向 1（全链路修复）正确但需调整：sentence_index 不改、改要求 `pn_prefix` 带卷号 |
| I 影响范围   | 1/2 | 改动 2 脚本 + 1 spec；影响所有 wiki 的 PN 工具链 |
| X 变更风险   | 1/2 | VOL 放宽到 `{1,3}` 不影响既有 wiki（`{3}` 是 `{1,3}` 子集）；FTS dedup 改用复合键需保证非 volume 行为不变 |
| **总分**     | **7/10** | |

**决策**: accept-modified

**调整方向**：
1. `pn_patterns.py`: VOL 放宽到 `[A-Za-z0-9]{1,3}`，并在注释和 LAW.spec.md 中明确"1–3 字符"
2. `build_fts_index.py`: 去重键改为 `pn_prefix`（字符串）当存在；回退到 `seq`（int）。对 volume 方案 `pn_prefix=VVV-NNN` 天然唯一；对 standard 方案 `pn_prefix=NNN` 与 seq 等价
3. `LAW.spec.md` §三 三段 PN 节补充：「VVV 长度 1–3 字符（字母/数字），各章 `pn_prefix=VVV-NNN` 在跨卷范围内唯一」
4. **不动** `build_sentence_index.py`：现有 normalize_pn + sid 前缀匹配的协议是正确设计；要求用户在 frontmatter 写 `pn_prefix: V01-001`（而非 `001`）即可避免文件名碰撞——通过 spec 明确即可
5. 静默失效防护：本轮先不加（属增强，超 RFC 范围）

**GitHub issue**: https://github.com/baojie/memex/issues/252

---

## ADM2 实施（2026-06-02）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | pn_patterns.VOL 放宽到 1–3 字符 | ✅ | `[A-Za-z0-9]{3}` → `[A-Za-z0-9]{1,3}` + 注释 |
| 2 | build_fts_index 去重键改 pn_prefix | ✅ | seen 用 pn_prefix 字符串，回退 seq；排序键 (pn_prefix, seq) |
| 3 | LAW.spec.md VVV 约束与 pn_prefix 唯一性 | ✅ | §三 三段 PN 节补充两条说明 |
| 4 | build_sentence_index 不动 | ✅ | 已确认现行 normalize_pn + sid 前缀匹配为正确设计 |

**规范检查**: OK（`python3 -m py_compile` 通过）
**安全检查**: OK（无 memex 路径外写入，无凭据，无破坏性操作）

**Commits**:
- `6267f75`: fix(pn): 修复 volume PN 方案端到端不被支持（RFC-memex-0039）

---

## ADM3 Review（2026-06-02）

**结论**: faithful

| RFC 项 | commit 6267f75 落地情况 |
|--------|------------------------|
| VOL 放宽 + 文档化 | pn_patterns.py:28 + LAW.spec.md §三 |
| FTS 去重键修正 | build_fts_index.py:235-264 + 排序键 :271-273 |
| sentence_index 不动 | 已说明设计意图，未改动 |

**差异说明**: 无。accept-modified 调整方向全部按 ADM1 落地。
**回归风险**: 单卷 standard wiki 因 `pn_prefix` 为空字符串落回 seq 去重，行为不变。volume 方案下 `pn_prefix=VVV-NNN` 字符串排序与既往按 chapter_num 排序在卷内一致。
**RFC Status 更新**: implemented（无独立 RFC 文件，仅记录日志）
**Issue 关闭**: 是

---

## 补正与测试覆盖（2026-06-02）

**触发**：
1. 用户反馈：VVV 宽度上限应为 4（如 BPLI/2024 风格卷代号），不只 3
2. 用户要求：为修改的 `pn_patterns.py` / `build_fts_index.py` 补充测试用例

**改动**：

1. `pn_patterns.py` 重构 VOL 放宽方式（避免破坏 2 段 PN 严格性）：
   - 新增 `VV = [A-Za-z0-9]{1,4}` 专用于 3 段 PN 卷号
   - 保留 `VOL = [A-Za-z0-9]{3}` 用于 2 段 PN 首段（章号严格 3 位）
   - 引入 `FIRST` 复合模式：`(?:(?=VV-PP-PP)VV|VOL)` —— lookahead 探测 3 段时用 VV，否则强制 VOL
   - 所有 primary patterns（PN_ANCHOR_RE / PN_CITE_RE / RE_PN_FULL 等）改用 `FIRST`
   - `RE_BARE_PN` 改为 `(?:VV-\d{3,4}-\d{3,4}|VOL-\d{3,4})` 显式两段/三段分支
   - 影响：`[03-042]`（2 段，首段 2 字符）仍正确拒绝；`[1-001-001]`、`[BPLI-001-001]` 现合法

2. `LAW.spec.md` VVV 上限改为 4 字符

3. 新增 `wiki/tests/test_pn_patterns.py` 5 个 PN_ANCHOR_RE 用例覆盖 VV 1/2/4/5 字符 + 数字 4 位
4. 新增 `wiki/tests/test_pn_patterns.py` 5 个 RE_BARE_PN 用例覆盖 VV 1/2/4 字符 + 5 字符拒绝 + 2 段保留严格性
5. 新增 `wiki/tests/test_pn_patterns.py` 3 个 VV fragment 用例（接受 1-4 / 拒绝 5+ / 拒绝空串）
6. 新增 `wiki/tests/test_build_fts_index.py` 4 个用例：
   - `test_two_volumes_no_dedup_collision`：双卷各 3 章重叠 → 输出 6 章 12 段（修复前会被压成 3 章）
   - `test_two_volumes_sort_order`：双卷乱序写入 → 输出 vol1-ch1/vol1-ch2/vol2-ch1/vol2-ch2 有序
   - `test_single_volume_standard_unchanged`：单卷向后兼容
   - `test_no_pn_prefix_fallback_to_seq`：无 pn_prefix 时回退按 chapter int 去重

**测试结果**：
- `test_pn_patterns.py`: 130 passed, 6 failed（**全部为 pre-existing**：PP=`\d{2,4}` 与测试期望 `\d{3,4}` 的历史不一致，与本 RFC 无关）
- `test_build_fts_index.py`: 4/4 passed

**已知遗留**（超本 RFC 范围）：
- `pn_format_to_pattern('{pn_prefix}-{ppp:03d}')` 生成 `[A-Za-z0-9]+-\d{3}`，无法正确匹配 3 段锚点 `[1-001-001]`（pn_prefix 含 `-` 导致截断）。多卷 wiki 需显式配置 `pnFormat: "{vol}-{chapter_num:03d}-{ppp:03d}"`。后续可考虑令模板生成函数感知多段 pn_prefix。

