---
id: LNT4-html-quality-lint
group: LNT
wu: 8
diff_limit: 每轮一个目录
sources: [shiji-kb]
scope: general
applicable: true
origin: shiji-kb scripts/lint_html.py——HTML 结构/编码/标题/字符转义/资源引用五维检查；2026-05 移植
tags: [detect, lint, format]
born: 2026-05-14
---

# LNT4 html-quality-lint — HTML 质量检查

**定义**：检查 HTML 文件的结构完整性——标签闭合/嵌套、编码声明、title 标签、特殊字符转义、资源引用存在性。

## 检查维度

| 维度 | 检查项 |
|------|--------|
| structure | HTML 标签闭合/嵌套、必需标签（html/head/body）存在性 |
| encoding | UTF-8 编码声明 `<meta charset="UTF-8">` |
| title | `<title>` 标签存在且非空 |
| chars | 纯文本中未转义的 `<` `>` 检测 |
| resources | CSS/JS 资源引用路径有效性 |

## 脚本

```bash
# 检查单个文件
python3 wiki/scripts/lint_html.py index.html

# 检查整个目录
python3 wiki/scripts/lint_html.py docs/

# 仅运行结构和编码检查
python3 wiki/scripts/lint_html.py --rules structure,encoding pages/

# JSON 输出
python3 wiki/scripts/lint_html.py pages/ --format json
```

## WU 说明

8 WU（文件遍历 2 WU + 结构解析 2 WU + 各维度检查 3 WU + 报告 1 WU）。
