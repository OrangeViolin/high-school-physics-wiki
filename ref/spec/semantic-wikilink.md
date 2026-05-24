# 语义 Wikilink 规范

> 定义 `[[relation::target]]` 语义链接语法：格式规则、渲染行为、关系命名约定、使用场景与限制。
> 最早在 honglou（红楼梦）实验，目前在 honglou、ai-history 的 wikilink.js 中实现。

---

## 1. 语法

### 1.1 完整格式

```
[[relation::target]]
[[relation::target|显示文字]]
```

| 部分 | 说明 |
|------|------|
| `relation` | 关系类型名称，描述"当前页"与"target"之间的关系（见 §3） |
| `target` | 目标页面 id（与普通 wikilink 相同） |
| `显示文字` | 可选；省略时显示 target 的 label |

### 1.2 与普通 wikilink 的对比

```markdown
[[袭人]]                    普通链接，无关系属性
[[袭人|人物]]               普通链接，自定义显示
[[大丫鬟::袭人]]            语义链接，relation="大丫鬟"
[[大丫鬟::袭人|袭人姐姐]]  语义链接，自定义显示
```

### 1.3 解析规则

- `::` 是分隔符，`relation` 取 `::` 左侧，`target` 取右侧
- `relation` 中不得包含 `[`, `]`, `|`, `:` 字符
- `target` 中不得包含 `[`, `]`, `|` 字符
- 解析顺序：**语义链接优先于普通链接**（防止 `::` 被普通规则吞掉）
- 正则：`/\[\[([^\[\]|:]+?)::([^\[\]|]+?)(?:\|([^\[\]]+?))?\]\]/g`

---

## 2. 渲染行为

### 2.1 链接已解析时

```html
<a class="wikilink resolved semantic"
   href="#target-id"
   data-rel="relation">显示文字</a>
```

- class 加 `semantic`（可用 CSS 区分样式，如下划线颜色）
- `data-rel` 记录关系类型，供 JS 读取做关系图谱等处理

### 2.2 链接未解析（断链）时

```html
<a class="wikilink broken semantic"
   href="#target"
   data-target="target"
   data-rel="relation"
   title="未解析: target">显示文字</a>
```

断链行为与普通 wikilink 相同，允许先写后建页（broken-link 接受）。

### 2.3 自链（target = 当前页）时

```html
<a class="wikilink self semantic" ...>显示文字</a>
```

---

## 3. 关系命名约定

### 3.1 基本原则

- 用**名词短语**描述关系类型，不用动词（写 `父亲` 而非 `是父亲`）
- 关系名从当前页（主体）出发描述对 target（客体）的关系
- 尽量简短（≤8 字），与 `[[target]]` 合读时语义完整

### 3.2 常见关系类型参考

**人物关系**（适用于 person 类型页面）

| 关系名 | 含义 |
|--------|------|
| `父亲` / `母亲` | 亲生父母 |
| `子女` | 亲生子女 |
| `配偶` | 夫妻关系 |
| `兄弟` / `姐妹` | 兄弟姐妹 |
| `师父` / `弟子` | 师承关系 |
| `上级` / `下属` | 职务隶属 |
| `好友` / `对手` | 人际关系 |

**从属/成员关系**（适用于 organization/place 类型）

| 关系名 | 含义 |
|--------|------|
| `大丫鬟` / `丫鬟` / `小厮` | 下属角色类型（如 honglou） |
| `成员` | 一般成员 |
| `创始人` | 组织创立者 |
| `所在地` | 机构地址 |

**知识关系**（适用于 concept/event 等）

| 关系名 | 含义 |
|--------|------|
| `前置概念` | 理解本概念需要先掌握的概念 |
| `应用于` | 本概念应用于某领域/系统 |
| `对立概念` | 语义相反或对立的概念 |
| `参见` | 相关但非直接派生 |

### 3.3 命名约定

- 同一 wiki 内同一关系类型**命名必须一致**（如不能混用 `父亲` 和 `爸爸`）
- 建议在 `local/config/relation-types.md` 里维护本 wiki 使用的关系类型清单
- 跨 wiki 时不要求一致（各项目自行维护）

---

## 4. 使用场景

### 4.1 适合用语义 wikilink 的场景

- **结构化列表**：在词条正文列出一组具有相同关系的实体时

  ```markdown
  **侍从**：
  - [[大丫鬟::袭人]]
  - [[大丫鬟::晴雯]]
  - [[小厮::茗烟]]
  ```

- **Infobox 关系字段**：frontmatter 中已有 `father`/`affiliation` 等字段，正文中引用时可用语义链接保持一致

- **关系图谱建设**：有计划用 JS 脚本提取 `data-rel` 做图谱分析时

### 4.2 不适合用语义 wikilink 的场景

- 正文散文中的普通提及——直接用 `[[target]]` 即可，不必强制加关系
- 关系类型不确定或过于宽泛（如 `相关`）——此时用普通 wikilink + `:::seealso` 更合适
- 标题行、代码块、引文行（`>`）——遵循普通 wikilink 的跳过规则

---

## 5. 与其他系统的关系

| 系统 | 关系 |
|------|------|
| **普通 wikilink `[[target]]`** | 语义 wikilink 是超集；普通链接不含 relation，不加 `data-rel` |
| **frontmatter 字段**（`father`, `affiliation` 等） | 正交：frontmatter 用于结构化数据/查询，语义 wikilink 用于正文展示 |
| **`::: query` 块** | 目前 semantic-query 插件不能过滤 `data-rel`（仅查 frontmatter 字段）；如需按关系查询，需扩展插件或用脚本提取 |
| **backlinks** | backlinks 插件不区分语义/普通链接，均计入反向链接 |

---

## 6. 实现状态

| Wiki | wikilink.js 支持 | 实际使用 |
|------|-----------------|---------|
| honglou | ✅ | ✅（怡红院、贾宝玉等页面） |
| ai-history | ✅ | ❌（已实现但暂无页面使用） |
| three-body | 待确认 | ❌ |
| aima | 待确认 | ❌ |
| shiji-kb / tongjian | 待确认 | ❌ |

---

## 7. 限制与待扩展功能

**当前限制**：

- `semantic-query` 插件**无法按 `data-rel` 过滤**查询结果（仅支持 frontmatter 字段）
- 没有全局关系索引（无法回答"谁的关系是 `大丫鬟`"）
- `pages.json` 中不存储关系数据

**潜在扩展方向**（需要 RFC）：

- `build_registry.py` 在构建 `pages.json` 时提取并存储 `relations` 字段
- `semantic-query` 支持 `relation: 大丫鬟` 过滤参数
- 新增 `semantic-graph` 插件，渲染关系图谱

---

## 参考来源

- honglou `docs/wiki/js/wikilink.js`
- honglou `docs/wiki/pages/（分桶子目录）/贾宝玉.md`、`/怡红院.md`
- ai-history `site/wiki/js/wikilink.js`
- honglou `README.md`（§语义推理）
