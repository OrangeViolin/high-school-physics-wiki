# RFC 处理日志索引

> **状态说明**：✅ implemented · ⚠️ partial-implemented · 🔄 accepted（待实施）· ❌ rejected/deferred
>
> 共 262 条，按功能模块分组。
> aima: 82 · ggs: 36 · investor: 35 · memex: 46 · tongjian: 5 · liangjing: 24 · buffett: 9 · lingao: 7 · hitchhiker: 5 · munger: 5 · shanhaijing: 4 · shengjing: 2 · sanguo: 1 · security-analysis-wiki: 1

---

## 一、预处理流水线（epub/PDF → Markdown）

书稿导入阶段的规范化处理步骤，配合 PRE12/PRE13/PRE14 等原子动作。

| RFC | 标题 | 状态 |
|------|------|------|
| [RFC-aima-0002](RFC-aima-0002.md) | Add `lint_list_spacing` as a standard post-import atomic act… | ✅ |
| [RFC-aima-0003](RFC-aima-0003.md) | Add `normalize_pandoc_spans` as standard post-import atomic … | ✅ |
| [RFC-aima-0004](RFC-aima-0004.md) | Add `normalize_fig_blocks` as standard post-import atomic ac… | ✅ |
| [RFC-aima-0005](RFC-aima-0005.md) | Add `normalize_table_blocks` as standard post-import atomic … | ✅ |
| [RFC-aima-0013](RFC-aima-0013.md) | PRE12 epub 规范化流水线缺少 xhtml 跨章节链接转化步骤 | ✅ |
| [RFC-aima-0018](RFC-aima-0018.md) | PRE12 流水线应包含 epub 页码链接转换步骤 | ✅ |
| [RFC-aima-0024](RFC-aima-0024.md) | normalize_pandoc_spans 增加图表锚点处理 | ✅ |
| [RFC-aima-0031](RFC-aima-0031.md) | PRE2 超长段落拆分改为可选步骤，默认跳过 | ✅ |
| [RFC-investor-0011](RFC-investor-0011.md) | PRE6 改进——表格边界截断检测与二段式修复 | ✅ |
| [RFC-investor-0012](RFC-investor-0012.md) | pre6 gene OCR与分段修复的系统性改进建议 | ✅ |
| [RFC-buffett-0002](RFC-buffett-0002.md) | BIRTH.spec.md Phase 3 增加多文件语料场景的替代设计 | ✅ |
| [RFC-shanhaijing-0002](RFC-shanhaijing-0002.md) | Phase 4 章节导入应在 PN 段落间插入空行 | ✅ |
| [RFC-shanhaijing-0003](RFC-shanhaijing-0003.md) | Phase 4 章节导入未执行 page_bucket 分桶 | ⚠️ |
| [RFC-shanhaijing-0004](RFC-shanhaijing-0004.md) | Boot 流程缺少 history 回填步骤 | ✅ |
| [RFC-buffett-0004](RFC-buffett-0004.md) | 导入 chapter 页面时调整标题层级结构 | ✅ |

---

## 二、PN 系统（段落编号 / 引注）

段落编号（Purple Numbers）的分配、格式、渲染与引用链正确性。

| RFC | 标题 | 状态 |
|------|------|------|
| [RFC-aima-0008](RFC-aima-0008.md) | Generalize PN spec/skill docs — remove ai-history residuals … | ✅ |
| [RFC-aima-0009](RFC-aima-0009.md) | BIOS.spec.md Phase 4-E — add explicit PN spec and skip-rule … | ✅ |
| [RFC-aima-0010](RFC-aima-0010.md) | PN 渲染失败 — chapter_map.json 路径错误 + PPP 超出 3 位限制 | ✅ |
| [RFC-aima-0011](RFC-aima-0011.md) | 脚注段落应赋 PN — assign_pn.py skip 规则有误 | ✅ |
| [RFC-aima-0034](RFC-aima-0034.md) | 参考文献引用自动映射为 Bibliography PN 链接 | ✅ |
| [RFC-aima-0035](RFC-aima-0035.md) | 修复跨页 PN anchor 链接不滚动的问题 | ✅ |
| [RFC-aima-0050](RFC-aima-0050.md) | Fix: non-chapter pages use [NNN-PPP] anchor format instead o… | ✅ |
| [RFC-aima-0051](RFC-aima-0051.md) | Fix: pn-citation plugin only supports full-width parentheses… | ✅ |
| [RFC-ggs-0009](RFC-ggs-0009.md) | 新增通用 gene CHKP1 — PN 完整性结构验收 | ✅ |
| [RFC-ggs-0013](RFC-ggs-0013.md) | build_chapter_map.py 改为以 pn_prefix 为主键，支持中文数字序号和无数字序号 | ✅ |
| [RFC-investor-0016](RFC-investor-0016.md) | build_chapter_pages 模板生成 chapter_map.json 时应使用 pn_prefix 作键 | ✅ |
| [RFC-memex-0009](RFC-memex-0009.md) | 新增 MEA3-pn-gap-priority 基因 | ✅ |
| [RFC-memex-0015](RFC-memex-0015.md) | pn-source.json — PN 统一检索源文件 | ✅ |
| [RFC-memex-0022](RFC-memex-0022.md) | Phase 5-E 全量 PN 验收工作流 | ✅ |
| [RFC-memex-0023](RFC-memex-0023.md) | data-pn.md 新增 NNN-PPP-SSS 子段 PN 格式定义 | ✅ |
| [RFC-memex-0024](RFC-memex-0024.md) | 同步 PN 正则支持 NNN-PPP-SSS 子段格式 | ✅ |
| [RFC-tongjian-0005](RFC-tongjian-0005.md) | PN 颗粒度全书反思 — 词条发现 Gene 标准化 | 🔄 |
| [RFC-buffett-0001](RFC-buffett-0001.md) | VVV 卷号前缀 PN 格式扩展（VVV-NNN-PPP） | ✅ |
| [RFC-buffett-0007](RFC-buffett-0007.md) | build_sentence_index.py PARA_RE 不支持卷号扩展 PN 格式 | ✅ |
| [RFC-buffett-0008](RFC-buffett-0008.md) | pn-citation 插件正则不支持 VVV-NNN-PPP 三段式 PN | ✅ |
| [RFC-liangjing-0001](RFC-liangjing-0001.md) | 章节导入后 PN 赋号前需检查段落间空行 | ✅ |
| [RFC-liangjing-0005](RFC-liangjing-0005.md) | build_fts_index.py PN 正则缺少捕获组导致全文索引为空 | ✅ |
| [RFC-liangjing-0021](RFC-liangjing-0021.md) | BLK3/BLK4 使用非法 PN 范围格式（~） | ✅ |
| [RFC-liangjing-0023](RFC-liangjing-0023.md) | pre-commit hook 自动修复 linter 引入的 PN 格式问题 | ✅ |
| [RFC-lingao-0004](RFC-lingao-0004.md) | PRE7 PN 格式应支持按 wiki 自定义 | ✅ |
| [RFC-lingao-0005](RFC-lingao-0005.md) | 全文索引构建支持按 wiki 自定义 PN 规则 | ✅ |
| [RFC-hitchhiker-0006](RFC-hitchhiker-0006.md) | pn_validator 三段 PN 段落存在性检查误报 | ✅ |
| [RFC-hitchhiker-0007](RFC-hitchhiker-0007.md) | pn_patterns 兼容字母前缀章节 (A01/P01/Z01) | ✅ |
| [RFC-shengjing-0002](RFC-shengjing-0002.md) | 支持扩展的 PN 格式 | ❌ |
| [RFC-aima-0078](RFC-aima-0078.md) | PN 括号格式规范统一（全角 vs 半角） | ✅ |
| [RFC-aima-0079](RFC-aima-0079.md) | QUO23 min_coverage 默认值降至 0.3 | ⚠️ |
| [RFC-memex-0039](RFC-memex-0039.md) | 三段 volume PN 方案（VVV-NNN-PPP）端到端不被支持 | ⚠️ |
| [RFC-ggs-0021](RFC-ggs-0021.md) | router.js `?pn=` 正则未匹配 `P\d{2}` 前缀导致 404 | ✅ |
| [RFC-ggs-0032](RFC-ggs-0032.md) | pn_verify.py 使用未定义变量 ROOT 导致 --fix 模式崩溃 | ✅ |

---

## 三、渲染插件（math / anchor / page-marker 等）

插件功能新增、融合与渲染逻辑修正，覆盖 math、anchor、page-marker、export、category、pn-citation、page-footer、semantic 等插件。

| RFC | 标题 | 状态 |
|------|------|------|
| [RFC-aima-0012](RFC-aima-0012.md) | pn-label CSS 应由 pn-citation 插件自身注入，而非各 wiki 本地样式 | ✅ |
| [RFC-aima-0019](RFC-aima-0019.md) | page-marker 插件 — 印刷书页码标注与锚点导航 | ✅ |
| [RFC-aima-0020](RFC-aima-0020.md) | math-backslash 插件融合进 math 插件 | ✅ |
| [RFC-aima-0021](RFC-aima-0021.md) | math-array 插件提交到 memex 插件库 | ✅ |
| [RFC-aima-0023](RFC-aima-0023.md) | anchor 插件 — wiki 页面内精确锚点定义与渲染 | ✅ |
| [RFC-aima-0025](RFC-aima-0025.md) | math-array 插件扩展 — 识别裸 LaTeX 环境块并渲染 | ✅ |
| [RFC-aima-0026](RFC-aima-0026.md) | markdown-it 渲染前将制表符替换为 &emsp; | ✅ |
| [RFC-aima-0028](RFC-aima-0028.md) | math 文字字号归入 main.css | ✅ |
| [RFC-aima-0029](RFC-aima-0029.md) | math 插件 — 用占位符保护数学内容不经过 markdown-it | ✅ |
| [RFC-aima-0030](RFC-aima-0030.md) | math 插件 onBeforeRender — 先保护代码 span/block，再提取数学 | ✅ |
| [RFC-aima-0060](RFC-aima-0060.md) | Fix: protect backslash-dollar in inline math regex | ✅ |
| [RFC-aima-0062](RFC-aima-0062.md) | 插件加载改为默认启用，wiki 配置仅用于禁用 | ⚠️ |
| [RFC-aima-0063](RFC-aima-0063.md) | semantic-query 应内建 pages.json fallback，kb.json 改为可选增强 | ⚠️ |
| [RFC-aima-0072](RFC-aima-0072.md) | semantic-block PH_PARA_RE 跨段落吞内容 bug | ✅ |
| [RFC-aima-0075](RFC-aima-0075.md) | page-footer 插件的标签拼接改为逗号分隔 | ✅ |
| [RFC-ggs-0010](RFC-ggs-0010.md) | pn-citation 插件图片 PN 标签左侧边距对齐 | ✅ |
| [RFC-ggs-0011](RFC-ggs-0011.md) | pn-citation 插件表格/blockquote 容器边距重置 | ✅ |
| [RFC-investor-0025](RFC-investor-0025.md) | page-footer 插件将 entity-tags 注入 `<footer>` 导致类型/标签显示极小且居中 | ✅ |
| [RFC-memex-0005](RFC-memex-0005.md) | 新增 export 插件 — 页面及区块元数据多格式导出 | ✅ |
| [RFC-memex-0006](RFC-memex-0006.md) | 统一所有插件生成链接为 `#page$anchor` 格式 | ✅ |
| [RFC-memex-0007](RFC-memex-0007.md) | 多语言首字过滤 — 补充 category 插件语言感知配置 | ✅ |
| [RFC-memex-0026](RFC-memex-0026.md) | 导出按钮从 topnav 移至页面 h1 工具栏 | ✅ |
| [RFC-buffett-0009](RFC-buffett-0009.md) | pn-label 右对齐间距调整适配 VVV-NNN-PPP 格式 | ✅ |
| [RFC-liangjing-0010](RFC-liangjing-0010.md) | image: true 不会解析为实际图片路径 | ✅ |
| [RFC-liangjing-0020](RFC-liangjing-0020.md) | source-view 代码块背景固定深色，不随 theme 变化 | ✅ |
| [RFC-liangjing-0022](RFC-liangjing-0022.md) | route-map README 缺少 YAML 格式使用说明 | ✅ |
| [RFC-sanguo-0001](RFC-sanguo-0001.md) | 为 memex 50 个 theme 设计符合配色的表格间隔线 | ⚠️ |
| [RFC-security-analysis-wiki-0001](RFC-security-analysis-wiki-0001.md) | 局域网 IP 访问时 plugins import 失败 | ✅ |
| [RFC-shanhaijing-0001](RFC-shanhaijing-0001.md) | Hero 背景色应读取主题变量而非硬编码 | ✅ |
| [RFC-ggs-0029](RFC-ggs-0029.md) | toc 插件支持 h1-h4 多级标题 + 层级缩进 | ✅ |
| [RFC-investor-0026](RFC-investor-0026.md) | local/local.css 加载次序错误 + BIRTH 缺少配色初始化步骤 | ✅ |

---

## 四、导航与 TOC

页面内导航、目录（TOC）结构、URL 锚点格式与点击行为。

| RFC | 标题 | 状态 |
|------|------|------|
| [RFC-aima-0022](RFC-aima-0022.md) | TOC 导航链接修复 — 默认目录页 ID 与 TOC.md 链接转换 | ⚠️ |
| [RFC-aima-0027](RFC-aima-0027.md) | TOC 页面设计标准与基因 | ✅ |
| [RFC-aima-0032](RFC-aima-0032.md) | 页内锚点链接改用 `$` 符号 — 区分页链接与页内链接 | ✅ |
| [RFC-aima-0033](RFC-aima-0033.md) | TOC 点击更新浏览器 URL 为 `#A$s` 格式 | ✅ |

---

## 五、分桶与路径适配

pages/ 子目录分桶结构引入后，脚本、插件、规范文档的路径逻辑修正与统一。

| RFC | 标题 | 状态 |
|------|------|------|
| [RFC-aima-0037](RFC-aima-0037.md) | memex 共享脚本 glob → rglob 适配分桶结构 | ✅ |
| [RFC-aima-0038](RFC-aima-0038.md) | 系统性审计所有 JS/插件中硬编码的 pages/history 路径 | ✅ |
| [RFC-aima-0040](RFC-aima-0040.md) | 修复 build_fts_index.py — 支持分桶目录 + 文本清理 | ✅ |
| [RFC-aima-0043](RFC-aima-0043.md) | 全面迁移脚本路径——wiki/public → docs/wiki | ✅ |
| [RFC-aima-0044](RFC-aima-0044.md) | corpus_search.py 章节文件发现硬编码中文 glob 模式 | ✅ |
| [RFC-aima-0045](RFC-aima-0045.md) | ln2pn.py 硬编码语料路径与中文章节正则 | ✅ |
| [RFC-aima-0053](RFC-aima-0053.md) | line_index 桶文件从 JSON 改为 JSONL 格式 | ✅ |
| [RFC-investor-0017](RFC-investor-0017.md) | add_page.py 应使用 page_bucket() 而非 slug[:2] | ✅ |
| [RFC-memex-0011](RFC-memex-0011.md) | skills/gene/ 代码示例 glob → rglob 适配分桶结构 | ✅ |
| [RFC-memex-0012](RFC-memex-0012.md) | 新增 find_page_file() 辅助函数支持分桶单页查找 | 🔄 |
| [RFC-tongjian-0002](RFC-tongjian-0002.md) | 页面拼音分片标准化 — 引入 memex 共享规范 | 🔄 |
| [RFC-liangjing-0004](RFC-liangjing-0004.md) | history 分桶与 pages 不同步，迁桶后修订历史丢失 | ✅ |
| [RFC-liangjing-0003](RFC-liangjing-0003.md) | CJK 分桶依赖 pypinyin 缺失时静默降级致桶名混乱 | ✅ |
| [RFC-hitchhiker-0003](RFC-hitchhiker-0003.md) | BIRTH.md 分桶规范缺陷修复与防线体系 | ✅ |

---

## 六、BIOS 规范（系统启动配置）

BIOS.spec.md / BIRTH.spec.md 中各阶段步骤的补充和规范入口对齐。

| RFC | 标题 | 状态 |
|------|------|------|
| [RFC-aima-0007](RFC-aima-0007.md) | BIOS.spec.md — add explicit `skills/gene/` path for PRE/LNT … | ✅ |
| [RFC-aima-0015](RFC-aima-0015.md) | BIOS Phase 3 缺少 backfill_recent.py 步骤，且该脚本硬编码 site/wiki/page… | ✅ |
| [RFC-investor-0002](RFC-investor-0002.md) | BIOS.spec.md Phase 2-C 补充 hero 背景元素必须使用 .hero-cosmos 类 | ✅ |
| [RFC-investor-0003](RFC-investor-0003.md) | BIOS.spec.md Phase 1-C 补充 build_fts_index.py 参数约定说明 | ✅ |
| [RFC-investor-0009](RFC-investor-0009.md) | BIOS.spec 补充语料校对终稿命名约定 | ✅ |
| [RFC-investor-0024](RFC-investor-0024.md) | BIRTH spec 漏洞——wgEnabledPlugins 模板为空，新建 wiki 所有插件默认不启用 | ✅ |
| [RFC-memex-0020](RFC-memex-0020.md) | BIRTH 初始化 publish 脚本时在 wiki 根目录创建 publish.sh 快捷方式 | ✅ |
| [RFC-buffett-0003](RFC-buffett-0003.md) | BIRTH spec 明确语料页面须用 type: chapter，LAW.md 初始化 | ✅ |
| [RFC-liangjing-0008](RFC-liangjing-0008.md) | /boot --auto 跳过 Phase 9 的 EVV5/EVV6 反思循环 | ✅ |
| [RFC-liangjing-0012](RFC-liangjing-0012.md) | BIRTH Phase 1 未创建根目录 publish.sh 快捷方式 | ✅ |
| [RFC-liangjing-0016](RFC-liangjing-0016.md) | BIRTH 未在 docs/ 目录创建 .nojekyll | ✅ |
| [RFC-lingao-0007](RFC-lingao-0007.md) | BIRTH Phase 10 引用的 lint_bucket_structure.py 脚本缺失 | ⚠️ |
| [RFC-munger-0002](RFC-munger-0002.md) | BIRTH 初始化时让用户选择 Python 环境（uv 虚拟环境） | ✅ |
| [RFC-munger-0004](RFC-munger-0004.md) | 要求 pypinyin 在 egg 阶段安装，消除静默 fallback | ✅ |
| [RFC-memex-0030](RFC-memex-0030.md) | BIRTH.spec.md Phase 2 补充 local.css 主题配色步骤 | ⚠️ |
| [RFC-memex-0031](RFC-memex-0031.md) | BIRTH hero 初始化添加 BOOK_DISPLAY 和内联 SVG favicon | ✅ |

---

## 七、安全与权限

项目初始化安全配置、deny 规则精度、PreToolUse hook 机制。

| RFC | 标题 | 状态 |
|------|------|------|
| [RFC-aima-0014](RFC-aima-0014.md) | init_security.py 生成的 memex deny 规则过宽，只读操作也被拦截 | ✅ |
| [RFC-aima-0016](RFC-aima-0016.md) | init_security.py 应生成 PreToolUse hook，限制 Edit/Write 只能操作项目目录内… | ✅ |
| [RFC-aima-0036](RFC-aima-0036.md) | 禁止绕过项目钩子/权限规则修改文件 | ✅ |
| [RFC-aima-0047](RFC-aima-0047.md) | Fix settings.json deny rules block read ops; add_page.py/rec… | ✅ |
| [RFC-aima-0055](RFC-aima-0055.md) | 标准化 restrict_to_project.py 安全钩子方案 | ✅ |
| [RFC-aima-0067](RFC-aima-0067.md) | 修补 memex 权限漏洞——绕过 PreToolUse hook 的 Python open() 变量调用 | 🔄 |
| [RFC-aima-0071](RFC-aima-0071.md) | Wiki 会话初始化必须加载 memex-shared 脚本路径并禁止直接 Edit | 🔄 |
| [RFC-ggs-0003](RFC-ggs-0003.md) | restrict_to_project.py 增加基因命名校验 | ✅ |
| [RFC-ggs-0014](RFC-ggs-0014.md) | restrict_to_project.py 拒绝信息中提示 /rfc 路径 | ✅ |

---

## 八、基因库扩充

向 memex 主技能库新增基因定义（CHK、LNT、COR、PRJ、MEA、SRH、IMG、EVV1 等）。

| RFC | 标题 | 状态 |
|------|------|------|
| [RFC-aima-0039](RFC-aima-0039.md) | 新增基因 PRJ8-law-update — wiki 自更新本地法律 | ✅ |
| [RFC-aima-0054](RFC-aima-0054.md) | New gene: norm-check — validate a document against its norma… | ✅ |
| [RFC-aima-0058](RFC-aima-0058.md) | 新增基因 EVV1-type-pilot-reflect（类型 Pilot 进化循环） | ✅ |
| [RFC-aima-0059](RFC-aima-0059.md) | Fix SCN27 corpus_search.py path and argument format | ✅ |
| [RFC-aima-0073](RFC-aima-0073.md) | 新增 CHK7 基因 — 维基内容真实性随机抽样核验 | ✅ |
| [RFC-aima-0074](RFC-aima-0074.md) | 新增 CHK11 基因 — 首页/部署可访问性标准化核验 | ✅ |
| [RFC-ggs-0001](RFC-ggs-0001.md) | comply skill 对非 wiki 页面误输出 CHK6 检查 | ✅ |
| [RFC-ggs-0004](RFC-ggs-0004.md) | 语料终稿格式质检流程作为 memex 共享基因 | ✅ |
| [RFC-ggs-0005](RFC-ggs-0005.md) | 建立章节完整性基因（CHK12）集成至 BIRTH.spec.md Phase 4-D | ✅ |
| [RFC-ggs-0006](RFC-ggs-0006.md) | 建立插图 caption 完整性基因（IMG11）并集成至 /comply | ✅ |
| [RFC-ggs-0007](RFC-ggs-0007.md) | 建立部署验证基因 CHK13 并更新 BIRTH.spec.md Phase 4-D | ✅ |
| [RFC-ggs-0012](RFC-ggs-0012.md) | LNT15-block-format-lint 基因创建 | ✅ |
| [RFC-investor-0007](RFC-investor-0007.md) | 新建 COR10 基因——中文 OCR 错字修复（含通用检测原则、运行日志与 RFC 回馈机制） | ✅ |
| [RFC-investor-0008](RFC-investor-0008.md) | COR10 操作原则补充——原文忠实性、核实流程与轮次反思提示词 | ✅ |
| [RFC-investor-0010](RFC-investor-0010.md) | COR10 改进——字形对系统性枚举、豁免词表约定、页码残留检测、medium 决策框架、\- 处理规则 | ✅ |
| [RFC-memex-0003](RFC-memex-0003.md) | 新增 PRJ7-build-dist 基因 | ✅ |
| [RFC-memex-0010](RFC-memex-0010.md) | 新增 SRH1-build-fts-index 基因 — FTS 全文索引统一构建 | ✅ |
| [RFC-memex-0013](RFC-memex-0013.md) | 原子动作更名为基因（atomic → gene） | 🔄 |
| [RFC-memex-0014](RFC-memex-0014.md) | 从 shiji-kb W0–W14 迁移 7 个新基因 + 2 个 workflow 文档 | 🔄 |
| [RFC-memex-0014-fc](RFC-memex-0014-figure-caption-context-match.md) | 基于图注+上下文语义的配图基因 | ✅ |
| [RFC-memex-0016](RFC-memex-0016.md) | gene-lookup 优先级强制执行 | ✅ |
| [RFC-memex-0025](RFC-memex-0025.md) | ADM5-serial-exec — 通用串行执行器基因 | ✅ |
| [RFC-liangjing-0018](RFC-liangjing-0018.md) | SCN30 chapter-entity-scan — 从章节正文发现缺页实体 | ⚠️ |
| [RFC-liangjing-0019](RFC-liangjing-0019.md) | 新增兜底类型分类基因（TPG1→ONT3） | ✅ |
| [RFC-liangjing-0025](RFC-liangjing-0025.md) | home 插件 section 支持 ids 显式选页 | ✅ |
| [RFC-lingao-0006](RFC-lingao-0006.md) | SCN27 模板示例须预置 quality 字段 | ⚠️ |
| [RFC-munger-0003](RFC-munger-0003.md) | Hero 设计 Gene 系统（DSG1/DSG2） | ✅ |

---

## 九、构建与发布

CSS 模块化拆分与 dist 打包产物的构建规范。

| RFC | 标题 | 状态 |
|------|------|------|
| [RFC-memex-0001](RFC-memex-0001.md) | 拆分 main.css 为模块文件，dist 构建时合并 minify | ✅ |
| [RFC-memex-0002](RFC-memex-0002.md) | CSS 模块内添加用途注释，dist 构建时剥离 | ✅ |
| [RFC-hitchhiker-0004](RFC-hitchhiker-0004.md) | publish.sh 恢复模板复制模式 | ⚠️ |
| [RFC-hitchhiker-0005](RFC-hitchhiker-0005.md) | index.html.template 适配本地调试与在线部署双模式 | ✅ |
| [RFC-liangjing-0013](RFC-liangjing-0013.md) | publish.sh --push 缺少 git subtree push | ✅ |
| [RFC-liangjing-0014](RFC-liangjing-0014.md) | index.html JS 引用文件名错误（core.js → memex.min.js） | ✅ |
| [RFC-liangjing-0024](RFC-liangjing-0024.md) | publish.sh --push 健壮性与 subtree 错误吞掉 | ✅ |

---

## 十、统计与首页 Dashboard

知识量统计数据接入与首页可视化面板。

| RFC | 标题 | 状态 |
|------|------|------|
| [RFC-ggs-0002](RFC-ggs-0002.md) | 首页 BOOK_DISPLAY 默认应使用 'strip' 模式 | ✅ |
| [RFC-investor-0013](RFC-investor-0013.md) | home plugin book card chip 显示原始 ID 而非中文标签 | ✅ |
| [RFC-investor-0014](RFC-investor-0014.md) | home plugin 书籍导航改为全书单行 chip 横排 | ✅ |
| [RFC-memex-0008](RFC-memex-0008.md) | Special:Statistics 数据接入 + 首页知识量面板 | ✅ |
| [RFC-buffett-0005](RFC-buffett-0005.md) | 首页插件 book card 支持 volume 过滤 | ✅ |
| [RFC-buffett-0006](RFC-buffett-0006.md) | 主页 hero 统计区移除 person 数量 | 🔄 |
| [RFC-lingao-0001](RFC-lingao-0001.md) | 主页 book card 章节数量限制 | ✅ |

---

## 十一、历史记录系统

页面修订历史的存储格式演进与跨 wiki 规范化。

| RFC | 标题 | 状态 |
|------|------|------|
| [RFC-aima-0049](RFC-aima-0049.md) | Fix: Recent Changes shows page id instead of label | ✅ |
| [RFC-aima-0056](RFC-aima-0056.md) | 修复 record_revision.py snap 条目 diff_add/diff_del 恒为 0 的 bug | ✅ |
| [RFC-aima-0057](RFC-aima-0057.md) | 压缩 recent.diff.jsonl：去上下文行 + 行内容改为 line hash | ✅ |
| [RFC-aima-0066](RFC-aima-0066.md) | Fix NameError in backfill_recent.py — ROOT not defined | ✅ |
| [RFC-aima-0070](RFC-aima-0070.md) | Wiki revision 约定——"修订/历史"默认指 wiki page revision | 🔄 |
| [RFC-tongjian-0001](RFC-tongjian-0001.md) | Line-Hash History v2 存储 — 行级 hash 引入 memex 插件系统 | ✅ |
| [RFC-liangjing-0017](RFC-liangjing-0017.md) | /daily skill 的 git log 命令移除 --all 参数 | ✅ |
| [RFC-liangjing-0026](RFC-liangjing-0026.md) | dedup_wiki_pages.py 规范名选取 + bucket 保留两处 bug | ✅ |
| [RFC-lingao-0003](RFC-lingao-0003.md) | backfill_recent.py 改用文件 mtime 替代 git log | ✅ |

---

## 十二、工作流与文档规范

RFC 流程本身、CONSTITUTION、gitignore 模板、工作流规范文档的完善。

| RFC | 标题 | 状态 |
|------|------|------|
| [RFC-aima-0001](RFC-aima-0001.md) | Remove `data/` from `.gitignore.example` template | ✅ |
| [RFC-aima-0006](RFC-aima-0006.md) | Improve `rfc-process.md` — fix file naming + add wiki-agent … | ✅ |
| [RFC-aima-0017](RFC-aima-0017.md) | CONSTITUTION.md 应补充 Journal 与 Log 的区分规范 | ✅ |
| [RFC-aima-0021-unify](RFC-aima-0021-unify.md) | 将通用 wiki 脚本统一化到 memex，通过 page_utils 消除同构副本 | ✅ |
| [RFC-aima-0022-unify](RFC-aima-0022-unify.md) | 将剩余 4 个通用脚本迁入 memex（TOC 生成、锚点注入、引用链接） | ✅ |
| [RFC-aima-0041](RFC-aima-0041.md) | 修复 search.html — HTML 转义漏洞 + 章节标签国际化 | 🔄 |
| [RFC-aima-0042](RFC-aima-0042.md) | build_sentence_index.py 英文支持与噪声过滤 | 🔄 |
| [RFC-aima-0048](RFC-aima-0048.md) | Fix add_page.py cwd=ROOT NameError; add_page.py and record_r… | ✅ |
| [RFC-aima-0052](RFC-aima-0052.md) | Establish label-form wikilink convention for English wikis | 🔄 |
| [RFC-aima-0061](RFC-aima-0061.md) | 审查 build_backlinks.py 并修复 bug 及遗留问题 | ✅ |
| [RFC-aima-0064](RFC-aima-0064.md) | 拆分 _context.md：全局规则与 wiki 专属配置分离 | ✅ |
| [RFC-aima-0065](RFC-aima-0065.md) | ::: 块语法强制空格：生成规范与存量修复 | ✅ |
| [RFC-aima-0068](RFC-aima-0068.md) | 规范 RFC 命名流程——新建前检查 ref/rfc/ 现有编号 | ✅ |
| [RFC-aima-0069](RFC-aima-0069.md) | Wiki UI 语言与编辑摘要语言不跟随用户语言设置 | 🔄 |
| [RFC-ggs-0008](RFC-ggs-0008.md) | BIRTH 脚本应通过 pages.json path 字段定位页面文件 | ✅ |
| [RFC-investor-0001](RFC-investor-0001.md) | build_fts_index.py 输出路径重复导致 fts-index.json 落错位置 | ✅ |
| [RFC-investor-0004](RFC-investor-0004.md) | gitignore 模板补充 logs/wiki-server.log | ✅ |
| [RFC-investor-0006](RFC-investor-0006.md) | gitignore 模板误排除应跟踪的文件 | 🔄 |
| [RFC-investor-0015](RFC-investor-0015.md) | build_chapter_pages 模板中书籍前后置页应强制使用 type: chapter | ✅ |
| [RFC-investor-0018](RFC-investor-0018.md) | wikify_chapters.py 应跳过标题行，避免注入 [[wikilink]] | 🔄 |
| [RFC-investor-0019](RFC-investor-0019.md) | .gitignore.example 应明确禁止排除 local/memory/ | 🔄 |
| [RFC-investor-0023](RFC-investor-0023.md) | 事故报告 — index.html 实例化时写入错误路径导致本地 dev 静默回退 CDN | 🔄 |
| [RFC-memex-0004](RFC-memex-0004.md) | 新增 4-E-4 后全量 lint 工作流规范 | 🔄 |
| [RFC-memex-0017](RFC-memex-0017.md) | 本地基因命名与覆盖规范 | ✅ |
| [RFC-memex-0018](RFC-memex-0018.md) | .gitignore 必须跟踪列表与 BIOS 初始化验证 | ✅ |
| [RFC-memex-0021](RFC-memex-0021.md) | 共享 Skill 实例本地配置目录约定 | ✅ |
| [RFC-liangjing-0007](RFC-liangjing-0007.md) | 项目初始化时应将默认分支设为 master 而非 main | ✅ |
| [RFC-liangjing-0015](RFC-liangjing-0015.md) | settings.json 必须用相对路径/环境变量 | ✅ |
| [RFC-munger-0007](RFC-munger-0007.md) | edit_page.py 散文质量检查应跳过 fenced code block | ✅ |

---

## 十三、Butler 调度与空闲管理

wiki-daemon 启动/重启、管家会话 ID 生成、空闲轮次跳过。

| RFC | 标题 | 状态 |
|------|------|------|
| [RFC-aima-0046](RFC-aima-0046.md) | local/butler/chapter-map.md 必须从 wiki 实例实际结构生成 | ✅ |
| [RFC-investor-0005](RFC-investor-0005.md) | wiki-daemon.sh restart 只停止不重新启动 | ✅ |
| [RFC-tongjian-0003](RFC-tongjian-0003.md) | 管家空闲轮次跳过 — 无产出轮次不递增计数器 | 🔄 |
| [RFC-tongjian-0004](RFC-tongjian-0004.md) | Butler Session ID 按启动时间戳生成 — 支持同名多实例并发 | ✅ |

---

## 十四、GROW 增长流程

GROW 状态机定义、Phase 2 显式状态机、closed_types 预登记、per-type 候选数守卫。

| RFC | 标题 | 状态 |
|------|------|------|
| [RFC-investor-0020](RFC-investor-0020.md) | grow skill 禁止用 Write/Edit 直接操作 wiki 页面文件 | ✅ |
| [RFC-investor-0021](RFC-investor-0021.md) | GROW spec Phase 0/1 应要求为所有 type 建立人类可读标签映射 | ✅ |
| [RFC-investor-0027](RFC-investor-0027.md) | GROW Phase 2.1 状态机两个缺陷修复 | ✅ |
| [RFC-memex-0019](RFC-memex-0019.md) | GROW Phase 2 显式状态机（grow_state.json） | ✅ |
| [RFC-munger-0008](RFC-munger-0008.md) | GROW spec 缺少质量分布上限导致 100% premium 失控 | ✅ |
| [RFC-liangjing-0027](RFC-liangjing-0027.md) | [liangjing] GROW 全周期实践沉淀（仅供参考） | ✅ |

---

## 十五、增补（近期归档）

功能归属不明确或批量归档的新近 RFC，按 wiki 系列分组。

### aima 增补

| RFC | 标题 | 状态 |
|------|------|------|
| [RFC-aima-0076](RFC-aima-0076.md) | Bookcard 章节标签国际化修复 | ✅ |
| [RFC-aima-0077](RFC-aima-0077.md) | edit_page.py MAX_PARA_LEN 改为语言感知配置 | ✅ |
| [RFC-aima-0080](RFC-aima-0080.md) |（待补标题） | ✅ |

### ggs 增补

| RFC | 标题 | 状态 |
|------|------|------|
| [RFC-ggs-0015](RFC-ggs-0015.md) | /boot init 后应执行结构完整性校验 | ✅ |
| [RFC-ggs-0016](RFC-ggs-0016.md) | /commit skill 应通过 skill_commit.sh 执行 git commit | ✅ |
| [RFC-ggs-0017](RFC-ggs-0017.md) | NEW1 建页后强制执行 QUO7 PN 格式质检 | ✅ |
| [RFC-ggs-0018](RFC-ggs-0018.md) | BIRTH.spec.md Phase 5-B 须显式约束 chapter_map.json 输出格式 | ✅ |
| [RFC-ggs-0019](RFC-ggs-0019.md) | /boot init 须原文保留说明性文字块 | ✅ |
| [RFC-ggs-0020](RFC-ggs-0020.md) | 中文 Wiki 标签应与默认语言一致 | ⚠️ |
| [RFC-ggs-0022](RFC-ggs-0022.md) | NEW1/enrich 须每句有据，禁止脱离原文编造 | ✅ |
| [RFC-ggs-0023](RFC-ggs-0023.md) | 首页知识量面板隐藏 K 值 | ✅ |
| [RFC-ggs-0024](RFC-ggs-0024.md) | backfill_recent.py 应与 v2 历史格式保持一致 | ✅ |
| [RFC-ggs-0025](RFC-ggs-0025.md) |（待补标题） | ✅ |
| [RFC-ggs-0026](RFC-ggs-0026.md) |（待补标题） | ✅ |
| [RFC-ggs-0027](RFC-ggs-0027.md) | backfill_recent.py 忽略分桶结构 | ✅ |
| [RFC-ggs-0028](RFC-ggs-0028.md) | wiki_commit.sh 提交前自动重建 pages.json | ✅ |
| [RFC-ggs-0028-lnt17](RFC-ggs-0028-lnt17.md) | 新增 LNT17 alias-conflict-lint 基因 | ✅ |
| [RFC-ggs-0030](RFC-ggs-0030.md) | /comply 对 BIRTH/GROW Phase 检查仅比较标题 | ✅ |
| [RFC-ggs-0031](RFC-ggs-0031.md) | PCF6 逐小节实例化深度检查 | ✅ |
| [RFC-ggs-0033](RFC-ggs-0033.md) |（待补标题） | ⚠️ |
| [RFC-ggs-0034](RFC-ggs-0034.md) |（待补标题） | ✅ |
| [RFC-ggs-0035](RFC-ggs-0035.md) |（待补标题） | ✅ |

### investor 增补

| RFC | 标题 | 状态 |
|------|------|------|
| [RFC-investor-0022](RFC-investor-0022.md) |（待补标题） | ⚠️ |
| [RFC-investor-0028](RFC-investor-0028.md) |（待补标题） | ✅ |
| [RFC-investor-0029](RFC-investor-0029.md) | Phase 3 GROW.md 追踪同步强制机制 | ✅ |
| [RFC-investor-0030](RFC-investor-0030.md) | FIX10 新增 PN 脚注语法引注模式 | ✅ |
| [RFC-investor-0031](RFC-investor-0031.md) | 新建零 PN 检测基因 CHK14-zero-pn-detect | ✅ |
| [RFC-investor-0032](RFC-investor-0032.md) |（待补标题） | ✅ |
| [RFC-investor-0033](RFC-investor-0033.md) |（待补标题） | ✅ |
| [RFC-investor-0034](RFC-investor-0034.md) |（待补标题） | ✅ |
| [RFC-investor-0035](RFC-investor-0035.md) | 新建 SKL1 基因封装 type=skill 页面流程 | ✅ |

### memex 增补

| RFC | 标题 | 状态 |
|------|------|------|
| [RFC-memex-0027](RFC-memex-0027.md) | QUO7 i18n 支持——非 CJK 页面 PN 检查适配 | ✅ |
| [RFC-memex-0028](RFC-memex-0028.md) | QUO7 文档修复——过时路径/错误引用/遗漏检测模式 | ⚠️ |
| [RFC-memex-0029](RFC-memex-0029.md) | 清理 wiki/public/ 过时路径引用 | ✅ |
| [RFC-memex-0032](RFC-memex-0032.md) | SCN23 entity-type-survey 实践反馈与改进 | ✅ |
| [RFC-memex-0033](RFC-memex-0033.md) |（待补标题） | ✅ |
| [RFC-memex-0034](RFC-memex-0034.md) | boot auto 模式必须完全实例化 BIRTH.md | ✅ |
| [RFC-memex-0035](RFC-memex-0035.md) | rev_id 在 revert/内容重复时碰撞 | ✅ |
| [RFC-memex-0036](RFC-memex-0036.md) | v2_history._apply_delta 与 JS applyDelta 不一致 | ✅ |
| [RFC-memex-0037](RFC-memex-0037.md) | GUIDE.md 初始化 Skills 步骤脚本路径有误 | ⚠️ |
| [RFC-memex-0038](RFC-memex-0038.md) | init_skills.sh 应支持按项目安装 skills | ✅ |
| [RFC-memex-0040](RFC-memex-0040.md) | build_pn_source.py 崩溃：ImportError | ⚠️ |
| [RFC-memex-0041](RFC-memex-0041.md) | ROOT 路径相关修复 | ✅ |
| [RFC-memex-0042](RFC-memex-0042.md) | BIRTH.spec Phase 1-A 指示子 wiki 写入 $MEMEX_ROOT | ✅ |
| [RFC-memex-0043](RFC-memex-0043.md) | 受版权 corpus 处理：0-E 与 LAW.spec 矛盾 | ⚠️ |
| [RFC-memex-0044](RFC-memex-0044.md) | 完整 boot 跑通中的若干小问题 | ✅ |
| [RFC-memex-0045](RFC-memex-0045.md) | 多卷+受版权 wiki 建设设计建议 | ❌ |

### 其他

| RFC | 标题 | 状态 |
|------|------|------|
| [RFC-liangjing-0002](RFC-liangjing-0002.md) | build_registry.py chapter 页面按字典序排列导致翻页错误 | ✅ |
| [RFC-lingao-0002](RFC-lingao-0002.md) | plugins.config.js 404 修复 | ✅ |
| [RFC-shengjing-0003](RFC-shengjing-0003.md) |（待补标题） | ⚠️ |
