---
id: HKP13-format-check
group: HKP
wu: 5
diff_limit: 3行
sources: [shiji-kb]
applicable: true
priority: H-P1
scope: general
tags: [fix, format]
born: 2026-05-17
---

# HKP13 format-check — 基础格式修复

**定义**：修复页面基础格式问题（缺一级标题、frontmatter 缺失、YAML 格式错误等）。

## 检测项

| 问题 | 修复方式 |
|------|---------|
| 无 frontmatter | 补充最小 frontmatter（id/type/label/description） |
| 无 `# 一级标题` | 在 body 首行加 `# {label}` |
| frontmatter YAML 缩进错误 | 修正缩进 |
| description 字段名拼写错误 | 修正字段名 |

## 检测脚本（通用）

```python
from pathlib import Path
PAGES = Path("docs/wiki/pages")
for f in sorted(PAGES.rglob("*.md")):
    text = f.read_text(encoding="utf-8")
    has_fm = text.startswith("---")
    if not has_fm:
        print(f"[无FM] {f.name}")
    body = text[text.find("---", 3)+3:] if has_fm else text
    if not any(l.startswith("# ") for l in body.splitlines()):
        print(f"[无H1] {f.name}")
```

## 后置检查

- 页面有 frontmatter + `# 一级标题`
- YAML 可正常解析
