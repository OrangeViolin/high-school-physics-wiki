---
id: SCN3-scene-scan
group: SCN
wu: 50
diff_limit: queue.md 25行
sources: [three-body]
scope: literary-fiction
applicable: true
tags: [discover, scan, content]
born: 2026-05-10
---

# D3 scene-scan — 叙事关键场景扫描

**定义**：主动识别书/文本中的**关键场景**（决定性时刻/名场面），写入 queue.md。

## 与 D1/D2 的区别

D1/D2 依赖工具统计或语料检索，D3 依赖**叙事记忆或主题判断**——发现那些没有 broken link、但值得建立独立词条的重要事件。

## 前置条件

无特殊前置，但执行者需对原文内容有整体了解。

## 执行步骤

1. 从叙事维度列候选（20–30条）：
   - 改变方向的决定性行动
   - 主题上的关键转折
   - 读者反复引用/讨论的段落
2. 排除已建页面
3. 对每个候选用语料搜索验证（≥1命中则确认）
4. 写入 queue.md P1（含 PN 定位）：
   ```markdown
   - [ ] P1 create | 场景名 | event | 关键场景：...（NNN-PPP）
   ```

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


## 本项目适用性

此动作适用于有"名场面"概念的叙事类 wiki。非叙事类项目（如学术/百科）可将此方法用于发现关键转折点词条，例如：
- 重要历史时刻的具体事件
- 某次重大突破/失败（如行业转折点）

当 D1/D2 发现能力不足时，用 D3 补充。