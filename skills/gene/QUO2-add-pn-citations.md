---
id: QUO2-add-pn-citations
group: QUO
wu: 15
diff_limit: 8行
sources: [shiji-kb]
applicable: true
scope: general
tags: [pn, citation, build]
born: 2026-05-10
---

# B2 add-pn-citations — 补 PN 行内引注

**定义**：为页面已有事实陈述补充 PN 行内引注，提升可溯源性。

## 前置条件

- 页面存在且有正文散文
- 正文有具体事实陈述（人名+事件、时间+发明等）但无 PN 标注

## 执行步骤

1. 扫描正文，找无引注的具体事实陈述（每轮最多处理 5 条）
2. 对每条陈述，用关键词在语料中定位
3. 换算行号为 PN（用 corpus_search.py 等工具）
4. 在陈述末尾（句号前）插入 PN：`（NNN-PPP）`
5. 若无法定位原文，保留陈述不变，不伪造 PN

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


## 示例

```
修改前：图灵在1950年提出了图灵测试。
修改后：图灵在1950年提出了图灵测试（002-015）。
```

## 后置检查

```bash
grep -c "（[0-9P][0-9][0-9]-[0-9]\{3\}）" "$(find docs/wiki/pages -name "词条名.md" | head -1)"
```

PN 数量增加；不得出现捏造 PN。