export const meta = {
  name: 'phase6f-pn-quality-parallel',
  description: 'Phase 6-F: PN 质检并行 — 按页面分包并行 QUO23 语义核验',
  phases: [
    { title: 'Collect', detail: '收集全库页面列表' },
    { title: 'Verify', detail: '每包 30 页并行 QUO23 核验' },
    { title: 'Merge', detail: '汇总问题并写入报告' },
  ],
}

const BATCH_SIZE = 30

phase('Collect')
log('收集全库 chapter 页面列表...')

const scanResult = await agent(
  `在项目目录执行：

1. 获取所有 pages/ 下的 .md 文件，按目录（chapter）分组：
   find docs/wiki/pages -mindepth 2 -name "*.md" | sort > /tmp/all-pages.txt
   echo "总页面数: $(wc -l < /tmp/all-pages.txt)"

2. 读取语料配置：
   grep pn_source local/config/butler.json 2>/dev/null || echo "data/pn-source.json"

3. 检查 pn-source.json 是否可读：
   python3 -c "import json; d=json.load(open('data/pn-source.json')); print(f'pn-source: {len(d)} 条目')"

返回所有输出。`,
  { label: 'scan pages', phase: 'Collect' }
)

// 获取页面列表 - 用 agent 来读文件
const pagesList = await agent(
  `读取 /tmp/all-pages.txt 的内容（如果该文件不存在则用 find 命令重新生成）。
输出 JSON 格式的页面路径列表。比如：
["docs/wiki/pages/bucket1/slug1.md", "docs/wiki/pages/bucket2/slug2.md", ...]`,
  { label: 'read page list', phase: 'Collect', schema: {
    type: 'object',
    properties: {
      pages: { type: 'array', items: { type: 'string' } },
      total: { type: 'number' },
    },
    required: ['pages', 'total'],
  }}
)

const allPages = pagesList.pages
const total = pagesList.total
log(`总页面数: ${total}`)

if (total === 0) {
  log('没有页面需要核验，跳过')
  return { verified: 0 }
}

// 按 chapter 分组（从路径中提取目录名）
const chapterMap = {}
for (const p of allPages) {
  const parts = p.split('/')
  const bucket = parts[3] || 'unknown'  // docs/wiki/pages/{bucket}/{slug}.md
  if (!chapterMap[bucket]) chapterMap[bucket] = []
  chapterMap[bucket].push(p)
}

const chapters = Object.entries(chapterMap).map(([bucket, pages]) => ({ bucket, pages }))
log(`按目录分组: ${chapters.length} 组`)

// 分包：每包 30 页
const batches = []
let currentBatch = []
for (const ch of chapters) {
  for (const p of ch.pages) {
    currentBatch.push(p)
    if (currentBatch.length >= BATCH_SIZE) {
      batches.push([...currentBatch])
      currentBatch = []
    }
  }
}
if (currentBatch.length > 0) batches.push(currentBatch)

log(`分包: ${batches.length} 包，每包最多 ${BATCH_SIZE} 页`)

phase('Verify')
log('并行 QUO23 核验...')

const results = await pipeline(
  batches,
  // Stage 1: 每包一个 agent 执行 QUO23
  (batch) => agent(
    `执行 QUO23 行内 PN 断言核验。

## 待核验页面（${batch.length} 页）

${batch.join('\n')}

## 核验规程

对每页：
1. 读取页面正文，提取所有行内 PN 断言（排除 blockquote 行内的 PN）
2. 对每个断言，检查其是否指向正确的段落：
   - 在 data/pn-source.json 中找到对应 PN 条目
   - 看断言关键词是否在对应段落中出现
3. 按以下四类分类：

| 分类 | 含义 | 处置 |
|------|------|------|
| ok | PN 准确，断言与语料一致 | 无操作 |
| wrong_pn | 有更好的 PN，当前引注偏离 | 记录建议替换的 PN |
| no_citation_needed | 概括性陈述，无需精确 PN | 记录可删除 |
| not_in_corpus | 全书几乎无对应内容 | 记录为 P1 幻觉 |

## 输出格式

对每页输出一行：
{status}: {path} — {问题描述}

其中 status:
- ✅ path — 全部合规
- ⚠️ path — 轻微问题（wrong_pn / no_citation_needed）
- ❌ path — 严重问题（not_in_corpus）

问题区域请附上 slug 和 PN 编号以便定位。`,
    { label: `batch-${batch[0]?.split('/').pop()?.slice(0, 15)}`, phase: 'Verify' }
  ),
  (result) => typeof result === 'string' ? result : String(result)
)

const combined = results.filter(Boolean).join('\n')

const okCount = (combined.match(/^✅/gm) || []).length
const warnCount = (combined.match(/^⚠️/gm) || []).length
const errCount = (combined.match(/^❌/gm) || []).length

log(`核验完成: ✅ ${okCount} / ⚠️ ${warnCount} / ❌ ${errCount}`)

phase('Merge')
log('写入报告...')

const errors = combined.split('\n').filter(l => l.startsWith('❌')).join('\n') || '无'
const warnings = combined.split('\n').filter(l => l.startsWith('⚠️')).join('\n') || '无'

await agent(
  `写入 QUO23 扫描报告到文件 logs/grow/phase6/quo23-report.json，以及可读报告到 logs/grow/phase6/quo23-report.md。

报告内容：

\`\`\`json
{
  "scan_date": "${new Date().toISOString().slice(0, 10)}",
  "total_pages": ${total},
  "batches": ${batches.length},
  "ok": ${okCount},
  "warnings": ${warnCount},
  "errors": ${errCount}
}
\`\`\`

可读报告：

\`\`\`markdown
# QUO23 PN 质检报告

生成时间: ${new Date().toISOString().slice(0, 10)}
核验页面: ${total} 页
核验批次: ${batches.length}

## 统计

| 状态 | 数量 |
|------|------|
| ✅ 全部合规 | ${okCount} |
| ⚠️ 轻微问题（wrong_pn / no_citation_needed）| ${warnCount} |
| ❌ 严重问题（not_in_corpus）| ${errCount} |

## 严重问题（需人工确认）

${errors}

## 轻微问题（可批量修复）

${warnings}
\`\`\`

先确保目录存在：mkdir -p logs/grow/phase6
然后写入两个文件。`,
  { label: 'write QUO23 report', phase: 'Merge' }
)

log(`报告已写入: logs/grow/phase6/quo23-report.json + .md`)
log(`✅ ${okCount} / ⚠️ ${warnCount} / ❌ ${errCount}`)

return { total, ok: okCount, warnings: warnCount, errors: errCount }
