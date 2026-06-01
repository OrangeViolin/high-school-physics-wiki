export const meta = {
  name: 'post-pn-lint-parallel',
  description: 'Phase 5-E: PN 验收四合一并行检查 — parallel barrier + 合成报告',
  phases: [
    { title: 'Check PN Format', detail: 'FIX24: PN 格式与编号完整性' },
    { title: 'Check PN Index', detail: 'PN 索引完整性' },
    { title: 'Check Wikilinks', detail: 'Wikilink 有效性' },
    { title: 'Check Frontmatter', detail: 'Frontmatter 完整性' },
    { title: 'Merge', detail: '合成验收报告' },
  ],
}

phase('Check PN Format')
log('Step 2: PN 格式与编号完整性检查...')

const pnFormatResult = await agent(
  `执行 PN 格式与编号完整性检查。

## 操作步骤

1. 扫描所有 chapter 页面，检查 PN 格式：
   grep -rn '\\[\\?[0-9]\\{1,3\\}-[0-9]\\{2,3\\}\\]' docs/wiki/pages/ --include="*.md" | head -10

2. 扫描所有非 chapter 页面的 PN 引用格式：
   grep -rnP '\\(\\d{1,3}-\\d{2,3}\\)' docs/wiki/pages/ --include="*.md" | head -30

3. 检查是否有中文全角括号：
   grep -rnP '（\\d{1,3}-\\d{2,3}）' docs/wiki/pages/ --include="*.md"

4. 检查编号连续性（对每个 chapter 页面看 PPP 是否从 001 递增）：
   选取 2-3 个 chapter 页面，提取所有 [NNN-PPP]，检查有无跳号

## 输出格式

\`\`\`
## PN 格式检查

[PASS/FAIL] 格式正确性: 说明
[PASS/FAIL] 括号语种统一: 说明
[PASS/FAIL] 编号连续性(抽检): 说明
\`\`\`

抽检到的具体问题列出：
- 文件名:行号 — 问题描述`,
  { label: 'check PN format', phase: 'Check PN Format' }
)

phase('Check PN Index')
log('PN 索引完整性检查...')

const pnIndexResult = await agent(
  `检查 PN 索引完整性。

## 操作步骤

1. 检查 data/pn-source.json 是否存在：
   python3 -c "import json; d=json.load(open('data/pn-source.json')); print(f'条目数: {len(d)}')" 2>&1

2. 检查 docs/wiki/data/chapter_map.json 是否存在：
   python3 -c "import json; d=json.load(open('docs/wiki/data/chapter_map.json')); print(f'章节数: {len(d)}'); print(list(d.keys())[:5])" 2>&1

3. 检查父子关系完整性（pn-source 中每个条目的 pn_parent 指向是否存在）：
   python3 -c "
import json
d = json.load(open('data/pn-source.json'))
parents = {e['pn'] for e in d}
orphans = [e['pn'] for e in d if e.get('pn_parent') and e['pn_parent'] not in parents]
print(f'父引用完整: {len(orphans)==0}, 孤立引用: {len(orphans)}')
" 2>&1

## 输出格式

\`\`\`
## PN 索引检查

[PASS/FAIL] pn-source.json 存在且非空: 说明
[PASS/FAIL] chapter_map.json 存在且完整: 说明
[PASS/FAIL] 父子关系完整性: 说明
\`\`\``,
  { label: 'check PN index', phase: 'Check PN Index' }
)

phase('Check Wikilinks')
log('Wikilink 有效性检查...')

const wikilinkResult = await agent(
  `检查 Wikilink 有效性。

## 操作步骤

1. 扫描所有页面中的 wikilink，检查是否为有效目标：
   python3 -c "
import json, re, os
from pathlib import Path

d = json.load(open('docs/wiki/pages.json'))
pages = d['pages'] if 'pages' in d else d
valid_ids = set(pages.keys())

# 扫描所有 .md 文件中的 [[]] 链接
root = Path('docs/wiki/pages')
broken = []
total = 0
for f in sorted(root.rglob('*.md')):
    content = f.read_text(encoding='utf-8')
    links = re.findall(r'\\[\\[(.+?)\\]\\]', content)
    for link in links:
        total += 1
        target = link.split('|')[0].split('#')[0].strip()
        if target and target not in valid_ids:
            broken.append(f'{f.name}:{os.path.relpath(f, root)} -> [[{target}]]')

print(f'共 {total} 个 wikilink，{len(broken)} 个断链')
for b in broken[:20]:
    print(f'  BROKEN: {b}')
" 2>&1

2. 检查空/残缺 wikilink（如 [[]]、[[|text]]）：
   grep -rnP '\\[\\[\\s*\\]\\]|\\[\\[\\s*\\|' docs/wiki/pages/ --include="*.md" | head -10

## 输出格式

\`\`\`
## Wikilink 检查

[PASS/FAIL] 无空/残缺 wikilink: 说明
[PASS/FAIL] 断链率 < 5%: 说明
[PASS/FAIL] 断链清单: （列出前 20 条或无）
\`\`\``,
  { label: 'check wikilinks', phase: 'Check Wikilinks' }
)

phase('Check Frontmatter')
log('Frontmatter 完整性检查...')

const frontmatterResult = await agent(
  `检查 Frontmatter 完整性。

## 操作步骤

1. 扫描所有页面 frontmatter，检查 id/type/label/description/quality 是否有缺失：
   python3 -c "
import json, os, re
from pathlib import Path

REQUIRED_KEYS = ['id', 'type', 'label', 'description', 'quality']
ISSUE_TYPES = {'chapter', 'overview', 'list'}  # 这些类型的必填字段可能更少

root = Path('docs/wiki/pages')
issues = []
count = 0
for f in sorted(root.rglob('*.md')):
    count += 1
    content = f.read_text(encoding='utf-8')
    # 解析 frontmatter
    m = re.match(r'^---\\s*\\n(.*?)\\n---', content, re.DOTALL)
    if not m:
        issues.append(f'{f.name}: 无 frontmatter')
        continue
    fm = {}
    for line in m.group(1).split('\\n'):
        if ':' in line:
            k, v = line.split(':', 1)
            fm[k.strip()] = v.strip()

    page_type = fm.get('type', '')
    if page_type in ISSUE_TYPES:
        continue  # chapter 页无需 quality 等字段

    for key in REQUIRED_KEYS:
        if key not in fm:
            issues.append(f'{f.name}: 缺少 {key}')
        elif not fm[key]:
            issues.append(f'{f.name}: {key} 为空')

print(f'检查 {count} 个文件，发现 {len(issues)} 个问题')
for i in issues[:20]:
    print(f'  ISSUE: {i}')
" 2>&1

2. 检查是否有 quality 字段异常值（非 stub/basic/standard/featured/premium）：
   grep -rn 'quality:' docs/wiki/pages/ --include="*.md" | grep -v 'stub\|basic\|standard\|featured\|premium\|quality:' | head -10

## 输出格式

\`\`\`
## Frontmatter 检查

[PASS/FAIL] 所有页面有 frontmatter: 说明
[PASS/FAIL] 必填字段完整: 说明
[PASS/FAIL] quality 值合法: 说明
\`\`\``,
  { label: 'check frontmatter', phase: 'Check Frontmatter' }
)

phase('Merge')
log('合成验收报告...')

const allSections = [pnFormatResult, pnIndexResult, wikilinkResult, frontmatterResult]
  .filter(Boolean)
  .join('\n\n')

// 统计 PASS/FAIL
const passCount = (allSections.match(/\[PASS\]/g) || []).length
const failCount = (allSections.match(/\[FAIL\]/g) || []).length

log(`PASS ${passCount} / FAIL ${failCount}`)

// 用 agent 写入报告
const status = failCount === 0 ? '✅ 全部通过' :
  passCount >= 4 ? '⚠️ 部分通过，需修复' : '❌ 严重问题'

await agent(
  `写入 PN 验收报告到文件 logs/birth/phase5/pn-verify-report.md。

内容如下（原文写入，不做修改）：

\`\`\`markdown
# PN 验收报告（Phase 5-E）

生成时间: ${new Date().toISOString().slice(0, 10)}
整体状态: ${status}
检查项: PASS ${passCount} / FAIL ${failCount}

---

${allSections}

## 结论

${failCount === 0 ? '全部检查通过，可以进入 Phase 6。' :
  `发现 ${failCount} 个 FAIL 项，修复后重新核验。`}
\`\`\`

先确保目录存在：mkdir -p logs/birth/phase5
然后写入文件。`,
  { label: 'write merged report', phase: 'Merge' }
)

log(`报告已写入: logs/birth/phase5/pn-verify-report.md`)

return {
  passCount,
  failCount,
  status,
}
