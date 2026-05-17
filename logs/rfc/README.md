# RFC 处理日志索引

> 本文件按功能分组索引所有 RFC 日志，定期随新 RFC 落地更新。
>
> **状态说明**：✅ implemented · ⚠️ partial-implemented · 🔄 accepted（待实施）
>
> 最近更新：2026-05-17 · 共 52 条 RFC（aima: 38 · memex: 12 · tongjian: 2）

---

## 一、预处理流水线（epub/PDF → Markdown）

书稿导入阶段的规范化处理步骤，配合 PRE12/PRE13/PRE14 基因。

| RFC | 标题摘要 | 状态 |
|-----|---------|------|
| [RFC-aima-0002](RFC-aima-0002.md) | 新增 LNT6 lint_list_spacing 为标准后导入动作 | ✅ |
| [RFC-aima-0003](RFC-aima-0003.md) | 新增 PRE12 normalize_pandoc_spans 为标准后导入动作 | ✅ |
| [RFC-aima-0004](RFC-aima-0004.md) | 新增 PRE13 normalize_fig_blocks 为标准后导入动作 | ✅ |
| [RFC-aima-0005](RFC-aima-0005.md) | 新增 PRE14 normalize_table_blocks 为标准后导入动作 | ✅ |
| [RFC-aima-0013](RFC-aima-0013.md) | PRE12 补充 xhtml 跨章节链接转化步骤 | ✅ |
| [RFC-aima-0018](RFC-aima-0018.md) | PRE12 补充 epub 页码链接转换步骤 | ✅ |
| [RFC-aima-0024](RFC-aima-0024.md) | normalize_pandoc_spans 增加图表锚点处理 | ✅ |
| [RFC-aima-0031](RFC-aima-0031.md) | PRE2 超长段落拆分改为可选步骤，默认跳过 | ✅ |

---

## 二、PN 系统（段落编号 / 引注）

段落编号（Purple Numbers）的分配、格式、渲染与引用链正确性。

| RFC | 标题摘要 | 状态 |
|-----|---------|------|
| [RFC-aima-0010](RFC-aima-0010.md) | chapter_map.json 路径错误 + PPP 超出 3 位限制 | ✅ |
| [RFC-aima-0011](RFC-aima-0011.md) | 脚注段落应赋 PN，assign_pn.py skip 规则有误 | ✅ |
| [RFC-aima-0034](RFC-aima-0034.md) | 参考文献引用自动映射为 Bibliography PN 链接 | ✅ |
| [RFC-aima-0035](RFC-aima-0035.md) | 跨页 PN anchor 链接不滚动（pendingPageAnchor 遗漏加 pn- 前缀） | ✅ |

---

## 三、渲染插件（math / anchor / page-marker 等）

插件功能新增、融合与渲染逻辑修正，覆盖 math、anchor、page-marker、export、category 插件。

| RFC | 标题摘要 | 状态 |
|-----|---------|------|
| [RFC-aima-0012](RFC-aima-0012.md) | pn-label CSS 由 pn-citation 插件自身注入，不走各 wiki 本地样式 | ✅ |
| [RFC-aima-0019](RFC-aima-0019.md) | 新增 page-marker 插件 — 印刷书页码标注与锚点导航 | ✅ |
| [RFC-aima-0020](RFC-aima-0020.md) | math-backslash 插件功能融合进 math 插件 | ✅ |
| [RFC-aima-0021](RFC-aima-0021.md) | math-array 插件提交到 memex 插件库 | ✅ |
| [RFC-aima-0023](RFC-aima-0023.md) | 新增 anchor 插件 — wiki 页面内精确锚点定义与渲染 | ✅ |
| [RFC-aima-0025](RFC-aima-0025.md) | math-array 插件扩展 — 识别裸 LaTeX 环境块并渲染 | ✅ |
| [RFC-aima-0026](RFC-aima-0026.md) | markdown-it 渲染前将制表符替换为 &emsp; | ✅ |
| [RFC-aima-0028](RFC-aima-0028.md) | math 文字字号归入 main.css | ✅ |
| [RFC-aima-0029](RFC-aima-0029.md) | math 插件用占位符保护数学内容，防止经过 markdown-it | ✅ |
| [RFC-aima-0030](RFC-aima-0030.md) | math 插件 onBeforeRender — 先保护代码 span/block 再提取数学 | ✅ |
| [RFC-memex-0005](RFC-memex-0005.md) | 新增 export 插件 — 页面及区块元数据多格式导出 | ✅ |
| [RFC-memex-0006](RFC-memex-0006.md) | 统一所有插件生成链接为 `#page$anchor` 格式 | ✅ |
| [RFC-memex-0007](RFC-memex-0007.md) | 多语言首字过滤 — 补充 category 插件语言感知配置 | ✅ |

---

## 四、导航与 TOC

页面内导航、目录（TOC）结构、URL 锚点格式与点击行为。

| RFC | 标题摘要 | 状态 |
|-----|---------|------|
| [RFC-aima-0022](RFC-aima-0022.md) | TOC 导航链接修复 — 默认目录页 ID 与 TOC.md 链接转换 | ⚠️ |
| [RFC-aima-0027](RFC-aima-0027.md) | TOC 页面设计标准与基因 | ✅ |
| [RFC-aima-0032](RFC-aima-0032.md) | 页内锚点链接改用 `$` 符号 — 区分页链接与页内链接 | ✅ |
| [RFC-aima-0033](RFC-aima-0033.md) | TOC 点击更新浏览器 URL 为 `#A$s` 格式 | ✅ |

---

## 五、分桶与路径适配

pages/ 子目录分桶结构引入后，脚本、插件、规范文档的路径逻辑修正与统一。

| RFC | 标题摘要 | 状态 |
|-----|---------|------|
| [RFC-aima-0037](RFC-aima-0037.md) | 共享脚本 glob → rglob，适配分桶目录结构 | ✅ |
| [RFC-aima-0038](RFC-aima-0038.md) | 系统性审计所有 JS/插件中硬编码的 pages/history 路径 | ✅ |
| [RFC-memex-0011](RFC-memex-0011.md) | skills/gene/ 代码示例 glob → rglob 适配分桶 | ✅ |
| [RFC-memex-0012](RFC-memex-0012.md) | 新增 find_page_file() 辅助函数，支持分桶单页查找 | ✅ |
| [RFC-tongjian-0002](RFC-tongjian-0002.md) | 页面拼音分片标准化 — 引入 memex 共享规范 | 🔄 |

---

## 六、BIOS 规范（系统启动配置）

`BIOS.spec.md` 中各阶段步骤的补充和规范入口对齐。

| RFC | 标题摘要 | 状态 |
|-----|---------|------|
| [RFC-aima-0007](RFC-aima-0007.md) | BIOS.spec.md — 补充 skills/gene/ 路径及 PRE/LNT 引用 | ✅ |
| [RFC-aima-0008](RFC-aima-0008.md) | PN spec/skill 文档通用化，去除 ai-history 残留 | ✅ |
| [RFC-aima-0009](RFC-aima-0009.md) | BIOS Phase 4-E — 显式添加 PN 规范和 skip 规则入口 | ✅ |
| [RFC-aima-0015](RFC-aima-0015.md) | BIOS Phase 3 补充 backfill_recent.py 步骤，修复硬编码路径 | ✅ |

---

## 七、安全与权限

项目初始化安全配置、deny 规则精度、hook 机制。

| RFC | 标题摘要 | 状态 |
|-----|---------|------|
| [RFC-aima-0014](RFC-aima-0014.md) | init_security.py deny 规则过宽，只读操作也被拦截 | ✅ |
| [RFC-aima-0016](RFC-aima-0016.md) | init_security.py 应生成 PreToolUse hook，限制 Edit/Write 目录 | ✅ |
| [RFC-aima-0036](RFC-aima-0036.md) | 禁止绕过项目钩子/权限规则修改文件 | ✅ |

---

## 八、基因库扩充

向 memex 主技能库新增基因定义文件。

| RFC | 标题摘要 | 状态 |
|-----|---------|------|
| [RFC-memex-0003](RFC-memex-0003.md) | 新增 PRJ7-build-dist 基因（memex 引擎打包发布） | ✅ |
| [RFC-memex-0009](RFC-memex-0009.md) | 新增 MEA3-pn-gap-priority 基因（PN 缺口优先级分析） | ✅ |
| [RFC-memex-0010](RFC-memex-0010.md) | 新增 SRH1-build-fts-index 基因（FTS 全文索引构建） | ✅ |
| [RFC-memex-0014](RFC-memex-0014.md) | 从 shiji-kb W0–W14 迁移 7 基因 + 2 workflow：QUO21/QUO22/COR9/RCH9/QLT12/LNT13/SCN26 | ✅ |

---

## 九、构建与发布

CSS 模块化拆分与 dist 打包产物的构建规范。

| RFC | 标题摘要 | 状态 |
|-----|---------|------|
| [RFC-memex-0001](RFC-memex-0001.md) | 拆分 main.css 为模块文件，dist 构建时合并 minify | ✅ |
| [RFC-memex-0002](RFC-memex-0002.md) | CSS 模块内添加用途注释，dist 构建时剥离 | ✅ |

---

## 十、统计与首页 Dashboard

知识量统计数据接入与首页可视化面板。

| RFC | 标题摘要 | 状态 |
|-----|---------|------|
| [RFC-memex-0008](RFC-memex-0008.md) | Special:Statistics 数据接入 + 首页知识量 K 值面板 | ✅ |

---

## 十一、历史记录系统

页面修订历史的存储格式演进与跨 wiki 规范化。

| RFC | 标题摘要 | 状态 |
|-----|---------|------|
| [RFC-tongjian-0001](RFC-tongjian-0001.md) | Line-Hash History v2 — 行级 hash 引入 memex 插件系统 | ✅ |

---

## 十二、工作流与文档规范

RFC 流程本身、CONSTITUTION、工作流规范文档的完善。

| RFC | 标题摘要 | 状态 |
|-----|---------|------|
| [RFC-aima-0001](RFC-aima-0001.md) | 从 .gitignore.example 模板中移除 data/ 目录 | ✅ |
| [RFC-aima-0006](RFC-aima-0006.md) | rfc-process.md 改进 — 修复文件命名 + 补充 wiki-agent 步骤 | ✅ |
| [RFC-aima-0017](RFC-aima-0017.md) | CONSTITUTION.md 补充 Journal 与 Log 的区分规范 | ✅ |
| [RFC-memex-0004](RFC-memex-0004.md) | 新增 4-E-4 后全量 lint 工作流规范（workflow-post-pn-lint.md） | 🔄 |

---

## 维护说明

- 每次 ADM3 关闭 issue 后，在对应分组追加一行
- 状态变更（🔄 → ✅ 或 ⚠️）直接修改该行状态列
- 新功能方向在适当分组中追加；若无合适分组，在文末新建一节
- 顶部计数在每次维护时同步更新（格式：`aima: N · memex: N · tongjian: N`）
