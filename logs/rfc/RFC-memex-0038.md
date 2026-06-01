# RFC-memex-0038 处理日志

**RFC 标题**: [memex] init_skills.sh 应支持按项目安装 skills，不应强制全局（含 set -u 收尾崩溃）
**Source wiki**: memex
**创建日期**: 2026-06-01

---

## ADM1 评审（2026-06-01）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 强制全局安装污染所有项目命令面板；set -u 崩溃误判失败 |
| R 根因准确性 | 2/2 | 脚本设计仅考虑全局一次安装；全角标点紧跟变量名触发 bash 解析歧义 |
| S 方案正确性 | 2/2 | --project 向后兼容；${linked} 修正直达根源 |
| I 影响范围   | 1/2 | 仅 init_skills.sh + GUIDE.md |
| X 变更风险   | 2/2 | 默认行为不变，零风险 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 两个问题均真实可复现，修复方案简洁有效，向后兼容。规范/安全预检均 OK。
**GitHub issue**: https://github.com/baojie/memex/issues/244

---

## ADM2 实施（2026-06-01）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | init_skills.sh --project 参数 | ✅ | 默认全局，--project ./<dir> 均支持 |
| 2 | GUIDE.md 补充安装范围说明 | ✅ | 含全局 vs 项目安装取舍说明 |
| 3 | ${linked} 等变量名定界修复 | ✅ | 三个变量均已加花括号 |

**规范检查**: OK
**安全检查**: OK

**Commits**:
- `ad60a9f`: fix(init_skills): 支持按项目安装 skills + 修复 set -u 收尾崩溃

---

## ADM3 Review（2026-06-01）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是（已关闭）
**RFC Status 更新**: implemented（无 RFC 文件，仅记录日志）
