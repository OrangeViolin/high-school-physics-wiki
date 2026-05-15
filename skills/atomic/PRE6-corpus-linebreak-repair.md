---
id: PRE6-corpus-linebreak-repair
group: PRE
wu: 15
diff_limit: 每轮≤1章修复
sources: []
scope: general
applicable: true
origin: memex 通用语料库伪换行修复规范；适用于 PDF 来源 wiki；2026-05 实践
---

# PRE6 corpus-linebreak-repair — 语料库 PDF 伪换行修复

**定义**：扫描 corpus 章节文本中因 PDF 排版换行产生的段落内伪分割，将被错误拆分为多段的同一自然段合并，同时同步修复 wiki 对应章节页。是 PRE7（PN全量标注）的前置步骤。

> 适用范围：PDF 来源 wiki（corpus 通过 pdftotext/OCR 提取）。epub 来源 wiki 的断行已在 PRE12-PRE14 处理，通常跳过 PRE6。

## 伪换行的特征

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
    
    # 通用规则：下行以小写字母或括号开头（明显是续文）
    if next_line[0].islower():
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
    r'^>', r'^#{1,6} ',  # blockquote 和标题
    r'^\d+\.',  # 有序列表
    r'^[•\-\*] ',  # 无序列表
    r'^```',  # 代码块
    r'^:::',  # 语义块
    r'^\[^\d',  # 图片引用
]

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
        
        # 尝试与下一段合并
        while (i + 1 < len(paragraphs)
               and not should_keep_separate(paragraphs[i + 1].strip())
               and is_linebreak_continuation(para.rstrip(), paragraphs[i + 1].lstrip(), lang)):
            para = para.rstrip() + paragraphs[i + 1].lstrip()
            i += 1
            count += 1
        
        merged.append(para)
        i += 1
    
    return '\n\n'.join(merged), count
```

## 双向同步修复

```python
def repair_chapter_with_sync(chapter_slug: str, corpus_path: str, wiki_pages_dir: str,
                              lang: str = 'cjk'):
    """
    修复 corpus 的同时同步更新 wiki 章节页
    chapter_slug: wiki 章节页 slug（如 'Chapter-1' 或 '第01章'，按具体 wiki 命名）
    corpus_path:  corpus 源文件路径
    wiki_pages_dir: wiki 章节页目录
    """
    # 1. 读取 corpus 章节范围
    corpus_content = pathlib.Path(corpus_path).read_text()
    chapter_range = extract_chapter_range(corpus_content, chapter_slug)
    
    # 2. 修复伪换行
    fixed_content, count = repair_chapter_linebreaks(chapter_range, lang)
    
    # 3. 更新 corpus（直接写入）
    update_corpus_chapter(corpus_path, chapter_slug, fixed_content)
    
    # 4. 同步更新 wiki 章节页
    sync_wiki_chapter(chapter_slug, fixed_content, wiki_pages_dir)
    
    print(f'{chapter_slug}：修复 {count} 处伪换行')
    return count
```

## 与 PRE7 的顺序关系

```
PRE6（断行修复）→ PRE7（PN段落编号全量标注）

必须先修复断行，否则 PN 编号会分配给伪段落，
导致后续引用时 PN 指向的是半截句子。
```

## WU 说明

15 WU / 章（识别扫描 5 WU + 手工验证边界案例 5 WU + 双向同步写入 5 WU）。各 wiki 章节数不同，总 WU 按实际章节数计算。
