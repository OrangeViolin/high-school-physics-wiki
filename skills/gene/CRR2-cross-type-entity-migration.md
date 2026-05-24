---
id: CRR2-cross-type-entity-migration
group: CRR
wu: 35
diff_limit: 每轮≤1个源类型
sources: [shiji-kb]
applicable: true
scope: classical-chinese
origin: shiji-kb 史记实体标注跨类型迁移实践（v2.1-v2.5，14轮约15,400处），三阶段法（always/context/exclude），典型案例：〖;官职〗→〖#身份〗/〖=地名〗→〖◆邦国〗；2026-05 提炼
tags: [evolve, fix, entity, batch]
born: 2026-05-12---

# CRR2 cross-type-entity-migration — 跨类型实体迁移

**定义**：当发现某类实体标注存在系统性类型错误时，将源类型中的词汇整体迁移到目标类型，采用 always/context/exclude 三类分词表 + 两阶段执行策略。

**与 CRR4 的区别**：本动作改的是**源头标注**（类型标错了）；CRR4 改的是**分类结果**（标对了类但子类需要细分）。原则：**先 CRR2 清源头，再 CRR4 按类型反思**。

## 触发条件

```python
TRIGGER_CONDITIONS = [
    '发现某类型标注词汇中有大量属于另一类型',
    '新增实体类型时，需先清理存量误标再做新标注',
    'CRR4 过程中诊断出 "源头错" → 反向触发本动作',
]

# 历史案例（规模参考）
HISTORICAL_MIGRATIONS = {
    '〖;官职〗→〖#身份〗': '天子/太后/皇后/诸侯，~v2.3完成',
    '〖=地名〗→〖◆邦国〗': '政治实体语境下的秦/汉/齐，~200处 pending',
    '〖^制度〗→〖:礼仪〗': '礼/宗庙/社稷/封禅，~500处 pending',
    '数量类型新增': '存量迁移1,894处 vs 新标690处（迁移 > 新标）',
}
```

## 执行流程

### Step 1：侦察（统计现有分布）

```bash
# 统计源类型中所有词汇及出现次数
grep -roh '〖SOURCE_MARKER[^〗]*〗' chapter_md/ | sort | uniq -c | sort -rn

# 输出：全部不同词汇、出现次数、涉及章节数
```

### Step 2：词表三分类

```python
def classify_migration_candidates(word_freq_list: list) -> dict:
    """
    将候选词汇分为三类
    
    always_list:  在任何上下文中都属于目标类型，无歧义 → Phase1 自动替换
    context_list: 同一词汇在不同语境可能属于不同类型 → Phase2 TSV审查
    exclude_list: 确实属于源类型，不应迁移 → 保留原标注
    """
    return {
        'always': [],   # 格式：(词汇, 出现次数, 理由)
        'context': [],  # 格式：(词汇, 出现次数, 歧义说明)
        'exclude': [],  # 格式：(词汇, 保留理由)
    }

# 示例：〖;官职〗→〖#身份〗 三分类
EXAMPLE_MIGRATION = {
    'always': ['天子', '皇帝', '太后', '皇后', '陛下', '先帝', '先王'],
    'context': ['单于'],   # "单于"作为职衔和人名均有
    'exclude': ['丞相', '太尉', '御史大夫'],  # 确实是官职
}
```

### Step 3：Phase 1 自动替换（always_list）

```python
def execute_phase1_migration(
    always_list: list[str],
    source_marker: str,
    target_marker: str,
    chapter_dir: str
) -> int:
    """
    批量替换 always_list 中的词汇
    
    source_marker: 源类型标记字符（如 ';'）
    target_marker: 目标类型标记字符（如 '#'）
    
    替换后必做：
    1. lint_text_integrity.py（原文字符未变）
    2. lint_markdown.py（格式无破坏）
    """
    total_replaced = 0
    for word in always_list:
        pattern = f'〖{source_marker}{word}〗'
        replacement = f'〖{target_marker}{word}〗'
        # 执行批量替换，返回替换次数
        count = batch_replace_in_chapters(pattern, replacement, chapter_dir)
        total_replaced += count
    return total_replaced
```

### Step 4：Phase 2 TSV 审查（context_list）

```python
def generate_context_review_tsv(
    context_list: list[str],
    source_marker: str,
    chapter_dir: str,
    context_window: int = 20  # 前后各20字
) -> str:
    """
    生成 TSV 审查表，人工填写 decision 列
    
    格式：章节 | 行号 | 词汇 | 前文（20字）| 后文（20字）| decision（keep/change）
    """
    rows = []
    for word in context_list:
        occurrences = find_word_occurrences(word, source_marker, chapter_dir)
        for occ in occurrences:
            rows.append({
                'chapter': occ.chapter,
                'line': occ.line_num,
                'word': word,
                'before': occ.text[:context_window],
                'after': occ.text[-context_window:],
                'decision': '',  # 人工填写
            })
    return format_as_tsv(rows)
```

## 验证（每阶段必做）

```bash
# 原文完整性验证（实质差异必须为0）
python scripts/lint_text_integrity.py chapter_md/*.tagged.md

# 标注格式检查
python scripts/lint_markdown.py chapter_md/*.tagged.md

# 重建实体索引
python kg/entities/build_entity_index.py
```

## WU 说明

35 WU（侦察统计 5 WU + 词表三分类 15 WU + Phase1 自动执行 5 WU + TSV 生成 5 WU + 验证 5 WU）。context_list 的人工审查时间不计入 WU。
