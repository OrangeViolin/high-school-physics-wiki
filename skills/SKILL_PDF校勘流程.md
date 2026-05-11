# SKILL_PDF校勘流程 — Searchable PDF → Markdown 转换与校勘

> 适用于：可检索 PDF（文字层完整）→ 结构化 Markdown 的全流程处理。
> 基于《人工智能简史》第3版（2026）实践沉淀。

---

## 一、前置判断

### PDF 类型鉴别

| 类型 | 特征 | 本流程适用？ |
|------|------|------------|
| Searchable PDF | 可复制文字，有文字层 | ✅ 完全适用 |
| 扫描 PDF（无文字层） | 全是图片，不可复制 | ⚠️ 需先 OCR（tesseract 等） |
| 混合 PDF | 部分页有文字层，部分是图片 | ⚠️ 分段处理 |

### 工具准备

```bash
pip install pdfminer.six pillow
apt install poppler-utils   # pdfimages, pdftoppm, pdftotext
# ppx（PDF结构化提取）: 按项目安装方式
```

---

## 二、双路径提取

同时提取两路，互为校对基准：

### 路径 A：文字基准（TXT）

```bash
pdf2txt.py input.pdf > raw.txt
# 或
pdftotext -layout input.pdf raw.txt
```

初步清理（去页眉页脚、合并断行、删 CMYK 色标）：

```python
# 典型清理模式
# 1. 去 CMYK 印刷标记（首行）
# 2. 去页眉页脚（正则匹配书名+页码模式）
# 3. 合并 PDF 物理断行（行末无标点且下行非段首）
# 4. 脚注分隔线 ——————— 保留作标记，内容在下一行
```

**用途：** 作为文字层真值，用于核查 MD 中的 OCR 形近字错误。

### 路径 B：结构化 MD（ppx 或同类工具）

```bash
ppx input.pdf --output output.md --images images/
```

ppx 同时提取图片，按页码命名 `images/[页码]-[序号].png`。

**已知局限：**
- 中文形近字 OCR 错误
- 图片提取质量低（300-500px）
- 标题层级全部扁平化为 `##`
- 脚注内容丢失（仅保留正文上标标记）
- 代码/缩进内容压平
- 诗歌/引语格式丢失

---

## 三、校勘流程（十轮）

### 第一轮：全文 Lint

扫描整个 MD，按严重程度分类报告：

| 类别 | 典型问题 |
|------|---------|
| 严重 | H1/H2 截断、外部碎片插入正文、TCPDF 水印文字 |
| 中等 | 表格"续"标注混入正文、章节编号乱序 |
| 轻微 | 多余空行、标题格式不统一 |

---

### 第二轮：TXT 基准对照

以清理后的 TXT 为真值，Python 脚本逐段比对：

#### 2.1 中文形近字 OCR 错误（逐一人工确认）

常见形近对：

| 错字 | 正字 | 形近特征 |
|------|------|---------|
| 几 | 儿 | 末笔差异 |
| 人 | 入 | 笔画方向 |
| 土 | 士 | 横笔位置 |
| 带/帮 | — | 上部结构 |
| 信/传 | — | 右旁不同 |

检测脚本思路：
```python
# 对比 MD 段落和 TXT 对应段落，找汉字差异
# 重点搜索：人名（固定字符串）、专有术语
```

#### 2.2 错误分段（三类模式，批量修复）

```python
import re

def fix_splits(text):
    lines = text.split('\n')
    result = []
    i = 0
    while i < len(lines):
        line = lines[i]
        # 模式1：行尾逗号后有空行，下行以（开头
        # 模式2：行尾无标点，下行以（开头（英文名括注）
        # 模式3：行尾无标点，下行首字为小写英文或中文（PDF断行）
        # → 删除中间空行，合并为同一段落
        result.append(line)
        i += 1
    return '\n'.join(result)
```

**例外：** 诗歌各行之间不合并；代码块内不处理。

---

### 第三轮：格式与结构规范化

#### 3.1 标题层级重建

ppx 输出全为 `##`，需按语义重新分层：

```
# → 书名（仅1处）
## → 章
### → 节
#### → 小节
```

方法：核对 TXT 目录页，逐章手动映射。

#### 3.2 图片 Caption 空行

每张图片的格式应为：
```markdown
![说明](images/xxx.png)

图N.N 图片说明文字

正文继续...
```

图片行后、caption 后各需一个空行，共2处。

#### 3.3 代码块与缩进恢复

树形结构、伪代码、目录缩进用 ` ``` ` 代码块保留，否则 Markdown 渲染时缩进全部丢失。

#### 3.4 LaTeX 数学公式

ppx 提取的公式内部可能含多余空格（OCR断字）：

```
\mathrm{K C} → \mathrm{KC}
\mathrm{t i m e} → \mathrm{time}
```

谓词逻辑表达式建议转为 KaTeX 块格式：
```latex
\[ \operatorname{Physicist}(\operatorname{Newton}) \]
```

---

### 第四轮：TXT 全面比对补漏

重点检查以下容易丢失的内容：

| 内容类型 | ppx 丢失风险 | 恢复方法 |
|---------|------------|---------|
| 脚注 | 高（41条全丢） | 从TXT按 `———` 分隔符提取，blockquote格式插入 |
| 章节标题 | 中（偶发） | 对照TXT目录逐章核对 |
| 目录条目 | 中（偶发） | 对照TXT目录核查编号连续性 |
| 引语/诗歌 | 高 | 识别章首引语块，转为 blockquote |

脚注插入格式：
```markdown
> ① 脚注原文内容...
```

双语引语（英文+中文）之间需插入空的 `>` 行，否则渲染为同一段落：
```markdown
> English quote here.
>
> 中文译文在这里。
>
> —— 作者
```

---

### 第五轮：图像处理

#### 5.1 方向检查

印刷横版图片常被旋转90°存储。检查并修正：

```python
from PIL import Image

img = Image.open('xxx.png')
# 若图片宽<高但内容应为横向 → 旋转
rotated = img.rotate(90, expand=True)  # CCW
# 或
rotated = img.rotate(180, expand=True)  # 颠倒
rotated.save('xxx.png')
```

**注意：** 批量高清提取后，已旋转的图片方向会被重置，需重新旋转。

#### 5.2 批量高清提取

ppx 提取图片质量低（300-500px）。用 `pdfimages` 从 PDF 直接提取嵌入图：

```bash
# 列出所有嵌入图及其尺寸/PPI
pdfimages -list input.pdf

# 提取第N页的图片
pdfimages -f N -l N -png input.pdf /tmp/page_N_imgs
```

对比新旧尺寸，提升比 > 1.5x 则替换。

#### 5.3 截断图片修复

`pdfimages` 提取的图片可能只是 PDF 嵌入的一个裁切区域，不完整。
改用 `pdftoppm` 渲染整页，再裁出图表区域：

```python
import subprocess
from PIL import Image

# 以300DPI渲染第N页
subprocess.run(['pdftoppm', '-r', '300', '-f', str(page), '-l', str(page),
                '-png', 'input.pdf', '/tmp/page'])

img = Image.open(f'/tmp/page-{page:03d}.png')
w, h = img.size
# 裁出图表区域（跳过页眉/页脚）
crop = img.crop((left, top, w - right, bottom))
crop.save('output.png')
```

#### 5.4 图片完整性核查

```bash
# 列出 PDF 中所有图片（页码、尺寸、PPI）
pdfimages -list input.pdf > /tmp/pdf_images.txt

# 列出 MD 中所有图片引用
grep -o 'images/[0-9]*-[0-9]*\.png' corpus.md | sort -u
```

交叉比对：找出 PDF 中有实际内容图片但 MD 未引用的页面。
（忽略全页背景图 > 3000px 和装饰性页脚条）

---

### 第六轮：表格处理

识别图片形式的表格，转为 Markdown 表格：

```python
# 检测候选：有图片引用，图片下方无 | 开头的行
import re

with open('corpus.md') as f:
    content = f.read()

image_refs = re.finditer(r'!\[.*?\]\((images/.*?)\)', content)
for m in image_refs:
    pos = m.end()
    next_500 = content[pos:pos+500]
    if '|' not in next_500:
        print(f"候选表格图片: {m.group(1)}")
```

对候选图片：对照 TXT 判断是否为真正表格，如是则手动转录为 Markdown 格式。

---

### 第七轮：独立语言校对

不参照 TXT，从语义和语法角度通读，重点：
- 缺字/多字（如"最为知"→"最为人知"）
- 人名笔误（中文错字、整句重复）
- 标点不当

分三轮进行，直至无新发现。

---

### 第八轮：标点规范化

#### 8.1 引号配对

检测双右引号（两个 U+201D）：

```python
import re
with open('corpus.md') as f:
    lines = f.readlines()

for i, line in enumerate(lines, 1):
    # 找连续两个右引号
    if '””' in line or line.count('”') > line.count('“'):
        print(f"L{i}: {line.rstrip()}")
```

#### 8.2 中文正文中的半角标点

```python
import re

def fix_halfwidth_in_chinese(text):
    result = []
    for i, ch in enumerate(text):
        if ch in ',:?' and i > 0 and i < len(text) - 1:
            prev = text[i-1]
            next_ = text[i+1]
            # 若前后均为中文字符
            if ord(prev) > 0x2E80 or ord(next_) > 0x2E80:
                ch = {',' : '，', ':' : '：', '?' : '？'}[ch]
        result.append(ch)
    return ''.join(result)
```

---

### 第九轮：英文拼写校对

系统检查英文人名、书名、技术术语：

```bash
# OCR 常见替换：rn→m, l→1, O→0
grep -n "backpropagtion\|propogation\|perceptorn" corpus.md

# 重点人名（按领域列出，逐一grep）
# 示例：
grep -n "Schmidhuber\|Hochreiter\|Rumelhart\|Rosenblatt" corpus.md
```

常见 OCR 字符混淆：

| 错误模式 | 示例 | 检测方法 |
|---------|------|---------|
| 字母重复 | `Linnaimmma` | 正则 `([a-z])\1{2,}` |
| rn→m | `Leaming` | grep 已知词变体 |
| 数字/字母混 | `1earning` | grep `[0-9][a-z]` |

---

### 第十轮：特殊语言文字校对

如文中含非中英文内容（俄文、希腊文、阿拉伯文等）：

1. 对照原图（若有）或原始来源逐字核对
2. 重点检查：括号配对、函数符号、拼写
3. 补录 OCR 可能完全遗漏的段落（如参考文献列表、收稿日期）
4. 图片与文字内容的相对位置：应为「图片 → caption → OCR全文」顺序

---

## 四、原文本身错误的识别

区分**转换错误**（OCR/ppx 引起）和**原文笔误**（书稿本身）：

| 特征 | 转换错误 | 原文笔误 |
|------|---------|---------|
| TXT 中也有 | 否（TXT 正确） | 是（TXT 与 MD 一致，均错） |
| 形近字规律 | 有（字形相似） | 无（任意替换） |
| 跨介质一致 | 否 | 是（PDF/TXT/MD 均错） |

原文笔误重点检查：

- **英文拼写**：人名中间名、字母重复（`Sammual`→`Samuel`）
- **引用年份**：与参考文献列表交叉核查，与同段其他年份比较
- **作者姓名**：著名论文作者（如反向传播三人组 Rumelhart/Hinton/**Williams**）
- **目录完整性**：章节编号连续性检查（跳号意味着遗漏）
- **章节标题**：对照目录核查每章标题是否存在

---

## 五、检查清单

校勘完成前逐项确认：

- [ ] TXT 对照：形近字 OCR 错误全部修正
- [ ] 错误分段：三类模式批量修复
- [ ] 标题层级：按语义重新分层（4级）
- [ ] 脚注：全部从 TXT 提取并插入
- [ ] 图片方向：逐张目视确认
- [ ] 图片质量：pdfimages 高清替换
- [ ] 表格：图片形式表格转 Markdown
- [ ] 引号配对：无双右引号
- [ ] 中文全角标点：无半角逗号/问号/冒号
- [ ] 双语引语：英中之间有空 `>` 行
- [ ] 英文拼写：关键人名/术语逐一 grep 核查
- [ ] 原文笔误：与参考文献交叉核查年份/人名

---

*沉淀自《人工智能简史》第3版校勘实践（2026-05）*
