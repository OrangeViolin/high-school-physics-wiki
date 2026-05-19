---
id: IMG3-add-war-map
group: IMG
wu: 5
diff_limit: 3-4行 frontmatter + 1张图
sources: [shiji-kb]
scope: classical-chinese
applicable: false
tags: []
born: 2026-05-17
---

# G3 add-war-map — 添加战役地图

**定义**：为战役事件页面裁切历史地图（谭图等），写入 frontmatter 的 image 字段。

## ⚠️ 本项目不适用

此动作专为史记等历史地理类 wiki 设计，依赖谭其骧《中国历史地图集》的预处理裁切工作流。

ai-history wiki 的事件不涉及地理战役，此动作不适用。

## 参考（供历史地理类 wiki）

- 有 `coords` 字段 → 调用 `/map PAGE` 自动裁切
- 无 `coords` → 手动定位谭图分区图，目视裁切
- 输出：`docs/wiki/images/` 下的图片文件 + frontmatter 的 `image`/`images` 字段
