---
id: PRE6-corpus-linebreak-repair
group: PRE
wu: 15
diff_limit: 每轮≤1章修复
sources: []
scope: general
applicable: true
origin: memex 通用语料库伪换行修复规范；适用于 PDF 来源 wiki；2026-05 实践
tags: []
born: 2026-05-12
---

# PRE6 corpus-linebreak-repair — 语料库 PDF 伪换行修复

**定义**：扫描 corpus 章节文本中因 PDF 排版换行产生的段落内伪分割，将被错误拆分为多段的同一自然段合并。**只修 corpus**，wiki 章节页留给 PRE7 之后的 `build_chapter_pages.py` 重建（PRE6 时章节页通常尚未存在）。是 PRE7（PN全量标注）的前置步骤。

> 适用范围：PDF 来源 wiki（corpus 通过 pdftotext/OCR 提取）。epub 来源 wiki 的断行已在 PRE12-PRE14 处理，通常跳过 PRE6。

> **执行顺序**：`PRE9（符号级修复）→ COR10（字级 OCR 修复）→ PRE6（断行修复）→ PRE7（PN 标注）`。COR10 必须在 PRE6 之前完成——行末字符错误（如丢失句末标点）会污染 PRE6 的合并判断，导致不该合并的段落被合并。

## 三类系统性错误分段（扫描版 PDF 特有）

扫描版 PDF 来源的语料存在三类可批量脚本修复的错误分段，优先用脚本处理后再做人工边界核验：

| 模式 | 识别特征 | 修复方法 | 例外 |
|------|---------|---------|------|
| 括号内英文名跨段拆分 | 上行末尾为 `（人名前半部分`，下行开头为英文姓名后半部分 `）` | 合并两段，保留括号 | 无 |
| 行尾逗号后错误分段 | 上行末尾为中文逗号 `，` 或顿号 `、` | 合并（逗号/顿号后不应分段） | 无 |
| 跨页假分段 | 上行无句末标点结尾，下行小写/括号/连接词开头（非句首） | 合并 | 诗歌各行之间保留软换行，不合并 |

**合并后英文边界检查（必做）**：

合并操作后，检查接合处的英文单词是否粘连：

```python
def check_english_boundary(prev_end: str, next_start: str) -> bool:
    """合并后接合处两侧各取3个字符，判断是否需要插入空格"""
    if re.match(r'[a-zA-Z]$', prev_end) and re.match(r'^[a-zA-Z]', next_start):
        return True  # 需要在接合处插入空格
    return False
```

## 伪换行的通用特征

PDF → 文字提取时，排版换行被保留为 `\n\n`（空行），导致本属同一自然段的文字被识别为两个独立段落：

```
# 错误状态（伪换行）
人工智能的第一个黄金时代开始于1956年的达特茅斯会议。这次会议奠定

了人工智能研究的基本框架，并催生了一批早期的研究程序。

# 正确状态（合并后）
人工智能的第一个黄金时代开始于1956年的达特茅斯会议。这次会议奠定了人工智能研究的基本框架，并催生了一批早期的研究程序。
```

## 识别规则

```python
import re

def is_linebreak_continuation(prev_line: str, next_line: str, lang: str = 'cjk') -> bool:
    """
    判断空行两侧是否构成伪换行（应合并）
    lang: 'cjk'（中日韩）或 'en'（英文）
    """
    if not prev_line or not next_line:
        return False
    
    # CJK 专用规则：上行以逗号/顿号/破折号结尾（明显未完句）
    if lang == 'cjk' and prev_line[-1] in '，、——':
        return True
    
    # 通用规则：上行为英文且末尾不是句末标点（PDF英文排版换行）
    SENTENCE_END = '.!?。！？'
    if re.match(r'^[A-Za-z\s\-]+$', prev_line) and prev_line[-1] not in SENTENCE_END:
        # 且下行为小写开头或非大写开头
        if next_line[0].islower() or next_line[0] in '（(，':
            return True
    
    # CJK 专用规则：下行以小写字母开头（明显是续文；英文新段落可合法以小写开头，不适用）
    if lang == 'cjk' and next_line[0].islower():
        return True
    
    # CJK 专用规则：下行以常见续句词组开头
    if lang == 'cjk' and next_line[:2] in ['（即', '（约', '（如']:
        return True
    
    # 通用规则：上行含破折号且下行是补充说明
    if '——' in prev_line and not next_line.startswith(('•', '-', '#', '>')):
        return True
    
    return False

# 不合并的例外
KEEP_SEPARATE_PATTERNS = [
    r'^>', r'^#{1,6} ',  # blockquote 和标题（含诗歌引语的 > 行）
    r'^\d+\.',  # 有序列表
    r'^[•\-\*] ',  # 无序列表
    r'^```',  # 代码块
    r'^:::',  # 语义块
    r'^\[^\d',  # 图片引用
]

# 诗歌段落检测：连续3行以上均短于20字且无标点结尾，视为诗歌体裁，整块保持独立
def is_poetry_block(paragraphs: list[str], idx: int) -> bool:
    """检测 idx 处段落是否属于诗歌块（前后各一段也短，且当前段为短行）"""
    def is_short_line(p: str) -> bool:
        p = p.strip()
        return p and len(p) < 20 and p[-1] not in '。！？.!?'
    window = paragraphs[max(0, idx-1):idx+2]
    return sum(1 for p in window if is_short_line(p)) >= 2

def should_keep_separate(line: str) -> bool:
    return any(re.match(p, line) for p in KEEP_SEPARATE_PATTERNS)

def repair_chapter_linebreaks(chapter_text: str, lang: str = 'cjk') -> tuple[str, int]:
    """修复章节伪换行，返回修复后内容和修复次数"""
    paragraphs = chapter_text.split('\n\n')
    merged = []
    count = 0
    i = 0
    
    while i < len(paragraphs):
        para = paragraphs[i]
        
        # 跳过应保持独立的段落
        if should_keep_separate(para.strip()):
            merged.append(para)
            i += 1
            continue
        
        # 诗歌块跳过合并
        if is_poetry_block(paragraphs, i):
            merged.append(para)
            i += 1
            continue

        # 尝试与下一段合并
        while (i + 1 < len(paragraphs)
               and not should_keep_separate(paragraphs[i + 1].strip())
               and not is_poetry_block(paragraphs, i + 1)
               and is_linebreak_continuation(para.rstrip(), paragraphs[i + 1].lstrip(), lang)):
            prev_end = para.rstrip()[-3:] if para.rstrip() else ''
            next_start = paragraphs[i + 1].lstrip()[:3] if paragraphs[i + 1].lstrip() else ''
            sep = ' ' if check_english_boundary(prev_end, next_start) else ''
            para = para.rstrip() + sep + paragraphs[i + 1].lstrip()
            i += 1
            count += 1
        
        merged.append(para)
        i += 1
    
    return '\n\n'.join(merged), count
```

## corpus 写入（只写 corpus）

```python
def repair_corpus_chapter(corpus_path: str, chapter_slug: str, lang: str = 'cjk') -> int:
    """
    修复 corpus 中指定章节的伪换行，直接写回 corpus 文件。
    不触及 wiki 章节页——章节页在 PRE7 之后由 build_chapter_pages.py 重建。
    """
    corpus_content = pathlib.Path(corpus_path).read_text()
    chapter_range = extract_chapter_range(corpus_content, chapter_slug)
    fixed_content, count = repair_chapter_linebreaks(chapter_range, lang)
    update_corpus_chapter(corpus_path, chapter_slug, fixed_content)
    print(f'{chapter_slug}：修复 {count} 处伪换行')
    return count
```

> **为什么不同步 wiki 章节页**：PRE6 执行时 wiki 章节页通常尚未生成（在 PRE7 之后由 `build_chapter_pages.py` 根据 corpus 重建）。如在 PRE6 阶段提前同步，PRE7 完成后重建会覆盖，形成无效操作；若章节页已存在（二次修复场景），同样应通过重建而非 PRE6 直接写来保持一致。

## 与相邻步骤的顺序关系

```
PRE9（符号级修复：\- 系列、HTML 残留）
  ↓
COR10（字级 OCR 修复：形近字、漏字——必须在 PRE6 之前）
  ↓
PRE6（断行修复：合并伪分段——只写 corpus）
  ↓
PRE7（PN 段落编号全量标注）
  ↓
build_chapter_pages.py（从 corpus 重建 wiki 章节页）

必须先修复断行，否则 PN 编号会分配给伪段落，
导致后续引用时 PN 指向的是半截句子。
```

## 年份跨段截断（第四类：双空行）

扫描版 PDF 中，年份数字（如 `1969`）有时因页内换行被双空行（段落分隔符）拆开，导致 `1969\n\n年市场下跌` 这样的错误分段。此类截断不在 `is_linebreak_continuation` 的单空行扫描范围内，需单独检测。

```python
def is_year_cross_paragraph(line: str, next_next_line: str, blank_count: int) -> bool:
    """
    检测双空行年份截断：上段末行纯四位数字，下下段开头为年/月/日等时间词
    blank_count: 两段之间空行数（需 >= 2 才触发）
    """
    if blank_count < 2:
        return False
    if not re.match(r'^\d{4}$', line.rstrip()):
        return False
    if re.match(r'^[年月日季]', next_next_line.lstrip()):
        return True
    return False
```

**修复方式**：将孤立的年份数字与下段开头合并，消除中间空行，恢复为 `1969年市场下跌` 形式。

> 注：逗号续行（`，` 结尾后跨单空行续接）已在 `is_linebreak_continuation` 的 CJK 规则中覆盖（`prev_line[-1] in '，、——'`），无需重复处理。

---

## 表格边界截断（第五类）

扫描版 PDF 分页恰好落在表格之前时，句子被切断：句子前半残留在前表段末尾，句子后半漂移到表格之后的后表段开头。此类截断不属于上表三类，需单独处理。

### 有条件检测（替代整体跳过）

旧逻辑对"下段为表格"整体跳过，会遗漏大量真截断。改为按前表段末字符判断：

```python
def is_table_boundary_truncation(pre_line: str, next_line: str) -> bool:
    """下段为表格时，根据前表段末字符判断是否截断"""
    if not (next_line.startswith('表') or next_line.startswith('|')):
        return False
    last_char = pre_line.rstrip()[-1] if pre_line.rstrip() else ''
    # 以句末标点结尾 → 正常引导表格，不截断
    if last_char in '。？！：…"\'）)』」':
        return False
    # 以汉字、逗号、连接词结尾 → 高置信截断
    return True
```

**结果分类**：

| 置信度 | 条件 |
|--------|------|
| `HIGH` | 跨页（doc.json 验证前后段来自相邻页）且末无句末标点 |
| `MED`  | 末无句末标点但未验证跨页 |
| `LOW`  | 行短或其他不确定情况 |

### 迭代清理：修复后对前表段重新检测

片段的"开头连接词"可能残留在前表段末尾，需迭代检测直到满足条件（最多3轮防止死循环）：

```python
for _ in range(3):
    if not is_table_boundary_truncation(pre_line, table_line):
        break
    # 将前表段末悬挂片段移到后表段开头
    pre_line, post_line = shift_fragment(pre_line, post_line)
```

### 可选增强：doc.json 页码置信度

若 wiki 提供了 `doc.json`，可查询前表段末文字块与后表段首文字块的页码差：
- 页码差 = 1 → 跨页截断，置信度升为 `HIGH`
- 页码差 > 1 或 = 0 → 保持 `MED`

### 报告分层输出

PRE6 生成的"待人工审阅"列表按置信度分层展示：

```
## 待人工审阅（HIGH，共 N 处）—— 强烈建议处理
...
## 待人工审阅（MED，共 N 处）
...
## 待人工审阅（LOW，共 N 处）—— 可暂跳过
...
```

---

## WU 说明

15 WU / 章（识别扫描 5 WU + 手工验证边界案例 5 WU + 双向同步写入 5 WU）。各 wiki 章节数不同，总 WU 按实际章节数计算。
