export const meta = {
  name: 'phase5z-reflection-parallel',
  description: 'Phase 5-Z: 三维深度反思并行 — 覆盖率/页面质量/洞察三路独立',
  phases: [
    { title: 'Coverage', detail: '5-Z-1 覆盖率反思' },
    { title: 'Quality', detail: '5-Z-2 页面质量反思' },
    { title: 'Insight', detail: '5-Z-3 洞察反思' },
    { title: 'Merge', detail: '合成综合结论' },
  ],
}

phase('Coverage')
log('5-Z-1: 覆盖率反思...')
const coverageResult = await agent(
  `执行覆盖率反思（5-Z-1），输出 logs/grow/phase5/coverage-audit.md。

## 操作步骤

1. **穷举类别缺口**（SCN10）：扫描全库章节，识别尚未建页的实体类目
   python3 -c "
import json, re
from pathlib import Path

pages = json.load(open('docs/wiki/pages.json'))
entries = {k: v for k, v in pages['pages'].items() if v.get('type') not in ('chapter', 'overview', 'list')}

# 统计各类型词条数
from collections import Counter
type_counts = Counter(v.get('type', '?') for v in entries.values())
print('=== 当前类型分布 ===')
for t, n in type_counts.most_common():
    print(f'{t}: {n}')
"

2. **章节覆盖分析**（SCN20）：
   python3 -c "
import json
pages = json.load(open('docs/wiki/pages.json'))
entries = {k: v for k, v in pages['pages'].items() if v.get('type') not in ('chapter', 'overview', 'list')}
chapter_refs = {}
for slug, meta in entries.items():
    ch = meta.get('chapter', None)
    if ch:
        chapter_refs.setdefault(ch, []).append(slug)
print('=== 各章节已建词条 ===')
for ch, slugs in sorted(chapter_refs.items()):
    print(f'Ch {ch}: {len(slugs)} 页 -> {slugs[:5]}...')
"

3. 输出报告，包含：
   - 高优先级缺口（候选 ≥ 5 且无页面）
   - 中优先级缺口（候选 2-4）
   - 建议下轮建设顺序

## 输出格式

写入 logs/grow/phase5/coverage-audit.md，格式：

\`\`\`markdown
# Phase 5 覆盖率反思报告

## 高优先级缺口
- 缺口描述

## 中优先级缺口
- 缺口描述

## 建议下轮建设顺序
\`\`\``,
  { label: '5-Z-1 coverage', phase: 'Coverage' }
)

phase('Quality')
log('5-Z-2: 页面质量反思...')
const qualityResult = await agent(
  `执行页面质量反思（5-Z-2），输出 logs/grow/phase5/quality-audit.md。

## 操作步骤

1. **质量分布统计**
   python3 -c "
import json
from collections import Counter
d = json.load(open('docs/wiki/pages.json'))
entries = {k: v for k, v in d['pages'].items() if v.get('type') not in ('chapter', 'overview', 'list')}
quals = Counter(v.get('quality', '?') for v in entries.values())
total = len(entries)
print(f'总词条: {total}')
for q in ('stub', 'basic', 'standard', 'featured', 'premium'):
    n = quals.get(q, 0)
    print(f'  {q}: {n} ({n/total*100:.1f}%)')
"

2. **识别 stub 页面**
   python3 -c "
import json
d = json.load(open('docs/wiki/pages.json'))
entries = {k: v for k, v in d['pages'].items() if v.get('type') not in ('chapter', 'overview', 'list')}
stubs = [(k, v.get('label', k)) for k, v in entries.items() if v.get('quality') == 'stub']
print(f'stub 页面: {len(stubs)}')
for s, l in stubs[:20]:
    print(f'  {s} ({l})')
"

3. **识别特色页面（featured/premium）**
   python3 -c "
import json
d = json.load(open('docs/wiki/pages.json'))
entries = {k: v for k, v in d['pages'].items() if v.get('type') not in ('chapter', 'overview', 'list')}
featured = [(k, v.get('label', k)) for k, v in entries.items() if v.get('quality') in ('featured', 'premium')]
print(f'featured+ 页面: {len(featured)}')
for s, l in featured[:15]:
    print(f'  {s} ({l})')
"

4. 运行 RSN3 跨页矛盾扫描（如有此脚本）：
   python3 wiki/scripts/rsn3_cross_page_contradiction.py --dry-run 2>/dev/null || echo "无 RSN3 脚本，跳过矛盾扫描"

## 输出格式

写入 logs/grow/phase5/quality-audit.md，格式：

\`\`\`markdown
# Phase 5 页面质量反思报告

## 质量分布
## 待提升页面（stub 清单）
## 特色页面列表
## 跨页矛盾发现（如有）
## 建议
\`\`\``,
  { label: '5-Z-2 quality', phase: 'Quality' }
)

phase('Insight')
log('5-Z-3: 洞察反思...')
const insightResult = await agent(
  `执行洞察反思（5-Z-3），输出 logs/grow/phase5/insight-audit.md。

## 操作步骤

1. **实体关联发现**（SCN26）：扫描全库，发现跨实体关联假设
   python3 -c "
import json
d = json.load(open('docs/wiki/pages.json'))
entries = {k: v for k, v in d['pages'].items() if v.get('type') not in ('chapter', 'overview', 'list')}

# 找被引用最多（关联最密集）的词条
backlinks_path = 'docs/wiki/backlinks.json'
import pathlib
if pathlib.Path(backlinks_path).exists():
    bl = json.load(open(backlinks_path))
    by_refs = sorted(bl.items(), key=lambda x: -len(x[1]))
    print('被引用最多的词条 Top 15:')
    for slug, refs in by_refs[:15]:
        label = entries.get(slug, {}).get('label', slug)
        print(f'  {label} ({slug}): {len(refs)} 次引用')
"

2. **List 页面盘点**：统计已有 list/overview 页面
   python3 -c "
import json
d = json.load(open('docs/wiki/pages.json'))
lists = [(k, v.get('label', k)) for k, v in d['pages'].items() if v.get('type') in ('list', 'overview')]
print(f'已有 List/Overview 页面: {len(lists)}')
for s, l in lists:
    print(f'  {s} ({l})')
"

3. **空白洞察列举**：手动反思 wiki 主要实体间的未覆盖关联
   从 pages.json 各类型分布推断可能的高价值聚合点
   python3 -c "
import json
from collections import Counter
d = json.load(open('docs/wiki/pages.json'))
entries = {k: v for k, v in d['pages'].items() if v.get('type') not in ('chapter', 'overview', 'list')}
types = Counter(v.get('type') for v in entries.values())
for t, n in types.most_common():
    print(f'  {t}: {n} 页 → 可建 {t} 聚合列表')
"

## 输出格式

写入 logs/grow/phase5/insight-audit.md，格式：

\`\`\`markdown
# Phase 5 洞察反思报告

## 已显式呈现的洞察（通过 List 页面、多视角节等）
## 发现但尚未建页的洞察（SCN26 候选）
## wiki 目前无法回答的问题
## 建议下轮优先处理
\`\`\``,
  { label: '5-Z-3 insight', phase: 'Insight' }
)

phase('Merge')
log('三维反思完成，写入综合报告...')

const results = [coverageResult, qualityResult, insightResult].filter(Boolean)

await agent(
  `三个维度的反思报告已写入：
1. logs/grow/phase5/coverage-audit.md
2. logs/grow/phase5/quality-audit.md
3. logs/grow/phase5/insight-audit.md

请读取三份报告的内容，然后写入综合摘要到 logs/grow/phase5/z-reflection-summary.md。

综合摘要格式：

\`\`\`markdown
# Phase 5 三维深度反思综合摘要

生成时间: ${new Date().toISOString().slice(0, 10)}

## 覆盖率现状
来自 coverage-audit.md 的核心结论

## 页面质量现状
来自 quality-audit.md 的核心结论

## 洞察现状
来自 insight-audit.md 的核心结论

## 综合建议
基于三个维度的综合行动建议
\`\`\`

先确认目录存在：mkdir -p logs/grow/phase5`,
  { label: 'write synthesis', phase: 'Merge' }
)

log('三维反思完成')

return {
  coverageFile: 'logs/grow/phase5/coverage-audit.md',
  qualityFile: 'logs/grow/phase5/quality-audit.md',
  insightFile: 'logs/grow/phase5/insight-audit.md',
  summaryFile: 'logs/grow/phase5/z-reflection-summary.md',
}
