---
id: RCH7-reading-guide-build
group: RCH
wu: 80
diff_limit: 每次创建1个导读体系
sources: [shiji-kb]
scope: general
applicable: true
origin: ai-history wiki 为《人工智能简史》构建"进阶阅读指南"子页体系，含主题方向页+枢纽索引页；2026-05 实践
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
├── 深度阅读-神经网络.md      # 方向子页示例
├── 深度阅读-逻辑AI.md
├── 深度阅读-认知科学.md
└── 深度阅读-AI哲学.md
```

## 枢纽页结构

```markdown
---
id: 进阶阅读指南
type: overview
label: 进阶阅读指南
description: 《人工智能简史》配套深度阅读导引，按主题方向分类整理关键词条和延伸资源
---

## 阅读路径

本指南为不同背景的读者提供定制化深度阅读路径。

### 技术向路径

| 方向 | 核心词条数 | 入口 |
|------|-----------|------|
| 神经网络与深度学习 | 45 | [[深度阅读-神经网络]] |
| 搜索与规划算法 | 28 | [[深度阅读-搜索规划]] |
| 知识表示与推理 | 32 | [[深度阅读-知识表示]] |

### 人文向路径

| 方向 | 核心词条数 | 入口 |
|------|-----------|------|
| AI 哲学与伦理 | 20 | [[深度阅读-AI哲学]] |
| 认知科学交叉 | 18 | [[深度阅读-认知科学]] |
```

## 方向子页结构

```markdown
---
id: 深度阅读-神经网络
type: overview
label: 深度阅读：神经网络与深度学习
description: 从感知机到 Transformer 的技术演进深度阅读路径
---

## 阅读路径

### 第一阶段：基础概念（约2小时）

1. **[[感知机]]**（001-042）—— 最早的可学习模型
2. **[[反向传播]]**（006-089）—— 训练深层网络的关键算法
...

### 第二阶段：里程碑论文

::: query
type=reference AND tags包含[深度学习] ORDER BY year ASC
:::

### 第三阶段：延伸阅读

- 推荐原著章节：第6、9、12章
- 关键人物：[[辛顿]]、[[本吉奥]]、[[勒丘恩]]
```

## 构建流程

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
    PN_PATTERN = re.compile(r'（(\d{3})-(\d{3})）')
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
