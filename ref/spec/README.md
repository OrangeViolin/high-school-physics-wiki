# ref/spec/ — 技术规范目录

本目录存放 Memex 生态的共享技术规范文档，涵盖框架设计、工作流、质量标准、命名规范等方面。

---

## 目录索引

### 框架与设计

| 文件 | 说明 |
|------|------|
| [framework.md](framework.md) | Memex Wiki 框架总览：组件说明、Butler 系统、初始化步骤 |
| [directory-structure.md](directory-structure.md) | 目录结构规范：引擎层与子 Wiki 层的布局约定 |
| [purple-numbers.md](purple-numbers.md) | Purple Numbers 段落编号系统设计 |
| [dual-env-design.md](dual-env-design.md) | 双环境设计（开发/生产） |

### 工作流

| 文件 | 说明 |
|------|------|
| [workflow-book-to-wiki.md](workflow-book-to-wiki.md) | 从一本书到 Wiki 的完整建设流程（6 阶段） |
| [domain-adaptation.md](domain-adaptation.md) | 多领域适配指南：不变层/适配层、成本估算 |
| [workflow-person-entry.md](workflow-person-entry.md) | 人物词条建设工作流 |
| [workflow-concept-entry.md](workflow-concept-entry.md) | 技术概念词条建设工作流 |
| [workflow-organization-entry.md](workflow-organization-entry.md) | 组织词条建设工作流 |
| [workflow-reference-entry.md](workflow-reference-entry.md) | 参考文献词条建设工作流 |
| [pdf-to-md.md](pdf-to-md.md) | PDF 转 Markdown 工作链条 |

### 质量标准

| 文件 | 说明 |
|------|------|
| [prose-quality.md](prose-quality.md) | 散文质量强制规范 |
| [quality-levels.md](quality-levels.md) | 质量等级定义 |
| [k-value.md](k-value.md) | K-Value 复合质量评估体系（可选） |
| [writing-principles.md](writing-principles.md) | 百科写作原则：废话分类与检测 |
| [citation-integrity.md](citation-integrity.md) | 引文真实性核验：三层流水线与修复策略 |

### 操作规范

| 文件 | 说明 |
|------|------|
| [pn-operation.md](pn-operation.md) | PN 段落编号操作规范 |
| [skill-standards.md](skill-standards.md) | Skill 工程化标准与反思规范 |
| [rfc-process.md](rfc-process.md) | RFC 流程与评审机制 |

### 其他

| 文件 | 说明 |
|------|------|
| [i18n.md](i18n.md) | 国际化指南 |
| [common-ports.md](common-ports.md) | 端口分配表 |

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
- **交叉引用**：通过相对路径链接到相关 spec
- **参考来源**：末尾列出来源项目/文件
