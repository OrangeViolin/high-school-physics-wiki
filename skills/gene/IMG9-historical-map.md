---
id: IMG9-historical-map
group: IMG
wu: 15
diff_limit: 3-4行 frontmatter + 1张图
sources: [shiji-kb]
scope: classical-chinese
applicable: true
tags: []
born: 2026-05-17
---

# G9 historical-map — 历史地图裁切

**定义**：为地名/诸侯国页面从历史地图集裁切地图截图，写入 frontmatter `images` 字段，在正文追加配图说明。

## 前置条件

- 页面 `type=place` 或 `type=state`（或项目定义的其他地理类型）
- frontmatter 含 `coords: [经度, 纬度]` 字段（WGS84）
- 历史地图集源文件已就位，路径在 `local/config.md` 中配置

**若无 coords**：先考证坐标，写入 `## 地理位置` 节并注明来源，再继续。

## 执行步骤

### 第一步：运行裁切脚本

```bash
# 裁切所有时代 + 自动写入页面 + 记录修订
python3 "$MEMEX_ROOT/scripts/gene/map_page.py" PAGE_ID --write

# 预览匹配哪些地图
python3 "$MEMEX_ROOT/scripts/gene/map_page.py" PAGE_ID --list-maps

# 指定时代
python3 "$MEMEX_ROOT/scripts/gene/map_page.py" PAGE_ID 春秋 --write

# 调整裁切半径
python3 "$MEMEX_ROOT/scripts/gene/map_page.py" PAGE_ID --crop-deg 4.0 --write
```

脚本逻辑：读取页面的 `coords` → 在地图范围注册表中匹配覆盖该坐标的地图 → 按时代和优先级排序 → 以坐标为中心裁切 → 保存为 `docs/wiki/images/{时代}-{page_id}.jpg`

### 第二步：验证输出

- 图片文件存在于 `docs/wiki/images/`
- frontmatter 已追加 `images:` 字段
- `## 地理位置` 节已追加配图说明

## Local 配置

各项目在 `skills/gene/local/config.md` 中配置：

```yaml
# 历史地图裁切配置
map_atlas_dir: corpus/谭图          # 地图集源文件路径（相对仓库根）
map_extents: references/map_extents.json  # 地图范围注册表路径
map_credit: 谭其骧《中国历史地图集》      # 图片来源署名
map_default_exclude: [东汉]              # 默认排除的时代
```

## 后置检查

- 坐标在地图范围内（若裁切区域过小，脚本会报错）
- 不同时代的裁切结果文件名不冲突
- `--write` 模式已调用 `record_revision.py`
