export const meta = {
  name: 'pn-verify-batch',
  description: 'Phase 6-D: 全库 PN 引用批量核验 — pipeline 分包并行',
  phases: [
    { title: 'Collect', detail: '收集所有含 PN 引用的非 chapter 页面' },
    { title: 'Verify', detail: '每包 20 页并行核验' },
    { title: 'Merge', detail: '合并报告并写入文件' },
  ],
}

const BATCH_SIZE = 20

phase('Collect')
log('收集所有含 PN 引用的非 chapter 页面...')

// 通过 agent 读取 pages.json 和章节列表
const scanResult = await agent(
  `请在当前项目目录下执行：

1. python3 -c "
import json
d = json.load(open('docs/wiki/pages.json'))
pages = d['pages'] if 'pages' in d else d
# 非 chapter 页面列表
non_chapter = [k for k, v in pages.items() if v.get('type') != 'chapter']
# chapter 前缀映射
chapters = {k: v['pn_prefix'] for k, v in pages.items() if v.get('type') == 'chapter' and v.get('pn_prefix')}
print('NON_CHAPTER_START')
print(json.dumps(non_chapter))
print('NON_CHAPTER_END')
print('CHAPTER_PREFIX_START')
print(json.dumps(chapters))
print('CHAPTER_PREFIX_END')
print('TOTAL_PAGES', len(pages))
"

返回以上 python3 命令的完整输出。`,
  { label: 'scan pages.json', phase: 'Collect' }
)

// 解析 agent 输出
let pnPages = []
let chapterPrefixes = {}

const ncMatch = scanResult.match(/NON_CHAPTER_START\n([\s\S]*?)\nNON_CHAPTER_END/)
if (ncMatch) pnPages = JSON.parse(ncMatch[1])

const cpMatch = scanResult.match(/CHAPTER_PREFIX_START\n([\s\S]*?)\nCHAPTER_PREFIX_END/)
if (cpMatch) chapterPrefixes = JSON.parse(cpMatch[1])

log(`需核验页面: ${pnPages.length} 页`)
log(`章节前缀: ${Object.keys(chapterPrefixes).length} 个`)

if (pnPages.length === 0) {
  log('没有需要核验的页面，跳过')
  return { verified: 0, errors: 0 }
}

// 分包
const batches = []
for (let i = 0; i < pnPages.length; i += BATCH_SIZE) {
  batches.push(pnPages.slice(i, i + BATCH_SIZE))
}
log(`分包: ${batches.length} 包，每包最多 ${BATCH_SIZE} 页`)

phase('Verify')
log('并行核验...')

const prefixListStr = Object.entries(chapterPrefixes)
  .map(([slug, nnn]) => `  - ${nnn} → ${slug}`)
  .join('\n')

const results = await pipeline(
  batches,
  // Stage 1: 每包一个 agent 核验
  (batch) => agent(
    `你是一个 wiki PN 引用核验工具。请核验以下 ${batch.length} 页的 PN 引用：

${batch.join('\n')}

## 检查规则

对每页正文中的每个 PN 引用 \`(NNN-PPP)\`：
1. NNN 是否存在于章节前缀列表中
2. PPP 是否 ≤ 该章最大段落号（未见异常时标记为 ok）
3. 括号类型是否统一（必须是英文半角 \`(\` 和 \`)\`，不是中文全角）
4. 格式是否正确（NNN-PPP，无多余连字符）
5. 无悬挂引用（如只有 \`(NNN-\` 无闭合括号）
6. 无中文全角括号如（NNN-PPP）

## 章节前缀列表

${prefixListStr}

## 读取方式

对每个 slug，用以下命令读取其 .md 文件内容：
  find docs/wiki/pages/ -name "${slug}.md" 2>/dev/null
然后对内容做 grep -oP '\\(\\d{1,3}-\\d{2,3}\\)' 等分析。

或者直接对全部页面批量扫描：
  grep -rnoP '\\(\\d{1,3}-\\d{2,3}\\)' docs/wiki/pages/ --include="*.md"

## 输出格式

严格按每页一行，格式为：
{status}: {slug} — {问题描述}

其中 status 为以下之一：
- ✅ slug — 全部合规（无任何问题）
- ⚠️ slug — 轻微问题（格式不一致、括号混用等非阻塞问题）
- ❌ slug — 严重问题（NNN 不存在、PPP 越界、PN 引用本身语法错误无法解析）

若正文中不含任何 PN 引用模式，也标注为 ⚠️ slug — 页面未找到 PN 引用`,
    { label: `batch-${batch[0]?.slice(0, 15)}`, phase: 'Verify' }
  ),
  // Stage 2: 汇总（简单的 pass-through 聚合）
  (result) => typeof result === 'string' ? result : String(result)
)

// 合并所有批次结果
const combined = results.filter(Boolean).join('\n')

const okCount = (combined.match(/^✅/gm) || []).length
const warnCount = (combined.match(/^⚠️/gm) || []).length
const errCount = (combined.match(/^❌/gm) || []).length

log(`核验完成: ✅ ${okCount} / ⚠️ ${warnCount} / ❌ ${errCount}`)

phase('Merge')
log('写入报告...')

// 用 agent 写入报告文件
const total = pnPages.length
const okPct = total ? (okCount / total * 100).toFixed(1) : '0'
const warnPct = total ? (warnCount / total * 100).toFixed(1) : '0'
const errPct = total ? (errCount / total * 100).toFixed(1) : '0'

const errors = combined.split('\n').filter(l => l.startsWith('❌')).join('\n') || '无'
const warnings = combined.split('\n').filter(l => l.startsWith('⚠️')).join('\n') || '无'
const okLines = combined.split('\n').filter(l => l.startsWith('✅')).join('\n') || '无'

await agent(
  `请写入核验报告到文件 logs/birth/phase6/pn-verify-report.md。

内容如下（原文写入，不要做任何修改）：

\`\`\`markdown
# PN 完整性核验报告

生成时间: ${new Date().toISOString().slice(0, 10)}
核验页面: ${total} 页

## 合规统计

| 状态 | 数量 | 占比 |
|------|------|------|
| ✅ 全部合规 | ${okCount} | ${okPct}% |
| ⚠️ 轻微问题 | ${warnCount} | ${warnPct}% |
| ❌ 严重问题 | ${errCount} | ${errPct}% |

## 严重问题（需人工修复）

${errors}

## 轻微问题（可选修复）

${warnings}

## 全部合规页面

${okLines}
\`\`\`

先确保目录存在：mkdir -p logs/birth/phase6
然后写入文件。写入后用 cat 验证内容完整。`,
  { label: 'write report', phase: 'Merge' }
)

log(`报告已写入: logs/birth/phase6/pn-verify-report.md`)
log(`✅ ${okCount} / ⚠️ ${warnCount} / ❌ ${errCount}`)

return {
  total,
  ok: okCount,
  warnings: warnCount,
  errors: errCount,
}
