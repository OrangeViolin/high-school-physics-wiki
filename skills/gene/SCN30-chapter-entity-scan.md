---
id: SCN30-chapter-entity-scan
group: SCN
wu: 30
sources: [memex]
scope: general
applicable: true
born: 2026-06-01
tags: [discover, scan, chapter, entity]
---

# SCN30 chapter-entity-scan — 从章节正文发现缺页实体

来源: RFC-liangjing-0018

直接从 `type: chapter` 页面正文（原小说文本）通过机械匹配发现未被 `[[]]` 引用但值得建页的实体候选。

---

## 基因定位

```
SCN1(抽象) → SCN30(原文实体匹配) → SCN6(质量门) → queue.md
```

与 SCN28、SCN29 互补：

| 对比 | SCN28-wanted-discover | SCN29-pn-reflect-discover | SCN30-chapter-entity-scan |
|------|----------------------|--------------------------|--------------------------|
| 数据源 | 全库 `[[]]` 红链 | 逐 PN 语义反思 | chapter 页面正文原始文本 |
| 发现范围 | 已被 `[[]]` 引用但未建页 | 语义推断需建页实体 | 原文提到但从未被 `[[]]` 引用 |
| 成本 | 40 WU | 50 WU/章 | 30 WU/轮（全库扫描） |

---

## 执行步骤

### 1. 输入参数

`--type`：person | place | concept | event，指定要发现的实体类型

### 2. 数据来源

- 只扫描 `type: chapter` 页面的正文（去除 frontmatter）
- 去除正文中的 `[NNN-PPP]` 等 PN 标注
- 不扫描分析页、概念页等非 chapter 页面

### 3. 实体匹配（按类型）

- **person**：姓氏 + 2字名 / 称谓后缀（`data/entity_dict/person_surnames.txt` + `person_suffixes.txt`）
- **place**：后缀匹配（州 / 县 / 城 / 门 / 桥 等，`data/entity_dict/place_suffixes.txt`）
- **concept**：`data/entity_dict/key_concepts.txt`（各 wiki 自行维护）
- **event**：事件命名模式（`data/entity_dict/event_patterns.txt`）

> 实体字典文件各 wiki 在 `data/entity_dict/` 下自行维护，memex 不提供默认词库。

### 4. 过滤链（顺序执行）

```
pages.json 已存在 → scan_blacklist → 叙事功能检测(T1/T2/T3) → SCN6 质量门 → 优先级评分
```

#### 叙事功能检测

对每个候选，检查原文上下文（前后各 30 字）。以下任一情形视为"无叙事功能 → skip"：

| 检测 | 判据 | 示例 |
|------|------|------|
| T1 引典类比 | 引经据典语境，非故事中实际存在的人物 | 齐桓公（引管仲射钩典故）、崔融（诵其赋） |
| T2 他域引用 | 其他作品/传说/宗教中的名，本书仅作类比 | 孟浩然（解释典故）、刘福通（背景交代） |
| T3 通用词撞名 | 字面是通用词汇（器物名、名词），非专有实体 | 寿星头（蟋蟀品种） |

不能确定时走 **"不确定 → skip"** 的默认立场。

#### SCN6 质量门

- 长度 ≥ 2
- 语料命中 ≥ 2

#### 优先级评分

按在正文中出现频次排序，高频优先。

### 5. 输出

写入 `queue.md` 对应类型节：

```markdown
- [ ] P1 create | 实体名 | type | SCN30 章节扫描，出现 N 次
- [ ] P2 stub | 实体名 | type | SCN30 章节扫描，出现 N 次
```
