---
id: QUO6-pn-verify
group: QUO
wu: 15
diff_limit: 1-5行
sources: [shiji-kb]
scope: general
applicable: true
tags: [detect, audit, pn, citation, hallucination, edit]
born: 2026-05-10
---

# QUO6 pn-verify — 核验 PN 引注正确性

**定义**：验证 wiki 页面 blockquote 中 `（NNN-PPP）` 引注的 PN 值是否与语料中的实际段落一致，不一致则自动修正。

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


## 前置条件

- 页面存在 `> 引文（NNN-PPP）` 格式的引文块
- `data/pn-source.json` 已构建（PRE20 输出）

## 执行步骤

```bash
python3 wiki/scripts/butler/pn_verify.py $(find docs/wiki/pages -name "<slug>.md" | head -1)
```

单页模式（推荐，原子操作）：
```bash
python3 wiki/scripts/butler/pn_verify.py --slug <slug>
```

批量扫描所有页面（只报告，不修改）：
```bash
python3 wiki/scripts/butler/pn_verify.py --scan
```

自动修复高置信度问题：
```bash
python3 wiki/scripts/butler/pn_verify.py --slug <slug> --fix
```

## 核验流程

1. 提取 blockquote 中 `> 引文...（NNN-PPP）` 的引文文本和 PN
2. 去除 wikilink（`[[卡普尔]]` → `卡普尔`）、去除标点
3. 提取引文中的关键实体词（人名、术语）作为关键词
4. 在 `pn-source.json` 中关键词子串匹配，获取实际 PN
5. 比对：
   - 一致 → 通过（skip）
   - 不一致且置信度高 → 自动修正
   - 不一致但置信度低 → 报告待审

## 修正方式

通过 `edit_page.py` 只替换 PN 编号，不改动引文内容本身。

## 后置检查

- 修改后 `（NNN-PPP）` 中 PPP 为有效的章节内段落编号
- 修改后的 PN 可通过 `corpus_search.py` 交叉验证
- 引文字数无变化（只改 PN 数字）