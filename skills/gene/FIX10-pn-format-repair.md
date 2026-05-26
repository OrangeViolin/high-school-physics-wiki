---
id: FIX10-pn-format-repair
group: FIX
wu: 30
diff_limit: 每轮≤200页扫描，修复≤100处
sources: [shiji-kb]
scope: general
applicable: true
origin: tongjian wiki 发现83个文件中92处PN引注格式错误（顿号合并/斜线连接多个引注），批量修复为独立引注格式；fix_bad_pn.py；2026-05 实践
tags: [fix, pn, citation, batch, edit]
born: 2026-05-12
---

# FIX10 pn-format-repair — PN 格式错误批量修复

**定义**：扫描全库识别不符合规范的 PN 引注格式（多引注合并写法），批量修复为每个 PN 独立标注的标准格式。

## 与 QUO7 的区别

- **QUO7**（pn-format-lint）：巡检 PN 格式问题，生成报告，**不自动修复**
- **FIX10**（pn-format-repair）：发现并**直接修复**特定类型的格式错误

## 常见错误模式

```python
# 错误类型1：顿号合并（两个 PN 用顿号连接）
PATTERN_DUANHAO = r'（(\d{3}-\d{3})、(\d{3}-\d{3})）'
# 示例：（192-003、192-015）→ （192-003）（192-015）

# 错误类型2：同卷斜线省略（同一卷不同段）
PATTERN_SLASH_SAME = r'（(\d{3})-(\d{3})/(\d{3})）'
# 示例：（192-003/015）→ （192-003）（192-015）

# 错误类型3：全形斜线（不同卷）
PATTERN_SLASH_DIFF = r'（(\d{3}-\d{3})/(\d{3}-\d{3})）'
# 示例：（192-003/193-007）→ （192-003）（193-007）

# 错误类型4：括号内空格
PATTERN_SPACE = r'（\s*(\d{3})-(\d{3})\s*）'
# 示例：（ 192-003 ）→ （192-003）

# 错误类型5：脱字符脚注引注
PATTERN_CARET_CITE = r'\[\^(\d{3,4})-(\d{3,4})\]'
# 示例：[^008-001] → （008-001）
# Markdown 脚注语法 [^label] 被误用作 PN 引注，渲染为断开脚注链接。
# 仅匹配纯数字 PN（无卷号前缀），因为 [^VVV-NNN-PPP] 多段写法罕见且易混淆。
```

## 修复脚本

```python
import re, pathlib

FIXES = [
    # 顿号合并
    (re.compile(r'（(\d{3}-\d{3})、(\d{3}-\d{3})）'),
     lambda m: f'（{m.group(1)}）（{m.group(2)}）'),
    # 同卷斜线省略
    (re.compile(r'（(\d{3})-(\d{3})/(\d{3})）'),
     lambda m: f'（{m.group(1)}-{m.group(2)}）（{m.group(1)}-{m.group(3)}）'),
    # 全形斜线
    (re.compile(r'（(\d{3}-\d{3})/(\d{3}-\d{3})）'),
     lambda m: f'（{m.group(1)}）（{m.group(2)}）'),
    # 括号内空格
    (re.compile(r'（\s+(\d{3}-\d{3})\s+）'),
     lambda m: f'（{m.group(1)}）'),
    # 脱字符脚注引注
    (re.compile(r'\[\^(\d{3,4})-(\d{3,4})\]'),
     lambda m: f'（{m.group(1)}-{m.group(2)}）'),
]

def fix_pn_formats(content: str) -> tuple[str, int]:
    """返回修复后内容和修复次数"""
    fixed = content
    count = 0
    for pattern, replacement in FIXES:
        new_content, n = pattern.subn(replacement, fixed)
        fixed = new_content
        count += n
    return fixed, count

def scan_and_fix_all(pages_dir: str = 'docs/wiki/pages') -> dict:
    report = {'total_files': 0, 'fixed_files': 0, 'total_fixes': 0}
    for page_file in pathlib.Path(pages_dir).rglob('*.md'):
        content = page_file.read_text()
        fixed, count = fix_pn_formats(content)
        if count > 0:
            # 通过 edit_page.py 写入（遵守页面写入铁律）
            save_via_edit_page(page_file.stem, fixed)
            report['fixed_files'] += 1
            report['total_fixes'] += count
        report['total_files'] += 1
    return report
```

## 与项目无关的通用性

此动作对所有使用 PN 引注系统的 wiki 项目均适用，只需根据项目的 PN 格式（tongjian 的 `（NNN-PPP）` vs ai-history 的其他格式）调整正则表达式。

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


## WU 说明

30 WU（含全库扫描 10 WU + 批量修复 15 WU + 验证 5 WU）。