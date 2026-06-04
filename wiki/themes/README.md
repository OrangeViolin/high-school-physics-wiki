# Themes 目录

memex wiki 主题系统。共 100 个主题，覆盖暗色/亮色/中性色/中国风等多种风格。

## 文件结构

```
themes/
├── README.md          本文档
├── metadata.json      主题元数据（id, name, slug, 色板等）
├── preview.html       主题预览页（浏览器打开可查看所有主题配色）
├── 01-deep-sea-cyan.css
├── 02-midnight-cobalt.css
├── ...
└── 99-ivory-cream.css
```

## 主题覆盖机制

每个主题是一个独立的 CSS 文件，结构与 base.css/home.css 中的选择器一一对应。主题 CSS 覆盖 `base.css` 和 `home.css` 中的全部硬编码颜色，包括：

| § | 选择器/区域 | base.css/home.css 中的用途 |
|---|-------------|--------------------------|
| 1 | `:root` | CSS 变量：`--fg` `--bg` `--accent` `--border` 等 |
| 2 | `.hero-*` | 首页英雄区、搜索框、FTS 高亮 |
| 3 | `.k-*` | 首页知识面板 |
| 4 | `.book-card` `.*bc-*` | 首页书卡区 |
| 5 | `article h2/h3` `code` `table` `blockquote` `.seealso-block` | 文章正文排版 |
| 6 | `.diff-*` | 版本差异视图 |
| 7 | `.featured-card` | 精选卡片 |
| 8 | `.entity-*` `.tag-*` | 9 种实体类型强调色 |
| 9 | `.badge-*` | 质量徽章（premium/featured/standard/basic/stub） |
| 10 | `.rc-*` | 近期更改增减指示 |
| 11 | `.reading-progress` | 阅读进度条 |
| 12 | `.src-*` | 源代码视图 |
| 13 | `::-webkit-scrollbar` | 滚动条配色 |
| 14 | `::selection` | 选中文本配色 |

## 使用方式

将选中的主题文件内容**完整复制**到 `wiki/public/local/local.css`：

```bash
# 例如使用 Wikipedia 经典主题
cat wiki/themes/18-wikipedia-classic.css > wiki/public/local/local.css
```

`local.css` 在 `main.css` 之后动态加载（由 `index.html` 和 `search.html` 的动态 `<script>` 注入），因此其规则覆盖 base.css 和 home.css 中的默认值。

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
| blue | 01 深海蓝青 · 02 午夜钴蓝 · 03 墨夜青金 · 51 默认蓝 |
| violet | 04 紫罗兰夜 · 05 Dracula 经典 · 06 Tokyo Night · 54 板岩玫瑰 |
| green | 07 翡翠林夜 · 08 墨松夜 · 53 翡翠 Bloomberg |
| warm | 09 深夜阅读·墨棕 · 10 墨夜书斋 · 11 敦煌夜话 · 17 玫瑰夜曲 · 52 琥珀金 |
| neutral | 12 GitHub Dark · 13 One Dark · 14 Nord Dark · 15 碳灰极简 · 16 石板蓝灰 |

### 纸质 (paper)

| 分类 | 方案 |
|------|------|
| paper | 55 纸质书亮色 |

### 新中式 (new-chinese)

| 分类 | 方案 |
|------|------|
| new-chinese | 56 青花瓷韵 · 57 金陵烟雨 · 58 浮光雅室 · 59 檀香书阁 · 60 瓷白青韵 |

### 现代高对比 (modern-high-contrast)

| 分类 | 方案 |
|------|------|
| modern | 61 高对比亮色 · 62 高对比暗色 · 63 极昼读写 · 64 夜空护眼

## 推荐昼夜配对

| Wiki 类型 | 亮色 | 暗色 |
|-----------|------|------|
| 主索引站 | 19 Vector 2022 | 12 GitHub Dark |
| 史记 | 31 宣纸古籍 | 09 深夜阅读·墨棕 |
| 红楼梦 | 33 朱砂雅韵 | 10 墨夜书斋 |
| 通鉴 | 34 黛蓝水墨 | 02 午夜钴蓝 |
| 三体 | 22 Vercel Geist | 06 Tokyo Night |
| 学术考据 | 39 学术论文 | 14 Nord Dark |
| 博物自然 | 46 森林绿意 | 07 翡翠林夜 |
| 敦煌艺术 | 35 敦煌石窟 | 11 敦煌夜话 |
| 代码技术 | 21 GitHub Light | 13 One Dark |

## 内容分类标签

每个主题通过 `metadata.json` 中的 `tags` 字段标记其适合的 Wiki 内容类型。共 14 种标签：

| 标签 | 适合的 Wiki 内容 |
|------|----------------|
| 技术 | 技术文档、代码、API、SaaS、开发者 |
| 历史 | 史书、古籍、通鉴、史记、左传、古典学 |
| 文学 | 诗词、小说、散文、红楼梦、明清文学 |
| 学术 | 论文、考据、哲学、神学、社科 |
| 自然 | 博物、植物、地理、气候、海洋 |
| 艺术文化 | 敦煌、佛教、丝路、茶艺、绘画、美学 |
| 金融 | 金融数据、商业、经济、量化分析 |
| 设计 | 现代设计、极简、UI/UX |
| 科幻 | 三体、近未来、科幻 |
| 阅读 | 长篇阅读、纸质书、护眼、夜读 |
| 笔记 | 个人知识库、笔记、极客 |
| 生活 | 饮食、品鉴、生活方式 |
| 宗教 | 宗教、禅 |
| 通用 | 通用百科、维基镜像、索引站 |

## 在线预览

浏览器打开 `preview.html` 可查看全部 100 个主题的配色色板。支持按模式（暗/亮）和内容分类标签筛选，点击卡片可预览主题应用到页面的实际效果。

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
    "fg": "#3a2e1f",
    "muted": "#6b5a3e",
    "accent": "#8b3a3a",
    "border": "#c9b88a"
  }
}
```

## jq 筛选

```bash
# 所有暗色方案
jq '.[] | select(.mode == "dark")' metadata.json

# 所有中式方案
jq '.[] | select(.category == "light-chinese")' metadata.json

# 列出所有方案名
jq -r '.[] | "\(.id) \(.name)"' metadata.json
```

## 新建主题

1. 在 `metadata.json` 中添加条目（参考现有格式）
2. 创建 `<编号>-<slug>.css`，按上述 14 个章节覆盖全部选择器
3. 编号使用下一个可用序号
4. 建议从现有主题复制后全局替换颜色值

## 拓展调色板（56–99）

主题 56–99 在原有风格分类基础上拓展了更多配色方案：

| 编号范围 | 风格倾向 |
|---------|---------|
| 56–75 | 暗色系变体：深红/琥珀/紫/靛蓝/墨绿/金属灰/黑曜石/酒红/锈铁/珊瑚/李紫/橄榄等 |
| 76–85 | 亮色花卉与暖调：樱花/蜜桃/珊瑚/玫瑰/腮红/阳光黄/蜜金/奶油 |
| 86–99 | 清新浅色与中性：天蓝/冰蓝/海沫/薄荷/鼠尾/丁香/薰衣草/陶土/砂岩/香草/板岩/瓷白/玫瑰尘/沙漠/象牙
