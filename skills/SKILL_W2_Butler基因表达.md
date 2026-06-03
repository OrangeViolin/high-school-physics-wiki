---
name: skill-butler-2
description: Butler 基因执行框架——WU计费、执行模板、fail条件；具体动作定义在 skills/gene/ 目录
---

# SKILL W2: 基因执行框架

> 每轮只做一个基因。本 skill 定义执行规范（WU、输出格式、fail 条件）；可用动作的完整列表在 `skills/gene/` 目录中动态查找。

---

## ⚠️ 页面写入铁律

**禁止直接用 Write/Edit 工具写 `docs/wiki/pages/` 下的文件。**
所有页面操作必须通过以下脚本：

```bash
# 新建页面
python3 wiki/scripts/add_page.py SLUG - --summary "新增：SLUG" --author butler << 'EOF'
[完整页面内容]
EOF

# 编辑页面（须传入完整新内容；追加操作加 --enrich）
python3 wiki/scripts/edit_page.py SLUG - --summary "更新：SLUG" --author butler << 'EOF'
[完整新内容（必须保留旧版所有 ## 节）]
EOF
```

`edit_page.py` 内置保护：禁止丢失 frontmatter、禁止内容缩减超 40%（加 `--allow-shrink` 可覆盖）；同时自动调用 `record_revision.py` 记录修订历史和 `build_registry.py` 重建注册表。

---

## 动作目录（运行时查找）

**执行动作前，必须通过 `gene_lookup.sh` 查找基因文件路径：**

```bash
# 获取基因文件路径（自动按优先级查找）
# 须在 wiki 实例根目录下执行，脚本从 local/config.md 读取路径
bash "$MEMEX_ROOT/wiki/scripts/gene_lookup.sh" <GENE-ID>

# 示例：读取基因内容（GENE-ID 支持前缀，NEW1 可匹配 NEW1-create-page.md）
cat "$(bash "$MEMEX_ROOT/wiki/scripts/gene_lookup.sh" NEW1)"
```

优先级（高→低）：`local/gene/` > `skills/gene/local/` > `skills/gene/`

> **禁止直接 `cat skills/gene/<ID>.md`**——会绕过本 wiki 在 `local/gene/` 或 `skills/gene/local/` 中定义的覆盖基因。

若需列出所有可用基因（仅查阅用途）：

```bash
# 查看共享基因库
ls skills/gene/{ADM,AFF,BLK,CHK,COR,CRR,EVT,FIX,FLD,HGN,IMG,KLG,LNK,LNT,MTD,NER,NEW,ONT,PRE,PRJ,QLT,QUO,RCH,RFT,RHT,RSN,REL,RUL,SCN,STC}*.md 2>/dev/null | sort

# 查看本 wiki 扩展/覆盖基因
ls local/gene/*.md skills/gene/local/*.md 2>/dev/null
```

**前缀含义**：

| 前缀 | 性质 | 说明 |
|------|------|------|
| `ADM` | 管理决策 | RFC 评审（ADM1）、RFC 实施（ADM2）、RFC review（ADM3）；仅 memex-admin 执行 |
| `AFF` | 关联归属 | 人物归属推断、组织语义注入 |
| `BLK` | 批量操作 | 批量链接化、外部导入 |
| `CHK` | 检查核验 | 清单检查、边界审计、覆盖率验证 |
| `COR` | 语料校勘 | 古籍文本校正、句读、翻译等 |
| `CRR` | 纠正校正 | 实体边界修复、跨类型迁移 |
| `EVT` | 事件提取 | 事件识别、年代审查、动词谓词标注 |
| `FIX` | 错误修复 | 恢复丢失内容（P0 最高优先级） |
| `FLD` | 字段/域 | description/tags/type 等 frontmatter 字段管理 |
| `HGN` | Hero 基因 | 基因引擎 + SVG 渲染器，将书的 DNA 表达为 Hero 背景 |
| `IMG` | 配图 | 图片获取与生成 |
| `KLG` | 知识管理 | 粒度标准化、覆盖差距分析、准确性评估 |
| `LNK` | 链接管理 | 存根、断链、别名、互链（部分含内务） |
| `LNT` | 格式 lint | 段落格式、标点、列表标记、HTML 质量等源文本规范化修复 |
| `NER` | 实体消歧 | 人名消歧、时间/地名/官职/邦国分类 |
| `MTD` | 方法论 | 方法论页（古典中文 wiki 专用，各实例按 scope 判断是否适用）|
| `NEW` | 新建内容 | 创建或扩充页面 |
| `ONT` | 本体构造 | 分类树、OWL/RDF本体升格、兜底类型判定（ONT3）|
| `PRE` | 预处理 | 句子索引构建、实体标注流水线 |
| `PRJ` | 项目管理 | issue 跟踪、版本控制、changelog、成本跟踪 |
| `QLT` | 质量评估 | 页面质量审计、覆盖率扫描（部分含内务） |
| `QUO` | 引文标注 | 添加 blockquote 和 PN 引注 |
| `RCH` | 内容丰富 | 补充深度、多角度、主题归纳 |
| `REL` | 关系构建 | 事件/人物/实体关系、SPO三元组 |
| `RFT` | 重构重组 | 章节重组、去重合并、段落拆分（部分含内务） |
| `RHT` | 修辞标注 | 成语典故标注 |
| `RSN` | 逻辑推理 | 生卒年推断、矛盾检测、可信度评估 |
| `RUL` | 规则积累 | 标注错误→规则反向积累 |
| `SCN` | 扫描发现 | 发现缺失词条、覆盖率扫描 |
| `STC` | 结构分析 | 篇章关系、词法标注、指代消解 |
| `THM` | 主题配色 | 主题方案浏览、选择与应用（local.css）|

**内务动作（HKP 保留组 + 重分类后纳入 LNK/QLT/FLD/RFT 的内务子集）见 W10。**

---

## WU 计费概览

WU（工作量单位）从各动作文件的 frontmatter `wu` 字段读取。每轮 WU 上限从 `local/config/butler.json` 读取。

常用参考值（详情见各动作文件）：

| 动作 | WU |
|------|----|
| AFF1-person-affiliation-backfill | 200 |
| BLK3-wikilink-pass | 50 |
| CHK1-person-page-checklist | 20 |
| COR1-text-integrity-lint | 30 |
| CRR1~CRR5 | 20–60 |
| EVT1-event-extract | 80 |
| FIX1~FIX3 | 2–3 |
| FLD1-update-description | 5 |
| IMG1-fetch-image | 30 |
| KLG1-granularity-standardize | 80 |
| KLG2-coverage-gap-analysis | 60 |
| LNK1-stub | 40 |
| LNK2-fix-links | 10 |
| LNK3-add-alias | 5 |
| NER1-person-disambig | 80 |
| NEW1-create-page | 100 |
| NEW2-enrich-page | 50 |
| NEW3-enrich-quality | 30 |
| ONT1-entity-to-class | 60 |
| PRE1-build-sentence-index | 5 |
| PRE2-entity-annotation-pipeline | 200 |
| PRJ1-issue-track | 20 |
| PRJ2-git-version-control | 10 |
| QLT1-quality-audit | 100 |
| HKP62-housekeeping-scan | 60 |
| QUO1-add-quote | 20 |
| QUO2-add-pn-citations | 15 |
| QUO3-add-section | 30 |
| RCH1-enrich-content | 50 |
| RCH2-enrich-grade | 30 |
| RCH5-thematic-synthesis | 120 |
| REL1-event-relation-discover | 60 |
| RFT1-deduplicate | 50 |
| RFT2-restructure-sections | 40 |
| RHT1-idiom-annotation | 30 |
| RSN1-birth-death-infer | 60 |
| RUL1-annotation-error-to-rule | 15 |
| SCN1-discover | 50 |
| SCN28-wanted-discover | 40 |
| SCN29-pn-reflect-discover | 50 |
| SCN30-chapter-entity-scan | 30 |
| SCN2-chapter-scan | 120 |
| STC1-verse-block-detect | 40 |
| ONT3-type-classify | 10 |

---

## 执行规范

### 每轮输出模板

```
[R<N>] <动作代码> <动作名> | <目标词条> | <accept/fail/skip> | <简短说明>
WU: <消耗> | PN: <新增PN数> | diff: +<增加行>/-<删除行>
```

示例：
```
[R42] NEW1 create-page | 约翰·麦卡锡 | accept | 第1章人物，创建person页，4个h2节
WU: 100 | PN: 6 | diff: +85/-0

[R43] QUO2 add-pn-citations | 感知机 | accept | 为3条事实陈述补PN（005-012/023/041）
WU: 15 | PN: 3 | diff: +3/-3

[R44] LNK2 fix-links | 达特茅斯会议 | skip | broken link已有页面，无需修复
WU: 0 | skip reason: 目标页面已存在
```

### fail 条件

以下情况记 fail，**不写入页面文件**：

- corpus_search.py 无命中（0 条）
- PN 无法定位（corpus_search.py 无命中且无法确认段落位置）
- 尝试覆盖已有正文
- 页面 frontmatter 解析失败

---

## 动作选取优先级

1. **FIX 组**（P0）：check_size_loss.py 发现内容损失时，立即处理
2. **W1 queue.md P1**：corpus 命中充分的高优先级词条
3. **W1 queue.md P2**：常规内容建设
4. **SCN/BLK**：发现和批量任务，在队列为空时触发

---

## 相关 Skill

- [W0 管家总则](SKILL_W0_Butler管家总则.md)
- [W1 探索队列](SKILL_W1_Butler探索队列.md)
- [W3 质量标准](SKILL_W3_Butler质量标准.md)
- [W10 内务整理](SKILL_W10_Butler内务整理.md)
- [gene/README.md](gene/README.md) — 完整动作索引
- [gene/local/_context.md](gene/local/_context.md) — 本项目全局上下文
