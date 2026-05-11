# route-map — 路线地图插件

渲染 `:::route` 块：将地点序列渲染为带箭头的 Leaflet 路线地图。

## 语法

```
::: route title=征战路线
地点A → 地点B → 地点C
:::
```

或 YAML 格式：

```
::: route
title: 征战路线
places: 地点A → 地点B → 地点C
:::
```

## 脚本依赖

无。

## 数据依赖

| 文件 | 说明 | 缺失时影响 |
|------|------|------------|
| `data/place_coords.json` | 地名 → `[lon, lat]` 坐标映射 | 所有地点显示为「无坐标」，地图为空 |

`place_coords.json` 结构：

```json
{ "北京": [116.4, 39.9], "上海": [121.5, 31.2], ... }
```

**外部 CDN 依赖（运行时）：**

| 库 | URL |
|----|-----|
| Leaflet CSS | `https://unpkg.com/leaflet@1.9.4/dist/leaflet.css` |
| Leaflet JS | `https://unpkg.com/leaflet@1.9.4/dist/leaflet.js` |

## local config 必须项

文件：`local/config/route-map.js`（可选）

| 导出名 | 类型 | 默认值 | 说明 |
|--------|------|--------|------|
| `COORDS_URL` | `string` | `'data/place_coords.json'` | 坐标文件的相对 URL |

示例：

```js
// local/config/route-map.js（可省略）
export const COORDS_URL = 'data/place_coords.json';
```
