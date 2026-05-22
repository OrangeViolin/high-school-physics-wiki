---
id: IMG6-extract-corpus-portrait
group: IMG
wu: 20
diff_limit: 每轮≤10张图片
sources: [shiji-kb]
scope: general
applicable: true
origin: ai-history wiki 从corpus/人工智能简史3版定.md提取内嵌人物肖像（OCR后图片路径），注入对应person词条frontmatter；2026-05 实践
tags: []
born: 2026-05-12
---

# IMG6 extract-corpus-portrait — 从书稿提取人物肖像注入

**定义**：扫描 `$CORPUS_FILE`（`local/config.md` 中 `CORPUS_PATH` 字段）中的图片标记，识别人物肖像图片，将图片路径/URL 注入对应 `type=person` 词条的 `image` 字段。

## 书稿图片标记格式

```markdown
<!-- 已知格式1：markdown 图片 -->
![图 6.1 西蒙和纽厄尔，约1958年](images/simon_newell_1958.jpg)

<!-- 已知格式2：插图说明块 -->
::: image
src: images/turing_1950.jpg
caption: 阿兰·图灵，约1950年
:::
```

## 图片-人物匹配策略

```python
def extract_portraits_from_corpus(corpus_path: str) -> list[dict]:
    """
    扫描书稿，返回人物肖像图片列表
    每项: {person_name, image_path, caption, pn_context}
    """
    portraits = []
    content = pathlib.Path(corpus_path).read_text()
    
    # 模式1：markdown 图片
    MD_IMAGE = re.compile(r'!\[([^\]]*)\]\(([^)]+)\)')
    # 模式2：::: image 块
    IMG_BLOCK = re.compile(r'::: image\n(.*?)\n:::', re.DOTALL)
    
    # 提取所有图片
    candidates = []
    for m in MD_IMAGE.finditer(content):
        caption, path = m.group(1), m.group(2)
        candidates.append({'caption': caption, 'path': path})
    
    for m in IMG_BLOCK.finditer(content):
        block = m.group(1)
        src_m = re.search(r'src:\s*(.+)', block)
        cap_m = re.search(r'caption:\s*(.+)', block)
        if src_m:
            candidates.append({
                'path': src_m.group(1).strip(),
                'caption': cap_m.group(1).strip() if cap_m else ''
            })
    
    # 过滤人物肖像（通过 caption 关键词）
    for c in candidates:
        person_name = extract_person_from_caption(c['caption'])
        if person_name:
            portraits.append({
                'person_name': person_name,
                'image_path': c['path'],
                'caption': c['caption']
            })
    
    return portraits

def extract_person_from_caption(caption: str) -> str | None:
    """从图片说明提取人物名称"""
    # 常见格式：「姓名，约XXXX年」、「姓名（英文名），...」
    m = re.match(r'^([^\s，,（(]+(?:\s[^\s，,（(]+)?)[，,（( ]', caption)
    if m:
        name = m.group(1).strip()
        if 2 <= len(name) <= 8:  # 排除非人名
            return name
    return None
```

## 注入流程

```python
def inject_portrait_to_pages(
    portraits: list[dict],
    pages_json: dict,
    image_base_url: str = '/<project>/images/',  # 按项目配置覆盖
    dry_run: bool = True
) -> dict:
    """将识别的肖像注入对应 person 词条"""
    report = {'matched': 0, 'injected': 0, 'unmatched': []}
    
    for portrait in portraits:
        person_name = portrait['person_name']
        
        # 查找对应 person 词条（精确 + 别名匹配）
        target_slug = find_person_slug(person_name, pages_json)
        
        if not target_slug:
            report['unmatched'].append(person_name)
            continue
        
        report['matched'] += 1
        
        # 跳过已有 image 字段的词条
        if pages_json[target_slug].get('image'):
            continue
        
        image_url = image_base_url + pathlib.Path(portrait['image_path']).name
        
        if not dry_run:
            update_frontmatter_field(target_slug, 'image', image_url)
            report['injected'] += 1
    
    return report
```

## WU 说明

20 WU（书稿图片扫描 5 WU + 人物名称提取 5 WU + slug 匹配 5 WU + image 字段注入 5 WU）。
