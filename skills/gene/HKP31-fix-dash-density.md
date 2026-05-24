---
id: HKP31-fix-dash-density
group: HKP
wu: 20
diff_limit: 每页≤30行变动
sources: [shiji-kb]
applicable: true
origin: 合并自 HKP31 + FIX6（2026-05）。HKP31 提供批量扫描，FIX6 提供语义精准替换，两者修复逻辑完全相同，统一维护。
scope: general
tags: [fix, format, content, edit]
born: 2026-05-12
---

# H31 fix-dash-density — 破折号滥用修复

**定义**：扫描 wiki 页面，找出 prose 层中违规使用 `——` 的段落，按语义判断替换为正确标点并在必要时拆分段落。**不删减任何内容。**

支持两种调用模式：
- **批量模式**（默认）：扫描全库，按密度排序，逐页处理
- **单页模式**：`HKP31 PAGE`，直接对指定页面执行

## 背景

Butler 在大量执行 enrich 时，产生典型链式文风：

```
某人——做了某事——导致了结果——体现了性格——与另一件事形成对照——说明了主题
```

这种"A——B——C——D"串联是最常见的 AI 生成腔，必须系统性清除。

## 违规 vs 合法

| 场景 | 处理 |
|------|------|
| 单段含 ≥2 个 `——` | **需修复**，替换为正确标点 |
| 单段含 1 个 `——` | **保留**，无需修改 |
| blockquote / 标题行内 | **绝对不处理** |
| 生卒年 `（1903—1957）` | 保留（单破折号 `—`，非双 `——`） |

**目标**：处理后任何段落中 `——` 数量 ≤ 1。链式多 `——` 清零，单 `——` 允许保留。

## 替换规则（语义优先）

**必须逐处语义判断，不可全局替换。**

| 违规用法 | 替换方式 | 示例 |
|---------|---------|------|
| 句子连接 `A——B` | 句号断开 | `A。B。` |
| 递进 `行为——结果` | 冒号或句号 | `行为：结果` / `行为。结果。` |
| 并列枚举 `A——B——C` | 逗号/顿号 | `A、B、C` |
| 转折 `前文——但是后文` | 转折连词 | `前文。但是后文。` |
| 补充插入 `主句——补充` | 逗号或括号 | `主句（补充）` |
| 括注定义 `"X"——即Y` | 即/逗号 | `"X"，即Y` |
| 引导举例 `门槛低——哲学家、科学家` | 逗号 | `门槛低，哲学家、科学家` |
| 书目副标题 `（1975）——奠基之作` | 括号 | `（1975）（奠基之作）` |
| 修辞性插入 `标题——副标题` | 冒号或括号 | `标题：副标题` / `标题（副标题）` |

## 段落拆分

以下任一条件成立，**必须拆分**（不能仅换标点了事）：

1. 单段含 ≥3 个 `——`
2. **段落超过 150 字**（无论破折号数量）

超过 150 字的段落通常已经堆叠了多个语义层次，即使破折号不多，也应按语义边界拆成多个短段。

**拆分原则**：
- 每段围绕一个核心意思
- 拆分边界选在语义完整的句子结尾（句号处）
- 零删减：所有原文信息完整保留，只重组
- 拆分后每段目标长度：50–120 字

**示例**：

原文（200 字，含 2 处破折号）：
```
A观点如此，B也支持——原因是C。这导致了D，并通过E影响了F——G则代表了反方立场，认为H。
```

拆分后：
```
A观点如此，B也支持，原因是C。这导致了D，并通过E影响了F。

G则代表了反方立场，认为H。
```

## 执行步骤

### 步骤一：扫描（批量模式）

```python
import re, pathlib

def scan_violations(pages_dir='docs/wiki/pages'):
    results = []
    for f in pathlib.Path(pages_dir).rglob('*.md'):
        text = f.read_text()
        violation_dashes = 0
        long_paras = 0
        for para in text.split('\n\n'):
            if para.startswith('>') or para.startswith('#'):
                continue
            para_dashes = len(re.findall('——', para))
            if para_dashes >= 2:
                violation_dashes += para_dashes
            if len(para) > 150:
                long_paras += 1
        if violation_dashes > 0 or long_paras >= 1:
            results.append((violation_dashes, long_paras, f.name))
    return sorted(results, reverse=True)

for dashes, longs, name in scan_violations():
    print(f'违规破折号:{dashes:3d}  长段:{longs}  {name}')
```

单页模式直接跳到步骤二。

### 步骤二：逐处语义判断

```bash
grep -n "——" "$(find docs/wiki/pages -name '<SLUG>.md' | head -1)" | grep -v "^[0-9]*:>"
```

对每处 `——` 阅读上下文，按上方替换规则选择正确标点。

### 步骤三：写入

```bash
python3 wiki/scripts/edit_page.py SLUG - --summary "fix: H31 修复破折号滥用" --author butler << 'EOF'
[修复后的完整内容]
EOF
```

### 步骤四：验证

```bash
# 检查是否还有段落含 ≥2 个破折号
python3 -c "
import re, sys, pathlib
path = next(pathlib.Path('docs/wiki/pages').rglob('<SLUG>.md'), None)
if not path:
    sys.exit(0)
text = path.read_text()
for i, para in enumerate(text.split('\n\n'), 1):
    if para.startswith('>') or para.startswith('#'):
        continue
    dashes = len(re.findall('——', para))
    if dashes >= 2:
        print(f'段落{i}: {dashes} 个破折号，需继续修改')
"
# 无输出 = 所有段落破折号 ≤ 1，验证通过
```

## 注意事项

- **blockquote 和标题绝对不改**：引文中的破折号是原文 surface form
- **内容一字不少**：修复是标点替换 + 分段，不得删减实质内容
- **每轮处理 1-3 页**：避免单轮修复过多，难以回滚
- **优先处理概念/主题页**：enrich 后这类页面密度最高
