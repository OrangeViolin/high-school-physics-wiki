---
id: ONT3-type-classify
group: ONT
wu: 10
sources: [memex]
scope: general
applicable: true
born: 2026-06-01
tags: [type, classification, fallback, new-page]
---

# ONT3 type-classify — 兜底类型判定

在 NEW1 新建页面时，若无法从上下文或模板确定实体的 `type`，使用本基因的四层优先级链做出兜底判定。

来源: RFC-liangjing-0019

---

## 四层判定优先级（从上到下匹配即停）

```
① 它是一个组织/机构/团体吗？  → organization
② 它是一个地点/场所/地标吗？ → place
③ 它是一个具体事件/行动吗？  → event
④ 以上都不是                 → concept（最终 fallback）
```

---

## 后缀检测表

| 类型 | 后缀/关键词 | 示例 |
|------|-----------|------|
| **organization** | 司、部、院、监、府（官府）、卫、营、军、局、处、署、司礼监、镇抚司、衙门、局、所、馆（机构）、社、行、会、派、帮、教（宗教）、党、军、部（军队） | 锦衣卫、东厂、户部、五城兵马司、白莲教 |
| **place** | 门、桥、街、巷、湖、河、江、山、州、县、府（地名）、城、关、口、港、寺、庙、观、宫、殿、阁、楼、亭、园、陵 | 玄武门、济宁州、盛京城、会通河 |
| **event** | 之战、之变、起义、暴动、事变、案、审判、会议、条约、逃跑、追击、登基、遇刺 | 午门血案、京城大索 |

> 后缀匹配仅作为快速判断参考，不代替上下文语义分析。

---

## 常见错误模式对照表

| 错误模式 | 错误类型 | 正确类型 | 说明 |
|---------|---------|---------|------|
| 锦衣卫 → concept | concept | **organization** | 机构实体，非抽象概念 |
| 白莲教 → concept | concept | **organization** | 宗教组织 |
| 东厂 → concept | concept | **organization** | 特务机构 |
| 玄武门 → concept | concept | **place** | 具体地点/城门 |
| 午门血案 → concept | concept | **event** | 具体历史事件 |

---

## 例外处理规则

| 情况 | 处理方式 |
|------|---------|
| 实体同时是组织和地点 | 优先 **organization** |
| 实体同时是事件和地点 | 取实体在文中最常出现的语境 |
| 实体在页码中兼做概念和机制 | 优先 **concept** |
| 实在无法确定 | **concept**（最终 fallback，commit 中注明"ONT3 fallback"） |
