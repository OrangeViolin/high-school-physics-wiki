---
id: PRE9-corpus-ocr-qa
group: P
wu: 40
diff_limit: 每章≤20行
sources: []
scope: general
applicable: true
priority: P-P1
---

# PRE9 corpus-ocr-qa — 语料 OCR 质量保证

**定义**：PDF→TXT→Markdown 全过程的质量保证——校对 OCR 识别错误（错字、漏字、多字）、验证章节标题层级、校验公式/英文单词/排版一致性。

## 前置条件

- 语料已从 PDF 提取为纯文本格式
- 语料已初步转换为 Markdown 格式
- 原始 PDF 可供对照查阅

## 检查维度

| 维度 | 检查内容 | 严重程度 |
|------|----------|----------|
| 文字正确性 | OCR 识别错误（错字、漏字、多字） | 高 |
| 章节标题层级 | H1/H2/H3 是否正确标注、层级是否有跳级 | 高 |
| 英文单词 | 英文单词是否被错误拆分或合并 | 中 |
| 公式/数字 | 数学符号、公式、数字是否准确 | 高 |
| 排版一致性 | 缩进、对齐、伪换行、多余空白 | 中 |
| 特殊符号 | 破折号、引号、分隔符是否转换正确 | 中 |

## 执行步骤

### 步骤一：获取原始 PDF 作为参照

- 定位项目语料库中的原始 PDF 文件
- 如 PDF 不可直接文本提取，使用 PDF 页面截图辅助
- 记录当前 Markdown 版本号或时间戳

### 步骤二：逐章比照

```python
class OCRQAChecker:
    """
    逐章执行 OCR 质量检查，产出差异报告
    """
    def __init__(self, pdf_source, md_path):
        self.pdf_source = pdf_source  # 原始 PDF 路径
        self.md_path = md_path        # 当前 MD 文件路径
        self.issues = []
    
    def check_text_accuracy(self, pdf_text, md_text):
        """
        逐句比对文字正确性：
        - 提取 MD 文本中的句子
        - 在 PDF 文本中查找对应句子
        - 报告差异
        """
        pass
    
    def check_heading_hierarchy(self, md_text):
        """
        检查标题层级：
        - 不能有 H1 之外的跳级 (H2→H4)
        - 每个 H2 下至少有正文内容
        - 标题编号连续
        """
        headings = re.findall(r'^(#{1,6})\s+(.+)$', md_text, re.MULTILINE)
        issues = []
        for i, (level, title) in enumerate(headings):
            if level == '# ':
                continue  # H1 是章节标题，允许独立
            if len(level) > 3 and headings[i-1][0] not in ['#' * (len(level)-1)]:
                issues.append(f'标题跳级：{title} (前级 {headings[i-1][0]})')
        return issues
    
    def check_english_split(self, md_text):
        """
        检查英文单词被错误拆分：
        "artifi cial" → "artificial"
        "intelli gence" → "intelligence"
        """
        split_pattern = re.compile(r'[a-z]{2,}\s+[a-z]{2,}', re.IGNORECASE)
        suspicious = []
        for match in split_pattern.finditer(md_text):
            word = match.group()
            # 检查两个部分合并后是否是一个有效英文词
            combined = word.replace(' ', '')
            if spell_check.is_valid(combined):
                suspicious.append((match.start(), word))
        return suspicious
    
    def check_formula_integrity(self, md_text):
        """
        检查数学公式是否被错误拆分或丢失符号
        """
        issues = []
        # 检查常见的公式标记是否完整
        if r'$' in md_text:
            dollar_count = md_text.count(r'$')
            if dollar_count % 2 != 0:
                issues.append('LaTeX 公式标记不配对')
        return issues
    
    def run_all(self):
        """运行全部检查，产出综合报告"""
        md_text = pathlib.Path(self.md_path).read_text(encoding='utf-8')
        pdf_text = self.extract_pdf_text()
        
        return {
            'text_accuracy': self.check_text_accuracy(pdf_text, md_text),
            'heading': self.check_heading_hierarchy(md_text),
            'english_split': self.check_english_split(md_text),
            'formula': self.check_formula_integrity(md_text),
        }
```

### 步骤三：检查英文单词/公式是否被错误拆分

重点检查：
- PDF 排版换行导致的英文单词拆分（如 `intelli-\ngence` → `intelligence`）
- 公式符号是否被 OCR 误识别（如 `α` → `a`，`β` → `B`）
- 数字中的标点（如 `3,000` → `3 000` 或 `3000`）
- 科学术语的大小写是否正确

### 步骤四：修复格式问题

修复类型与处理方法：

| 问题类型 | 处理方式 |
|----------|----------|
| 伪换行 | 合并被错误拆分的段落（参考 PRE6） |
| 缩进丢失 | 恢复段落首行缩进或 blockquote 格式 |
| 英文单词拆分 | 合并被拆分的英文单词 |
| OCR 错字 | 对照 PDF 手动修正（仅修正确定无疑的错误） |
| 标题层级 | 调整标题标记（# 数量） |
| 特殊符号 | 替换为正确的 Unicode 字符 |

**重要约束**：
- 仅可修正 100% 确定的 OCR 错误
- 存疑之处标记为"待确认"不得擅自修改
- 每次修改必须注明修改依据

### 步骤五：输出 QA 报告

```markdown
## OCR QA 报告：<chapter-slug>

检查日期：YYYY-MM-DD
原始 PDF：corpus/raw/<chapter-slug>.pdf
当前 MD：corpus/<chapter-slug>.md

### 问题统计

| 类别 | 数量 | 已修复 | 待确认 |
|------|------|--------|--------|
| OCR 错字 | N | N | N |
| 标题层级 | N | N | N |
| 英文拆分 | N | N | N |
| 公式问题 | N | N | N |
| 格式问题 | N | N | N |

### 待确认清单

| 位置 | 问题描述 | 当前文本 | 疑似正确文本 |
|------|----------|----------|--------------|
| PNNN | 英文疑似拆分 | artifi cial | artificial |
| PNNN | 符号疑似错误 | a 粒子 | α 粒子 |

### 备注

- PDF 清晰度不足导致的模糊区域已标注
- 无法确认的修改需人工二次审核
```

## 版本管理

- QA 检查不直接修改语料文件
- 产出 QA 报告后，逐项确认修改
- 每次修复使用独立 commit，注明修复依据

## WU 说明

40 WU / 章（PDF 参照获取 3 WU + 文字逐句比对 18 WU + 英文/公式检查 8 WU + 格式修复 6 WU + QA 报告 5 WU）。各 wiki 章节数不同，总 WU 按实际章节数计算。

> 语料类型适配：epub 来源通常无 OCR 错字，重点转为格式/公式/标注错误；数字版 PDF 比扫描版错误率低，可酌情减少比对深度。各 wiki 按语料特点调整检查维度。
