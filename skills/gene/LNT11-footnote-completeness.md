---
id: LNT11-footnote-completeness
group: LNT
wu: 10
diff_limit: 按实际缺失脚注数量
sources: []
scope: general
applicable: true
origin: ai-history PN分配前预处理工作记录第四轮；2026-05 实践（ppx工具全量丢失41个脚注）
tags: [detect, citation]
born: 2026-05-17
---

# LNT11 footnote-completeness — 脚注完整性验证

**定义**：对比原始 PDF/TXT 中的脚注标记总数与 Markdown 文件中的脚注定义数量，发现 PDF 转换工具丢失脚注的情况，并从 TXT 路径恢复。

> **与 LNT10 的区别**：LNT10 检查脚注的**位置**是否正确（脚注定义是否在章节末尾）；LNT11 检查脚注是否**完整存在**（有无被转换工具整体丢弃）。两者互补，均在 PN 前执行。

> 适用范围：有脚注的书籍。无脚注书籍（如古典文献、纯数据性书籍）跳过此步骤。

## 问题背景

某些 PDF → Markdown 转换工具（如 ppx）在结构化提取时会丢弃脚注区块。丢失的脚注不会在 MD 文件中留下任何痕迹，位置检查（LNT10）无法发现。

典型症状：
- MD 文件正文中有上标引用标记（如 `①`、`[1]`、`<sup>1</sup>`）
- 但文件末尾没有对应的脚注定义
- TXT 路径（pdf2txt）中完整保留了脚注内容

## 执行步骤

### 步骤一：确认书中是否有脚注

```bash
# 检查 MD 文件中的脚注引用标记
find docs/wiki/pages -name '*.md' | xargs grep -c '<sup>' | grep -v ':0'
find docs/wiki/pages -name '*.md' | xargs grep -c '①\|②\|③' | grep -v ':0'
# Markdown 标准脚注
find docs/wiki/pages -name '*.md' | xargs grep -c '\[\^' | grep -v ':0'
```

若无任何引用标记，书中无脚注，跳过本步骤。

### 步骤二：统计 MD 脚注定义数量

```python
import re
from pathlib import Path

def count_footnote_defs(pages_dir: str) -> dict:
    """统计每个章节页的脚注定义数量"""
    results = {}
    # 匹配常见脚注定义格式
    patterns = [
        r'^\[\^(\d+)\]:',          # Markdown 标准脚注
        r'^> [①②③④⑤⑥⑦⑧⑨⑩]',  # blockquote 格式脚注（来自 TXT 恢复）
        r'^<sup>\d+</sup>',         # 行首 sup 标记的脚注定义
        r'^——+$',                    # 分隔线（脚注区开始标志）
    ]
    combined = '|'.join(f'({p})' for p in patterns)
    for md_file in Path(pages_dir).rglob('*.md'):
        text = md_file.read_text()
        defs = len(re.findall(combined, text, re.MULTILINE))
        refs = len(re.findall(r'<sup>\d+</sup>|①|②|③|\[\^\d+\]', text))
        results[md_file.name] = {'defs': defs, 'refs': refs}
    return results
```

### 步骤三：从 TXT 路径统计原始脚注数量

```bash
# TXT 版通常用连续短横线分隔脚注区
grep -c '——' corpus/raw/*.txt

# 或用脚注编号计数（数字+句点格式）
grep -cP '^\s*\d+\.' corpus/raw/*.txt
```

### 步骤四：对比差异，定位缺失章节

```python
def find_missing_footnotes(md_counts: dict, txt_counts: dict) -> list:
    """找出脚注数量不符的章节"""
    missing = []
    for chapter, md in md_counts.items():
        txt_count = txt_counts.get(chapter, {}).get('count', 0)
        if md['defs'] < txt_count:
            missing.append({
                'chapter': chapter,
                'md_defs': md['defs'],
                'txt_count': txt_count,
                'gap': txt_count - md['defs']
            })
    return missing
```

### 步骤五：从 TXT 恢复缺失脚注

恢复格式（blockquote，插入章节末尾）：

```markdown
<!-- footnotes -->
> ① 脚注内容第一条。
>
> ② 脚注内容第二条，作者姓名，《书名》，出版年，页码。
```

恢复规则：
- 用 `——————————`（6条或以上短横线）作为 TXT 中的脚注分隔线提取每条脚注
- 保留脚注编号（原书编号格式不变）
- 使用 `> ` blockquote 格式，每条之间空一行
- 插入位置：章节 MD 文件末尾（已有内容之后）

### 步骤六：验证修复

```bash
# 再次统计，确认脚注引用数与定义数一致
python3 -c "
import re; from pathlib import Path
for f in Path('docs/wiki/pages').rglob('*.md'):
    t = f.read_text()
    refs = len(re.findall(r'<sup>\d+</sup>|①|②|③', t))
    defs = t.count('> ①') + t.count('> ②') + t.count('[^')
    if refs > 0 or defs > 0:
        status = '✓' if refs == defs else f'✗ ({refs} refs / {defs} defs)'
        print(f'{f.name}: {status}')
"
```

## WU 说明

10 WU（统计扫描 3 WU + TXT 对照 3 WU + 恢复写入 3 WU + 验证 1 WU）。缺失脚注数量大时按每条脚注增加 0.5 WU。
