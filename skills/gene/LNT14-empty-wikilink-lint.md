---
id: LNT14-empty-wikilink-lint
group: LNT
wu: 4
diff_limit: 每页 ≤20 处修复
sources: [memex]
scope: general
applicable: true
origin: memex wiki/scripts/lint_empty_wikilinks.py，检测并修复空 wikilink [[]] 及 [[]][[词条]] 粘连。2026-05 固化
tags: [detect, fix, wikilink]
born: 2026-05-21
---

# LNT14 empty-wikilink-lint — 空 Wikilink 检查与修复

**定义**：扫描页面，检测 `[[]]` 空 wikilink 及 `[[]][[词条]]` 粘连两种问题，并自动修复。适用于所有 wiki 项目（支持分桶目录）。

## 背景

在批量编辑或 OCR 后处理过程中，偶发两类 wikilink 残留：

```
❌ 错误：[[]]               → 空 wikilink，渲染为死链
❌ 错误：[[]][[图灵]]       → 粘连写法，前一个 [[]] 是多余前缀
✅ 正确：[[图灵]]           → 正常链接
```

`[[]][[词条]]` 通常由"先写空占位、后填词条"的编辑习惯遗留，`[[]]` 则来自模板残留或误操作。

## 检测规则

```python
import re
EMPTY_WIKILINK_RE = re.compile(r'\[\[\]\]')
```

`[[]]` 匹配即为问题（无论上下文），按行报告位置与上下文片段。

## 修复策略

两步顺序执行，先处理粘连再删除残留：

| 原始 | 修复结果 | 说明 |
|------|---------|------|
| `[[]][[图灵]]` | `[[图灵]]` | `[[]][[` → `[[`，粘连消除 |
| `[[]]` | `` | `re.sub(r'\[\[\]\]', '', text)`，直接删除 |

## 执行步骤

### 步骤一：全库扫描

```bash
python3 wiki/scripts/lint_empty_wikilinks.py
```

输出格式：
```
发现 N 个页面有问题：

  图灵.md:
    line 12: empty [[]] at ...文本 [[]] 更多...

使用 --fix 参数自动修复（N 个页面）
```

### 步骤二：自动修复

```bash
# 全库修复
python3 wiki/scripts/lint_empty_wikilinks.py --fix

# 单页修复（支持中文 slug）
python3 wiki/scripts/lint_empty_wikilinks.py --fix 图灵
```

### 步骤三：验证

```bash
python3 wiki/scripts/lint_empty_wikilinks.py
# 应输出：✓ 所有页面无空 wikilink
```

## 集成到出口质量门（E5）

在 `workflow-exit-gate.md` E5 步骤中以 WARN 模式调用，不阻断 commit：

```bash
python3 wiki/scripts/lint_empty_wikilinks.py
# 有输出则记录警告，commit 正常进行
```

## 已知限制

- 修复删除的是 `[[]]` 本身，不补填正确链接——正确目标由人工或上游编辑流程决定
- 若 `[[]]` 出现在代码块（` ``` `）或引文中，脚本仍会检测并修复，需人工确认

## WU 说明

4 WU（扫描 1 WU + 修复 2 WU + 验证 1 WU）。
