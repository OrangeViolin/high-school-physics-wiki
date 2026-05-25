---
name: PRE9-M
group: PRE
description: 多文件格式一致性扫描——检查多文件语料集合中各文件的命名、层级、编码、分段、双语对齐一致性
wu: 40
scope: corpus
applicable: true
sources: []
tags: [multi-file, corpus-qa]
born: 2026-05-25
---

# PRE9-M: 多文件格式一致性扫描

多文件场景（3-0/B 类）的语料由多个独立 MD 文件组成，无法用 PRE9（单个文件的 OCR QA）覆盖。
PRE9-M 扫描的是 **文件间** 的一致性——而非单个文件内部的质量。

## 适用条件

- **语料来源类型 = B（多文件）或 C（混合中的多文件部分）**
- 在 3-C 文本质检阶段执行，**替代** PRE9/PRE6

## 扫描项

| # | 检查项 | 检测方式 | 修复指引 |
|---|--------|---------|---------|
| 1 | **文件命名一致性** | 各卷文件名可提取年份/序号，无异常命名 | 统一命名约定的文件重命名 |
| 2 | **标题层级一致性** | 各文件内 `#`/`##`/`###` 使用层级一致 | 按最低层级统一调整 |
| 3 | **段落分隔符统一性** | 空行分段，无异常连续换行（> 3 空行） | 压缩多余空行 |
| 4 | **编码一致性** | 统一 UTF-8，无 BOM | `dos2unix` / `iconv` 转换 |
| 5 | **双语段对齐抽检** | 按卷随机抽 3–5 个文件，英中段交替出现 | 补漏译段/标记空段 |

## 执行步骤

### 1. 文件命名检查

```bash
python3 -c "
import re, pathlib
corpus_dir = pathlib.Path('corpus/raw/{{PROJECT}}')
issues = []
for f in sorted(corpus_dir.rglob('*.md')):
    stem = f.stem
    # 检查是否包含异常字符
    if not re.match(r'^[A-Za-z0-9_-]+$', stem):
        issues.append(f'{f}: 文件名含异常字符')
    # 检查是否有连续特殊符号
    if re.search(r'[_\-]{2,}', stem):
        issues.append(f'{f}: 连续分隔符')
if issues:
    for i in issues:
        print(i)
else:
    print('✅ 文件命名一致')
"
```

### 2. 标题层级检查

```bash
python3 -c "
import pathlib
issues = []
for f in sorted(pathlib.Path('corpus/raw/{{PROJECT}}').rglob('*.md')):
    text = f.read_text()
    heading_levels = [len(line) - len(line.lstrip('#')) for line in text.splitlines() if line.startswith('#') and not line.startswith('## ')]
    if not heading_levels:
        continue
    max_level = max(heading_levels)
    min_level = min(heading_levels)
    if max_level - min_level > 2:
        issues.append(f'{f}: 标题层级跨度 {min_level}-{max_level}')
if issues:
    for i in issues:
        print(i)
else:
    print('✅ 标题层级一致')
"
```

### 3. 段落分隔符检查

```bash
python3 -c "
import pathlib
issues = []
for f in sorted(pathlib.Path('corpus/raw/{{PROJECT}}').rglob('*.md')):
    text = f.read_text()
    if '\n\n\n\n' in text:
        issues.append(f'{f}: 含连续 4+ 空行')
if issues:
    for i in issues:
        print(i)
else:
    print('✅ 段落分隔符统一')
"
```

### 4. 编码检查

```bash
python3 -c "
import pathlib
issues = []
for f in sorted(pathlib.Path('corpus/raw/{{PROJECT}}').rglob('*.md')):
    raw = f.read_bytes()
    if raw[:3] == b'\xef\xbb\xbf':
        issues.append(f'{f}: 含 BOM')
    try:
        raw.decode('utf-8')
    except UnicodeDecodeError:
        issues.append(f'{f}: 非 UTF-8 编码')
if issues:
    for i in issues:
        print(i)
else:
    print('✅ 编码一致（UTF-8, no BOM）')
"
```

### 5. 双语段对齐抽检

```bash
python3 -c "
import pathlib, random
corpus_dir = pathlib.Path('corpus/raw/{{PROJECT}}')
files = sorted(corpus_dir.rglob('*.md'))
if not files:
    print('⚠️ 无文件可抽检')
else:
    sample = random.sample(files, min(5, len(files)))
    for f in sample:
        text = f.read_text()
        en_lines = sum(1 for l in text.splitlines() if l.strip() and l.strip()[0].isascii() and not l.startswith('#'))
        cn_lines = sum(1 for l in text.splitlines() if l.strip() and not l.strip()[0].isascii() and not l.startswith('#'))
        ratio = en_lines / max(cn_lines, 1)
        status = '✅' if 0.5 < ratio < 2.0 else '⚠️'
        print(f'{status} {f.name}: EN={en_lines}  CN={cn_lines}  ratio={ratio:.2f}')
"
```

## 完成标准

- [ ] 文件命名检查通过（无异常命名）
- [ ] 标题层级一致（跨度 ≤ 2 级）
- [ ] 段落分隔符统一（无连续 4+ 空行）
- [ ] UTF-8 编码，无 BOM
- [ ] 双语段比例正常（0.5 < EN/CN < 2.0）
- [ ] 检查结果已写入 3-C 文本质检日志
