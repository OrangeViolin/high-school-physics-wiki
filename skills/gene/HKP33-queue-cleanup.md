---
id: HKP33-queue-cleanup
group: HKP
wu: 30
diff_limit: queue.md 若干行标记完成
sources: [shiji-kb]
applicable: true
origin: honglou 对话记录分析，2026-05（多实例并行后队列状态与文件状态不一致问题）
scope: general
tags: []
born: 2026-05-12
---

# H33 queue-cleanup — 队列过期条目清理

**定义**：检查 queue.md 和 housekeeping_queue.md 中的待处理条目，发现已由其他实例（或已过时）完成的条目并标记为完成，保持队列的实际有效性。

## 背景

butler 多实例并行运行时（或在多个会话间切换后），queue.md 中的条目状态可能严重滞后于实际文件状态：
- 某条目已由其他 butler 实例建立完成，但队列中仍显示 `- [ ] P1`
- 某条目中的页面经过 enrich 后 quality 已升档，但队列记录的期望动作已过时
- P3 条目（需要外部资料）长期积压，占据视觉空间但从未执行

这会导致每轮选取时浪费时间重新验证，甚至重复执行已完成的动作。

## 触发条件

- butler 已运行 ≥ 50 轮次
- 多实例并行模式下（石头记/空空道人等同时工作）
- 队列中 P1/P2 条目 ≥ 20 个
- 发现"候选已存在"的 skip 率 ≥ 30%（说明队列严重过期）

## 执行步骤

### 步骤一：批量验证 P1/P2 条目

```bash
# 提取所有待处理条目
python3 -c "
import re, pathlib

import sys
sys.path.insert(0, str(pathlib.Path('wiki/scripts')))
from page_utils import find_page_file

pages_root = pathlib.Path('docs/wiki/pages')
queue_text = pathlib.Path('wiki/logs/butler/queue.md').read_text()
# 找所有未完成条目
pattern = r'- \[ \] (P[123]) \w+ \| (\S+) \|'
items = re.findall(pattern, queue_text)
print(f'待处理条目: {len(items)} 个')
for priority, slug in items[:20]:
    exists = find_page_file(slug, pages_root) is not None
    print(f'  [{priority}] {slug}: {\"✓已存在\" if exists else \"✗缺页\"}')
"
```

### 步骤二：批量标记完成

对**已存在页面**的条目，将 `- [ ]` 改为 `- [x]`：

```bash
python3 << 'EOF'
import re, pathlib

queue_path = pathlib.Path('wiki/logs/butler/queue.md')
text = queue_path.read_text()
lines = text.split('\n')
changed = 0

for i, line in enumerate(lines):
    if '- [ ]' not in line:
        continue
    # 从行中提取 slug
    match = re.search(r'\| (\S+) \|', line)
    if not match:
        continue
    slug = match.group(1)
    if find_page_file(slug, pages_root) is not None:
        lines[i] = line.replace('- [ ]', '- [x]', 1)
        changed += 1

queue_path.write_text('\n'.join(lines))
print(f'已标记完成: {changed} 条')
EOF
```

### 步骤三：清理长期积压的 P3 条目

对队列中积压 > 14 天的 P3 条目，若其对应页面依然不存在，评估是否继续保留：
- **保留**：有具体执行计划（外部资料来源已明确）
- **降级或移除**：长期无法执行且优先级不高

在条目末尾标注原因：

```markdown
- [ ] P3 discover | 脂砚斋 | 需要红学文献，外部资料 ⏸暂停
```

### 步骤四：检查 quality 字段同步

```bash
# 检查队列中期望"升档"的条目，对应页面 quality 是否已升
python3 -c "
import json, re, pathlib

pages = json.load(open('docs/wiki/pages.json'))['pages']
queue = pathlib.Path('wiki/logs/butler/queue.md').read_text()

for line in queue.split('\n'):
    if '- [ ]' not in line or 'enrich' not in line.lower():
        continue
    match = re.search(r'\| (\S+) \|', line)
    if not match:
        continue
    slug = match.group(1)
    if slug in pages:
        quality = pages[slug].get('quality', 'stub')
        if quality in ('standard', 'featured'):
            print(f'已升档，可标完成: {slug} ({quality})')
"
```

## 注意事项

- **不要批量自动标记**：步骤二提供脚本，但建议先 `--dry-run` 输出，人工确认后再执行
- **多实例场景**：若有其他 butler 实例正在工作，清理队列前先等其他实例的当前轮次完成
- **P3 条目慎删**：P3 条目通常是未来计划，不应轻易删除，降级或标注暂停即可
- **频率**：建议每 30 轮执行一次（而非每 11 轮的 housekeeping-scan，频率更低）

## 后置检查

```bash
# 确认有效未完成条目减少
grep -c '- \[ \]' wiki/logs/butler/queue.md

# 确认无误标记（已存在页面被标记完成）
python3 -c "
import json, re, pathlib
pages = json.load(open('docs/wiki/pages.json'))['pages']
queue = pathlib.Path('wiki/logs/butler/queue.md').read_text()
# 检查被标记为完成的条目对应页面是否真的存在
completed = re.findall(r'- \[x\] \S+ \S+ \| (\S+) \|', queue)
missing = [s for s in completed if s not in pages]
print(f'误标完成（页面不存在）: {len(missing)}')
for s in missing[:5]:
    print(f'  {s}')
"
```
