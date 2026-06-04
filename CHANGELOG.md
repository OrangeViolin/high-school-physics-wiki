# Changelog

All notable changes to Memex are documented here.

Format: `YYYY-MM-DD | type | description`
Types: `init` `feat` `fix` `refactor` `docs` `skill` `harness` `meta`

---

## 2026-06-04

- `feat` 主题扩充至 100 套，完善 schema + 三语注释
- `feat` 首页分类默认显示 10 页，标题链接到分面浏览器
- `feat` NEW36 基因首批精品样板页打造 + 方法论 summary + GROW Phase 2 集成
- `feat` Hero 设计 Gene 系统（HGN）落地：UI 设计流程指导，回滚错误的 HGN 共享 JS 引擎方案（RFC-munger-0003）
- `feat` BIRTH 初始化时让用户选择 Python 环境（RFC-munger-0002）
- `feat` ADM2 新增基因前缀审批门控 + 禁止直接修改元数据（RFC-memex-0037）
- `feat` GROW spec 引入质量分布上限 + pre-flight 门控（RFC-munger-0008）
- `refactor` 建立 DSG 前缀，THM 取消并入 DSG（基因前缀整合）
- `fix` pypinyin 在 egg 阶段安装，消除静默 fallback（RFC-munger-0004）
- `fix` edit_page.py 散文质量检查跳过 fenced code block（RFC-munger-0007）
- `fix` 搜索页加载 local.css 使其跟随主题配色
- `docs` css + plugins README 补充配色覆盖机制与构建产出说明，重建 dist
- `docs` 补全 RFC-munger-0002/0003/0004/0007/0008、RFC-memex-0037 的 ADM2/ADM3 日志

## 2026-06-02

- `feat` Phase 1-A 端口登记改为提 RFC，禁止子 wiki 直写 sys-ports.md（RFC-memex-0042）
- `fix` corpus 跟踪策略改为用户选择制，解决 0-E 与 LAW.spec 矛盾（RFC-memex-0043）
- `fix` 修补 boot 跑通中发现的 5 处文档/脚本小问题（RFC-memex-0044）
- `fix` 语料类型补充 + hook 放行 memory 路径（RFC-memex-0045）
- `fix` volume PN 方案端到端支持（RFC-memex-0039）
- `fix` build_pn_source.py ImportError + 三段 PN 块级支持（RFC-memex-0040）
- `fix` build_sentence_index `--wiki-root` 缺省时 NameError: ROOT
- `fix` 发布时不再回填历史修订
- `test` 补 RFC-memex-0039 测试覆盖 + VV 宽度扩到 1–4
- `docs` 补全 RFC-memex-0039/0040/0042/0043/0044/0045 的 ADM2/ADM3 日志

## 2026-06-01

- `feat` SKL1 基因封装 type=skill 页面生成流程
- `feat` BIRTH backfill_recent 改用 hybrid 模式 + Phase 10 history 校验
- `feat` home 插件 section 支持 `ids` 显式选页，不再依赖 tags 隐式过滤（RFC-liangjing-0025）
- `feat` publish.sh `--push` 全 flag 扫描 + subtree 推送错误显式传播（RFC-liangjing-0024）
- `feat` install_precommit_hook.sh 脚本 + BIRTH 可选步骤，预提交钩子自动化安装（RFC-liangjing-0023）
- `feat` implement RFC-memex-0034：BIRTH.md 完全实例化要求 + auto 模式自检强制全通过
- `fix` dedup_wiki_pages.py 三处 bug 修复：路径拼接/重复检测/空行处理（RFC-liangjing-0026）
- `fix` v2_history `_apply_delta` 先删后插，降序排序防索引偏移
- `fix` BLK3/BLK4 增加 PN 引注格式约束（RFC-liangjing-0021）
- `fix` source-view 插件代码块背景固定 `#0d1117`，消除亮色/暗色主题切换时的背景闪烁（RFC-liangjing-0020）
- `docs` route-map README 修正为 YAML 主格式描述（RFC-liangjing-0022）
- `docs` GROW.spec.md 更新 Phase 5/6 内容，调整阶段转换规则
- `fix` ADM2/ADM3 commit 引用统一为 7 位 SHA + 完整 URL 并验证可访问（基因 + workflow-rfc-cycle spec 同步）
- `fix` 局域网 IP 访问时 plugins importmap local 检测
- `fix` base.css 表格间隔行颜色使用 CSS 变量而非硬编码
- `docs` BIRTH.spec Phase 4-A 段落间保留空行规则
- `docs` build_chapter_pages 写入路径补上 page_bucket 分桶说明
- `docs` 新增 liangjing GROW 实践沉淀
- `docs` 新增 RFC-sanguo-0001 + 多则 RFC 处理日志
- `docs` 记录 RFC-liangjing-0020~0026 和 RFC-memex-0034 处理日志
- `chore` requirement 模板默认启用 pypinyin
- `build` 更新 dist JS 构建产物（memex.min.f214b793f0.js）
- `build` 同步复制 plugins/ 到 docs/dist 以保证兼容性

## 2026-05-30

- `feat` labs/ 目录新增 pairwise-ranking 成对比较排序工具包（TrueSkill 增量评分 + 主动挑对，终端/网页/Claude 自动三种用法）
- `fix` gen_gene_usage.py 跳过 `_KEYWORDS` 和全部 README 文件，避免索引污染

## 2026-05-28

- `feat` pn 第一段 PN 正则支持小写字母，提高匹配覆盖
- `feat` implement RFC-lingao-0004：PRE7 PN 格式支持自定义模板（pnFormat / --pn-format）
- `feat` gene EVV7 类型分裂反思 + EVV8 类型演化替代 FIX19，完善类型演化体系
- `feat` scripts+gene SRH1 支持可配置 PN 格式（pnFormat / --pn-format），与 PRE7 联动
- `feat` boot skill 新增 `--auto` 模式，支持全自动逐 Phase 执行
- `docs` BIRTH.spec Phase 9 补充 slug 命名语言规则
- `docs` 更新 BIRTH/CLAUDE/GROW/LAW 模板规范，与 CONSTITUTION 对齐
- `docs` 补充原子缺口分析和 RFC-lingao-0003 日志
- `docs` RFC-lingao-0005 ADM1 评审日志（FTS 自定义 PN 规则）
- `docs` RFC-lingao-0004 ADM2 实施日志 + ADM3 review 日志

## 2026-05-27

- `feat` 实现 RFC-memex-0033 时区插件（timezone）：nav 设置下拉注入时区选择器，i18n 随语言切换
- `feat` pn-validator 新增 PN 引用校验模块，写入前校验段落引用有效性
- `feat` gene-index 实现 `_KEYWORDS.md` 基因查找索引，`_CHANGELOG / _README / _USAGE` 同步更新
- `feat` LAW.spec.md 模板创建，统一 6 个 wiki 的 LAW.md
- `feat` gene NEW1/RCH1/RCH2 执行前读取 LAW.md PN 和 slug 约定
- `feat` gates GROW/Boot phaseN 入口加入实例化 + comply 质检双门控
- `feat` implement RFC-lingao-0003：backfill_recent.py 改用文件 mtime 替代 git log
- `feat` implement RFC-investor-0031：新建零 PN 检测质检基因 CHK14-zero-pn-detect
- `feat` 增强 /open 模糊描述搜索：文件名匹配/多关键词/时间排序/MEMEX_ROOT 兜底
- `feat` implement RFC-AIMA-0080：新增 ADM6-rfc-submission-audit 基因
- `refactor` pn 集中 RE_PN_REF 到 pn_patterns.py + 三段 PN 支持
- `docs` 处理 RFC-ggs-0033/0034/0035、RFC-investor-0032/0033/0034、RFC-lingao-0003/0004 的 ADM 日志

## 2026-05-26

- `feat` PN 格式规范明确化：段数约束、位数规范、字符限制、括号语种统一
- `feat` 宪法修改强制审批：脚本门控 + ADM1/ADM2 联动
- `feat` index local.css 动态加载 + BIRTH 5 套预置配色方案
- `feat` pn_patterns VOL 首字符支持数字（如 2CO、1SA）
- `implement` RFC-investor-0026：local.css 加载次序修复 + 配色初始化
- `implement` RFC-lingao-0002：plugins.config.js 404 修复
- `implement` RFC-investor-0022：edit_page.py 支持 bucket 目录结构
- `fix` pn 引注链接新标签页打开
- `fix` 历史记录回溯空 dl 安全访问 + CHK7 Playwright 竞态修复
- `docs` CONSTITUTION.md PN 格式三条规则 + GROW.spec.md Phase 5 初始化守卫

## 2026-05-25

- `feat` 引入 50 套 Memify Wiki 配色方案（wiki/themes/），含亮色/暗色/中国风/学术风
- `feat` 新增 THM1-apply-theme 基因，一键浏览、选择、替换 local.css 主题
- `feat` 注册 THM（主题配色）前缀到基因体系
- `docs` RFC-memex-0030: BIRTH.spec.md Phase 2 新增 2-C-1（主题配色前置）→ 2-C-2（Hero 视觉），确保配色先行、Hero 匹配

## 2026-05-24

- `docs` BIRTH.spec.md 修复 0-C 与 0-0 矛盾：移除 0-B per-wiki skill symlink 步骤；0-C allow 列表补入 `git commit -F /tmp/gitmsg_*`（CONSTITUTION §4.2 授权）；0-C 第三步改述为"skill 已全局链接，无需 per-wiki symlink"
- `docs` gene README 设计原则补充 LOCAL 基因命名（§3.1）和本地覆盖机制（§3.2）；FIX 节开头改写为三层清晰分类

## 2026-05-23

- `feat` dist 全插件 bundle：`dist_build.sh` 用 Python 动态生成入口，将 core + 34 个插件打包为单一 `memex.min.js`，不再生成 `dist/plugins/` 目录，CDN 部署简化为 js/ + css/ 两个目录
- `feat` dist JS/CSS 内容哈希版本机制：产物改名为 `memex.min.{hash}.js`，写入 `dist-version.json`，彻底解决浏览器缓存问题
- `feat` engine `core.js` 新增 `window.__wikiPreloadedPlugins` 检测：bundle 模式下跳过网络请求直接初始化插件，动态 import 路径保留用于本地开发
- `feat` scripts 新增 `wiki/scripts/upgrade-engine.sh`：wiki 实例一键从 CDN 读取最新哈希并更新 `index.html`
- `skill` /open 增加编辑器检测缓存（`~/.cache/claude_open_editor`），更新优先级列表（subl > atom > zed > ...）
- `gene` CHK5 新增 P 组 Spec 上位法检查（P1–P4）
- `skill` comply RFC-ggs-0001：非 wiki 页面完全省略 CHK6 章节检查
- `skill` boot/grow 新增 `phaseN` 和 `init phaseN` 语法
- `docs` BIRTH.spec.md 新增 0-0 Bootstrap 步骤，初始化脚本加入 `upgrade-engine.sh` 复制步骤
- `docs` ref/spec/sys-dual-env.md 全面重写：bundle 架构、版本机制、升级流程

## 2026-05-22

- `refactor` spec BIOS → BIRTH 全局重命名，覆盖根目录文档、ref/spec/、skills/gene/、.claude/skills/
- `docs` ref subtree prefix 由 `docs/wiki` 改为 `docs`；补充部署历史与 SquashFS 方案说明
- `docs` ref 更新 AIMA 部署历史，补充 Cloudflare Pages 现行方案及向 GitHub Pages 的迁移计划
- `feat` gene 新增 CHK11-homepage-deploy-check：首页/部署可访问性标准化核验（L1–L6 六层），BIRTH Phase 9-E 验证步骤引用（RFC-aima-0074）
- `feat` skills Butler Step 9.5 升级为 EXIT-GATE；新增语料生命周期基因总览（summary/corpus-lifecycle.md）
- `feat` grow 新增 GROW 增长流程规范（GROW.spec.md）及 /grow skill，用于 BIRTH Phase 10 完成后的增长阶段推进
- `skill` rfc-process RFC-aima-0074 处理完成（accept/faithful，issue #118 已关闭）

## 2026-05-21

- `docs` ref 部署方案更新为 git subtree + git pull，新增各 wiki 部署历史文档
- `docs` ref CONSTITUTION.md 章节重编号；新增 workflow-exit-gate.md（EXIT-GATE 完整序列 E1–E5）
- `docs` spec BIOS.spec.md 多处更新：complement spec、workflow-exit-gate 集成
- `chore` config settings.json 精确化 git commit 权限（需匹配具体参数模式）；local/config.md 新增 CRITICAL_SECTIONS 字段
- `docs` rfc RFC-aima-0072 及 RFC-investor-0001~0004 补写 ADM 日志

---

## 2026-05-20

- `fix` home 修复插件缺少 `default.init` 时的控制台报警；替换未定义的 `log()` 为 `console.log`
- `fix` footnote 补充遗漏的 markdown-it-footnote UMD 文件
- `fix` server 可选资源缺失时返回空内容（`{}`）而非 404
- `fix` html 抑制浏览器自动请求 `favicon.ico`
- `fix` daemon 修复 `_stop` 中 `set -e + (( i++ ))` 导致 `restart` 失效
- `fix` scripts 防止 `build_fts_index.py` 路径重复拼接 bug 再现
- `fix` semantic-block 修复 `PH_PARA_RE` 跨段落吞内容 bug
- `fix` i18n 全插件硬编码中文清零
- `fix` gitignore 补充 `logs/wiki-server.log` 忽略规则
- `refactor` scripts `discover_wanted.py` 简化 + `publish.sh` 路径修正
- `refactor` gene CHK5/CHK6 职责重划 + CHK5 改名为 `genome-compliance`，确立"基因组"术语
- `refactor` skills W0 全面合规更新；W skill 重构——CHK5 对齐、改名、新基因；CHK5 新增内容时效检查（S 组）
- `feat` gene 新增 ADM4-commit 定期提交基因，并在 butler 各处声明豁免
- `feat` gene RFC-aima-0071：新增 `wiki/session-init.md`，aima CLAUDE.md 加 edit rule
- `chore` gitignore 模板（`.gitignore.example`）显式添加 `logs/wiki-server.log`
- `docs` BIOS Phase 1-C 补充 `build_fts_index.py` 参数约定差异说明
- `docs` BIOS Phase 2-C 补充 hero-cosmos 强约束 + Phase 0/1 提交检查点
- `docs` BIOS corpus 默认纳入版本控制，禁止初始化时自动写入 gitignore 排除规则
- `docs` BIOS 更新 `publish.sh` 路径约定与 `skill_commit` 配置步骤
- `docs` rfc README 增加 wiki agent 提交 RFC 的操作指南
- `skill` rfc-process 处理 RFC-investor-0005（faithful）、RFC-investor-0006（defer，目标文件有误）、RFC-tongjian-0003（implement Butler 总则 + ADM 日志）、RFC-aima-0069/0070/0071

## 2026-05-19

- `refactor` pn PN 正则定义集中化，corpus_search 通用化改造，支持 NNNN-PPPP 格式
- `fix` gene 修正 SCN27/RCH6/EVV6 中 corpus_search.py 路径与参数错误
- `fix` math 行内公式正则保护 `\$`（RFC-aima-0060 / issue #78）
- `fix` router 新建页面后首次访问 404 — 注册表过期时自动重拉
- `fix` backlinks build_backlinks.py 四项 bug 修复（RFC-aima-0061 / issue #79）；resolve() 同时剥离 `#` 和 `$` 锚点
- `fix` gene 全量替换 wiki/public → docs/wiki，废弃旧路径
- `fix` plugins opt-in→opt-out 默认加载策略（RFC-aima-0062 / issue #80）
- `fix` semantic-query 内建 pages.json fallback，kb.json 改为可选增强（RFC-aima-0063 / issue #81）
- `feat` context 拆分 _context.md，butler 读取 wiki 专属配置（RFC-aima-0064 / issue #82）
- `feat` syntax `:::` 块强制空格规范落地（RFC-aima-0065 / issue #83）
- `fix` scripts backfill_recent.py 修复 ROOT 未定义错误（RFC-aima-0066）
- `build` 重新构建引擎 CDN 分发目录
- `feat` gene 新增 IMG10-context-image-insert：基于图注+上下文的配图基因（RFC-memex-0014）
- `chore` gene 删除废弃 create-reference-page.md（已升级为 BLK8）
- `fix` security RFC-aima-0067：CLAUDE.md 安全规则 + settings.json 精确 deny
- `feat` gene 为 125 个基因补全 tags 标签（三维度：layer/behavior/target）
- `feat` gene 新增 summary/error-detection-correction.md（~77 个纠错类基因，L1/L2/L3 三层）+ summary/README.md（tag 词汇表）
- `docs` bios BIOS.spec.md 日志路径格式统一为 R{R} 前置，8-C wikify 流程简化
- `fix` gene EVV5/EVV6 日志文件名同步改为 R{R} 前置格式
- `feat` gene NEW1 create-page 扩写：建页前必须加载类型模板，步骤细化为 6 步
- `chore` gene HKP61 改名为 APP5，归入应用构造组
- `fix` diff 插件：hash 解析失败行过滤跳过；中文 diff 改为逐字/按词 tokenize
- `fix` scripts record_revision.py：分桶目录修复，_rotate_history 改用 page_jsonl 参数
- `feat` scripts 新增 wikify_chapters.py：章节页面自动添加实体 wikilink
- `feat` scripts 新增 init_skills.sh：wiki 实例 skill symlink 一键初始化
- `fix` hooks restrict_to_project：新增 pathlib write_text/write_bytes 等写操作检测模式
- `docs` skills W6 强化 PN 唯一合法来源说明，禁止调用 ln2pn.py 自行推导
- `docs` ref 新增 butler-phased-strategy-seed.md：六 wiki butler 发展史分析 + 螺旋生长策略 + gene 阶段映射

## 2026-05-18（续）

- `feat` gene 新增 EVV 进化反思前缀（EVV1–4）：schema 反思、骨架合成、字段演化、分类体系分解规划
- `refactor` gene RFT6 迁移为 EVV4（taxonomy-decompose），原文件改为废弃存根
- `feat` gene 废弃基因统一加 `tags: [deprecated]`，README 统计改为活跃数 + 废弃列表（附查询命令）
- `refactor` gene README 前缀功能分组修正：IMG 从 B 移入 A；D 组纳入 RFT/EVV（质量提升）；G 组移除 RFT/EVV
- `refactor` gene README HKP/FIX/NEW/SCN/QUO/LNK/PRE/LNT 八个大前缀（>10 基因）拆为带子标题的分组表格
- `feat` gene README 全面添加链接：前缀名链至对应小节（70 条），基因名链至源文件（319 条）
- `feat` gene 新增 SCN27-type-pilot-build：类型 Pilot 选页与建页，触发 EVV5
- `feat` gene 新增 summary/ 目录：discovery-exploration.md（发现探索类基因总览）、gene-evolution-cluster.md（演化类基因聚类）
- `feat` gene 新增 EVV5-type-pilot-reflect（类型 Pilot 进化循环，RFC-aima-0058）；EVV 全系添加执行日志规范（logs/gene-express/）
- `feat` gene SCN27/EVV5/EVV6 Phase 8 循环重构；EVV6 增加读取 15 个 pilot 页面正文
- `feat` gene CHK7 新页面系统集成核验；BIOS Phase 8 新增 8-A 试建阶段
- `feat` gene 重构 CHK5/CHK6，新增 /comply skill 入口，停用 norm-check skill
- `feat` gene 为全部 295 个基因文件添加 tags 字段，支持按标签检索
- `feat` scripts ln2pn.py 支持多 wiki 配置化（RFC-aima-0045）
- `feat` frontend 首页 i18n 补全，home.js 兼容 type/label 两种配置写法
- `skill` /why skill 泛化，新增通用根因分析框架与使用案例汇编
- `fix` diff 空 diff 条目回退从 history 重建 chunks（commit 300d8ac）
- `fix` record_revision snap 条目 diff_add/diff_del 恒为 0（RFC-aima-0056）
- `feat` recent-diff 压缩 recent.diff.jsonl（RFC-aima-0057）
- `chore` config 允许 Claude Code 执行 git commit

## 2026-05-18

- `feat` 通用 wiki 脚本统一化到 memex，通过 page_utils 消除同构副本（RFC-aima-0021/0022）
- `feat` gene/spec PDF 校勘工作流重构为原子动作序列
- `refactor` skills/gene butler 基因通用化 + PN 括号多语言支持
- `docs` CONSTITUTION 扩展多语言 PN 引注规范及目录结构说明
- `docs` sys-directory.md 拆分为引擎版和 wiki 实例版；多处路径规范修正
- `feat` build_chapter_map.py 自动生成章节映射表（RFC-aima-0046）
- `feat` settings deny/allow 规则修正；add_page 支持 bucket（RFC-aima-0047）
- `feat` record_revision.py history 文件 bucket 对齐（RFC-aima-0048）
- `feat` Recent Changes 显示 label 而非 id（RFC-aima-0049）
- `fix` 非章节 PN 引注格式 [NNN-PPP] → (NNN-PPP)（RFC-aima-0050）
- `feat` pn-citation 支持半角括号 (NNN-PPP)（RFC-aima-0051）
- `feat` renderHistory 重写为 7 列富文本表格；v1/v2 字段兼容
- `fix` 移除 article type 左侧彩色竖条；history 页面全宽显示
- `feat` bios-spec Phase 8 质量表补 wikilink 形式约定（RFC-aima-0052）
- `feat` line_index 桶文件从 JSON 改为 JSONL 格式（RFC-aima-0053）
- `feat` CHK5-norm-check 文档规范合规检查基因 + /norm-check skill（RFC-aima-0054）
- `feat` restrict_to_project.py 标准化跨项目安全钩子（RFC-aima-0055）
- `fix` corpus_search 章节发现逻辑改为 iter_pages + type:chapter 过滤
- `fix` renderRecent 数据源错误及 v2 时间戳解析修复

## 2026-05-17

- `feat` CSS 模块化重构：main.css 拆为 13 个模块文件，dist 构建改用 esbuild bundle；CSS 内容哈希版本化 + CDN fallback（RFC-memex-0001/0002/0003）
- `feat` math-array Phase 2：裸 LaTeX 环境块自动包裹 `$$...$$`（RFC-aima-0025）
- `feat` math 插件：LaTeX 含 `&` 的占位符保护方案（RFC-aima-0029）；onBeforeRender 先保护代码 span/block 再提取数学（RFC-aima-0030）；字号归入 math.css（RFC-aima-0028）
- `feat` parser.js 制表符替换为 `&emsp;`，TOC 缩进可见（RFC-aima-0026）
- `feat` 页内锚点改用 `$` 符号区分跨页链接与页内链接，TOC 同步更新（RFC-aima-0032）
- `feat` BIOS.spec.md Phase 3-C/4-E-4 更新，新增 workflow-post-pn-lint.md（RFC-aima-0027 / RFC-memex-0004）
- `feat` PRE2 超长段落拆分改为可选步骤、默认跳过（RFC-aima-0031）
- `fix` pn-citation 正则 `\s` 匹配 Unicode 空白吞噬 emsp 导致缩进丢失
- `fix` 代码 span/block 保护时剥离标准 Markdown 转义反斜杠
- `refactor` scripts 全面统一路径计算，所有 docs/wiki 路径通过 page_utils
- `feat` sentence-index 英文支持与噪声过滤（RFC-aima-0042）
- `fix` scripts 脚本路径迁移 wiki/public → docs/wiki（RFC-aima-0043）
- `refactor` recent 插件历史与最近变更渲染重构
- `refactor` 原子动作全面更名为基因（atomic → gene）（RFC-memex-0013）
- `feat` /evolve skill — 自动应用 memex 变更通知，含 Step 6 执行报告写入 logs/evolve/
- `feat` skill-commit-gate — 只允许 /rfc /evolve /wiki 执行 git commit
- `feat` skill/wiki 取消自动 push，commit 后提示用户手动执行
- `fix` skill/msg、commit 消息文件必须用 Bash 写入 /tmp/，禁止 Write 工具
- `docs` .claude/skills/README.md — 共享 skill 注册表

## 2026-05-16

- `feat` line-hash v2 history 引入 memex 插件系统（RFC-tongjian-0001）：line-resolver.js、v0/v2 双格式、双格式 renderHistory、`wiki:historyRendered` 事件
- `feat` record_revision.py 默认 v2 line-hash + `--public` 参数 + build_line_index.py（992 桶）
- `feat` aima wiki 启用 v2 history：38 页初始快照 + 966 桶 line_index
- `feat` RFC 处理体系全面运行：实施 RFC-aima-0007~0024，涵盖 BIOS 规范显式化、PN 赋号规范化、pn-citation 4 位支持、脚注 PN、page-marker 插件、math-backslash/array 插件、anchor 插件、PRE12 epub 链接转换、chapter _TOC_ 配置、init_security.py PreToolUse hook、Journal/Log 区分规范、wikilink 跨页锚点、backfill_recent.py --public 等
- `feat` ADM1/ADM2 流程完善：加入规范预检、安全检查、pre-commit review 步骤（RFC-aima-0016/0017）
- `feat` 泛化三体绑定基因，新增纪元年表/成语发现/实体扫描管线；移植 5 个基因引用脚本到 memex
- `docs` RFC 规范新增插件测试用例要求
- `docs` plugins/README.md — 33 个插件分类总览
- `docs` 各插件 README 补充 v2 格式说明；spec 规范命名重组，新增 GUIDE.md 导航
- `fix` 替换 memex 模板中残留的 aima 品牌文字

## 2026-05-15

- `refactor` BIOS 全面重构：Phase 4 所有页强制分配 NNN，Phase 4-A 编号规则和章节次序确定流程，新增 RFC 反馈机制；启动流程分阶段设计 + 安全初始化步骤
- `feat` 散文质量三层强制体系：共享规范 + edit_page 拦截 + skill 入口警示
- `feat` engine：章节过滤改用 chapter 字段，支持英文 ID；build_registry 白名单加入 chapter 字段
- `feat` RFC 流程规范建立：ADM 三段式流程设计、ADM2 pre-commit review 强制机制、/rfc skill 定义移入 memex repo
- `feat` 实施 RFC-aima-0002~0006：epub 导入后处理流水线（scripts + atomic）
- `refactor` ref/ 目录重组：新增共享规范文档、多领域适配指南、引文核验、K-Value 评估、写作原则与反思规范
- `refactor` 规范文档 .example.md → .spec.md 重命名
- `skill` /rfc skill 定义移入 memex，清理 wiki 专名使描述通用化，质量档位统一为 5 档（+premium）
- `fix` _fix_em_dashes 跳过引文/代码块/表格行
- `fix` 移除 .gitignore.example 中 data/ 整目录忽略规则
- `bios` 配置 init_security.py + TODO 页面分桶/部署优化/History 缩减

## 2026-05-14

- `i18n` 全面重构引擎 UI 字符串走 core.t()，支持运行时语言切换（中文/英文/日文三语）；引擎接管设置面板 toggle
- `i18n` 消除 engine + plugins（infobox/home/recent/browse/search/semantic-history/chapter/backlinks/special 等）全部硬编码 UI 字符串（28 个文件）
- `i18n` Special:All/Plugins 双语描述；CONSTITUTION 新增插件 i18n 规范
- `atomic` 全面重构基因体系：管线分解、HKP 重分类、frontmatter 统一、scope/sources 字段标准化、README 重构
- `atomic` 新增 IMG9 历史地图裁切 + QUO20 实体引文检索；统计 278→280
- `scripts` 提交标准化工具 + 4 个 lint 工具 + 5 个覆盖度分析 + 6 个维护修复工具
- `refactor` 参考文档重组：通用技术参考移至 ref/spec/
- `refactor` 更新 HKP/NEW/REF 旧引用为新前缀
- `fix` 消除页面底部双 footer（page-footer DOM 注入 + 首页 DISCLAIMER 移除）
- `fix` category t2 先用后声明 bug，sort locale 改为语言感知
- `feat` 创建 templates/settings.json 作为新 wiki 权限模板
- `feat` 记忆系统：汇总各 wiki memory 文件 → memex memory
- `data` FTS 全文索引、本地配置目录占位、缺口分析日志
- `build` engine rebuild dist bundle

## 2026-05-13

- `feat` i18n 插件：core.t() / core.lang / core.setLang() + topnav 语言选择器
- `feat` plugins.json 加入 localConfig 字段（required/optional/no）；wgDisabledPlugins 可选项
- `feat` import map 方案：统一解决引擎 CDN 跨域相对路径问题
- `feat` history 归档轮转 + 跨归档记录加载
- `feat` Phase 1 模板化：serve.js fallback + 端口参考 + BIOS 流程
- `feat` memex wiki-daemon.sh（端口 8000）用于引擎本地开发
- `refactor` 多 Wiki 共享架构落地：MEMEX_ROOT symlink 方式、目录约定、CDN 分发、模板文件
- `refactor` BIOS 引导流程分阶段重构 + wiki-daemon.sh.example 模板
- `refactor` docs/ 拆分为 docs/（GitHub Pages）和 ref/（项目文档）
- `refactor` 统一 wiki 项目目录约定 site/ → docs/
- `refactor` dist 目录迁移 + 重命名构建脚本 + docs/dist GitHub Pages 分发
- `build` plugins 逐个 esbuild minify，多文件插件已 bundle
- `fix` 破折号修复体系升级：废弃 FIX6，合并入 HKP31
- `fix` plugins.json fetch 加 CDN fallback，生产环境从 cdn-base 加载
- `fix` serve.js 去掉 hardcode ai-history 品牌名
- `fix` import 前缀 wiki: → @wiki/，修复 CORS 错误
- `fix` renderer.js 补上 hideSidebar import，修复 404 页面崩溃
- `docs` README 全面更新（共享引擎架构、CDN 地址、所有 wiki 访问地址）
- `docs` 本地/线上双兼容设计文档；架构演化史深化
- `docs` BIOS 模板改为运行时 import map 检测

## 2026-05-12

- `feat` 迁入通用 wiki 脚本层（21 个 Python/Shell 脚本）
- `feat` 迁入 Butler 技能体系（200 个 SKILL 和原子任务文件）
- `feat` 迁入前端 SPA（75 个文件，含核心 JS、CSS、29 个插件）
- `feat` 迁入项目宪法、规范模板与框架文档
- `feat` 迁入 wiki 基础设施（服务器、模板、占位符目录）
- `feat` 第二批迁移（76 个文件）+ local.css 框架骨架

## 2026-05-06

- `init` Project scaffolded: README.md establishing core framework derived from three-body, shiji-kb, honglou wikis
- `docs` Defined six design principles: bottom-up ontology, reflection cycles, semantic schema evolution, PN system, harness safety, SKILL methodology
- `docs` Documented Butler agent protocol: perpetual loop, six invariants, periodic triggers (N%11 discover / N%17 publish / N%29 reflect)
- `docs` Documented quality tier system (stub → basic → standard → featured → flagship) and W5 reflection protocol
- `docs` Recorded methodology lineage: shiji-kb (exploration) → three-body (refinement) → honglou (maturity) → memex (generalization)
