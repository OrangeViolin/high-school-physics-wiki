# RFC-ggs-0001: comply skill 对非 wiki 页面误输出 CHK6 检查

- **RFC ID**: RFC-ggs-0001
- **来源 wiki**: ggs
- **创建日期**: 2026-05-23
- **GitHub issue**: https://github.com/baojie/memex/issues/127

---

## ADM1 评审（2026-05-23）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 问题可复现，影响所有使用 comply skill 的 wiki 用户 |
| R 根因准确性 | 2/2 | 根因精准：输出模板对非 wiki 文件也输出 CHK6 章节头 |
| S 方案正确性 | 2/2 | 方案简洁：按路径条件控制输出，无副作用 |
| I 影响范围   | 2/2 | comply skill 是 memex 共享 skill，改动影响所有 wiki |
| X 变更风险   | 2/2 | 纯输出格式变更，不改检查逻辑，易回滚 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 问题清晰可复现，根因定位精准，方案改动最小化，改进所有 wiki 的 UX。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/127
