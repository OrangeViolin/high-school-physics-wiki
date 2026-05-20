# RFC-investor-0006: gitignore 模板误排除应跟踪的文件

- **RFC ID**: RFC-investor-0006
- **来源 wiki**: investor
- **Issue**: https://github.com/baojie/memex/issues/98
- **创建日期**: 2026-05-20

---

## ADM1 评审（2026-05-20）

**决策：defer**

### 五维评分

| 维度 | 分 | 理由 |
|------|---|------|
| P 问题真实性 | 1 | `docs/wiki/backlinks.json`/`data/` 被忽略确实影响版本化，但 `corpus/raw/` 是 investor wiki 有意的版权保护选择（注释：版权保护，不提交原文），并非模板 bug |
| R 根因准确性 | 0 | 根因错误：问题出在 investor 自身 `.gitignore`，memex 的 `.gitignore.example` 模板中根本不存在这四条规则 |
| S 方案正确性 | 1 | 方向部分正确（backlinks/data 值得检查），但目标文件错误；不应删除 corpus 版权保护规则 |
| I 影响范围 | 1 | 仅影响 investor wiki |
| X 变更风险 | 1 | 若误删 corpus 版权保护规则有合规风险；目标文件错误也有误操作风险 |

**总分：4 → defer**

### 关键事实

1. `memex/.gitignore.example` 模板中**不含**这四条规则，RFC 前提有误
2. `investor/.gitignore` 中 `corpus/raw/*.txt` 和 `corpus/raw/*.pdf` 的注释为"版权保护，不提交原文"，这是有意为之
3. `investor/.gitignore` 中 `docs/wiki/backlinks.json` 和 `docs/wiki/data/` 的注释为"Build artifacts"，这一部分值得重新审视

### 触发条件（重提 RFC 需满足）

RFC 需重写，明确：

1. **目标文件**：investor wiki 自身的 `.gitignore`，而非 memex 模板
2. **区分两类规则**：
   - `docs/wiki/backlinks.json`、`docs/wiki/data/`——投资人 wiki 是否确实需要将其纳入版本管理？若是，从 `.gitignore` 中移除
   - `corpus/raw/*.txt`、`corpus/raw/*.pdf`——有版权保护需求，**不应**从 `.gitignore` 中移除；此部分不构成问题
3. 提供具体 diff 和实际文件路径
