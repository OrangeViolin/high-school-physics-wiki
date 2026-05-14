---
id: HKP23-place-map
group: H
wu: 10
diff_limit: 3-4行 frontmatter + 1图
sources: [shiji-kb]
scope: classical-chinese
applicable: false
---

# HKP23 place-map — 地名地图截图

**定义**：为地名类页面裁切历史地图，写入 image 字段，同时积累 place_index.json 坐标库。

## ⚠️ 本项目不适用

此动作专为历史地理类 wiki（史记、资治通鉴等）设计，依赖谭其骧历史地图集的预处理工作流。

ai-history wiki 的地名（如"MIT"、"斯坦福"）可使用现代地图或 Google Maps 截图，但目前暂无此需求。

## 将来如需引入

参考 shiji-kb 的 SKILL_W10v_地名地图截图.md，以及 `/map PAGE` 工具的 coords 字段机制。
