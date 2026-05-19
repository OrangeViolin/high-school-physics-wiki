---
name: skill-butler-3
description: Butler 页面质量标准——五级评级定义、quality_cap 上限字段、各类型页面图式、质量评估脚本路径
---

# SKILL W3: 页面质量标准

> 质量等级驱动 Butler 的内容生产优先级。本 skill 定义五级评级、各类型页面的标准结构（图式），以及评估脚本的使用方式。

---

## 零、quality_cap — 质量上限字段

页面 frontmatter 可设置 `quality_cap` 字段，声明该页面的**质量天花板**：

```yaml
quality_cap: basic   # 原始语料不足，不需要提升到 standard 以上
```

**Butler 行为**：若页面当前 `quality` 已达到或超过 `quality_cap`，则跳过所有 enrich/RCH/QUO 类任务，不再安排提升。

**适用场景**：
- 语料中该词条出现次数极少（corpus 命中 ≤ 2 次），无法支撑更高等级内容
- 次要人物/配角性事件，stub 或 basic 已足够
- 有意保留为轻量占位页的词条

**不设 quality_cap 时**：Butler 默认目标为 standard，按 W7 质量驱动策略逐步提升。

**可选值**：`stub` / `basic` / `standard` / `featured` / `premium`（缺省 = 无上限）

---

## 一、五级质量评级

### stub — 存根

**定义**：最小化占位页，仅表明词条存在。

**判定条件**（满足任一即为 stub）：
- 正文散文 < 100 字
- 无 h2 节且正文 < 200 字

**典型形态**：
```markdown
---
id: 感知机
type: concept
label: 感知机
description: 由弗兰克·罗森布拉特于1957年提出的单层神经网络模型（005-031）。
quality: stub
---

<!-- stub：待扩写。语料命中：第5章。 -->
```

若语料不足，可加 `quality_cap` 封顶：
```yaml
quality: stub
quality_cap: basic   # 语料仅 2 处命中，不宜继续扩写
```

---

### basic — 基础

**定义**：有基本内容，可以作为参考，但深度不足。

**判定条件**（满足全部）：
- 正文散文 ≥ 100 字
- 至少 1 个 h2 节
- 不满足 standard 条件

**典型指标**：
- 正文 100–300 字
- h2 节 1–2 个
- PN 引注 0–1 条

---

### standard — 标准

**定义**：结构完整、内容充实的合格词条。

**判定条件**（同时满足）：
- 正文散文 ≥ 300 字
- h2 节 ≥ 2 个
- PN 引注 ≥ 2 条
- wikilink ≥ 3 个

---

### featured — 精品

**定义**：内容丰富、有原文引证的高质量词条。

**判定条件**（同时满足）：
- 正文散文 ≥ 600 字
- h2 节 ≥ 3 个
- PN 引注 ≥ 5 条
- blockquote 原文引用 ≥ 1 段
- wikilink ≥ 5 个

---

### premium — 旗舰

**定义**：完整、权威、有学术价值的标杆词条。

**判定条件**（同时满足）：
- 正文散文 ≥ 1200 字
- h2 节 ≥ 5 个
- PN 引注 ≥ 10 条
- blockquote 原文引用 ≥ 3 段
- 有图片（frontmatter `image:` 字段）或有数学公式（KaTeX `$...$`）
- wikilink ≥ 10 个

---

## 二、质量评级速查表

| 等级 | 散文字数 | h2节 | PN引注 | blockquote | wikilink | 图/公式 |
|------|---------|------|--------|-----------|---------|---------|
| stub | < 100 | 0 | 0 | 0 | 任意 | 否 |
| basic | 100–299 | ≥1 | ≤1 | 0 | 任意 | 否 |
| standard | ≥300 | ≥2 | ≥2 | 0 | ≥3 | 否 |
| featured | ≥600 | ≥3 | ≥5 | ≥1 | ≥5 | 否 |
| premium | ≥1200 | ≥5 | ≥10 | ≥3 | ≥10 | 是 |

---

## 三、各类型页面图式

### person — 人物页

```markdown
---
id: 约翰·麦卡锡
type: person
label: 约翰·麦卡锡
aliases: [John McCarthy, 麦卡锡]
description: 美国计算机科学家，人工智能概念的命名者，LISP语言的发明人（001-012）。
era: 1950s
field: 人工智能，形式推理
affiliation: 斯坦福大学，MIT
nationality: 美国
born: 1927
died: 2011
tags: [人物, 人工智能先驱, 达特茅斯会议]
quality: standard
# quality_cap: basic   # 可选：语料不足时设置上限，Butler 不再安排提升任务
---

## 生平简介

[100-200字，来自语料，附PN引注]

## 主要贡献

[150-250字，列举具体贡献，每条附PN或章节引注]

## 在AI史中的地位

[100-150字，评价性内容，来自语料原文或有直接依据]

## 主要著作与成果

- 《……》（年份）（NNN-PPP）
- LISP 语言（1958）（001-034）

## 相关词条

[[达特茅斯会议]] [[LISP]] [[人工智能]] [[马文·明斯基]]
```

---

### concept — 概念/技术页

```markdown
---
id: 反向传播
type: concept
label: 反向传播
aliases: [backpropagation, BP算法, 误差反向传播]
description: 训练多层神经网络的核心算法，通过链式法则将输出误差逐层向前传播（005-089）。
era: 1980s
field: 神经网络，机器学习
tags: [概念, 神经网络, 深度学习]
quality: standard
---

## 定义与背景

[定义来源于语料，附PN；历史背景100字]

## 历史发展

[时间线形式或叙述形式，多处PN引注]

## 技术细节

[算法原理，如有公式用KaTeX：$\delta^l = (W^{l+1})^T \delta^{l+1} \odot \sigma'(z^l)$]

## 应用与影响

[对AI发展的影响，引用语料评价]

## 相关词条

[[神经网络]] [[深度学习]] [[梯度下降]] [[感知机]] [[杰弗里·辛顿]]
```

---

### event — 事件页

```markdown
---
id: 达特茅斯会议
type: event
label: 达特茅斯会议
aliases: [Dartmouth Conference, 达特茅斯夏季研讨会]
description: 1956年夏在达特茅斯学院举行的研讨会，人工智能作为独立学科的诞生时刻（001-023）。
era: 1950s
field: 人工智能史
tags: [事件, 人工智能起源, 1956]
quality: standard
---

## 时间与背景

[会议时间、地点、组织背景，附PN]

## 经过

[主要议程和讨论，来自语料，多处PN引注]

## 参与者

主要参与者：[[约翰·麦卡锡]]、[[马文·明斯基]]、[[克劳德·香农]]……

## 影响与意义

[对AI领域的奠基意义，引用语料评价]

> 原文引语（如有）……
>
> （001-025）

## 相关词条

[[约翰·麦卡锡]] [[人工智能]] [[马文·明斯基]] [[克劳德·香农]]
```

---

### system — 系统/程序页

```markdown
---
id: AlphaGo
type: system
label: AlphaGo
aliases: [阿尔法围棋, AlphaGo Zero]
description: DeepMind开发的围棋人工智能程序，2016年击败世界冠军李世石（007-045）。
era: 2010s
field: 强化学习，深度学习
affiliation: DeepMind
tags: [系统, 围棋, 强化学习, DeepMind]
quality: standard
---

## 概述

[系统简介，开发背景，附PN]

## 技术原理

[核心技术：蒙特卡罗树搜索 + 深度神经网络，附PN；如有公式用KaTeX]

## 历史地位

[在AI史中的意义，引用语料评价，blockquote原文]

## 相关词条

[[DeepMind]] [[强化学习]] [[深度学习]] [[围棋]] [[李世石]]
```

---

### theory — 理论页

```markdown
---
id: 图灵测试
type: theory
label: 图灵测试
aliases: [Turing Test, 模仿游戏, imitation game]
description: 艾伦·图灵1950年提出的判断机器是否具有智能的行为测试标准（001-017）。
era: 1950s
field: 人工智能，哲学
tags: [理论, 图灵, 智能测试]
quality: standard
---

## 提出背景

[1950年图灵论文背景，附PN]

## 核心内容

[测试定义与规则，来自语料，多处PN引注]

## 数学表述（如有）

[可选，适合有形式化定义的理论]

> 图灵原文引语……
>
> （001-018）

## 影响与争议

[对AI哲学的影响，反对意见（中文屋等），附PN]

## 相关词条

[[艾伦·图灵]] [[人工智能]] [[中文屋论证]] [[约翰·塞尔]] [[智能]]
```

---

### organization — 机构/实验室页

```markdown
---
id: DeepMind
type: organization
label: DeepMind
aliases: [谷歌DeepMind, Google DeepMind]
description: 英国人工智能研究公司，2010年创立，2014年被谷歌收购，以AlphaGo闻名（007-041）。
era: 2010s
field: 人工智能研究
tags: [机构, 深度学习, 强化学习]
quality: standard
---

## 简介

[成立背景、创始人、发展历程，附PN]

## 代表人物

- [[德米斯·哈萨比斯]]（联合创始人）
- [[大卫·西尔弗]]（AlphaGo首席研究员）

## 主要贡献

[按时间线列举重要成果，每条附PN]

## 相关词条

[[AlphaGo]] [[强化学习]] [[深度学习]] [[谷歌]] [[德米斯·哈萨比斯]]
```

---

## 四、类型特化要求

不同类型页面对"完整"的定义不同，以下是各类型各等级的特化标准：

### person（人物）

| 等级 | 特化要求 |
|------|----------|
| stub | description 含身份标识（如"美国计算机科学家，人工智能先驱"）|
| basic | 身份/机构的基本交代 |
| standard | 简历节 + 主要贡献 ≥ 2 条 + PN ≥ 2 |
| featured | 生平简介 + 主要贡献（≥ 3 项）+ 在AI史中的地位 + PN ≥ 3 跨 2 章 |
| premium | 生平 + 主要贡献 + 评价（他人观点 ≥ 2 处）+ 学术传承 + 跨章 ≥ 3 + PN ≥ 6 + 引文块 ≥ 3 |

### concept（概念/技术）

| 等级 | 特化要求 |
|------|----------|
| stub | 一句话定义 + 所属领域 |
| basic | 定义（≥ 150 字）+ 出现背景 |
| standard | 定义 + 历史发展 + 技术细节或应用 + PN ≥ 2 |
| featured | 定义 + 发展史 + 技术细节 + 影响与评价 + PN ≥ 4 跨 2 章 |
| premium | 全上 + 争议与局限 + 与相关概念的比较 + PN ≥ 8 + 引文块 ≥ 3 |

### event（事件）

| 等级 | 特化要求 |
|------|----------|
| stub | 一句话交代事件时间和主体 |
| basic | 经过 ≥ 200 字 + 1 处 PN |
| standard | 经过 + 参与方 + 背景 + PN ≥ 2 |
| featured | 经过 + 参与方 + 前因后果 + 在AI史中的意义 + PN ≥ 4 |
| premium | 全上 + 多方视角 + 长远影响 + 争议 + PN ≥ 6 + 引文块 ≥ 2 |

### system（系统/程序）

| 等级 | 特化要求 |
|------|----------|
| stub | 一句话说明是什么系统、谁开发 |
| basic | 开发背景 + 主要功能 + 1 处 PN |
| standard | 概述 + 技术原理 + 历史地位 + PN ≥ 2 |
| featured | 概述 + 原理 + 历史地位 + 竞赛/对比结果 + PN ≥ 4 |
| premium | 全上 + 技术细节（公式可选）+ 后续影响 + 评价 + PN ≥ 6 + 引文块 ≥ 2 |

### theory（理论）

| 等级 | 特化要求 |
|------|----------|
| stub | 一句话说明提出者和核心主张 |
| basic | 核心内容 ≥ 200 字 + 提出背景 |
| standard | 内容 + 形式化（如有）+ 支持与反对 + PN ≥ 2 |
| featured | 内容 + 形式化 + 主要争议 + 对AI发展的影响 + PN ≥ 4 |
| premium | 全上 + 不同学派观点 + 历史演变 + PN ≥ 6 + 引文块 ≥ 2 |

### organization（机构/实验室）

| 等级 | 特化要求 |
|------|----------|
| stub | 一句话说明机构性质和所在地 |
| basic | 创立时间/人/背景 + 研究方向 |
| standard | 简介 + 代表人物 + 主要贡献 + PN ≥ 2 |
| featured | 简介 + 人物 + 贡献（时间线）+ 在AI史中的地位 + PN ≥ 4 |
| premium | 全上 + 学术传统/流派 + 对后来机构的影响 + PN ≥ 6 + 引文块 ≥ 2 |

---

## 五、质量自评检查清单

Butler 每次 NEW1/RCH1/RCH2/QUO 类基因执行后，按此清单自评：

```
□ frontmatter 完整（id / type / label / description / tags）
□ description 来自语料，含PN引注
□ h2节数 ≥ 要求等级
□ 正文散文字数 ≥ 要求等级
□ PN引注数 ≥ 要求等级（每条事实后有PN）
□ blockquote格式正确（最后一行为PN）
□ wikilink数量 ≥ 要求等级
□ 无捏造事实（所有事实可在corpus_search.py中验证）
□ 无覆盖原有内容（git diff 无删除行）
□ 末尾有"## 相关词条"节
```

---

## 六、质量评估脚本

**脚本路径**：`wiki/scripts/butler/compute_quality.py`

**用法**：

```bash
# 评估单个页面（dry-run，只输出不写入）
python3 wiki/scripts/butler/compute_quality.py --dry-run 词条名

# 评估所有页面并写回 frontmatter
python3 wiki/scripts/butler/compute_quality.py

# 输出汇总报告
python3 wiki/scripts/butler/compute_quality.py --report

# 允许降级（默认只升级）
python3 wiki/scripts/butler/compute_quality.py --allow-downgrade
```

**输出示例**：

```
质量分布：
  旗舰 █ 1
  精品 ████ 4
  标准 ████████████ 12
  基础 ████████████████████ 20
  存根 ████████████████████████████ 28

  [存根] 弗兰克·罗森布拉特  (score=8)
  [基础] 感知机  (score=23)
  [标准] 神经网络  (score=41)
  [精品] 反向传播  (score=67)
  [旗舰] 艾伦·图灵  (score=89)
```

**PN 正则**（脚本内，同时匹配全角/半角括号，兼容 zh/en wiki）：

```python
RE_PN = re.compile(r'[（(]\d{3,4}-\d{3,4}[）)]')
```

匹配示例：`（001-023）`、`（123-001）`、`（033-1000）`、`(001-023)`

---

## 七、质量驱动的任务选取策略

Butler 根据当前质量分布调整工作重心（见 W1 第七节）：

| featured+standard 占比 | 工作重心 |
|------------------------|---------|
| < 10% | 深度优先：60% enrich（RCH1/RCH2），40% create（NEW1/LNK1）|
| 10%–30% | 均衡：50% enrich，50% create |
| > 30% | 广度优先：20% enrich，80% create |

**选取 enrich 目标时，跳过已达 quality_cap 的页面。**

**PN 覆盖率**不足时（带PN页面 < 50%），优先安排 QUO2-add-pn-citations：

```bash
# 检查PN覆盖率
python3 -c "
from pathlib import Path
import re
pages = list(Path('docs/wiki/pages').glob('*.md'))
pn_re = re.compile(r'[（(]\d{3,4}-\d{3,4}[）)]')
has_pn = sum(1 for p in pages if pn_re.search(p.read_text(encoding='utf-8')))
print(f'PN覆盖率: {has_pn}/{len(pages)} = {has_pn/len(pages)*100:.1f}%')
"
```

---

## 相关 Skill

- [W0 管家总则](SKILL_W0_Butler管家总则.md)
- [W2 基因](SKILL_W2_Butler基因.md)
- [W1 探索队列](SKILL_W1_Butler探索队列.md)
