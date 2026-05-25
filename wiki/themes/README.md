# Memify Wiki 配色方案集 · 50 套

为 memify.wiki 多 wiki 平台准备的完整配色方案。每个方案覆盖了你 14 个 CSS 文件中的所有配色元素，包括：

- `:root` CSS 变量（13 个）
- 首页 Hero 区（搜索框、FTS 高亮、模式开关）
- 首页 Knowledge 面板
- 首页书卡
- 文章正文（h2/h3/code/table/blockquote/seealso）
- Diff 对比（行级 + 字符级）
- 实体卡片 + 9 种类型强调色
- 5 级质量徽章
- 近期更改、阅读进度条、源代码视图

## 文件结构

```
.
├── README.md          本文档
├── metadata.json      所有方案的结构化元数据（用于程序化选择/筛选）
└── themes/            50 个 CSS 文件
    ├── 01-deep-sea-cyan.css
    ├── 02-midnight-cobalt.css
    ├── ...
    └── 50-ocean-deep-blue.css
```

## 用法

把目标方案重命名为 `local.css`，或在 HTML 里在 `base.css` 之后引入：

```html
<link rel="stylesheet" href="base.css">
<link rel="stylesheet" href="themes/31-xuan-paper-classic.css">
```

每个文件的开头注释包含完整元数据（适用场景、配对方案等）。

## 风格分类速查

### 亮色 (light)

| 分类 | 方案 |
|------|------|
| classic | 18 Wikipedia 经典 · 19 Vector 2022 · 20 Britannica 古典 |
| tech | 21 GitHub Light · 22 Vercel Geist · 23 Linear · 24 Tailwind Slate · 25 Stripe Docs · 26 GitLab |
| modern | 27 Notion · 28 Apple HIG · 29 Material You · 30 Mintlify |
| chinese | 31 宣纸古籍 · 32 青瓷淡雅 · 33 朱砂雅韵 · 34 黛蓝水墨 · 35 敦煌石窟 · 36 竹简素净 · 37 墨韵宋瓷 · 38 绢帛轻黄 |
| academic | 39 学术论文 · 40 剑桥蓝皮 · 41 牛津暗红 |
| cool | 42 Solarized Light · 43 Gruvbox Light · 44 Nord Light · 45 冰岛雾 |
| nature | 46 森林绿意 · 47 日落暖橙 · 48 咖啡奶油 · 49 薰衣草 · 50 海洋深蓝 |

### 暗色 (dark)

| 分类 | 方案 |
|------|------|
| blue | 01 深海蓝青 · 02 午夜钴蓝 · 03 墨夜青金 |
| violet | 04 紫罗兰夜 · 05 Dracula 经典 · 06 Tokyo Night |
| green | 07 翡翠林夜 · 08 墨松夜 |
| warm | 09 深夜阅读·墨棕 · 10 墨夜书斋 · 11 敦煌夜话 · 17 玫瑰夜曲 |
| neutral | 12 GitHub Dark · 13 One Dark · 14 Nord Dark · 15 碳灰极简 · 16 石板蓝灰 |

## 推荐配对（昼/夜）

| Wiki 子站 | 亮色 | 暗色 |
|-----------|------|------|
| 主索引站 | 19 Vector 2022 | 12 GitHub Dark |
| 史记 | 31 宣纸古籍 | 09 深夜阅读·墨棕 |
| 红楼梦 | 33 朱砂雅韵 | 10 墨夜书斋 |
| 通鉴 | 34 黛蓝水墨 | 02 午夜钴蓝 |
| 三体 | 22 Vercel Geist | 06 Tokyo Night |
| 学术考据 | 39 学术论文 | 14 Nord Dark |
| 博物自然 | 46 森林绿意 | 07 翡翠林夜 |
| 敦煌艺术 | 35 敦煌石窟 | 11 敦煌夜话 |

## metadata.json 字段说明

```json
{
  "id": 31,
  "name": "宣纸古籍",
  "slug": "xuan-paper-classic",
  "filename": "31-xuan-paper-classic.css",
  "category": "light-chinese",
  "mode": "light",
  "mood": "宣纸、古籍、温润",
  "best_for": "史记、左传、古籍点校类 wiki（首推）",
  "pair_with": "#9 深夜阅读·墨棕",
  "preview": {
    "bg": "#f5f0e1",
    "box": "#ebe3cf",
    "nav": "#e0d5b8",
    "fg": "#3a2e1f",
    "muted": "#6b5a3e",
    "accent": "#8b3a3a",
    "link": "#8b3a3a",
    "link_broken": "#a02020",
    "border": "#c9b88a"
  }
}
```

可以用 `jq` 快速筛选：

```bash
# 所有暗色方案
jq '.[] | select(.mode == "dark")' metadata.json

# 所有中式方案
jq '.[] | select(.category == "light-chinese")' metadata.json

# 列出所有方案名
jq -r '.[] | "\(.id) \(.name)"' metadata.json
```

## 自定义/扩展

如需进一步调整：

- **类型色**：每套方案的 9 种类型色（person/concept/event/...）都从主 accent 派生，保持同色系。如果你不需要这么多类型色（比如只有 5 种），多出来的会被忽略，不影响效果。
- **徽章色**：暗色方案的徽章已经调成暗背景 + 亮文字，亮色方案保留了 base 风格。
- **Diff 颜色**：每套都做了与主色协调的校准。

---

50 套全部点校过 CSS 变量的命名与 base.css 严格对应，可以直接替换 `local.css` 使用。
