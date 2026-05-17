# RFC-aima-0045 处理日志

**RFC 标题**: ln2pn.py 硬编码语料路径与中文章节正则
**Source wiki**: aima
**创建日期**: 2026-05-18
**GitHub issue**: https://github.com/baojie/memex/issues/63

---

## ADM1 评审（2026-05-18）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 三处硬编码均可直接定位到代码行，AIMA 完全失效 |
| R 根因准确性 | 2/2 | ai-history 原样移植未多 wiki 适配，根因明确 |
| S 方案正确性 | 2/2 | butler.json 配置方案可扩展；实施注意 Preface 实为 "## Preface"（非 # Preface） |
| I 影响范围   | 1/2 | 单文件修复 + 每 wiki 新配置文件，解除 AIMA 阻塞 |
| X 变更风险   | 2/2 | ai-history 保留默认值向后兼容，低风险 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 方案 A 通过 butler.json 配置化，可扩展性强，复用 get_local_config()，向后兼容 ai-history。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/63

---

## ADM2 实施（2026-05-18）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | CORPUS_FILE 改为从 butler.json / get_wiki_root() 读取 | ✅ | |
| 2 | RE_CHAPTER 可配置，默认保留 ai-history 中文正则 | ✅ | |
| 3 | RE_PREFACE 可配置，默认保留 ai-history 中文正则 | ✅ | |
| 4 | 前言 NNN 支持 preface_nnn（单值）和 preface_nnn_map（多值） | ✅ | RFC 建议的单一 preface_nnn 扩展为两种模式 |
| 5 | AIMA 侧 local/config/butler.json 创建 | ✅ | 实际 Preface 为 ## Preface（RFC 写的是 # Preface，已纠正）|

**Commit**: 待用户手动执行

---

## ADM3 Review（2026-05-18）

**结论**: faithful
**差异说明**: preface_pattern 纠正为 `^## Preface$`（RFC 文本有误），实际行为符合 RFC 意图
**Issue 关闭**: 是
**RFC Status 更新**: implemented
