---
id: NEW15-dream-round-proposal
group: NEW
wu: 60
diff_limit: 每次提案≤5个新基因
sources: [shiji-kb]
scope: general
applicable: true
origin: three-body Butler设计中的"梦境轮次"机制——每3次W5反思后，Butler回顾反思日志，发现重复困难并提案新基因；是Butler自我进化的核心路径；2026-04 实践
tags: []
born: 2026-05-12
---

# NEW15 dream-round-proposal — 梦境轮次：基因自提案

**定义**：Butler 每完成3次 W5（周五反思）后，自动触发一次"梦境轮次"——回顾反思日志中出现的重复困难、重复解决方案、重复报错，将其形式化为新的基因提案，提交人工审核后写入技能库。

## 为什么需要此动作

基因库的持续扩展依赖两个路径：
1. **人工发现**：人类观察 Butler 行为后提炼（慢，依赖人力）
2. **自动提案**（本动作）：Butler 回顾自己的困难并提案（快，低人力成本）

梦境轮次是路径2的实现机制。其核心逻辑：**"凡是你第三次遇到同一个困难，就说明这个困难需要一个基因来解决。"**

## 触发条件

```python
W5_REFLECTION_COUNT = 0  # 全局计数器

def should_trigger_dream_round() -> bool:
    return W5_REFLECTION_COUNT % 3 == 0 and W5_REFLECTION_COUNT > 0
```

## 梦境轮次执行流程

```
步骤1：汇集反思日志
  读取最近 3 次 W5 反思记录
  + 读取最近 21 天的 butler daily log
  + 读取 orphan_rounds.jsonl（孤立轮次）

步骤2：模式识别
  → 找出出现 ≥ 3 次的"困难描述"
  → 找出出现 ≥ 3 次的"临时解决方案"（被重复发明的轮子）
  → 找出出现 ≥ 2 次的错误类型

步骤3：提案生成
  → 为每个高频模式生成基因草稿
  → 草稿包含：id/group/wu估算/diff_limit/origin

步骤4：人工审核
  → 将提案写入 wiki/memory/dream-round-proposals.md
  → 等待人工批准/修改/拒绝

步骤5：写入技能库
  → 对批准的提案，创建正式 skills/gene/*.md 文件
  → 更新 README.md
```

## 模式识别算法

```python
from collections import Counter
import json, pathlib, re

def identify_recurring_patterns(log_dir: str = 'wiki/logs/butler') -> dict:
    """从反思日志中识别高频困难模式"""
    
    difficulty_mentions = []
    solution_patterns = []
    error_types = []
    
    # 读取 W5 反思日志
    for f in pathlib.Path(log_dir).glob('w5_reflect_*.md'):
        content = f.read_text()
        
        # 提取"困难"相关句子
        difficulty_sentences = re.findall(
            r'(?:困难|挑战|问题|障碍|无法|失败)[^。\n]{5,50}[。\n]',
            content
        )
        difficulty_mentions.extend(difficulty_sentences)
        
        # 提取临时解决方案（"临时"/"手动"/"特殊处理"）
        temp_solutions = re.findall(
            r'(?:临时|手动|特殊处理|绕过|变通)[^。\n]{5,50}[。\n]',
            content
        )
        solution_patterns.extend(temp_solutions)
    
    # 统计频次（粗粒度：按关键词聚类）
    difficulty_counter = Counter()
    for s in difficulty_mentions:
        # 提取关键词（去掉频繁词）
        keywords = extract_keywords(s)
        difficulty_counter[' '.join(sorted(keywords))] += 1
    
    return {
        'recurring_difficulties': [
            {'pattern': p, 'count': c}
            for p, c in difficulty_counter.most_common(10)
            if c >= 3
        ],
        'recurring_solutions': solution_patterns,
    }
```

## 提案草稿格式

```markdown
## 梦境轮次提案 — [日期]

### 提案一：[临时ID]-[描述]

**发现来源**：W5反思 #N, #N+3, #N+6 均出现 "XXX困难"
**建议 group**：HKP / FIX / QUO / NEW
**建议 WU**：XX
**核心逻辑**：
  [2-3句描述这个基因应做什么]
**draft origin**：
  [具体是哪3次反思中的哪段描述触发了此提案]

**人工决策**：[ ] 批准  [ ] 修改后批准  [ ] 拒绝
**拒绝理由**（若拒绝）：___
```

## 与现有基因的去重

```python
def check_proposal_uniqueness(proposal_summary: str, 
                               readme_path: str) -> bool:
    """检查提案是否与现有基因重复"""
    existing = pathlib.Path(readme_path).read_text()
    # 关键词重叠检测（简单实现）
    proposal_keywords = set(extract_keywords(proposal_summary))
    existing_entries = re.findall(r'\| [A-Z]+\d+ .+', existing)
    
    for entry in existing_entries:
        entry_keywords = set(extract_keywords(entry))
        overlap = len(proposal_keywords & entry_keywords) / len(proposal_keywords)
        if overlap > 0.6:
            return False  # 疑似重复
    return True
```

## 历史效果记录

```
梦境轮次 #1（2026-04）：
  触发: 3次W5均提到"多实例锁冲突"
  提案: HKP44-multi-instance-lock
  批准: ✅
  
梦境轮次 #2（2026-04）：
  触发: 孤立轮号问题 x3次
  提案: HKP45-stale-lock-cleanup
  批准: ✅
```

## WU 说明

60 WU（含日志汇集 10 WU + 模式识别 15 WU + 提案生成 20 WU + 去重检查 5 WU + 整理提案文档 10 WU）。
