---
id: RCH7-reading-guide-build
group: RCH
wu: 80
diff_limit: 每次创建1个导读体系
sources: [shiji-kb, ai-history]
scope: general
applicable: true
origin: 为覆盖度成熟的 wiki 构建"进阶阅读指南"子页体系，含主题方向页+枢纽索引页；2026-05 实践
tags: []
born: 2026-05-12---

# RCH7 reading-guide-build — 进阶阅读指南体系构建

**定义**：在现有 wiki 词条基础上，构建面向不同读者方向的"进阶阅读指南"子页（方向子页 + 枢纽索引页），将分散词条串联为结构化阅读路径。

## 适用场景

- 书籍 wiki 具备足够覆盖度（词条 ≥ 300 个）
- 读者存在多条不同专业路径（技术向、历史向、哲学向等）
- 枢纽页可将分散词条统一入口化

## 进阶阅读指南体系结构

```
wiki/pages/
├── 进阶阅读指南.md          # 枢纽页（索引所有方向子页）
├── 深度阅读-方向A.md      # 方向子页示例
├── 深度阅读-方向B.md
├── 深度阅读-方向C.md
└── 深度阅读-方向D.md
```

## 枢纽页结构

```markdown
---
id: 进阶阅读指南
type: overview
label: 进阶阅读指南
description: 配套深度阅读导引，按主题方向分类整理关键词条和延伸资源
---

## 阅读路径

本指南为不同背景的读者提供定制化深度阅读路径。

### 技术向路径

| 方向 | 核心词条数 | 入口 |
|------|-----------|------|
| 方向 A（技术向） | NN | [[深度阅读-方向A]] |
| 方向 B（技术向） | NN | [[深度阅读-方向B]] |

### 人文向路径

| 方向 | 核心词条数 | 入口 |
|------|-----------|------|
| 方向 C（人文向） | NN | [[深度阅读-方向C]] |
| 方向 D（人文向） | NN | [[深度阅读-方向D]] |
```

## 方向子页结构

```markdown
---
id: 深度阅读-方向A
type: overview
label: 深度阅读：方向A
description: 方向 A 的深度阅读路径
---

## 阅读路径

### 第一阶段：基础概念

1. **[[词条A]]**（NNN-PPP）—— 核心概念说明
2. **[[词条B]]**（NNN-PPP）—— 相关概念说明

### 第二阶段：拓展阅读

::: query
type=reference AND tags包含[主题标签] ORDER BY year ASC
:::

### 第三阶段：延伸资源

- 推荐章节：第 X、Y 章
- 关键人物：[[人物A]]、[[人物B]]
```

## 构建流程

> **页面命名**：示例使用中文名 `进阶阅读指南` / `深度阅读-{Name}`，英文 wiki 应替换为对应英文命名（如 `Reading Guide` / `Deep Read-{Name}`）。按 wiki 的 `WIKI_LANG` 约定调整。

```python
def build_reading_guide_system(
    pages_json: dict,
    themes: list[dict],  # [{'name': str, 'tags': list, 'chapters': list}]
    pages_dir: str
) -> dict:
    """
    themes: 每个主题方向的定义
    返回：{枢纽页slug: content, 方向页slug: content, ...}
    """
    results = {}
    
    # 步骤1：为每个主题方向收集相关词条
    theme_pages = {}
    for theme in themes:
        relevant = []
        for slug, info in pages_json.items():
            page_tags = info.get('tags', [])
            if any(t in page_tags for t in theme['tags']):
                relevant.append(slug)
        theme_pages[theme['name']] = relevant
    
    # 步骤2：按阅读顺序排序（优先引用书中PN顺序）
    for theme_name, slugs in theme_pages.items():
        sorted_slugs = sort_by_first_pn(slugs, pages_dir)
        theme_pages[theme_name] = sorted_slugs
    
    # 步骤3：生成方向子页
    for theme in themes:
        content = generate_direction_page(
            theme=theme,
            slugs=theme_pages[theme['name']],
            pages_json=pages_json
        )
        results[f"深度阅读-{theme['name']}"] = content
    
    # 步骤4：生成枢纽索引页
    results['进阶阅读指南'] = generate_hub_page(themes, theme_pages)
    
    return results

def sort_by_first_pn(slugs: list, pages_dir: str) -> list:
    """按词条在书中首次出现的PN顺序排序"""
    pn_map = {}
    PN_PATTERN = re.compile(r'[（(](\d{3})-(\d{3})[）)]')
    for slug in slugs:
        content_path = pathlib.Path(f'{pages_dir}/{slug}.md')
        if content_path.exists():
            content = content_path.read_text()
            m = PN_PATTERN.search(content)
            if m:
                pn_map[slug] = (int(m.group(1)), int(m.group(2)))
    return sorted(slugs, key=lambda s: pn_map.get(s, (999, 999)))
```

## WU 说明

80 WU（主题分析 20 WU + 词条分类整理 20 WU + 方向子页撰写 30 WU + 枢纽页汇总 10 WU）。
