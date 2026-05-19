---
id: PRE4-temporal-anchor
group: PRE
wu: 50
diff_limit: 输出文件≤1个
sources: [shiji-kb]
scope: classical-chinese
applicable: true
origin: shiji-kb docs/reports/year_disambiguation_final_20260402.md + skills/SKILL_03g_时间实体消歧.md，2026-05（覆盖率从22.5%→76.87%的五层消歧经验）
tags: []
born: 2026-05-17
---

# PRE4 temporal-anchor — 叙事年份锚定（叙事年→公元年映射）

**定义**：将历史文本中的叙事年份表达（"元年"、"建元三年"、"二年"等）映射到精确公元年份，建立 `year_ce_map.json` 数据库，为 wiki 时间轴功能、事件页面年代标注、以及按时代分类检索提供基础数据。

## 问题背景

历史文本中的时间表达高度上下文依赖：

```
"元年，…… 二年，…… 三年，……"
→ 这是哪位君主的第几年？公元哪年？
```

单纯正则提取无法解答，需要对每个年份引用进行消歧。

## 五层消歧策略（按置信度递减）

### 第一层：era_name（年号映射）

直接匹配已知年号：
```
建元元年  →  汉武帝建元元年 → 公元前 140 年
太初元年  →  汉武帝太初元年 → 公元前 104 年
```

**覆盖**：有明确年号的段落（置信度最高）

### 第二层：nearby_ruler（邻近统治者）

在时间表达前后 120 字符内，寻找人名/官职标注：
```
〖@齐桓公〗 …（120字内）… 〖%三年〗  →  齐桓公三年
```

**关键参数**：搜索范围默认 120 字符（初版 60 字符覆盖率低，扩大后 +279 条）

### 第三层：sequential（序列推导）

当连续出现 `元年 → 二年 → 三年` 序列时，从已知的起点向后推导：
```
元年（已知=公元前 180）
    → 二年 = 公元前 179
    → 三年 = 公元前 178
```

**容错**：允许 ±5 年跳跃（史书记载可能有跳年）

### 第四层：table_row（年表表格行解析）

对年表章节（十二诸侯年表、六国年表等），每行对应固定公元年：
```
year_state_map.json: {公元年: {国家: [君主, 在位年]}}
[rX] 行  →  ce_year = row_to_year[X]
单元格内  →  "元年/二年/…" → 推算具体年份
```

**覆盖贡献**：贡献了 69.9% 的映射（4654/6655 条）

### 第五层：raw_nearby（原始邻近，无验证）

用于上古时期（无明确年号+无法序列推导）：保留 `ruler_key` 而不分配 `ce_year`，记录 `method: raw_nearby`。

## 执行步骤

### 步骤一：建立君主在位期数据

```bash
# 从年表章节提取君主在位数据
python kg/events/scripts/build_year_map.py

# 检查覆盖基线
python3 -c "
import json
data = json.load(open('kg/chronology/data/year_ce_map.json'))
total = sum(sum(len(p) for p in ch.values()) for ch in data.values())
print(f'已映射: {total} 条')
"
```

**输出文件**：
- `reign_periods.json`：390 个君主的在位年份
- `year_state_map.json`：635 年的诸侯国映射

### 步骤二：运行五层消歧

```bash
python kg/events/scripts/disambiguate_years.py

# 输出：year_ce_map.json (6648+ 条)
# 结构：{ 章节ID: { 段落ID: { "表面文本": { "ce_year": -140, "ruler": "武帝", "method": "era_name" } } } }
```

### 步骤三：覆盖率分析与优化

```bash
python3 -c "
import json
data = json.load(open('kg/chronology/data/year_ce_map.json'))
methods = {}
for ch in data.values():
    for para in ch.values():
        for item in para.values():
            m = item.get('method', 'unknown')
            methods[m] = methods.get(m, 0) + 1
for m, c in sorted(methods.items(), key=lambda x: -x[1]):
    print(f'{m}: {c}')
"
```

**shiji 项目最终覆盖率**：76.87%（从初始 22.5% 提升 54.4 个百分点）

**提升策略**：
- 第一轮：实现表格解析器 (+54%，最大单步提升)
- 第二轮：扩展 CHAPTER_STATE 配置 (+2%)
- 第三轮：扩大 nearby_ruler 搜索范围 60→120 (+4%)

### 步骤四：生成时间轴

```bash
python kg/events/scripts/generate_timeline_html.py
# 输出：docs/entities/timeline.html (897年跨度，6541文本引用，3082事件)
```

## 在 ai-history 的适用场景

ai-history wiki 可建立类似的**年份锚定系统**，用于：
1. **人物生卒年标注**：将书中提到的"1950年代"→具体年份
2. **事件时间轴**：建立 AI 里程碑时间轴页面（`list` 或 `event` 类型）
3. **时代分类**：按十年自动分组页面（1950s/1960s/…/2020s）

ai-history 的简化版（无年表章节，直接用 era 字段）：
```python
# 简化版：从 pages.json 的 era/born/died 字段聚合
pages = json.load(open('docs/wiki/pages.json'))
timeline = {}
for slug, info in pages['pages'].items():
    if info.get('born'):
        year = int(info['born'])
        decade = f"{year // 10 * 10}s"
        timeline.setdefault(decade, []).append(slug)
```

## 已知限制

| 场景 | 覆盖率 | 原因 |
|------|--------|------|
| 有年号的章节 | ~95% | era_name 精准覆盖 |
| 年表章节 | ~70% | table_row 解析 |
| 上古/神话时期 | ~5% | 无可靠公元年对应 |
| 纯天文历法章节 | ~0% | 特殊格式无法处理 |

## WU 说明

50 WU（含基础数据构建 20 WU + 消歧脚本调试 20 WU + 覆盖率验证 10 WU）。
