# 本地开发 / 线上部署双兼容设计

> 适用于 memex 多 Wiki 共享引擎架构。

---

## 问题

一个 Wiki 项目的 `docs/wiki/` 目录只包含内容（pages、local config、pages.json），
不包含引擎代码（JS/CSS/plugins）。引擎由 `~/memex/wiki/public/` 提供。

这带来三个挑战：

1. **本地开发**：浏览器直接访问时，`js/core.js`、`css/main.css` 等文件不存在于 `docs/wiki/`，需要从引擎目录透明补足。
2. **线上部署**：静态托管（Cloudflare Pages）没有文件系统兜底，引擎文件必须从 CDN 加载。
3. **缓存破坏**：CDN 文件名不变时，浏览器会长期缓存旧版引擎，版本更新无法生效。

---

## 架构概览

```
本地开发
  浏览器 → serve.js (port 2020)
              ├── 优先：docs/wiki/              ← wiki 内容（pages, local/, pages.json）
              └── fallback：~/memex/wiki/public/ ← 引擎源码（js/, css/, plugins/）
                  （插件通过 import map → /plugins/ 动态加载）

线上部署
  浏览器 → Cloudflare Pages (wiki repo)
              └── docs/wiki/                   ← wiki 内容（同上）
                    ↓ js/memex.min.js 404（wiki 本身无此文件）
              → 直接加载固定版本
                    └── baojie.github.io/memex/dist/js/memex.min.a71f7cc6d5.js
                        （版本号硬编码在 index.html，运行 upgrade-engine.sh 手动升级）
```

---

## 四层机制

### 1. serve.js 文件回退（本地）

`wiki/server/serve.js` 启动时接受两个参数：

```bash
node serve.js <PUBLIC_DIR> <PORT> --fallback <ENGINE_DIR>
```

收到请求时：
1. 先在 `PUBLIC_DIR`（`docs/wiki/`）查找文件
2. 找不到 → 在 `ENGINE_DIR`（`~/memex/wiki/public/`）查找
3. 都找不到 → 404（`/local/config/*.config.js` 等可选文件自动返回空模块）

效果：`http://localhost:2020/js/core.js` 透明地从引擎目录提供，
无需在每个 wiki 项目里复制引擎文件。

---

### 2. JS 加载与版本控制

#### wiki 实例（aima、investor、ggs 等）

各 wiki 在 `index.html` 中**硬编码**固定版本，本地走 `core.js`，线上直接加载该版本：

```html
<!-- 升级引擎时手动更新下方哈希（运行 upgrade-engine.sh） -->
<script>
(function () {
  var local = location.hostname === 'localhost' || location.hostname === '127.0.0.1';
  var cdn = document.querySelector('meta[name=cdn-base]').content;
  var s = document.createElement('script');
  s.type = 'module';
  s.src = local ? '/js/core.js' : (cdn + '/js/memex.min.a71f7cc6d5.js');
  document.head.appendChild(s);
}());
</script>
```

CDN 更新不会自动影响已部署的 wiki；版本升级需显式执行 `upgrade-engine.sh`（见"版本升级流程"）。

#### memex 模板（`wiki/public/index.html`）

模板使用 `dist-version.json` 动态查询，始终跟随 CDN 最新版，供新 wiki 初始化参考：

```html
<!-- 模板：动态 fetch dist-version.json，取最新哈希后加载 -->
<script type="module" src="js/memex.min.js"
        onerror="
          var cdn = document.querySelector('meta[name=cdn-base]').content;
          fetch(cdn + '/dist-version.json')
            .then(function(r){ return r.json(); })
            .then(function(v){
              var s = document.createElement('script');
              s.type = 'module';
              s.src = cdn + '/js/' + (v.js || 'memex.min.js');
              document.head.appendChild(s);
            })
            .catch(function(){
              var s = document.createElement('script');
              s.type = 'module'; s.src = cdn + '/js/memex.min.js';
              document.head.appendChild(s);
            });
        "></script>
```

CSS 降级逻辑相同，同样经 `dist-version.json` 获取带哈希的 CSS 文件名。

CDN 地址通过 meta 标签统一管理：

```html
<meta name="cdn-base" content="https://baojie.github.io/memex/dist">
```

---

### 3. Bundle 模式与版本机制

#### `dist-version.json`

每次 `dist_build.sh` 构建时，对 JS 和 CSS 的内容计算 md5 哈希，生成：

```json
{
  "css": "memex.min.2b8360e0ac.css",
  "js":  "memex.min.a71f7cc6d5.js"
}
```

浏览器每次先 fetch 这个文件（小，无缓存问题），再加载对应的哈希文件名。
哈希文件可以长期强缓存；内容变化时哈希变化，URL 不同，绕过旧缓存。

#### `window.__wikiPreloadedPlugins`

线上加载的 `memex.min.{hash}.js` 是 core + 所有插件的完整 bundle。
构建时自动生成的入口文件在模块顶层写入：

```js
window.__wikiPreloadedPlugins = {
  entries: [ /* plugins.json 中的插件元数据 */ ],
  modules: {
    'plugins/i18n/index.js':   _p_i18n,
    'plugins/sidebar/index.js': _p_sidebar,
    // ...全部 34 个插件
  }
};
```

`core.js` 的 `loadPlugins()` 在启动时检查此全局变量：
- 有 → 直接从 `modules` 取模块、跳过网络请求，进入 init 流程
- 无 → 走原有动态 import 路径（本地开发）

本地配置（`@wiki/local/config/*.config.js`）仍通过动态 import 加载，
由 import map 解析为 wiki 自身的 `./local/config/` 目录，两个环境均正确。

---

### 4. Import Map 运行时注入

引擎 JS 使用两类 bare specifier：

| specifier | 用途 |
|-----------|------|
| `@wiki/local/...` | wiki 自身的本地配置（LocalSettings.js 等） |
| `@wiki/plugins/...` | 引擎插件（本地开发时动态加载） |

`@wiki/plugins/` 在本地指向 `/plugins/`（serve.js fallback），
线上由于 bundle 已内联所有插件，此映射不会被实际使用。

Import map 必须在任何 `type="module"` 脚本前注册，用 `document.write()` 同步注入：

```html
<script>
(function () {
  var local = location.hostname === 'localhost' || location.hostname === '127.0.0.1';
  var plugins = local ? '/plugins/' : 'https://baojie.github.io/memex/dist/plugins/';
  var map = '{"imports":{"@wiki/local/":"./local/","@wiki/plugins/":"' + plugins + '"}}';
  document.write('<script type="importmap">' + map + '<' + '/script>');
}());
</script>
```

| 环境 | `@wiki/local/` | `@wiki/plugins/`（仅本地生效） |
|------|----------------|-------------------------------|
| 本地（localhost） | `./local/` | `/plugins/` → serve.js fallback → `~/memex/wiki/public/plugins/` |
| 线上 | `./local/` → wiki 域名下 `/local/` | 由 bundle 内联，不发起网络请求 |

---

## CDN 构建（esbuild）

`wiki/scripts/dist_build.sh` 将引擎打包到 `docs/dist/`：

```bash
# 1. 生成临时入口（Python 从 plugins.json 自动生成）
#    内容：import 所有插件 + 设置 window.__wikiPreloadedPlugins + import core.js

# 2. 打包 bundle
npx esbuild /tmp/memex_bundle_XXXX.js \
  --bundle --format=esm \
  --external:'@wiki/local/*' \   # 保留，运行时由 import map 解析
  --outfile=/tmp/memex.min.js \
  --minify

# 3. 计算内容哈希，写入带哈希文件名
JS_HASH=$(md5sum /tmp/memex.min.js | cut -c1-10)
cp /tmp/memex.min.js docs/dist/js/memex.min.$JS_HASH.js
cp /tmp/memex.min.js docs/dist/js/memex.min.js   # 无版本名副本（本地 fallback）

# 4. 更新版本清单
echo "{\"css\":\"memex.min.$CSS_HASH.css\",\"js\":\"memex.min.$JS_HASH.js\"}" \
  > docs/dist/dist-version.json
```

**注意**：`@wiki/plugins/*` 不再是 external——所有插件代码已静态内联到 bundle。

---

## 文件分工总结

| 文件 / 目录 | 位置 | 说明 |
|------------|------|------|
| `docs/wiki/index.html` | 各 wiki repo | 含 import map 注入 + JS/CSS 版本加载脚本 |
| `docs/wiki/local/` | 各 wiki repo | wiki 专属配置（LocalSettings.js 等） |
| `docs/wiki/pages/` | 各 wiki repo | 页面内容（.md 文件） |
| `docs/wiki/pages.json` | 各 wiki repo | **需随内容变更 commit**（静态部署无法动态生成） |
| `wiki/public/` | memex repo | 引擎源码（开发用，serve.js fallback 提供） |
| `docs/dist/js/memex.min.{hash}.js` | memex repo | 引擎完整 bundle（CDN，强缓存） |
| `docs/dist/js/memex.min.js` | memex repo | 同上无版本名副本（兜底） |
| `docs/dist/css/memex.min.{hash}.css` | memex repo | 样式表（CDN，强缓存） |
| `docs/dist/dist-version.json` | memex repo | 当前版本清单，浏览器每次 fetch |
| `docs/dist/plugins.json` | memex repo | 插件元数据（工具链用，浏览器不依赖） |

**不再需要** `docs/dist/plugins/` 目录——所有插件已内联到 bundle。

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
```

### 引擎版本升级流程

```bash
# Step 1：在 memex — 构建新 bundle 并推送到 CDN
bash wiki/scripts/dist_build.sh
# 输出：docs/dist/js/memex.min.{newhash}.js + dist-version.json 已更新
git add docs/dist/
git commit -m "build(dist): 升级引擎到 memex.min.{newhash}.js"
git push   # GitHub Pages 自动发布

# Step 2：在各 wiki 实例 — 等 CDN 部署完成后，逐个升级
bash wiki/scripts/upgrade-engine.sh          # 从 CDN 读新哈希，更新 index.html
# 或先预览：
bash wiki/scripts/upgrade-engine.sh --dry-run

git add docs/wiki/index.html
git commit -m "chore: 升级引擎到 memex.min.{newhash}.js"
git push
```

各 wiki 独立控制升级时机；未执行 `upgrade-engine.sh` 的 wiki 继续使用旧版本。
