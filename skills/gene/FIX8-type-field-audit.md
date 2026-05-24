---
id: FIX8-type-field-audit
group: FIX
wu: 30
diff_limit: 每轮≤50页修正
sources: [shiji-kb]
scope: general
applicable: true
origin: shiji-kb logs/reflection/issue_1_完整修复报告.md，2026-05（时间/数量类型混淆46处修复——用特征词扫描检测跨类型污染的方法论）
tags: [detect, fix, entity, frontmatter, edit]
born: 2026-05-12
---

# FIX8 type-field-audit — 页面类型字段系统性审计

**定义**：对 wiki 全库某一 `type` 分类的所有页面，通过**内容特征词**检测是否存在类型字段与实际内容不符的系统性错误，批量修正误分类页面。

## 与 HKP11-reclassify 的区别

| | HKP11-reclassify | FIX8-type-field-audit |
|---|---|---|
| 触发方式 | 发现单个页面类型错误 | 怀疑某类型有系统性误分 |
| 操作规模 | 逐页手动修正（≤5页/次）| 全库扫描某 type，批量发现 |
| 发现机制 | 人工判断 | **特征词列表**自动检测 |
| 典型场景 | "这页明显是 person 不是 concept" | "person 类里有多少页其实是 organization？" |

## 方法论来源

shiji Issue #1 修复流程：
1. 发现"有些地理范围被归类到了时间里"
2. 构建时间特征词列表 + 数量特征词列表
3. 扫描所有 `〖%时间〗` 标注，检测含数量特征词的条目
4. 发现 44 处（初扫）+ 2 处（复扫）= **46 处** 误分，涉及 22 章
5. 修复后验证：可疑标注从 2 种 → **0 种**

## 各 type 的特征词体系

### person 页面的内容特征
**应有特征**：born/died 年份、个人经历描述、所属机构、代表作品
**误分为 person 的信号**（可能应是 organization/concept）：
```
创始于、成立于、下属机构、研究领域、
成员包括、历任、总部位于
```

### organization 页面的内容特征
**应有特征**：成立年份、地点、隶属关系、代表人物
**误分为 organization 的信号**（可能应是 person/concept）：
```
出生于、毕业于、发明了、提出了、
获得诺贝尔奖、个人履历
```

### concept 页面的内容特征
**应有特征**：定义性描述、与其他概念的关系、应用场景
**误分为 concept 的信号**（可能应是 event/system/theory）：
```
发生于、标志着、导致了、于X年举行、（event信号）
是一个程序/系统、运行在、输入输出（system信号）
```

### event 页面的内容特征
**应有特征**：时间、地点、参与者、结果
**误分为 event 的信号**（可能应是 concept）：
```
是一种方法、广泛应用于、定义为、区别于
```

## 执行步骤

### 步骤一：选定审计目标类型

```bash
# 统计各 type 的页面数量，选择疑似有问题的类型
python3 -c "
import json
from collections import Counter
pages = json.load(open('docs/wiki/pages.json'))['pages']
types = Counter(p.get('type', 'unknown') for p in pages.values())
for t, c in types.most_common():
    print(f'{t}: {c}')
"
```

**触发条件**：某 type 数量异常多（可能其他类型内容混入），或随机质检发现该 type 中有明显误分页面。

### 步骤二：构建特征词列表

```python
# 各 type 的"不该有的特征词"
FOREIGN_FEATURES = {
    'person': ['成立于', '创建于', '总部', '下属部门', '研究小组'],
    'organization': ['出生于', '逝世于', '毕业于', '博士论文', '个人著作'],
    'concept': ['于.*年.*举行', '参与者包括', '导火索', '直接导致'],
    'event': ['是一种', '定义为', '广泛应用于', '基本原理'],
    'theory': ['是一个程序', '运行环境', '版本号', '代码实现'],
}
```

### 步骤三：全库扫描目标类型

```python
import json, re, pathlib

pages_data = json.load(open('docs/wiki/pages.json'))
target_type = 'person'  # 审计对象
foreign_words = FOREIGN_FEATURES[target_type]

suspect_pages = []
import sys
sys.path.insert(0, str(pathlib.Path('wiki/scripts')))
from page_utils import find_page_file

pages_root = pathlib.Path('docs/wiki/pages')
for slug, info in pages_data['pages'].items():
    if info.get('type') != target_type:
        continue
    # 读取页面内容
    page_file = find_page_file(slug, pages_root)
    if page_file is None:
        continue
    content = page_file.read_text()
    
    # 检测外来特征词
    found = [w for w in foreign_words if re.search(w, content)]
    if found:
        suspect_pages.append({
            'slug': slug,
            'current_type': target_type,
            'foreign_signals': found,
            'description': info.get('description', '')
        })

print(f"发现 {len(suspect_pages)} 个疑似误分类页面")
for p in suspect_pages[:20]:
    print(f"  {p['slug']}: 检测到 {p['foreign_signals']}")
```

### 步骤四：人工逐一确认

```bash
# 对每个疑似页面，读取完整内容后判断：
# 1. 确实是误分 → 确认新 type
# 2. 特征词是偶发引用 → 标记为"正确，加白名单"
# 3. 需要拆分 → 标记为"待处理"
```

### 步骤五：批量修正

```bash
# 对确认误分的页面，更新 type 字段
python3 wiki/scripts/edit_page.py 页面名 - --summary "FIX8: 类型字段纠正 person→organization" << 'EOF'
[更新 type 字段后的完整 frontmatter]
EOF
```

### 步骤六：反思验证

```python
# 修复后再次扫描，确认疑似页面归零
suspect_after = scan_type(target_type, foreign_words)
print(f"修复后疑似页面: {len(suspect_after)} (目标: 0)")
```

**shiji 经验**：反思脚本应跑到 `可疑标注: 0 种` 才算收敛，而非停留在"数量减少"。

## 白名单机制

扫描中发现的"假阳性"（特征词是合理引用）应记录白名单：

```
# wiki/memory/type-audit-whitelist.txt
图灵  # person页面中"创建了图灵测试"是描述其工作，不是org特征
深度学习  # concept页面中"由Hinton等人于2012年提出"是历史描述，不是event特征
```

## WU 说明

30 WU（含特征词列表设计 10 WU + 全库扫描 5 WU + 人工确认 10 WU + 批量修正 5 WU）。每次审计一个 type；全库 8 个 type 完整审计约 200-240 WU。
