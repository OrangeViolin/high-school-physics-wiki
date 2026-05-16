# 句子索引（Sentence Index）规范

## 概述

句子索引（Sentence Index）是将章节原文按自然语言句子边界切分后生成的结构化数据，是内容分析的基础。用于：

- **SCN5-person-coverage-scan**：人物词条完成后的未收录内容普查（将未引用的句子与已有词条匹配）
- **QUO20-entity-citation-search**：从实体标注文件中检索引文候选
- 自定义分析脚本的手工查询

---

## 与 FTS 的区别

| 维度 | 句子索引（Sentence Index） | 全文索引（FTS Index） |
|------|---------------------------|----------------------|
| 切分粒度 | 自然语言句子（按 。！？切分） | 段落（按 PN `[NNN-PPP]` 切分） |
| 输出格式 | JSONL（每行一条句子） | JSON（章节数组 + 段落数组） |
| 输出位置 | `wiki/data/sentence_index/` | `wiki/public/data/fts-index.json` |
| 消费方 | butler 分析脚本、LLM 预处理 | 浏览器端搜索插件 |
| 原子动作 | PRE1-build-sentence-index | SRH1-build-fts-index |

---

## 格式规范

### 文件组织

每章一个 JSONL 文件，以 **3 位零填充章号**命名：

```
wiki/data/sentence_index/
├── 001.jsonl
├── 002.jsonl
├── ...
└── NNN.jsonl
```

### SID 格式

句子 ID（SID）唯一标识一个句子单元，格式为 `章号-段落号-序号+类型标记`：

```
NNN-PPP-sN    → 普通段落句子，源自 [`NNN-PPP`] 段落的第 N 句
NNN-PPP-rN    → table 块中的数据行，N≥1（r0=表头）
NNN-PPP-r0    → table 块的表头行，每块唯一
```

### JSONL 行格式

```json
{
  "sid": "001-001-s1",
  "pn": "001-001",
  "seq": 1,
  "type": "sent",
  "text": "句子正文……",
  "len": 18
}
```

| 字段 | 类型 | 说明 |
|------|------|------|
| `sid` | string | 句子唯一 ID `{NNN-PPP}-{sN\|rN}` |
| `pn` | string | 来源段落 PN `NNN-PPP` |
| `seq` | int | 在该段落内的序号（从 1 起） |
| `type` | string | `"sent"`=普通句子, `"row"`=表格行 |
| `text` | string | 纯文本（已去除 wikilink/HTML/标注） |
| `len` | int | `text` 的字符长度 |

---

## 切分规则

### 普通段落

主分界符：`。！？`

将 `[NNN-PPP]` 段落的文本按上述分界符切分为若干句子单元：

- 引号内不切分（引号嵌套深度 > 0 时跳过分界符）
- 英文句号 `.` 仅在后接空格+大写字母时切分（排除小数点、缩写）
- 短碎片（<3 字）合并到前一句
- 每句以 `sN` 编号（从 s1 起）
- 文本预处理：去除 wikilink 标记（`[[页面|显示]]` → `显示`）、HTML 标签、Markdown 加粗

### table 块

- 表头行 → `r0`（每块唯一）
- 每个数据行 → `r1`, `r2`, ...
- 列之间用 ` | ` 连接
- 跳过分隔行（`|---|---|---|`）
- 含表格的章节需单独评估行数，避免数据爆炸

### image 块

- caption 行作为一个句子单元处理，编号同普通段落（`s1`）
- 无 caption 则跳过
- 图片行本身（`![...](...)`）不产生句子

---

## 输出位置

输出到 `wiki/data/sentence_index/` 目录：

```
wiki/data/sentence_index/
```

- 此目录**不**随 `publish.sh` 发布到线上（不在 `docs/wiki/` 内）
- 仅供本地分析脚本和 butler 任务使用
- `publish.sh` 在构建发布时可以跳过此目录

---

## 但尔（Butler）集成

| 步骤 | 使用 | 说明 |
|------|------|------|
| W13 | 构建 | `PRE1-build-sentence-index` 执行句子切分 |
| W17 | 引用 | `SCN5-person-coverage-scan` 读取句子索引普查覆盖 |
| W20 | 引用 | `QUO20-entity-citation-search` 从句子索引检索引文 |

---

## 配置

在 `skills/atomic/local/PRE1-build-sentence-index.md` 中配置本章的项目特定参数：

| 参数 | 说明 |
|------|------|
| `CHAPTER_DIR` | 章节文件所在目录 |
| `OUT_DIR` | 句子索引输出目录 |

---

## 现有实现参考

| Wiki | 脚本位置 | 规模 | 特点 |
|------|---------|------|------|
| ai-history | `wiki/scripts/build_sentence_index.py` | 16 章，4,403 句 | 标准 PN 格式，现代汉语 |
| shiji-kb | `wiki/scripts/butler/build_sentence_index.py` | 130 章，41,965 句 | 带语义标注剥离，古典汉语 |
| memex | `wiki/scripts/build_sentence_index.py` | — | 脚本就绪，待配置执行 |
