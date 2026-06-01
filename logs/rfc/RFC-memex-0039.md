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
