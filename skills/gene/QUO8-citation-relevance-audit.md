---
id: QUO8-citation-relevance-audit
group: QUO
wu: 30
diff_limit: 每页≤20行
sources: [shiji-kb]
scope: general
applicable: true
origin: honglou 对话记录全量分析，2026-05（引文选取不当导致质量问题的系统修复经验）
tags: [detect, audit, citation, content, hallucination, edit]
born: 2026-05-12
---

# B8 citation-relevance-audit — 引文相关性逐页审查

**定义**：逐页核查 blockquote 引文块是否与页面主题**直接相关**，发现并替换"泛泛提及型"引文（主角未出场、词条名词仅边缘出现的段落），确保每条引文都是该词条最具代表性的原文依据。

## 与 QUO6-pn-verify 的区别

| | QUO6-pn-verify | QUO8-citation-relevance-audit |
|---|---|---|
| 验证维度 | PN 引注格式和定位是否正确 | 引文**内容**是否与词条直接相关 |
| 问题类型 | 错误的 PN 编号 | 选错了引文（PN 正确但文本不合适）|
| 触发 | 引注格式疑问 | 引文读起来"绕" / W3 质检发现 |

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


## 触发条件

- W3 随机质检时发现某页引文读起来"主角没出现"
- 用户反馈某引文"和词条关系不大"
- 批量深化后全量审查引文质量

## 直接相关的判断标准

**通过**：
- 引文中词条名称/人物作为句子主语或直接讨论对象
- 引文是该词条最有代表性的原文出处

**不通过**（需替换）：
- 引文是该词条仅被背景提及的段落（"……在场的还有XXX……"）
- 引文描述的事件与词条核心主题无关
- 引文是更适合放在其他词条页面的内容

## 执行步骤

### 步骤一：审查当前引文

```bash
# 查看页面的所有 blockquote
grep -A 5 "^>" "$(find docs/wiki/pages -name "词条名.md" | head -1)"
```

对每条引文判断：
1. 词条主题是否在引文中作为主体出现？
2. 是否有更直接的原文段落？

### 步骤二：定位替代引文

```bash
# 用 corpus_search 找更直接相关的段落
python3 wiki/scripts/butler/corpus_search.py "词条关键词" --max 10
# 对候选段落逐一评估相关性
```

### 步骤三：替换引文

```bash
python3 wiki/scripts/edit_page.py 词条名 - --summary "QUO8: 替换不相关引文" --author butler << 'EOF'
[替换后的完整内容，引文块和PN均已更新]
EOF
```

### 步骤四：记录规则

将审查中发现的"不相关引文"典型模式写入 skill 记忆文件，供后续批量审查参考：
- 类型1：背景人物型（词条只是场景中的旁观者）
- 类型2：名称一致但语境不同型（同名字的不同意义）
- 类型3：引文过长型（1000字引文中词条只出现一次）

## 注意事项

- **不改变 PN 格式**：替换引文时只换文字，PN 格式规范不变
- **优先从 corpus 找原文**：不能"写"合适的引文，只能"找"
- **记录审查结果**：无论替换与否，都在 skill 笔记中记录判断理由
- **批量时分轮次**：全库审查按 type 或字母分批，避免单轮超时

## WU 说明

30 WU / 页（含 corpus 搜索定位 + 判断 + 替换 + 记录）。批量审查时可用并发 Agent 加速，每 Agent 处理 5-10 页。