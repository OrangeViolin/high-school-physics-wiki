---
id: FIX4-fix-timeline-entry
group: FIX
wu: 2
diff_limit: 1-5行
sources: [shiji-kb]
scope: classical-chinese
applicable: false
tags: [fix, content]
born: 2026-05-10
---

# R4 fix-timeline-entry — 修复年表条目错误归属

**定义**：修复"生平大事"年表中因单字别名误匹配导致的错误归属事件。

## ⚠️ 本项目适用性低

此动作与 shiji-kb 的 `enrich_timeline.py` 脚本强绑定，依赖其 kg/entities 知识图谱结构。

ai-history 目前无此类年表系统。若将来引入事件年表功能，可参考 shiji-kb 的实现。

## 触发条件（供参考）

- 页面"生平大事"节某条事件人名/时代明显属于其他实体
- 可逐条核验事件 event_id 是否属于本页实体

## 血泪教训（shiji-kb 2026-04-22）

`enrich_timeline.py` 因单字别名（如"意"）误匹配，将大量不相关事件归入错误人物页。实质是实体消歧义问题，需人工核验。
