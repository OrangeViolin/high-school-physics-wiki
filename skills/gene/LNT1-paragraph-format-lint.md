---
id: LNT1-paragraph-format-lint
group: LNT
wu: 20
diff_limit: 每轮一个 wiki 全部页面
sources: [shiji-kb]
scope: general
applicable: true
origin: shiji-kb SKILL_02a2 回车规则——130 章标注文件段落格式问题修复实践中提炼的四类规律（引号内不断行/平行结构拆行/短段合并/叙事段保护）；2026-05 移植
tags: [detect, lint, format, content]
born: 2026-05-17
---

# LNT1 paragraph-format-lint — 段落格式质量检查

**定义**：检查 wiki 页面段落格式的四大类问题——引号完整性、平行结构拆行机会、短段落合并机会、异常段落长度告警。适用于任何含结构化文本的 wiki。

## 检查维度

```python
LINT_DIMENSIONS = {
    'quote_integrity': '引号完整性——同一引号块内不可断行',
    'parallel_structure': '平行结构——3+ 相似短句应每句一行',
    'over_segmentation': '过度分段——过短独立段落（< 30 字）应合并',
    'paragraph_health': '段落健康度——平均长度、极值告警',
}
```

## 检测规则

### 规则 1：引号内不断行（最高优先级）

**原则**：引号内文字无论多长，必须保持在同一行内。断行只能发生在右引号之后。

**违反示例**（引号内断行）：
```markdown
某公曰："臣闻有文事者必有武备。
古者诸侯出疆，必具官以从。
请具左右司马。"
```

**正确示例**（保持一行，断在 `"` 后）：
```markdown
某公曰："臣闻有文事者必有武备。古者诸侯出疆，必具官以从。请具左右司马。"
某公曰："诺。"
```

**检测方法**：
```
扫描所有形如 "..." 或 "..." 的引号块，
若同一对引号内出现 \n（换行符）→ 标记为违规
```

### 规则 2：平行结构拆行

**原则**：≥ 3 句结构相似的短句（均长 ≤ 80 字）应每句一行。

**典型平行模式**：

| 模式 | 示例 | 判定 |
|------|------|------|
| 世系链 | 某卒，子某立。某卒，某立。 | 3+ 句结构相同 |
| 纪年串 | 某年，某事。某年，某事。 | 3+ 句含时间标记 |
| 密集列举 | 封某于某，封某于某。 | 3+ 句平行 |
| 功绩录 | 攻某，破某。击某，取某。 | 3+ 句短事件 |

**检测方法**（骨架相似度算法）：
```python
def detect_parallel_structure(paragraph: str) -> bool:
    """检测段落是否由平行短句构成"""
    sentences = split_by_end_punct(paragraph)  # 按 。！？分割
    if len(sentences) < 3:
        return False
    avg_len = sum(len(s.strip()) for s in sentences) / len(sentences)
    if avg_len > 80:  # 长句不拆
        return False
    return True
```

### 规则 3：禁止过度分段

**原则**：过短独立段落（< 30 字）应合并到相邻段落，除非是独立对话、引用或标题。

**检测方法**：
```python
def detect_over_segmentation(pages_dir: str, threshold: int = 30) -> list[dict]:
    """
    扫描所有页面，标记过短段落
    """
    issues = []
    for page_file in glob.glob(f'{pages_dir}/**/*.md', recursive=True):
        content = Path(page_file).read_text()
        paragraphs = re.split(r'\n\n+', content)
        for i, p in enumerate(paragraphs):
            stripped = strip_markdown(p)
            if 0 < len(stripped) < threshold:
                issues.append({
                    'file': page_file,
                    'para_num': i,
                    'length': len(stripped),
                    'text': stripped[:60],
                    'suggestion': '考虑合并到相邻段落',
                })
    return issues
```

### 规则 4：段落健康度指标

```python
PARAGRAPH_HEALTH_METRICS = {
    'target_avg_length': (50, 300),    # 段落平均字数舒适区间
    'short_para_ratio_max': 0.2,       # < 30 字段落占比不应超过 20%
    'max_para_length': 800,            # 单段上限（超长应拆分）
}
```

## 脚本

```bash
# 全库段落格式检查
python scripts/lint_paragraph_format.py --wiki-dir docs/wiki

# 仅检查特定页面
python scripts/lint_paragraph_format.py --wiki-dir docs/wiki --pages page1.md page2.md

# 仅运行特定规则
python scripts/lint_paragraph_format.py --wiki-dir docs/wiki --rules quote,parallel

# 自动修复已知问题（引号内断行、过短短段落合并）
python scripts/lint_paragraph_format.py --wiki-dir docs/wiki --fix
```

## 输出格式

```
LNT1 报告：段落格式质量 — YYYY-MM-DD
────────────────────────────────────────
扫描页面: N
总段落数: N

违规统计:
  引号内断行: N
  平行结构可拆: N 段落
  过度分段: N 段落
  超长段落 (>800字): N

段落健康度:
  平均长度: NN 字
  <30 字段落占比: N%
  >800 字段落占比: N%

修正建议: [具体操作清单]
────────────────────────────────────────
```

## WU 说明

20 WU（全库扫描 5 WU + 规则分析 8 WU + 报告生成 3 WU + 自动修复 4 WU）。增量扫描 8 WU/轮。
