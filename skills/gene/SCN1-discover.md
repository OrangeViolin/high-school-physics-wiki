---
id: SCN1-discover
group: SCN
wu: 50
diff_limit: queue.md 10行
sources: [shiji-kb]
applicable: true
scope: general
tags: [discover, scan, wikilink, batch]
born: 2026-05-10
---

# D1 discover — 发现词条

**定义**：运行发现工具，扫描 broken wikilinks 和高频未建页实体，批量写入 queue.md。

## 前置条件

无（周期任务，每 11 轮自动触发，也可手动）

## 执行步骤

1. 运行发现工具（见 local/）
2. 过滤规则：
   - 排除已在 queue.md 中的词条（去重）
   - 排除已有页面的词条
   - broken link 引用次数 ≥ 3 → P1；1–2 次 → P2
   - 通用词（"算法"、"模型"等）→ 跳过，不入队
3. 将新词条追加到 queue.md 对应优先级节

## queue.md 格式

```markdown
- [ ] P1 create | 词条名 | type | 说明（broken link × N 次）
```

## 后置检查

- queue.md 有新增条目，无重复
- 未将已有页面重复入队
