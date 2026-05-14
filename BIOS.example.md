# {{Wiki Name}} — 启动流程 (BIOS)

> 阅读顺序：
> 1. `$MEMEX_ROOT/CONSTITUTION.md` — 宪法
> 2. `LAW.md` — 本地法律
> 3. 本文档 — 启动引导

---

## Phase 0：前置决策与基础文件

### 0-A 两个前置决策（其余步骤均依赖）

- [ ] **确认 WIKI_LANG**：询问用户此 Wiki 的默认界面语言（`zh` 中文 / `en` English）

  > ⚠️ **语言是强约束**，在此确认后必须贯穿所有后续步骤：
  > - `i18n.config.js` 的 `defaultLang`
  > - `types.js` 的类型标签
  > - `infobox.js` 的字段标签和分组名
  > - `hero.js` 的 TAGLINE、BOOK_META 文字
  > - `home.js` 的 HOME_SECTIONS 标签
  > - `About.md` 正文
  >
  > 以上文件中所有**用户可见字符串**都必须用选定语言书写。
  > UI 框架字符串（topnav 按钮、Special 页标题）由引擎 i18n 系统自动处理，无需手动翻译。

  确认后将 `WIKI_LANG=zh`（或 `en`）写入 `local/config.md`，butler / enrich 等 skill 后续直接读取，无需重问。

- [ ] **验证工具链**：
  - `$MEMEX_ROOT` 已指向 `~/memex`，symlink 有效
  - Git 仓库（主库 + site submodule，如有）均已正确克隆

### 0-B 基础文件

- [ ] 从 `$MEMEX_ROOT/README.example.md` 复制并编辑 `README.md`
- [ ] 从 `$MEMEX_ROOT/CHANGELOG.example.md` 复制并编辑 `CHANGELOG.md`
- [ ] 从 `$MEMEX_ROOT/.gitignore.example` 复制 `.gitignore`
- [ ] 创建 `LAW.md`
- [ ] 目录结构（corpus/ docs/ ref/ logs/ data/ local/ 等）
- [ ] 共享 skills 链接（butler, enrich, wiki）
- [ ] docs submodule 初始化

### 0-C 安全初始化（必做）

> ⚠️ **安全基线**：每个 wiki 的 `.claude/settings.json` 必须包含 memex 写入保护规则，
> 防止 Claude 在该 wiki 目录下工作时误写 `$MEMEX_ROOT`。此步骤不可跳过。

- [ ] **初始化 `.claude/settings.json`**（自动生成 deny 规则和常用 allow 规则）：
  ```bash
  python3 "$MEMEX_ROOT/wiki/scripts/init_security.py" .
  ```

- [ ] **检查生成的保护规则** — 确认 deny 列表中包含三条宽泛 memex 路径拦截：
  ```json
  "Bash(*$MEMEX_ROOT*)",
  "Bash(*~/memex*)",
  "Bash(*/home/baojie/work/knowledge/memex*)",
  ```
  这三条规则分别通过环境变量、`~/memex` symlink、完整物理路径匹配，
  **任何**引用 memex 路径的 Bash 命令都会被拒绝（包括 rm、cp、mv、重定向、git 等所有写操作）。

- [ ] **确认 allow 列表满足需求** — 当前已预置常用命令：
  - git status / log / diff / show
  - registry 构建、publish
  - butler 相关命令
  - memex 共享脚本调用（add_page / edit_page / wiki.sh）

  如有额外脚本需要调用，在此步骤补充到 `allow` 列表。**原则：尽量细化，只加真正需要的。**

- [ ] **⚠️ 承诺规则**：确认 CONSTITUTION.md §1.3 已生效——任何对 `$MEMEX_ROOT` 的直接写操作（Edit/Write 工具、shell 重定向、cp/rm/mv 等）在子 wiki 项目中绝对禁止。`.claude/settings.json` 的 deny 规则提供 Bash 层的技术保障，但 Edit/Write 工具层的保护依赖此宪法承诺。

---

## Phase 1：引擎接通

> **目标**：Phase 1 结束后，执行 `./wiki-daemon.sh start` 即可在浏览器打开一个可启动的 Wiki（页面可以空白或报错，但进程不崩溃）。
> 本地 **不新增任何引擎代码**，所有 JS/CSS 由 serve.js 从 `$MEMEX_ROOT/wiki/public/` 回退提供。
> 本 Phase 全为机械操作，无需用户输入内容决策。

### 1-A 确认本地调试端口

- [ ] 打开 `$MEMEX_ROOT/ref/spec/common-ports.md`，查阅已占用端口和已分配 Wiki 端口表
- [ ] 根据 wiki 内容特点推荐一个有纪念意义的端口号，告知用户并等待确认
- [ ] 用户确认后，将 `端口 | Wiki名 | 理由` 追加到 `ref/spec/common-ports.md` 的「已分配」表

### 1-B 建立 docs/ 结构

- [ ] 在 `docs/` 根目录创建 `index.html`，内容为重定向到 `wiki/`：
  ```html
  <!DOCTYPE html>
  <meta charset="UTF-8">
  <meta http-equiv="refresh" content="0; url=wiki/">
  <script>location.replace('wiki/');</script>
  ```
- [ ] 建立 `docs/wiki/` 目录，仅含内容目录（**不建 js/ css/**，引擎由服务器回退）：
  ```
  docs/wiki/
  ├── index.html     ← 主页面
  ├── pages/         ← wiki 页面（初始为空）
  ├── local/         ← 本地覆盖（可选）
  └── images/        ← 图片（可选）
  ```
- [ ] 创建 `docs/wiki/index.html`：
  - 从 `$MEMEX_ROOT/wiki/public/index.html.template` 复制，替换 `{{Wiki Name}}` 和 `{{Footer text}}`
  - **不要修改 import map 脚本**——它已正确处理本地/生产双环境
  - topnav 链接文字用 `data-i18n="key"` 标注，i18n 插件启动后自动替换
  - `lang` 属性（`<html lang="zh-CN">`）由 i18n 插件在运行时动态更新，无需手动改
  - 架构要点：`css/main.css`、`js/core.js`、`plugins/` 本地由 serve.js `--fallback` 透明提供；生产由 CDN 提供
  - **⚠️ Footer 只保留一个**：`page-footer` 等引擎插件会在运行时向 `<footer>` 内注入分类标签。不要在此 `index.html` 中额外添加第二个 `<footer>`，否则页面底部会出现双 footer。

### 1-C 适配 wiki-daemon.sh

- [ ] 从 `$MEMEX_ROOT/wiki-daemon.sh.example` 复制为 `wiki-daemon.sh`，修改：
  - `WIKI_NAME`：项目短名
  - `PORT`：上一步确认的端口号
  - `PUBLIC_DIR`：`docs/wiki`
  - 添加 `ENGINE_DIR="$MEMEX_ROOT/wiki/public"`
  - 启动命令改为 `node "$SERVE_SCRIPT" "$PUBLIC_DIR" "$PORT" --fallback "$ENGINE_DIR"`
- [ ] 更新 `README.md` 加入端口信息和启动方式

---

## Phase 2：Wiki 配置

> **目标**：Phase 2 结束后，空 Wiki 完整可用：页面正常渲染，About 页可访问，控制台无报错。
> 本 Phase 所有含用户可见字符串的文件，必须按 Phase 0-A 确认的 `WIKI_LANG` 书写（读取 `local/config.md`）。

### 2-A 本地 JS 配置文件初始化

引擎插件通过 **静态 import** 或 **动态 import** 读取 `docs/wiki/local/` 下的配置，
缺失静态 import 文件会导致插件模块加载失败，页面卡在「载入中」。

**必须创建（被插件静态 import，缺失直接崩溃）：**

- [ ] `docs/wiki/local/LocalSettings.js`
  - 模板：`$MEMEX_ROOT/docs/dist/LocalSettings.js`
  - 必填：`wgSiteName`、`wgEnabledPlugins`、`wgDisabledPlugins`

- [ ] `docs/wiki/local/config/i18n.config.js`

  ```js
  // WIKI_LANG = zh
  export const defaultLang = 'zh';
  ```
  ```js
  // WIKI_LANG = en
  export const defaultLang = 'en';
  ```

- [ ] `docs/wiki/local/config/types.js` — 词条类型显示标签（根据 LAW.md 中实际使用的类型调整）

  ```js
  // WIKI_LANG = zh
  export const TYPE_LABELS = {
    concept: '概念', person: '人物', event: '事件',
    organization: '机构', place: '地点', overview: '综述',
    chapter: '章节', list: '列表',
  };
  ```
  ```js
  // WIKI_LANG = en
  export const TYPE_LABELS = {
    concept: 'Concept', person: 'Person', event: 'Event',
    organization: 'Organization', place: 'Place', overview: 'Overview',
    chapter: 'Chapter', list: 'List',
  };
  ```

- [ ] `docs/wiki/local/config/infobox.js` — 信息框字段标签和分组

  ```js
  // WIKI_LANG = zh
  export const FIELD_LABELS = {
    label: '名称', description: '简述', born: '出生', died: '逝世',
    nationality: '国籍', affiliation: '所属机构', field: '研究领域',
    chapter: '相关章节',
  };
  export const INFOBOX_SKIP = new Set(['id', 'type', 'quality', 'tags', 'coords', 'aliases']);
  export const FIELD_GROUPS = [
    { label: '基本信息', fields: ['label', 'description', 'born', 'died', 'nationality'] },
    { label: '学术信息', fields: ['affiliation', 'field', 'chapter'] },
  ];
  ```
  ```js
  // WIKI_LANG = en
  export const FIELD_LABELS = {
    label: 'Name', description: 'Description', born: 'Born', died: 'Died',
    nationality: 'Nationality', affiliation: 'Affiliation', field: 'Field',
    chapter: 'Chapter(s)',
  };
  export const INFOBOX_SKIP = new Set(['id', 'type', 'quality', 'tags', 'coords', 'aliases']);
  export const FIELD_GROUPS = [
    { label: 'Overview', fields: ['label', 'description', 'born', 'died', 'nationality'] },
    { label: 'Academic', fields: ['affiliation', 'field', 'chapter'] },
  ];
  ```

- [ ] `docs/wiki/local/config/hero.js` — 首页英雄区文字（询问用户 Wiki 名称、副标题、书籍结构后填写）

  ```js
  // WIKI_LANG = zh
  export const EYEBROW   = '{{作者}} · {{版本}}';
  export const TITLE     = '{{Wiki 名称}}';
  export const TAGLINE   = '{{一句话介绍}}';
  export const DOC_TITLE = '{{Wiki 名称}} — {{一句话介绍}}';
  export const SEARCH_PLACEHOLDER     = '搜索词条…';
  export const SEARCH_PLACEHOLDER_FTS = '全文检索…';
  export const BOOK_META = [
    { label: '第一部分', subtitle: '第 1–N 章：…', min: 1, max: N },
  ];
  ```
  ```js
  // WIKI_LANG = en
  export const EYEBROW   = '{{Author}} · {{Edition}}';
  export const TITLE     = '{{Wiki Name}}';
  export const TAGLINE   = '{{One-line description}}';
  export const DOC_TITLE = '{{Wiki Name}} — {{One-line description}}';
  export const SEARCH_PLACEHOLDER     = 'Search entries…';
  export const SEARCH_PLACEHOLDER_FTS = 'Full-text search…';
  export const BOOK_META = [
    { label: 'Part I', subtitle: 'Ch. 1–N: …', min: 1, max: N },
  ];
  ```

- [ ] `docs/wiki/local/config/home.js` — 首页分区和免责声明

  ```js
  // WIKI_LANG = zh
  export const CORE_FEATURED = [];
  export const PREFACE_IDS   = [];
  export const APPENDIX_IDS  = [];
  export const HOME_SECTIONS = [
    { label: '核心概念', tag: null, type: 'concept', featuredOnly: false, limit: 8 },
    { label: '重要人物', tag: null, type: 'person',  featuredOnly: false, limit: 6 },
  ];
  export const SKIP_TYPES = new Set(['chapter', 'list', 'overview']);
  // ⚠️ DISCLAIMER 不再由引擎渲染（footer 已包含许可证文字）。
  //   保留导出仅用于兼容，新项目可删除或留空。
  ```
  ```js
  // WIKI_LANG = en
  export const CORE_FEATURED = [];
  export const PREFACE_IDS   = [];
  export const APPENDIX_IDS  = [];
  export const HOME_SECTIONS = [
    { label: 'Core Concepts', tag: null, type: 'concept', featuredOnly: false, limit: 8 },
    { label: 'Key People',    tag: null, type: 'person',  featuredOnly: false, limit: 6 },
  ];
  export const SKIP_TYPES = new Set(['chapter', 'list', 'overview']);
  // ⚠️ DISCLAIMER is no longer rendered by the engine (the <footer> already contains license info).
  //    Kept as export only for compatibility; new projects may delete or leave empty.
  ```

- [ ] `docs/wiki/local/config/variables.js`：`VARIABLES`（无语言限制，按需填写）

**插件动态配置（`{id}.config.js`）：**

每个插件在 `$MEMEX_ROOT/wiki/public/plugins.json` 中声明 `"localConfig"` 字段：
- `"required"` — 配置文件必须存在，否则插件实质上不工作；**在具体 wiki 的 BIOS 2-A 中列出并逐一创建**
- `"optional"` — 有合理默认值，需定制时再创建
- `"no"` — 不读取 localConfig，无需任何配置文件

**具体 wiki 的 BIOS 操作指示：**

> 执行以下命令查出当前所有 `required` 插件，在具体 wiki 的 BIOS.md 2-A 节逐一列出并创建 stub：
> ```bash
> node -e "
> const p = JSON.parse(require('fs').readFileSync('$MEMEX_ROOT/wiki/public/plugins.json'));
> p.plugins.filter(x => x.localConfig === 'required')
>   .forEach(x => console.log(x.id, '—', x.localConfigKeys?.join(', ')));
> "
> ```
> 对每个 `required` 插件，询问用户相关配置值，**按 `WIKI_LANG` 填写可见字符串**，创建包含正确内容（非空）的 `.config.js` 文件。
> `optional` 插件按需创建，`no` 插件跳过。

> 命名约定：`{id}.config.js`，由引擎以 `import('../local/config/' + id + '.config.js')` 动态加载。

### 2-B 创建 About 页面

topnav 的「关于/About」链接指向 `#About`，若页面不存在则显示 404。
在 `docs/wiki/pages/About.md` 创建初始 About 页，让空 Wiki 开箱即用。

**询问用户以下信息后创建文件（语言必须与 `WIKI_LANG` 一致）：**
- Wiki 主题一句话介绍
- 语料来源（书名 / 作者 / 版本 / 年份）
- 目标读者
- 版权 / 使用声明

**WIKI_LANG = zh：**

```markdown
---
id: About
type: overview
label: 关于本 Wiki
aliases: [关于, About]
description: 一句话介绍
---

# 关于本 Wiki

## 语料来源
…

## 使用说明
…

## 版权声明
…
```

**WIKI_LANG = en：**

```markdown
---
id: About
type: overview
label: About This Wiki
aliases: [About, 关于]
description: One-line description
---

# About This Wiki

## Source Material
…

## Usage Notes
…

## Copyright & Attribution
…
```

> 此文件直接创建（`Write` 工具），无需经过 `add_page.py`——About 页是初始设置的一次性操作，不需要修订历史记录。

> ⚠️ **创建后必须重建注册表**：`./wiki-daemon.sh start` 会自动重建 `pages.json` + `pages.lite.json`。
> 这两个文件需要 commit 到 repo，线上静态部署才能找到页面。

### 2-C Hero 视觉设计

> **目标**：为首页设计一个有主题感的背景视觉（Canvas 动画 / SVG / 静态图），体现 Wiki 的内容特色。
> 静态文字已在 2-A 的 `hero.js` 中完成；本步骤实现 `hero.config.js` 的动态部分。

- [ ] 思考 Wiki 主题适合什么视觉隐喻（粒子网络 / 搜索树 / 星空 / 纯色渐变……）
- [ ] 在具体 wiki 工作区执行 `/boot`，由 boot skill 主导设计与实现
- [ ] 实现 `docs/wiki/local/config/hero.config.js`：

  ```js
  // buildHeroBackground() → 返回背景区 HTML 字符串（canvas / img / svg / ''）
  // startHeroAnimation(setStop) → 启动动画，调用 setStop(fn) 注册清理函数
  export function buildHeroBackground() { … }
  export function startHeroAnimation(setStop) { … }
  ```

- [ ] 本地验证：`./wiki-daemon.sh start`，首页背景正常渲染，动画无报错
- [ ] commit `docs/wiki/local/config/hero.config.js`

### 2-D 验证

**本地验证：**
- [ ] 执行 `./wiki-daemon.sh start`，访问 `http://localhost:<PORT>`
- [ ] 确认页面正常渲染（空 Wiki，无报错）
- [ ] 点击 topnav「关于/About」，确认 About 页面正常显示
- [ ] 打开浏览器开发者工具 → Network，确认无非预期 404（`*.config.js` 的 404 正常，可忽略）

**提交内容（线上部署前必做）：**
- [ ] 确认 `docs/wiki/pages.json` 和 `pages.lite.json` 已包含所有页面
- [ ] commit 并 push `docs/wiki/` 目录（含 pages.json、pages.lite.json、pages/、local/、index.html）
- [ ] 等待 Cloudflare Pages 部署完成，访问线上 URL 验证 About 页面可正常打开

---

## Phase 3：语料导入

- [ ] 原文语料放入 `corpus/raw/`
- [ ] 运行导入脚本生成章节页面

## Phase 4：首批页面

- [ ] 运行 discover 扫描语料，生成 wanted list
- [ ] 创建首批 stub 页面
- [ ] 验证本地预览

## Phase 5：持续建设

进入 butler 循环：

```
/butler --instance explorer  --focus discover
/butler --instance creator   --focus create
/butler --instance enricher  --focus enrich
/butler --instance publisher --focus publish
```

---

*完成后勾选上面的 checkbox，逐 phase 推进。*
