---
id: HKP20-list-update
group: HKP
wu: 30
diff_limit: 5-10行
sources: [shiji-kb]
scope: general
applicable: true
priority: H-P2
tags: []
born: 2026-05-10
---

# HKP20 list-update — 列表页同步更新

**定义**：新词条建立后，更新对应的汇总列表/索引页（type=list），确保列表页反映最新状态。

## 前置条件

- 近期新建了词条（A1/C1 动作产出）
- wiki 中存在对应的 type=list 汇总页
- 新词条尚未出现在汇总页中

## 执行步骤

1. 确认新词条的 type（person/concept/event 等）
2. 找到对应的列表页（如"人物列表"、"系统列表"）
3. 在列表页合适位置（按字母/时间/章节顺序）追加：
   ```markdown
   - [[词条名]] — 一句话描述
   ```
4. 通过编辑脚本追加（不修改已有内容）

## 后置检查

- 列表页包含新词条条目
- 列表排序仍然合理
