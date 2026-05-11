---
name: skill-butler-9
description: 页面图式反思——为特定类型词条发现最优节结构
---

# SKILL W9: 页面图式反思

> 当同类型页面积累到 5 个以上时，butler 应对比高质量页面的节结构，发现共同模式，提炼出推荐图式，并将其写回 W3 质量标准供后续页面参考。

---

## 一、触发条件

| 条件 | 触发方式 |
|------|----------|
| 某类型（`type`字段）页面数量首次达到 5 个 | 自动触发（在 W5 反思轮内执行） |
| 某类型新增 `featured`/`premium` 页面 | 建议触发（非强制） |
| 用户指令 `W9 person` 等 | 手动触发（指定类型） |

**检查逻辑**（在 Step 3 周期任务检查中）：

```python
from pathlib import Path
import re

pages_dir = Path('wiki/public/pages')
type_counts = {}
for f in pages_dir.glob('*.md'):
    text = f.read_text(encoding='utf-8')
    m = re.search(r'^type:\s*(\S+)', text, re.MULTILINE)
    if m:
        t = m.group(1)
        type_counts[t] = type_counts.get(t, 0) + 1

# 达到5个的类型且尚无推荐图式 → 触发 W9
for t, count in type_counts.items():
    if count >= 5:
        print(f'类型 {t} 已有 {count} 个页面，建议运行 W9')
```

---

## 二、分析方法

### Step 1：收集同类型页面

```python
def collect_pages_by_type(page_type: str, pages_dir: Path) -> list[tuple[str, str, str]]:
    """返回 [(文件名, quality, 正文)]"""
    results = []
    for f in pages_dir.glob('*.md'):
        text = f.read_text(encoding='utf-8')
        if f'type: {page_type}' not in text and f'type:{page_type}' not in text:
            continue
        quality_m = re.search(r'^quality:\s*(\S+)', text, re.MULTILINE)
        quality = quality_m.group(1) if quality_m else 'stub'
        results.append((f.stem, quality, text))
    return results
```

### Step 2：提取节结构（仅 featured/premium 页面）

```python
def extract_h2_structure(text: str) -> list[str]:
    """提取正文中的 ## 节标题列表（去掉 frontmatter）。"""
    # 剥离 frontmatter
    body = re.sub(r'\A---\s*\n.*?\n---\s*\n', '', text, flags=re.DOTALL)
    return re.findall(r'^## (.+)', body, re.MULTILINE)
```

### Step 3：统计共同模式

```python
from collections import Counter

def find_common_schema(pages: list[tuple]) -> dict:
    """找出 featured/premium 页面中出现频率最高的节标题。"""
    high_quality = [(name, q, text) for name, q, text in pages
                    if q in ('featured', 'premium')]

    if len(high_quality) < 2:
        return {'note': '高质量样本不足（< 2），无法归纳图式'}

    all_sections = []
    for name, q, text in high_quality:
        sections = extract_h2_structure(text)
        all_sections.extend(sections)

    freq = Counter(all_sections)
    threshold = max(1, len(high_quality) // 2)  # 至少一半页面有该节
    common = [(s, c) for s, c in freq.most_common() if c >= threshold]
    return {
        'sample_size': len(high_quality),
        'threshold': threshold,
        'common_sections': common,
    }
```

---

## 三、输出：推荐图式

分析完成后，输出以下格式的推荐图式报告：

```
[W9] 类型 person 图式分析（样本: 5 个 featured/premium 页面）

共同节结构（出现 ≥ 3/5 页面的节）：
  100%  ## 生平
  100%  ## 主要贡献
   80%  ## 与《人工智能简史》的关联
   60%  ## 引文
   60%  ## 参见

推荐图式（按顺序）：
  1. ## 生平
  2. ## 主要贡献
  3. ## 与《人工智能简史》的关联
  4. ## 引文
  5. ## 参见

可选节（出现 < 60%）：
  - ## 师承与影响
  - ## 争议
```

### 各类型推荐图式模板

以下为当前各类型推荐图式（由 W9 分析生成，随页面积累动态更新）：

#### person（人物）

```markdown
## 生平
## 主要贡献
## 与《人工智能简史》的关联
## 引文
## 参见
```

#### concept（概念/技术）

```markdown
## 定义
## 历史沿革
## 核心原理
## 代表性成果
## 与相关概念的关系
## 参见
```

#### event（事件）

```markdown
## 背景
## 经过
## 参与者
## 影响与意义
## 参见
```

#### system（系统/程序）

```markdown
## 简介
## 技术原理
## 开发历程
## 成就与评价
## 参见
```

#### organization（机构/实验室）

```markdown
## 简介
## 历史
## 主要成员与研究方向
## 代表性成果
## 参见
```

---

## 四、将推荐图式写回 W3 质量标准

分析完成后，将推荐图式写入 W3 skill 文件对应位置：

```python
def write_schema_to_w3(page_type: str, schema: list[str], w3_path: Path) -> None:
    """
    在 W3 文件中找到对应类型的图式节，追加或更新推荐图式。
    格式：在 '### {type} 推荐图式' 节后写入。
    """
    text = w3_path.read_text(encoding='utf-8')
    marker = f'### {page_type} 推荐图式'

    schema_block = '\n'.join(f'  {i+1}. ## {s}' for i, s in enumerate(schema))
    new_section = (
        f'{marker}\n\n'
        f'（由 W9 自动生成，基于 {len(schema)} 个高质量页面分析）\n\n'
        f'```\n{schema_block}\n```\n'
    )

    if marker in text:
        # 替换现有图式（找到下一个 ### 或文件末尾）
        pattern = re.compile(
            rf'{re.escape(marker)}.*?(?=^### |\Z)',
            re.DOTALL | re.MULTILINE
        )
        text = pattern.sub(new_section, text, count=1)
    else:
        # 追加到文件末尾
        text = text.rstrip() + '\n\n' + new_section + '\n'

    w3_path.write_text(text, encoding='utf-8')
```

---

## 五、记账格式

```json
{
  "round": 87,
  "action": "w9-schema-analysis",
  "target": "person",
  "result": "accept",
  "sample_size": 5,
  "schema_sections": ["生平", "主要贡献", "与《人工智能简史》的关联", "引文", "参见"],
  "written_to": "SKILL_W3_Butler质量标准.md",
  "timestamp": "2026-05-08T16:00:00"
}
```

---

## 六、边界条件

- **样本不足**：同类型 featured/premium 页面 < 2 个时，跳过分析，记 skip，原因填"高质量样本不足"。
- **图式不强求**：推荐图式是参考，不是强制。新建页面可以有额外节，只要满足 W4 的质量标准即可。
- **动态更新**：每次同类型新增 featured/premium 页面后，可重新运行 W9 更新图式。旧图式不删除，追加"更新版"。

---

## 相关 Skill

- [W0 总则](SKILL_W0_Butler总则.md)
- [W4 评估与检验](SKILL_W4_Butler评估与检验.md)
- [W5 反思与自改](SKILL_W5_Butler反思与自改.md)
