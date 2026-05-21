---
id: PRE19-epub-to-txt
group: PRE
wu: 5
diff_limit: 一次性完成，产出 corpus/raw.txt
sources: []
scope: general
applicable: conditional
origin: memex 语料准备实践；epub 来源无需 OCR，直接解析 spine 顺序 XHTML 提取纯文本；epub_to_txt.py 移植自 honglou wiki；2026-05 沉淀
tags: [build, corpus]
born: 2026-05-19
---

# PRE19 epub-to-txt — epub 语料文本提取

**定义**：将 epub 源文件按 spine 顺序解析 XHTML，提取为纯文本（`corpus/raw.txt`），作为后续校勘流程的文字基准。epub 来源的专用入口，替代 PDF 流程中的 PRE17。

> 适用范围：epub 来源。PDF 来源跳过本步骤，改用 PRE17。

## 工具

```bash
python3 wiki/scripts/epub_to_txt.py <epub_file> --out corpus/raw.txt
```

脚本依赖标准库（`zipfile`、`re`），无需额外安装。

## 提取逻辑

1. 读取 `content.opf`，按 `<spine>` 顺序确定章节顺序
2. 逐章读取 XHTML，去除 `<script>`/`<style>` 块，块级标签转换为换行
3. 去除所有 HTML 标签，反转义 HTML 实体
4. 压缩多余空行（3+ 行 → 2 行），各章之间以双换行分隔

若无 `.opf`（极少数 epub），回退为按文件名排序提取所有 `.xhtml`/`.html` 文件。

## 与 PDF 流程的对比

| | epub（PRE19） | PDF（PRE17）|
|--|--------------|------------|
| 工具 | `epub_to_txt.py` | `pdftotext` / `pdfminer` |
| OCR 需要？ | 否 | 扫描版需要 |
| 图片提取 | 否（epub 图片不在文字流程中） | 是（PRE15） |
| 后续步骤 | PRE12（pandoc span 清理） | PRE6 / PRE9 / PRE12 |
| 结构保留 | 仅分段，无标题层级 | ppx 提取有层级但可能扁平化 |

## 后续步骤

epub 来源的标准流程：

```
PRE19 → corpus/raw.txt
    ↓
PRE12（normalize-pandoc-spans，清理 XHTML 转换残留）
    ↓
PRE6（corpus-linebreak-repair，修复断行）
    ↓
PRE7（chapter-pn-assign，赋号）
```

## 产出检验

- [ ] `corpus/raw.txt` 存在，可搜索文字
- [ ] 文件无乱码（中文字符正常显示）
- [ ] 章节顺序与原书一致（对照目录验证前 3 章）
- [ ] 无大段空白（若有，检查 opf spine 是否完整）

## WU 说明

5 WU（脚本执行 1 WU + 产出验证 2 WU + BIRTH.md 记录 2 WU）。
