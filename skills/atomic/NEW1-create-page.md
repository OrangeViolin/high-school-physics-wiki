---
id: NEW1-create-page
group: A
wu: 100
diff_limit: 60行
sources: [ai-history, honglou, tongjian, three-body, shiji-kb]
applicable: true
---

# A1 create-page — 新建页面

**定义**：从语料中提取证据，新建一个 basic 或 standard 级页面。

## 前置条件

- 目标页面文件不存在
- 语料搜索命中 ≥ 3 条（basic 级可降至 2 条）
- 词条已在 queue.md P1 或 P2

## 执行步骤

1. 搜索语料，收集命中段落及其 PN
2. 提炼：身份/定义、关键事件/作用、关联词条
3. 按对应 type 的页面模板起草 frontmatter + 正文
4. 最少包含：frontmatter + 1段导语 + 2个 h2 节 + ≥2条 PN + ≥3个 wikilink
5. 通过写入脚本创建（见 local/）
6. 重建注册表

## 后置检查

- frontmatter 含 id/type/label/description/quality
- 无捏造内容（每个断言可在语料中找到依据）
- ≥ 2 条 wikilink 指向已有页面
- 注册表已更新
