---
id: LNT5-table-format-lint
group: LNT
wu: 5
diff_limit: 每轮可选
sources: [shiji-kb]
scope: general
applicable: true
origin: shiji-kb scripts/fmt_md_tables.py——Markdown 表格 CJK 宽字符感知对齐格式化；2026-05 移植
---

# LNT5 table-format-lint — Markdown 表格格式检查

**定义**：检查并修复 Markdown 表格的列对齐，支持 CJK 宽字符（中文/日文/韩文），零依赖。

## 脚本

```bash
# 原地格式化一个文件
python3 wiki/scripts/fmt_md_tables.py file.md

# 预览（不写入）
python3 wiki/scripts/fmt_md_tables.py file.md --dry-run

# 批量格式化
python3 wiki/scripts/fmt_md_tables.py wiki/public/pages/*.md
```

## WU 说明

5 WU（文件扫描 1 WU + 格式化 3 WU + 验证 1 WU）。
