---
id: LNK2-fix-links
group: C
wu: 10
diff_limit: 5行
sources: [ai-history, honglou, tongjian, three-body, shiji-kb]
applicable: true
---

# C2 fix-links — 修复断链

**定义**：修复页面中的 broken wikilinks（目标页不存在或链接名称错误）。

## 前置条件

- 页面存在且其中有 broken link
- `discover_wanted.py` 已确认 broken link 列表

## 决策树

对每个 broken link TARGET：

```
TARGET 有 alias 可对应已有页面 → 修正链接名称
TARGET = 已有页面的别名 → 改为规范 id
TARGET 有语料命中 ≥ 1 → 加入 queue.md，等待 C1/A1 新建
TARGET 语料命中 0   → 在来源页面注释该链接（加 broken 注释）
```

## 执行步骤

1. 运行 discover_wanted.py 查看 broken links（见 local/）
2. 按决策树逐一处理
3. 选择创建 stub → 执行 C1（本轮 WU 升为 40）

## 后置检查

```bash
python3 wiki/scripts/butler/discover_wanted.py --top 5
# broken link 数量减少
```
