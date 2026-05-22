---
id: PRE1-build-sentence-index
group: PRE
wu: 5
diff_limit: none
sources: all
applicable: true
scope: general
sources: [shiji-kb]
tags: []
born: 2026-05-10
---

# PRE1 build-sentence-index — 句子库构建

**定义**：将章节原文按自然句子边界切分，生成结构化句子索引（sentence index），作为内容分析的基础数据。

## 触发条件（满足任一即必须执行）

1. 章节文件（`第N章.md`）有任何改动
2. 即将执行人物词条第六步普查（未收录内容分析）
3. 用户明确要求重建句子库

## 切分规则

| 类型 | SID 格式 | 切分逻辑 |
|------|---------|---------|
| 普通段落 | `NNN-PPP-sN` | 主分界：`。！？`；英文句号仅在后接空格+大写字母时切分；引号内不切分 |
| table 块表头行 | `NNN-PPP-r0` | r0 固定为表头，每块只有一个 r0 |
| table 块数据行 | `NNN-PPP-rN`（N≥1） | 每个非分隔数据行一条 |
| image 块 caption | `NNN-PPP-s1` | caption 行作为一个句子单元；无 caption 则跳过 |

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


## 输出格式

每行一个 JSON，字段：

```json
{"sid": "NNN-PPP-sN", "pn": "NNN-PPP", "seq": N, "type": "sent|row", "text": "...", "len": N}
```

## 铁律

- **禁止手工修改**输出文件；所有更新必须通过重新运行构建脚本完成
- 句子库是只读输入数据，不是可编辑内容

## 本项目实现

见 `local/PRE1-build-sentence-index.md`。