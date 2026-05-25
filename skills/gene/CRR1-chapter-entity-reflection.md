---
id: CRR1-chapter-entity-reflection
group: CRR
wu: 50
diff_limit: 每次只处理一章
sources: [shiji-kb]
applicable: true
scope: classical-chinese
origin: shiji-kb 史记实体标注四轮按章反思实践（2026-03至04），每章平均30-80处修正，形成134条规律库（A/B/C/D/E五区）；2026-05 提炼
tags: [evolve, detect, fix, entity, audit]
born: 2026-05-12
---

# CRR1 chapter-entity-reflection — 按章实体标注反思

**定义**：对已完成实体标注的单章文件执行深度反思审查，检测并修正类型误标、边界错误、遗漏实体，产出单章报告并将新发现规律写回规律库。**核心约束**：只改标注符号，不改原文字符；严禁修改动词标注格式。

## 质量基线

- 正常章节（300-1000行）预期 **30-80 处修正**
- 低于 20 处 → 需再次逐段复查
- 每批完成后：`lint_text_integrity.py` 必须通过（0处实质差异），该脚本位于 shiji-kb/scripts/，非 memex 内置

## 执行协议（五步）

```python
REFLECTION_STEPS = [
    'Step0_read_rules',      # 读取规律库（含章节类型定向激活）
    'Step1_format_scan',     # 旧格式残留 + 嵌套标注 + 边界损坏
    'Step2_review_existing', # 现有标注逐段审查（人名/官职/时间/制度/地名各类型）
    'Step3_missing_check',   # 遗漏检查（生物/刑法/器物/典籍/天文等高频遗漏）
    'Step4_single_char',     # 单字人名消歧（时代交叉/汉姓约定/歧义无法消解）
]
```

## Step 0：规律库读取与章节类型激活

```python
CHAPTER_TYPE_RULES = {
    '本纪类': ['A8', 'A91', 'D5'],          # 时长消歧、享国批量
    '年表类': ['A27', 'A30', 'A31', 'B7', 'D6'],  # 军事动词、B7六类规则
    '世家类': ['A87', 'A108', 'A110', 'A116'],     # 主人公消歧无豁免
    '河渠平准货殖': ['D3', 'D4'],             # 数量词密度、车字器物
    '医学章': ['D1', 'D2', 'D11'],            # 脉名禁地名
    '自序（130）': ['A78', 'A79'],            # 学派统一、序目篇名不标注
    '汉赋章节': ['B7'],                       # 族群误标专项
    '所有章节': ['E3', 'E4', 'E5'],           # 半角引号扫描+修复
}

def activate_domain_rules(chapter_type: str) -> list[str]:
    """返回该章节类型需要优先激活的规律ID列表"""
    base = CHAPTER_TYPE_RULES.get('所有章节', [])
    specific = CHAPTER_TYPE_RULES.get(chapter_type, [])
    return base + specific
```

## Step 1：格式与边界扫描

```bash
# 标注格式检查（未闭合/空标注）
python scripts/lint_markdown.py chapter_md/NNN_*.tagged.md

# 边界损坏检测（标注内含句号/逗号）
grep -n '〖@[^〗]*[，。、；：]' chapter_md/NNN_*.tagged.md

# 半角引号扫描（E3 防护）
grep -nP '["'"'"'`]' chapter_md/NNN_*.tagged.md

# 嵌套标注检查（刑法动词被错误嵌套）
grep -n '〖\[.*〖\[' chapter_md/NNN_*.tagged.md
```

**典型嵌套错误**（"当斩"被错误拆分）：
```
〖[当〖[斩〗〗 → 〖[当斩〗
〖[系狱〗〖[当〖[死〗〗 → 〖[系狱〗〖[当死〗
```

## Step 2：现有标注审查（各类型常见误标）

```python
MISCLASSIFICATION_PATTERNS = {
    '人名→邦国': '单字邦国名（赵/韩/魏/秦/齐）用于"伐X"/"与X攻"语境',
    '人名→氏族': '〖@X〗氏/宗/孤 → 应为 〖&氏族〗',
    '官职→身份': '天子/皇帝/太后/陛下/诸侯 → 应为 〖#身份〗',
    '时间→不标': '时长（岁馀/月馀/数月/百岁）→ 不标注',
    '制度→刑法': '五刑/弃市/城旦/车裂 → 应为 〖[刑法〗',
    '制度→思想': '仁义/王道/五德 → 应为 〖_思想〗',
    '地名→邦国': '秦/汉/齐（政治实体语境）→ 应为 〖◆邦国〗',
    '地名→不标': '方位副词（东北/西南）→ 不标注',
}
```

## Step 3：遗漏检查（高频遗漏类型）

```python
OMISSION_HOTSPOTS = {
    '人名遗漏': [
        '段落内已标注人名的后续省称',
        '修饰语位 "X大祖也"/"X之子" 中的X',
        '"以X为Y"中的X',
    ],
    '官职遗漏': [
        '拜X为Y/封X为Y 中的Y',
        '具体官名独立出现（丞相/太守/将军）',
    ],
    '其他遗漏': {
        '生物〖+〗': '蝗/马/牛/鱼/虎/象/草木',
        '刑法〖[〗': '弃市/诛/坑/车裂/族诛/大辟',
        '器物〖•〗': '金/玉/印/剑/鼎/节/玺',
        '典籍〖{〗': '"《X》曰"/"作《X》"',
    }
}
```

## 核心约束（不可违反）

```python
HARD_CONSTRAINTS = [
    # 约束1：只改标注符号，不改原文字符
    '禁止增字: 族 → 〖[族诛〗  # 增加了"诛"字',
    '禁止删字: 〖;妇人〗 若有误 → 只去掉〖;〗符号，还原为"妇人"',
    
    # 约束2：严禁修改动词标注格式（最高优先级 A70）
    '禁止: ⟦◈伐⟧ → 〖[伐〗  # 动词格式↔实体格式不可互换',
    '禁止: 〖[攻〗 → ⟦◈攻⟧  # 只能用专用迁移工具',
    '正确: 看到 ⟦◈⟧/⟦◉⟧/⟦○⟧ → 保持不变',
]
```

## 完成后操作

```python
def post_reflection_steps(chapter_id: str, round_num: int):
    """
    1. lint_text_integrity.py 验证（须返回 0处实质差异）
    2. 写单章报告到 doc/entities/第{round_num}轮按章实体反思/
    3. 新规律写回 skills/references/SKILL_03c1-v2-rules.md 对应分区末尾
    """
    verify_cmd = f'python scripts/lint_text_integrity.py chapter_md/{chapter_id}_*.tagged.md'
    report_path = f'doc/entities/第{round_num}轮按章实体反思/{chapter_id}_第{round_num}轮反思报告.md'
    rules_path = 'skills/references/SKILL_03c1-v2-rules.md'
    return verify_cmd, report_path, rules_path
```

## 输出格式

| 修正类别 | 数量 |
|---------|------|
| 边界/格式修复 | N处 |
| 类型误标修正 | N处 |
| 遗漏补充 | N处 |
| 单字名消歧 | N处 |
| **合计** | **N处** |

## WU 说明

50 WU（规律库读取+激活 10 WU + 格式扫描 5 WU + 标注审查 20 WU + 遗漏检查 10 WU + 报告写回 5 WU）。每章独立计算。
