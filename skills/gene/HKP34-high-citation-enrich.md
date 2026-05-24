---
id: HKP34-high-citation-enrich
group: HKP
wu: 300
diff_limit: 每页追加≤60行；并发时各 Agent 独立负责不同页面
sources: [three-body]
applicable: true
origin: three-body 对话记录分析，2026-05（被引用最多的24页并发深化到15000字节经验）
scope: general
tags: [edit]
born: 2026-05-12
---

# H34 high-citation-enrich — 高引用页面并发深化

**定义**：统计 wiki 中被其他页面引用最多的 N 个词条，并发派发给多个 Agent Task 同时深化，使这些高引用页面达到质量目标（如 ≥ 15000 字节或 featured 级）。

## 背景

高引用页面是读者最常访问的词条。wiki 在大量建页后，这些高引用词条往往仍是 stub 或 basic 级（因为建页初期只是先解除 broken link）。定期做一次"高引用页面集中深化"可以快速提升 wiki 的整体质量体验。

## 与 RCH1-enrich-content 的区别

| | RCH1-enrich-content | HKP34-high-citation-enrich |
|---|---|---|
| 对象 | 单页，随机或队列选取 | **按引用频率排序**的 top-N 页 |
| 执行方式 | 单轮单页 | **多 Agent 并发**，同时处理 N 页 |
| 目标 | +1 节或 +200 字 | 达到具体字节/质量目标（如 ≥ 15000B）|
| 触发 | 常规，每轮从队列选 | **专项批量**，周期性或由用户触发 |

## 触发条件

- 用户要求"把最重要的 N 个词条做到精品级"
- 定期质量审查（如每 100 轮一次）
- wiki 所有页面中 featured+premium 比例 < 30%，但 stub 已基本清零

## 执行步骤

### 步骤一：统计高引用页面

```python
import json, pathlib, re

# 方法一：从 backlinks.json 统计入链数
backlinks = json.load(open('docs/wiki/backlinks.json'))
citation_count = {slug: len(links) for slug, links in backlinks.items()}

# 方法二：扫描所有页面中的 [[wikilink]] 统计
pages_dir = pathlib.Path('docs/wiki/pages')
link_count = {}
for f in pages_dir.rglob('*.md'):
    for match in re.finditer(r'\[\[([^\]|]+)', f.read_text()):
        target = match.group(1)
        link_count[target] = link_count.get(target, 0) + 1

# 排序取 top-N
sorted_pages = sorted(citation_count.items(), key=lambda x: -x[1])
import sys
sys.path.insert(0, str(pathlib.Path('wiki/scripts')))
from page_utils import find_page_file

top_n = [p for p in sorted_pages[:30] if p[0] in pages_dir]
print(f'top-30 高引用页面:')
for slug, count in top_n:
    f = find_page_file(slug, pages_dir)
    size = f.stat().st_size if f is not None else 0
    print(f'  {count:3d}次  {size:6d}B  {slug}')
```

### 步骤二：设定深化目标

```python
# 筛选出尚未达标的页面
target_bytes = 15000  # 或其他质量目标
needs_work = [(slug, count, size) for slug, count, size in ...
              if size < target_bytes]
print(f'需要深化: {len(needs_work)} 个')
```

### 步骤三：分组并发（多 Agent Task）

将需要深化的页面分组，每组 3-5 个，派发给并发 Agent：

```
Agent 1：处理高引用页面 A、B、C
Agent 2：处理高引用页面 D、E、F
Agent 3：处理高引用页面 G、H、I
...
```

**分组原则**：
- 同一 Agent 处理的页面之间**相互引用少**（减少冲突）
- 主题相近的页面分到同一 Agent（便于 corpus 搜索复用）
- 每 Agent 一轮最多处理 5 页（避免超时）

### 步骤四：各 Agent 深化策略

每个页面的深化策略（按优先级）：
1. 补充"成因/起源"节（适用于事件/技术类）
2. 补充"亲历者视角"节（适用于人物/场景类，引用原文第一人称段落）
3. 补充"叙事地位"节（该词条在全书叙事中的位置和转折意义）
4. 补充"历史影响"节（对后续事件/人物的影响链）
5. 补充 corpus 原文引文块（确保 PN ≥ 3）

### 步骤五：汇总验证

```bash
# 汇报各页面深化前后字节数
for slug in 页面A 页面B 页面C; do
  python3 -c "
import sys, pathlib
sys.path.insert(0, str(pathlib.Path('wiki/scripts')))
from page_utils import find_page_file
f = find_page_file('$slug', pathlib.Path('docs/wiki/pages'))
print(f'$slug: {f.stat().st_size if f else 0} 字节')
  "
done
```

## 注意事项

- **并发 Agent 不得同时处理相互引用的页面**：否则可能产生内容冲突（Agent A 写了对 Agent B 正在处理页面的新描述，B 未看到）
- **每页独立 edit_page.py**：多 Agent 不共享文件，各自用完整新内容写入
- **深化后需重建注册表**：`python3 wiki/scripts/build_registry.py`
- **字节目标随项目调整**：以各项目的 featured 门槛字节数为准

## WU 说明

300 WU 为单次并发批次（3-5 页 × 60WU）。总 WU 随页面数量线性增加。
