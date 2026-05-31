---
id: PRE23-build-place-coords
group: PRE
wu: 5
diff_limit: 只执行构建，不修改页面文件
scope: general
applicable: true
tags: [build, coords, map, data, place]
born: 2026-05-31
sources: [shiji-kb]
---

# PRE23 build-place-coords — 构建地名坐标数据

**定义**：遍历 `docs/wiki/pages/` 下所有页面，提取 frontmatter 中 `coords: [lon, lat]` 字段，按 label/id/slug/aliases 四个键名建立地名→坐标映射，输出 `data/place_coords.json`。供 route-map 和 geomap 插件在前端查询坐标。

## 数据依赖

| 输入 | 输出 |
|------|------|
| `docs/wiki/pages/**/*.md`（含分桶子目录）— frontmatter 含 `coords: [经度, 纬度]` 字段 | `docs/wiki/data/place_coords.json` — `{ "地名": [lon, lat], ... }` |

place_coords.json 示例：

```json
{ "北京": [116.4, 39.9], "上海": [121.5, 31.2] }
```

## 执行方式

```bash
# 标准构建（构建当前 wiki 的坐标数据）
python3 wiki/scripts/build_place_coords.py docs/wiki/pages \
  --out docs/wiki/data/place_coords.json

# 下游 wiki 用绝对路径
python3 wiki/scripts/build_place_coords.py /path/to/pages \
  --out /path/to/data/place_coords.json
```

## 调用时机

- **publish 时自动执行**：已集成至 `publish.sh` Step 6，每次发布自动重建
- **手动重建**：当有地名页面新增/修改了 coords 字段后，随时运行

## 前置条件

- 至少有一个 wiki 页面 frontmatter 含 `coords` 字段（无此字段的页面被静默跳过）
- 无 PyYAML 时 frontmatter 解析失败，静默跳过

## 作用范围

坐标数据被以下前端插件消费：

- **route-map**（`plugins/route-map/`）：`::: route` 块，渲染带箭头折线的路线地图
- **geomap**（`plugins/geomap/`）：`::: geomap` 块，渲染多地点图钉地图

## 与 IMG9 的关系

**IMG9**（historical-map）：为单个地名页面裁切历史地图截图，生成图片文件，与 `coords` 共用同一数据源。PRE23 仅构建轻量前端坐标映射，不涉及地图图片生成。

## WU 说明

5 WU（全库 rglob 扫描 + frontmatter 解析 + JSON 输出）。每新增 500 个 coords 页面 +1 WU。
