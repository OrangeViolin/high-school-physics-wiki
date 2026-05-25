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

**定义**：新 wiki 建设初期（Phase 3 章节导入完成后、Phase 5 butler 启动前）执行的一次性勘探动作。通读全部章节内容，从文本中归纳出应当建模为独立页面的实体类别，提出适合本书的 type 体系，写入 `logs/butler/type-survey.md`，为后续页面创建、infobox 配置和 butler 优先队列提供依据。

## 前置条件

- Phase 3 完成：`docs/wiki/pages/` 下已有全部章节页（type: chapter）
- `corpus/` 下可读取原文（或章节页已包含足够文本）

## 执行步骤

### 1. 快速章节采样

对全部章节按以下策略采样，累计覆盖 ≥30% 的页面数：

```python
import re, sys, os
from pathlib import Path

pages_dir = Path("docs/wiki/pages")
chapters = sorted(
    [p for p in pages_dir.rglob("*.md") if re.search(r"^type: chapter", p.read_text(), re.M)],
    key=lambda p: p.stem
)
total = len(chapters)
sample = []
# 头 10%
sample.extend(chapters[:max(1, total // 10)])
# 中 10% (45%-55%)
mid_start = total * 45 // 100
mid_end   = total * 55 // 100
sample.extend(chapters[mid_start:mid_end])
# 尾 10%
sample.extend(chapters[-max(1, total // 10):])
print(f"Total chapters: {total}, sampled: {len(sample)} ({len(sample)*100//total}%)")
for p in sample:
    print(p)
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
| `misc` | 兜底/未分类 | — | — | — | — |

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
| `algorithm` | 算法/方法 | 机器学习、数学算法（aima 拆自 concept） |
| `model` | 模型 | 统计/ML 模型（aima 拆自 concept） |
| `dataset` | 数据集 | 实验/评测数据集（aima 拆自 concept） |

#### 2-E 生物/地理层（生物、物种、地理）

| type | 含义 | 适用信号 |
|------|------|----------|
| `species` | 物种/品种 | 大量动植物物种需独立页面（ggs）|

#### 2-F 金融/商业层（投资、公司、市场）

| type | 含义 | 适用信号 |
|------|------|----------|
| `metric` | 指标/比率 | 财务/估值指标频繁使用 |
| `strategy` | 策略/法则 | 投资/交易策略需独立建模 |
| `company` | 公司 | 有多家公司实体的投资分析 |
| `index` | 指数/基准 | 市场指数作为引用实体 |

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

### 3-A 可选的类型拆分策略

当某 type 的预估实体量超过 20 且类型内部差异大时，可考虑拆分为多个子 type。以下模式来自实践验证：

**`concept` 拆分模式**（适用于 CS/科技类 wiki）：
- `concept` → `algorithm`（算法/方法，有明确步骤或数学定义）
- `concept` → `model`（模型/架构，有参数或结构描述）
- `concept` → `dataset`（数据集/语料，有规模或来源属性）
- 剩余笼统概念保留为 `concept`

**`algorithm` vs `model` 区分指南**：

| 特征 | `algorithm` | `model` |
|------|-------------|---------|
| 定义 | 有明确步骤/流程的方法 | 有参数/结构的系统 |
| 输入输出 | 输入 → 步骤序列 → 输出 | 参数空间 → 推理 → 预测 |
| 示例 | k-means, Dijkstra, backprop | ResNet, BERT, GMM |
| 可训练性 | 通常无训练参数 | 通常有可学习参数 |

**其他常见拆分候选**：
- `organization` 可拆为 `company`（企业）+ `institution`（机构）
- `event` 可拆为 `story`（叙事性事件）+ `incident`（客观事件）

### 4. 输出 type-survey.md

写入 `logs/butler/type-survey.md`，**必须使用以下表格模板**（不允许自定义格式）：

优先级按三因素矩阵赋值：

| 因素 | 权重 | 说明 |
|------|------|------|
| 估算数量 | 40% | ≥30 = 10分, ≥15 = 7分, ≥5 = 4分, <5 = 1分 |
| 信息密度 | 35% | 每实体可写≥300字 = 10分, ≥100字 = 7分, 仅定义 = 3分 |
| 用户价值 | 25% | 核心理解本书 = 10分, 扩展知识 = 6分, 参考备用 = 2分 |

总分 ≥8 = P1，≥5 = P2，<5 = P3。

```markdown
# Type Survey — {{Wiki Name}}
Date: YYYY-MM-DD
Chapter sampling coverage: N% (M chapters / T total)

## Recommended Type System

| type | label | estimated count | example entities (≥3) | priority |
|------|-------|----------------|------------------------|----------|
| person | Person | ~500 | Jia Baoyu, Lin Daiyu | P1 |
| event | Event | ~200 | Grand Visitation, Family Ruin | P1 |
| ... | ... | ... | ... | ... |
| poem | Poem | ~120 | Ode to Flowers, Good-Bye Song | P2 |

## Excluded Candidates

| type | reason |
|------|--------|
| year | no explicit year-counting system; use `time` instead |

## Schema Template Status

| type | template exists? | location |
|------|-----------------|----------|
| person | ✅ | local/template/person-schema.md |
| event | ✅ | local/template/event-schema.md |
| algorithm | ✗ | — |
| ... | ✅ / ✗ | local/template/<type>-schema.md |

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

- [ ] `logs/butler/type-survey.md` 已生成，包含推荐 type 表（含 priority）、排除说明、Schema Template Status 三节
- [ ] 每个推荐 type 有至少 3 个典型示例实体
- [ ] 建模必要性筛选已执行（轮 2），<5 个实体的 type 不在推荐列表中
- [ ] `types.js` 已更新，新 type 可在前端正常显示类型标签
- [ ] Schema Template Status 节已填写（标记哪些 type 已有 schema 模板）
- [ ] Cross-Project Reference 表已检查，新类型已记录到本 spec 的 2-A~2-F 参考表
- [ ] 优先级按三因素矩阵赋值，每个 P1 类型有 ≥5 个候选实体

## 产出物

| 文件 | 内容 |
|------|------|
| `logs/butler/type-survey.md` | 主报告：推荐类型体系 + 对比参考 |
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
- **本书特有 type 谨慎落地**：如 `dream`、`idiom`、`recipe` 等，先在 `logs/butler/type-survey.md` 记录，提 RFC 后再正式接入。
- **cross-project 共性积累**：每个新 wiki 的 type-survey 完成后，应对比上表，将未收录的通用模式反馈到本 spec（2-A 至 2-D 表格扩充）。
