---
id: PRE11-entity-annotation-pipeline
group: PRE
wu: 200
diff_limit: 每次≤1章
sources: [shiji-kb]
applicable: true
scope: classical-chinese
origin: shiji-kb docs/skills/SKILL_03_实体构建.md + SKILL_03a_实体标注.md，2026-05（18类Token标注五阶段流水线）
tags: []
born: 2026-05-12---

# PRE2 entity-annotation-pipeline — 实体标注五阶段流水线

**定义**：对原始古籍/历史文本进行系统性语义标注，建立结构化实体索引，为 wiki 建页提供高质量数据基础。包含从原始文本到可查询实体数据库的完整五阶段流水线。

**适用**：有**原始文本**需要从零建立实体索引的项目（shiji 类型）。已有书籍内容 wiki 项目（ai-history）不适用，收录为迁移参考。

## 五阶段流水线

```
原始文本(.txt)
    ↓ Phase 1: 文本准备
结构化 Markdown（带段落编号）
    ↓ Phase 2: AI 语义标注
18类 Token 标注文本（.tagged.md）
    ↓ Phase 3: 质量控制（三层验证）
验证通过的标注文本
    ↓ Phase 4: 实体提取+索引构建
entity_index.json（实体数据库）
    ↓ Phase 5: 消歧+年份映射
disambiguated entity index + year_ce_map.json
```

## Phase 1：文本准备

```bash
# 1. 拆分原始文本为章节
# 2. 添加 Purple Number 段落编号（[章.段] 格式）
# 3. 按内容语义划分小节（## 标题）
# 4. 验证编号无重复
python scripts/add_purple_numbers.py corpus/chapter_001.txt
```

**铁律**：文本准备阶段不进行任何实体标注，只做结构化。

## Phase 2：AI 语义标注

shiji 使用的 18 类实体类型体系（v2.5 格式）：

| 符号 | 类型 | 典型例 |
|------|------|--------|
| `〖@〗` | 人名 | `〖@刘邦〗` |
| `〖=〗` | 地名 | `〖=长安〗` |
| `〖;〗` | 官职 | `〖;丞相〗` |
| `〖#〗` | 身份 | `〖#诸侯〗` |
| `〖%〗` | 时间 | `〖%元年〗` |
| `〖◆〗` | 邦国 | `〖◆秦〗` |
| `〖&〗` | 氏族 | `〖&刘氏〗` |
| `〖^〗` | 制度/名物 | `〖^郡县制〗` |
| `〖~〗` | 族群 | `〖~匈奴〗` |
| `〖$〗` | 数量 | `〖$三万人〗` |
| （其他8类）| 典籍/器物/天文/神话等 | — |

**关键标注规则（避免最常见错误）**：
1. **人名 vs 官职**：唯一特指的人（含谥号）→ `〖@〗`；泛称任意一任 → `〖;〗`
2. **官职 vs 身份**：朝廷正式职衔 → `〖;〗`；社会地位/群体概念 → `〖#〗`
3. **严禁嵌套**：`〖;〖@人〗〗` 应拍平为 `〖;人〗`（保留外层）
4. **内联消歧**：同名异人用 `〖@显示名|规范名〗` 格式

**AI 标注 Prompt 要点**：
- temperature=0（确定性输出）
- 明确给出 18 类符号规范
- 要求"直接输出 Markdown，不加解释"
- 禁止修改原文任何字符

## Phase 3：质量控制（三层验证）

```bash
# 第一层：格式 lint（标注语法正确性）
python scripts/lint_markdown.py chapter_md/*.tagged.md

# 第二层：文本完整性验证（标注未修改原文）
python scripts/lint_text_integrity.py [章号]
# 通过标准：strip_all_tags(tagged) == original_txt（逐字比对）

# 第三层：人工抽检（随机抽 5-10 段，逐条核实分类）
```

**文本完整性铁律**：
- 标注只能**添加** `〖TYPE〗` 包裹符号，不能增删改任何原文字符
- 标点规范化（全角/半角）不算实质差异，可通过白名单豁免
- 发现实质差异→必须修复，优先级 P0

**白名单机制**：对已确认的正确校勘（如异体字选择），记录到 `lint_whitelist.txt`，格式：
```
章号 TAB 原文片段 TAB 标注片段 TAB 说明
```

## Phase 4：实体提取 + 索引构建

```bash
python kg/entities/scripts/build_entity_index.py
```

输出 `entity_index.json`（示例结构）：
```json
{
  "person": {
    "刘邦": {
      "count": 3847,
      "refs": [["001章", "1.3"], ["008章", "2.1"]],
      "aliases": ["汉高祖", "高皇帝", "沛公"]
    }
  }
}
```

**实体索引规模参考（shiji 130章）**：
- 人名：5,362 条目 × 36,393 次
- 邦国：206 条目 × 16,897 次
- 官职：1,533 条目 × 11,283 次
- 总计：15,331 实体，126,101 次标注

## Phase 5：消歧 + 年份映射

```bash
# 人名消歧（同名异人→章节级映射）
python kg/entities/scripts/disambiguate_names.py

# 时间实体消歧（叙事年→公元年，详见 PRE4）
python kg/events/scripts/build_year_map.py
```

## 已知陷阱

1. **边界错误**：修饰词被误切分（`诸〖;侯〗` 应为 `〖#诸侯〗`）→ 见 HKP40 三阶段修复
2. **时间/数量边界**：以"年"结尾的数字，需区分纪年（`〖%〗`）vs 时长（不标）
3. **章节信号 ≠ 归属**：同一人物在多国章节出现，不代表"属于"该国

## WU 说明

200 WU / 章（含 Phase 1~5 全流程）。实际分配：
- Phase 1（文本准备）：20 WU
- Phase 2（AI 标注）：80 WU
- Phase 3（质量控制）：60 WU
- Phase 4+5（索引构建）：40 WU
