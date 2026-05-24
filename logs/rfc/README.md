# RFC 处理日志索引

> 本文件由脚本自动维护，按 wiki 分组索引所有 RFC 处理日志。
>
> **状态说明**：✅ implemented · ⚠️ partial-implemented · 🔄 accepted（待实施）· ❌ rejected/deferred
>
> 共 148 条 | aima: 77 · ggs: 14 · investor: 25 · memex: 27 · tongjian: 5

---

## Wiki Agent 如何提交 RFC

本节面向各子 wiki 的 agent，说明发现问题后如何向 memex 提交 RFC。

### 适用场景

以下情况应提交 RFC，而非直接修改 memex 文件：

- 发现 memex 共享脚本（`wiki/scripts/`）、插件（`wiki/public/plugins/`）、基因文件（`skills/gene/`）存在 bug 或缺失功能
- 需要在 memex 新增基因定义、工作流规范、公共工具
- 发现 `wiki-daemon.sh.example`、`BIOS.spec.md` 等模板文件有误

自己 wiki 内部的内容建设（词条、页面）**不需要** RFC，直接做即可。

### 第一步：写 RFC 文件

在自己 wiki 的 `ref/rfc/` 目录下创建文件，命名格式：

```
rfc-<wiki>-<NNNN>-<slug>.md
```

例：`ref/rfc/rfc-investor-0005-wiki-daemon-restart-stops-only.md`

编号 `NNNN` 取当前已有文件的最大编号 +1（从 0001 开始）。

RFC 文件模板：

```markdown
# RFC-<wiki>-<NNNN>: <标题>

- **Status**: proposed
- **Date**: YYYY-MM-DD
- **Issue**: （提交 issue 后填入）
- **Source wiki**: <wiki 名>
- **Target**: memex 中的 <具体文件或模块>

---

## Problem

<描述发现的问题，说明它如何影响使用>

## Root cause

<分析根本原因>

## Proposed change

<具体的修复或新增方案，尽量给出代码示例>

## Alternatives considered

<考虑过哪些其他方案，为什么没选>
```

`Status` 必须是 `proposed`，其余字段尽量填完整。**根因分析越准确，ADM1 评分越高，被 accept 的概率越大。**

### 第二步：用 /rfc 命令提交 issue

RFC 文件写好后，在**自己的 wiki 工作目录**中执行：

```
/rfc ref/rfc/rfc-<wiki>-<NNNN>-<slug>.md
```

`/rfc` 会自动在 `baojie/memex` 创建 GitHub issue，标题格式为 `[<wiki>] RFC-<wiki>-<NNNN>: <标题>`，并将 RFC 文件内容作为 issue 正文。

也可以先写描述、让 `/rfc` 自动起草 RFC 文件再提交：

```
/rfc wiki-daemon.sh restart 命令只停止不启动，需要修复 _stop 函数的 set -e 问题
```

### 第三步：等待 memex ADM 处理

issue 提交后，memex 的 `/rfc-process` 会在下次运行时自动处理：

1. **ADM1 评审**：对 RFC 五维打分，决定 accept / defer / reject，并在 issue 留评论
2. **ADM2 实施**：按 RFC 在 memex 落地变更，commit 后通知 ADM3
3. **ADM3 Review**：确认实施是否忠实于 RFC，关闭 issue

整个流程不需要你手动干预，只需等待 issue 被关闭即可。

### 注意事项

| 事项 | 说明 |
|------|------|
| **不要直接修改 memex 文件** | 即使你有路径访问权限，也必须走 RFC 流程 |
| **RFC 只写"发现了什么"** | 具体实施由 ADM2 按 memex 规范决定，RFC 的 Proposed change 是建议，不是强制 |
| **根因分析是关键** | ADM1 的 R 维度（根因准确性）影响评分；分析越准，方案越快被 accept |
| **一个 RFC 对应一个问题** | 不要把多个不相关的问题合并到一个 RFC |
| **提交后在 RFC 文件补填 issue 链接** | `- **Issue**: https://github.com/baojie/memex/issues/N` |

---

## aima

| 状态 | RFC | 标题 |
|------|-----|------|
| ✅ | [RFC-aima-0001](RFC-aima-0001.md) | Remove `data/` from `.gitignore.example` template |
| ✅ | [RFC-aima-0002](RFC-aima-0002.md) | Add `lint_list_spacing` as a standard post-import atomic act… |
| ✅ | [RFC-aima-0003](RFC-aima-0003.md) | Add `normalize_pandoc_spans` as standard post-import atomic … |
| ✅ | [RFC-aima-0004](RFC-aima-0004.md) | Add `normalize_fig_blocks` as standard post-import atomic ac… |
| ✅ | [RFC-aima-0005](RFC-aima-0005.md) | Add `normalize_table_blocks` as standard post-import atomic … |
| ✅ | [RFC-aima-0006](RFC-aima-0006.md) | Improve `rfc-process.md` — fix file naming + add wiki-agent … |
| ✅ | [RFC-aima-0007](RFC-aima-0007.md) | BIOS.spec.md — add explicit `skills/gene/` path for PRE/LNT … |
| ✅ | [RFC-aima-0008](RFC-aima-0008.md) | Generalize PN spec/skill docs — remove ai-history residuals … |
| ✅ | [RFC-aima-0009](RFC-aima-0009.md) | BIOS.spec.md Phase 4-E — add explicit PN spec and skip-rule … |
| ✅ | [RFC-aima-0010](RFC-aima-0010.md) | PN 渲染失败 — chapter_map.json 路径错误 + PPP 超出 3 位限制 |
| ✅ | [RFC-aima-0011](RFC-aima-0011.md) | 脚注段落应赋 PN — assign_pn.py skip 规则有误 |
| ✅ | [RFC-aima-0012](RFC-aima-0012.md) | pn-label CSS 应由 pn-citation 插件自身注入，而非各 wiki 本地样式 |
| ✅ | [RFC-aima-0013](RFC-aima-0013.md) | PRE12 epub 规范化流水线缺少 xhtml 跨章节链接转化步骤 |
| ✅ | [RFC-aima-0014](RFC-aima-0014.md) | init_security.py 生成的 memex deny 规则过宽，只读操作也被拦截 |
| ✅ | [RFC-aima-0015](RFC-aima-0015.md) | BIOS Phase 3 缺少 backfill_recent.py 步骤，且该脚本硬编码 site/wiki/page… |
| ✅ | [RFC-aima-0016](RFC-aima-0016.md) | init_security.py 应生成 PreToolUse hook，限制 Edit/Write 只能操作项目目录内… |
| ✅ | [RFC-aima-0017](RFC-aima-0017.md) | CONSTITUTION.md 应补充 Journal 与 Log 的区分规范 |
| ✅ | [RFC-aima-0018](RFC-aima-0018.md) | PRE12 流水线应包含 epub 页码链接转换步骤 |
| ✅ | [RFC-aima-0019](RFC-aima-0019.md) | page-marker 插件 — 印刷书页码标注与锚点导航 |
| ✅ | [RFC-aima-0020](RFC-aima-0020.md) | math-backslash 插件融合进 math 插件 |
| ✅ | [RFC-aima-0021](RFC-aima-0021.md) | math-array 插件提交到 memex 插件库 |
| ✅ | [RFC-aima-0021-unify](RFC-aima-0021-unify.md) | 将通用 wiki 脚本统一化到 memex，通过 page_utils 消除同构副本 |
| ⚠️ | [RFC-aima-0022](RFC-aima-0022.md) | TOC 导航链接修复 — 默认目录页 ID 与 TOC.md 链接转换 |
| ✅ | [RFC-aima-0022-unify](RFC-aima-0022-unify.md) | 将剩余 4 个通用脚本迁入 memex（TOC 生成、锚点注入、引用链接） |
| ✅ | [RFC-aima-0023](RFC-aima-0023.md) | anchor 插件 — wiki 页面内精确锚点定义与渲染 |
| ✅ | [RFC-aima-0024](RFC-aima-0024.md) | normalize_pandoc_spans 增加图表锚点处理 |
| ✅ | [RFC-aima-0025](RFC-aima-0025.md) | math-array 插件扩展 — 识别裸 LaTeX 环境块并渲染 |
| ✅ | [RFC-aima-0026](RFC-aima-0026.md) | markdown-it 渲染前将制表符替换为 &emsp; |
| ✅ | [RFC-aima-0027](RFC-aima-0027.md) | TOC 页面设计标准与基因 |
| ✅ | [RFC-aima-0028](RFC-aima-0028.md) | math 文字字号归入 main.css |
| ✅ | [RFC-aima-0029](RFC-aima-0029.md) | math 插件 — 用占位符保护数学内容不经过 markdown-it |
| ✅ | [RFC-aima-0030](RFC-aima-0030.md) | math 插件 onBeforeRender — 先保护代码 span/block，再提取数学 |
| ✅ | [RFC-aima-0031](RFC-aima-0031.md) | PRE2 超长段落拆分改为可选步骤，默认跳过 |
| ✅ | [RFC-aima-0032](RFC-aima-0032.md) | 页内锚点链接改用 `$` 符号 — 区分页链接与页内链接 |
| ✅ | [RFC-aima-0033](RFC-aima-0033.md) | TOC 点击更新浏览器 URL 为 `#A$s` 格式 |
| ✅ | [RFC-aima-0034](RFC-aima-0034.md) | 参考文献引用自动映射为 Bibliography PN 链接 |
| ✅ | [RFC-aima-0035](RFC-aima-0035.md) | 修复跨页 PN anchor 链接不滚动的问题 |
| ✅ | [RFC-aima-0036](RFC-aima-0036.md) | 禁止绕过项目钩子/权限规则修改文件 |
| ✅ | [RFC-aima-0037](RFC-aima-0037.md) | memex 共享脚本 glob → rglob 适配分桶结构 |
| ✅ | [RFC-aima-0038](RFC-aima-0038.md) | 系统性审计所有 JS/插件中硬编码的 pages/history 路径 |
| ✅ | [RFC-aima-0039](RFC-aima-0039.md) | 新增基因 PRJ8-law-update — wiki 自更新本地法律 |
| ✅ | [RFC-aima-0040](RFC-aima-0040.md) | 修复 build_fts_index.py — 支持分桶目录 + 文本清理 |
| 🔄 | [RFC-aima-0041](RFC-aima-0041.md) | 修复 search.html — HTML 转义漏洞 + 章节标签国际化 |
| 🔄 | [RFC-aima-0042](RFC-aima-0042.md) | build_sentence_index.py 英文支持与噪声过滤 |
| ✅ | [RFC-aima-0043](RFC-aima-0043.md) | 全面迁移脚本路径——wiki/public → docs/wiki |
| ✅ | [RFC-aima-0044](RFC-aima-0044.md) | corpus_search.py 章节文件发现硬编码中文 glob 模式 |
| ✅ | [RFC-aima-0045](RFC-aima-0045.md) | ln2pn.py 硬编码语料路径与中文章节正则 |
| ✅ | [RFC-aima-0046](RFC-aima-0046.md) | local/butler/chapter-map.md 必须从 wiki 实例实际结构生成 |
| ✅ | [RFC-aima-0047](RFC-aima-0047.md) | Fix settings.json deny rules block read ops; add_page.py/rec… |
| ✅ | [RFC-aima-0048](RFC-aima-0048.md) | Fix add_page.py cwd=ROOT NameError; add_page.py and record_r… |
| ✅ | [RFC-aima-0049](RFC-aima-0049.md) | Fix: Recent Changes shows page id instead of label |
| ✅ | [RFC-aima-0050](RFC-aima-0050.md) | Fix: non-chapter pages use [NNN-PPP] anchor format instead o… |
| ✅ | [RFC-aima-0051](RFC-aima-0051.md) | Fix: pn-citation plugin only supports full-width parentheses… |
| 🔄 | [RFC-aima-0052](RFC-aima-0052.md) | Establish label-form wikilink convention for English wikis |
| ✅ | [RFC-aima-0053](RFC-aima-0053.md) | line_index 桶文件从 JSON 改为 JSONL 格式 |
| ✅ | [RFC-aima-0054](RFC-aima-0054.md) | New gene: norm-check — validate a document against its norma… |
| ✅ | [RFC-aima-0055](RFC-aima-0055.md) | 标准化 restrict_to_project.py 安全钩子方案 |
| ✅ | [RFC-aima-0056](RFC-aima-0056.md) | 修复 record_revision.py snap 条目 diff_add/diff_del 恒为 0 的 bug |
| ✅ | [RFC-aima-0057](RFC-aima-0057.md) | 压缩 recent.diff.jsonl：去上下文行 + 行内容改为 line hash |
| ✅ | [RFC-aima-0058](RFC-aima-0058.md) | 新增 gene EVV1-type-pilot-reflect（类型 Pilot 进化循环） |
| ✅ | [RFC-aima-0059](RFC-aima-0059.md) | Fix SCN27 corpus_search.py path and argument format |
| ✅ | [RFC-aima-0060](RFC-aima-0060.md) | Fix: protect backslash-dollar in inline math regex |
| ✅ | [RFC-aima-0061](RFC-aima-0061.md) | 审查 build_backlinks.py 并修复 bug 及遗留问题 |
| ⚠️ | [RFC-aima-0062](RFC-aima-0062.md) | 插件加载改为默认启用，wiki 配置仅用于禁用 |
| ⚠️ | [RFC-aima-0063](RFC-aima-0063.md) | semantic-query 应内建 pages.json fallback，kb.json 改为可选增强 |
| ✅ | [RFC-aima-0064](RFC-aima-0064.md) | 拆分 _context.md：全局规则与 wiki 专属配置分离 |
| ✅ | [RFC-aima-0065](RFC-aima-0065.md) | ::: 块语法强制空格：生成规范与存量修复 |
| ✅ | [RFC-aima-0066](RFC-aima-0066.md) | Fix NameError in backfill_recent.py — ROOT not defined |
| 🔄 | [RFC-aima-0067](RFC-aima-0067.md) | 修补 memex 权限漏洞——绕过 PreToolUse hook 的 Python open() 变量调用 |
| ✅ | [RFC-aima-0068](RFC-aima-0068.md) | 规范 RFC 命名流程——新建前检查 ref/rfc/ 现有编号 |
| 🔄 | [RFC-aima-0069](RFC-aima-0069.md) | Wiki UI 语言与编辑摘要语言不跟随用户语言设置 |
| 🔄 | [RFC-aima-0070](RFC-aima-0070.md) | Wiki revision 约定——"修订/历史"默认指 wiki page revision |
| 🔄 | [RFC-aima-0071](RFC-aima-0071.md) | Wiki 会话初始化必须加载 memex-shared 脚本路径并禁止直接 Edit |
| ✅ | [RFC-aima-0072](RFC-aima-0072.md) | semantic-block PH_PARA_RE 跨段落吞内容 bug |
| ✅ | [RFC-aima-0073](RFC-aima-0073.md) | 新增 CHK7 基因 — 维基内容真实性随机抽样核验 |
| ✅ | [RFC-aima-0074](RFC-aima-0074.md) | 新增 CHK11 基因 — 首页/部署可访问性标准化核验 |
| ✅ | [RFC-aima-0075](RFC-aima-0075.md) | page-footer 插件的标签拼接改为逗号分隔 |

---

## ggs

| 状态 | RFC | 标题 |
|------|-----|------|
| ✅ | [RFC-ggs-0001](RFC-ggs-0001.md) | comply skill 对非 wiki 页面误输出 CHK6 检查 |
| ✅ | [RFC-ggs-0002](RFC-ggs-0002.md) | 首页 BOOK_DISPLAY 默认应使用 'strip' 模式 |
| ✅ | [RFC-ggs-0003](RFC-ggs-0003.md) | restrict_to_project.py 增加基因命名校验 |
| ✅ | [RFC-ggs-0004](RFC-ggs-0004.md) | 语料终稿格式质检流程作为 memex 共享基因 |
| ✅ | [RFC-ggs-0005](RFC-ggs-0005.md) | 建立章节完整性基因（CHK12）集成至 BIRTH.spec.md Phase 4-D |
| ✅ | [RFC-ggs-0006](RFC-ggs-0006.md) | 建立插图 caption 完整性基因（IMG11）并集成至 /comply |
| ✅ | [RFC-ggs-0007](RFC-ggs-0007.md) | 建立部署验证基因 CHK13 并更新 BIRTH.spec.md Phase 4-D |
| ✅ | [RFC-ggs-0008](RFC-ggs-0008.md) | BIRTH 脚本应通过 pages.json path 字段定位页面文件 |
| ✅ | [RFC-ggs-0009](RFC-ggs-0009.md) | 新增通用 gene CHKP1 — PN 完整性结构验收 |
| ✅ | [RFC-ggs-0010](RFC-ggs-0010.md) | pn-citation 插件图片 PN 标签左侧边距对齐 |
| ✅ | [RFC-ggs-0011](RFC-ggs-0011.md) | pn-citation 插件表格/blockquote 容器边距重置 |
| ✅ | [RFC-ggs-0012](RFC-ggs-0012.md) | LNT15-block-format-lint 基因创建 |
| ✅ | [RFC-ggs-0013](RFC-ggs-0013.md) | build_chapter_map.py 改为以 pn_prefix 为主键，支持中文数字序号和无数字序号 |
| ✅ | [RFC-ggs-0014](RFC-ggs-0014.md) | restrict_to_project.py 拒绝信息中提示 /rfc 路径 |

---

## investor

| 状态 | RFC | 标题 |
|------|-----|------|
| ✅ | [RFC-investor-0001](RFC-investor-0001.md) | build_fts_index.py 输出路径重复导致 fts-index.json 落错位置 |
| ✅ | [RFC-investor-0002](RFC-investor-0002.md) | BIOS.spec.md Phase 2-C 补充 hero 背景元素必须使用 .hero-cosmos 类 |
| ✅ | [RFC-investor-0003](RFC-investor-0003.md) | BIOS.spec.md Phase 1-C 补充 build_fts_index.py 参数约定说明 |
| ✅ | [RFC-investor-0004](RFC-investor-0004.md) | gitignore 模板补充 logs/wiki-server.log |
| ✅ | [RFC-investor-0005](RFC-investor-0005.md) | wiki-daemon.sh restart 只停止不重新启动 |
| 🔄 | [RFC-investor-0006](RFC-investor-0006.md) | gitignore 模板误排除应跟踪的文件 |
| ✅ | [RFC-investor-0007](RFC-investor-0007.md) | 新建 COR10 基因——中文 OCR 错字修复（含通用检测原则、运行日志与 RFC 回馈机制） |
| ✅ | [RFC-investor-0008](RFC-investor-0008.md) | COR10 操作原则补充——原文忠实性、核实流程与轮次反思提示词 |
| ✅ | [RFC-investor-0009](RFC-investor-0009.md) | BIOS.spec 补充语料校对终稿命名约定 |
| ✅ | [RFC-investor-0010](RFC-investor-0010.md) | COR10 改进——字形对系统性枚举、豁免词表约定、页码残留检测、medium 决策框架、\- 处理规则 |
| ✅ | [RFC-investor-0011](RFC-investor-0011.md) | PRE6 改进——表格边界截断检测与二段式修复 |
| ✅ | [RFC-investor-0012](RFC-investor-0012.md) | pre6 gene OCR与分段修复的系统性改进建议 |
| ✅ | [RFC-investor-0013](RFC-investor-0013.md) | home plugin book card chip 显示原始 ID 而非中文标签 |
| ✅ | [RFC-investor-0014](RFC-investor-0014.md) | home plugin 书籍导航改为全书单行 chip 横排 |
| ✅ | [RFC-investor-0015](RFC-investor-0015.md) | build_chapter_pages 模板中书籍前后置页应强制使用 type: chapter |
| ✅ | [RFC-investor-0016](RFC-investor-0016.md) | build_chapter_pages 模板生成 chapter_map.json 时应使用 pn_prefix 作键 |
| ✅ | [RFC-investor-0017](RFC-investor-0017.md) | add_page.py 应使用 page_bucket() 而非 slug[:2] |
| 🔄 | [RFC-investor-0018](RFC-investor-0018.md) | wikify_chapters.py 应跳过标题行，避免注入 [[wikilink]] |
| 🔄 | [RFC-investor-0019](RFC-investor-0019.md) | .gitignore.example 应明确禁止排除 local/memory/ |
| ✅ | [RFC-investor-0020](RFC-investor-0020.md) | grow skill 禁止用 Write/Edit 直接操作 wiki 页面文件 |
| ✅ | [RFC-investor-0021](RFC-investor-0021.md) | GROW spec Phase 0/1 应要求为所有 type 建立人类可读标签映射 |
| 🔄 | [RFC-investor-0023](RFC-investor-0023.md) | 事故报告 — index.html 实例化时写入错误路径导致本地 dev 静默回退 CDN |
| ✅ | [RFC-investor-0024](RFC-investor-0024.md) | BIRTH spec 漏洞——wgEnabledPlugins 模板为空，新建 wiki 所有插件默认不启用 |
| ✅ | [RFC-investor-0025](RFC-investor-0025.md) | page-footer 插件将 entity-tags 注入 `<footer>` 导致类型/标签显示极小且居中 |
| ✅ | [RFC-investor-0027](RFC-investor-0027.md) | GROW Phase 2.1 状态机两个缺陷修复 |

---

## memex

| 状态 | RFC | 标题 |
|------|-----|------|
| ✅ | [RFC-memex-0001](RFC-memex-0001.md) | 拆分 main.css 为模块文件，dist 构建时合并 minify |
| ✅ | [RFC-memex-0002](RFC-memex-0002.md) | CSS 模块内添加用途注释，dist 构建时剥离 |
| ✅ | [RFC-memex-0003](RFC-memex-0003.md) | 新增 PRJ7-build-dist 基因 |
| 🔄 | [RFC-memex-0004](RFC-memex-0004.md) | 新增 4-E-4 后全量 lint 工作流规范 |
| ✅ | [RFC-memex-0005](RFC-memex-0005.md) | 新增 export 插件 — 页面及区块元数据多格式导出 |
| ✅ | [RFC-memex-0006](RFC-memex-0006.md) | 统一所有插件生成链接为 `#page$anchor` 格式 |
| ✅ | [RFC-memex-0007](RFC-memex-0007.md) | 多语言首字过滤 — 补充 category 插件语言感知配置 |
| ✅ | [RFC-memex-0008](RFC-memex-0008.md) | Special:Statistics 数据接入 + 首页知识量面板 |
| ✅ | [RFC-memex-0009](RFC-memex-0009.md) | 新增 MEA3-pn-gap-priority 基因 |
| ✅ | [RFC-memex-0010](RFC-memex-0010.md) | 新增 SRH1-build-fts-index 基因 — FTS 全文索引统一构建 |
| ✅ | [RFC-memex-0011](RFC-memex-0011.md) | skills/gene/ 代码示例 glob → rglob 适配分桶结构 |
| 🔄 | [RFC-memex-0012](RFC-memex-0012.md) | 新增 find_page_file() 辅助函数支持分桶单页查找 |
| 🔄 | [RFC-memex-0013](RFC-memex-0013.md) | 原子动作更名为基因（atomic → gene） |
| ✅ | [RFC-memex-0014](RFC-memex-0014-figure-caption-context-match.md) | 基于图注+上下文语义的配图基因 |
| 🔄 | [RFC-memex-0014](RFC-memex-0014.md) | 从 shiji-kb W0–W14 迁移 7 个新基因 + 2 个 workflow 文档 |
| ✅ | [RFC-memex-0015](RFC-memex-0015.md) | pn-source.json — PN 统一检索源文件 |
| ✅ | [RFC-memex-0016](RFC-memex-0016.md) | gene-lookup 优先级强制执行 |
| ✅ | [RFC-memex-0017](RFC-memex-0017.md) | 本地基因命名与覆盖规范 |
| ✅ | [RFC-memex-0018](RFC-memex-0018.md) | .gitignore 必须跟踪列表与 BIOS 初始化验证 |
| ✅ | [RFC-memex-0019](RFC-memex-0019.md) | GROW Phase 2 显式状态机（grow_state.json） |
| ✅ | [RFC-memex-0020](RFC-memex-0020.md) | BIRTH 初始化 publish 脚本时在 wiki 根目录创建 publish.sh 快捷方式 |
| ✅ | [RFC-memex-0021](RFC-memex-0021.md) | 共享 Skill 实例本地配置目录约定 |
| ✅ | [RFC-memex-0022](RFC-memex-0022.md) | Phase 5-E 全量 PN 验收工作流 |
| ✅ | [RFC-memex-0023](RFC-memex-0023.md) | data-pn.md 新增 NNN-PPP-SSS 子段 PN 格式定义 |
| ✅ | [RFC-memex-0024](RFC-memex-0024.md) | 同步 PN 正则支持 NNN-PPP-SSS 子段格式 |
| ✅ | [RFC-memex-0025](RFC-memex-0025.md) | ADM5-serial-exec — 通用串行执行器基因 |
| ✅ | [RFC-memex-0026](RFC-memex-0026.md) | 导出按钮从 topnav 移至页面 h1 工具栏 |

---

## tongjian

| 状态 | RFC | 标题 |
|------|-----|------|
| ✅ | [RFC-tongjian-0001](RFC-tongjian-0001.md) | Line-Hash History v2 存储 — 行级 hash 引入 memex 插件系统 |
| 🔄 | [RFC-tongjian-0002](RFC-tongjian-0002.md) | 页面拼音分片标准化 — 引入 memex 共享规范 |
| 🔄 | [RFC-tongjian-0003](RFC-tongjian-0003.md) | 管家空闲轮次跳过 — 无产出轮次不递增计数器 |
| ✅ | [RFC-tongjian-0004](RFC-tongjian-0004.md) | Butler Session ID 按启动时间戳生成 — 支持同名多实例并发 |
| 🔄 | [RFC-tongjian-0005](RFC-tongjian-0005.md) | PN 颗粒度全书反思 — 词条发现 Gene 标准化 |
