---
name: skill-butler-10
description: Wiki 内务整理调度框架——内务任务优先级、触发条件、健康度指标、队列格式；具体动作定义在 skills/atomic/ 目录（HKP 保留动作 + 各前缀重分类动作），新增原子动作自动纳入
---

# SKILL W10: Butler 内务整理

> "内容创建是建房子，内务整理是修屋顶。两者缺一不可。"
> W10 是内务整理的总调度：评估健康度→按优先级取任务→执行→记录→更新队列。

---

## 一、定位与职责

**W10 是调度层，不包含各内务任务的执行细节。**

- W10 负责：读取队列 → 选取任务 → 调用对应规范 → 记录结果
- 各内务任务规范负责：具体的扫描、判断、修改操作

---

## 二、内务任务目录（运行时查找）

**执行内务任务前，读取 `skills/atomic/` 目录下 HKP、LNK、QLT、FLD、RFT 等前缀文件获取可用任务列表。**

```bash
# 查看所有内务动作（HKP 保留动作 + 已重分类动作）
ls skills/atomic/HKP*.md 2>/dev/null | sort -V

# 查看某任务的完整定义
cat skills/atomic/LNK2-fix-links.md

# 查看本项目专属设定
cat skills/atomic/local/HKP62-housekeeping-scan.md 2>/dev/null
```

当前内务动作覆盖 HKP13/HKP14/HKP20/HKP22/HKP31/HKP35/HKP40 + RCH8 等，按功能分类如下（完整定义见各动作文件，新增原子动作自动纳入）：

### 🔧 格式与结构

处理页面格式、排版和结构完整性。

| 动作 | 优先级 | 说明 |
|------|--------|------|
| HKP13-format-check | P1 | 修复基础格式问题（错配括号、未闭合标记等） |
| HKP14-pn-placement-fix | P1 | 将行内 PN 移入 blockquote |
| HKP22-page-format-check | P1/11轮 | 全库格式巡检（frontmatter 完整性、wikilink 规范性） |
| LNK12-wikilink-integrity | P2 | 单词内部 wikilink 检测与修复 |
| RFT2-restructure-sections | P2 | 章节重组（标题层级、节顺序、冗余合并） |

### 📖 内容品质

提升页面内容的丰富度和质量。

| 动作 | 优先级 | 说明 |
|------|--------|------|
| FLD1-update-description | P2 | 填 description 字段 |
| HKP20-list-update | P2 | 更新列表页（人物列表、时间线等） |
| HKP3-add-quote | P2 | 补 blockquote 引文 |
| HKP7-add-section | P2 | 补类型必要节（如 person 的"生平"节） |
| LNK11-see-also | P2 | 详细参见增补 |
| RCH1-enrich-page | P2 | stub 补内容，提升到 basic+ |
| RCH8-chapter-overview | P2 | 章节概览表建设（scope: classical-chinese） |

### 🔗 链接与导航

管理页面间的链接关系、别名和分类。

| 动作 | 优先级 | 说明 |
|------|--------|------|
| FLD2-reclassify | P2 | 修正 type 字段（人物/概念/系统等） |
| FLD3-add-tags | P2 | 补 tags 标签 |
| LNK10-add-redirect | P2 | 建 REDIRECT 页（别名重定向） |
| LNK2-fix-links | P1 | 修复高引用 broken link（≥3次） |
| LNK3-add-alias | P2 | 补别名（中英文、简称全称） |
| LNK8-add-related | P2 | 补相关词条节 |
| LNK9-cross-link | P2 | 互链关联页面 |

### 📊 扫描与审计

定期巡检和全库扫描。

| 动作 | 优先级/周期 | 说明 |
|------|------------|------|
| QLT1-quality-audit | P3/随机 | 随机抽查页面质量 |
| HKP62-housekeeping-scan | P3/每11轮 | 全库健康扫描（完整指标评估） |
| SCN24-coverage-scan | P3/每37轮 | 语料覆盖扫描（发现遗漏词条） |
| QLT4-stub-triage | P3/每37轮偏移 | 存根优先级排序 |
| RFT1-deduplicate | P1 | 去重合并重复页面 |

### 🚀 发布流程

周期性发布任务。

| 动作 | 周期 | 说明 |
|------|------|------|
| HKP27-publish | 每17轮 | 发布 wiki（git commit + push） |

### ⚡ 优先级速查

按紧急程度提取：

| 层级 | 包含动作 |
|------|---------|
| **P1**（立即） | LNK2, HKP13, HKP14, RFT1, HKP22 |
| **P2**（常规） | RCH1, HKP3, LNK3, LNK8, HKP7, LNK9, FLD1, FLD2, FLD3, LNK10, HKP20, RFT2, LNK11, LNK12, RCH8 |
| **P3**（周期） | QLT1, HKP62, SCN24, QLT4, HKP27 |

---

## 三、Wiki 健康度指标

每次 HKP62 housekeeping-scan 评估：

| 指标 | 计算方式 | 目标值 |
|------|----------|--------|
| 总页面数 | `ls wiki/public/pages/*.md \| wc -l` | 持续增长 |
| stub 占比 | stub 页 / 总页面数 | < 15% |
| 有 blockquote 的页面占比 | 含 `> ` 行的页面 / 总数 | > 40% |
| 有 PN 引注的页面占比 | 含 `（NNN-` 模式的页面 / 总数 | > 50% |
| 未核验 blockquote 数 | citation_issues.jsonl 中 open 条目 | < 5 |
| broken link 总数（被引 ≥3） | discover_wanted.py 输出 top 列表 | < 10 |
| 单词内部 wikilink 数 | `lint_partial_wikilinks.py` 输出 | 0 |

```bash
# 快速健康度快照
echo "=== Wiki 健康度快照 $(date +%Y-%m-%d) ==="
echo "总页面数: $(ls wiki/public/pages/*.md | wc -l)"
echo "Stub 页面: $(python3 -c "
import json
d = json.load(open('wiki/public/pages.json'))
print(sum(1 for v in d.get('pages', {}).values() if v.get('quality') == 'stub'))
" 2>/dev/null || echo 'N/A')"
echo "有PN引注的页面: $(grep -rl '（[0-9P][0-9][0-9]-[0-9]\{3\}）' wiki/public/pages/ 2>/dev/null | wc -l)"
echo "有blockquote的页面: $(grep -rl '^> ' wiki/public/pages/ 2>/dev/null | wc -l)"
echo "待处理citation issues: $(grep -c '"status": "open"' wiki/logs/butler/citation_issues.jsonl 2>/dev/null || echo 0)"
echo "待处理housekeeping: $(grep -c '^\- \[ \]' wiki/logs/butler/housekeeping_queue.md 2>/dev/null || echo 0)"
```

---

## 四、housekeeping_queue.md 格式

文件路径：`wiki/logs/butler/housekeeping_queue.md`

```markdown
# Housekeeping 队列

最后更新: 2026-05-09

## P1（立即处理）

- [ ] LNK2 fix-links | [[马文·明斯基]] | 被5个页面引用，需新建
  发现: 2026-05-08 discover_wanted.py

## P2（常规内务）

- [ ] RCH1 enrich-page | [[DENDRAL]] | stub页，corpus命中6处
- [ ] HKP3 add-quote | [[反向传播]] | 无blockquote，corpus有可引原文

## P3（周期任务）

- [ ] HKP62 housekeeping-scan | all | R29周期全库扫描
```

---

## 五、调度规则

```
round % 3 == 0 → 取一条 P2 任务插入执行（内务优先）
其余轮次      → 执行内容任务（W1/W2）
P1 存在       → 无论当前轮次，立即处理（覆盖内容任务）
round % 11 == 0 → 执行 HKP62-housekeeping-scan
round % 17 == 0 → 执行 HKP27-publish
round % 37 == 19 → 执行 QLT4-stub-triage
```

---

## 六、队列为空时的兜底策略

当 P1 和 P2 队列均为空时，按顺序触发扫描：

```
1. LNK12 扫描 → lint_partial_wikilinks.py（单词内部 wikilink 检查）
2. LNK2 扫描 → discover_wanted.py --top 60（找 broken link）
3. HKP3 扫描 → 找无 blockquote 的 standard+ 页面
4. FLD1 扫描 → 找 description 为空的页面
5. HKP62 housekeeping-scan（若距上次 > 5 轮）
6. 仍无任务 → 切换为内容任务（W1 queue.md 探索）
```

每次只触发一类扫描，生成 ≤5 个新条目。

---

## 七、各工具与路径

| 工具/路径 | 用途 |
|-----------|------|
| `wiki/scripts/butler/discover_wanted.py` | 发现高频 broken links |
| `wiki/scripts/butler/corpus_search.py` | 原文检索 |
| `wiki/scripts/butler/ln2pn.py` | 行号转 PN |
| `wiki/scripts/butler/compute_quality.py` | 质量计算/诊断 |
| `wiki/scripts/butler/check_size_loss.py` | 检测内容损失 |
| `wiki/scripts/butler/record_action.py` | 写入 actions.jsonl |
| `wiki/scripts/build_registry.py` | 重建页面注册表 |
| `wiki/scripts/publish.sh` | 同步到 site/ |
| `wiki/logs/butler/housekeeping_queue.md` | 内务任务队列 |
| `wiki/logs/butler/citation_issues.jsonl` | 引文问题日志 |
| `wiki/logs/butler/actions.jsonl` | 操作历史记录 |

---

## 相关

- [W0 总则](SKILL_W0_Butler总则.md) — 永续循环总调度
- [W1 探索与队列](SKILL_W1_Butler探索与队列.md) — 内容任务选取
- [W6 原文标注规范](SKILL_W6_Butler原文标注规范.md) — PN 引注和 blockquote 格式
- [W7 引文真实性核验](SKILL_W7_引文真实性核验.md) — 引文核验细节
- [atomic/README.md](atomic/README.md) — 完整动作索引（含 HKP 及重分类动作）
- [atomic/local/HKP62-housekeeping-scan.md](atomic/local/HKP62-housekeeping-scan.md) — 本项目扫描脚本
