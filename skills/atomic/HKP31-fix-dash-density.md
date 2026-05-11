---
id: HKP31-fix-dash-density
group: H
wu: 20
diff_limit: 每页≤30行变动
sources: [honglou, ai-history, shiji-kb]
applicable: true
origin: honglou 对话记录分析，2026-05（butler大量enrich后的破折号密集段落技术债）
---

# H31 fix-dash-density — 破折号密集段落修复

**定义**：扫描 wiki 页面，找出单段内连续使用大量 `——` 的"密集型"破折号段落，将其替换为合适标点并拆分为更短段落。**不删减任何内容。**

## 背景

Butler 在大量执行 enrich 时，会产生一种典型文风：用 `——` 作为万能连接词，形成超长链式结构：

```
某人——做了某事——导致了结果——体现了性格——与另一件事形成对照——说明了主题——在后文中……
```

这种文风在主题性概念页（社会习俗类、场景类）的"叙事功能"节中尤为集中，阅读体验极差。

## 密集型 vs 散布型

| 类型 | 定义 | 处理方式 |
|------|------|---------|
| **密集型** | 单段内 `——` 出现 ≥ 5 次 | 必须修复 |
| 散布型 | 单段内 `——` 出现 1-2 次 | 正常用法，不处理 |
| 引文中的 `——` | blockquote 或标题内 | **绝对不处理** |

## 触发条件

- butler 执行大量 enrich 操作后的定期质检
- 用户反映某页面文风僵硬、可读性差
- housekeeping-scan 发现某类页面（概念页/主题页）普遍存在此问题

## 执行步骤

### 步骤一：扫描定位

```python
import re, pathlib

def count_dash_density(text):
    """统计每段的破折号密度"""
    paragraphs = text.split('\n\n')
    results = []
    for i, para in enumerate(paragraphs):
        if para.startswith('>') or para.startswith('#'):
            continue  # 跳过 blockquote 和标题
        dashes = len(re.findall('——', para))
        if dashes >= 5:
            results.append((i, dashes, para[:80]))
    return results

for f in pathlib.Path('wiki/public/pages').glob('*.md'):
    text = f.read_text()
    hits = count_dash_density(text)
    if hits:
        print(f'{f.name}: {sum(h[1] for h in hits)} 处密集破折号')
```

### 步骤二：逐段修复

对每个密集型段落，按以下规则替换：

| 原始用法 | 替换方式 | 示例 |
|---------|---------|------|
| 递进关系 `A——B——C` | 改为句号分段 | `A。B。C。` |
| 引出结果 `行为——结果` | 改为冒号 | `行为：结果` |
| 并列枚举 `A——B——C（同级）` | 改为逗号或分号 | `A、B、C` |
| 转折 `前文——但是后文` | 改为"但是"/"然而" | `前文。但是后文` |
| 补充说明 `主句——补充` | 改为括号或另起一段 | `主句（补充）` |

### 步骤三：写入

```bash
python3 wiki/scripts/edit_page.py SLUG - --summary "fix: H31 修复密集破折号段落" --author butler << 'EOF'
[修复后的完整内容]
EOF
```

## 验证

```bash
# 修复后确认密集型破折号已消除
python3 -c "
import re
text = open('wiki/public/pages/SLUG.md').read()
paras = text.split('\n\n')
dense = [p[:50] for p in paras if not p.startswith('>') and len(re.findall('——', p)) >= 5]
print(f'密集型段落剩余: {len(dense)}')
"
```

## 注意事项

- **不处理 blockquote 和标题**：引文中的破折号是原文 surface form，绝对不改
- **内容一字不少**：修复是标点替换 + 分段，不得删减任何实质内容
- **每次处理 1-3 页**：避免单轮修复过多，难以回滚
- **优先处理概念/主题页**：人物页的破折号密度通常较低，概念页更常见

## 后置检查

- 修复后段落字数总量与修复前相同（允许因新增标点微增）
- 无 blockquote 内容被修改（`git diff` 中无 `> ` 行的改动）
