---
id: EVV2-skeleton-synthesize
group: EVV
wu: 45
diff_limit: 写入 local/template/<type>-skeleton.md（每次一个类型）
sources: [memex]
applicable: true
priority: H-P2
scope: general
tags: [evolve, schema, skeleton, template]
born: 2026-05-18
---

# EVV2 skeleton-synthesize — 骨架合成与更新

**定义**：从指定类型中采样高质量页面，提炼共同节结构，合成或更新该类型的骨架模板（skeleton），写入 `local/template/<type>-skeleton.md`，作为 NEW 系列新建词条和 RFT2 重排节序的规范参照。

## 骨架与 schema 模板的区别

```
local/template/<type>-skeleton.md  ← EVV2 维护
  │  节标题 + 节顺序 + 简短说明（没有填充内容）
  │  示例：## 背景\n[描述人物早期经历]\n\n## 主要贡献\n...
  │
local/template/<type>-schema.md    ← MTD3 维护
     frontmatter 字段定义 + 高质量词条解构示例（有填充内容）
```

骨架是**结构约定**（where），schema 模板是**内容约定**（what + how）。

## 执行流程

```python
import json, pathlib, re
from collections import Counter

def synthesize_skeleton(page_type: str, pages_json: dict,
                        pages_dir: str, output_dir: str,
                        quality_threshold: str = 'standard') -> str:
    """
    合成类型骨架模板
    返回：写入路径
    """
    QUALITY_RANK = {'stub': 0, 'basic': 1, 'standard': 2,
                    'featured': 3, 'premium': 4}
    min_rank = QUALITY_RANK.get(quality_threshold, 2)

    # 1. 筛选高质量词条（quality >= standard）
    candidates = [
        slug for slug, info in pages_json.items()
        if info.get('type') == page_type
        and QUALITY_RANK.get(info.get('quality', 'stub'), 0) >= min_rank
    ]

    if len(candidates) < 3:
        candidates = [  # 降级：取 knowledge_value 最高的 10 个
            slug for slug, _ in sorted(
                [(s, i) for s, i in pages_json.items()
                 if i.get('type') == page_type],
                key=lambda x: x[1].get('knowledge_value', 0),
                reverse=True
            )[:10]
        ]

    # 2. 提取节结构
    h2_counter = Counter()
    h3_by_h2 = {}
    for slug in candidates[:20]:
        page_path = pathlib.Path(f'{pages_dir}/{slug}.md')
        if not page_path.exists():
            continue
        content = page_path.read_text()
        current_h2 = None
        for line in content.splitlines():
            if line.startswith('## '):
                current_h2 = line[3:].strip()
                h2_counter[current_h2] += 1
                if current_h2 not in h3_by_h2:
                    h3_by_h2[current_h2] = Counter()
            elif line.startswith('### ') and current_h2:
                h3 = line[4:].strip()
                h3_by_h2[current_h2][h3] += 1

    n = len(candidates[:20])
    # 3. 确定骨架节（≥40% 页面出现的 H2 节）
    skeleton_sections = [
        (h2, count) for h2, count in h2_counter.most_common()
        if count / n >= 0.4
    ]

    # 4. 生成骨架 Markdown
    lines = [
        f'<!-- local/template/{page_type}-skeleton.md -->',
        f'<!-- 由 EVV2 从 {n} 个高质量词条合成，阈值：{quality_threshold} -->',
        f'<!-- 最后更新：{{date}} -->',
        '',
        f'# {{label}}',
        '',
        '{一句话描述}',
        '',
    ]
    for h2, count in skeleton_sections:
        lines.append(f'## {h2}')
        lines.append('')
        lines.append(f'[{h2} 相关内容]（出现率 {count/n:.0%}）')
        # 加入频繁出现的 H3
        if h2 in h3_by_h2:
            for h3, c3 in h3_by_h2[h2].most_common(3):
                if c3 / n >= 0.25:
                    lines.append('')
                    lines.append(f'### {h3}')
                    lines.append('')
                    lines.append(f'[{h3} 相关内容]（出现率 {c3/n:.0%}）')
        lines.append('')

    skeleton_content = '\n'.join(lines)

    # 5. 写入文件
    output_path = pathlib.Path(f'{output_dir}/{page_type}-skeleton.md')
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(skeleton_content, encoding='utf-8')
    return str(output_path)
```

## 骨架输出示例（person 类型）

```markdown
<!-- local/template/person-skeleton.md -->
<!-- 由 EVV2 从 18 个高质量词条合成，阈值：standard -->
<!-- 最后更新：2026-05 -->

# {label}

{一句话描述}

## 背景

[人物早期背景、出身、教育经历]（出现率 82%）

## 主要贡献

[核心成就、代表性工作]（出现率 77%）

### 早期工作

[早期阶段的贡献]（出现率 44%）

### 晚期工作

[晚期阶段的贡献]（出现率 38%）

## 影响

[对后续研究/领域/文化的影响]（出现率 65%）

## 学界评价

[来自同行或历史的评价]（出现率 58%）

## 相关词条

[相关人物、机构、概念链接]（出现率 72%）
```

## 更新条件

骨架模板应在以下情况触发 EVV2 更新：
1. EVV1 报告发现高频节与现有骨架不符
2. 该类型词条数量增长 ≥50%（新词条带来新结构模式）
3. 类型定义发生变更（EVV3 字段演化后）
4. 明显的质量跃升（standard → featured 转化率 ≥20%）

## 执行日志

每次执行完毕后，在 `logs/gene-express/` 写入一个日志文件。

**文件名格式**：`YYYY-MM-DD-EVV2-<具体说明>.md`
例：`2026-05-18-EVV2-person-skeleton-updated.md`

**日志模板**：

```markdown
# EVV2 skeleton-synthesize 执行记录

**日期**: YYYY-MM-DD
**Wiki**: <wiki-name>
**类型**: <page_type>
**样本量**: N 个高质量词条（阈值：<quality_threshold>）

## 骨架节结构（写入路径：local/template/<type>-skeleton.md）

| 节名 | 出现率 | 是否纳入骨架 |
|------|--------|------------|
| ...  | ...%   | ✅ / ❌    |

## 与上一版骨架的差异

<若首次生成写"初次合成"；否则列出新增/删除/改名的节>

## 后续触发

- [ ] EVV3（若节结构变化涉及字段调整）
- [ ] RFT2（重排已有页面节序）
```

## WU 说明

45 WU（高质量词条筛选 8 WU + 节结构统计 15 WU + 骨架合成 12 WU + 写入 local/template/ 5 WU + 与 MTD3/EVV3 协调 5 WU）。
