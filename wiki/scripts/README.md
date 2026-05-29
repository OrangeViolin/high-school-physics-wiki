# wiki/scripts — 脚本目录说明

本目录包含 wiki 构建、维护、质量检查的所有脚本。`butler/` 子目录存放管家自动化工具。

---

## 核心工具库

| 文件 | 说明 |
|------|------|
| `page_utils.py` | 路径解析、frontmatter 剥离、wikilink 剥离（`strip_frontmatter` / `strip_wikilinks` / `plain_text`） |
| `pn_patterns.py` | PN 引注正则表达式中央定义（所有脚本应从此导入，勿自行定义） |

---

## 构建流水线

按依赖顺序排列：

| 文件 | 输入 | 输出 | 说明 |
|------|------|------|------|
| `build_registry.py` | `pages/*.md` | `public/pages.json` | 词条注册表（id/label/type/aliases）|
| `build_chapter_pages.py` | 语料源 | `pages/第NNN卷.md` | 从语料导入生成章节原文页 |
| `build_pn_source.py` | `pages/第NNN卷.md` | `data/pn-source.json` | PN→文本映射，供引注搜索使用 |
| `build_fts_index.py` | `pages/*.md` | `data/fts-index.json` | 全文搜索索引 |
| `build_sentence_index.py` | `pages/*.md` | `data/sentence-index.json` | 句子级索引 |
| `build_line_index.py` | `pages/*.md` | `data/line-index.json` | 行级索引 |
| `build_backlinks.py` | `pages/*.md` | `data/backlinks.json` | 反向链接索引 |
| `build_page_map.py` | `pages/*.md` | `data/page-map.json` | 页面映射（用于导航） |
| `build_section_anchor_map.py` | `pages/*.md` | `data/section-anchors.json` | 章节锚点映射 |
| `build_static_categories.py` | `pages/*.md` | `public/categories/` | 静态分类页 |
| `build_list_pages.py` | `pages/*.md` | `public/lists/` | 列表页生成 |
| `build_kb.py` | `pages/*.md` + `pages.json` | `data/inferred.json` | 语义关系推理知识库 |
| `compute_quality.py` | `pages/*.md` + `pages.json` | `data/quality.json` | 词条质量评分 |
| `compute_knowledge.py` | `pages/*.md` | `data/knowledge.json` | 知识覆盖统计 |
| `coverage_stats.py` | `pages/*.md` + `pn-source.json` | stdout | PN 覆盖率统计 |

---

## Lint / 质量检查

| 文件 | 说明 |
|------|------|
| `lint_gene_frontmatter.py` | 检查 frontmatter 字段合规性 |
| `lint_paragraph_format.py` | 检查段落格式（引文块规范） |
| `lint_footnote_position.py` | 检查脚注位置 |
| `lint_empty_wikilinks.py` | 检查空 wikilink `[[]]` |
| `lint_partial_wikilinks.py` | 检查不完整 wikilink |
| `lint_punctuation.py` | 检查标点规范 |
| `lint_missing_chars.py` | 检查缺失字符 |
| `lint_list_spacing.py` | 检查列表空行 |
| `lint_section_position.py` | 检查章节位置 |
| `lint_html.py` | 检查 HTML 标签残留 |
| `pn_coverage_mapping.py` | PN 覆盖映射分析 |

---

## 修复工具

| 文件 | 说明 |
|------|------|
| `fix_bad_pn.py` | 修复格式不合规的 PN 引注 |
| `fix_pn_inside_math.py` | 修复数学块内的 PN |
| `fix_quote_breaks.py` | 修复引文换行问题 |
| `fmt_md_tables.py` | 格式化 Markdown 表格 |
| `normalize_fig_blocks.py` | 规范化图片块 |
| `normalize_math_blank_lines.py` | 规范化数学块空行 |
| `normalize_page_links.py` | 规范化页面链接 |
| `normalize_pandoc_spans.py` | 清理 Pandoc 生成的 span 标签 |
| `normalize_table_blocks.py` | 规范化表格块 |
| `normalize_toc_links.py` | 规范化目录链接 |
| `normalize_xhtml_links.py` | 规范化 XHTML 链接 |
| `migrate_dollar_links.py` | 迁移 $-style 链接格式 |
| `migrate_schema.py` | 迁移 frontmatter 字段 schema |
| `migrate_external_links.py` | 迁移外部链接格式 |
| `batch_fix_meta.py` | 批量修复 meta 字段 |
| `dedup_wiki_pages.py` | 去重词条页面 |

---

## 词条创建与丰富

| 文件 | 说明 |
|------|------|
| `add_page.py` | 新建词条页面（**必须**用此脚本，禁止直接 Edit/Write） |
| `add_image.py` | 添加图片到词条 |
| `add_org_members.py` | 添加组织成员关联 |
| `add_org_publications.py` | 添加组织出版物关联 |
| `create_person_pages.py` | 批量创建人物词条 |
| `create_missing_redirects.py` | 创建缺失的重定向页 |
| `extract_candidates.py` | 从文本中提取词条候选 |
| `affiliation_infer.py` | 推断人物所属机构 |
| `year_enricher.py` (butler) | 自动补充年份信息 |
| `batch_person_rebuild.py` | 批量重建人物词条 |
| `fetch_book_covers.py` (butler) | 批量抓取书籍封面 |
| `batch_fetch_portraits.py` | 批量抓取人物肖像 |

---

## Wikilink 工具

| 文件 | 说明 |
|------|------|
| `link_chapters.py` | 链接章节引用 |
| `link_chapter_orgs.py` | 链接章节中的组织 |
| `link_name_list.py` | 链接人名列表 |
| `link_bib_citations.py` | 链接参考文献引用 |
| `link_refs_page.py` (butler) | 链接 reference 页引文 |
| `wikilink_refs.py` (butler) | wikilink 化 reference 条目 |
| `bulk_wikilink.py` (butler) | 批量 wikilink 化词条内容 |
| `find_unlinked_entities.py` (butler) | 发现未链接实体 |

---

## 管家自动化（butler/）

| 文件 | 说明 |
|------|------|
| `pn_format_lint.py` | PN 引注格式全库巡检（模式 A–L，支持 --fix 自动修复） |
| `pn_verify.py` | 核验 blockquote 中 PN 引注的实际位置 |
| `corpus_search.py` | 在 pn-source.json 中按关键词搜索 PN 段落 |
| `check_citations.py` | 检查引文完整性 |
| `check_size_loss.py` | 检查页面内容异常缩减 |
| `discover_by_broken_link.py` | 发现 broken wikilink 词条（被链接但不存在的词条） |
| `build_wanted_pages.py` | 构建 wanted pages 列表 |
| `build_chapter_map.py` | 构建章节映射 |
| `cleanup_queue.py` | 清理管家任务队列 |
| `claim_round.py` / `release_round.py` / `increment_round.py` | 管家轮次控制 |
| `complete_task.py` / `record_action.py` | 管家任务记录 |
| `lock_manager.py` | 并发锁管理 |
| `ln2pn.py` | 行号转 PN 工具 |

---

## 章节与语料

| 文件 | 说明 |
|------|------|
| `inject_page_markers.py` | 注入页面标记到章节页 |
| `inject_section_anchors.py` | 注入章节锚点 |
| `generate_toc.py` | 生成目录 |
| `chapter_scan_progress.py` | 章节扫描进度追踪 |
| `content_gap_analysis.py` | 内容缺口分析 |
| `quality_assessment_7d.py` | 最近 7 天质量评估 |
| `epub_to_txt.py` | 将 epub 转为纯文本（语料预处理） |
| `wikify_chapters.py` | 对章节页执行 Wikify |

---

## 发布与运维

| 文件 | 说明 |
|------|------|
| `publish.sh` | 构建并发布 wiki |
| `dist_build.sh` | 构建 CDN 分发目录 |
| `wiki_commit.sh` | 提交 wiki 变更 |
| `skill_commit.sh` | 提交 skill 变更 |
| `record_revision.py` | 记录页面修订历史 |
| `edit_page.py` | 带安全检查的页面编辑接口（管家写入必须用此） |
| `backfill_recent.py` | 回填近期变更记录 |
| `cleanup_orphan_files.py` | 清理孤儿文件 |
| `refman.py` | reference 页管理工具 |
| `reclassify_concepts.py` | 重新分类概念词条 |
| `scan_missing_type.py` | 扫描缺失 type 字段的词条 |
| `init_security.py` | 初始化安全配置 |
| `page_bucket.py` | 词条分桶工具 |
| `git_lost_found_extract.py` | 从 git lost+found 恢复词条 |
| `hook_restrict_to_project.py` | git hook：限制操作到本项目 |

---

## 数据流概览

```
epub_to_txt.py
    ↓ (语料文本)
build_chapter_pages.py
    ↓ (第NNN卷.md)
build_pn_source.py → data/pn-source.json
    ↓
corpus_search.py / pn_verify.py

build_registry.py → public/pages.json
    ↓
build_fts_index.py / build_backlinks.py / build_kb.py / compute_quality.py
    ↓
publish.sh → wiki/public/
```
