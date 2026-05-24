---
id: FIX6-cot-text-repair
group: FIX
wu: 40
diff_limit: 每页≤30行
sources: [shiji-kb]
scope: general
applicable: true
origin: honglou 对话记录全量分析，2026-05（早期 butler 链式推理文字污染100+页经验）
tags: [fix, content, edit]
born: 2026-05-12
---

# F6 cot-text-repair — 链式推理文字检测与修复

**定义**：检测 wiki 正文中被 AI butler 写入的**推理链式文字**（以 `→`、`——` 连接的逻辑推导步骤），将其转化为流畅散文，消除"AI 思考痕迹"对读者的干扰。

## 问题来源

早期 butler 在 agent 建页/深化时，将推理过程直接写入正文，例如：

```
性格特点：贾宝玉 → 叛逆性格 → 对封建礼教的抵触 → 最终出家
```

或：

```
她的性格—温婉——坚韧——最终选择独立。
```

这类文字在阅读时有明显的"AI 思考"感，不符合百科散文规范。

## 触发条件

- 全库扫描发现某个词条或一批词条含大量 `→` 或成串 `——` 的段落
- 用户反馈"某页文字语感很奇怪"
- W3 质检时发现 AI 推理链段落

## 执行步骤

### 步骤一：建立识别规则

```bash
# 扫描全库，统计含推理链文字的页面
python3 -c "
import pathlib, re
pages = pathlib.Path('docs/wiki/pages')
pattern = re.compile(r'(?:[^\n→]{0,30}→[^\n→]{0,30}){2,}|(?:——[^\n—]{5,30}){3,}')
found = []
for f in pages.rglob('*.md'):
    text = f.read_text()
    if pattern.search(text):
        found.append(f.name)
print(f'发现 {len(found)} 个页面')
for name in found[:20]:
    print(' ', name)
" 
```

将识别规则写入 `wiki/memory/cot-text-repair.md`，包含：
- 典型 COT 模式示例（正例/反例）
- 排除情况（合法的对话引文中的破折号、PN 范围中的连接符）

### 步骤二：逐页修复（按优先级）

```bash
# 查看某页的问题段落
grep -n "→" "$(find docs/wiki/pages -name "页面名.md" | head -1)" | head -20
```

**修复原则**：
- 将逻辑链还原为散文句："A → B → C" → "A，由此导致了 B，最终形成了 C。"
- 不改变内容含义，只改表达形式
- 保持原有 PN 引注位置不变
- 通过 `edit_page.py` 写入

### 步骤三：批量修复脚本

```python
# scripts/cot_batch_fix.py 逻辑框架
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path('wiki/scripts')))
from page_utils import find_page_file

pages = pathlib.Path('docs/wiki/pages')
cot_pages = load_cot_list('wiki/memory/cot-text-repair.md')

for slug in cot_pages:
    f = find_page_file(slug, pages)
    if f is None:
        continue
    content = f.read_text()
    # 调用 LLM 改写 COT 段落（保留 PN 位置）
    fixed = rewrite_cot_paragraphs(content)
    # 通过 edit_page.py 写入
```

## 注意事项

- **不是 HKP31**：HKP31 只修复密集破折号的标点问题，FIX6 修复的是整段推理链式叙述
- **先建规则文档再批量**：直接批量修复容易误改合法文字，必须先人工确认识别规则
- **修复后运行质检**：确认改写后句子语义正确，无内容丢失
- **ai-history 特别说明**：AI 历史项目更容易出现此问题（butler 本身就是 AI，写 AI 历史时 COT 渗透风险更高）

## WU 说明

40 WU（含规则建立 10 WU + 扫描 5 WU + 每页修复平均 5 WU × 5 页）。单独修复单页约 10 WU。
