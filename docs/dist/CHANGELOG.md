# Dist Changelog

每次 `dist_build.sh` 构建的记录。版本 = JS 文件内容哈希。

| Date | JS | CSS | Description |
|------|----|-----|-------------|
| 2026-05-13 | `8de7ca0b50` | — | 首个 dist 构建：插件逐个 minify，多文件插件 bundle |
| 2026-05-14 | `ac2c7caa7f` | — | i18n：全面重构引擎 UI 字符串走 `core.t()` |
| 2026-05-14 | `aa822a9c41` | — | i18n：消除 infobox/home/recent 全部硬编码中文字符串 |
| 2026-05-14 | `1810ead325` | — | i18n：清除引擎所有硬编码中文字符串，完成通用化改造 |
| 2026-05-14 | `bd9df6e379` | — | engine: rebuild dist bundle |
| 2026-05-15 | `2279117635` | — | engine: rebuild dist |
| 2026-05-17 | `0964cba3da` | `8a9fe2c0a7` | CSS 模块化、math 占位符方案、新插件 |
| 2026-05-19 | `555a7d17eb` | `2b8360e0ac` | build(dist): 重新构建引擎 CDN 分发目录 |
| 2026-05-21 | `c412833dd2` | `2b8360e0ac` | build(dist): 重新构建 docs/dist 产物 |
| 2026-05-23 | `a71f7cc6d5` | `2b8360e0ac` | 重建 bundle，移除 plugins/ 目录，JS 版本哈希机制 |
| 2026-05-25 | `9803692ab8` | `2b8360e0ac` | dist_build 静态 import → 动态 import，修复 bundle 执行顺序 |
| 2026-05-25 | `b2dc0f1141` | `2b8360e0ac` | 跳过 localConfig:no 插件配置加载，消除线上 404 |
| 2026-05-25 | `9f5ef9cf69` | `2b8360e0ac` | 并行加载插件配置，消除串行网络瓶颈 |
| 2026-05-25 | `0380ee2d5f` | `2b8360e0ac` | 统一配置：支持 plugins.config.js 单文件加载回退机制 |
| 2026-05-30 | `25adf44402` | `33845330a7` | |
| 2026-06-01 | `f214b793f0` | `33845330a7` | rebuild（无引擎代码改动），配合 b2d4fb9 模板回滚 |
| 2026-06-01 | `01412fd8dc` | `33845330a7` | 包含 6a08bd1 diff hash 缺 same 标记降级修复 |
| 2026-06-01 | `01412fd8dc` | `33845330a7` | rebuild（JS 无改动；RFC-memex-0036 修复在 Python 端） |
| 2026-06-01 | `01412fd8dc` | `228a30e4bc` | |
| 2026-06-01 | `01412fd8dc` | `228a30e4bc` | |
| 2026-06-04 | `4658c8a5f0` | `ad9215d376` | |
