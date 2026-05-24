---
name: CHK12-chapter-integrity-check
group: CHK
description: Phase 4 章节导入后执行章节完整性检查（C01–C07）：注册完整性、type/label/book_seq 正确性、frontmatter 一致性、语料 H2 全覆盖。支持 --fix 自动修复 pages.json。各 wiki 须在 local/chapter_list.py 中定义 EXPECTED_CHAPTERS。
wu: 3
scope: all-wikis
applicable: true
sources: [wiki]
tags: [chapter, qa, validation, birth]
born: 2026-05-23---

# CHK12: 章节完整性检查

**定义**：Phase 4 章节导入完成后，对 `pages.json` 注册表和章节页面文件执行系统化完整性检查。覆盖 type 错误、label 不匹配、book_seq 缺失、frontmatter 破坏等人工验证容易漏检的问题。

## 前置条件

- Phase 4 章节导入已完成（`docs/wiki/pages/` 下存在章节文件）
- `docs/wiki/pages.json` 已生成
- 本 wiki 的 `local/chapter_list.py` 已按格式定义 `EXPECTED_CHAPTERS`

## local/chapter_list.py 格式

```python
# 格式：(book_seq, page_id, label)
EXPECTED_CHAPTERS = [
    (0, 'Preface', '前言'),
    (1, 'ch01-slug', '第一章　标题'),
    # ...
]
NON_CHAPTER_PAGES = {'About', '目录'}
```

## 检查项

| 项 | 内容 |
|----|------|
| C01 | pages.json 含全部预期章节 |
| C02 | 每个章节 type == "chapter" |
| C03 | 每个章节含 chapter + book_seq 字段且数值连续 |
| C04 | 每个章节 label 与预期一致 |
| C05 | 非章节页面不含 chapter 字段 |
| C06 | 语料库所有 H2 均被章节覆盖（需 corpus/raw/doc_final.md 存在） |
| C07 | 章节页面文件 frontmatter 与 pages.json 注册信息一致 |

## 执行方式

```bash
# 检查
python3 wiki/scripts/chapter_integrity.py

# 检查 + 自动修复 pages.json（C02/C03/C04/C05）
python3 wiki/scripts/chapter_integrity.py --fix

# 修复后重新检查确认
python3 wiki/scripts/chapter_integrity.py
```

返回码：0 = 全部通过，1 = 有错误。

## 脚本位置

`$MEMEX_ROOT/wiki/scripts/chapter_integrity.py`（子 wiki 通过 symlink 或直接引用使用）

## WU 说明

3 WU = 一次完整检查+修复循环。
