# 高中物理 Wiki — 本地法律

> 宪法（`$MEMEX_ROOT/CONSTITUTION.md`）优先。本文件是宪法之下的项目特定补充规范（法源体系 L3）。
> 如有冲突，宪法优先。

---

## 一、项目基本参数

| 参数 | 值 |
|------|-----|
| Wiki 名称 | 高中物理 Wiki |
| WIKI_LANG | zh |
| 本地端口 | 2019 |
| GitHub remote | https://github.com/OrangeViolin/high-school-physics-wiki.git |
| 发布方案 | GitHub Pages（gh-pages 分支部署） |
| 服务器域名 | orangeviolin.github.io/high-school-physics-wiki |

本地预览：`bash wiki/wiki.sh`，访问 `http://localhost:2019`。

---

## 二、语料声明

- `corpus/physics/`：人教版普通高中教科书·物理（2019版）6册 OCR 提取正文，**只读，不可修改**。
- corpus 纳入版本控制（public-domain 模式）：OCR 提取的文字内容全部跟踪。
- **版权排除**：`corpus/raw/**` 已排除于 git 之外（见 .gitignore），PDF 原始文件属于版权材料。
- 引用语料时只记录位置（章节、段落号），不复制大段原文到页面。

| 文件/目录 | 内容 | 文件数 | 备注 |
|-----------|------|--------|------|
| corpus/physics/b1-*.md | 必修第一册 OCR 章节 | 3 | Ch1,Ch3,Ch4 |
| corpus/physics/b2-*.md | 必修第二册 OCR 章节 | 2 | Ch6,Ch7 |
| corpus/physics/b3-*.md | 必修第三册 OCR 章节 | 1 | Ch9 |
| corpus/physics/x1-*.md | 选择性必修第一册 OCR 章节 | 1 | Ch2 |
| corpus/physics/x2-*.md | 选择性必修第二册 OCR 章节 | 1 | Ch1 |
| corpus/physics/x3-*.md | 选择性必修第三册 OCR 章节 | 1 | Ch4 |

---

## 三、PN（段落编号）映射规则

**两段 PN（standard 方案）**：
```
PN = NNN-PPP
NNN = {章号:03d}         章号，纯数字 (001–030)
PPP = {段号:03d}         段号，纯数字 (001–999)
pn_prefix = NNN           每章 frontmatter 存此值
```

**括号格式**（`WIKI_LANG=zh`）：

| 场景 | 格式 | 示例 |
|------|------|------|
| 章节页段首标注 | `[NNN-PPP]` | `[001-007]正文` |
| 实体页行内引注 | 全角 `（NNN-PPP）` | `上下文（001-007）` |

### PN 章号映射

| 范围 | 册次 | 章节 |
|------|------|------|
| 001–004 | 必修第一册 | 序言 + Ch1–4 |
| 005–008 | 必修第二册 | Ch5–8 |
| 009–013 | 必修第三册 | Ch9–13 |
| 014–017 | 选择性必修第一册 | Ch1–4 |
| 018–022 | 选择性必修第二册 | Ch1–5 |
| 023–027 | 选择性必修第三册 | Ch1–5 |

---

## 四、页面类型

| type | 含义 | 示例 |
|------|------|------|
| `index` | 索引/总览页 | 教材索引、公式索引 |
| `chapter` | 章页面 | 第一章 运动的描述 |
| `concept` | 概念页 | 牛顿第二定律 |
| `concept-index` | 概念索引 | 力学概念索引 |
| `concept-deep` | 深度概念解析 | 动能定理深度解析 |
| `formula-index` | 公式速查 | 运动学公式 |
| `experiment` | 实验页 | 探究加速度与力、质量的关系 |
| `examples` | 例题集 | 力学经典例题集 |
| `methodology` | 方法论 | 解题方法总纲 |
| `chapter` | 原文章节页（从语料切分） | b1-ch01-yundong |

---

## 五、Frontmatter 规范

```yaml
---
title: 页标题
type: 页面类型（见上表）
book: B1/B2/B3/X1/X2/X3（教材册次，如有）
chapter: 章号（如有）
domain: mechanics/electromagnetism/thermodynamics/optics/modern-physics
---
```

---

## 六、Wikilink 规范

- 格式：`[[path/to/page|显示文本]]`
- 跨册链接使用相对路径：`[[../b1-bixiu1/ch01-yundong-miaoshu/index|运动的描述]]`
- 书内链接：`[[ch02-yunbiansu/index|下一章]]`
- 索引回链：`[[../lixue|力学概念索引]]`
