# 本地开发 / 线上部署双兼容设计

> 适用于 memex 多 Wiki 共享引擎架构。

---

## 问题

一个 Wiki 项目的 `docs/wiki/` 目录只包含内容（pages、local config、pages.json），
不包含引擎代码（JS/CSS/plugins）。引擎由 `~/memex/wiki/public/` 提供。

这带来两个挑战：

1. **本地开发**：浏览器直接访问时，`js/core.js`、`css/main.css`、`plugins/` 等文件不存在于 `docs/wiki/`，需要从引擎目录透明补足。
2. **线上部署**：静态托管（Cloudflare Pages）没有文件系统兜底，引擎文件必须从 CDN 加载。

---

## 架构概览

```
本地开发
  浏览器 → serve.js (port 2020)
              ├── 优先：docs/wiki/         ← wiki 内容（pages, local/, pages.json）
              └── fallback：~/memex/wiki/public/  ← 引擎（js/, css/, plugins/）

线上部署
  浏览器 → Cloudflare Pages (aima-site repo)
              └── docs/wiki/              ← wiki 内容（同上）
                    ↓ js/core.js 404
              → onerror fallback → GitHub Pages CDN
                    └── baojie.github.io/memex/dist/  ← 引擎 bundle
```

---

## 三层机制

### 1. serve.js 文件回退（本地）

`wiki/server/serve.js` 启动时接受两个参数：

```bash
node serve.js <PUBLIC_DIR> <PORT> --fallback <ENGINE_DIR>
```

收到请求时：
1. 先在 `PUBLIC_DIR`（`docs/wiki/`）查找文件
2. 找不到 → 在 `ENGINE_DIR`（`~/memex/wiki/public/`）查找
3. 都找不到 → 404

效果：`http://localhost:2020/js/core.js` 透明地从引擎目录提供，
无需在每个 wiki 项目里复制引擎文件。

---

### 2. `<script onerror>` CSS/JS 降级（线上）

`docs/wiki/index.html` 中，CSS 和 JS 先尝试本地路径，失败则加载 CDN：

```html
<!-- CSS：onerror 改 href -->
<link id="main-css" rel="stylesheet" href="css/main.css"
      onerror="this.onerror=null;
               this.href=document.querySelector('meta[name=cdn-base]').content+'/css/main.css'">

<!-- JS：onerror 动态创建 script 标签 -->
<script type="module" src="js/core.js"
        onerror="
          var cdn = document.querySelector('meta[name=cdn-base]').content;
          var s = document.createElement('script');
          s.type = 'module';
          s.src = cdn + '/js/core.js';
          document.head.appendChild(s);
        "></script>
```

CDN 地址通过 meta 标签统一管理：

```html
<meta name="cdn-base" content="https://baojie.github.io/memex/dist">
```

---

### 3. Import Map 运行时注入（核心）

引擎 JS 使用两类 bare specifier：

| specifier | 用途 |
|-----------|------|
| `@wiki/local/...` | wiki 自身的本地配置（LocalSettings.js、types.js 等） |
| `@wiki/plugins/...` | 引擎插件（hero、home、infobox 等） |

这两个 specifier 必须通过 **import map** 才能被浏览器解析。

#### 为什么不用 `wiki:local/`？

`wiki:` 被 Chrome 识别为 URL scheme（类似 `http:`），
浏览器在 import map 生效之前就尝试以 `wiki:` scheme 发起请求，结果失败。
以 `@` 开头的字符串是明确的 bare specifier，不会被误判为 URL。

#### 为什么不用静态 `<script type="importmap">`？

`@wiki/plugins/` 在本地指向 `/plugins/`（serve.js fallback），
在线上指向 CDN。同一份 `index.html` 需要根据运行环境动态选择。

但 import map 有限制：**必须在任何 `type="module"` 脚本加载前完成注册**，
且动态注入（`document.createElement('script')`）不被浏览器处理。

#### 解决方案：`document.write()` 注入

`document.write()` 在 HTML 解析流中同步执行，
写入的内容被解析器当作静态 HTML 处理：

```html
<script>
(function () {
  var local = location.hostname === 'localhost' || location.hostname === '127.0.0.1';
  var plugins = local
    ? '/plugins/'
    : 'https://baojie.github.io/memex/dist/plugins/';
  var map = '{"imports":{"@wiki/local/":"./local/","@wiki/plugins/":"' + plugins + '"}}';
  document.write('<script type="importmap">' + map + '<' + '/script>');
}());
</script>
```

效果：

| 环境 | `@wiki/local/` | `@wiki/plugins/` |
|------|----------------|------------------|
| 本地（localhost） | `./local/` → `http://localhost:2020/local/` | `/plugins/` → serve.js fallback → `~/memex/wiki/public/plugins/` |
| 线上 | `./local/` → `https://aima.memify.wiki/wiki/local/` | CDN → `https://baojie.github.io/memex/dist/plugins/` |

`@wiki/local/` 的 `./local/` 在两个环境中都正确解析为 wiki 自身域名下的 local 目录，无需区分。

---

## CDN 构建（esbuild）

`wiki/scripts/dist_build.sh` 将引擎打包到 `docs/dist/`：

```bash
npx esbuild wiki/public/js/core.js \
  --bundle --format=esm \
  --external:'@wiki/local/*' \   # 保留，运行时由 import map 解析
  --external:'@wiki/plugins/*' \ # 保留，运行时由 import map 解析
  --outfile=docs/dist/js/core.js \
  --minify
```

每个插件单独打包：

```bash
for src in wiki/public/plugins/*/index.js; do
  npx esbuild "$src" --bundle --format=esm \
    --external:'@wiki/local/*' --external:'@wiki/plugins/*' \
    --outfile=docs/dist/plugins/<name>/index.js --minify
done
```

产物部署到 GitHub Pages，构成 CDN。

---

## 文件分工总结

| 文件 / 目录 | 位置 | 说明 |
|------------|------|------|
| `docs/wiki/index.html` | 各 wiki repo | 含 import map 注入脚本 + onerror 降级 |
| `docs/wiki/local/` | 各 wiki repo | wiki 专属配置（LocalSettings.js、types.js 等） |
| `docs/wiki/pages/` | 各 wiki repo | 页面内容（.md 文件） |
| `docs/wiki/pages.json` | 各 wiki repo | **需随内容变更 commit**（静态部署无法动态生成） |
| `wiki/public/` | memex repo | 引擎源码（开发用，serve.js fallback 提供） |
| `docs/dist/` | memex repo | 引擎 bundle（GitHub Pages CDN） |

---

## 开发工作流

```bash
# 启动本地服务
./wiki-daemon.sh start        # http://localhost:<PORT>

# 新增页面后，推送到生产
cd docs/
git add wiki/pages/NewPage.md wiki/pages.json wiki/pages.lite.json
git commit -m "feat: 新增 NewPage"
git push

# 修改引擎后，重建 CDN bundle 并推送 memex
bash wiki/scripts/dist_build.sh
cd ~/memex
git add docs/dist/ wiki/public/
git push
```
