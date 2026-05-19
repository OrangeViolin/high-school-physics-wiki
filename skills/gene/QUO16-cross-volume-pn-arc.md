---
id: QUO16-cross-volume-pn-arc
group: QUO
wu: 35
diff_limit: 每轮≤5个人物的PN弧线规划
sources: [shiji-kb]
scope: general
applicable: true
origin: three-body wiki中跨三卷本的人物（如罗辑、云天明）在选取引文时需要形成叙事弧线而非随机散点；单卷引文无法体现人物成长；2026-04 实践
tags: []
born: 2026-05-12
---

# QUO16 cross-volume-pn-arc — 跨卷PN引文弧线规划

**定义**：对跨越多卷/多册原著的核心人物或主题，在选取 `::: quote` 引文时，有意识地构建"起→转→结"的叙事弧线，而非从单一卷本或随机位置取引文，使引文组合本身就能呈现该人物/主题的发展轨迹。

## 为什么需要此动作

单个引文只能呈现一个时间点的状态。但对跨越3卷、150年叙事的人物（如罗辑），3-4条随机引文可能全部来自第二卷，无法体现：
- 第一卷中的普通人身份（起点）
- 第二卷中成为执剑人的转变（转折）
- 第三卷中解除威慑的历史性选择（结局）

**结果**：词条引文读起来像情节摘录，而非人物诠释。

## 弧线规划原则

```
三段弧线结构（标准）：
  起（1/3 引文）：人物的初始状态/本性/核心信念
  转（1/3 引文）：关键转折——改变人物的事件或顿悟
  结（1/3 引文）：最终状态/历史评价/命运定格

四段弧线（复杂人物，跨卷深度 ≥ 3）：
  引（可选）：人物出场前他人对其的评价（铺垫）
  起：初始状态
  转：转折点
  结：终局
```

## 引文选取算法

```python
def plan_pn_arc(slug: str, volumes: int = 3) -> list:
    """
    为跨卷人物规划 PN 弧线。
    返回各段应取的 PN 范围及选取标准。
    """
    arc_segments = []
    
    # 每个 segment 对应一个"叙事节点"
    arc_config = {
        1: {'label': '起点', 'target_volume': 1, 
            'criteria': '展示人物的初始身份与核心特质'},
        2: {'label': '转折', 'target_volume': round(volumes / 2),
            'criteria': '人物面临关键选择或发生重大改变的时刻'},
        3: {'label': '终局', 'target_volume': volumes,
            'criteria': '人物命运的最终定格或历史评价'}
    }
    
    for seg_id, config in arc_config.items():
        arc_segments.append({
            'segment': seg_id,
            'label': config['label'],
            'preferred_volume': config['target_volume'],
            'criteria': config['criteria'],
            'recommended_pn': None  # 由人工或 QUO10 验证后填入
        })
    
    return arc_segments
```

## 跨卷人物 PN 弧线示例（三体）

```yaml
# 罗辑的引文弧线规划
slug: 罗辑
arc:
  - segment: 起
    volume: 1  # 《三体》
    pn: "1-XX-XXX"
    note: "普通社会学教授，世俗而享乐，对宇宙文明毫无认知"
    
  - segment: 转
    volume: 2  # 《黑暗森林》
    pn: "2-XX-XXX"
    note: "悟出黑暗森林法则，成为最后的面壁者"
    
  - segment: 结
    volume: 3  # 《死神永生》
    pn: "3-XX-XXX"
    note: "老年执剑人，在宇宙末日前守候了数百年"
```

## 与其他 QUO 动作的协同

```
QUO16（规划阶段）：确定各段应取的 PN 位置和标准
  ↓
QUO10（校验阶段）：验证所选 PN 的语义确实符合弧线段定义
  ↓
FIX9（存在性阶段）：验证 PN 确实存在且文本匹配
  ↓
HKP42（完成保护）：写入后检查内容大小变化
```

## 引文数量建议

| 人物重要度 | 引文数量 | 弧线段数 |
|-----------|---------|---------|
| 主角（贯穿全卷）| 4-6条 | 4段（含"引"） |
| 核心配角（跨2卷）| 3条 | 3段 |
| 次要角色（单卷）| 1-2条 | 无需弧线规划 |

## 已知陷阱

| 陷阱 | 说明 | 解决 |
|------|------|------|
| 强行套弧线 | 单卷人物被强制分3段 | 单卷人物用普通 QUO 流程 |
| 弧线段定义主观 | "转折点"见仁见智 | 以作者明确写出的叙事节点为准 |
| 晚期作品 PN 稀疏 | 第3卷引文少于前两卷 | 允许"结"段引用他人对其评价 |

## WU 说明

35 WU（含弧线规划设计 10 WU + PN 候选搜索 10 WU + QUO10 语义验证 10 WU + 写入与格式化 5 WU）。每增加一个人物 +15 WU。
