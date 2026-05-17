# RFC-aima-0042 处理日志

**RFC 标题**: build_sentence_index.py 英文支持与噪声过滤
**Source wiki**: aima
**创建日期**: 2026-05-17

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 五类 bug 均代码验证：L30/32（PN正则）、L47-53（clean无图片处理）、L116（中文文件名硬编码）、L231（glob模式） |
| R 根因准确性 | 2/2 | 每处精确代码定位，因果清晰 |
| S 方案正确性 | 1/2 | 七项 change 技术正确；缺 `## Test case`（扣1分）；Change 7 全局改 MIN_LEN=15 会破坏中文 wiki 短句 |
| I 影响范围   | 2/2 | 影响所有非中文 wiki，脚本绑定中文是架构级限制 |
| X 变更风险   | 1/2 | 改动幅度大（7项）；Change 7 全局化有向后兼容风险；Change 5 过滤策略与 build_fts_index.py 不一致 |
| **总分**     | **8/10** | |

**决策**: accept-modified
**理由**: 核心问题真实，修复方向正确。三处调整：(1) Change 7 MIN_LEN 按语言分（zh=3, en=15），保持中文向后兼容；(2) Change 5 用 `type: chapter` frontmatter 过滤，与 build_fts_index.py 一致；(3) WIKI_LANG 通过 `--lang` CLI 参数传入，不从 local/config.md 读取。
**GitHub issue**: https://github.com/baojie/memex/issues/56

---

## ADM2 实施（2026-05-17）

**实施清单**：

| # | RFC 要求（accept-modified 范围） | 状态 | 说明 |
|---|----------------------------------|------|------|
| 1 | `split_sentences(lang)` + `_split_en` 带缩写保护 | ✅ | L80-118 |
| 2 | `clean()` 增加图片 + HTML 注释过滤 | ✅ | L55-64 |
| 3 | 跳过裸图片段落 | ✅ | clean 后空串过滤 L166 |
| 4 | PARA_RE / BLOCK_OPEN_RE 支持字母前缀+4位数字 | ✅ | L32-33 |
| 5 (modified) | `rglob + type:chapter` 过滤，`pn_prefix` 章节 ID | ✅ | L198-210, L136-145 |
| 6 | `_CITATION_ONLY_RE` 过滤孤立引用括号 | ✅ | L52, L174 |
| 7 (modified) | MIN_LEN 按语言（zh=3, en=15） | ✅ | L54 |

**Commits**:
- `851bae1`: feat(sentence-index): 英文支持与噪声过滤（RFC-aima-0042）

---

## ADM3 Review（2026-05-17）

**结论**: faithful（对 accept-modified 范围）
**差异说明**: Change 5/7 按决策调整（type:chapter 过滤 + 按语言 MIN_LEN）；WIKI_LANG 通过 --lang 参数传入；均符合 accept-modified 范围
**Issue 关闭**: 是
**RFC Status 更新**: implemented
