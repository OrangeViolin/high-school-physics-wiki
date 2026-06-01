export const meta = {
  name: 'phase4-lint-parallel',
  description: 'Phase 4-A: 全库 Lint 扫描并行 — 4-A-1 格式 / 4-A-2 幻觉 / 4-A-3 语料自适应',
  phases: [
    { title: 'Format Scan', detail: '4-A-1 格式规范性扫描' },
    { title: 'Hallucination Scan', detail: '4-A-2 幻觉专项扫描' },
    { title: 'Corpus Scan', detail: '4-A-3 语料自适应扫描' },
    { title: 'Merge', detail: '合并报告与优先级分级' },
  ],
}

phase('Format Scan')
log('4-A-1: 格式规范性扫描...')
const formatResult = await agent(
  `执行全库格式规范性扫描（4-A-1），以 dry-run 模式运行，不修改文件。

## 检查清单

1. **零 PN 引注检测**（CHK14）：扫描所有非 chapter 页面，统计无任何行内 PN 引用的页面
   grep -rnoP '\\(\\d{1,3}-\\d{2,3}\\)' docs/wiki/pages/ --include="*.md" | cut -d: -f1 | sort -u | sed 's|.*/||;s|\\.md$||' > /tmp/pages_with_pn.txt
   对比 pages.json 中非 chapter 页面列表，找出无 PN 页面

2. **Frontmatter 完整性**（LNT3）：检查必填字段缺失
   python3 -c "
import json, re, os
from pathlib import Path
d = json.load(open('docs/wiki/pages.json'))
pages = d['pages'] if 'pages' in d else d
REQUIRED = ['id', 'type', 'label', 'description', 'quality']
issues = []
for slug, meta in pages.items():
    if meta.get('type') in ('chapter',):
        continue
    for k in REQUIRED:
        if k not in meta or not meta.get(k):
            issues.append(f'{slug}: 缺少 {k}')
print(f'共 {len(issues)} 个 frontmatter 问题')
for i in issues[:15]:
    print(f'  {i}')
"

3. **空 wikilink 检查**（LNT14）
   grep -rnP '\\[\\[\\s*\\]\\]' docs/wiki/pages/ --include="*.md" | head -15

4. **description 为空检查**（FLD1）
   python3 -c "
import json
d = json.load(open('docs/wiki/pages.json'))
pages = d['pages'] if 'pages' in d else d
missing = [k for k, v in pages.items() if v.get('type') not in ('chapter',) and not v.get('description')]
print(f'description 为空: {len(missing)} 页')
for m in missing[:10]:
    print(f'  {m}')
"

## 输出格式

\`\`\`
## 4-A-1 格式规范性扫描

[PASS/FAIL] CHK14 零 PN 检测: 零 PN 页数 / 阈值 5
[PASS/FAIL] Frontmatter 完整性: 缺字段页数
[PASS/FAIL] 空 wikilink: 数量
[PASS/FAIL] description 缺失: 数量

具体问题列表：
- slug: 问题描述
\`\`\``,
  { label: '4-A-1 format scan', phase: 'Format Scan' }
)

phase('Hallucination Scan')
log('4-A-2: 幻觉专项扫描...')
const hallucinationResult = await agent(
  `执行全库幻觉专项扫描（4-A-2），dry-run 模式，不修改文件。

## 检查清单

1. **裸断言密度**（QUO22）：扫描叙述句/PN 比例 > 5 的页面
   python3 -c "
import json, re
from pathlib import Path
pages = json.load(open('docs/wiki/pages.json'))
entries = {k: v for k, v in pages['pages'].items() if v.get('type') not in ('chapter', 'overview', 'list')}
high_ratio = []
for slug in entries:
    f = list(Path('docs/wiki/pages').rglob(f'{slug}.md'))
    if not f: continue
    text = f[0].read_text()
    # 粗略计算叙述句数（不含 blockquote、表格、frontmatter）
    body = re.sub(r'---.*?---', '', text, count=1, flags=re.DOTALL)
    body = re.sub(r'>.*', '', body)  # 去掉 blockquote
    sentences = len(re.findall(r'[。！？\\.!?]', body))
    pn_count = len(re.findall(r'\\(\\d{1,3}-\\d{2,3}\\)', body))
    ratio = sentences / max(pn_count, 1)
    if ratio > 5:
        high_ratio.append((slug, ratio))
print(f'裸断言密度 > 5: {len(high_ratio)} 页')
for s, r in sorted(high_ratio, key=lambda x: -x[1])[:10]:
    print(f'  {s}: ratio={r:.1f}')
"

2. **链式推理残留**（FIX6）：扫描 AI 推导句式
   grep -rnP '由此可见|综上所述|这说明了|换而言之|换言之|值得注意的是' docs/wiki/pages/ --include="*.md" | head -20

3. 汇总 P1 问题数量

## 输出格式

\`\`\`
## 4-A-2 幻觉专项扫描

[PASS/FAIL] QUO22 裸断言密度: 密度 > 5 的页数
[PASS/FAIL] FIX6 AI 链式表达: 命中处数
[PASS/FAIL] 强制停轮阈值: not_in_corpus >= 5? PN伪造 >= 3?

P1 问题列表：
- slug: 问题描述

P2 问题列表：
- slug: 问题描述
\`\`\``,
  { label: '4-A-2 hallucination scan', phase: 'Hallucination Scan' }
)

phase('Corpus Scan')
log('4-A-3: 语料自适应扫描...')
const corpusResult = await agent(
  `执行语料自适应套件扫描（4-A-3），dry-run 模式，不修改文件。

## 操作

1. 读取 local/config.md 的 CORPUS_TYPE（如无则从语料文件名推断）：
   grep CORPUS_TYPE local/config.md 2>/dev/null || echo "未设置 CORPUS_TYPE，尝试自动推断"

2. 根据语料类型执行对应检查：

   **史书/历史叙事风格**：检查人名异体字、段落碎片化
   grep -rnP '^[^#\n]{1,10}$' docs/wiki/pages/ --include="*.md" | head -10

   **科技/学术风格**：检查代码块/公式块格式
   python3 -c "
import re
from pathlib import Path
issues = []
for f in sorted(Path('docs/wiki/pages').rglob('*.md')):
    text = f.read_text()
    fences = re.findall(r'^\`\`\`', text, re.MULTILINE)
    if len(fences) % 2 != 0:
        issues.append(f'{f.name}: 代码块未闭合')
print(f'代码块未闭合: {len(issues)}')
for i in issues[:5]:
    print(f'  {i}')
"

   **文学/人文风格**：检查破折号密度、脚注
   grep -rnP '——' docs/wiki/pages/ --include="*.md" -c | awk -F: '{if($2>20) print}' | head -10

3. 汇总发现

## 输出格式

\`\`\`
## 4-A-3 语料自适应扫描

推断语料类型: {{type}}
[PASS/FAIL] 追加检查项1: 结果
[PASS/FAIL] 追加检查项2: 结果

发现：
- 问题描述
\`\`\``,
  { label: '4-A-3 corpus scan', phase: 'Corpus Scan' }
)

phase('Merge')
log('合并报告...')

const allSections = [formatResult, hallucinationResult, corpusResult].filter(Boolean).join('\n\n')

const passCount = (allSections.match(/\[PASS\]/g) || []).length
const failCount = (allSections.match(/\[FAIL\]/g) || []).length

// 估算 P1/P2/P3
const p1Count = (allSections.match(/P1/g) || []).length
const p2Count = (allSections.match(/P2/g) || []).length

log(`PASS ${passCount} / FAIL ${failCount}`)
log(`估算 P1 ${p1Count} / P2 ${p2Count}`)

await agent(
  `写入 Phase 4 Lint 审计报告到文件 logs/grow/phase4/lint-audit.md。

内容如下（原文写入，不做修改）：

\`\`\`markdown
# Phase 4 Lint Audit — ${new Date().toISOString().slice(0, 10)}

## 问题汇总

| 优先级 | 数量 |
|--------|------|
| P1 | ${p1Count} |
| P2 | ${p2Count} |
| PASS | ${passCount} |
| FAIL | ${failCount} |

---

${allSections}
\`\`\`

先确保目录存在：mkdir -p logs/grow/phase4
然后写入文件。`,
  { label: 'write lint audit report', phase: 'Merge' }
)

log(`报告已写入: logs/grow/phase4/lint-audit.md`)

return { passCount, failCount, p1Count, p2Count }
