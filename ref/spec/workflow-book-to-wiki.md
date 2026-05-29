# 从一本书到 Wiki：完整建设工作流

> 基于 ai-history（《人工智能简史》）、honglou（《红楼梦》）、shiji-kb（《史记》）三个项目的实践总结。
> 适用于任何以单一书籍或语料为源的 Wiki 建设项目。

---

## 总览

```
阶段 0  准备       ── 获取书稿，fork 框架，配置占位符
阶段 1  语料处理   ── PDF→MD，校对，分配 PN，构建章节页
阶段 2  项目配置   ── 填写 CLAUDE.md / butler config / local.css
阶段 3  冷启动     ── 手工建 10-20 个核心词条，首次发布
阶段 4  Butler 循环 ── 自动发现→创建→富化→内务，永续运转
阶段 5  质量提升   ── enrich 升档，精品页建设，破折号清零
阶段 6  发布维护   ── GitHub Pages，定期 /wiki，覆盖率追踪
```

每个阶段有明确的完成标准（DoD），满足后再进入下一阶段。

---

## 阶段 0：准备

### 0.1 获取书稿

| 书稿格式 | 推荐工具 | 说明 |
|---------|---------|------|
| PDF（有文字层） | `ppx` + `pdf2txt` | ppx 生成结构化 MD，pdf2txt 提供文字基准用于校对 |
| PDF（扫描版/图像） | OCR 工具 → 人工校对 | 质量差，需大量人工干预 |
| EPUB | `epub2txt` / 直接解压 | 质量最好，格式最规整 |
| TXT | 直接使用 | 需人工添加章节标题和段落结构 |

书稿存入 `corpus/raw/`，**只读，不修改原件**。

### 0.2 Fork 框架

```bash
cp -r /path/to/memex /path/to/my-wiki
cd /path/to/my-wiki
git init
git remote add origin https://github.com/USER/my-wiki.git
```

### 0.3 填写配置占位符

按 `ref/spec/framework.md §5` 的配置清单，逐一填写：

| 文件 | 必填内容 |
|------|---------|
| `CLAUDE.md` | 项目名、书名、PN 范围、页面类型列表 |
| `skills/gene/local/_context.md` | 项目根路径、PN 格式、质量标准脚本路径 |
| `skills/butler/local/config.md` | 项目根路径、corpus 文件路径 |
| `wiki/public/index.html` | `<title>` 和书名 meta |
| `wiki/public/local/local.css` | 解注释颜色变量，填入主题色 |

**DoD 0**：`bash wiki/wiki.sh` 能启动，浏览器打开显示空 Wiki 首页。

---

## 阶段 1：语料处理

这是整个项目的基础，质量决定后续一切。

### 1.1 PDF → Markdown

**推荐双路径**（以 PDF 为例）：

```
原始 PDF
  ├─ ppx → 结构化 MD（主路径，含图片提取）
  └─ pdf2txt → TXT（辅助，用于文字基准对照）
```

ppx 生成的 MD 常见问题：
- 中文形近字 OCR 错误（重灾区：讠氵纟女）
- 页眉页脚混入正文
- 脚注缺失（只保留正文的 ① 标记）
- 标题层级扁平化（全部变成 `##`）
- 图片质量低（300-500px 级别）
- 代码/缩进格式丢失

**人工校对优先级**：严重错误（章节截断、外部文字插入）> 中等错误（水印、续表标注）> 轻微错误（格式不统一）

### 1.2 语料校对流程

```bash
# 第一轮：全文 Lint，按严重程度分类报告
# 第二轮：逐章修复（优先处理严重和中等）
# 第三轮：对照 pdf2txt TXT 验证中文文字
```

校对完成后，最终语料保存为 `corpus/raw/<书名>.md`（或 `.txt`）。

**识别连续非空行（行内换行）**：PDF 排版导致单段落被物理断行，需合并：
- 相邻两行无空行间隔 → 同一段落
- 例外：`>`、`!`、`#`、`|` 开头的行不自动合并
- 合并后检查英文单词边界（`andIts` → `and Its`）

### 1.3 分配 PN 编号

PN（段落编号）是 Wiki 引注体系的基础，格式：`NNN-PPP`（章节-段落，各三位零填充）。

```bash
# 构建句子索引（同时生成 PN）
python3 wiki/scripts/build_sentence_index.py

# 输出：wiki/data/sentence_index/NNN.jsonl（每章一个文件）
```

PN 分配规则（详见 `ref/spec/pn-operation.md`）：
- 独立文本段落：每段一个 PN
- `:::image` 图片块：每张一个 PN
- `:::table` 表格块：每个一个 PN
- 标题行、引用块、图片说明：**不分配 PN**

**章节编号范围**：在 `CLAUDE.md` 中定义（如 `P01-P03` 前言，`001-016` 正文）。

### 1.4 构建章节页

```bash
python3 wiki/scripts/build_chapter_pages.py
# 为每章生成 docs/wiki/pages/（对应分桶）/第NNN章.md
```

章节页是 **只读参考页**，不由 butler 编辑，供语料搜索和 PN 核查使用。

**DoD 1**：
- `corpus/raw/<书名>.md` 校对完成，无严重错误
- `wiki/data/sentence_index/` 下每章有 `.jsonl` 文件
- `docs/wiki/pages/（对应分桶）/第NNN章.md` 已生成
- `python3 wiki/scripts/butler/corpus_search.py "关键词"` 能返回结果

---

## 阶段 2：项目配置精调

### 2.1 确定实体类型

阅读书稿 10–15%，识别高频实体类型。几乎所有项目都需要：
- `person`（人物）
- `concept`（概念/技术）
- `event`（事件）

根据书稿补充：
- 小说类：`character`、`place`、`object`、`chapter`（回目）
- 历史类：`organization`、`dynasty`、`battle`
- 技术类：`system`、`algorithm`、`theory`

**原则**：初期 3-5 个类型足够，类型通过 W5 反思和 W9 图式反思演化，不要一开始过度设计。

### 2.2 配置 Frontmatter 字段

在 `CLAUDE.md` 中定义本项目的 frontmatter 模板，在 `wiki/templates/page.md` 中建立对应模板。

### 2.3 local.css 主题

在 `wiki/public/local/local.css` 的 Section 1 解注释颜色变量，填入项目主题色。
按需启用 Section 2（页面类型边框）和 Section 6（list 页标题链接）。

### 2.4 Butler 实例配置

在 `skills/butler/local/config.md` 中定义 Butler 实例角色（建议 4-5 个）：

```
Explorer   ── --focus discover（扫描语料，发现新词条）
Creator    ── --focus create（批量创建 stub）
Enricher   ── --focus enrich（质量升档）
Housekeeper── --focus housekeeping（内务维护）
Publisher  ── --focus publish（定期 /wiki 发布）
```

**DoD 2**：`skills/gene/local/_context.md` 无 `{{placeholder}}`，butler 能读取项目根路径。

---

## 阶段 3：冷启动（手工建核心词条）

Butler 需要"见过好东西"才能学习风格。先手工建 10-20 个高质量样板页，建立质量标杆。

### 3.1 选择核心词条

选择标准：
- 书中出现频率最高（影响力最大）
- 覆盖不同实体类型（至少 person / concept / event 各 1 个）
- 能代表本书的核心内容

### 3.2 建立词条

**流程**（以人物为例）：

```
读书中相关段落 → corpus_search.py 找原文 → 写 frontmatter → 写概述
→ 写各标准节 → 加 blockquote 原文引用（附 PN）→ 加 wikilink
→ 通过 add_page.py 写入
```

```bash
python3 wiki/scripts/add_page.py SLUG - --summary "add: SLUG" << 'EOF'
---
id: SLUG
type: person
label: 姓名
...
---

## 概述
...
EOF
```

### 3.3 PN 质量核查

初版词条中的每个 PN，**必须逐一回查**原文验证：

```bash
# 查找原文对应段落
python3 wiki/scripts/butler/corpus_search.py "关键词" --chapter NNN
```

常见错误：PN 偏移（差 1-3 个）、引用段落张冠李戴。

### 3.4 首次发布

```bash
bash wiki/scripts/publish.sh
git add wiki/public
git commit -m "wiki: 冷启动阶段首批词条"
git push
```

**DoD 3**：
- 至少 10 个词条，覆盖 2-3 个实体类型
- 每个词条至少 1 个经过核查的 PN 引注
- `bash wiki/wiki.sh` 能正常浏览所有词条
- 质量至少 `basic`，样板词条达到 `standard` 或 `featured`

---

## 阶段 4：Butler 自动化循环

冷启动完成后，启动 butler 永续循环。

```
/butler
```

### 4.1 Butler 循环机制

```
Round N:
  1. 读状态（轮次计数器、队列、最近操作）
  2. 检查周期触发：
       N % 11 == 0  → Discover（扫描断链 + 语料发现新词条）
       N % 17 == 0  → /wiki 发布
       N % 29 == 0  → W5 反思（更新 rules.md）
       N % 37 == 0  → H17 覆盖率扫描
  3. 从队列选任务（W1）
  4. 执行一个基因（W2）
  5. 自评质量（W3）→ 接受 / 失败 / 跳过
  6. 记录到 actions.jsonl
  7. 直接开始下一轮（无需用户确认）
```

### 4.2 六条不变量

Butler 必须始终遵守：

1. **批量**：目标 ≥1000 工作单元/轮，每文件改动 ≤60 行
2. **有源**：所有内容必须可追溯到语料段落；不确定的写"（待核查）"
3. **记录**：每轮必须写入 `actions.jsonl`
4. **仅追加**：不覆盖已有内容，只新增章节/段落
5. **永续**：完成记录后立即开始下一轮
6. **可回滚**：不删页面，不删章节，不破坏 wikilink 结构

### 4.3 内容队列（P1/P2/P3）

在 `queue.md` 中管理：
- **P1**：必须尽快创建或修复的词条
- **P2**：正常富化任务
- **P3**：可选改进

Butler 优先处理 P1，P2 按质量升档排序，P3 在队列空闲时处理。

**DoD 4（持续判断）**：
- 每轮有 actions.jsonl 记录
- 每 11 轮 discover_by_broken_link.py 找到并处理断链
- stub 词条数量持续下降，standard/featured 持续增加

---

## 阶段 5：质量提升

### 5.1 质量升档路径

```
stub（占位）
  → basic（100 字以上）
    → standard（200 字 + 2 节 + wikilink）
      → featured（200 字 + 3 节 + 3 PN 引注）
        → premium（1000 字 + 图片 + 5 节 + 8 PN 引注）
```

Butler enrich 每次升一档，通过 `compute_quality.py` 自动评定。

### 5.2 破折号清零（HKP31）

enrich 产生的散文必须经过 HKP31 处理，**处理后 prose 层 `——` 数量必须为 0**。

```bash
# 扫描全库，找破折号密集页和长段（>150字）
python3 -c "
import re, pathlib
for f in pathlib.Path('docs/wiki/pages').glob('*.md'):
    text = f.read_text()
    dashes, longs = 0, 0
    for para in text.split('\n\n'):
        if para.startswith('>') or para.startswith('#'): continue
        dashes += len(re.findall('——', para))
        if len(para) > 150: longs += 1
    if dashes >= 2 or longs >= 1:
        print(f'破折号:{dashes:3d}  长段:{longs}  {f.name}')
" | sort -rn
```

### 5.3 引文真实性核验（W7）

featured / premium 词条的每个 blockquote 引文必须：
1. 内容与原文一致（非捏造）
2. PN 对应正确段落

### 5.4 图像补充（IMG）

premium 词条需要配图。优先使用书中已有插图（从 corpus/images/ 复制），其次网络检索。

### 5.5 W5 反思周期

每 29 轮，butler 执行强制反思：
- **A**：聚类失败任务，找根本原因
- **B**：提炼成功经验，更新 `rules.md`
- **C**：检查质量标准校准
- **D**：随机质量审计（抽查非近期页面）
- **E**：队列健康（有无饥饿或积压）
- **F**：规则冲突检测

每次反思最多更新 3 条规则（防止规则振荡）。

**DoD 5**（里程碑，非必须全部完成）：
- 无 stub 词条
- 50% 词条达到 standard
- 20% 词条达到 featured
- 全库 prose 层 `——` = 0
- `rules.md` 有 ≥5 条经过 W5 验证的规则

---

## 阶段 6：发布与持续维护

### 6.1 GitHub Pages 配置

```bash
# 确保 .gitignore 中 site/ 和 docs/wiki/pages.json 不被忽略（生成文件选择性提交）
# GitHub 仓库设置：Pages → Source = main branch, /docs 或 /(root)
```

### 6.2 发布流程

```bash
/wiki
# 等价于：
python3 wiki/scripts/build_registry.py docs/wiki/pages --out docs/wiki/pages.json
bash wiki/scripts/publish.sh
git add wiki/public
git commit -m "wiki: 发布 YYYY-MM-DD"
git push
```

butler 每 17 轮自动触发一次发布。

### 6.3 覆盖率追踪

```bash
python3 wiki/scripts/butler/discover_by_broken_link.py
# 输出：多少个 wikilink 指向不存在的页面（wanted pages）
```

每 37 轮进行 H17 全面覆盖率扫描，记录：
- 已有词条 / 期望词条比例
- 各章节 PN 被引注的比例

### 6.4 长期维护节奏

| 频率 | 任务 |
|------|------|
| 每轮 | butler 基因 + 记录 |
| 每 11 轮 | discover_by_broken_link + housekeeping scan |
| 每 17 轮 | /wiki 发布 |
| 每 29 轮 | W5 反思，更新 rules.md |
| 每 37 轮 | H17 覆盖率扫描 |
| 每季度 | W9 图式反思（实体类型演化审计） |

---

## 附录 A：关键脚本速查

| 用途 | 命令 |
|------|------|
| 搜索语料 | `python3 wiki/scripts/butler/corpus_search.py "关键词"` |
| 新建词条 | `python3 wiki/scripts/add_page.py SLUG - --summary "..."` |
| 编辑词条 | `python3 wiki/scripts/edit_page.py SLUG - --summary "..."` |
| 构建注册表 | `python3 wiki/scripts/build_registry.py docs/wiki/pages --out docs/wiki/pages.json` |
| 构建反链 | `python3 wiki/scripts/build_backlinks.py` |
| 计算质量 | `python3 wiki/scripts/compute_quality.py` |
| 发现断链 | `python3 wiki/scripts/butler/discover_by_broken_link.py` |
| 记录操作 | `python3 wiki/scripts/butler/record_action.py ROUND ACTION SLUG SCORE "NOTE"` |
| 构建 FTS | `python3 wiki/scripts/build_fts_index.py` |
| 本地预览 | `bash wiki/wiki.sh` |
| 发布 | `bash wiki/scripts/publish.sh` |

## 附录 B：常见问题与对策

| 问题 | 原因 | 对策 |
|------|------|------|
| PN 引注错误 | enrich 生成时 LLM 猜测 PN | 每个 PN 必须用 corpus_search.py 核查 |
| 破折号链式文风 | AI 生成腔 | 每次 enrich 后运行 HKP31 |
| 段落过长 | enrich 堆积信息 | HKP31：超 150 字段落必须拆分 |
| 词条内容捏造 | LLM 幻觉 | 所有内容标注"（待核查）"后再补来源 |
| Butler 规则遗忘 | 上下文过长 | 规则写入 CONSTITUTION.md 而非提示词 |
| 引文内容与原文不符 | 转述变成捏造 | W7 引文真实性核验 |
| 类型系统混乱 | 早期类型设计不足 | W9 图式反思，按需扩展类型 |

## 附录 C：项目里程碑

| 里程碑 | 标志 |
|--------|------|
| M0 启动 | 框架配置完成，空 Wiki 可访问 |
| M1 语料就绪 | corpus 校对完成，PN 分配完成，章节页生成 |
| M2 冷启动 | 10-20 个核心词条，首次发布 |
| M3 百词 | 100 个词条，butler 运转稳定 |
| M4 千词 | 1000 个词条，50% 达到 standard |
| M5 成熟 | 所有核心实体有词条，20% 达到 featured |
| M6 精品 | 5% 达到 premium，全库 `——` 清零 |
