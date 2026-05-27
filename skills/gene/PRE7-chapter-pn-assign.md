---
id: PRE7-chapter-pn-assign
group: PRE
wu: 40
diff_limit: 每轮≤1章标注
sources: []
scope: general
applicable: true
origin: memex 通用 PN 段落编号标注规范；含图片块/代码块/对话块特殊处理；连续性验证；2026-05 实践
tags: [build, pn]
born: 2026-05-12
---

# PRE7 chapter-pn-assign — 章节页 PN 段落编号全量标注

**定义**：在完成 PRE6（断行修复）后，为 wiki 章节页的每个自然段分配 `[NNN-PPP]` 段落编号，同时处理图片、代码、表格、对话等特殊块的 PN 赋予规则，并验证编号连续性。

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


## 编号规则

```
普通文本段落：    段落首部前置 [NNN-PPP]（紧靠正文，无空格）
图片块：         ::: image pn=NNN-PPP（内嵌 pn 属性）
代码块/表格：    块末追加 <!-- pn=NNN-PPP -->（注释形式）
多行对话块：     合并为单 blockquote，整体分配一个 PN，PN 前置于 blockquote 首行
blockquote引用：::: 块内第一个 PN 即为该引用的 PN
```

## 赋号流程

```python
def assign_pn_to_chapter(content: str, chapter_num: int, start_pn: int = 1,
                         pn_format: str = "{chapter_num:03d}-{pn_counter:03d}") -> tuple[str, int]:
    """
    为章节内容分配 PN 编号
    返回 (标注后内容, 最后使用的 PPP 序号)
    chapter_num: 001-NNN（与章节 NNN 对应）
    start_pn: 起始段号（默认001）
    pn_format: PN 格式模板，支持 chapter_num/pn_counter/pn_prefix/ppp 变量
              默认 "{chapter_num:03d}-{pn_counter:03d}" → "001-001"
              lingao 用法 "{pn_prefix}-{ppp:03d}" → "P01-001"
    """
    lines = content.split('\n\n')
    result = []
    pn_counter = start_pn
    
    i = 0
    while i < len(lines):
        para = lines[i].strip()
        
        # 跳过：frontmatter、空段、纯标题行
        if not para or para.startswith('---') or re.match(r'^#{1,6} ', para):
            result.append(lines[i])
            i += 1
            continue
        
        # 图片块（转为 ::: image 语义块）
        if re.match(r'^!\[', para) or re.match(r'^::: image', para):
            pn_str = pn_format.format(chapter_num=chapter_num, pn_counter=pn_counter, pn_prefix=f"{chapter_num:03d}", ppp=pn_counter)
            if para.startswith(':::'):
                # 已有 image 块，添加 pn 属性
                result.append(f'::: image pn={pn_str}')
            else:
                # 原 markdown 图片语法，转换为 image 块
                caption = re.sub(r'!\[([^\]]*)\].*', r'\1', para)
                result.append(f'::: image pn={pn_str}\n{caption}\n:::')
            pn_counter += 1
            i += 1
            continue
        
        # 代码块（整块分配一个 PN）
        if para.startswith('```'):
            pn_str = pn_format.format(chapter_num=chapter_num, pn_counter=pn_counter, pn_prefix=f"{chapter_num:03d}", ppp=pn_counter)
            result.append(para + f'\n<!-- pn={pn_str} -->')
            pn_counter += 1
            i += 1
            continue
        
        # 多行对话块（合并后分配一个 PN）
        if is_dialog_block(para):
            dialog_content, consumed = merge_dialog_block(lines, i)
            pn_str = pn_format.format(chapter_num=chapter_num, pn_counter=pn_counter, pn_prefix=f"{chapter_num:03d}", ppp=pn_counter)
            result.append(f'[{pn_str}]\n> {dialog_content}')
            pn_counter += 1
            i += consumed
            continue
        
        # 普通文本段落：PN 前置，紧靠正文
        pn_str = pn_format.format(chapter_num=chapter_num, pn_counter=pn_counter, pn_prefix=f"{chapter_num:03d}", ppp=pn_counter)
        result.append(f'[{pn_str}]' + para)
        pn_counter += 1
        i += 1
    
    return '\n\n'.join(result), pn_counter - 1

def is_dialog_block(para: str) -> bool:
    """识别对话块（Q:/A: 或 Human:/Computer: 格式的连续行）"""
    lines = para.split('\n')
    # 通用前缀（英文）
    generic_prefixes = ['Q:', 'A:', 'Human:', 'Computer:', 'User:', 'System:']
    # CJK 前缀（按具体 wiki 按需扩展）
    cjk_prefixes = ['人：', '机：']
    dialog_prefixes = generic_prefixes + cjk_prefixes
    return sum(1 for line in lines if any(line.startswith(p) for p in dialog_prefixes)) >= 2
```

## 连续性验证

```python
def verify_pn_sequence(content: str, chapter_num: int) -> list:
    """检验 PN 序号连续无跳号"""
    # 匹配段落 PN 标签（段首方括号格式）
    pns = re.findall(rf'\[{chapter_num:03d}-(\d{{3}})\]', content)
    pns += re.findall(rf'pn={chapter_num:03d}-(\d{{3}})', content)
    
    nums = sorted(set(int(p) for p in pns))
    errors = []
    
    for i, n in enumerate(nums):
        if i > 0 and n != nums[i-1] + 1:
            errors.append(f'跳号：{nums[i-1]:03d} → {n:03d}（缺少 {nums[i-1]+1:03d}-{n-1:03d}）')
    
    return errors  # 空列表表示验证通过
```

## 特殊情况处理

### 脚注定义段落

章末 `<sup>N</sup>text` 形式的脚注定义段落**应正常赋 PN**，不得跳过。

- 学术 wiki（如 AIMA）的脚注包含实质性内容，读者有引用需求
- 跳过脚注赋号只适用于纯编辑注释型脚注；如需豁免，在 wiki 本地 LAW.md 中明确说明

> 与 `data-pn.md §2` 一致：脚注定义段落 → **是**，与正文段落相同处理。

```python
# 脚注转换（PDF 脚注符号 → HTML sup）
# 注意：此函数将引用符号（①②③…）转为 <sup>，与章末脚注定义段落无关
FOOTNOTE_PATTERN = re.compile(r'\\?\(\^\{([①②③④⑤])\}\\\)')
def convert_footnotes(content: str) -> str:
    return FOOTNOTE_PATTERN.sub(lambda m: f'<sup>{m.group(1)}</sup>', content)

# LaTeX 公式保护（公式内不分配 PN）
# 公式块以 $$ 开头/结尾，视为整体，与前文段落共享同一 PN
```

## 操作规范文档

详见 `ref/spec/data-pn.md`，含 PN 格式规范、哪些元素分配 PN、连续性检查方法。

## WU 说明

40 WU / 章（PRE6断行修复完成后：段落扫描赋号 20 WU + 特殊块处理 10 WU + 连续性验证 5 WU + wiki写入 5 WU）。各 wiki 章节数不同，总 WU 按实际章节数计算。