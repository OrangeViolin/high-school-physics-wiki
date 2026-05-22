---
id: NEW5-poem-batch-create
group: NEW
wu: 150
diff_limit: 每首诗页面≤60行
sources: [shiji-kb]
applicable: true
tags: []
born: 2026-05-12
origin: honglou 对话记录分析，2026-05（好了歌/芦雪广联句批量建页经验）
scope: literary-fiction
---

# A5 poem-batch-create — 批量诗词页面建页

**定义**：系统性扫描原文，识别所有重要诗词并批量建立专属页面，每页包含诗词**全文**（非摘录）和精确 PN 范围。

> 与 B3 add-poem 的区别：B3 是向**已有页面**追加诗词节；A5 是从 0 创建诗词**专属页面**。
> 若无大量诗词内容则不适用，收录为迁移参考。

## 触发条件

- 项目原文中存在大量独立诗词（回目联句、长篇诗赋、诗词谜语、曲牌等）
- wiki 对这些诗词没有专属页面，只有人物/事件页面中的摘录引用
- 用户明确要求"所有诗都要建页"或发现重要诗词缺页

## 分类

| 类型 | 示例 | 特殊规则 |
|------|------|---------|
| 单人独咏 | 好了歌、葬花吟 | 全文，标注说话人 |
| 多人联句 | 芦雪广联句、桃花社联句 | **每句标注说话人** |
| 回目诗 | 各回回目对联 | 按回组织，可列表页 |
| 谜语/灯谜 | 宝钗灯谜、黛玉谜底 | 题/答分段 |
| 判词 | 金陵十二钗正册判词 | 配图说明、人物映射 |

## 执行步骤

### 阶段一：全文扫描识别诗词

```bash
# 扫描所有诗词标志符
python3 wiki/scripts/butler/corpus_search.py "联句" --max 30
python3 wiki/scripts/butler/corpus_search.py "赋" --max 30

# 或用专项脚本列出候选
python3 wiki/scripts/butler/discover_poems.py --output poem_candidates.json
```

人工核查候选列表，确认哪些需要建独立页（长度 ≥ 4 句或在 wiki 内有多处 wikilink 引用）。

### 阶段二：建页规范

**必须包含**：
- **全文**（非摘录）：用户反馈"好了歌不全，所有诗歌都要全文引用"
- **精确 PN 范围**：`（NNN-PPP）至（NNN-PPP）`（而非 `NNN-PPP至NNN-PPP`，注意半角括号和空格）
- **联句标注**：多人联句须在每句诗后标注说话人

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


**frontmatter 规范**：
```yaml
---
id: 好了歌
type: poem
label: 好了歌
aliases: [好了歌注]
tags: [诗词, 第001回, 跛足道人]
description: 跛足道人所唱，警世劝人抛却功名富贵。
quality: standard
books: [红楼梦]
---
```

**页面结构**：
```markdown
# 好了歌

一句简介，说明出现章回和说话人。[[人物名]] 在 [[第001回]] 所唱。

## 诗词原文

> 世人都晓神仙好，惟有功名忘不了！<br>
> 古今将相在何方？荒冢一堆草没了。<br>
> （001-025）

## 诗词背景

（说明创作或情节背景）

## 解析

（逐句或逐联的典故/含义注析）

## 参见

- [[第001回]]
- [[跛足道人]]
```

### 阶段三：建页后整合

```bash
# 更新注册表
python3 wiki/scripts/build_registry.py

# 扫描旧格式 PN 并统一
grep -r 'NNN-PPP至NNN-PPP' docs/wiki/pages/ | head  # 旧格式检查
```

## 注意事项

- **全文必须**：仅引用诗词的部分句子是 B3 的工作，A5 必须收录全文
- **联句说话人**：不标注说话人的联句页面价值大幅下降
- **PN 范围格式**：`（NNN-PPP）至（NNN-PPP）` 括号、"至"字、空格缺一不可
- **批量后运行 SCN7**：建页完成后运行 SCN7 发现新红链

## WU 说明

每首诗页面 150 WU（含全文引用验证）；简单回目联句可降至 80 WU。