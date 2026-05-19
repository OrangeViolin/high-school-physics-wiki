---
id: LNT2-punctuation-format-lint
group: LNT
wu: 15
diff_limit: 每轮一个 wiki 全部页面
sources: [shiji-kb]
scope: cjk-only
applicable: true
origin: shiji-kb SKILL_01f/SKILL_01h 标点校勘实践——lint_halfwidth_punct.py（译文半角→全角替换）、fix_halfwidth_quotes.py（引号智能替换）；2026-05 移植；2026-05 明确 scope 仅限 CJK 文档（英文 wiki 不执行）
tags: [detect, lint, format]
born: 2026-05-14
---

# LNT2 punctuation-format-lint — 标点格式质量检查

**定义**：检查 wiki 页面中标点符号的一致性和合法性——全角/半角混用、引号配对、标点上下文合法性。适用于任何含中日韩（CJK）文本的 wiki。

## 检查维度

```python
LINT_DIMENSIONS = {
    'halfwidth_punct': '半角标点——CJK 文本上下文中的半角 ,.;:!? 应替换为全角',
    'quote_integrity': '引号格式——半角 " 应为全角 ""，单引号同理',
    'quote_pairing':   '引号配对——左引号和右引号数量一致',
    'space_around_punct': '标点间距——全角标点两侧不应有空格',
}
```

## 检测规则

### 规则 1：CJK 上下文中的半角标点

**原则**：CJK 文本中出现半角 `,` `.` `;` `:` `!` `?` 一般应使用全角 `，` `。` `；` `：` `！` `？`。

**例外**（允许半角）：
- 与数字相邻（如 `1.0`、`3:14`）
- 英文缩写内部
- URL / 代码 / 内联数学公式

```python
def detect_halfwidth_in_cjk(text: str) -> list[dict]:
    """检测 CJK 字符上下文中的半角标点"""
    issues = []
    for i, ch in enumerate(text):
        if ch in ',.;:!?':
            # 检查前后字符是否为 CJK
            prev_ch = text[i-1] if i > 0 else ''
            next_ch = text[i+1] if i < len(text)-1 else ''
            prev_is_cjk = is_cjk(prev_ch)
            next_is_cjk = is_cjk(next_ch)
            if prev_is_cjk or next_is_cjk:
                # 排除数字上下文
                if not (prev_ch.isdigit() or next_ch.isdigit()):
                    issues.append({
                        'position': i,
                        'char': ch,
                        'context': text[max(0,i-10):i+10],
                        'suggestion': f'替换为全角 {HALF_TO_FULL[ch]}',
                    })
    return issues
```

### 规则 2：半角引号替换

**原则**：CJK 文本中的半角 `"..."` `'...'` 应替换为全角 `"..."` `'...'`。

```python
QUOTE_MAP = {
    '"': ('"', '"'),   # 半角双引号 → 全角左右
    "'": ("'", "'"),   # 半角单引号 → 全角左右
}

def fix_quotes_in_text(text: str) -> tuple[str, int]:
    """
    智能替换半角引号为全角引号。
    判断左右：与前后字符的语境决定是左引号还是右引号。
    返回 (fixed_text, changes_count)。
    """
    RIGHT_FOLLOWERS = set('，。！？、；」』】)）\n：')
    LEFT_PRECEEDERS = set(' \t：，。！？、；「『【(（\n')
    
    result = []
    double_open = False
    single_open = False
    changes = 0
    
    for i, ch in enumerate(text):
        if ch == '"':
            next_ch = text[i+1] if i < len(text)-1 else ''
            if next_ch in RIGHT_FOLLOWERS:
                result.append('"')
                double_open = False
            elif not double_open:
                result.append('"')
                double_open = True
            else:
                result.append('"')
                double_open = False
            changes += 1
        elif ch == "'":
            # 类似逻辑处理单引号
            ...
        else:
            result.append(ch)
    
    return ''.join(result), changes
```

### 规则 3：引号配对

```python
def check_quote_pairing(text: str) -> list[dict]:
    """检查各种引号是否成对出现"""
    PAIRS = {
        '"': '"',   # 全角双引号
        "'": "'",   # 全角单引号
        '「': '」', '『': '』', '【': '】',
    }
    issues = []
    for left, right in PAIRS.items():
        left_count = text.count(left)
        right_count = text.count(right)
        if left_count != right_count:
            issues.append({
                'type': 'unpaired_quotes',
                'pair': f'{left} / {right}',
                'left_count': left_count,
                'right_count': right_count,
                'suggestion': f'左右引号数量不一致（{left_count} vs {right_count}）',
            })
    return issues
```

### 规则 4：全角标点间距

**原则**：全角标点前后不应有空格。

```python
def check_space_around_fullwidth_punct(text: str) -> list[dict]:
    """检测全角标点前后的多余空格"""
    FULLWIDTH_PUNCT = set('，。！？；：、）】」』】')
    issues = []
    for i, ch in enumerate(text):
        if ch in FULLWIDTH_PUNCT:
            if i > 0 and text[i-1] == ' ':
                issues.append({'position': i-1, 'type': 'space_before', 'char': ch})
            if i < len(text)-1 and text[i+1] == ' ':
                issues.append({'position': i+1, 'type': 'space_after', 'char': ch})
    return issues
```

## 脚本

```bash
# 全库标点格式检查
python wiki/scripts/lint_punctuation.py

# 仅检查特定页面
python wiki/scripts/lint_punctuation.py --pages 概念 人物

# 仅运行特定规则
python wiki/scripts/lint_punctuation.py --rules halfwidth,quotes

# 自动修复（半角→全角替换、引号智能化）
python wiki/scripts/lint_punctuation.py --fix

# JSON 输出
python wiki/scripts/lint_punctuation.py --format json
```

## 输出格式

```
LNT2 报告：标点格式质量 — YYYY-MM-DD
────────────────────────────────────────
扫描页面: N

违规统计:
  半角标点在CJK上下文: N 处
  引号配对异常: N 处
  标点间距异常: N 处

自动修复:
  半角→全角标点: N 处
  引号智能化: N 处

修正建议: [具体操作清单]
────────────────────────────────────────
```

## WU 说明

15 WU（全库扫描 4 WU + 规则分析 5 WU + 报告生成 2 WU + 自动修复 4 WU）。增量扫描 5 WU/轮。
