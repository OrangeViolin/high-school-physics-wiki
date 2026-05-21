---
id: SCN23-entity-type-survey
group: SCN
wu: 90
diff_limit: type-survey.md 最多 80 行
sources: [shiji-kb, honglou, three-body, ai-history]
scope: general
applicable: true
status: draft
priority: R-P0
tags: [discover, scan, entity]
born: 2026-05-17
---

# SCN23 entity-type-survey — 知识结构摸底：实体类型勘探

**定义**：新 wiki 建设初期（Phase 3 章节导入完成后、Phase 5 butler 启动前）执行的一次性勘探动作。通读全部章节内容，从文本中归纳出应当建模为独立页面的实体类别，提出适合本书的 type 体系，写入 `local/type-survey.md`，为后续页面创建、infobox 配置和 butler 优先队列提供依据。

## 前置条件

- Phase 3 完成：`docs/wiki/pages/` 下已有全部章节页（type: chapter）
- `corpus/` 下可读取原文（或章节页已包含足够文本）

## 执行步骤

### 1. 快速章节采样

对全部章节按以下策略采样，累计覆盖 ≥30% 的页面数：

```bash
# 列出所有 chapter 页面（find 支持分桶子目录）
find docs/wiki/pages -name "*.md" | xargs grep -l "^type: chapter" | wc -l

# 按章节顺序抽取头/中/尾各 ~10%
find docs/wiki/pages -name "*.md" | xargs grep -l "^type: chapter" | sort | \
  awk 'NR==1,NR==int(NR*0.1) || NR==int(NR*0.45),NR==int(NR*0.55) || NR>=int(NR*0.9)'
```

对每个抽到的章节，提取其中出现的**专有名词和概念**，按直觉分堆。

### 2. 参考跨项目类型库

从下表选取候选 type，根据本书内容勾选（√）、排除（×）或改名（→）：

#### 2-A 通用基础层（几乎所有 wiki 都需要）

| type | 含义 | shiji-kb | honglou | three-body | ai-history |
|------|------|----------|---------|------------|------------|
| `person` | 人物 | √ | √ | √ | √ |
| `event` | 事件 | √ | √ | √ | √ |
| `place` | 地点 | √ | √ | √ | √ |
| `concept` | 概念/术语 | √ | √ | √ | √ |
| `year` | 年份/纪年 | √ | √ | × | √ |
| `overview` | 综述/导引 | √ | √ | √ | √ |
| `chapter` | 章节（系统保留） | √ | √ | √ | √ |
| `redirect` | 重定向（系统保留） | √ | × | √ | √ |

#### 2-B 历史/古籍层（史书、纪传、编年）

| type | 含义 | 适用信号 |
|------|------|----------|
| `official` | 官职/职衔 | 文中大量出现官名 |
| `institution` | 机构/官府 | 出现朝廷、衙门等组织体 |
| `artifact` | 器物/文物 | 礼器、兵器、典籍等实物 |
| `identity` | 身份/称谓 | 爵位、族群、籍贯标签 |
| `biology` | 生物/物种 | 动植物条目有分类价值 |
| `quantity` | 量词/数目 | 大量计量概念（兵数、税额） |
| `story` | 典故/列传 | 独立叙事单元 |
| `time` | 时间段/年号 | 朝代、年号频繁出现 |

#### 2-C 文学/虚构层（小说、诗词、戏剧）

| type | 含义 | 适用信号 |
|------|------|----------|
| `quote` | 引文/对话 | 诗词、重要台词需专页 |
| `poem` | 诗歌 | 大量诗词需独立建模 |
| `object` | 道具/物品 | 书中反复出现的具体物件 |
| `plant` | 植物 | 植物意象丰富（红楼梦） |
| `food` | 饮食 | 饮食文化重要（红楼梦） |
| `animal` | 动物 | 动物意象重要 |
| `book` | 书籍/文献 | 书中提到的书名值得建条 |

#### 2-D 科技/学术层（理工、科幻、学术史）

| type | 含义 | 适用信号 |
|------|------|----------|
| `theory` | 理论/假说 | 大量科学/哲学理论 |
| `technology` | 技术/系统 | 科幻或技术史 |
| `organization` | 组织/机构 | 现代组织体 |
| `system` | 系统/框架 | 计算机/工程系统 |
| `reference` | 文献/论文 | 学术 wiki 有大量引用源 |
| `civilization` | 文明/族群 | 多文明宏观叙事 |
| `weapon` | 武器/装备 | 军事科幻 |
| `era` | 纪元/时代 | 跨越极长时间跨度 |

### 3. 从章节文本归纳本书特有类型

读取采样章节，完成以下三轮问题：

**轮 1 — 名词聚类**：列出文本中频率最高的 50 个专有名词或类别词，按"同类聚集"分堆，每堆起一个英文 type 名（小写，单数形式）。

**轮 2 — 建模必要性筛选**：对每堆判断：
- 该类实体数量 ≥10 且各自有独立信息值 → 建 type ✓
- 该类实体数量 <5 或可归入现有 type → 不建独立 type ✗
- 该类实体是某 type 的子集 → 用 tag 区分，不新增 type ✗

**轮 3 — 命名一致性**：确认所有 type 名：
- 全小写英文，无空格（`place` 而非 `Place`）
- 语义直观（`official` 而非 `gov_role`）
- 与跨项目通用名保持一致（优先复用已有名）

### 4. 输出 type-survey.md

写入 `local/type-survey.md`，格式如下：

```markdown
# Type Survey — {{Wiki Name}}
Date: YYYY-MM-DD
Chapter sampling coverage: N% (M chapters / T total)

## Recommended Type System

| type | label | estimated count | example entities | source tier |
|------|-------|-----------------|------------------|-------------|
| person | Person | ~500 | Jia Baoyu, Lin Daiyu | universal |
| event | Event | ~200 | Grand Visitation, Family Ruin | universal |
| ... | ... | ... | ... | ... |
| poem | Poem | ~120 | Ode to Flowers, Good-Bye Song | literary |

## Excluded Candidates (with rationale)

| type | reason for exclusion |
|------|----------------------|
| year | no explicit year-counting system in this book; use `time` instead |

## Book-Specific Types (not cross-project general)

| type | label | definition | examples |
|------|-------|------------|---------|
| dream | Dream | recurring dream sequences in the narrative | Grand Void Realm |

## Next Actions

- [ ] Populate `docs/wiki/local/config/types.js` with recommended types
- [ ] Prioritize the 3 largest types in butler enrich queue
- [ ] For any book-specific types, file an RFC to evaluate cross-project adoption

## Cross-Project Reference

| wiki | # main types | distinctive types |
|------|-------------|-------------------|
| shiji-kb | 15 | official, identity, quantity |
| honglou | 11 | poem, plant, food |
| three-body | 10 | civilization, weapon, era |
| ai-history | 9 | theory, system, reference |
```

### 5. 更新 types.js 配置

将确认后的 type 列表写入前端类型标签配置：

```bash
# 编辑 types.js，添加确认的 type 条目
# 格式参考 BIRTH.spec.md Phase 2-C
vi docs/wiki/local/config/types.js
```

## 完成条件

- [ ] `local/type-survey.md` 已生成，包含推荐 type 表、排除说明、后续建议三节
- [ ] 每个推荐 type 有至少 3 个典型示例实体
- [ ] 建模必要性筛选已执行（轮 2），<5 个实体的 type 不在推荐列表中
- [ ] `types.js` 已更新，新 type 可在前端正常显示类型标签

## 产出物

| 文件 | 内容 |
|------|------|
| `local/type-survey.md` | 主报告：推荐类型体系 + 对比参考 |
| `docs/wiki/local/config/types.js` | 前端类型标签配置（更新） |

## 与其他动作的关系

| 前序 | 本动作 | 后序 |
|------|--------|------|
| BLK2-wikify-chapters（章节导入） | **SCN23** | types.js 配置生效 → butler Phase 5 启动 |
| — | **SCN23** | NEW1/NEW10/NEW12 等批量建页动作（以本报告为输入） |
| — | **SCN23** | CRR5-entity-taxonomy-audit（三个月后审计分类是否合理） |

## 注意事项

- **不要过度设计**：初次建模宁少勿多，type 可以后加，但难以减少（已有页面需迁移）。
- **type ≠ tag**：数量 <5 的细分类别用 `tags` 字段，不建独立 type。
- **本书特有 type 谨慎落地**：如 `dream`、`idiom`、`recipe` 等，先在 `local/type-survey.md` 记录，提 RFC 后再正式接入。
- **cross-project 共性积累**：每个新 wiki 的 type-survey 完成后，应对比上表，将未收录的通用模式反馈到本 spec（2-A 至 2-D 表格扩充）。
