---
id: CHK1-person-page-checklist
group: CHK
wu: 20
diff_limit: 15行
sources: [shiji-kb]
scope: general
applicable: true
tags: [detect, audit, quality, gate]
born: 2026-05-11---

# CHK1 person-page-checklist — 人物页完成后质量核查

**定义**：人物页面升级为 standard 后，以此checklist逐项核查格式和内容质量，发现问题立即修复。

**调用时机**：每次人物页面升级至 standard 后，由主流程以 Agent 方式启动。

## 前置条件

- 目标页面已存在且 quality=standard

## 检查项（按优先级排序）

### C1 生平年表格式

**检查**：年表必须是3列 `| 年份 | 事件 | PN |`，每行末列为 PN 引用或 `—`。

```bash
# 检测2列年表（缺PN列）
grep -A2 "## 生平年表" "$(find docs/wiki/pages -name '<页面名>.md' | head -1)" | grep "^| " | head -3
```

**判定**：若表头含 `| 年份 | 事件 |`（只有2列）→ 违规，需修复。

**修复**：在表头和分隔行补第三列，每行事件单元格后加对应PN引用或 `—`。

---

### C2 人物关系格式

**检查**：人物关系节必须用bullet格式，每个分类下 `- [[人名]]（英文名）：描述（PN）`，**禁止**行内逗号分隔格式。

```bash
grep -A30 "## 人物关系" "$(find docs/wiki/pages -name '<页面名>.md' | head -1)" | grep "^\*\*"
```

**判定**：若某 `**分类**` 行后没有紧跟 `- [[` 格式 → 违规。

**修复**：将行内列表改为bullet列表，每人独占一行，加 `[[wikilink]]`。

---

### C3 prose实体wikilink

**检查**：传记段、生平年表事件格、核心贡献、学术思想、历史影响等prose段落中出现的实体，必须用 `[[实体名]]` 链接。

**判定**：在非blockquote行（不以 `>` 开头）中，若人名无 `[[]]` 包裹 → 违规。

**常见遗漏**：导师、合作者、学生、同代人在首次出现时未链接。

**修复**：用 Python 的 `re.sub(r'(?<!\[)实体(?!\])', '[[实体]]', line)` 对prose行批量替换，再通过 `edit_page.py --allow-citation-edit` 写入。

---

### C4 frontmatter完整性

**检查**：必须包含以下字段：`id, type, label, aliases, description, era, field, affiliation, nationality, born, quality`。

```bash
python3 -c "
import yaml, pathlib
fm = pathlib.Path('"$(find docs/wiki/pages -name '<页面名>.md' | head -1)"').read_text()
raw = fm.split('---')[1]
d = yaml.safe_load(raw)
required = ['id','type','label','aliases','description','era','field','affiliation','nationality','born','quality']
missing = [k for k in required if k not in d]
print('缺字段:', missing or '无')
print('quality:', d.get('quality'))
"
```

**判定**：quality 不为 standard，或有缺失字段 → 违规。

---

### C5 叙事核心

**检查**：传记段（`## 人名` 下的第一段prose）是否有清晰的叙事核心定语或句子。

**判定**：第一段少于30字，或仅有生卒年+职衔无叙事角度 → 建议加强（不强制）。

---

### C5b 学术思想与观点质量

**这是人物页最核心的节，权重最高。**

**检查**：`## 学术思想与观点` 节须满足以下全部标准：

1. **节名**：必须是 `## 学术思想与观点`，不得仅用 `## 学术思想`
2. **子节结构**：必须用 `### 一、二、三、` 编号，禁止仅用 `**粗体**` 替代子节标题
3. **子节数量**：≥ 4 节（不足说明挖掘不够）
4. **每节字数**：每个子节 ≥ 80字，整节总字数 ≥ 800字
5. **PN引用**：每个子节至少1个 `（NNN-PPP）` 引用
6. **跨人物链接**：子节正文中出现的相关人物必须用 `[[wikilink]]` 链接
7. **内容深度**：每节须有分析层面（来源、意义、争议、影响），不是事件陈列

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


```bash
# 检测节名和子节数量
grep "^## 学术思想" "$(find docs/wiki/pages -name '<页面名>.md' | head -1)"
grep "^### " "$(find docs/wiki/pages -name '<页面名>.md' | head -1)" | wc -l
# 检测整节字数（近似）
awk '/^## 学术思想/,/^## [^学]/' "$(find docs/wiki/pages -name '<页面名>.md' | head -1)" | wc -c

# 检测各子节是否含prose层PN（关键：非blockquote、非表格行中需有引用）
python3 -c "
import re, pathlib
txt = pathlib.Path('"$(find docs/wiki/pages -name '<页面名>.md' | head -1)"').read_text()
# 截取学术思想节
m = re.search(r'^## 学术思想.*?(?=^## )', txt, re.M|re.S)
if not m: print('节不存在'); exit()
section = m.group()
subsections = re.split(r'^### ', section, flags=re.M)[1:]
pn_pat = re.compile(r'（[0-9]{3}-[0-9]{3}）')
for sub in subsections:
    title = sub.split('\n')[0].strip()
    prose_lines = [l for l in sub.split('\n') if l and not l.startswith('>') and not l.startswith('|')]
    has_pn = any(pn_pat.search(l) for l in prose_lines)
    print(f'  {title}: {\"✓\" if has_pn else \"✗ 无prose层PN\"}')
"
```

**参照标准**：司马贺、麦卡锡、图灵、香农、维纳、所罗门诺夫的学术思想节均达到此质量。

**判定**：子节 < 4、总字数 < 800、有子节无PN引用（含prose层无PN）、仅用**粗体**而非### → 违规，须重写或补标。

---

### C6 标准节结构

**检查**：standard级人物页必须有以下各节：
- `## 生平年表`
- `## 核心贡献`
- `## 学术思想与观点`（注意：含"与观点"）
- `## 人物关系`
- `## 历史影响`
- `## 原文引用`

```bash
grep "^## " "$(find docs/wiki/pages -name '<页面名>.md' | head -1)"
```

**判定**：缺任意节 → 违规（须补齐）。

---

### C7 SCN5完成情况

**检查**：`docs/build-log/<页面名>.md` 是否存在，且记录了SCN5结果（命中数、未收录理由）。

```bash
ls docs/build-log/<页面名>.md 2>/dev/null && echo 存在 || echo 缺失
```

**判定**：build-log不存在，或存在但无SCN5记录 → 违规。

---

### C8 blockquote PN标注

**检查**：每条blockquote末尾必须有 `（NNN-PPP）` 格式的PN编号。

```bash
grep "^>" "$(find docs/wiki/pages -name '<页面名>.md' | head -1)" | grep -v '（[0-9][0-9][0-9]-[0-9][0-9][0-9]）' | head -5
```

**判定**：有blockquote行无PN → 违规。

---

### C9 prose层破折号

**检查**：prose段落（非blockquote行）中禁止使用破折号（——）作为句子连接词、解释引导或插入语。

```bash
grep "——" "$(find docs/wiki/pages -name '<页面名>.md' | head -1)" | grep -v "^>"
# 应返回空；blockquote中的——（原文引用）允许保留
```

**判定**：有非blockquote行含——（生卒年括号内除外）→ 违规，调用 FIX6-fix-emdash 修复。

**例外**：传记段生卒年括号内（`1903—1957`）的单破折号不属于违规。

---

### C10 PN引用格式

**检查**：所有PN引用必须用全角圆括号`（NNN-PPP）`独立包裹，多个PN连写不加分隔符。

四种违规格式：
1. 年表单元格内裸PN（无括号）：`| 005-004 |`
2. 多裸PN顿号合并在表格单元格内（双重违规）：`| 005-004、005-007 |`
3. 顿号合并（有括号）：`（005-004、005-007）`
4. 逗号合并（有括号）：`（005-004，005-007）`

```bash
# 检测裸PN（单个，年表/著作表内）
grep -n "| [0-9][0-9][0-9]-[0-9][0-9][0-9] |" "$(find docs/wiki/pages -name '<页面名>.md' | head -1)"

# 检测多裸PN顿号/逗号合并（无括号，在表格单元格内）
grep -n "| [0-9][0-9][0-9]-[0-9][0-9][0-9][、，]" "$(find docs/wiki/pages -name '<页面名>.md' | head -1)"

# 检测顿号/逗号合并（有括号）
grep -n "（[0-9][0-9][0-9]-[0-9][0-9][0-9][、，]" "$(find docs/wiki/pages -name '<页面名>.md' | head -1)"
```

**判定**：有任意违规格式 → 违规，用Python正则机械替换，通过 `edit_page.py --allow-citation-edit` 写入。

---

### C11 段落长度

**检查**：prose段落不超过250字（硬限）。

```bash
python3 -c "
content = open('"$(find docs/wiki/pages -name '<页面名>.md' | head -1)"').read()
paras = [p.strip() for p in content.split('\n\n')
         if p.strip() and not p.strip()[0] in '#|>-*']
long = [(len(p), p[:40]) for p in paras if len(p) > 250]
for n, s in long: print(f'{n}字: {repr(s)}')
"
```

**判定**：有段落 > 250字（长对话引文、韵文除外）→ 违规，按语义边界拆分（见 FIX6-fix-emdash.md 策略二）。

---

### C12 核心著作表格

**检查**：书中正文或参考文献列表以书名/论文名形式明确引用该人物著作/论文时，必须有 `## 核心著作` 节，格式为5列表格，每行必须有 PN 出处。

```bash
# 检测是否有核心著作节
grep "^## 核心著作" "$(find docs/wiki/pages -name '<页面名>.md' | head -1)"
# 检测5列格式（必须含出处列）
grep "^| 年份 | 著作 | 原题 | 核心贡献 | 出处 |" "$(find docs/wiki/pages -name '<页面名>.md' | head -1)"
# 检测是否有行缺少PN
awk '/^## 核心著作/,/^## [^核]/' "$(find docs/wiki/pages -name '<页面名>.md' | head -1)" | grep "^|" | grep -v "年份\|---" | grep -v "（[0-9]"
```

**标准格式**：
```markdown
| 年份 | 著作 | 原题 | 核心贡献 | 出处 |
|------|------|------|---------|------|
| 1943 | 《著作中文名》 | *English Title* | 一句话说明核心贡献 | （NNN-PPP） |
```

**判定**：书中明确提到书名/论文名，但词条无此节 → 违规；该节存在但缺 `出处` 列或有行无PN → 格式违规。

**建页阶段快速检测**（agent 建页完成后必须运行）：
```bash
# 检测 sentence_index 中该人物的书名/论文名引用（含《》或 *Title*）
python3 -c "
import pathlib, json
name = '<页面名>'
idx = pathlib.Path('wiki/data/sentence_index')
hits = []
for jf in sorted(idx.glob('*.jsonl')):
    for line in jf.read_text().splitlines():
        if not line.strip(): continue
        try:
            obj = json.loads(line)
            txt = obj.get('text','')
            if name in txt and ('《' in txt or '》' in txt):
                hits.append(f\"{obj.get('pn','')}: {txt[:80]}\")
        except: pass
print(f'含书名引用: {len(hits)}')
for h in hits: print(' ', h)
"
```
若有命中，则必须添加 `## 核心著作` 节。

**规则**：
- 著作和论文均须收录（不限于书，论文同等重要）
- 仅收录书中正文或参考文献列表中明确以书名/论文名引用的条目
- 书中未引用书名/论文名的人物不加此节（如塞弗里奇、魏森鲍姆）
- 著作中文名用书名号《》，英文原题用斜体 `*...*`；论文可加 `（论文）` 后缀
- PN 来源：在书中明确引用该著作/论文名称的段落
- 插入位置：`## 学术思想与观点` 之后、`## 人物关系` 之前

---

## 执行顺序

1. C4 frontmatter完整性（最快，先排查低级错误）
2. C1 生平年表格式
3. C2 人物关系格式
4. C3 prose实体wikilink（最耗时）
5. C6 标准节结构
6. C7 SCN5完成情况
7. C8 blockquote PN标注
8. C9 prose层破折号（快速扫描）
9. C10 PN引用格式（快速扫描）
10. C11 段落长度（快速扫描）
11. C12 核心著作表格（快速扫描）
12. C5 叙事核心（主观，最后评估）

## 输出格式

```
CHK1 核查报告：<页面名>
─────────────────────────────
C1 生平年表格式：✓ / ✗（问题描述）
C2 人物关系格式：✓ / ✗
C3 prose wikilink：✓ / ✗（遗漏实体列表）
C4 frontmatter完整：✓ / ✗（缺字段列表）
C5 叙事核心：✓ / 建议加强
C6 标准节结构：✓ / ✗（缺节列表）
C7 SCN5记录：✓ / ✗
C8 blockquote PN：✓ / ✗（条数）
C9 prose破折号：✓ / ✗（行数）
C10 PN引用格式：✓ / ✗（违规数）
C11 段落长度：✓ / ✗（超限段数）
C12 核心著作表格：✓ / ✗（缺节或格式违规）/ 不适用（书中无引用）
─────────────────────────────
总结：X项违规，建议立即修复 / 全部通过
```

## 修复原则

- C1、C2、C3、C6、C8、C9、C10、C11：必须修复后才算完成
- C4：缺字段须补全，quality=stub不可接受
- C7：build-log必须存在（可事后补写）
- C12：书中有引用书名/论文名时必须有此节；书中无引用则标"不适用"
- C5：主观项，仅建议

## 注意

所有写入必须通过 `edit_page.py --allow-citation-edit`，**禁止直接 Edit/Write**。