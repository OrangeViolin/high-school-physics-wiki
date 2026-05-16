# 引擎资产版本化管理

> 定义 memex 引擎静态资产（CSS/JS/插件）的版本化策略，解决 CDN 缓存失效问题。

---

## 问题

引擎资产部署到 GitHub Pages CDN 后，浏览器按 URL 缓存资源。无版本化时，新发布版本和缓存版本无法区分，用户可能加载过期样式或脚本。

---

## 方案：内容哈希

每个资产文件在 dist 构建时计算内容哈希（MD5 前 10 位），以 `name.<hash>.ext` 格式输出。哈希只在实际内容变化时才变，CDN 缓存自动失效。

```
css/main.css                  → css/main.8a9fe2c0a7.css
```

同时保留无版本副本 `main.css` 供本地 fallback 使用。

---

## 版本清单

每个 dist 构建生成 `dist-version.json`，记录各资产的版本化文件名：

```json
{
  "css": "main.8a9fe2c0a7.css"
}
```

---

## 架构

```
构建时
  dist_build.sh
    ├── esbuild bundle → 计算 MD5 → main.<hash>.css
    ├── 复制为 main.css（本地 fallback）
    └── 写入 dist-version.json

运行时（CDN fallback）
  index.html 的 onerror 处理：
    1. fetch dist-version.json
    2. 取 v.css，拼接 CDN 路径
    3. 设置 link.href → main.<hash>.css
    4. fetch 失败 → 降级为 main.css
```

---

## 实现

### dist_build.sh

构建 `css/main.css` 时使用两步流程：

```bash
# 1. bundle 到临时文件，计算哈希
TMP_CSS=$(mktemp)
npx esbuild "$PUBLIC_DIR/css/main.css" \
  --bundle --minify --outfile="$TMP_CSS"
CSS_HASH=$(md5sum "$TMP_CSS" | cut -c1-10)

# 2. 写入版本化和无版本两份
cp "$TMP_CSS" "$DIST_DIR/css/main.$CSS_HASH.css"
cp "$TMP_CSS" "$DIST_DIR/css/main.css"

# 3. 写入版本清单
echo "{\"css\":\"main.$CSS_HASH.css\"}" > "$DIST_DIR/dist-version.json"
```

### index.html CDN fallback

本地 CSS 加载失败时，通过版本清单获取版本化 URL：

```html
<link id="main-css" rel="stylesheet" href="css/main.css"
      onerror="var me=this;me.onerror=null;
               var cdn=document.querySelector('meta[name=cdn-base]').content;
               fetch(cdn+'/dist-version.json')
                 .then(function(r){return r.json();})
                 .then(function(v){me.href=cdn+'/css/'+v.css;})
                 .catch(function(){me.href=cdn+'/css/main.css;});">
```

---

## dist 产物清单

```
docs/dist/
├── dist-version.json         # 版本清单（新增）
├── css/
│   ├── main.<hash>.css       # 版本化 CSS（新增）
│   └── main.css              # 无版本副本（本地 fallback）
├── js/
│   └── core.js               # TODO: 版本化
└── plugins/
    └── */index.js            # TODO: 版本化
```

---

## 缓存策略

| 资产 | CDN 缓存 | 说明 |
|------|---------|------|
| `main.<hash>.css` | 长期（`max-age=31536000`） | 内容哈希即版本，内容不变则缓存永不过期 |
| `dist-version.json` | 短（`max-age=600`） | 保证新发布后尽快拿到最新版本映射 |
| `main.css`（无版本） | 短或不缓存 | 仅用于 fallback，不被 CDN 优先使用 |

---

## TODO

- [x] CSS 版本化
- [ ] JS core.js 版本化（`dist-version.json` 加 `js` 字段，`main-js` onerror 同理）
- [ ] 插件版本化（按插件粒度哈希，`dist-version.json` 加 `plugins` 映射表）
- [ ] 构建时生成 HTML 片段而非运行时 fetch（可选优化，减少 CDN 往返）
