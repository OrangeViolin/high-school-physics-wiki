---
id: QUO22-assertion-pn-density-fix
group: QUO
wu: 40
diff_limit: 每轮 ≤3 句追注，diff ≤10行
sources: [shiji-kb]
scope: classical-chinese
applicable: true
priority: H-P2
tags: [detect, fix, pn, citation, hallucination]
born: 2026-05-18
---

# QUO22 assertion-pn-density-fix — 断言PN密度修复

**定义**：找出正文叙述句数与 PN 引注数比值 >5 的页面，为其中的关键断言句（含年代/人物关系/事件结果等具体事实）溯源并追加行内 PN 引注，每轮 ≤3 句。

与 QUO2（添加引文块）的区别：QUO22 针对正文已有叙述但缺少 PN 引注的断言句，追加行内简洁格式 `（NNN-NN）`；QUO2 是为页面新增整段 blockquote 引文节。

## 候选扫描

```python
import glob, re

for f in glob.glob('docs/wiki/pages/**/*.md'):
    content = open(f).read()
    sents = len(re.findall(r'[^。]*。', content))
    pns   = len(re.findall(r'\(\d{3}-\d+', content))
    if sents > 5 and pns > 0 and sents / max(pns, 1) > 5:
        print(f'{sents}/{pns}={sents // max(pns,1)}\t{f.split("/")[-1]}')
```

## 前置条件

- 页面已有至少 1 条 PN 引注（完全无 PN 的走 QUO2）
- 可调 `corpus_search.py` 搜索关键词对应段落

## 执行步骤

1. 运行候选扫描，按比值降序取前 10 个页面
2. 读取候选页，识别**关键断言句**（优先：含年代数字 / 人物关系 / 事件结果）
3. 用语料搜索找对应 PN：
   ```bash
   python3 wiki/scripts/butler/corpus_search.py "关键词" --context "人物名" --max 5
   ```
4. 确认搜索命中段落确实支持该断言（相似度 ≥ 0.8）
5. 在断言句末追加行内 PN：
   ```
   张仪于前328年出任秦相（069-15）。
   ```
6. 无法匹配的断言记入 `wiki/logs/butler/failures.jsonl`，不强行附注、不删除原句

## PN 格式规范

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


| 场景 | 格式 | 示例 |
|------|------|------|
| 行内简洁 | `（NNN-NN）` | `（069-15）` |
| 精品页详细 | `（见 [[NNN_X]] §NN）` | `（见 [[069_张仪列传]] §15）` |

禁止使用多 PN 连字符格式 `(069-15-16)`。

## 后置检查

- 每轮追注 ≤3 句，diff ≤10行
- 每个新 PN 均经人工确认指向正确段落
- 无法匹配的已记入 failures.jsonl