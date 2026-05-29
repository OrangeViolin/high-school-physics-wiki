---
id: LNK2-fix-links
group: LNK
wu: 10
diff_limit: 5行
sources: [shiji-kb]
applicable: true
scope: general
tags: []
born: 2026-05-10
---

# C2 fix-links — 修复断链

**定义**：修复页面中的 broken wikilinks（目标页不存在或链接名称错误）。本技能同时适用于 W2（内容任务）和 W10（内务任务）上下文。

## 前置条件

- 页面存在且其中有 broken link
- `discover_by_broken_link.py` 已确认 broken link 列表

## 决策树

对每个 broken link TARGET：

```
TARGET 有 alias 可对应已有页面 → 修正链接名称
TARGET = 已有页面的别名 → 改为规范 id
TARGET 有语料命中 ≥ 1 → 加入 queue.md，等待 C1/A1 新建
TARGET 语料命中 0   → 在来源页面注释该链接（加 broken 注释）
```

## 上下文适配

### W2 内容任务上下文

在 W2 内容任务框架中执行时，可顺带触发 LNK1-stub 新建：

- 选择创建 stub → 执行 C1（本轮 WU 升为 40）

### W10 内务任务上下文

在 W10 内务任务框架中执行时，只修复链接本身，不新建页面：

1. 确认 TARGET 是否已有对应页面（alias/大小写问题）
2. 若有对应 → 修正引用该 TARGET 的所有页面的链接写法
3. 若无对应 → 转交 LNK1-stub 或 NEW1-create-page（升优先级）

#### 优先级参考

- 被 ≥ 3 个页面引用：高优先级
- 1–2 个引用：低优先级

## 执行步骤

1. 运行 discover_by_broken_link.py 查看 broken links（见 local/）
2. 按决策树逐一处理

## 后置检查

```bash
python3 wiki/scripts/butler/discover_by_broken_link.py --top 5
# broken link 数量减少
```
