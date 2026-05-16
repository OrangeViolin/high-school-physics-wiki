# RFC-tongjian-0002 处理日志

**RFC 标题**: 页面拼音分片标准化 — 引入 memex 共享规范
**Source wiki**: tongjian
**创建日期**: 2026-05-17

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 四个缺口清晰可复现：page_bucket.py 未共享、registry 无 path 字段、前端硬编码平铺路径、history 路径无规范。shiji-kb 已超阈值，影响面覆盖所有 wiki |
| R 根因准确性 | 2/2 | 事后迁移/path 是适配产物/缺省假设平铺，三个根因互相印证，无遗漏 |
| S 方案正确性 | 2/2 | 五项提案逐一对应根因，fallback 降级（`meta.path \|\| pid + '.md'`）保证向前兼容 |
| I 影响范围   | 2/2 | 影响所有现有 wiki 及新建 wiki 流程，是系统级共享标准 |
| X 变更风险   | 1/2 | build_registry.py 修改影响所有 wiki 注册表生成，router.js 改动影响所有 wiki 前端；有 fallback 设计降低风险，但需验证 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 问题真实紧迫（shiji-kb 已超阈值），方案完整且有向前兼容降级保护。实施时需将 page_bucket() 算法描述抽象为"拉丁化后两字母"而非"拼音"，中文用拼音、ASCII 直取字母、其他非 ASCII 字符用 unicodedata NFD 正规化后取 alpha 字符，保证算法跨语言 wiki 通用。
**规范预检**: OK — ref/spec/data-page-bucket.md 已存在，本次实施应在其基础上补充共享模块声明
**安全预检**: OK — 无安全风险
**GitHub issue**: https://github.com/baojie/memex/issues/46
