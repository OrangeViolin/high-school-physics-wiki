---
id: MTD4-practice-distill
group: MTD
wu: 20
diff_limit: 每轮≤5 个 memory/skill 更新
sources: [shiji-kb]
applicable: true
priority: M-P1
scope: general
tags: [rule]
born: 2026-05-17
---

# MTD4 practice-distill — 实践知识持续沉淀

**定义**：将实践中的经验教训持续沉淀为方法论——扫描近期经验教训 → 分类 → 合并到 memory 文件 → 提取标准化方法论 → 更新相关 skill/规范。与 MTD1 的区别：MTD1 是一次性创建 skill 页，MTD4 是持续捕捉→精炼→固化的循环。

## 与 MTD1 的区别

| | MTD1 | MTD4 |
|--|------|------|
| 目标 | 一次性创建 skill 页面 | 持续捕捉→精炼→固化 |
| 触发 | 发现需要标准化的新领域 | 每次操作后或定期触发 |
| 产出 | 完整的 skill 定义+模板 | memory 更新或 skill 微调 |
| 粒度 | 全技能体系 | 单条规则/方法论/经验 |

## Cycle

1. **收集**：回顾近期 FIX/enrich/日常操作中发现的教训和模式，记录原始观察
2. **去重**：检查已有 memory 文件和 skill 中是否已记录了同类经验
3. **分类**：判断沉淀层次——
   - **规则级**（明确可操作的约束）→ 更新到对应 skill
   - **方法论级**（模式/流程/策略）→ 更新到指南文档
   - **知识级**（背景/原理/解释）→ 更新到 memory 文件
4. **写入**：按分类结果写入对应位置，保持语言简洁、可操作
5. **前置检查**：下次执行本 action 前先 check 有无新的待沉淀项

## 分类判断标准

```python
def classify_lesson(text: str) -> str:
    """判断经验教训的沉淀层级"""
    # 规则级：包含"必须/禁止/不能/需要"等模态动词
    if any(w in text for w in ['必须', '禁止', '不能', '需要', '确保', '不得']):
        return 'rule'
    # 方法论级：包含流程描述或模式命名
    if any(w in text for w in ['流程', '方法', '策略', '模式', '步骤', '先...再...']):
        return 'methodology'
    # 知识级：解释性、背景性内容
    return 'knowledge'
```

## 输出格式

每次执行记录以下内容到 `docs/practice-distill-log.md`：

```
## YYYY-MM-DD
- 源操作: [FIX/enrich/其他]
- 发现: [一句话描述]
- 分类: [rule/methodology/knowledge]
- 去向: [具体文件名+位置]
- 状态: [已写入/待定/重复(跳过)]
```

## WU 说明

20 WU（收集 4 WU + 去重 3 WU + 分类 3 WU + 写入 7 WU + 前置检查 3 WU）。增量批次 10 WU/轮。
