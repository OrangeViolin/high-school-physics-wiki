---
id: LNK13-wikilink-bonding
group: LNK
wu: 30
diff_limit: 每轮≤80处
sources: [shiji-kb]
scope: general
applicable: true
origin: honglou 对话记录全量分析，2026-05（发现59处词边界切割错误的经验）
tags: [edit]
born: 2026-05-12---

# LNK13 wikilink-bonding — Wikilink 词边界审计修复

**定义**：扫描全库页面，检测 wikilink 后紧跟文字应当属于链接文本的情况（词边界切割错误），将其修正为正确的链接形式。

## 问题现象

```markdown
# 错误：词边界切割错误
[[林之孝]]家的  →  应为 [[林之孝家的]]
[[贾母]]的丫鬟  →  应为 [[贾母的丫鬟]]（如果该词条存在）
[[人工智能]]研究员  →  可能应为 [[人工智能研究员]]（如果有该词条）

# 正确：词边界无误
[[贾宝玉]]（链接后跟标点/空格）
[[人工智能]]与机器学习（链接后是独立词语）
```

**注意**：并非所有"链接后跟文字"都是错误——只有当链接文字+后续文字构成一个已有页面的标题或别名时，才是边界切割错误。

## 触发条件

- BLK3/BLK4 批量链接化后的收尾审计
- HKP22（全库格式巡检）发现异常
- 用户反馈某词条链接"断了一半"

## 执行步骤

### 步骤一：扫描候选问题

```python
import pathlib, re, json

pages = pathlib.Path('docs/wiki/pages')
pages_data = json.load(open('docs/wiki/pages.json'))

# 提取所有已知词条名和别名
all_names = set()
for slug, info in pages_data['pages'].items():
    all_names.add(slug)
    all_names.update(info.get('aliases', []))

# 扫描：[[X]]后跟Y，检查 X+Y 或 X+Y前缀 是否是已有词条
link_pattern = re.compile(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\](\w+)')
candidates = []
for f in pages.rglob('*.md'):
    for m in link_pattern.finditer(f.read_text()):
        link_text = m.group(1)
        suffix = m.group(2)
        combined = link_text + suffix
        if combined in all_names or any(n.startswith(combined) for n in all_names):
            candidates.append((f.stem, m.group(0), combined))

print(f'发现 {len(candidates)} 个候选边界错误')
for slug, original, combined in candidates[:20]:
    print(f'  {slug}: {original} → [[{combined}]]')
```

### 步骤二：人工确认并修复

对候选列表逐一确认（部分可能是假阳性）：
- 确认 `combined` 确实是一个独立词条或别名
- 通过 `edit_page.py` 修复：`[[林之孝]]家的` → `[[林之孝家的]]`

### 步骤三：更新 lint 规则

将常见边界错误模式加入全库 lint 脚本（如 `lint_wikilinks.py`），防止未来再次出现。

## 注意事项

- **假阳性率高**：并非所有"链接后跟文字"都是错误，必须人工确认
- **优先处理高引用页**：从被引用最多的页面开始审查
- **不强制所有情况**：如 `[[AI]]的发展` 中"AI" 已经是完整链接，"的发展"不构成词条，不需修改
- **别名匹配**：`combined` 可能与某词条的别名匹配而非主名，需确认别名指向

## WU 说明

30 WU（含扫描 10 WU + 人工确认 10 WU + 批量修复 10 WU）。
