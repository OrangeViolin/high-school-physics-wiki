---
id: NEW12-character-taxonomy
group: NEW
wu: 100
diff_limit: 每轮完成一个维度的分类
sources: [three-body]
scope: literary-fiction
applicable: true
origin: honglou 丫鬟体系精细分类实践；当单 tag 涵盖人物过多（>20）且内部差异显著时触发
tags: []
born: 2026-05-12
---

# NEW12 character-taxonomy — 人物多维度精细分类树

**定义**：当某个 `type: person` 的标签群体内部存在显著的多维度差异，而现有 tags 系统无法捕捉时，构建一个多维度精细分类树，通过增加细分 tag、frontmatter 字段或子群体页面来实现本体精化。

## 与 NEW10（实体本体构建）的区别

| | NEW10-entity-ontology-build | NEW12-character-taxonomy |
|---|---|---|
| 起点 | 从零构建分类体系 | 现有 tags 过于粗粒度，需要精化 |
| 方法 | 迭代反思法（10 轮）| 多维度矩阵分析 |
| 输出 | 完整分类树文档 | 新 tag 体系 + 精化建议 |
| 适用 | 新项目实体分类 | 成熟项目分类体系升级 |

## 触发条件

```
当满足以下全部条件时触发：
1. 某 tag 覆盖人物数量 > 20
2. 用户或 butler 反复需要区分该群体内的子类型
3. 现有 tags 无法精确检索到所需子类
4. 子类之间在 frontmatter 设计上有结构性差异
```

## 多维度分类矩阵

### 步骤一：确定分类维度

对目标群体，找出最有区分度的 2-3 个独立维度：

```
示例：丫鬟群体的分类维度
维度A：侍奉专属度
  - 专属丫鬟（固定侍奉特定主子）
  - 集体丫鬟（轮班或无固定主子）

维度B：叙事地位
  - 主要角色（有独立情节线）
  - 次要角色（仅配合主人情节）
  - 群像角色（作为背景存在）

维度C：身份等级
  - 大丫鬟（管理职能，近主子）
  - 普通丫鬟
  - 粗使丫鬟（低级劳动）
```

### 步骤二：建立分类矩阵

```python
# 将现有人物页按维度打分
characters = [
    {'name': '晴雯', 'exclusivity': '专属', 'narrative': '主要', 'rank': '大丫鬟'},
    {'name': '袭人', 'exclusivity': '专属', 'narrative': '主要', 'rank': '大丫鬟'},
    {'name': '鸳鸯', 'exclusivity': '专属', 'narrative': '主要', 'rank': '大丫鬟'},
    {'name': '翠墨', 'exclusivity': '集体', 'narrative': '次要', 'rank': '普通'},
    # ...
]
```

### 步骤三：设计细分 tag 方案

```yaml
# 新增细分 tag（在现有 tags 基础上叠加，不替换）
新 tag 体系（丫鬟示例）：
  - 丫鬟_大丫鬟    # 维度C
  - 丫鬟_专属      # 维度A
  - 丫鬟_主线      # 维度B（主要叙事）
  - 丫鬟_集体      # 维度A
```

### 步骤四：frontmatter 精化

```yaml
# 在大丫鬟类人物 frontmatter 增加
employer: [[主子名]]       # 服侍对象
rank_in_group: 大丫鬟      # 群体内等级
narrative_role: 主要角色   # 叙事地位
```

### 步骤五：迭代验证

```python
# 验证新分类体系是否满足查询需求
def validate_taxonomy():
    # 测试：能否精确检索"宝玉专属大丫鬟"？
    results = search(tags=['丫鬟_专属', '丫鬟_大丫鬟'], 
                    frontmatter={'employer': '贾宝玉'})
    assert len(results) >= 2  # 晴雯、袭人等
    
    # 测试：新分类是否与现有体系兼容？
    assert all('丫鬟' in p.tags for p in search(tags=['丫鬟_大丫鬟']))
```

## 输出物

1. **分类树文档**：`wiki/memory/character-taxonomy-[群体名].md`
2. **精化 tag 方案**：新 tag 名称及定义
3. **frontmatter 字段建议**：哪些字段需要标准化
4. **已分类人物清单**：每个人物的新分类标注

## 已知陷阱

| 陷阱 | 说明 | 解决 |
|------|------|------|
| 维度过多 | 3个以上维度产生笛卡尔积，tag 数量爆炸 | 只选最有区分度的 2 个维度 |
| 分类与叙事脱节 | 技术上精确的分类与读者理解不符 | 优先选读者关心的维度（命运、重要性）|
| 历史数据回填 | 已有 500 个人物页需要回填新 tag | 用脚本批量添加，人工抽检 |

## WU 说明

100 WU（含维度分析 20 WU + 矩阵建立 20 WU + tag 方案设计 20 WU + frontmatter 精化 20 WU + 验证迭代 20 WU）。
