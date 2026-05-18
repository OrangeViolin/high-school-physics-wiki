# RFC-aima-0059 处理日志

**RFC 标题**: Fix SCN27 corpus_search.py path and argument format
**Source wiki**: aima
**创建日期**: 2026-05-18

---

## ADM1 评审（2026-05-19）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | wiki/scripts/corpus_search.py 确实不存在，butler/ 子目录中才有；任何执行 SCN27 的 agent 必然报 FileNotFoundError |
| R 根因准确性 | 2/2 | 脚本已移至 butler/ 子目录，基因文件未同步更新路径，参数接口也已变更（去掉目录参数，--limit → --max） |
| S 方案正确性 | 2/2 | 直接文本替换路径和参数，并要求全量审计其他受影响文件（实测还有 RCH6、EVV6 同样有误） |
| I 影响范围   | 2/2 | 影响 SCN27（核心建页基因）+ RCH6 + EVV6 三个文件，共 6 处错误调用 |
| X 变更风险   | 2/2 | 仅纠正错误路径与参数，不改变逻辑，低风险易回滚 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 问题可复现、根因精准、修复方案简洁无副作用，影响面广值得立即修复。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/77

---

## ADM2 实施（2026-05-19）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | SCN27 line 50: 路径修正 + 参数修正 | ✅ | `wiki/scripts/butler/corpus_search.py` + `--max 20` |
| 2 | SCN27 line 67: 路径修正 + 参数修正 | ✅ | `wiki/scripts/butler/corpus_search.py` + `--max 10` |
| 3 | 审计其他基因文件 | ✅ | 发现 RCH6（路径错误 + `--pn` 不存在）、EVV6（路径错误 + `--slug` 不存在）并修复 |

**Commits**:
- `257d249`: fix(gene): 修正 SCN27/RCH6/EVV6 中 corpus_search.py 路径与参数错误

---

## ADM3 Review（2026-05-19）

**结论**: faithful

| # | RFC 要求 | 实施状态 |
|---|---------|--------|
| 1 | SCN27 两处路径 + 参数修正 | ✅ 完全实施 |
| 2 | 全量审计其他基因文件 | ✅ 超出 RFC 预估，额外修复 RCH6、EVV6 |
| 3 | RFC Status 更新 | ✅ accepted |

**差异说明**: 无遗漏；超出 RFC 范围额外修复了 RCH6 和 EVV6 两处。
**Issue 关闭**: 是
**RFC Status 更新**: implemented
