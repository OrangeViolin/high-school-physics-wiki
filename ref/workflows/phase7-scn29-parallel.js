export const meta = {
  name: 'phase7-scn29-parallel',
  description: 'Phase 7-2: 并行 SCN29 残差发现 — 每 chapter 独立 agent 扫描',
  phases: [
    { title: 'Prepare', detail: '收集 chapter 列表并初始化目录' },
    { title: 'Scan', detail: '每 chapter 独立执行 SCN29 PN 反思' },
    { title: 'Merge', detail: '合并候选，去重，质量门过滤' },
  ],
}

phase('Prepare')
log('准备 chapter 列表...')

const prep = await agent(
  `执行 Phase 7 SCN29 扫描准备。

## 操作

1. 列出所有 type=chapter 的页面 slug：
   python3 -c "
import json
d = json.load(open('docs/wiki/pages.json'))
pages = d['pages'] if 'pages' in d else d
chapters = [k for k, v in pages.items() if v.get('type') == 'chapter']
print('CHAPTER_LIST_START')
for ch in chapters:
    print(ch)
print('CHAPTER_LIST_END')
print(f'共 {len(chapters)} 个 chapter')
"

2. 确保目录存在：
   mkdir -p logs/grow/phase7/candidates

3. 检查是否有历史 SCN29 日志：
   ls logs/gene-express/*SCN29* 2>/dev/null | head -5 || echo "无历史 SCN29 日志"

返回命令的完整输出。`,
  { label: 'prepare chapters', phase: 'Prepare' }
)

// Parse chapter list
const chMatch = prep.match(/CHAPTER_LIST_START\n([\s\S]*?)\nCHAPTER_LIST_END/)
if (!chMatch || !chMatch[1].trim()) {
  log('未找到 chapter 页面，跳过')
  return { chaptersScanned: 0 }
}

const chapters = chMatch[1].trim().split('\n').filter(Boolean)
log(`找到 ${chapters.length} 个 chapter`)

if (chapters.length === 0) {
  log('无 chapter 需要扫描，跳过')
  return { chaptersScanned: 0 }
}

phase('Scan')
log('并行 SCN29 扫描...')

// 分批：每批最多 8 个 chapter（避免并发过高）
const BATCH_SIZE = 8
const scanBatches = []
for (let i = 0; i < chapters.length; i += BATCH_SIZE) {
  scanBatches.push(chapters.slice(i, i + BATCH_SIZE))
}

log(`分 ${scanBatches.length} 批执行，每批最多 ${BATCH_SIZE} 个 chapter`)

let allResults = []
for (let bi = 0; bi < scanBatches.length; bi++) {
  const batch = scanBatches[bi]
  log(`批次 ${bi + 1}/${scanBatches.length}: ${batch.length} 个 chapter`)

  const batchResults = await parallel(
    batch.map(ch => () => agent(
      `对 chapter「${ch}」执行 SCN29 全量 PN 颗粒度反思发现。

## 工作规范
- 读取 docs/wiki/pages/ 下对应 ${ch}.md 文件的内容
- 严格按 PN（段落编号）逐个处理，禁止跨 PN 合并
- 用领域知识判断哪些实体值得建链
- 覆盖：人物/官职/事件/战役/地点/概念/国家/典籍/术语
- 注意单字名、别名消歧、官职称谓、跨段指代
- **对每个 PN 至少停顿 3 秒再处理下一个**

## 输出格式

写入日志文件 logs/gene-express/${new Date().toISOString().slice(0, 10)}-SCN29-${ch}.md：

### 原文
（保留 wikilink 标注的原文）

### 应链未链
- 实体名（备注）

### 缺页面建议
- 实体名（类型，理由）

### Mislink 记录
| PN | 原文 | 当前链接 | 应为 | 严重度 |
|----|------|---------|------|--------|

同时将缺页面建议写入临时文件 logs/grow/phase7/candidates/${ch}.md。

返回 JSON 格式的扫描结果摘要：
{ "chapter": "${ch}", "entities_found": N, "missing_pages": N, "mislinks": N }`,
      { label: `SCN29:${ch}`, phase: 'Scan', schema: {
        type: 'object',
        properties: {
          chapter: { type: 'string' },
          entities_found: { type: 'number' },
          missing_pages: { type: 'number' },
          mislinks: { type: 'number' },
        },
        required: ['chapter', 'entities_found', 'missing_pages', 'mislinks'],
      }}
    ))
  )

  allResults = allResults.concat(batchResults.filter(Boolean))
}

const totalMissing = allResults.reduce((s, r) => s + (r.missing_pages || 0), 0)
const totalMislinks = allResults.reduce((s, r) => s + (r.mislinks || 0), 0)
log(`发现缺页候选: ${totalMissing}, Mislink: ${totalMislinks}`)

phase('Merge')
log('去重与质量门...')

await agent(
  `Phase 7 SCN29 扫描完成。现执行候选去重和质量门过滤。

## 操作

1. 合并所有候选：
   cat logs/grow/phase7/candidates/*.md > /tmp/phase7-all-candidates.md 2>/dev/null || echo "无候选文件"

2. 与 pages.json 比对去重：
   python3 -c "
import json
candidates = open('/tmp/phase7-all-candidates.md').read() if __import__('pathlib').Path('/tmp/phase7-all-candidates.md').exists() else ''
pages = json.load(open('docs/wiki/pages.json'))
existing = set(pages['pages'].keys()) if 'pages' in pages else set(pages.keys())
# 简单统计
print(f'原始候选行数: {len(candidates.splitlines())}')
print(f'已有页面数: {len(existing)}')
"

3. 合并 mislink 记录到 logs/grow/phase7/mislink-summary.md

4. 写入去重报告 logs/grow/phase7/dedup-report.md

请在 logs/grow/phase7/ 下创建上述文件。`,
  { label: 'merge and dedup', phase: 'Merge' }
)

log(`SCN29 并行扫描完成: ${chapters.length} 章`)

return {
  chaptersScanned: chapters.length,
  totalMissing,
  totalMislinks,
}
