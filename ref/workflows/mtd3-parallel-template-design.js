export const meta = {
  name: 'mtd3-parallel-template-design',
  description: 'Phase 7-C: 并行设计各类型的 schema 模板 — barrier + parallel',
  phases: [
    { title: 'Survey', detail: '读取 types.js 和 type-survey.md 确定类型列表' },
    { title: 'Design', detail: '每类型独立设计 schema 模板' },
    { title: 'Verify', detail: '验证所有模板完整并汇总' },
  ],
}

phase('Survey')
log('确定需要设计模板的类型列表...')

const types = await agent(
  `在项目根目录执行以下命令，收集信息：

1. 读取 WIKI_LANG：
   grep "^WIKI_LANG" local/config.md 2>/dev/null || echo "not found"

2. 读取 docs/wiki/local/config/types.js 中当前已注册的 TYPE_LABELS key（即 types）：
   grep -oP "(?<=^|\\s)\\w+(?=:)" docs/wiki/local/config/types.js | sort -u

3. 检查 local/template/ 下已有什么模板文件：
   ls local/template/*-schema.md 2>/dev/null || echo "无现有模板"

4. 从 pages.json 统计各类型的实际页面数：
   python3 -c "
import json
from collections import Counter
d = json.load(open('docs/wiki/pages.json'))
pages = d['pages'] if 'pages' in d else d
types = Counter(v.get('type','?') for v in pages.values())
for t, n in types.most_common():
    print(f'{t}: {n}')
"

5. 读取 logs/butler/type-survey.md（如存在），提取类型描述和估算量：
   head -100 logs/butler/type-survey.md 2>/dev/null || echo "无 type-survey.md"

请汇总为 JSON：
{
  "wiki_lang": "zh|en",
  "existing_templates": ["type1", "type2"],
  "all_types_from_js": {"type1": "中文标签", "type2": "English Label"},
  "type_page_counts": {"type1": N, "type2": N},
  "needs_template": ["尚未有模板的类型列表"]
}`,
  { label: 'survey types', phase: 'Survey', schema: {
    type: 'object',
    properties: {
      wiki_lang: { type: 'string' },
      existing_templates: { type: 'array', items: { type: 'string' } },
      all_types_from_js: { type: 'object' },
      type_page_counts: { type: 'object' },
      needs_template: { type: 'array', items: { type: 'string' } },
    },
    required: ['wiki_lang', 'existing_templates', 'needs_template'],
  }}
)

log(`已有模板: ${types.existing_templates.join(', ') || '无'}`)
log(`需要设计: ${types.needs_template.join(', ') || '无（全部已有）'}`)

if (types.needs_template.length === 0) {
  log('全部类型已有模板，不需要新设计')
  return { designed: [] }
}

const lang = types.wiki_lang

phase('Design')
log(`并行设计 ${types.needs_template.length} 个类型模板...`)

// 读取已有最相似类型的模板作为参考
const refTemplate = types.existing_templates.length > 0
  ? await agent(
      `读取 local/template/${types.existing_templates[0]}-schema.md 的全部内容，原样返回。`,
      { label: `read ref template: ${types.existing_templates[0]}`, phase: 'Design' }
    )
  : '无参考模板，从头设计。'

// parallel: 每种类型独立设计
const designedTypes = await parallel(
  types.needs_template.map(type => () =>
    agent(
      `你是一个 wiki 模板设计师。请为类型 "${type}" 设计 schema 模板文件。

## 上下文

- Wiki 语言: ${lang === 'zh' ? '中文' : '英文'}
- 该类型当前页面数: ${types.type_page_counts[type] || 0}
- 需要创建的路径: local/template/${type}-schema.md

## 参考模板（最相似类型的现有模板）

${refTemplate}

## 模板内容要求

文件必须包含以下章节（用 ${lang === 'zh' ? '中文' : '英文'} 书写用户可见文字）：

1. **frontmatter 字段** — 列出该类型所有必填和可选字段（id/type/label/aliases/tags/description + 该类型专属字段）
2. **标准节结构** — 列出各 H2 节，注明必选/可选
3. **写作约束** — 篇幅上限、引文密度、wikilink 要求
4. **质量评分标准** — basic/standard/featured 各档位要求

## 设计原则

- 参考最相近类型的现有模板结构
- frontmatter 专属字段：person（born/died/nationality/affiliation）、event（date/location）、organization（founded/headquarters/founder）等
- 一般包含 4-6 个 H2 节，其中 3-4 个必选

## 输出

直接输出完整的模板文件内容（markdown 格式），不要额外说明。`,
      { label: `design: ${type}`, phase: 'Design' }
    )
  )
)

phase('Verify')
log('写入模板并验证...')

// 每个类型对应一个写操作
const writeResults = await parallel(
  types.needs_template.map((type, i) => () =>
    agent(
      `将以下内容写入文件 local/template/${type}-schema.md。

确保目录 local/template/ 存在（mkdir -p）。

内容：

${designedTypes[i]}

写入后用 head -5 验证文件头几行正确。`,
      { label: `write: ${type}-schema.md`, phase: 'Verify' }
    )
  )
)

log(`✅ 成功创建 ${types.needs_template.length} 个类型模板`)
for (const t of types.needs_template) {
  log(`  ${t}: local/template/${t}-schema.md`)
}

return {
  designed: types.needs_template,
  existing: types.existing_templates,
}
