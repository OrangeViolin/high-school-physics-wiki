---
id: LNT9-partial-wikilink-lint
group: LNT
wu: 10
diff_limit: 每页 ≤5 处修复
sources: [ai-history]
scope: general
applicable: true
origin: ai-history wiki/scripts/lint_partial_wikilinks.py，检测 wikilink 拆分英文单词的问题。2026-05 移植
tags: [detect, fix, wikilink]
born: 2026-05-17
---

# LNT9 partial-wikilink-lint — 英文单词内部 wikilink 检查

**定义**：扫描页面，检测 wikilink 将英文单词拆散的问题（如 `GR[[OSS]]BERG`），并自动修复为纯文本。适用于任何中英混排的 wiki。

## 背景

在双语 wiki 中，wikilink 可能意外插入英文单词中间，将完整单词拆散：

```
❌ 错误：GR[[OSS]]BERG           → 单词 "GROSSBERG" 被拆散
❌ 错误：TATTE[[密码学|RSA]]LL   → 单词 "TATTERSALL" 被拆散
✅ 正确：GROSSBERG                → 纯文本（或全词链接 [[GROSSBERG]]）
```

这类问题源于 OCR 识别后或手动编辑时，单词与链接边界未对齐。被拆散的单词无法被阅读、搜索或正确渲染。

## 检测规则

### 规则 1：单词内部 wikilink

**条件**：wikilink 两侧紧邻英文字母（`A-Za-z`），即 wikilink 在一个英文单词内部。

```python
import re

PARTIAL_RE = re.compile(r'(?<=[A-Za-z])\[\[([^\]]+)\]\](?=[A-Za-z])')
```

### 规则 2：修复策略

将单词内部 wikilink 替换为对应的纯文本：

```python
def _display_text(link_content: str) -> str:
    """从 [[target|display]] 或 [[target]] 中提取纯文本"""
    if '|' in link_content:
        return link_content.split('|', 1)[1]
    return link_content
```

| 原始 | 修复结果 |
|------|---------|
| `GR[[OSS]]BERG` | `GROSSBERG`（用 `OSS` 替换，拼接完整单词） |
| `TATTE[[密码学\|RSA]]LL` | `TATTERSALL`（用 `RSA` 替换） |
| `[[RSA]]加密` | 不受影响（wikilink 不在单词内部） |

## 执行步骤

### 步骤一：全库扫描

```bash
python3 wiki/scripts/lint_partial_wikilinks.py
```

输出格式：
```
发现 N 个问题（M 个页面）：
  页面名.md (N 处):
    line N: GROSS【OSS】BERG
    上下文: ...text GR[[OSS]]BERG text...
```

### 步骤二：自动修复

```bash
# 全库修复
python3 wiki/scripts/lint_partial_wikilinks.py --fix

# 单页修复
python3 wiki/scripts/lint_partial_wikilinks.py --fix 页面名
```

### 步骤三：验证

```bash
# 确保零残留
python3 wiki/scripts/lint_partial_wikilinks.py
# 输出应为：✓ 所有页面无单词内部 wikilink
```

## 已知限制

- 只检测 ascii 字母边界（`A-Za-z`），数字开头的单词不会被匹配
- 修复后英文单词可能仍有拼写错误——本工具不修正拼写，只移除 wiki 语法
- 若全词都应链接（如 `GR[[OSSBERG]]`），需手动改为完整链接

## WU 说明

10 WU（全库扫描 3 WU + 自动修复 5 WU + 验证 2 WU）。
