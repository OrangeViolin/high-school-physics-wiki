# Memex 文档导航

项目文档入口汇总。更新于 2026-06-01。

---

## 快速开始：用 Memex 创建新 Wiki

1. **获取 Memex** — 将本仓库克隆到 `~/memex`，或建立符号链接：

   ```bash
   git clone git@github.com:baojie/memex.git ~/memex
   ```

2. **初始化 Skills** — 把 Memex 的 AI 技能链接到 Claude Code：

   ```bash
   cd ~/memex

   # 全局安装（本机所有 Claude Code 项目均可使用 memex 命令）
   bash wiki/scripts/init_skills.sh

   # 或按项目安装（仅当前项目可访问 memex 命令）
   bash wiki/scripts/init_skills.sh --project .
   ```

   这会将 `.claude/skills/` 下的所有技能链接到对应的 skill 目录，确保 `/egg`、`/boot`、`/grow` 等命令可用。

   > **全局 vs 项目安装**：全局安装（`~/.claude/skills`）一次完成，所有项目均可使用 memex 命令；项目安装仅限当前项目，适合不希望在非 memex 项目命令面板看到这些命令的场景。

3. **准备语料** — 创建一个新的空 Git 仓库，将你要处理的书放入 `corpus/raw/`：

   ```bash
   mkdir -p my-wiki/corpus/raw
   cd my-wiki
   git init
   # 将源文件（txt/md/epub 等）放入 corpus/raw/
   ```

4. **启动流水线** — 在 Claude Code 中依次运行：

   ```
   /egg           # 孵化：空仓库 → 接入 boot 流程
   /boot --auto   # 出生：逐 Phase 自动执行 BIRTH 流程（引擎→配置→语料→章节→PN→数据→类型→管家→Pilot→复盘）
   /grow --auto   # 增长：螺旋推进知识图谱与常态化建设
   /butler        # 永续：管家 Agent 自动持续改进 Wiki（内容创建、链接修复、质量提升）
   ```

   完成后，你将拥有一个带引擎、PN 引用体系、管家 Agent 的自构建 Wiki。`/butler` 会永续运行：从队列选取任务 → 执行 → 自评 → 记账，无需逐轮确认。每 11 轮自动发现新词条，每 17 轮自动 commit。

   Butler 默认扮演 5 个角色，自动轮换：

   | 角色 | 职责 | 启动参数 |
   |------|------|---------|
   | **创建者** (Creator) | 从语料提取信息创建新词条 | `--focus create` |
   | **丰富者** (Enricher) | 扩充已有页面的内容与引注 | `--focus enrich` |
   | **发现者** (Discoverer) | 扫描 broken link，发现待建实体缺口 | `--focus discover` |
   | **内务整理者** (Housekeeper) | 质量检查、链接修复、别名补全 | `--focus housekeeping` |
   | **发布者** (Publisher) | 定期 git commit，打包变更 | `--focus publish` |

   不带参数时 5 个角色全部启用；也可用 `--focus <角色>` 指定单一角色，如 `/butler --focus create` 只做创建任务。

5. **保持持续运行** — 用 `/loop 1m continue` 让 Claude Code 不间断地驱动整个流水线：

   ```
   /loop 1m continue
   ```

   这条命令让 Claude 每 1 分钟自我唤醒，自动推进当前阶段的后续步骤。配合 `/butler` 的永续循环，可以实现 Wiki 的**无人值守持续建设**——你只需偶尔回来检查进度，或通过前端浏览最新内容。

   > **技巧**：`/loop 1m continue` 在 `/boot --auto`、`/grow --auto`、`/butler` 三个阶段都适用。它让 Claude 在完成任务后不退出，而是自动继续下一轮，非常适合长时间运行的建设任务。

5. **本地预览** — 启动 Wiki 守护进程（后台运行，自动重建索引）：

   ```bash
   ./wiki-daemon.sh start            # 启动（使用 BIRTH 阶段配置的端口）
   ./wiki-daemon.sh start 5800       # 或指定端口
   ./wiki-daemon.sh stop             # 停止
   ./wiki-daemon.sh restart          # 重启
   ./wiki-daemon.sh status           # 查看状态
   ./wiki-daemon.sh log              # 实时查看日志
   ```

   `wiki-daemon.sh` 由 `/boot` 在 Phase 1-C 自动生成（从 `$MEMEX_ROOT/wiki-daemon.sh.example` 实例化）。以守护进程方式运行，启动后访问 `http://localhost:<端口>` 即可浏览。端口建议用该项目对应书籍的成书/奠基年份。

---

---

## 项目总览

| 文件 | 说明 |
|------|------|
| [EGG.spec.md](EGG.spec.md) | **机器入口**：新 Wiki 孵化引导——从空仓库到接入 boot 流程 |
| [README.md](README.md) | 项目介绍：架构设计、Butler 系统、质量体系、方法论谱系 |
| [CONSTITUTION.md](CONSTITUTION.md) | 跨 Wiki 铁律：append-only、PN 引文、git 安全、脚本操作等不可违背约定 |
| [BIRTH.spec.md](BIRTH.spec.md) | 新 Wiki 启动流程（Phase 0–10）：从建库到 Butler 常态化的完整清单 |
| [CLAUDE.md](CLAUDE.md) | Claude 行为规则：项目级约定，CONSTITUTION.md 之下 |
| [rules.md](rules.md) | 累积规则库：Butler W5 反思周期沉淀的操作规则 |
| [TODO.md](TODO.md) | 待办事项 |

---

## 技术规范（ref/spec/）

→ **[ref/spec/README.md](ref/spec/README.md)**（26 篇规范，更新于 2026-05-16）

按前缀分类：

| 前缀 | 内容 | 数量 |
|------|------|------|
| `meta-` | 框架总览、RFC 流程、Skill 工程化标准 | 3 |
| `sys-` | 目录结构、双环境设计、端口分配 | 3 |
| `data-` | Purple Numbers、PN 操作、页面分片、K-Value、History 压缩 | 6 |
| `content-` | 古籍文本结构、实体标注、多领域适配、i18n | 4 |
| `quality-` | 质量分级、散文规范、写作原则、引文核验 | 4 |
| `workflow-` | 书→Wiki 全流程、PDF 转换、各类词条建设 | 6 |

---

## Skills（.claude/skills/）

→ **[skills/README.md](skills/README.md)**

### 用户命令

| 命令 | 目录 | 说明 |
|------|------|------|
| `/egg` | `skills/egg/` | **孵化**：新 Wiki 从零到接入 boot 流程 |
| `/boot` | `skills/boot/` | **出生**：执行 BIRTH.md，逐 Phase 建设 |
| `/comply` | `skills/comply/` | **合规**：语义检查（过时/逻辑/违宪） |
| `/butler` | `skills/butler/` | 永续构建 loop |
| `/wiki` | `skills/wiki/` | 发布：重建注册表 → commit → push |
| `/grow` | `skills/grow/` | **增长**：推进 GROW 增长流程 |
| `/enrich PAGE` | `skills/enrich/` | 升级单页质量档 |
| `/editor` | `skills/editor/` | 编委审稿：检查 butler 近期违规 |
| `/daily` | `skills/daily/` | 补写缺失的每日工作日志 |
| `/msg` | `skills/msg/` | 从 staged diff 生成 commit 消息 |
| `/commit` | `skills/commit/` | 按主题分组提交所有变更 |
| `/why` | `skills/why/` | 诊断和修复 bug |
| `/serendipity` | `skills/serendipity/` | 随机抽页 → 网搜 → 补缺口 |
| `/chapter-scan` | `skills/chapter-scan/` | 逐章扫描缺失词条 |
| `/rfc RFC路径` | `skills/rfc/` | RFC 转 GitHub Issue |

---

## 如何提交 RFC

Memex 的共享组件（脚本、插件、基因）发现问题时，各 Wiki 的 agent 应提交 RFC 而非直接修改 memex 文件。流程如下：

1. **写 RFC 文件** — 在自己 Wiki 的 `ref/rfc/` 下创建 `rfc-<wiki>-<NNNN>-<slug>.md`，使用标准模板（含 Problem / Root cause / Proposed change / Alternatives 四节）
2. **提交 Issue** — 运行 `/rfc ref/rfc/rfc-<wiki>-<NNNN>-<slug>.md`，自动在 `baojie/memex` 创建 GitHub issue
3. **等待 ADM 处理** — memex 的 `/rfc-process` 自动执行 ADM1（五维评分）→ ADM2（实施）→ ADM3（review），无需手动干预

> 完整流程和注意事项见 `logs/rfc/README.md`。全部 RFC 日志索引（262 条）见 `logs/rfc/INDEX.md`，按功能模块分组。

适用场景：共享脚本 bug、基因定义缺陷、模板文件错误、插件功能缺失。**自己 Wiki 内部的内容建设不需要 RFC**。

### 基因库

| 类别 | 数量 |
|------|------|
| general | 189 |
| classical-chinese | 64 |
| literary-fiction | 16 |
| academic-text | 11 |
| sci-fi | 4 |
| memex-admin | 3 |

---

## 插件（wiki/public/plugins/）

每个插件均有独立 README。共 30 个插件，`plugins.json` 声明各插件的 `localConfig` 要求。

| 插件 | 说明 |
|------|------|
| [autolink](wiki/public/plugins/autolink/README.md) | 自动识别实体名称并转为 wikilink |
| [backlinks](wiki/public/plugins/backlinks/README.md) | 反向链接面板 |
| [bold-terms](wiki/public/plugins/bold-terms/README.md) | 首次出现的关键词加粗 |
| [browse](wiki/public/plugins/browse/README.md) | 词条浏览器 |
| [category](wiki/public/plugins/category/README.md) | 分类标签系统 |
| [chapter](wiki/public/plugins/chapter/README.md) | 章节页面支持 |
| [footnote](wiki/public/plugins/footnote/README.md) | 脚注渲染 |
| [geomap](wiki/public/plugins/geomap/README.md) | 地理地图插件 |
| [hero](wiki/public/plugins/hero/README.md) | 词条头图 |
| [infobox](wiki/public/plugins/infobox/README.md) | 信息框（类维基百科右侧卡片） |
| [math](wiki/public/plugins/math/README.md) | 数学公式渲染（KaTeX） |
| [page-footer](wiki/public/plugins/page-footer/README.md) | 页面底部信息 |
| [pn-citation](wiki/public/plugins/pn-citation/README.md) | PN 段落编号引文渲染 |
| [recent](wiki/public/plugins/recent/README.md) | 最近更新列表 |
| [route-map](wiki/public/plugins/route-map/README.md) | 路线地图 |
| [sealso](wiki/public/plugins/sealso/README.md) | "参见"关联词条 |
| [search](wiki/public/plugins/search/README.md) | 全文搜索 |
| [semantic-block](wiki/public/plugins/semantic-block/README.md) | 语义块标注 |
| [semantic-history](wiki/public/plugins/semantic-history/README.md) | 语义化修订历史 |
| [semantic-query](wiki/public/plugins/semantic-query/README.md) | 语义查询接口 |
| [sidebar](wiki/public/plugins/sidebar/README.md) | 侧边栏导航 |
| [source-view](wiki/public/plugins/source-view/README.md) | 原文语料查看器 |
| [toc](wiki/public/plugins/toc/README.md) | 目录（Table of Contents） |
| [variable](wiki/public/plugins/variable/README.md) | 模板变量替换 |
| [want-button](wiki/public/plugins/want-button/README.md) | 词条需求标记 |

---

## 参考资料（ref/）

| 文件 | 说明 |
|------|------|
| [ref/spec/README.md](ref/spec/README.md) | 技术规范目录（见上） |
| [ref/summary/技术架构演化.md](ref/summary/技术架构演化.md) | Wiki 技术架构演化史（基于 git 历史分析，2026-05-13） |
