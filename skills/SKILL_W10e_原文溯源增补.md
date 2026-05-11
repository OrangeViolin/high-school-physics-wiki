---
name: SKILL_W10e_原文溯源增补
title: Wiki 内务整理 HKP4：原文溯源增补
description: 为有内容但缺乏 PN 引注的页面补充溯源，确保每个断言都有语料出处。
---

# SKILL W10e: 原文溯源增补（HKP4）

> "无源之水不长久。每个关于 AI 历史的断言，都应该能追溯到语料库中的具体段落。"

---

## 一、何时执行

| 触发场景 | 优先级 |
|---|---|
| person/concept 页有 ≥ 3 行描述，但正文无 PN 引注 | P1 |
| W6 质检标记为 unsourced | P1 |
| standard+ 页面但无任何 PN | P2 |

**不处理的情形**：
- 页面只有 stub 一行描述（等 HKP18 扩展后再溯源）
- 页面已有充足 PN 引注（≥ 5 处）

---

## 二、发现候选

```bash
# 找有内容但无 PN 引注的 person/concept 页
python3 -c "
from pathlib import Path
import re
pn_re = re.compile(r'（[P0]\d\d-\d{3}）')
pages = Path('wiki/public/pages').glob('*.md')
for f in sorted(pages):
    text = f.read_text(encoding='utf-8')
    if re.search(r'^type: (person|concept|theory|system)', text, re.MULTILINE):
        if not pn_re.search(text) and len(text) > 300:
            print(f.name)
" | head -20
```

---

## 三、执行步骤

### Step 1：读页面内容，列出断言句

找出正文中的事实性断言，如：
- "XX 于 YYYY 年提出了 YY"
- "XX 是 XX 的学生"

### Step 2：用 corpus_search 查找原文段落

```bash
python3 wiki/scripts/butler/corpus_search.py "断言关键词" --max 10
```

**匹配标准**：
- 结果中段落直接包含断言关键词 → 可信
- 无命中 → 记入 `failures.jsonl`，不强行附注

### Step 3：补充行内 PN 引注

```markdown
麦卡锡于1956年在达特茅斯学院发起了人工智能研讨会（001-023）。
```

### Step 4：写入

```bash
python3 wiki/scripts/edit_page.py 页面名 - --summary "w10e: 补充PN溯源引注"
```

---

## 四、成功标准

- [ ] 补充的 PN 经 corpus_search 确认指向正确段落
- [ ] PN 格式符合 `（NNN-PPP）` 规范（全角括号）
- [ ] 每轮处理 ≤ 5 个页面
- [ ] 无法确认的断言记入 `failures.jsonl`，不强行附注

---

## 五、工具

| 工具 | 用途 |
|---|---|
| `wiki/scripts/butler/corpus_search.py` | 根据关键词搜索对应 PN |
| `wiki/scripts/edit_page.py` | 写入修改（自动记录 revision） |

---

## 相关路径

- `wiki/logs/butler/housekeeping_queue.md` — HKP4 任务队列
- [W10l 引文PN一致性](SKILL_W10l_引文PN一致性.md) — 已有 PN 但内容不符时走此流程
