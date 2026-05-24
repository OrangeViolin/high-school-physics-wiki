# 5-E 全量 PN 验收工作流

> 在 BIRTH.spec.md Phase 5-E（验证与提交）阶段执行。
> 目标：对语料预处理质量、PN 定义格式、编号与索引完整性、wikilink 有效性、frontmatter 完整性、
> Markdown 渲染质量做一次全量验收，确保知识库在 PN 体系和呈现层面均符合标准。
>
> 本工作流由 BIRTH.spec.md Phase 5-E 引用，具体 wiki 的 BIRTH.md 无需复制，直接指向本文件。
> 随基因积累，各步骤的自动化程度会逐步提高，本文件同步更新。

> 技能定义：所有 `PRE/QUO/LNT/FIX` 代码对应的完整操作规范在
> `$MEMEX_ROOT/skills/gene/<CODE>-<slug>.md`，执行前先读该文件。

---

## 前提

- Phase 5-C 全量赋号已完成，所有章节页面已 commit
- `docs/wiki/pages/` 下页面文件为最新状态

---

## Step 1 — 语料预检查复核（PRE22）

在 5-E 阶段逆向验证 corpus 预处理质量，确认 PRE6（断行修复）和 PRE9（OCR QA）已正确执行，未残留会导致 PN 错误的语料问题。

```bash
# 执行 PRE22 全量扫描
# 若 PRE22 未通过，说明 corpus 仍有残留问题，需返回 Phase 3/4 修复
```

**检查项**：

| 分类 | 检查 | 工具 | 合格标准 |
|------|------|------|---------|
| A | 排版断行完整性 | `PRE22 A 类` | 0 处漏合并断行 |
| B | 空行与段落边界 | `PRE22 B 类` | 0 处多余空行导致的错误分段 |
| C | 特殊块完整性 | `PRE22 C 类` | 所有 `:::` 和代码块已闭合 |
| D | 公式边界 | `PRE22 D 类` | 所有公式边界配对 |

**当前状态**：PRE22 已定义，对应脚本待各 wiki 本地实现。

---

## Step 2 — PN 定义格式与编号完整性验证（FIX24-pn-structure-verify）

检查章节页面中已分配的 `[NNN-PPP]` 和 `pn=NNN-PPP` 定义是否符合规范，以及是否对不当元素赋号。优先使用 `pn_structure_verify.py` 脚本自动化检查，无脚本时用 grep 手工检查。

```bash
# 全量自动检查（推荐）
python3 wiki/scripts/pn_structure_verify.py --dir docs/wiki/pages/

# 自动修复机械性问题（A1/A3/A7/B1/C1/C3）
python3 wiki/scripts/pn_structure_verify.py --dir docs/wiki/pages/ --fix
```

### 2A 行内定义 `[NNN-PPP]` 格式

| 检查 | 工具 | 合格标准 |
|------|------|---------|
| 段首无空格 | `grep -n '^ \[[0-9P]' pages/*.md` | 0 处匹配 |
| NNN 零填充 3 位 | `grep -n '\[[0-9]\{1,2\}-' pages/*.md` | 0 处匹配（1-2 位 NNN 非法）|
| 使用方括号 `[NNN-PPP]` | `grep -n '（[0-9P]\{3\}-' pages/*.md` | 0 处匹配（全角括号非法）|
| 无多 PN 并列 | `grep -nE '\[[0-9P].*,.*-' pages/*.md` | 0 处匹配 |
| 无段落内容重复 | 人工抽查 / 待自动化 | 无同一 PN 内容出现两次 |

### 2B 块定义 `pn=NNN-PPP` 格式

| 检查 | 工具 | 合格标准 |
|------|------|---------|
| `:::` 后必需空格 | `grep -n '^:::[a-z]' pages/*.md` | 0 处匹配 |
| 图片块有 `pn=` | `grep -n '^::: image' pages/*.md \| grep -v 'pn='` | 0 处缺少 |
| 表格块有 `pn=` | `grep -n '^::: table' pages/*.md \| grep -v 'pn='` | 0 处缺少 |
| `pn=` 属性格式正确 | `grep -n 'pn=[^0-9P]' pages/*.md` | 0 处格式错误 |

### 2C 不当赋号检查

| 检查 | 工具 | 合格标准 |
|------|------|---------|
| 标题行未赋 PN | `grep -n '^##.*\[[0-9P]' pages/*.md` | 0 处匹配 |
| 脚注定义未赋 PN | 人工抽查 `\<sup\>` 行 | 0 处遗漏赋号（脚注也是段落） |
| `:::` 闭合行未赋 PN | `grep -n '^:::$.*\[[0-9P]' pages/*.md` | 0 处匹配 |
| blockquote 未赋 PN | 人工抽查 | 0 处错误赋号 |
| 诗歌块未逐行误赋 PN | 人工抽查 | 整块一个 PN，非逐行 |

### 2D 编号连续性

| 检查 | 工具 | 合格标准 |
|------|------|---------|
| 跨章 NNN 连续无缺失 | `QUO10-cross-chapter-pn-verify` | 无跳号报告 |
| 每章起始 001 | `grep '\[xxx-001\]' pages/*.md` | 每章第一个 PN 为 xxx-001 |
| prefix 与 chapter-order 一致 | 对照 `ref/chapter-order.md` | 所有 prefix 匹配 |

**修复工具**：发现问题后使用 `FIX24-pn-structure-verify --fix`（自动修复机械性问题）或 `FIX10-pn-format-repair`（格式修复），复杂情况手动修正。

---

## Step 3 — PN 索引完整性检查（FIX26-pn-index-repair）

检查 PN 映射索引是否存在父子关系断裂、编号错误等结构问题。

### 检查项

| 检查 | 工具 | 合格标准 |
|------|------|---------|
| 父子 PN 关系完整 | 参照 `FIX26-pn-index-repair` A 类 | 无缺少父编号 |
| PN → 页面映射无缺失 | 参照 `FIX26-pn-index-repair` B 类 | 所有章节 PN 均在索引中 |
| NNN 与 pn_prefix 一致 | 参照 `FIX26-pn-index-repair` C 类 | 无错配 |

**当前状态**：FIX26 已定义（A 类父子关系 / B 类映射完整性 / C 类 pn_prefix 一致性），执行方法见基因文件。配套脚本待各 wiki 按需实现。

---

## Step 4 — Wikilink 有效性验证

确保所有内部链接指向存在的页面。

```bash
# 检查空 wikilink [[]]
python3 wiki/scripts/lint_empty_wikilinks.py docs/wiki/pages/

# 检查不完整 wikilink（如 [[Page|]] 或 [[|label]]）
python3 wiki/scripts/lint_partial_wikilinks.py docs/wiki/pages/
```

**检查项**：

| 检查 | 工具 | 合格标准 |
|------|------|---------|
| 空 wikilink | `lint_empty_wikilinks.py` | 返回 0 问题 |
| 残缺 wikilink | `lint_partial_wikilinks.py` | 返回 0 问题 |
| 断链（目标页面不存在）| `pages.json` 对照人工 / 待自动化 | 无断链或已记录为 known-broken |

---

## Step 5 — Frontmatter 完整性验证

确保所有页面元数据字段齐全，注册表可正常构建。

```bash
python3 wiki/scripts/lint_gene_frontmatter.py docs/wiki/pages/
```

**检查项**：

| 字段 | 合格标准 |
|------|---------|
| `id` | 存在且与文件名一致 |
| `type` | 在允许类型列表中 |
| `label` | 非空 |
| `description` | 建议存在（非强制，但影响搜索质量） |

---

## Step 6 — Markdown 渲染质量检查（当前人工）

在浏览器中逐章抽检，确认渲染无异常。

**检查项**（每章至少抽 3 处）：

| 检查 | 方法 | 合格标准 |
|------|------|---------|
| LaTeX 公式 | 目测含 `&` 的 matrix/align 环境 | 无 `amp;` 乱码 |
| 表格渲染 | 目测多列表格 | 无列断裂 |
| 图注语义块 | 目测 `:::image` 块 | 正常渲染，caption 显示 |
| PN 锚点 | 点击 TOC 跳转 | 跳转到正确段落 |
| 代码块 | 目测含 `$` 的代码 | 未被误识别为数学 |

---

## 验收标准

| Step | 内容 | 基因 | 合格标准 |
|------|------|------|---------|
| 1 | 语料预检查复核 | PRE22 | A/B/C/D 类 0 问题 |
| 2 | PN 定义格式与编号完整性 | FIX-PN-STRUCTURE | A/B/C/D 类 0 问题 |
| 3 | PN 索引完整性 | FIX-PN-INDEX | 无父子关系断裂、映射完整 |
| 4 | Wikilink 有效性 | lint 脚本 | 0 问题 |
| 5 | Frontmatter 完整性 | lint 脚本 | 0 问题 |
| 6 | 渲染质量 | 人工 | 无严重异常 |

**全通过**后进入 5-F（PN 检索源构建）。

---

## 自动化路线图

| 步骤 | 当前状态 | 目标基因 | 备注 |
|------|---------|------------|------|
| 语料预检查复核 | ✅ 已定义 | PRE22 | 脚本待各 wiki 本地实现 |
| PN 定义格式检查（2A/2B/2C） | ✅ 已定义 | FIX24-pn-structure-verify | Step 2 自动化版 |
| PN 编号连续性（2D） | ✅ 已自动 | QUO10 | |
| PN 索引完整性 | ✅ 已定义 | FIX26-pn-index-repair | 父子关系 + 映射完整性 |
| PN 格式修复 | ✅ 已有工具 | FIX10 | |
| 空/残缺 wikilink | ✅ 脚本已有 | LNT-wikilink（待定义） | 需封装为基因 |
| frontmatter 完整性 | ✅ 脚本已有 | LNT-frontmatter（待定义） | 需封装为基因 |
| 断链扫描 | 🔲 待实现 | LNT-broken-link（待定义） | 需对照 pages.json |
| LaTeX 渲染质量 | 🔲 人工 | 待积累 | |

---

## 相关基因

| 动作 | 用途 |
|------|------|
| PRE22-corpus-pre-lint | 语料预处理质量复核 |
| FIX24-pn-structure-verify | PN 定义格式与不当赋号检查 |
| FIX26-pn-index-repair | PN 索引与父子关系完整性检查 |
| QUO10-cross-chapter-pn-verify | PN 跨章连续性验证 |
| FIX10-pn-format-repair | PN 格式修复 |
| LNT1-paragraph-format-lint | 段落格式检查（可辅助 Step 6） |
