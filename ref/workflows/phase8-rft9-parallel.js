export const meta = {
  name: 'phase8-rft9-parallel',
  description: 'Phase 8-2: 并行 RFT9 长页面逻辑重组 — 每页独立 agent',
  phases: [
    { title: 'Identify', detail: '识别前 20% 长页面' },
    { title: 'Refactor', detail: '每页独立并行 RFT9 重组' },
    { title: 'Verify', detail: 'EXIT-GATE 复核与汇总' },
  ],
}

const TOP20_PCT = 20

phase('Identify')
log('识别前 20% 长页面...')

const pageInfo = await agent(
  `识别前 20% 长页面词条。

## 操作

python3 << 'PYEOF'
import json, pathlib, os

pages = json.load(open('docs/wiki/pages.json'))
pages_dict = pages['pages'] if 'pages' in pages else pages

# 排除 chapter 页面
entries = {k: v for k, v in pages_dict.items()
           if v.get('type') not in ('chapter', 'overview', 'list', 'insight', 'skill')}

# 测量字节数
page_sizes = []
pages_dir = pathlib.Path('docs/wiki/pages')
for slug in entries:
    files = list(pages_dir.rglob(f'{slug}.md'))
    if files:
        size = files[0].stat().st_size
        page_sizes.append((slug, size))

page_sizes.sort(key=lambda x: -x[1])
total = len(page_sizes)
top_n = max(1, total * ${TOP20_PCT} // 100)
top20 = page_sizes[:top_n]
threshold = top20[-1][1] if top20 else 0

print('SIZE_LIST_START')
for slug, size in top20:
    print(f'{size}\\t{slug}')
print('SIZE_LIST_END')
print(f'总词条: {total}, 前 {TOP20_PCT}%: {top_n} 页, 阈值: {threshold} 字节')
PYEOF

同时检查是否有 enrich >= 3 的长页面（高危标记）：

python3 -c "
import json
d = json.load(open('docs/wiki/pages.json'))
enriched = [(k, v.get('enrich_count',0), v.get('quality','?'))
            for k, v in d['pages'].items()
            if v.get('enrich_count',0) >= 3 and v.get('type') not in ('chapter',)]
enriched.sort(key=lambda x: -x[1])
print(f'enrich >= 3 的页面: {len(enriched)}')
for s, n, q in enriched[:10]:
    print(f'  {s}: enrich {n}x, quality={q}')
"

返回所有输出。`,
  { label: 'identify long pages', phase: 'Identify' }
)

// Parse top 20 list
const sizeMatch = pageInfo.match(/SIZE_LIST_START\n([\s\S]*?)\nSIZE_LIST_END/)
if (!sizeMatch) {
  log('未找到页面列表，跳过')
  return { refactored: 0 }
}

const pages = sizeMatch[1].trim().split('\n').filter(Boolean).map(line => {
  const [size, slug] = line.split('\t')
  return { slug, size: parseInt(size) }
})

log(`待重组页面: ${pages.length} 页`)

if (pages.length === 0) {
  log('没有需要重组的页面，跳过')
  return { refactored: 0 }
}

phase('Refactor')
log('并行 RFT9 重组...')

const results = await pipeline(
  pages,
  // Stage 1: 每页独立 RFT9 重组
  (page) => agent(
    `对页面「${page.slug}」执行 RFT9 段落/叙事逻辑深度重组。

## 工作规范（RFT9 铁律）

✅ 全部内容必须保留（合并去重例外）
✅ 允许调整段落顺序
✅ 允许合并表述同一事物的分散段落
✅ 允许补不超过 2 句的简短过渡句衔接逻辑断层
❌ 不得新增与页面无关的内容
❌ 不得以重组为名顺带 enrich

## 执行步骤

1. 读取 docs/wiki/pages/ 下 ${page.slug}.md 的完整内容
2. 诊断段落结构问题：重复叙事、分散信息、时间线断裂
3. 设计重组方案（合并哪些段落、重组顺序）
4. 执行重组，合并去重后写入页面文件
5. 验证无内容损失（重组后字节数 >= 重组前 80%）

## 提示
- 用 find docs/wiki/pages -name "${page.slug}.md" 定位文件路径
- 重组前用 wc -c 记录字节数，重组后再次确认
- 字节数减少 >= 20% → 标记 CRITICAL 并用 git checkout 回滚

## 输出格式

返回 JSON：
{
  "slug": "${page.slug}",
  "size_before": N,
  "size_after": N,
  "repeated_paragraphs": N,
  "dispersed_info": N,
  "timeline_breaks": N,
  "transition_sentences": N,
  "content_loss_check": "PASS|FAIL|CRITICAL"
}`,
    { label: `RFT9:${page.slug}`, phase: 'Refactor', schema: {
      type: 'object',
      properties: {
        slug: { type: 'string' },
        size_before: { type: 'number' },
        size_after: { type: 'number' },
        repeated_paragraphs: { type: 'number' },
        dispersed_info: { type: 'number' },
        timeline_breaks: { type: 'number' },
        transition_sentences: { type: 'number' },
        content_loss_check: { type: 'string', enum: ['PASS', 'FAIL', 'CRITICAL'] },
      },
      required: ['slug', 'content_loss_check'],
    }}
  ),
  // Stage 2: 写日志
  (result) => agent(
    `将 RFT9 重组日志写入 logs/grow/phase8/rft9-${result.slug}.md。

内容：
\`\`\`markdown
# RFT9 重组日志 — ${result.slug}

## 诊断
- 字节数: ${result.size_before} → ${result.size_after}
- 重复段落: ${result.repeated_paragraphs} 处
- 分散同类信息: ${result.dispersed_info} 处
- 时间线断裂: ${result.timeline_breaks} 处
- 补充过渡句: ${result.transition_sentences} 句

## 验证
- 内容损失检查: ${result.content_loss_check}
\`\`\`

确认目录存在：mkdir -p logs/grow/phase8`,
    { label: `log:${result.slug}`, phase: 'Refactor' }
  )
)

// Check for failures
const failures = results.filter(r => r?.content_loss_check === 'CRITICAL' || r?.content_loss_check === 'FAIL')
const successes = results.filter(r => r?.content_loss_check === 'PASS')

if (failures.length > 0) {
  log(`CRITICAL: ${failures.length} 页内容损失，需回滚`)
  for (const f of failures) {
    await agent(
      `回滚页面 ${f.slug}：git checkout -- docs/wiki/pages/*/${f.slug}.md
然后写入回滚记录到 logs/grow/phase8/rft9-failures.md：

\`\`\`markdown
## ${f.slug}
- 原因: ${f.content_loss_check}
- 字节数: ${f.size_before} → ${f.size_after}
- 状态: 已回滚，待人工处理
\`\`\``,
      { label: `rollback:${f.slug}`, phase: 'Refactor' }
    )
  }
}

log(`重组完成: ✅ ${successes.length} / ❌ ${failures.length} / 总计 ${pages.length}`)

phase('Verify')
log('EXIT-GATE 复核...')

// Only verify successful pages
if (successes.length > 0) {
  const exitResults = await parallel(
    successes.map(s => () => agent(
      `对页面「${s.slug}」执行 EXIT-GATE 检查（RFT9 重组后）。

## 检查项

| 门 | 检查项 | 通过条件 |
|----|--------|---------|
| G1 | 内容完整性 | 字节数未大幅缩减，关键节存在 |
| G2-E1 | frontmatter 完整 | 必填字段存在 |
| G2-E2 | quality 不降 | 不低于重组前 |
| G2-E5 | PN 格式正确 | inline PN 格式无误 |
| G3 | 写作质量 | 无冗余重复 |
| G5 | 系统集成 | 页面可读，无崩溃 |

返回 JSON: { "slug": "${s.slug}", "g1": "PASS|FAIL", "g2": "PASS|FAIL", "g3": "PASS|FAIL", "g5": "PASS|FAIL", "conclusion": "✅|❌" }`,
      { label: `EXIT-GATE:${s.slug}`, phase: 'Verify', schema: {
        type: 'object',
        properties: {
          slug: { type: 'string' },
          g1: { type: 'string', enum: ['PASS', 'FAIL'] },
          g2: { type: 'string', enum: ['PASS', 'FAIL'] },
          g3: { type: 'string', enum: ['PASS', 'FAIL'] },
          g5: { type: 'string', enum: ['PASS', 'FAIL'] },
          conclusion: { type: 'string', enum: ['✅', '❌'] },
        },
        required: ['slug', 'conclusion'],
      }}
    ))
  )

  const passed = exitResults.filter(r => r?.conclusion === '✅').length
  const failed = exitResults.filter(r => r?.conclusion === '❌').length
  log(`EXIT-GATE: ✅ ${passed} / ❌ ${failed}`)
}

log('Phase 8 RFT9 重组完成')

return {
  identified: pages.length,
  refactored: successes.length,
  failed: failures.length,
}
