# RFC-ggs-0007: 建立部署验证基因 CHK13 并更新 BIRTH.spec.md Phase 4-D

- **RFC ID**: RFC-ggs-0007
- **来源 wiki**: ggs
- **创建日期**: 2026-05-24
- **GitHub issue**: https://github.com/baojie/memex/issues/133

---

## ADM1 评审（2026-05-24）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | Phase 4-D 四项人工检查有原文，人工依赖/不可回归/重复劳动问题具体 |
| R 根因准确性 | 2/2 | 根因清晰：设计时无部署验证基因；CHK11/CHK12 职责边界说明准确 |
| S 方案正确性 | 1/2 | D01–D07 方向正确，但 D06 daemon restart 自动化有风险；需解析 JS 配置文件；RFC 未提供脚本草稿 |
| I 影响范围   | 2/2 | 所有 wiki Phase 4-D 均受益，人工验证 → 10 秒自动执行，效益显著 |
| X 变更风险   | 1/2 | 新增文件低风险；替换人工检查为脚本若有盲点可能造成假阳性 |
| **总分**     | **8/10** | |

**决策**: accept
**理由**: 问题真实，方案方向正确。ADM2 调整：D06 标注为可选/需 daemon 已启动；JS 配置解析用正则；提供完整脚本实现。
**规范预检**: OK（CHK13 编号可用）
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/133

---

## ADM2 实施（2026-05-24）

**实施清单**：

| 项 | 内容 | 状态 |
|----|------|------|
| 1 | 新增 `skills/gene/CHK13-deploy-verify.md` | ✅ 完成 |
| 2 | 新增 `wiki/scripts/verify_deploy.py` | ✅ 完成 |
| 3 | 更新 `BIRTH.spec.md §4-D`：4 项人工检查 → CHK13 | ✅ 完成 |

**修正**（accept-modified 调整）：
- D06 标注为可选（不自动执行 daemon restart），全部消息视为信息性
- 配置文件路径修正：RFC 说 `local/config/` → 实际为 `docs/wiki/local/config/`
- 脚本支持 daemon 未运行时降级为文件系统检查

**commit**: `764e36c`

---

## ADM3 Review（2026-05-24）

**对照 RFC Proposed change 逐项核查**：

| RFC 要求 | 实施 | 结论 |
|----------|------|------|
| 建立 CHK13 基因（D01–D07） | `skills/gene/CHK13-deploy-verify.md` 含全部 7 项 | ✅ |
| 创建共享脚本 `verify_deploy.py` | 已创建，ggs 实测全部 PASS | ✅ |
| 更新 BIRTH.spec.md Phase 4-D | 4 项人工检查 → CHK13 一条命令 | ✅ |

**结论**: faithful
**issue**: #133 → 已关闭
