# RFC-investor-0005 处理日志

**RFC 标题**: wiki-daemon.sh restart 只停止不重新启动
**Source wiki**: investor
**创建日期**: 2026-05-20

---

## ADM1 评审（2026-05-20）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | set -e + (( i++ )) 当 i=0 时返回 exit code 1，_stop while 循环首次迭代即退出脚本，_start 永远不执行，可复现，影响 7 个 wiki |
| R 根因准确性 | 1/2 | 部分正确：意识到 stop 错误导致 start 未执行，但误判为"restart 分支缺少 start"；实际 restart 分支始终有 _stop; _start，真正根因是 Bash (( i++ )) 在 i=0 的 set -e 陷阱 |
| S 方案正确性 | 0/2 | 提议的 stop; start 与现有 _stop; _start 逻辑等价，不能解决根因；正确修复是 (( i++ )) → i=$(( i + 1 )) |
| I 影响范围   | 2/2 | 影响全部 7 个 wiki（investor/aima/tongjian/ai-history/shiji-kb/honglou/three-body）及 memex 模板 |
| X 变更风险   | 2/2 | 仅改一处数学表达式，无功能变化，易回滚 |
| **总分**     | **7/10** | |

**决策**: accept-modified
**理由**: 问题真实且影响广泛，但提议修复方向错误。ADM2 应修正 _stop 函数的 (( i++ )) → i=$(( i + 1 ))，并同步到所有 wiki 和 memex 模板。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/97

---

## ADM2 实施（2026-05-20）

**实施清单**（按 Evaluation Note 调整方向执行）：

| # | RFC 要求（调整后） | 状态 | 说明 |
|---|---------|------|------|
| 1 | investor/wiki-daemon.sh: (( i++ )) → i=$(( i + 1 )) | ✅ | commit be54a68 |
| 2 | aima/wiki-daemon.sh: 同上 | ✅ | commit 700347f |
| 3 | tongjian/wiki/wiki-daemon.sh: 同上 | ✅ | commit 13c00af |
| 4 | ai-history/wiki/wiki-daemon.sh: 同上 | ✅ | commit 3a04e16e |
| 5 | shiji-kb/wiki/wiki-daemon.sh: 同上 | ✅ | commit d88dec6b |
| 6 | honglou/wiki/wiki-daemon.sh: 同上 | ✅ | commit c5e9a3ba |
| 7 | three-body/wiki/wiki-daemon.sh: 同上 | ✅ | commit a68de30 |
| 8 | memex/wiki-daemon.sh.example: 同上 | ✅ | commit 26d201d |

**Commits**:
- `26d201d`: memex 模板 + 日志
- `be54a68`: investor
- `700347f`: aima
- `13c00af`: tongjian
- `3a04e16e`: ai-history
- `d88dec6b`: shiji-kb
- `c5e9a3ba`: honglou
- `a68de30`: three-body

---

## ADM3 Review（2026-05-20）

**结论**: faithful
**差异说明**: 无（所有 8 处均按 Evaluation Note 调整方向忠实实施）
**Issue 关闭**: 是
**RFC Status 更新**: implemented
