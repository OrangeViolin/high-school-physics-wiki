# 4-E-4 后全量 lint 工作流

> 在 Phase 4-E-4（全量 PN 赋号完成）之后、Phase 4-F（超长段落拆分）之前执行。
> 目标：对 PN 正确性、wikilink 有效性、frontmatter 完整性、Markdown 渲染质量
> 做一次全量验收，确保知识库在结构和呈现层面均符合标准。
>
> 本工作流由 BIOS.spec.md Phase 4-E-4 引用，具体 wiki 的 BIOS.md 无需复制，直接指向本文件。
> 随原子动作积累，各步骤的自动化程度会逐步提高，本文件同步更新。

> 技能定义：所有 `QUONN`/`LNTNN` 代码对应的完整操作规范在
> `$MEMEX_ROOT/skills/atomic/<CODE>-<slug>.md`，执行前先读该文件。

---

## 前提

- Phase 4-E-4 全量赋号已完成，所有章节页面已 commit
- `docs/wiki/pages/` 下页面文件为最新状态

---

## Step 1 — PN 完整性验证

跨章连续性和格式规范检查，确保赋号无遗漏。

```bash
# 跨章连续性：无跳号、无重号（QUO10）
python3 wiki/scripts/compute_knowledge.py docs/wiki/pages/ --check-pn
# 或直接调用 QUO10 原子动作
```

**检查项**：

| 检查 | 工具 | 合格标准 |
|------|------|---------|
| 跨章 NNN 连续无缺失 | `QUO10-cross-chapter-pn-verify` | 无跳号报告 |
| PN 格式规范 `[NNN-PPP]` | 人工抽查 / FIX10 | 无格式违规 |
| prefix 与 wiki 配置一致 | 人工对照 `local/config.md` | 所有 prefix 在注册表中 |

**当前状态**：QUO10 已可自动化；FIX10 可修复格式问题。

---

## Step 2 — Wikilink 有效性验证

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

**当前状态**：前两项脚本已有；断链扫描待原子动作定义（`LNT-wikilink`，RFC 可提）。

---

## Step 3 — Frontmatter 完整性验证

确保所有页面元数据字段齐全，注册表可正常构建。

```bash
python3 wiki/scripts/lint_frontmatter.py docs/wiki/pages/
```

**检查项**：

| 字段 | 合格标准 |
|------|---------|
| `id` | 存在且与文件名一致 |
| `type` | 在允许类型列表中 |
| `label` | 非空 |
| `description` | 建议存在（非强制，但影响搜索质量） |

**当前状态**：`lint_frontmatter.py` 已有，可自动化。

---

## Step 4 — Markdown 渲染质量检查（当前人工）

在浏览器中逐章抽检，确认渲染无异常。

**检查项**（每章至少抽 3 处）：

| 检查 | 方法 | 合格标准 |
|------|------|---------|
| LaTeX 公式 | 目测含 `&` 的 matrix/align 环境 | 无 `amp;` 乱码 |
| 表格渲染 | 目测多列表格 | 无列断裂 |
| 图注语义块 | 目测 `:::image` 块 | 正常渲染，caption 显示 |
| PN 锚点 | 点击 TOC 跳转 | 跳转到正确段落 |
| 代码块 | 目测含 `$` 的代码 | 未被误识别为数学 |

**当前状态**：纯人工。随渲染测试原子动作积累后逐步自动化（参考 RFC-aima-0029 的测试场景）。

---

## 验收标准

- Step 1–3：脚本均返回 0 问题（或人工确认残余项为 known-issue 并记录）
- Step 4：人工抽检每章无严重渲染异常
- 通过后进入 Phase 4-F（超长段落拆分）

---

## 自动化路线图

随原子动作积累逐步更新本节：

| 步骤 | 当前状态 | 目标原子动作 | 备注 |
|------|---------|------------|------|
| PN 跨章连续性 | ✅ 已自动 | QUO10 | |
| PN 格式修复 | ✅ 已有工具 | FIX10 | |
| 空/残缺 wikilink | ✅ 脚本已有 | LNT-wikilink（待定义） | 需封装为原子动作 |
| frontmatter 完整性 | ✅ 脚本已有 | LNT-frontmatter（待定义） | 需封装为原子动作 |
| 断链扫描 | 🔲 待实现 | LNT-broken-link（待定义） | 需对照 pages.json |
| LaTeX 渲染质量 | 🔲 人工 | 待积累 | 可借鉴 RFC-aima-0029 测试方案 |
| 表格/图注渲染 | 🔲 人工 | 待积累 | |

---

## 相关原子动作

| 动作 | 用途 |
|------|------|
| QUO10-cross-chapter-pn-verify | PN 跨章连续性验证 |
| FIX10-pn-format-repair | PN 格式修复 |
| LNT1-paragraph-format-lint | 段落格式检查（可辅助 Step 4） |
