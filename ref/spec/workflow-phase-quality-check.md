# Phase 级综合质检工序规范（PHQ）

**定义**：每个 GROW Phase 结束时（在分析、总结报告和 RFC 提交之前）执行一次的全库质量检查。
与 Round 级 EXIT-GATE（仅检查本轮修改页）不同，PHQ 扫描**整个页面库**，捕捉跨轮积累的系统性问题。

**产出文件**：`logs/phase-quality-check/{YYYY-MM-DD}-phase{N}-phq.md`

**调用方式**（在各 Phase 总结节中）：

> 执行 Phase 级综合质检（`$MEMEX_ROOT/ref/spec/workflow-phase-quality-check.md`）
> 产出：`logs/phase-quality-check/{YYYY-MM-DD}-phase{N}-phq.md`

---

## 检查序列（PHQ-A 至 PHQ-G）

**执行顺序**：PHQ-A → PHQ-B → PHQ-C → PHQ-D → PHQ-E → PHQ-F → PHQ-G

PHQ-A FAIL（注册不一致）→ 必须修复后才继续后续检查，否则其他步骤数据失真。
其余步骤发现问题后记录，不阻断后续步骤，统一在 PHQ 日志中汇总。

---

### PHQ-A 页面注册一致性

目标：确认 `docs/wiki/pages.json` 与 `docs/wiki/pages/` 目录双向一致，无幽灵条目或未注册文件。

```python
python3 -c "
import json, os, sys

d = json.load(open('docs/wiki/pages.json'))
registered = set(d['pages'].keys())

# pages/ 下实际存在的 .md 文件（slug = 文件名去掉 .md）
actual = set(
    f[:-3] for f in os.listdir('docs/wiki/pages')
    if f.endswith('.md') and not f.startswith('_')
)

missing_in_json = actual - registered
missing_in_dir  = registered - actual

if missing_in_json:
    print('❌ PHQ-A FAIL: 以下文件存在于 pages/ 但未注册到 pages.json:')
    for s in sorted(missing_in_json): print(' ', s)
if missing_in_dir:
    print('❌ PHQ-A FAIL: 以下 slug 在 pages.json 中注册但 pages/ 下无对应文件:')
    for s in sorted(missing_in_dir): print(' ', s)
if not missing_in_json and not missing_in_dir:
    print('✓ PHQ-A PASS: pages.json 与 pages/ 完全一致（共', len(registered), '页）')
"
```

**结果处置**：任一方向不一致 → **阻断后续步骤**，先手工补录注册条目或删除幽灵文件。

---

### PHQ-B 链接网络审查

目标：检查全库 wikilink 的有效性、反链索引的时效性、孤立页比例。

```bash
# B1: 统计断链数（wikilink 目标不存在于 pages.json）
python3 -c "
import json, re
d = json.load(open('docs/wiki/pages.json'))
slugs = set(d['pages'].keys())
broken = []
import os
for fname in os.listdir('docs/wiki/pages'):
    if not fname.endswith('.md'): continue
    text = open(f'docs/wiki/pages/{fname}').read()
    for link in re.findall(r'\[\[([^\]|]+)', text):
        target = link.strip()
        if target not in slugs:
            broken.append((fname[:-3], target))
print(f'断链: {len(broken)} 条')
for src, tgt in broken[:20]: print(f'  {src} → [[{tgt}]]')
if len(broken) > 20: print(f'  ...（共 {len(broken)} 条，只显示前 20）')
"

# B2: 检查 backlinks.json 时效（与 pages/ 最新修改时间比较）
python3 -c "
import os, json
bl_path = 'docs/wiki/backlinks.json'
if not os.path.exists(bl_path):
    print('❌ PHQ-B: backlinks.json 不存在，需重建')
else:
    bl_mtime = os.path.getmtime(bl_path)
    latest_page = max(
        os.path.getmtime(f'docs/wiki/pages/{f}')
        for f in os.listdir('docs/wiki/pages') if f.endswith('.md')
    )
    lag = latest_page - bl_mtime
    status = '✓' if lag < 3600 else '⚠'
    print(f'{status} PHQ-B backlinks 滞后: {lag/3600:.1f} 小时')
"

# B3: 孤立页统计（无任何反链）
python3 -c "
import json
try:
    bl = json.load(open('docs/wiki/backlinks.json'))
    d = json.load(open('docs/wiki/pages.json'))
    entries = {k for k,v in d['pages'].items() if v.get('type') not in ('chapter','overview','list')}
    orphans = [s for s in entries if not bl.get(s)]
    print(f'孤立词条（无反链）: {len(orphans)}/{len(entries)} 页')
    for s in orphans: print(f'  {s}')
except FileNotFoundError:
    print('跳过 B3: backlinks.json 不存在')
"
```

**结果处置**：
- 断链 > 5 条 → 写入 discover 队列（gap 候选），Phase 结束后下一轮处理
- backlinks.json 滞后 > 1 小时 → 重建后继续
- 孤立页 > 10% → 记录，Phase 3 中安排 wikify 提升

---

### PHQ-C 质量分布审查

目标：核实全库质量档位分布，确认 stub% 符合阶段目标，无错误标注。

```python
python3 -c "
import json
from collections import Counter
d = json.load(open('docs/wiki/pages.json'))
entries = {k:v for k,v in d['pages'].items() if v.get('type') not in ('chapter','overview','list')}
by_type = {}
for k, v in entries.items():
    t = v.get('type','?')
    q = v.get('quality','?')
    by_type.setdefault(t, Counter())[q] += 1

total = len(entries)
quals = Counter(v.get('quality','?') for v in entries.values())
stub_pct = quals.get('stub',0) / total * 100
feat_pct = (quals.get('featured',0) + quals.get('premium',0)) / total * 100

print(f'词条总数: {total}')
print(f'全库质量: {dict(quals)}')
print(f'stub%: {stub_pct:.1f}%  featured+%: {feat_pct:.1f}%')
print()
print('按类型质量分布:')
for t, c in sorted(by_type.items()):
    print(f'  {t}: {dict(c)}')
"
```

**结果处置**：
- stub% 超过阶段目标（Phase 2 目标 < 20%）→ 记录为 FAIL，需在下一轮安排 enrich
- 有页面 quality 字段值不在合法集合（stub/basic/standard/featured/premium）→ 修复

---

### PHQ-D PN 引注全库扫描

目标：全库 PN 引注有效性统计，识别系统性引注问题（Round 级 QUO23 只查本轮，PHQ 查全库）。

```bash
python3 -c "
import json, re, os

# 读取合法 PN 范围
try:
    idx = json.load(open('data/sentence_index/index.json'))
    valid_pns = set(idx.keys())  # 格式: 'NNN-PPP'
except:
    valid_pns = None
    print('⚠ 无法读取 sentence_index，跳过 PN 有效性核验')

invalid = []
missing_pn = []  # blockquote 无 PN 的页面

for fname in sorted(os.listdir('docs/wiki/pages')):
    if not fname.endswith('.md'): continue
    slug = fname[:-3]
    text = open(f'docs/wiki/pages/{fname}').read()

    # 检查 PN 格式合法性
    for m in re.finditer(r'\[(\d{3}-\d{3})\]', text):
        pn = m.group(1)
        if valid_pns and pn not in valid_pns:
            invalid.append((slug, pn))

    # 检查 blockquote 是否有 PN
    for line in text.split('\n'):
        if line.startswith('>') and line.strip() != '>' and '[' not in line:
            missing_pn.append(slug)
            break

print(f'无效 PN 引注: {len(invalid)} 处')
for slug, pn in invalid[:10]: print(f'  {slug}: [{pn}]')
print(f'blockquote 缺 PN 的页面: {len(missing_pn)} 页')
for s in missing_pn[:10]: print(f'  {s}')
"
```

**结果处置**：
- 无效 PN > 0 → 逐页修复（`QUO23` + `FIX10`），或批量用 gene `FIX10-pn-format-repair`
- blockquote 缺 PN > 5 页 → 写入 enrich 队列，优先级：高

---

### PHQ-E 模板遵从性扫描

目标：对照 `local/template/{type}-schema.md` 的必选节清单，检查全库各类型页面是否存在结构性缺失。

```python
python3 -c "
import json, os, re

d = json.load(open('docs/wiki/pages.json'))

# 读取各类型 schema 的必选节（从 schema 文件中提取 ## 节名 含「必选」标注的行）
def required_sections(type_name):
    schema_path = f'local/template/{type_name}-schema.md'
    if not os.path.exists(schema_path): return []
    text = open(schema_path).read()
    # 提取标注了「必选」的节名
    return re.findall(r'## (.+?)（必选', text)

violations = []
for slug, meta in d['pages'].items():
    t = meta.get('type','')
    q = meta.get('quality','')
    if t in ('chapter','overview','list'): continue
    if q not in ('standard','featured','premium'): continue  # stub/basic 免检

    page_paths = list(glob.glob(f'docs/wiki/pages/**/{slug}.md', recursive=True))
    if not page_paths: continue
    page_text = open(page_paths[0]).read()
    page_sections = set(re.findall(r'^## (.+)', page_text, re.MULTILINE))

    for req in required_sections(t):
        if req not in page_sections:
            violations.append((slug, t, req))

print(f'模板必选节缺失: {len(violations)} 处')
for slug, t, sec in violations[:20]:
    print(f'  [{t}] {slug}: 缺少「{sec}」节')
"
```

**结果处置**：
- 缺失必选节的 standard+ 页面 → 列为 Phase 3 enrich 首批目标
- 如果某类型缺失 > 30% → 说明模板约束描述不够清晰，写入 2-Z-B 模板层分析

---

### PHQ-F 元数据一致性

目标：检查 label 唯一性、type 标签注册完整性、description 字段质量。

```python
python3 -c "
import json
from collections import Counter

d = json.load(open('docs/wiki/pages.json'))
pages = d['pages']

# F1: label 重复检测
labels = Counter(v.get('label','') for v in pages.values() if v.get('type') not in ('chapter',))
dupes = {l:n for l,n in labels.items() if n > 1 and l}
if dupes:
    print('⚠ PHQ-F: 重复 label（可能需要消歧义）:', dupes)
else:
    print('✓ PHQ-F F1: 无重复 label')

# F2: description 空值检测
empty_desc = [k for k,v in pages.items()
              if v.get('type') not in ('chapter','overview')
              and not v.get('description','').strip()]
print(f'PHQ-F F2: description 空值: {len(empty_desc)} 页')
for s in empty_desc[:10]: print(f'  {s}')

# F3: type 标签注册检测（对比 types.js，如存在）
import os
types_js = 'docs/wiki/local/config/types.js'
if os.path.exists(types_js):
    import re
    registered_types = set(re.findall(r\"'(\w+)':\", open(types_js).read()))
    used_types = set(v.get('type','') for v in pages.values())
    unregistered = used_types - registered_types - {''}
    if unregistered:
        print(f'❌ PHQ-F F3: 未注册 type 标签（页面底部将显示空白）: {unregistered}')
    else:
        print('✓ PHQ-F F3: 所有 type 均已注册标签')
"
```

**结果处置**：
- 重复 label → 评估是否需要消歧义（`NEW19-homonym-disambig`）
- description 空值 → 批量 `FLD1-update-description`，优先级：中
- 未注册 type → **立即**在 `docs/wiki/local/config/types.js` 补录，否则影响线上展示

---

### PHQ-G 系统一致性

目标：检查 recent.jsonl 与实际页面文件的一致性，识别幽灵记录或遗漏记录。

```python
python3 -c "
import json, os

recent_path = 'docs/wiki/recent.jsonl'
pages_dir = 'docs/wiki/pages'

if not os.path.exists(recent_path):
    print('⚠ PHQ-G: recent.jsonl 不存在，跳过')
else:
    actual_slugs = set(f[:-3] for f in os.listdir(pages_dir) if f.endswith('.md'))
    phantom = []
    with open(recent_path) as f:
        for line in f:
            try:
                entry = json.loads(line)
                slug = entry.get('slug','')
                if slug and slug not in actual_slugs:
                    phantom.append(slug)
            except: pass

    if phantom:
        print(f'⚠ PHQ-G: recent.jsonl 中存在幽灵记录（页面已删除但仍在 recent）: {len(phantom)} 条')
        for s in phantom[:10]: print(f'  {s}')
    else:
        print('✓ PHQ-G: recent.jsonl 无幽灵记录')
"
```

**结果处置**：
- 幽灵记录 → 从 recent.jsonl 中删除对应行
- 若 recent.jsonl 存在大量遗漏（重要页面不在 recent 中）→ 执行 `FIX12-backfill-revision-history`

---

## PHQ 日志格式

产出文件路径：`logs/phase-quality-check/{YYYY-MM-DD}-phase{N}-phq.md`

```markdown
---
phase: {{N}}
date: {{YYYY-MM-DD}}
wiki: {{wiki-name}}
total_entries: {{N}}
---

# Phase {{N}} 综合质检报告

## 检查结果汇总

| 步骤 | 结果 | 问题数 | 说明 |
|------|------|--------|------|
| PHQ-A 注册一致性 | PASS / FAIL | {{N}} | |
| PHQ-B 链接网络 | PASS / ⚠ | {{N}} | 断链 N 条，孤立页 N% |
| PHQ-C 质量分布 | PASS / ⚠ | — | stub% {{%}}，featured+% {{%}} |
| PHQ-D PN 引注 | PASS / ⚠ | {{N}} | 无效 PN N 处，缺 PN blockquote N 页 |
| PHQ-E 模板遵从性 | PASS / ⚠ | {{N}} | |
| PHQ-F 元数据 | PASS / ⚠ | {{N}} | label 重复 N，description 空 N |
| PHQ-G 系统一致性 | PASS / ⚠ | {{N}} | |

## 各步骤详情

{{逐步骤列出发现的问题，无问题则写「无」}}

## 待处理事项

| 优先级 | 问题描述 | 建议处置 | 目标 Phase |
|--------|---------|---------|-----------|
| 高 | | | |
| 中 | | | |
| 低 | | | |
```

---

## 执行说明

- PHQ 是只读扫描，不自动修改任何文件
- 发现问题后，高优先级问题须在进入分析步骤前修复；中/低优先级记录到待处理事项后可继续
- PHQ-A FAIL 是唯一的硬性阻断条件
- 整个 PHQ 预计消耗约 30–60 分钟（取决于页面库规模），不计入 WU
