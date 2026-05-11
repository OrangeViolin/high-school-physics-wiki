---
id: NEW2-enrich-page
group: A
wu: 50
diff_limit: 25行
sources: [ai-history, honglou, tongjian, three-body, shiji-kb]
applicable: true
---

# A2 enrich-page — 丰富页面内容

**定义**：对已有页面追加新节或扩充内容，提升深度。

## 前置条件

- 页面已存在
- 语料有新素材（当前页面未收录）
- 页面质量 ≤ standard

## 路径选择

**corpus 驱动路径**（主路径）：用语料搜索找到新素材，追加节。

**prose 优先路径**（当 PN ≥ 1 且正文 prose < 500 字时）：不强制新搜索，直接基于已有内容补充叙事分析节（250–400字）。

## 执行步骤

1. 读取页面，列出已有 h2 节（不重复追加）
2. 搜索新素材，换算 PN
3. 起草新节（≥80字正文 + ≥1条 PN 引注）
4. **追加**到末尾，不修改已有内容
5. 通过编辑脚本写入（须传完整新内容）

## 后置检查

- diff 只有追加行，无删除已有正文
- 新内容有语料依据
