# 精品页建设 Workflow（古籍 wiki）

> 来源：shiji-kb SKILL_W8 方法论提炼。去除了 shiji 专属 KG 路径，保留通用建设步骤和质量标准。

---

## 适用场景

- 将 `quality: standard` 或 `featured` 页面升级为 `quality: premium`
- 适用于任何以史官记载为一手资料的古籍 wiki（《史记》《资治通鉴》《汉书》等）

## 质量门槛（premium 认证）

页面须满足**全部**以下条件：

- [ ] 所有重要生平/事件均有 PN 引注（≥3 处）
- [ ] 多角度他人评价（≥3 人，包含对手/友军/史官原文）
- [ ] 原文 blockquote 引文 ≥3 处（非仅叙述转引）
- [ ] 史官评价独立节：完整原文（必须）+ 简洁判断（≤2 句）
- [ ] 相关事件/人物页已互联
- [ ] 跨章节互见：≥1 处来自非本人专传章节的他人原文评价

## 核心原则

**引文广度优先于分析深度。**

| 优先级 | 做什么 |
|--------|--------|
| ✅ 高 | 新增原文 blockquote 引文块（带 PN） |
| ✅ 高 | 跨章节他人评语（原文 + PN） |
| ✅ 高 | 史官评价完整原文 |
| ⚠️ 低 | 分析段落（简短陈述即可，≤150 字/段） |
| ❌ 避免 | 大段推理性分析、"这说明了……"式解读 |

同等篇幅下，一段原文引用比一段分析提供更多可验证的新信息。

---

## 建设流程（5 步）

### Step 1：资源扫描（5 分钟）

并行执行：
1. 读取当前页面，记录已有内容和缺口
2. 列出知识图谱中该实体相关的事实条目（若有 KG）
3. 查询实体出现频率统计（`discover_by_broken_link.py` 或 KG 的 refs 字段）
4. 检查相关事件页是否已建立

### Step 2：跨章节互见搜索（必做）

《史记》《资治通鉴》等史书同一人物/事件散见多章。专传只是基础——其他章节中对此人的评价往往比专传更能揭示历史定位。

```bash
# 在语料中搜索实体名的所有出现
python3 wiki/scripts/butler/corpus_search.py "实体名" --max 20

# 筛选出非专传章节的命中
# （专传 = 以该人物命名的章节，其他 = 跨章节互见）
```

记录跨章节命中的引文（含章节号和 PN），这是 premium 页面的核心增值。

### Step 3：识别内容缺口

对照质量门槛检查表，标记缺失项：
- 缺少史官评价节 → 写 `## 史官评价` 节（走 RCH9 四段式）
- 缺少跨章节引文 → 从 Step 2 结果中追加 blockquote
- PN 不足 → 走 QUO22 追加断言 PN
- 缺少 `## 参见` 互联 → 走 LNK11/LNK9

### Step 4：按缺口分派基因

| 缺口类型 | 调用基因 |
|---------|---------|
| 缺 `## 历代评价` 节 | `RCH9` |
| 缺 blockquote 原文引文 | `QUO1`、`QUO4` |
| 正文 PN 不足 | `QUO22` |
| 缺跨章节互见引文 | `QUO4`（手动指定跨章节 PN） |
| 缺配图 | `IMG` 系列 |
| 缺 `## 参见` | `LNK11` |

**每次只执行一个基因，一个 commit，diff ≤ 40 行。**

### Step 5：认证

所有门槛满足后，更新 frontmatter：
```yaml
quality: premium
```

运行质量脚本重算：
```bash
python3 wiki/scripts/compute_quality.py SLUG
```

---

## 历代评价节结构

使用 `RCH9` 基因的四段式规范。参见 `skills/gene/RCH9-historical-evaluation-section.md`。

---

## 相关基因

- `RCH9-historical-evaluation-section` — 四段式历代评价节
- `QUO1-add-quote`、`QUO4-enrich-original-quote` — 原文引文
- `QUO22-assertion-pn-density-fix` — 追加 PN 引注
- `LNK11-see-also` — 参见节建设
- `SCN14-premium-quality-matrix` — 精品候选扫描
- `HKP61-homepage-featured-curation` — 首页精品页管理
