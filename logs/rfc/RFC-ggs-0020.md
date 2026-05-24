# RFC-ggs-0020 处理日志

**RFC 标题**: 中文 Wiki 标签应与默认语言一致，模板和 BIRTH spec 应声明 tag 语言选择
**Source wiki**: ggs
**创建日期**: 2026-05-25

---

## ADM1 评审（2026-05-25）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 1/2 | 问题真实——tags 中英混用影响一致性和可搜索性，但不影响功能运转 |
| R 根因准确性 | 2/2 | 根因精准——模板 tags 无语言注释，BIRTH spec 无要求，agent 凭习惯选择 |
| S 方案正确性 | 1/2 | 方向正确但目标路径有误——type 模板在 `local/template/` 非 `ref/template/`；BIRTH spec 在 `BIRTH.spec.md` |
| I 影响范围   | 1/2 | 主要影响中文 wiki；BIRTH spec 新增规则可覆盖全部 wiki |
| X 变更风险   | 2/2 | 纯注释/文档变更，零风险 |
| **总分**     | **7/10** | |

**决策**: accept-modified
**理由**: 方向正确但需修正实施目标路径。模板注释在 `local/template/` 逐 wiki 添加，BIRTH spec 规则写入 `BIRTH.spec.md` 质量目标节。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/156

---

## ADM2 实施（2026-05-25）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | ggs local/template/*-schema.md tags 注释 | ✅ | 5 个模板补注释，要求 tags 与 WIKI_LANG 一致 |
| 2 | BIRTH.spec.md 质量目标表 | ✅ | 「语言」行增加 "(含 tags)" + "type 保留英文" |
| 3 | ref/template/About.md | ⚠️ 跳过 | 无 tags 字段 |

> 路径按 accept-modified 调整：`ref/template/` → `local/template/`；`ref/spec/birth-spec.md` → `BIRTH.spec.md`

**Commits**:
- `aba55a4`: fix(BIRTH): RFC-ggs-0020 质量目标表增加 tags 语言一致性要求
- `62ddc35`（ggs）: fix(template): RFC-ggs-0020 模板 tags 字段增加语言一致性注释

---

## ADM3 Review（2026-05-25）

**结论**: faithful
**差异说明**: 实施路径按 accept-modified 调整，核心语义一致。
**Issue 关闭**: 是（#156 closed）
**RFC Status 更新**: implemented

---
