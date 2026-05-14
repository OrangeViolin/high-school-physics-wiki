# Wiki 项目宪法

> 本文档记录所有 Wiki 项目通用的不可违背约定。
> 各 Wiki 项目不复制本文件，通过 `MEMEX_ROOT` 引用共享的原始文件。
> 各项目在 `CLAUDE.md`（入口）、`LAW.md`（本地法律）中补充项目特定规范。

---

## 零、多 Wiki 共享架构

### 0.1 MEMEX_ROOT 约定

所有 Wiki 项目将 memex 仓库作为共享代码源，通过 `~/memex` 引用（本机 symlink 指向实际位置）。

每个 Wiki 项目根目录下不复制共享代码，只保留独有内容与本地配置。

### 0.2 通用目录约定

```
wiki-root/
├── publish.sh               # 发布脚本：打包资源 → docs/wiki/
├── .claude/                  # Claude 配置
│   ├── settings.json         # 本 wiki 权限设置
│   ├── commands/             # 斜杠命令（symlink 或本地）
│   └── skills/               # symlinks → $MEMEX_ROOT/.claude/skills/
├── corpus/                   # 原文语料（只读，不可修改）
├── docs/                     # 发布网站（git submodule，对应 GitHub Pages 仓库）
│   └── wiki/                 # publish.sh 的目标目录
│       ├── pages/            # 构建好的页面
│       ├── history/          # 页面修订历史
│       ├── pages.json        # 注册表
│       ├── pages.lite.json   # 精简注册表
│       ├── js/
│       │   └── local/        # local/config/ → minify → *.min.js
│       └── index.html        # 引用 CDN: memex@vX.Y.Z/memex.min.js + memex-plugins.min.js
├── ref/                      # 项目参考文档（工作流、规范、架构说明等）
├── logs/                     # 运行日志
│   ├── butler/               # butler 日志、队列
│   └── build/                # 页面建立过程记录
├── data/                     # 中间数据（句子库、索引等）
├── private/                  # 本地数据（gitignored）
├── tmp/                      # 临时数据
├── local/                    # 本地定制（均为 git 跟踪）
│   ├── atomic/               # 本 wiki 扩展的原子动作
│   ├── config/               # 插件本地设定（→ publish → docs/wiki/js/local/*.min.js）
│   ├── script/               # 本 wiki 特有的脚本
│   ├── skills/               # 本 wiki 扩展的 skills
│   └── memory/               # 本 wiki 积累的知识（Claude memory）
├── README.md                 # 项目说明
├── CHANGELOG.md              # 变更日志
├── .gitignore                # git 忽略规则
├── CLAUDE.md                 # 入口文件，说明如何载入所有其他内容
└── LAW.md                    # 宪法之下的本地法律，不可违背
```

### 0.3 Skills 不复制

所有 skills 集中存放在 `$MEMEX_ROOT/.claude/skills/`，各 wiki 通过 symlink 引用：

```bash
ln -s ../memex/.claude/skills/butler   .claude/skills/butler
ln -s ../memex/.claude/skills/enrich   .claude/skills/enrich
ln -s ../memex/.claude/skills/wiki     .claude/skills/wiki
# ... 各 wiki 选择性链接所需 skills
```

本 wiki 扩展的 skills 放在 `local/skills/`，由 CLAUDE.md 显式加载。

### 0.4 法律文件层级

| 文件 | 位置 | 说明 |
|------|------|------|
| `CONSTITUTION.md` | memex 根目录 | 全局宪法，不可违背 |
| `LAW.md` | wiki 根目录 | 宪法之下的本地法律 |
| `CLAUDE.md` | wiki 根目录 | 入口文件，说明如何载入所有内容 |

`CLAUDE.md` 是 Claude 进入项目时首先读取的入口文件，必须说明：
- `MEMEX_ROOT` 位置
- 引用了哪些共享 skills
- 本 wiki 特定规范（PN 映射、页面类型等）

### 0.5 Wiki 引擎版本与 CDN 分发

Wiki 引擎 JS 代码在发布时合并为两个文件，上传 CDN 供所有 wiki 共享：

- `memex@vX.Y.Z/memex.min.js` — 核心引擎（core, renderer, router, parser 等）
- `memex@vX.Y.Z/memex-plugins.min.js` — 插件集合

本地配置从 `local/config/` 编译后发布到 `docs/wiki/js/local/*.min.js`，每个 wiki 独立。

---

## 一、核心铁律（绝对禁止，无一例外）

### 1.1 Append-Only 原则

**编辑已有页面时，严禁删除或覆盖已有内容，只能追加。**

细则：
- 目标节不存在 → 可新建追加
- 目标字段为空 → 可填入新值
- 目标节已存在 → 必须保留原有内容，禁止覆盖
- 用"更完整"的新数据"替换"旧数据 → 绝对禁止

血泪教训：史记 wiki（2026-04-24）用新内容替换 136 个页面的原文引文节，丢失全部精心编写的内容；红楼梦 wiki（2026-04-28）enrich 操作覆盖 13 个页面的已有章节。

### 1.2 Git 安全操作铁律

以下命令**不得以任何理由执行**：

```bash
❌ git commit（除非用户明确要求）
❌ git add -A / git add . / git add --all
❌ git push --force / git push -f
❌ git reset --hard
❌ git checkout -- <file> / git restore <file>（会覆盖工作区）
❌ git checkout <commit> -- <file>（会覆盖工作区文件）
```

恢复旧版内容的正确替代方案：
```bash
✅ git diff <commit> -- <file>   # 查看差异
✅ git show <commit>:<file>      # 查看旧版，手动编辑修复
✅ git stash + 征求用户同意
```

血泪教训：史记 wiki（2026-04-01/02）两次擅自 `git checkout` 恢复文件，第二次丢失 64 个章节的 PN 修复和人名修复，用户极度愤怒。

### 1.3 原文只读

- `corpus/` 下的原文文本禁止任何修改
- 由导入脚本生成的章节页面（如 `第???章.md`）禁止手工编辑

### 1.4 禁止捏造

- 所有事实陈述必须有原文依据
- 每条引文必须标注 PN 编号
- 不确定时写「（待考证）」，禁止伪造 PN

---

## 二、页面编辑工具链

**禁止直接用 Write/Edit 工具写页面文件。所有页面操作必须通过脚本。**

每个 wiki 使用 `$MEMEX_ROOT` 下的共享脚本（保证 revision 历史完整性）：

```bash
# 新建页面（从任意 wiki 目录执行）
python3 "$MEMEX_ROOT/wiki/scripts/add_page.py" SLUG - \
  --summary "新增：SLUG" --author butler << 'EOF'
[完整页面内容]
EOF

# 编辑页面（--enrich 自动检查旧版所有 ## 节在新版中保留）
python3 "$MEMEX_ROOT/wiki/scripts/edit_page.py" SLUG - \
  --summary "更新：SLUG" --author butler --enrich << 'EOF'
[完整新内容，必须保留旧版所有 ## 节]
EOF
```

原因：直接写文件绕过自动 revision 记录，`recent.lite.jsonl` 和 `history/<page>.jsonl` 将缺失条目。

**正确 enrich 示例**（旧节必须完整保留，新内容追加在后）：

```markdown
## 性格
（旧有内容，一字不动保留）

## 原文引用        ← 旧有节，保留
（旧有引文，保留）

## 生平年表        ← 新增节，追加在最后
（新写内容）
```

---

## 三、PN（段落号）引注系统

### 3.1 PN 格式

```
（CCC-PPP）
 │    └─ 章内自然段序号，001 起，三位零填充
 └────── 章节标识（见下方说明）
```

**章节标识（CCC）规则**：
- 正文章节：三位数字零填充，如 `001`–`294`
- 章节数超过 999 时，使用四位数字，如 `1001`
- 特殊章节（前言、附录、序等）：可使用非纯数字标识，如 `P01`、`APP`
- 无法按自然结构分段的书（诗集、碎片文本等）：使用六位随机字母+数字 ID，如 `a3fK9m`；在不引起混淆的情况下，可用前三位或前四位缩写引用，如 `a3f`

具体章节标识映射在各项目 CLAUDE.md 中定义。

### 3.2 使用规则

**行内引注**（实体页，句末，全角括号）：
```markdown
图灵在 1950 年提出了著名的"图灵测试"（001-017）。
```

**章节页段落标注**（段首，半角方括号）：
```markdown
[001-017]图灵在 1950 年提出了著名的"图灵测试"……
```

**blockquote 引文**（引文末另起一行写 PN）：
```markdown
> 我建议我们 1956 年夏天在新罕布什尔州汉诺威的达特茅斯学院进行一次……
>
> （001-023）
```

**PN 范围格式**（"至"必须在括号外）：
```
✓ 正确：（001-015）至（001-018）
✗ 错误：（001-015至001-018）
```

**多个 PN 并列时，每个 PN 独立一对括号**：
```
✓ 正确：（001-038）（003-001）
✗ 错误：（001-038，003-001）
```

血泪教训：麦卡锡词条（2026-05-10）写出 `（001-038，003-001）` 这种括号内逗号分隔的格式，pn-citation 插件只能识别独立括号，合并写法导致两个 PN 都无法跳转。

**表格内 PN 列格式与行内引注完全相同**（全角括号，禁止裸写编号）：
```
✓ 正确：| 1948 | 发表《通信的数学理论》 | （001-054） |
✗ 错误：| 1948 | 发表《通信的数学理论》 | 001-054 |
```

血泪教训：香农词条（2026-05-10）生平年表 PN 列写成裸文本 `001-054`，无法触发 pn-citation 插件跳转。

**禁止用 wikilink 替代 PN**：
```
✗ 错误：（[[第一章]]）
✓ 正确：（001-PPP）
```

---

## 四、Wikilink 规范

### 4.1 基本格式

```markdown
[[词条名]]
[[词条名|显示文字]]
```

### 4.2 禁止 wikilink 的位置

- **H1/H2/H3 标题**禁止包含 `[[wikilink]]`
- 章节标题（如 `## 第一章 图灵的思想实验`）也不加链接
- 链接应放在正文或引文中

### 4.3 修辞性描写的链接原则

- 不链接：颜色词、通用修饰语（金丝、八宝等）
- 链接核心名词：具有独立词条的实体
- 禁止把整个修饰短语包成链接

### 4.4 消歧义规则

同名词条：禁止使用无后缀的单字/短名作页面 id，必须加括号后缀：
```
✓ 罗素_(哲学家).md   id: 罗素_(哲学家)
✗ 罗素.md            id: 罗素
```

---

## 五、Frontmatter 规范

```yaml
---
id: 词条名
type: person | concept | event | system | theory | organization | chapter | overview | list
label: 显示名
aliases: [别名1, 别名2]
tags: [标签]
description: 一句话描述
era: 年代（如 1950s）
field: 领域
affiliation: 所属机构
nationality: 国籍
born: 出生年
died: 逝世年
featured: true
---
```

**description 字段引号规则**：description 值内含引号（`"` 或 `'`）时，必须用另一种引号包裹整个值：

```yaml
✓ 正确：description: '达特茅斯会议组织者，"人工智能"命名推广者'
✗ 错误：description: "达特茅斯会议组织者，"人工智能"命名推广者"
```

血泪教训：麦卡锡词条（2026-05-10）description 外层双引号内含 `"人工智能"`，YAML 解析失败，整个 frontmatter 无法读取，infobox 不显示。

---

## 六、Git Commit 规范

- **禁止自动 commit**：只在用户明确要求，或使用 `/wiki` skill 时执行（`/wiki` skill 已获授权可自动 commit + push）
- **只显式暂存**：`git add <具体路径>`，禁止 `git add -A`
- **消息格式**：首行 ≤50 字，说明做了什么

```
wiki: 更新词条「图灵」「达特茅斯会议」

- 图灵：补充原文引用（001-017）
- 达特茅斯会议：新增 event 词条
```

---

## 七、JS/CSS 修改安全规范

每次修改 JS 文件后必须执行语法检查：

```bash
MEMEX_ROOT="$MEMEX_ROOT"  # 或设为 ../memex
node --check "$MEMEX_ROOT/wiki/public/js/renderer.js"
node --check "$MEMEX_ROOT/wiki/public/js/router.js"
```

常见高发故障：
- 多余/缺少 `}` `)` → 整个 app 不加载
- 注释块未闭合 `/**` → `*/` → 部分功能失效
- CSS 选择器未闭合 `{` → 样式全部错乱

---

## 八、写作风格禁令

### 8.1 禁止滥用破折号 / 禁止链式文风

**严禁以 `——` 作为万能句间连接符。** 使用规则：

- **遇到"说明/结果/转折"→ 优先用句号**
- **遇到"引出冒号内容"→ 用 `：`**
- **遇到"并列关系"→ 用逗号或分号**
- **遇到"补充修饰"→ 用逗号**
- **prose 层不允许任何 `——`**，包括修辞性插入：一律改为冒号或括号

**❌ 严禁万能破折号链式文风（AI 生成腔）**：

> X 是一种重要技术——它能够处理大规模数据——同时保持高效运算——并在多个领域广泛应用——对AI发展产生了深远影响。

这种"A——B——C——D"无限串联必须拆为独立句子。enrich 操作生成的散文须逐段检查此问题。

血泪教训：红楼梦 wiki（2026-05-08）批量修复 11 个页面，每页 5–12 处 `——` 被滥用为句读。

### 8.2 禁止巨型段落

**一个段落只讲一个子话题，段落超过 5–6 句时必须拆分。** 拆分原则：
- 每段有独立的中心论点
- 论证、举例、总结可各占一段
- 并列的多个子话题（A / B / C）各自独立成段

---

## 九、引文格式规范

blockquote 引文的完整格式：

```markdown
> 完整引用句子，保持原文标点。
>
> （NNN-PPP）
```

超过 100 字的长引文，在引号结束后插入空行分段：
```markdown
> 第一句话，「引用开始，……很长很长的内容，
>
> 续行内容」（NNN-PPP）
```

---

## 十、页面质量等级

| 等级 | 显示徽章 | 含义 |
|------|---------|------|
| stub | （无）| 存根，仅基本信息 |
| basic | （无）| 基础，含 1–2 个 `##` 节 |
| standard | 标准 | 完整内容 + PN 引注 + 引文 |
| featured | 精品 | 深度 + 交叉链接 + 原文详注 |
| premium | 旗舰 | 完整知识图谱集成，最高质量 |

---

## 十一、本地开发

```bash
# 本地预览（从任意 wiki 目录执行）
bash "$MEMEX_ROOT/wiki/wiki.sh"

# 构建注册表
python3 "$MEMEX_ROOT/wiki/scripts/build_registry.py" docs/wiki/pages \
  --out docs/wiki/pages.json \
  --out-lite docs/wiki/pages.lite.json

# 发布到 docs/wiki/
bash publish.sh
git add site
git commit -m "wiki: 发布"
git push
```

---

---

## 十二、插件 i18n 规范

所有共享引擎插件（`wiki/public/plugins/` 及 `wiki/public/js/`）必须遵守以下 i18n 约定，确保英文 wiki 不会出现中文界面字符串。

### 12.1 字符串资源

- **所有** UI 文字必须通过 `core.t(key)` 获取，**禁止**在插件 JS 里硬编码任何语言的 UI 字符串。
- 每个新 key 必须同时在 `plugins/i18n/strings.js` 的 `zh` 和 `en` 两个对象中添加。
- 字符串 key 命名约定：`<插件前缀>_<含义>`，例如 `diff_title`、`want_submitting`。

```js
// ✅ 正确
const t = k => core.t?.(k) ?? k;
btn.textContent = t('want_button');

// ❌ 禁止
btn.textContent = '⭐ 想要此页面';
```

### 12.2 传递 core / t 给辅助函数

插件中的辅助函数如果生成 HTML，必须接收 `t`（或 `core`）作为参数，不能依赖模块级全局变量。

```js
// ✅ 正确：t 作为参数传入
function buildFilterBar(labels, pinyinInitial, t) { ... }

// ❌ 禁止：在 init() 外部访问 core（模块级闭包除外）
let _core;
export default { init(core) { _core = core; } };
```

**注意先后顺序**：`const t = k => core.t?.(k) ?? k;` 必须在所有使用 `t` 的语句之前声明（`const` 存在时间死区，`use before declaration` 是静默 bug）。

### 12.3 无法插值的字符串

`strings.js` 不支持插值（占位符）。对于含变量的字符串，在插件内用 `core.lang` 条件判断：

```js
// 两种语言格式差异较大时
const countText = core.lang === 'en'
  ? `${n} page${n !== 1 ? 's' : ''}`
  : `共 ${n} 个页面`;

// BCE 年份
const yr = core.lang === 'en' ? `${n} BCE` : `公元前 ${n} 年`;
```

### 12.4 排序 locale

列表排序使用 `core.lang` 决定 locale，不硬写 `'zh'`：

```js
const locale = core.lang === 'en' ? 'en' : 'zh';
entries.sort((a, b) => a.label.localeCompare(b.label, locale));
```

### 12.5 document.title

所有 `document.title` 赋值必须使用 `core.siteName`，禁止硬编码 wiki 名称：

```js
// ✅ 正确
document.title = `${label} · ${core.siteName}`;

// ❌ 禁止
document.title = `${label} · 人工智能简史 Wiki`;
```

### 12.6 插件清单双语 (plugins.json)

`wiki/public/plugins.json` 中每个插件条目必须同时提供：

| 字段 | 说明 |
|------|------|
| `name` | 中文名称 |
| `name_en` | 英文名称 |
| `description` | 中文描述（一句话） |
| `description_en` | 英文描述（一句话） |

`special.js` 的 `renderSpecialPlugins` 和 `renderSpecialAll` 根据 `core.lang` 自动选择正确字段。新增插件时必须同时填写四个字段。

### 12.7 特殊页面描述 (SPECIAL_PAGES)

`wiki/public/js/special.js` 中 `SPECIAL_PAGES` 数组每项需包含 `desc`（中文）和 `desc_en`（英文）两个字段。

### 12.8 检查清单

新增插件时，合并前必须确认：

- [ ] 无硬编码中文 / 英文 UI 字符串（`grep "[一-鿿]" index.js` 只应出现注释）
- [ ] 所有 `document.title` 使用 `core.siteName`
- [ ] 所有 `document.getElementById('crumb')` 文字来自 `t()`
- [ ] `strings.js` 新增所有用到的 key（中英双语）
- [ ] `plugins.json` 填写 `name_en` / `description_en`

*本文档适用于所有 Wiki 项目。各 Wiki 项目通过 `$MEMEX_ROOT` 引用本文件，本地补充见各项目的 `LAW.md` 和 `CLAUDE.md`。*
