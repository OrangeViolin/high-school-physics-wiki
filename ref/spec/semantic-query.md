# 语义查询块规范

> 定义 `::: query` 块的完整语法、过滤参数、显示模式及配置要点。
> 实现：`wiki/public/plugins/semantic-query/`，依赖 `semantic-block` 插件。

---

## 1. 架构

```
semantic-block（先执行）
  onBeforeRender → 将 ::: query 块替换为占位符
  onAfterRender  → 展开其他块（infobox / image / seealso 等）

semantic-query（后执行）
  onAfterRender  → 将 query 占位符展开为渲染结果
```

**必须同时启用两个插件，且 `semantic-block` 排在 `semantic-query` 之前。**

---

## 2. 基本语法

````markdown
（前面必须空一行）

::: query
参数名: 值
参数名: [值1, 值2]
:::
````

### 两条硬性要求

| 要求 | 原因 |
|------|------|
| `::: query` 前**必须空行** | 无空行时 markdown-it 将其与上文渲染到同一 `<p>`，占位符正则无法匹配 |
| `:::` 与 `query` 之间**必须有空格** | 无空格时（`:::query`）解析正则匹配失败，块静默不渲染 |

#### 空行要求详解

**错误写法**（`::: query` 前无空行）：

```markdown
**标题：**
::: query
type: person
display: count
:::
```

markdown-it 将 `**标题：**` 和 `::: query` 渲染到同一个 `<p>`：

```html
<p><strong>标题：</strong>
占位符</p>
```

占位符替换正则要求 `<p>` 单独开头，因此匹配失败、查询块不渲染。

**正确写法**（加一个空行）：

```markdown
**标题：**

::: query
type: person
display: count
:::
```

---

## 3. 过滤参数

### 3.1 精确匹配

任意 frontmatter 字段名均可作为过滤键：

```
type: person
nationality: 美国
affiliation: MIT
quality: standard
```

### 3.2 多值匹配

```
type_any: [person, organization]    type 为任一给定值
tags_any: [深度学习, 认知科学]       tags 包含任一给定值
tags_not: [数学]                     tags 不包含任何给定值
```

`tags` 单值写法（精确包含某标签）：

```
tags: AI
```

### 3.3 非空过滤

```
affiliation: NOT NULL    affiliation 字段非空
                         （null / undefined / 空数组 / 空字符串均视为"空"）
```

### 3.4 范围过滤

字段名加 `_min` / `_max` 后缀：

```
total_refs_min: 10
total_refs_max: 100
birth_year_min: 1900
```

### 3.5 布尔值

```
featured: true
```

### 3.6 逻辑模式

```
union: true    多条件改为 OR 关系（默认 AND）
```

---

## 4. 显示参数

| 参数 | 可选值 | 默认值 | 说明 |
|------|--------|--------|------|
| `display` | `count` / `list` / `table` / `group_by` | `list` | 输出格式 |
| `title` | 字符串 | 无 | 结果上方标题 |
| `sort` | 字段名 | `label` | 排序字段 |
| `order` | `asc` / `desc` | `asc` | 排序方向 |
| `limit` | 正整数 | `200` | 最大返回条数 |
| `fields` | 字段名数组 | — | `table` 模式的列（必填） |
| `field_labels` | 字段→标签映射 | — | 自定义列名 |
| `computed` | 表达式映射 | — | 计算列（支持四则运算） |

---

## 5. 四种 display 模式

### 5.1 count — 仅显示条数

```
::: query
type: person
featured: true
display: count
title: 精选人物数量
:::
```

渲染为：

```html
<div class="query-title">精选人物数量</div>
<div class="query-count">12 条结果</div>
```

### 5.2 list — 无序列表

```
::: query
type: concept
tags: 机器学习
display: list
sort: label
limit: 20
title: 机器学习概念
:::
```

渲染为可点击链接的 `<ul>` 列表。

### 5.3 table — 表格

```
::: query
type: person
display: table
fields: [label, nationality, affiliation, total_refs]
field_labels:
  label: 姓名
  nationality: 国籍
  affiliation: 机构
  total_refs: 引用数
sort: total_refs
order: desc
limit: 30
:::
```

#### 链接字段

`father`、`mother`、`spouse`、`children`、`affiliation` 等关联字段的值自动渲染为 wikilink。schema 中定义的关系字段在 `init()` 时动态加入。

#### computed 计算列

表达式中变量名为页面字段名，支持四则运算：

```
::: query
type: person
display: table
fields: [label, score, score_x2]
computed:
  score_x2: score * 2
field_labels:
  score_x2: 双倍得分
:::
```

### 5.4 group_by — 分组统计

按某字段分组，交叉统计另一字段各值的出现次数：

```
::: query
display: group_by
group: nationality
count_of: type
type_any: [person, organization]
normalizer: nationality
order: desc
limit: 10
title: 各国学者与机构分布
:::
```

#### group_by 专用参数

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `group` | `nationality` | 分组字段 |
| `count_of` | `type` | 统计字段 |
| `normalizer` | `default` | 分组键归一化函数名 |
| `order` | `desc` | 按分组总计数排序 |
| `limit` | 无 | 限制显示的分组数 |

#### normalizer

| 名称 | 行为 |
|------|------|
| `default` | 原样输出 |
| `nationality` | 拆分多国籍（`/`、`、`、`, `），去括号注释，归一化后缀（`X裔Y`→`Y`、`X人`→`X`） |
| 自定义 | 在 `local/config/semantic-query.js` 的 `NORMALIZERS` 导出中注册 |

---

## 6. 本地配置

文件：`local/config/semantic-query.js`

```js
export const QUERY_FIELD_LABELS = {
  label: '名称', type: '类型', tags: '标签',
};

export const QUERY_TYPE_LABELS = {
  person: '人物', concept: '概念', event: '事件',
};

export const NORMALIZERS = {
  myNorm: (val) => val.toLowerCase(),
};

// 数据源（默认 pages.json）
export const KB_URL = '/wiki/pages.json';
```

---

## 7. 常见错误

| 症状 | 原因 | 修复 |
|------|------|------|
| 块渲染为原始文字 | `:::query`（无空格） | 改为 `::: query` |
| 块内容不渲染，显示占位符 | `::: query` 前无空行 | 在上文与 `::: query` 之间加一个空行 |
| 查询结果为空 | `type_any` 里的值与 pages.json 中 type 不一致（大小写或中英文） | 对照 pages.json 检查 type 值 |
| `computed` 字段显示 NaN | 依赖字段值为字符串而非数字 | 确认该字段在 frontmatter 里是数值类型 |
| 插件不渲染任何内容 | `semantic-query` 排在 `semantic-block` 前 | 调整插件加载顺序 |

---

## 8. 与其他系统的关系

| 系统 | 关系 |
|------|------|
| **semantic-block** | 前置依赖；负责 `:::` 块的识别与占位符替换 |
| **pages.json** | 数据源；所有过滤均基于 pages.json 中的 frontmatter 字段 |
| **semantic-wikilink `[[rel::target]]`** | 正交；`data-rel` 属性目前**不可**在 query 中过滤 |
| **backlinks** | 独立；query 结果不影响 backlinks 索引 |

---

## 9. 测试

```bash
npx vitest run wiki/public/plugins/semantic-query/semantic-query.test.js
```

测试覆盖：`cleanNationality`（37 个用例）、`executeQuery`（20 个用例）、`renderQueryBlock`（27 个用例）。

---

## 参考来源

- `wiki/public/plugins/semantic-query/README.md`
- `wiki/public/plugins/semantic-block/README.md`
- honglou `docs/wiki/pages/（荣国府分桶）/荣国府.md`（group_by 实际用例）
