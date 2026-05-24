---
id: RFT3-segment-paragraphs
group: RFT
wu: 200
diff_limit: 每章≤50行拆分变动；禁止删减任何字符
sources: [shiji-kb]
applicable: true
origin: honglou 对话记录分析，2026-05（120回章节段落切分经验）
scope: general
tags: [evolve, fix, format, content]
born: 2026-05-12---

# RFT3 segment-paragraphs — 章节长段落语义切分

**定义**：扫描原文章节页面，将超过阈值（≥ 300 字）的过长段落按语义边界切分为更短段落，提升阅读体验。**不新增 PN 编号，不删减任何字符。**

> 若无原文章节页面则不适用，收录为迁移参考。

## 与 HKP21-restructure-sections 的区别

| | HKP21 | RFT3 |
|---|---|---|
| 作用对象 | wiki 内容页面（人物/概念）的节结构 | 原文章节页面的段落颗粒度 |
| 能否增删内容 | 不增删，只重排节 | 不增删任何字符，只拆分 |
| PN 影响 | 无 | 首段保留 PN，子段不新增 PN |

## 触发条件

- 原文章节页面存在（且 corpus 为主要内容）
- 统计发现 ≥ 30% 的段落超过 300 字
- 用户反映阅读体验差或滚动困难

## 执行步骤

### 阶段一：扫描统计

```python
import re, pathlib

def count_long_paragraphs(path, threshold=300):
    text = path.read_text()
    paras = [p for p in text.split('\n\n') if p.strip()]
    long_paras = [(i, p) for i, p in enumerate(paras) if len(p) > threshold]
    return long_paras

# 扫描所有章节页面
chapter_dir = pathlib.Path('docs/wiki/pages')
results = []
for f in sorted(chapter_dir.rglob('第???.md')):
    lp = count_long_paragraphs(f, 300)
    if lp:
        results.append((f.name, len(lp)))
results.sort(key=lambda x: -x[1])
print('\n'.join(f'{n}: {c} 处长段落' for n,c in results[:20]))
```

### 阶段二：语义切分（并行 Agent 模式）

对大量章节，建议分批并行（每批 20 章，6 个 Agent 并行）：

**切分规则（按内容类型）**：
1. **对话场景**：每换一个说话人切一段，保留说话人引导句在段首
2. **叙事段落**：按语义边界切——时间跳转（"次日"/"这日"）、地点变换、新事件开始
3. **诗词段落**：每两句诗作为一段；灯谜/谜语按题/答分段

**不得在以下位置切分**：
- 完整对话句中间
- 人名与其行为动词之间（"贾宝玉——"类句式）
- 短句（< 20 字）与相关长句之间

### 阶段三：验证

```bash
# 验证原文字符无损（切分前后字数应完全相同）
python3 -c "
before = open('backup/第001回.md').read().replace('\n\n', '\n').replace('\n', '')
path = next(pathlib.Path('docs/wiki/pages').rglob('第001回.md'), None)
after = path.read_text().replace('\n\n', '\n').replace('\n', '') if path else ''
assert before == after, '字符损失！'
print('验证通过')
"

# 验证无新增 PN 编号
# （PN 数量不变）
```

## 注意事项

- **禁止用纯 regex 切分**（按句号+字数阈值会破坏短对话连贯性），必须用语义判断
- Agent 倾向于过度保守，需在 prompt 中明确"≥ 700 字的段落**必须**切分"
- 段落之间必须有空行分隔，否则 Markdown 不识别为独立段落
- 对切分后仍 > 300 字的段落，应再次检查是否有更细的语义边界

## 后置检查

- 每章字符总数（去除空行）与切分前相等
- PN 编号数量不变
- 未修改 frontmatter
