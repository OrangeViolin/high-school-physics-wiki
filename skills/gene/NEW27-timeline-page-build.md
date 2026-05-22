---
id: NEW27-timeline-page-build
group: NEW
wu: 30
diff_limit: 每轮≤3条时间线
sources: [shiji-kb]
scope: general
applicable: true
tags: []
born: 2026-05-12
origin: ai-history wiki type=timeline的技术领域发展时间线页；bullet+PN格式；已建28条技术领域时间线（神经网络/NLP/强化学习等）；2026-05 实践
---

# NEW27 timeline-page-build — 技术领域发展时间线页建设

**定义**：为 AI 史中某一技术领域建立 `type=timeline` 的时间线页，以有序 bullet 列表组织该领域的关键里程碑，每条条目附 PN 锚定。是跨越章节、横向串联技术脉络的导航工具。

## 触发条件

```python
def should_build_timeline(domain: str, pages_json: dict) -> bool:
    """判断是否值得建立时间线页"""
    # 该领域相关页面（事件页+参考文献页）累计 ≥ 8 个
    related = [slug for slug, info in pages_json.items()
               if (info.get('type') in ['event', 'reference']
                   and domain in info.get('tags', []))]
    
    # 且这些页面横跨 ≥ 3 个不同年代（构成清晰时间序列）
    years = [info.get('year') for slug, info in pages_json.items()
             if slug in related and info.get('year')]
    decades = set(y // 10 for y in years if y)
    
    return len(related) >= 8 and len(decades) >= 3
```

## Frontmatter 规范

```yaml
---
id: timeline-neural-networks
type: timeline
label: 神经网络发展时间线
tags: [时间线, 神经网络, 深度学习]
description: 神经网络从感知机到深度学习的发展历程。
field: 神经网络
---
```

## 条目格式

```markdown
- **YYYY** — [[事件页|事件描述]]（NNN-PPP）
```

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


完整示例：

```markdown
## 神经网络发展时间线

- **1943** — [[麦卡洛克-皮茨神经元|麦卡洛克与皮茨提出第一个神经元数学模型]]（001-012）
- **1949** — [[赫布学习|唐纳德·赫布提出突触可塑性学习规则]]（001-018）
- **1958** — [[感知机|弗兰克·罗森布拉特发明感知机]]（002-005）
- **1969** — [[感知机（书）|明斯基和佩珀特发表《感知机》，指出单层网络的局限性]]（003-022）
- **1986** — [[反向传播|鲁梅尔哈特等人发表反向传播算法论文，激活联结主义复兴]]（008-015）
- **2006** — [[深度信念网|辛顿提出深度信念网络，拉开深度学习时代帷幕]]（011-003）
- **2012** — [[AlexNet|克里兹赫夫斯基在 ImageNet 竞赛夺冠，深度学习获全面突破]]（013-008）
```

## 条目来源规则

```
来源优先级：
1. 已有 wiki 事件页（type=event）→ 用 [[事件页]] 链接
2. 已有 wiki 参考文献页（type=reference）→ 用 [[论文页]] 链接
3. 已有 wiki 人物页（type=person）→ 用 [[人物页|事件描述]] 链接
4. 书中有 PN 但尚无词条 → 用描述文字 + PN，留红链待建

每条条目必须有 PN（无 PN 则不列入）
年份从书中引文提取，以 corpus PN 为准
```

## 与 NEW7（跨章主题综合页）的区别

| | NEW7 thematic-synthesis | NEW27 timeline-page-build |
|--|------------------------|--------------------------|
| 叙述形式 | 散文段落 | 有序 bullet 时间线列表 |
| 内容深度 | 深度分析（多视角） | 简洁里程碑列举 |
| 结构单元 | 主题节（H2）| 年份条目（bullet）|
| 更新方式 | 需全文重写 | 追加新条目即可 |

## 质量规范

```
- 时间线页质量固定为 stub（结构页，不按内容页分级评价）
- 不参与 enrich 流程（内容已完整，只需按需追加新里程碑）
- 条目数建议：10-30 条（太少无意义，太多建议拆分子域）
```

## WU 说明

30 WU（corpus搜索关键里程碑 15 WU + 排序整理 10 WU + 格式化写入 5 WU）。