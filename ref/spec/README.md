# ref/spec/ — 技术规范目录

本目录存放 Memex 生态的共享技术规范文档，涵盖框架设计、工作流、质量标准、命名规范等方面。

文件命名遵循前缀分类约定：同类规范共享前缀，便于快速定位。

共 26 篇（meta×3 · sys×3 · data×6 · content×4 · quality×4 · workflow×6），更新于 2026-05-16。

---

## 目录索引

### `meta-` 元层面框架与流程

| 文件 | 说明 |
|------|------|
| [meta-framework.md](meta-framework.md) | Memex Wiki 框架总览：组件说明、Butler 系统、初始化步骤 |
| [meta-rfc.md](meta-rfc.md) | RFC 流程与评审机制 |
| [meta-skill-standards.md](meta-skill-standards.md) | Skill 工程化标准与反思规范 |

### `sys-` 系统基础设施配置

| 文件 | 说明 |
|------|------|
| [sys-directory.md](sys-directory.md) | 目录结构规范：引擎层与子 Wiki 层的布局约定 |
| [sys-dual-env.md](sys-dual-env.md) | 双环境设计（开发/生产） |
| [sys-ports.md](sys-ports.md) | 端口分配表：各 Wiki 已占用端口参考 |

### `data-` 数据模型与存储机制

| 文件 | 说明 |
|------|------|
| [data-purple-numbers.md](data-purple-numbers.md) | Purple Numbers 段落编号系统设计 |
| [data-pn.md](data-pn.md) | PN 段落编号操作规范 |
| [data-page-bucket.md](data-page-bucket.md) | 页面分片策略：拼音分片解决大规模 Wiki 单目录文件过多 |
| [data-k-value.md](data-k-value.md) | K-Value 复合质量评估体系（可选） |
| [data-history-compaction.md](data-history-compaction.md) | History 存储优化：周期快照 + 增量 Patch |
| [data-line-hash.md](data-line-hash.md) | 行 hash History 存储方案（参考） |

### `content-` 内容格式与领域规则

| 文件 | 说明 |
|------|------|
| [content-classical-text.md](content-classical-text.md) | 古籍文本结构规范：段落层级、标题位置、评赞格式 |
| [content-annotation.md](content-annotation.md) | 古籍实体标注系统：符号类型、消歧语法、符号分离原则 |
| [content-domain.md](content-domain.md) | 多领域适配指南：不变层/适配层、成本估算 |
| [content-i18n.md](content-i18n.md) | 国际化指南：插件 i18n 规范 |

### `quality-` 质量标准与写作规范

| 文件 | 说明 |
|------|------|
| [quality-levels.md](quality-levels.md) | 质量等级定义（stub → premium） |
| [quality-prose.md](quality-prose.md) | 散文质量强制规范 |
| [quality-writing.md](quality-writing.md) | 百科写作原则：废话分类与检测 |
| [quality-citation.md](quality-citation.md) | 引文真实性核验：三层流水线与修复策略 |

### `workflow-` 操作流程指南

| 文件 | 说明 |
|------|------|
| [workflow-book-to-wiki.md](workflow-book-to-wiki.md) | 从一本书到 Wiki 的完整建设流程（6 阶段） |
| [workflow-pdf-to-md.md](workflow-pdf-to-md.md) | PDF 转 Markdown 工作链条 |
| [workflow-person-entry.md](workflow-person-entry.md) | 人物词条建设工作流 |
| [workflow-concept-entry.md](workflow-concept-entry.md) | 技术概念词条建设工作流 |
| [workflow-organization-entry.md](workflow-organization-entry.md) | 组织词条建设工作流 |
| [workflow-reference-entry.md](workflow-reference-entry.md) | 参考文献词条建设工作流 |

---

## 文档状态

每篇 spec 在首行注释或 frontmatter 中标注质量等级：

| 等级 | 含义 |
|------|------|
| ★★★ stable | 经过 ≥3 次项目验证，所有步骤可复现 |
| ★★☆ beta | 经过 ≥1 次验证，核心路径通过 |
| ★☆☆ draft | 结构完整但未经实战检验 |

新建 spec 默认为 draft，经过真实使用后逐步升级。

---

## 编写规范

- **语言**：全文使用中文（技术术语和代码标识符保留原文）
- **格式**：GitHub Flavored Markdown
- **命名**：`<前缀>-<描述>.md`，前缀见上表六类
- **交叉引用**：通过相对路径链接到相关 spec
- **参考来源**：末尾列出来源项目/文件
