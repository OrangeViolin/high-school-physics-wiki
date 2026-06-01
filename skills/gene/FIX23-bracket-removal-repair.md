---
id: FIX23-bracket-removal-repair
group: FIX
wu: 15
diff_limit: 每页 ≤20 行变动
sources: [honglou]
scope: general
applicable: true
origin: honglou wiki/scripts/lint_missing_chars.py，检测 corpus_search 返回的 【】 包裹关键词被错误去除导致的丢字。2026-05 移植
tags: [fix, content, edit]
born: 2026-05-16
---

# FIX23 bracket-removal-repair — 【】括号去除修复

**定义**：扫描页面中因错误去除 `【】` 括号导致的丢字问题并修复。适用于搜索工具将命中词用 `【】` 包裹返回的 wiki（某些实例的 `corpus_search.py` 有此行为；若本实例无此行为则跳过本基因）。

## 背景

某些 wiki 的 `corpus_search.py` 实现会为标注匹配位置，将命中词用 `【】` 包裹返回（当前实例的 `corpus_search.py` 无此行为）。去除括号时有两种典型错误：

### 模式 A：丢字

原文"神经网络"、搜索"网络" → 返回"神经【网络】" → 若删除 `【网络】` 得"神经"（错误！应为"神经网络"）。

当关键词是单字且出现在复音词中时最易发生，如 `马【鞭】子` → 错误去除得 `马子`。

### 模式 B：空 wikilink

原文已有 `[[词条]]` → 搜索返回 `[[【词条】]]` → 若将 `【词条】` 替换为 `[[词条]]` 得 `[[[[词条]]]]`（错误！应只去除 `【】` 保留 `[[词条]]`）。

## 检测策略

### 策略 1：已知复音词匹配（快速）

在 blockquote 中查找已知复音词去掉首字后的错误形式：

```python
KNOWN_COMPOUNDS: dict[str, list[tuple[str, str]]] = {
    '鞭': [
        ('马鞭子', '马子'),
        ('跨马加鞭', '跨马加赶'),
    ],
    '匙': [('钥匙', '钥')],
    '钗': [('脂粉钗环', '脂粉环')],
    '灯': [('青灯古佛旁', '青古佛旁')],
    '尺': [('三尺来高', '三来高')],
    '丹': [('烧丹炼汞', '烧炼汞'), ('牡丹亭', '牡亭')],
}
```

### 策略 2：语料交叉验证（精确）

在原文语料中找到 blockquote 文本对应位置，比较字符出现次数。若 blockquote 中某字符出现次数显著少于原文对应段落中该字符出现次数，则标记为疑似丢失。

## 修复规则

| 条件 | 处理 |
|------|------|
| 已知复音词匹配命中 | 替换错误形式为正确复音词 |
| wikilink 嵌套（`[[【词条】]]`） | 只去除 `【】`，保留 `[[词条]]` |
| 非已知模式但明显丢字 | 人工复核，不自动修复 |

## 执行步骤

### 步骤一：全库扫描

```bash
python3 wiki/scripts/lint_missing_chars.py
```

扫描所有单字页面 blockquote，输出疑似丢字位置。

### 步骤二：逐页确认并修复

```bash
# 查看具体问题
python3 wiki/scripts/lint_missing_chars.py 鞭

# 自动修复（逐个确认）
python3 wiki/scripts/lint_missing_chars.py --fix
```

### 步骤三：新内容防护

- `edit_page.py` 写入前检查 `【】` 正确性
- 去除 `【】` 时只删括号本身，不删关键词
- 替换前检查关键词两侧是否有 `[[]]` 包裹，有则跳过替换

## WU 说明

15 WU（全库扫描 5 WU + 已知模式匹配 3 WU + 语料验证 4 WU + 自动修复 3 WU）。
