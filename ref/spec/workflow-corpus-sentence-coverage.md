# 语料句子级覆盖查验 Workflow（古籍 wiki）

> 来源：shiji-kb SKILL_W13 设计思路提炼。去除了 shiji 专属章节命名约定，保留通用架构设计。

---

## 设计目标

古籍语料约数十万字，切分为数万个句子单元。每个句子单元都应当映射到至少一个 wiki 页面——否则这段知识在知识库中"不存在"。本 workflow 建立句子→wiki 双向映射，系统性发现覆盖缺口。

**与 PN 级覆盖（MEA2）的区别**：MEA2 跟踪哪些 PN 段落有 wiki 引用；本 workflow 更细粒度，跟踪段落内**每个句子**是否有对应 wiki 页面，发现同一 PN 段落内被遗漏的句子。

---

## 句子 ID 格式

```
{chapter_id}.{para_id}.s{n}
```

- `chapter_id`：各 wiki 定义的章节标识（如 001、chapter01 等，见 `local/butler/chapter-map.md`）
- `para_id`：该 wiki 使用的段落编号体系（如 PN 号）
- `s{n}`：句子在段落内的序号，从 1 开始

**表格单元格**用 `.c{col}` 替代 `.s{n}`，列号从 1 开始。

---

## 数据文件布局

```
wiki/logs/butler/sentence_index/
├── {chapter_id}.jsonl    # 静态，由原文生成，不随 wiki 变化
├── ...

wiki/logs/butler/sentence_coverage/
├── coverage_map.jsonl    # 动态，句子 → wiki 页面 映射
├── gap_report.md         # 发现的覆盖缺口汇总
```

---

## 分句规则

**普通段落：**
1. 以 `。`、`！`、`？` 为句界（保留句号在句尾）
2. `；` 且后面 ≥10 字时，视为独立句
3. 引号内的 `。` 不切分（`"…。"` 整体为一句的一部分）
4. 切分后 <3 字的碎片合并到前一句

**表格行：**
- 每个非空单元格为一个 `.c{col}` 单元
- 空白/纯数字/分隔线单元格豁免

---

## 4 阶段建立流程

### Phase 1：构建句子索引（一次性，离线）

```python
# 对每个章节文件做分句，生成 JSONL 格式索引
# 每行格式：{"id": "001.1.s1", "text": "黄帝者，少典之子。", "chapter": "001", "para": "1"}
```

句子索引是**静态文件**，与 wiki 页面无关，只需在语料更新时重建。

### Phase 2：建立覆盖映射（增量维护）

每次 wiki 页面新增或修改时，检查该页面包含哪些原文引文（blockquote），将对应句子 ID 写入 `coverage_map.jsonl`：

```json
{"sentence_id": "001.1.s2", "wiki_page": "黄帝", "pn": "001-1", "updated": "2026-05-18"}
```

**触发方式**：butler 在 QUO1/QUO4/QUO2 基因执行后自动更新映射（或每20轮全量重建）。

### Phase 3：缺口发现与优先级排序

```python
# 找出无任何 wiki 映射的句子
uncovered = [s for s in sentence_index if s['id'] not in coverage_map]

# 按章节重要性和句子位置排序
# 优先级：史书正文 > 表格 > 注释；早期章节 > 晚期章节
```

高价值缺口写入 `gap_report.md` 并加入 butler 任务队列。

### Phase 4：驱动任务队列

`gap_report.md` 中的缺口自动转化为 HKP/QUO 类内务任务：

| 缺口类型 | 驱动任务 |
|---------|---------|
| 重要人物句子未覆盖 | `NEW1-create-page` 新建 stub |
| 已有页面但引文缺失 | `QUO4-enrich-original-quote` |
| 整段 PN 未覆盖 | `QUO2-add-pn-citations` |

---

## 健康度指标

| 指标 | 计算 | 目标值 |
|------|------|--------|
| 句子覆盖率 | 有映射的句子数 / 总句子数 | >60%（初期），>80%（成熟期）|
| 章节覆盖率 | 至少有1个映射的章节数 / 总章节数 | 100% |
| PN 级完整覆盖 | 整段 PN 内所有句子均有映射 | 逐步提升 |

---

## 与现有基因的关系

- `MEA2-pn-coverage-mapping`：PN 级覆盖映射（粒度更粗）
- `SCN11-corpus-coverage-quantify`：语料覆盖统计
- `CHK4-exhaustive-coverage-verify`：穷举覆盖验证
- 本 workflow：比以上三者更细，追踪到句子级

---

## 实施注意事项

- 句子索引体积较大（数万行 JSONL），建议放 `wiki/logs/` 不纳入 Git
- 覆盖映射是增量文件，仅记录有映射的句子（无需记录未覆盖项，扫描时计算差集）
- 首次建立句子索引建议用脚本离线生成，而非 butler 在线执行
