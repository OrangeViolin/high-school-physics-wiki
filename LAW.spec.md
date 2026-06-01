# {{Wiki 名称}} — 本地法律

> 宪法（`$MEMEX_ROOT/CONSTITUTION.md`）优先。本文件是宪法之下的项目特定补充规范（法源体系 L3）。
> 如有冲突，宪法优先。

---

## 一、项目基本参数

| 参数 | 值 |
|------|-----|
| Wiki 名称 | {{Wiki 名称}} |
| WIKI_LANG | {{zh/en}} |
| 本地端口 | {{端口号，建议用项目成书/奠基年份}} |
| GitHub remote | {{https://github.com/baojie/xxx.git}} |
| 发布方案 | {{Droplet/GitHub Pages/其他}} |
| 服务器域名 | {{xxx.memify.wiki}}（若有） |

本地预览：`bash wiki/wiki.sh`，访问 `http://localhost:{{端口}}`。

---

## 二、语料声明

- `{{corpus 路径}}`：{{语料描述}}，**只读，不可修改**。
- corpus 是否纳入版本控制由 BIRTH 0-B 选择：
  - **public-domain 模式**：全文跟踪，按 Phase 3 默认提交规则
  - **copyrighted 模式**：`corpus/raw/**` 已排除于 git 之外（见 .gitignore 和 BIRTH 0-B 决策记录），下方表格中标注排除理由
- 引用语料时只记录位置（章节、段落号），不复制大段原文到页面。

<!--
语料文件清单表：若为结构化数据库（如 sqlite），替换为数据库说明。
-->
| 文件/目录 | 内容 | 文件数 | 备注 |
|-----------|------|--------|------|
| {{路径}} | {{内容说明}} | {{N}} | {{备注}} |

---

## 三、PN（段落编号）映射规则

> PN 格式规范来源：`ref/spec/data-pn.md`。

### 格式定义

<!-- 选择以下一种，删除另一种 -->

**两段 PN（standard 方案）**：
```
PN = NNN-PPP
NNN = {章号:03d}         章号，纯数字 (001–999)
PPP = {段号:03d}         段号，纯数字 (001–999)
pn_prefix = NNN           每章 frontmatter 存此值
```

**三段 PN（volume 方案）**：
```
PN = VVV-NNN-PPP
VVV = {卷号}              卷号，1–4 个字母/数字（见下方卷号映射表）
NNN = {章号:03d}         章号，纯数字
PPP = {段号:03d}         段号，纯数字
pn_prefix = VVV-NNN       每章 frontmatter 存此值；跨卷范围内必须唯一
```

> **VVV 约束**：长度 1–4 字符（正则 `[A-Za-z0-9]{1,4}`），如 `1`/`2`、`V1`/`V2`、`GEN`/`2CO`、`BPLI`、`2024`。
> **pn_prefix 唯一性**：双卷各自的「卷一第 1 章」与「卷二第 1 章」必须有不同的 `pn_prefix`（例如 `1-001` vs `2-001`），否则 `build_fts_index.py` 与 `build_sentence_index.py` 会跨卷碰撞。

### 括号格式

<!-- 选择以下一种，删除另一种 -->

**`WIKI_LANG=zh`**：

| 场景 | 格式 | 示例 |
|------|------|------|
| 章节页段首标注 | `[NNN-PPP]` | `[001-007]正文` |
| 实体页行内引注 | 全角 `（NNN-PPP）` | `上下文（001-007）` |

**`WIKI_LANG=en`**：

| 场景 | 格式 | 示例 |
|------|------|------|
| 章节页段首标注 | `[NNN-PPP]` | `[001-007]The Turing test...` |
| 实体页行内引注 | 半角 `(NNN-PPP)` | `Turing proposed the test. (001-007)` |

### NNN 分配表

| NNN<!-- 三段 PN 加 /VVV-NNN 列 --> | page_id | 类型 | 说明 |
|------|---------|------|------|
| {{NNN}} | {{page_id}} | chapter | {{说明}} |
| ... | ... | ... | ... |

完整映射见 `ref/chapter-order.md`。

<!--
三段 PN 方案的卷号映射表（仅 volume 方案需要，standard 方案删除此节）：
### 卷号约定

| 卷号 | 含义 | 说明 |
|------|------|------|
| {{VVV}} | {{卷名}} | {{说明}} |
-->

### 规则

1. PN 格式为 **两段 `NNN-PPP`** 或 **三段 `VVV-NNN-PPP`**（按上述选择）。
2. 各章独立计数，PPP 从 `001` 起，PN 一经分配不得变更。
3. 禁止使用 `PRE`、`APP`、`REF`、`IDX` 等非本章约定格式的代码。

---

## 四、页面类型

本 wiki 使用以下页面类型：

<!-- 类型表——根据 wiki 实际需要增删行 -->
| 类型 | 说明 | 示例 |
|------|------|------|
| `chapter` | 原文章节页（从语料切分）| {{示例}} |
| `concept` | 核心概念/理论 | {{示例}} |
| `person` | 人物 | {{示例}} |
| `event` | 事件 | {{示例}} |
| `overview` | 综述/导引页（wiki 编辑者手工创建）| {{示例}} |
| `list` | 列表页 | {{示例}} |
| {{其他类型}} | {{说明}} | {{示例}} |

> ⚠️ 所有从语料切分的页面均使用 `type: chapter`；禁止使用 `document` 等不兼容类型。
> `type: overview` 仅用于 wiki 编辑者手工创建的综述/导引页。

---

## 五、页面 slug 命名规范

页面 slug（文件名、`id` 字段）的格式依 `WIKI_LANG` 而定，**不得混用**。

<!-- 选择以下一种，删除另一种 -->

**`WIKI_LANG=zh`**：slug **必须使用汉字**。

| 规则 | 说明 |
|------|------|
| ✅ 汉字 slug | `粮食生产`、`贾雷德·戴蒙德` |
| ❌ 拼音 slug | `liangshi-shengchan`、`jialeide-daimengde` — 禁止 |
| ❌ 英文 slug | `food-production` — 禁止 |
| ❌ 拼音首字母 | `lssc` — 禁止 |

**`WIKI_LANG=en`**：slug **必须使用英文小写 + 连字符**（kebab-case）。

| 规则 | 说明 |
|------|------|
| ✅ 英文 kebab | `food-production`、`alan-turing` |
| ❌ 汉字 slug | `粮食生产` — 禁止 |
| ❌ 混合格式 | `food-生产` — 禁止 |
| ❌ 大写/下划线 | `Food_Production` — 禁止 |

**例外**：`overview` 类型的系统页面（`About`、`目录` 等）由 memex 框架定义，不受此约束。

**理由**：slug 与 wikilink 解析、文件路径一致，避免双轨并存导致的 alias 冲突和重复页面。

---

## 六、Corpus 只读声明

任何 skill、脚本、Claude 操作，均**禁止修改** `corpus/` 目录下的任何文件。
如需标注，写入 `data/` 目录，不得回写 corpus。

**例外**：BIRTH.md Phase 3（语料准备与校对）期间允许向 `corpus/` 写入。
Phase 3 最后一次提交后恢复只读，后续阶段（Phase 4 起）不再写入。

---

## 七、提交门控

- 直接 `git commit` 被 deny 拦截
- 授权提交须走：`bash wiki/scripts/wiki_commit.sh`
- Skill 提交须走：`bash wiki/scripts/skill_commit.sh`

---

<!--
以下为可选项。新建 wiki 时按需保留、删除或调整编号。
删除不使用的节后，记得重排后续章节编号（可选 → 可不再编号，保留原有编号体系即可）。
-->

---

## 八、Frontmatter 书写规范（可选）

**YAML 值含冒号或引号时必须加单引号**，否则 `build_registry.py` 的 YAML 解析失败，
整个 frontmatter 被丢弃，导致 `type` 变成 `"unknown"`、`aliases` 变成 `[]`。

```yaml
# ❌ 错误：description 值含冒号
description: A knowledge base from "AI: A Modern Approach" by Russell.

# ✅ 正确：用单引号包裹含冒号或双引号的值
description: 'A knowledge base from "AI: A Modern Approach" by Russell.'
```

受影响字段：`description`、`label`（含特殊字符时）、任何自由文本字段。

---

## 九、Wikilink 书写规范（可选）

Wikilink 应优先使用 **label 形式**，而非 slug 形式：

```markdown
✅ [[Label Name]]            ← label 形式，人类可读
❌ [[label-name]]            ← slug 形式，仅在无对应 label 时使用
```

章节页使用 id（含大写和连字符）可接受：

```markdown
✅ [[Chapter-1]]    ✅ [[Chapter-28]]
```

---

## 十、Label 唯一性约束（可选）

每个词条的 `label` 在本 wiki 内必须唯一。`build_registry.py` 将 label 写入 `alias_index`，
若两个词条共享同一 label，后者会覆盖前者，导致链接解析错误。

- 新建词条前先搜索现有 label 确认无重名
- 若确实存在同名概念，用更具体的 label 区分
- `aliases` 字段同样受此约束：alias 不得与任何其他词条的 label 或 alias 冲突

---

## 十一、日志格式规范（可选）

### 文件命名

`{YYYY-MM-DD}-R{轮次}-{gene}-{type}-{摘要}.md`

例：`2026-05-26-R128-NEW1-new-pages.md`

### 标准结构

每轮 gene-express 日志必须包含以下 frontmatter 字段：

| 字段 | 必填 | 说明 |
|------|------|------|
| `round` | ✅ | 轮次号 |
| `date` | ✅ | 日期 YYYY-MM-DD |
| `phase` | ✅ | Phase 编号 |
| `gene` | ✅ | gene 枚举值 |
| `pages` | ✅ | 涉及页面 slug 列表 |
| `result` | ✅ | accept/reject/defer |

**内容章节：**
1. `## 执行摘要`
2. `## 页面处理记录` — 表格
3. `## EXIT-GATE 检查`
4. `## 遗留问题`

---

<!--
== 以下为 WIKI_LANG=en 专属可选项 ==
-->

## 十二、标签约定（可选，仅 `WIKI_LANG=en` 时适用）

标签（`tags:` 字段）**一律使用英文**：

- 领域标签：`search`、`planning`、`learning`、`nlp`、`reasoning` 等
- 时代标签：`1950s`、`1960s`、…、`2020s`
- 性质标签：`algorithm`、`model`、`history`、`application` 等

---

<!--
== 以下为双语 wiki 专属可选项 ==
-->

## 十三、双语内容处理约定（可选，仅含中英双语内容时适用）

- Wiki 页面以**中文为主**，英文原文作为引用块保留
- 不逐段翻译，以主题/概念提炼为主
- 英文原文引用格式：`> [{{PN}}] Original English text here.`
- 专业术语保留英文并加括号标注：`护城河（Moat）`

---

*本文档适用于 {{Wiki 名称}} 项目，受 `$MEMEX_ROOT/CONSTITUTION.md` 约束。*
