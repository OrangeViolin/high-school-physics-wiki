---
id: HKP22-page-format-check
group: HKP
wu: 5
diff_limit: 3行
sources: [shiji-kb]
scope: general
applicable: true
priority: H-P1（每11轮）
tags: [detect, fix, format, batch, scan]
born: 2026-05-17
---

# HKP22 page-format-check — 基础格式巡检

**定义**：每 11 轮执行一次全库格式巡检，检测无 frontmatter、无一级标题的页面，批量修复（每轮 ≤ 10 页）。

## 与 HKP13 的区别

- HKP13 format-check：单页修复，H 任务队列驱动
- HKP22 page-format-check：周期性全库扫描 + 批量修复，内置于 housekeeping 周期

## 检测脚本

```python
from pathlib import Path
PAGES = Path("docs/wiki/pages")
no_fm, no_h1 = [], []
for f in sorted(PAGES.rglob("*.md")):
    text = f.read_text(encoding="utf-8")
    has_fm = text.startswith("---")
    body = text[text.find("---", 3)+3:] if has_fm else text
    if not has_fm: no_fm.append(f.name)
    if not any(l.startswith("# ") for l in body.splitlines()):
        no_h1.append(f.name)
print(f"无frontmatter: {len(no_fm)} 页")
print(f"无#标题: {len(no_h1)} 页")
```

## 修复规则

| 问题 | 处理 |
|------|------|
| 无 frontmatter | 补最小 frontmatter（id/type/label/description） |
| 无 `# 标题` | 在 body 首行加 `# {label}` |
| 图片在标题下第一行 | 移至第一段之后 |

每轮最多修复 **10 页**，优先修复 person/concept 类型。
