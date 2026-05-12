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
- [ ] 目录结构（corpus/ site/ docs/ logs/ data/ local/ 等）
- [ ] 共享 skills 链接（butler, enrich, wiki）
- [ ] site submodule 初始化

## Phase 1：引擎搭建

> **目标**：Phase 1 结束后，执行 `./wiki-daemon.sh start` 即可在浏览器打开一个可用的空 Wiki。
> 本地 **不新增任何引擎代码**，所有 JS/CSS 由 serve.js 从 `$MEMEX_ROOT/wiki/public/` 回退提供。

### 1-A 确认本地调试端口

- [ ] 打开 `$MEMEX_ROOT/docs/common-ports.md`，查阅已占用端口和已分配 Wiki 端口表
- [ ] 根据 wiki 内容特点推荐一个有纪念意义的端口号，告知用户并等待确认
- [ ] 用户确认后，将 `端口 | Wiki名 | 理由` 追加到 `common-ports.md` 的「已分配」表

### 1-B 建立 site/ 结构

- [ ] 在 `site/` 根目录创建 `index.html`，内容为重定向到 `wiki/`：
  ```html
  <!DOCTYPE html>
  <meta charset="UTF-8">
  <meta http-equiv="refresh" content="0; url=wiki/">
  <script>location.replace('wiki/');</script>
  ```
- [ ] 建立 `site/wiki/` 目录，仅含内容目录（**不建 js/ css/**，引擎由服务器回退）：
  ```
  site/wiki/
  ├── index.html     ← 主页面
  ├── pages/         ← wiki 页面（初始为空）
  ├── local/         ← 本地覆盖（可选）
  └── images/        ← 图片（可选）
  ```
- [ ] 创建 `site/wiki/index.html`，要点：
  - `<meta name="cdn-base" content="...">` 配置 CDN 基地址（暂填占位符）
  - 外部依赖（katex / markdown-it / js-yaml）直接从 jsDelivr 加载
  - 引擎样式：`<link href="css/main.css" onerror="降级至 cdn-base/css/main.css">`
  - 引擎脚本：`<script type="module" src="js/core.js" onerror="降级至 cdn-base/js/core.js">`
  - 本地开发时，`css/main.css` 和 `js/core.js` 均由 serve.js 的 `--fallback` 透明补足，onerror 不会触发

### 1-C 适配 wiki-daemon.sh

- [ ] 从 `$MEMEX_ROOT/wiki-daemon.sh.example` 复制为 `wiki-daemon.sh`，修改：
  - `WIKI_NAME`：项目短名
  - `PORT`：上一步确认的端口号
  - `PUBLIC_DIR`：`site/wiki`
  - 添加 `ENGINE_DIR="$MEMEX_ROOT/wiki/public"`
  - 启动命令改为 `node "$SERVE_SCRIPT" "$PUBLIC_DIR" "$PORT" --fallback "$ENGINE_DIR"`
- [ ] 更新 `README.md` 加入端口信息和启动方式

### 1-D 验证

- [ ] 执行 `./wiki-daemon.sh start`，访问 `http://localhost:<PORT>`
- [ ] 确认页面正常渲染（空 Wiki，无报错）
- [ ] 访问 `http://localhost:<PORT>/` 确认自动跳转到 `wiki/`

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
