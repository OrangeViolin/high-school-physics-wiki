---
id: QUO20-entity-citation-search
group: QUO
wu: 30
diff_limit: 每候选 3-5 行
sources: [shiji-kb]
scope: classical-chinese
applicable: true
tags: []
---

# B20 entity-citation-search — 实体标注引文检索

**定义**：利用实体标注文件中的结构化标注（`〖@NAME〗`、`〖=NAME〗` 等），搜索该实体在原文中的真实引用段落，与页面已有引文取差集，输出可新增的候选引文。

## 前置条件

- 页面已有 frontmatter（`type`、`label`、`aliases`、`pn`）
- 项目有实体标注文件（`chapter_md/*.tagged.md`）
- 项目有句子索引（`wiki/logs/butler/sentence_index/*.jsonl`）

## 执行步骤

### 第一步：运行搜索脚本

```bash
# 查找并输出候选引文
python3 "$MEMEX_ROOT/scripts/gene/quote_page.py" PAGE_ID

# 限制输出条数（高频词可能有几十条）
python3 "$MEMEX_ROOT/scripts/gene/quote_page.py" PAGE_ID --max 30
```

脚本逻辑：
1. 读页面 frontmatter：`type`、`label`、`pn`、`aliases`
2. 按 `type` 生成实体搜索正则（地名用 `〖=NAME〗`，人名用 `〖@NAME〗` 等）
3. 扫描所有 tagged 文件，找实体标注出现的段落号
4. 通过句子索引重建原文文本
5. 与页面已有引文取差集，输出新增候选

### 第二步：评估候选

| 保留 | 跳过 |
|------|------|
| 实体是段落叙述的主角/核心 | 仅路过性提及 |
| 有具体历史事件 | 年表流水账 |
| 与页面主题直接相关 | 同名异地/同名异人 |
| 引文简短完整（＜150字） | 超长段落且核心内容少 |

### 第三步：追加引文

按 append-only 原则追加到 `## 引文` 节：

```markdown
> 出自 [[NNN_章节名]] （NNN-PPP）：原文……（150字以内）
```

### 第四步：记录修订

```bash
python3 wiki/scripts/record_revision.py PAGE_ID \
  --summary "quote: 补引文N条" --author quote
```

## 实体搜索模式

| page type | 标注格式 | 示例 |
|-----------|---------|------|
| person | `〖@NAME〗` 或 `〖@ALIAS\|NAME〗` | `〖@蔺相如〗` |
| place | `〖=NAME〗` | `〖=邯郸〗` |
| state | `〖◆NAME〗` | `〖◆赵〗` |
| role/title | `〖;NAME〗` | `〖;丞相〗` |

## Local 配置

各项目在 `skills/gene/local/config.md` 中配置：

```yaml
# 实体引文搜索配置
quote_chapter_dir: chapter_md          # 实体标注文件目录
quote_sentence_index: wiki/logs/butler/sentence_index  # 句子索引目录
quote_max_para_len: 500                # 最长段落字数
```
