---
id: LNT12-non-latin-ocr
group: LNT
wu: 15
diff_limit: 按实际非拉丁文字页数
sources: []
scope: general
applicable: conditional
origin: ai-history PN分配前预处理工作记录第十轮（俄文OCR校对292页）；2026-05 实践
tags: [detect, audit]
born: 2026-05-17
---

# LNT12 non-latin-ocr — 非拉丁字符 OCR 核验

**定义**：针对书中包含非拉丁文字（俄文、希腊文、阿拉伯文、日文、韩文等）的章节或段落，对照原始 PDF 图片逐字核验 OCR 识别质量。

> **条件执行**：仅当书中确认存在非拉丁文字时执行。执行前先确认语言类型和分布范围。中文书中的中文正文不在本步骤范围内（由 PRE9 形近字检查覆盖）；本步骤专门针对书中嵌入的**外语文字块**。

## 适用场景

- AI 历史类书籍：引用俄文早期论文
- 哲学/语言学书籍：引用希腊文原典
- 数学书：希腊字母变量密集（α β γ 等，由 PRE9 公式检查覆盖，此处指整句希腊文）
- 东亚语言书籍中嵌入的日文/韩文引用

## 执行步骤

### 步骤一：确认是否需要执行

```bash
# 扫描 MD 文件中的非 ASCII 非中文字符
python3 -c "
import re, pathlib
files = list(pathlib.Path('docs/wiki/pages').rglob('*.md'))
for f in files:
    text = f.read_text()
    # 俄文 Cyrillic (U+0400–U+04FF)
    cyrillic = re.findall(r'[Ѐ-ӿ]+', text)
    # 希腊文 (U+0370–U+03FF)
    greek = re.findall(r'[Ͱ-Ͽ]{3,}', text)  # 3个以上才算句子
    # 阿拉伯文 (U+0600–U+06FF)
    arabic = re.findall(r'[؀-ۿ]+', text)
    if cyrillic or greek or arabic:
        print(f'{f.name}: 俄文{len(cyrillic)} 希腊{len(greek)} 阿拉伯{len(arabic)}')
"
```

若无输出，书中无需处理的非拉丁文字，跳过本步骤。

### 步骤二：定位非拉丁文字段落

```bash
# 找出包含俄文的段落（以页码或章节文件名输出）
find docs/wiki/pages -name '*.md' | xargs grep -n $'[Ѐ-ӿ]'
```

记录每处的：文件名、行号、内容类型（标题/正文段落/引注/参考文献条目）。

### 步骤三：对照原始 PDF 图片核验

核验方法：

```bash
# 从 PDF 提取对应页的高清截图用于对照
pdftoppm -r 200 -png -f PAGE_NUM -l PAGE_NUM corpus/raw/book.pdf /tmp/page_check
# 打开 /tmp/page_check-PAGE_NUM.png 与 MD 内容逐字比对
```

重点核验项：
1. **标题/章节名完整性**：首词是否被截断或误识
2. **括号与标点配对**：`r(x)` 是否被误识为 `r(x`
3. **数学符号与文字混合**：`p(y) и s(y)` 中的连词是否正确
4. **拼写正确性**：同音字或形近字错误（如 `лемме` → `леме`）
5. **参考文献完整性**：作者名、刊名、年份是否全部保留

### 步骤四：处理原书错误

如确认是**原书**印刷错误（非 OCR 识别错误），保留原文，在后方添加注释：

```markdown
Thomas Sammual Kuhn <!-- 原书如此，正确应为 Samuel -->
```

如确认是 **OCR 识别错误**，直接修正并在 commit message 中注明。

### 步骤五：输出核验报告

```markdown
## 非拉丁字符 OCR 核验报告

书籍：{{Wiki Name}}
核验日期：YYYY-MM-DD
涉及语言：俄文（Cyrillic）
涉及页码：第292页（论文引用章节）

| 位置 | 错误文字 | 正确文字 | 类型 |
|------|---------|---------|------|
| Ch.8 第292页标题 | Ратнике сообщения | Краткие сообщения | OCR误识 |
| Ch.8 公式 | r(x, p(y) | r(x), p(y) | 括号错误 |
| Ch.8 参考文献 | следующей леме | следующей лемме | OCR拼写 |

缺失内容补录：
- ЛИТЕРАТУРА 参考文献部分（原为空白，从PDF图片重新识别）
```

## WU 说明

15 WU 基础（扫描定位 3 WU + PDF 截图获取 3 WU + 逐字核验 6 WU + 报告 3 WU）。涉及非拉丁文字段落超过 5 页时，每增加 1 页增加 2 WU。
