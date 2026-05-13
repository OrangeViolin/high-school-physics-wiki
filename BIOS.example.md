# {{Wiki Name}} — 启动流程 (BIOS)

> 阅读顺序：
> 1. `$MEMEX_ROOT/CONSTITUTION.md` — 宪法
> 2. `LAW.md` — 本地法律
> 3. 本文档 — 启动引导

---

## Phase 0：基础文件

- [ ] 从 `$MEMEX_ROOT/README.example.md` 复制并编辑 `README.md`
- [ ] 从 `$MEMEX_ROOT/CHANGELOG.example.md` 复制并编辑 `CHANGELOG.md`
- [ ] 从 `$MEMEX_ROOT/.gitignore.example` 复制 `.gitignore`
- [ ] 创建 `LAW.md`
- [ ] 目录结构（corpus/ docs/ ref/ logs/ data/ local/ 等）
- [ ] 共享 skills 链接（butler, enrich, wiki）
- [ ] docs submodule 初始化

## Phase 1：引擎搭建

> **目标**：Phase 1 结束后，执行 `./wiki-daemon.sh start` 即可在浏览器打开一个可用的空 Wiki。
> 本地 **不新增任何引擎代码**，所有 JS/CSS 由 serve.js 从 `$MEMEX_ROOT/wiki/public/` 回退提供。

### 1-A 确认本地调试端口

- [ ] 打开 `$MEMEX_ROOT/ref/common-ports.md`，查阅已占用端口和已分配 Wiki 端口表
- [ ] 根据 wiki 内容特点推荐一个有纪念意义的端口号，告知用户并等待确认
- [ ] 用户确认后，将 `端口 | Wiki名 | 理由` 追加到 `common-ports.md` 的「已分配」表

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
- [ ] 创建 `docs/wiki/index.html`，要点：
  - `<meta name="cdn-base" content="https://baojie.github.io/memex/dist">` 配置 CDN 基地址
  - 外部依赖（katex / markdown-it / js-yaml）直接从 jsDelivr 加载
  - **import map**（必须在所有 `type="module"` 之前）：
    ```html
    <!-- Import map：本地用 /plugins/（serve.js fallback），生产用 CDN -->
    <script>
    (function () {
      var local = location.hostname === 'localhost' || location.hostname === '127.0.0.1';
      var plugins = local ? '/plugins/' : 'https://baojie.github.io/memex/dist/plugins/';
      var map = '{"imports":{"@wiki/local/":"./local/","@wiki/plugins/":"' + plugins + '"}}';
      document.write('<script type="importmap">' + map + '<' + '/script>');
    }());
    </script>
    ```
  - 引擎样式：`<link href="css/main.css" onerror="降级至 cdn-base/css/main.css">`
  - 引擎脚本：`<script type="module" src="js/core.js" onerror="降级至 cdn-base/js/core.js">`
  - 本地开发：`css/main.css`、`js/core.js`、`plugins/` 均由 serve.js `--fallback` 从 `$MEMEX_ROOT/wiki/public/` 透明补足

### 1-C 适配 wiki-daemon.sh

- [ ] 从 `$MEMEX_ROOT/wiki-daemon.sh.example` 复制为 `wiki-daemon.sh`，修改：
  - `WIKI_NAME`：项目短名
  - `PORT`：上一步确认的端口号
  - `PUBLIC_DIR`：`docs/wiki`
  - 添加 `ENGINE_DIR="$MEMEX_ROOT/wiki/public"`
  - 启动命令改为 `node "$SERVE_SCRIPT" "$PUBLIC_DIR" "$PORT" --fallback "$ENGINE_DIR"`
- [ ] 更新 `README.md` 加入端口信息和启动方式

### 1-D 本地 JS 配置文件初始化

引擎插件通过 **静态 import** 或 **动态 import** 读取 `docs/wiki/local/` 下的配置，
缺失静态 import 文件会导致插件模块加载失败，页面卡在「载入中」。

**必须创建（被插件静态 import，缺失直接崩溃）：**

- [ ] `docs/wiki/local/LocalSettings.js`
  - 模板：`$MEMEX_ROOT/docs/dist/LocalSettings.js`
  - 必填：`wgSiteName`、`wgEnabledPlugins`、`wgDisabledPlugins`
- [ ] `docs/wiki/local/config/types.js`：`TYPE_LABELS`（词条类型 → 显示标签）
- [ ] `docs/wiki/local/config/hero.js`：`EYEBROW`、`TITLE`、`TAGLINE`、`DOC_TITLE`、`SEARCH_PLACEHOLDER`、`SEARCH_PLACEHOLDER_FTS`、`BOOK_META`
- [ ] `docs/wiki/local/config/home.js`：`CORE_FEATURED`、`PREFACE_IDS`、`APPENDIX_IDS`、`HOME_SECTIONS`、`SKIP_TYPES`、`DISCLAIMER`
- [ ] `docs/wiki/local/config/infobox.js`：`FIELD_LABELS`、`INFOBOX_SKIP`、`FIELD_GROUPS`
- [ ] `docs/wiki/local/config/variables.js`：`VARIABLES`

**插件动态配置（`{id}.config.js`）：**

每个插件在 `$MEMEX_ROOT/wiki/public/plugins.json` 中声明 `"localConfig"` 字段：
- `"required"` — 配置文件必须存在，否则插件实质上不工作；**在具体 wiki 的 BIOS 1-D 中列出并逐一创建**
- `"optional"` — 有合理默认值，需定制时再创建
- `"no"` — 不读取 localConfig，无需任何配置文件

**具体 wiki 的 BIOS 操作指示：**

> 执行以下命令查出当前所有 `required` 插件，在具体 wiki 的 BIOS.md 1-D 节逐一列出并创建 stub：
> ```bash
> node -e "
> const p = JSON.parse(require('fs').readFileSync('$MEMEX_ROOT/wiki/public/plugins.json'));
> p.plugins.filter(x => x.localConfig === 'required')
>   .forEach(x => console.log(x.id, '—', x.localConfigKeys?.join(', ')));
> "
> ```
> 对每个 `required` 插件，询问用户相关配置值，创建包含正确内容（非空）的 `.config.js` 文件。
> `optional` 插件按需创建，`no` 插件跳过。

> 命名约定：`{id}.config.js`，由引擎以 `import('../local/config/' + id + '.config.js')` 动态加载。

### 1-E 创建 About 页面

topnav 的「关于」链接指向 `#About`，若页面不存在则显示 404。
在 `docs/wiki/pages/About.md` 创建初始 About 页，让空 Wiki 开箱即用。

**询问用户以下信息后创建文件：**
- Wiki 主题一句话介绍
- 语料来源（书名 / 作者 / 版本 / 年份）
- 目标读者
- 版权 / 使用声明

**文件结构：**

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

> 此文件直接创建（`Write` 工具），无需经过 `add_page.py`——About 页是初始设置的一次性操作，不需要修订历史记录。

> ⚠️ **创建后必须重建注册表**：`./wiki-daemon.sh start` 会自动重建 `pages.json` + `pages.lite.json`。
> 这两个文件需要 commit 到 repo，线上静态部署才能找到页面。

### 1-F 验证

**本地验证：**
- [ ] 执行 `./wiki-daemon.sh start`，访问 `http://localhost:<PORT>`
- [ ] 确认页面正常渲染（空 Wiki，无报错）
- [ ] 点击 topnav「关于」，确认 About 页面正常显示
- [ ] 打开浏览器开发者工具 → Network，确认无非预期 404（`*.config.js` 的 404 正常，可忽略）

**提交内容（线上部署前必做）：**
- [ ] 确认 `docs/wiki/pages.json` 和 `pages.lite.json` 已包含所有页面
- [ ] commit 并 push `docs/wiki/` 目录（含 pages.json、pages.lite.json、pages/、local/、index.html）
- [ ] 等待 Cloudflare Pages 部署完成，访问线上 URL 验证 About 页面可正常打开

---

## Phase 2：环境验证

- [ ] `$MEMEX_ROOT` 已指向 `~/memex`
- [ ] `~/memex` symlink 有效
- [ ] Git 仓库已克隆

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
