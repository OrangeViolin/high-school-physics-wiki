---
id: BLK7-ext-person-import
group: BLK
wu: 60
diff_limit: 每页≤50行
sources: [honglou]
applicable: true
tags: []
born: 2026-05-12
origin: honglou 对话记录分析，2026-05（历史诗人/外延人物建页经验）
scope: general
---

# E7 ext-person-import — 外延引用人物建页

**定义**：为在 wiki 页面中通过**引文/典故/诗词引用**出现的历史人物、诗人、哲学家等建立词条。这些人物在原文 corpus 中出现 0 次（因为是被引用，而非直接出场），但有真实的 wikilink 引用依据。

## 与 BLK1-wiki-import 的区别

| | BLK1-wiki-import | BLK7-ext-person-import |
|---|---|---|
| 来源 | Wikipedia 广度优先爬取 | 从现有 wiki 页面的 broken wikilink **反向**发现 |
| corpus 命中 | 必须 ≥ 2 次（在原文中直接出现）| **可以 0 次**（通过引用出现）|
| 内容来源 | Wikipedia 内容为主 | Wikipedia + 被引用的诗句/典故为主 |
| 特殊要求 | 无 | **必须在页面中收录被引用的完整诗句** |

## 触发条件

- wiki 页面中存在 broken wikilink，目标是历史人物或诗人
- 该人物**不直接出现在原文 corpus** 中（0 命中），但被诗词/典故引用
- 有至少 1 个 wiki 页面引用了该人物的诗句或典故

## 入选标准

**✅ 入选**：
- 被引用的诗句/典故有明确的作者（如许浑、李煜、白居易、项羽等）
- 被引用的诗句在某个 wiki 页面中有 wikilink 引用

**❌ 排除**：
- 纯红学研究者（胡适、鲁迅等）——这些人是研究红楼梦的人，非被作品引用的人
- 过于通用的历史人物（没有被具体诗句/典故引用的）
- 仅在 wikipedia 上有条目但与本项目无内容关联的

## 执行步骤

### 步骤一：发现候选

```bash
# 查找所有 broken link（可能是历史人物）
python3 wiki/scripts/butler/discover_by_broken_link.py --top 100 | grep -v "第[0-9]"

# 对候选逐一做 corpus_search，确认 0 命中
python3 wiki/scripts/butler/corpus_search.py "许浑" --max 5
# 若 0 命中 → 候选为 ext 类型
```

### 步骤二：确认引用来源

对每个 ext 候选，找到哪个 wiki 页面中有引用该人物的诗句：

```bash
grep -r "许浑" docs/wiki/pages/ | grep "\[\[" | head -5
```

记录：引用的诗句内容、来源页面、PN（若诗句来自原文）。

### 步骤三：建页规范

**ext 人物页必须包含**：
1. 该人物简介（从 Wikipedia 或知识获取）
2. **被引用的诗句全文**（这是关键）——用户明确要求"诗人页必须扩展被引用的完整诗句"
3. 与本项目的关联说明

```yaml
---
id: 李煜
type: person
label: 李煜
aliases: [李后主, 南唐后主]
tags: [历史人物, 词人, 被引用]
description: 南唐末代君主，词作成就极高，红楼梦中多处引用其词作。
quality: basic
---
```

```markdown
# 李煜

南唐最后一任君主（937-978），词作以抒情见长，后世称"词帝"。红楼梦中引用其词作表达人物心境。

## 被引用的作品

[[某页面]] 中引用了其《虞美人》：

> 春花秋月何时了？往事知多少。
> （源自《虞美人》，对应红楼梦 [[第XXX回]] 情节）

## 与红楼梦的关联

（说明为何作者在此处选用此诗人/此诗句，以及其象征意义）

## 参见

- [[某引用页面]]
```

### 步骤四：写入和注册

```bash
python3 wiki/scripts/add_page.py 李煜 - --summary "新增：ext人物 李煜（被引用诗人）" --author butler << 'EOF'
[完整内容]
EOF
python3 wiki/scripts/build_registry.py
```

## 注意事项

- **诗句全文是必要条件**：没有被引用诗句全文的 ext 人物页价值有限，建议等凑齐再建
- **来源追溯**：建页时记录是从哪个页面的 wikilink 中发现的，写在 description 或 frontmatter 注释中
- **质量从 basic 起步**：ext 类型页面信息有限，不应直接定为 standard

## WU 说明

60 WU（含搜索引用来源 + Wikipedia 内容整合 + 诗句补全）
