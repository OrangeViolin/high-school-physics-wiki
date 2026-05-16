# RFC-memex-0012: 新增 find_page_file() 辅助函数支持分桶单页查找

- **Source wiki**: memex
- **Created**: 2026-05-17
- **GitHub issue**: https://github.com/baojie/memex/issues/51

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 6 个 spec + 多处脚本硬编码路径，分桶后静默失败 |
| R 根因准确性 | 2/2 | 缺少统一的单页路径解析入口 |
| S 方案正确性 | 2/2 | flat-first + rglob fallback 设计简洁，向后兼容 |
| I 影响范围   | 2/2 | 建立跨 wiki 规范 API |
| X 变更风险   | 1/2 | import 路径依赖 CWD；ADM2 需在 spec 示例中标注执行上下文或改相对导入 |
| **总分**     | **9/10** | |

**决策**: accept-modified
**调整方向**: spec 示例中的 import 路径改为实际可用形式（加 sys.path 说明或改为内联函数定义）
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/51
