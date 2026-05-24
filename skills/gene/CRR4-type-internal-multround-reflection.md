---
id: CRR4-type-internal-multround-reflection
group: CRR
wu: 60
diff_limit: 每次只处理一个实体类型
sources: [shiji-kb]
applicable: true
scope: classical-chinese
origin: shiji-kb 史记实体按类型多轮反思纠错（2026-04，v2.6+），地名/官职/人名/邦国四类型完成，R2未分类驱动+R7白名单审计+L1-L5分层诊断；人名未分类2642→0（清零）；2026-05 提炼
tags: [evolve, detect, fix, entity, audit]
born: 2026-05-12---

# CRR4 type-internal-multround-reflection — 按类型多轮反思纠错

**定义**：对已完成分类的单个实体类型执行多轮（R1-R7）系统性反思，通过未分类驱动、白名单冲突审计、分层诊断（L1-L5）发现误标并修正，最终使该类型实体 100% 分类。

**与 CRR2 的区别**：CRR2 改的是源头类型标注（类型标错了）；本动作改的是分类结果（标对了类型但内部子类需要细分，或分类规则有盲区）。顺序：先 CRR2 → 再 CRR4。

## 核心主线

```
多轮反思（R1-R7）→ 发现误标 → 诊断（诊断A/B/C）→ 纠错
```

### 反思轮次（按产率排序）

| 轮次 | 名称 | 核心操作 | 历史产率 |
|-----|------|---------|---------|
| R2 | 未分类驱动 | dump_blank → 上下文分组 → 模式识别 | 最高 |
| R7 | 白名单审计 | 扫描死词+冲突词 | 官职35条冲突 |
| R3 | 低置信驱动 | evidence字段为空的词条上下文分析 | 中 |
| R6 | 高置信抽样 | cohort随机抽检，校验分类规则 | 低但重要 |
| R1/R4/R5 | 补充轮次 | 新白名单、新规则、跨类型反馈 | 按需 |

## 发现误标的8种途径

```python
DISCOVERY_METHODS = {
    'R2_unclassified': {
        'method': '导出未分类实体上下文，按共现特征分组',
        'script': 'python kg/entities/scripts/dump_blank_TYPE.py',
        'output': 'doc/entities/TYPE反思/第N轮_上下文.md',
        'example': {
            '官职R2': '260条未分类 → 发现102条人名误标',
            '地名R2': '52条空白 → 29条误标剔除+20处复合地名拆分',
            '人名R2': '2103→1803 → 白名单扩80条',
        }
    },
    'R7_whitelist_conflict': {
        'method': '扫描同一词是否出现在多个白名单中',
        'script': 'python kg/entities/scripts/audit_TYPE_whitelists.py',
        'diagnose': {
            '族内冲突': '同在MIS+PERSON_MIS → 误配，选主类删从类',
            '跨族冲突': '同在JIUQING+IDENTITY_MIS → 改源头或去弱类',
            '合理多标签': '司徒∈SANGONG+ANCIENT → 保留并文档说明',
        }
    },
    'R7_dead_words': {
        'method': '找出白名单有但entity_index无的条目',
    },
    'cross_feedback': {
        'method': '来自CRR1(03c)或CRR3(03f)的跨流程反馈',
    },
}
```

## 误标分层诊断（L1-L5）

```python
DIAGNOSTIC_LAYERS = {
    'L1': '直接误标（源头标注类型错误）→ 触发 CRR2 迁移',
    'L2': '白名单盲区（词汇未被规则覆盖，归入未分类）→ 补充白名单',
    'L3': '规则冲突（同一词被多条规则命中产生矛盾）→ 加 Guard 条件',
    'L4': '边界模糊（标注体系本身的定义不清晰）→ 更新类型定义文档',
    'L4.5': '章节兜底缺失（某章节的特殊用法未被覆盖）→ 加章节特化规则',
    'L5': 'alias-only（实体有别名但主词条未覆盖）→ 补全主词条',
}
```

## 纠错手段（三种）

```python
def apply_correction(diagnosis: str, entity: str, evidence: dict):
    """
    诊断A（源头错）→ 触发 CRR2，批量修改 tagged.md 中的类型标记
    诊断B（分类器错）→ 扩展白名单或调整分类规则
    诊断C（边界模糊）→ 新增误标子类 cat-*-mis，隔离待后续处理
    """
    if diagnosis == 'A_source_wrong':
        # 反向触发 CRR2 迁移
        return trigger_ref2_migration(entity)
    elif diagnosis == 'B_classifier_wrong':
        # 调整规则：白名单/Guard/L3
        return update_classification_rules(entity, evidence)
    elif diagnosis == 'C_boundary_blur':
        # 新增 mis 子类（如 cat-identity-mis、cat-person-mis）
        return create_mis_subcategory(entity)
```

## 完成标准

```python
COMPLETION_CRITERIA = {
    '未分类清零': '该类型实体未分类数量降至 0',
    '白名单无死词': '所有白名单条目在 entity_index 中均有对应',
    '白名单无冲突': '无词汇同时出现在多个互斥白名单中',
    '规则覆盖率': 'R6 抽样置信度 ≥ 95%',
}

# 历史成果
HISTORICAL_RESULTS = {
    '人名': '未分类 2642 → 0（2026-04-22 清零），白名单扩 500+ 条',
    '邦国': '204 条 100% 分类，11 类子类体系（侯国也算邦国 → cat-han-marquis）',
    '地名': '29 条误标剔除 + 20 处复合地名拆分',
    '官职': '新增 5 个 mis 子类，35 条白名单冲突修复',
}
```

## 候选下一个类型（按难度排序）

1. 典籍 book
2. 器物 artifact
3. 时间 time
4. 思想 concept
5. 修辞 rhetoric

## WU 说明

60 WU（R2 未分类导出与分析 20 WU + R7 白名单审计 10 WU + 分层诊断 15 WU + 纠错执行 10 WU + 完成标准验证 5 WU）。多轮反思中第一轮最重（20+ WU），后续轮次递减。
