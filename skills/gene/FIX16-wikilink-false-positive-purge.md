---
id: FIX16-wikilink-false-positive-purge
group: FIX
wu: 30
diff_limit: 每轮≤3000处清除
sources: [shiji-kb]
scope: general
applicable: true
origin: ai-history wiki bulk_wikilink.py产生2100+处误链（常见词/字母碎片/子串误配），批量清除+脚本黑名单修复；2026-05 实践
tags: [fix, wikilink, batch, edit]
born: 2026-05-12
---

# FIX16 wikilink-false-positive-purge — 自动链接化误链批量清除

**定义**：识别并批量清除自动链接化工具（`bulk_wikilink.py`/`BLK4`）产生的误链，同时修复链接化脚本本身（添加黑名单和边界检测）以防止误链复发。

## 常见误链类型

```python
# 已记录的误链模式（ai-history实践）
FALSE_POSITIVE_PATTERNS = {
    # 类型1：中文常见词被链接到专有名词页面
    'common_words': ['框架', '复杂', '随机', '原理', '包含', '方法',
                     '系统', '模型', '算法', '网络', '问题', '过程'],
    
    # 类型2：字母碎片被链接到缩写页面
    'letter_fragments': ['Go', 'IC', 'TI', 'AM', 'AT', 'AN', 'IS'],
    
    # 类型3：子串误配（Intel 在 "Intelligence" 中的子串）
    'substring_match': {'Intel': 'Intelligence', 'AI': 'fail', 'ML': 'XML'},
    
    # 类型4：标点附近的错误边界
    'boundary_error': [],  # 运行时检测
}

def is_false_positive(wikilink: str, context: str, pages_json: dict) -> bool:
    """判断一个 wikilink 是否为误链"""
    target = wikilink.strip('[[]]')
    
    # 检查1：目标页面的 label 是否比目标字符串长（说明是子串误匹配）
    if target in pages_json:
        page_label = pages_json[target].get('label', target)
        if len(page_label) > len(target) + 2:
            return True  # 用缩写链接到全称页面
    
    # 检查2：常见词黑名单
    if target in FALSE_POSITIVE_PATTERNS['common_words']:
        return True
    
    # 检查3：字母碎片（≤2字符的英文链接）
    if re.match(r'^[A-Z]{1,2}$', target):
        return True
    
    return False
```

## 批量清除执行

```python
def purge_false_positives(pages_dir: str, pages_json: dict,
                           pattern_list: list, dry_run: bool = True) -> dict:
    """
    批量清除误链
    pattern_list: 要清除的 wikilink 目标列表
    """
    report = {'files_processed': 0, 'links_removed': 0}
    
    for pattern in pattern_list:
        # 构建精确匹配模式（不使用子串匹配）
        EXACT_LINK = re.compile(
            r'\[\[' + re.escape(pattern) + r'(?:\|[^\]]*)?\]\]'
        )
        
        for page_file in pathlib.Path(pages_dir).rglob('*.md'):
            content = page_file.read_text()
            
            new_content, count = EXACT_LINK.subn(
                lambda m: m.group(0).split('|')[-1].rstrip(']]') 
                          if '|' in m.group(0) else pattern,
                content
            )
            
            if count > 0 and not dry_run:
                save_via_edit_page(page_file.stem, new_content)
                report['links_removed'] += count
    
    return report
```

## 脚本防复发修复

```python
# 修复 bulk_wikilink.py：添加三道防线

# 防线1：中文常见词黑名单（47个词）
CHINESE_BLACKLIST = {
    '框架', '复杂', '随机', '原理', '包含', '方法', '系统', '模型',
    '算法', '网络', '问题', '过程', '结果', '数据', '信息', '功能',
    # ... 共47个
}

# 防线2：CJK 人名边界检测（姓名两侧不能是同类汉字）
def is_valid_chinese_entity_boundary(text: str, start: int, end: int) -> bool:
    before = text[start-1] if start > 0 else ' '
    after = text[end] if end < len(text) else ' '
    return not (is_chinese(before) and is_chinese(after))

# 防线3：英文单词边界检测（防止 intel 匹配 Intelligence）
def is_valid_english_boundary(text: str, start: int, end: int) -> bool:
    before = text[start-1] if start > 0 else ' '
    after = text[end] if end < len(text) else ' '
    return not before.isalpha() and not after.isalpha()
```

## WU 说明

30 WU（误链模式识别 10 WU + 批量清除执行 10 WU + 脚本防复发修复 10 WU）。
