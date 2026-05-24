---
id: CRR3-entity-boundary-repair
group: CRR
wu: 40
diff_limit: 每轮修复1个系统性误标模式族
sources: [shiji-kb]
applicable: true
scope: classical-chinese
origin: shiji-kb 史记实体标注边界错误综合反思（2026-03-19），发现诸X/群X等系统性切分错误75处；关键洞察：主动搜索已知模式远比启发式检测有效（误报率99.5% vs 精确命中）；2026-05 提炼
tags: [evolve, detect, fix, entity, batch]
born: 2026-05-12---

# CRR3 entity-boundary-repair — 实体边界错误综合反思

**定义**：对全库已标注实体执行边界切分错误检测与修复，重点通过**主动搜索已知系统性误标模式**（而非依赖启发式检测）发现真实错误，采用三阶段置信度分治修复。

**与 HKP40 的区别**：HKP40 是通用的三阶段修复框架；本动作专注于实体边界切分错误，包含启发式检测 → 已知模式主动搜索 → 白名单体系的完整方法论，以及**修饰词+实体整体标注**的核心规则。

## 核心洞察

```
初步检测（启发式）: 15,332 处候选 → 75 处真实错误（误报率 99.5%）
主动搜索（已知模式）: 直接命中 75 处，分 3 批次发现
  第1批（诸侯服）: 2 处 → 用户质疑 → 扩展规则
  第2批（诸X系列）: 59 处 → 用户提醒不要只查诸侯 → 再扩展
  第3批（群X+入臣）: 14 处
  
关键原则：不要过早满足于初步结果；系统性错误成批出现
```

## 两类边界错误

```python
BOUNDARY_ERROR_TYPES = {
    'segmentation': {
        # 修饰词与实体分离
        '诸〖;侯〗': '〖#诸侯〗',      # "诸"是修饰词，应与"侯"整体标注
        '诸〖^侯服〗': '〖#诸侯〗服',   # "侯服"不是词，切分错误
        '群〖;臣〗': '〖#群臣〗',       # "群"是修饰词
        '万〖#民〗': '〖#万民〗',       # 可能应整体
    },
    'classification': {
        # 边界正确但类型错误
        '入〖#臣〗': '入臣',             # "入臣"="臣服"，是动词不是名词
        '诸〖;将〗': '〖#诸将〗',        # "诸将"是身份群体，非官职
        '〖&秦〗': '〖◆秦〗',            # "秦"是邦国非氏族
    }
}
```

## 修复规则构建

```python
# 已验证的系统性误标修复规则
BOUNDARY_FIX_RULES = [
    # "诸X"系列（高频，共 59 处）
    {'pattern': r'诸〖;侯〗',     'replacement': '〖#诸侯〗',   'count': 28},
    {'pattern': r'诸〖;侯王〗',   'replacement': '〖#诸侯王〗', 'count': 20},
    {'pattern': r'诸〖;将〗',     'replacement': '〖#诸将〗',   'count': 11},
    {'pattern': r'诸〖\^侯服〗',  'replacement': '〖#诸侯〗服', 'count': 2},
    
    # "群X"系列（中频，共 10 处）
    {'pattern': r'群〖;臣〗',     'replacement': '〖#群臣〗',   'count': 2},
    {'pattern': r'群〖#臣〗',     'replacement': '〖#群臣〗',   'count': 1},
    {'pattern': r'群〖;公〗',     'replacement': '〖#群公〗',   'count': 2},
    {'pattern': r'群〖;公子〗',   'replacement': '〖#群公子〗', 'count': 3},
    {'pattern': r'群〖#弟〗',     'replacement': '〖#群弟〗',   'count': 1},
    {'pattern': r'群〖#母〗',     'replacement': '〖#群母〗',   'count': 1},
    
    # 动词语义（低频但重要）
    {'pattern': r'入〖#臣〗',     'replacement': '入臣',        'count': 4},
]
```

## 执行流程

### Step 1：启发式检测（发现候选）

```bash
# 8类潜在边界错误检测（高误报率，仅用于探路）
python scripts/detect_entity_boundary_errors.py
# 输出：logs/entity_boundary_errors_report.json（误报率约99.5%）

# 人工分析检测结果，提炼真实模式
# 然后用精确规则主动搜索
```

### Step 2：主动搜索已知模式（核心步骤）

```bash
# 搜索已知系统性误标模式（精确，直接批量）
grep -roh '诸〖[^〗]*〗' chapter_md/*.tagged.md | sort | uniq -c | sort -rn
grep -roh '群〖[^〗]*〗' chapter_md/*.tagged.md | sort | uniq -c | sort -rn
grep -roh '众〖[^〗]*〗' chapter_md/*.tagged.md | sort | uniq -c | sort -rn
grep -roh '列〖[^〗]*〗' chapter_md/*.tagged.md | sort | uniq -c | sort -rn

# 发现新模式 → 加入修复规则表
```

### Step 3：三阶段置信度修复

```python
def execute_boundary_repair(rules: list[dict], confidence: str) -> int:
    """
    Phase 1（高置信度）: 自动批量修复
    Phase 2（中置信度）: 生成 TSV 人工审查
    Phase 3（低置信度）: 记录待查，不修复
    """
    if confidence == 'high':
        # 自动批量应用，修复前自动备份
        return batch_apply_rules(rules, backup=True)
    elif confidence == 'medium':
        # 生成 TSV 审查表（含前后20字上下文）
        return generate_tsv_review(rules)
    else:  # low
        # 记录到 logs/boundary_errors_pending.md
        return defer_to_pending(rules)
```

## 白名单体系

```python
# 不应被检测为边界错误的固定词汇
BOUNDARY_WHITELIST = {
    'compound_identities': [
        '三公', '九卿', '五帝', '三王', '四夷', '五刑',
        '六国', '七国', '三晋', '五霸', '十二诸侯',
        '天子', '诸侯', '百姓', '万民',
    ],
    'compound_feudal': ['六国', '七国', '三晋', '战国'],
    'valid_suffixes': ['者', '之', '也', '矣', '乎', '哉'],
    # 动态更新：每次反思后将新发现的合法词汇加入
    # 路径：kg/entities/data/boundary_whitelist.json
}
```

## 验证

```bash
# 每批修复后必做
python scripts/lint_markdown.py chapter_md/*.tagged.md
git diff chapter_md/  # 人工抽检5-10处

# 回滚机制（如修复出错）
cp -r backups/boundary_fix_YYYYMMDD_HHMMSS/* chapter_md/
```

## WU 说明

40 WU（启发式检测 5 WU + 已知模式主动搜索 10 WU + 规则构建与分类 10 WU + 三阶段修复执行 10 WU + 验证与白名单更新 5 WU）。
