---
id: PRE8-chapter-semantic-sectioning
group: PRE
wu: 50
diff_limit: 每章≤30行新增
sources: [shiji-kb]
scope: classical-chinese
applicable: true
priority: P-P1
tags: [edit]
born: 2026-05-14
---

# PRE8 chapter-semantic-sectioning — 章节语义分节

**定义**：对无分节的原文章节页面，通过语义分析插入 H2/H3 节标题，提升可读性。与 HKP29 的区别：HKP29 切分长段落而非插入节标题。

## 与 HKP29 的区别

| 维度 | HKP29 (长段落切分) | PRE8 (语义分节) |
|------|--------------------|-----------------|
| 操作对象 | 段落内部 | 章节整体结构 |
| 产出 | 短段落 | 带标题的多节结构 |
| 修改单位 | 段落边界 | 节标题 (H2/H3) |
| 前置条件 | 段落过长 (>200字) | 章节无分节或分节不合理 |

## 语义边界识别标志

```python
BOUNDARY_SIGNALS = {
    'time_jump': [
        r'^(是年|明年|翌年|同年|后|此前|自此)',
        r'^(及至|及于|至|到了|进入)\w+[年间]?',
        r'^\d{4}年',
    ],
    'event_transition': [
        r'^初，', r'^先是，',  # 追叙标记
        r'^时，', r'^当是时',  # 时间副词
        r'^(会|适|值|逢)',     # 偶发事件标记
    ],
    'topic_switch': [
        r'^(又|复|再)言', r'^(且说|却说|话分两头)',
        r'^(此外|另有|至若|若夫|至于)',
        r'^(论曰|臣光曰|太史公曰|赞曰)',  # 史评标记
    ],
    'person_intro': [
        r'^[A-ZÀ-Ỹ][a-zà-ỹ]+[，,]\s*(字|号|世|本|少|初|及)',  # 人物初次登场
        r'^(初|少|年)\d+[，,]\s*',  # 人物生平起始
    ],
    'location_shift': [
        r'^(于是|遂|乃|即日|即)率|引|将|领|发',
        r'^[东西南北][进退征伐]',
    ]
}
```

## 执行步骤

### 步骤一：读取目标章节全文

- 通过 `wiki/scripts/edit_page.py` 获取页面原始内容（非渲染版）
- 确认当前分节状态（完全无分节 / 分节不足 / 分节不合理）
- 记录原始字符数和段落数

### 步骤二：语义分析识别内容边界

逐段分析并标记语义边界：

1. **时间跳转**：发现年份变化、季节更替、时间副词 → 标记为 H2 候选
2. **事件转换**：上一个事件叙述完毕进入新事件 → 标记为 H2/H3 候选
3. **话题切换**：从政治→军事、外交→内政等 → 标记为 H2 候选
4. **人物登场**：重要人物首次登场 → 标记为 H3 候选
5. **地点转移**：叙事地点发生变化 → 标记为 H3 候选

```python
def identify_section_boundaries(paragraphs, signals):
    """返回候选分界点列表 [(段落索引, 标题文本, 层级)]"""
    candidates = []
    for i, para in enumerate(paragraphs):
        for signal_type, patterns in signals.items():
            for pattern in patterns:
                match = re.match(pattern, para.strip())
                if match:
                    title = generate_title(para, signal_type)
                    level = 'H2' if signal_type in ['time_jump', 'event_transition', 'topic_switch'] else 'H3'
                    candidates.append((i, title, level))
                    break
    return candidates
```

### 步骤三：在适当位置插入 H2/H3 标题

插入规则：
- **H2**：重大时间跳转、主要事件转换、话题大类切换
- **H3**：人物登场、地点转移、次要话题切换
- H2 与 H3 交替使用，避免连续同级标题
- 每章 H2 不超过 8 个，总标题数不超过 20 个

标题命名规范：
- 以原文关键词为基础，不做抽象概括
- 标题长度 ≤ 15 字
- 不使用评价性语言（"重要转折"、"著名战役"）

```markdown
## 开篇：背景
...原文内容...

## 建兴二年战事
...原文内容...

### 诸葛亮首次北伐
...原文内容...
```

### 步骤四：检查是否破坏原文结构

- 确认所有原文段落完整保留
- 确认没有因插入标题意外合并/拆分段落
- 确认标题层级合理（不跳级，如 H2→H4）
- 对标点符号进行回溯检查

### 步骤五：验证无字符损失

```python
def verify_no_data_loss(original_text: str, sectioned_text: str) -> bool:
    """
    验证分节操作没有数据损失
    1. 去除标题行和空白符后比较原文
    2. 统计字数差异
    """
    orig_clean = re.sub(r'\s', '', original_text)
    sect_clean = re.sub(r'\s', '', sectioned_text)
    # 去除标题行
    sect_clean = re.sub(r'#{1,3}\s+.*?', '', sect_clean)
    return orig_clean == sect_clean
```

## 编辑方式

通过 `wiki/scripts/edit_page.py` 修改 wiki 页面，不得直接写文件。

```bash
# 编辑章节页，在指定行后插入节标题
python3 wiki/scripts/edit_page.py 第XX章 --operation insert --after-line NN --content "## 节标题"
```

## 质量要求

- 不得删除或修改原文任何字符
- 节标题必须来自原文语义（含原文关键词）
- 每章新增行数 ≤ 30 行
- 插入后章节逻辑清晰、层次分明

## WU 说明

50 WU / 章（全文读取 3 WU + 语义分析 20 WU + 标题设计 15 WU + 插入验证 8 WU + 无损检查 4 WU）。超过 100 段的章节加 15 WU。
