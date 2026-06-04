# gene/summary/ — 专题汇总目录

对 gene 库按主题或用途进行横向聚类的汇总文档。每份汇总文档不重复 gene 文件的完整内容，只提供：一句话定义、关键字段摘要、使用时机与调度建议。

## 文档列表

| 文件 | 主题 | 收录 gene 数 | 简述 |
|------|------|------------|------|
| [corpus-preparation.md](corpus-preparation.md) | 语料预处理 | ~7 | PRE 组流水线：OCR 修复→格式规范化→PN 标注；BIRTH Phase 3-6 依赖链路 |
| [discovery-exploration.md](discovery-exploration.md) | 发现与探索 | ~50 | SCN/EVV/MEA 等发现类 gene；含新 wiki 启动序列和 butler 循环中的发现顺序 |
| [error-detection-correction.md](error-detection-correction.md) | 错误发现与纠错 | ~77 | 发现/修复/规则积累三层体系；含按错误类型的快速索引和 butler 调度频率 |
| [gene-evolution-cluster.md](gene-evolution-cluster.md) | 知识演化 | ~20 | EVV/RFT/ONT 等演化反思类 gene；供 wiki 建库后期治理阶段参考 |
| [hallucination-detection.md](hallucination-detection.md) | 幻觉发现与防控 | ~17 | H1 引文幻觉/H2 事实幻觉/H3 归因幻觉三层；含字符串验证流水线和 butler 调度频率 |
| [page-restructure.md](page-restructure.md) | 页面重构 | ~12 | RFT/QLT 组页面重组、去重、分段；梳理维基内容结构的原子操作 |
| [pn-citation-accuracy.md](pn-citation-accuracy.md) | PN 溯源准确性与描述准确性 | ~17 | PN 是否指向正确段落 + wiki 描述是否忠实原文；含精度核验流水线和 butler 调度频率 |
| [premium-seed-pages.md](premium-seed-pages.md) | 早期样板页打造方法论 | ~6（NEW36/SCN27/EVV5/EVV6/NEW1/SCN14）| 跨 6 wiki 实践提炼：选页判据 + 八要素打磨清单 + build→reflect→templatize 节奏 |
| [wiki-lifecycle.md](wiki-lifecycle.md) | Wiki 生命周期 | ~15 | EGG/BIRTH/GROW 三阶段流程概述；各阶段调用的关键 gene 和 skill 序列 |

## Tag 体系（gene 级别）

gene 文件的 `tags:` 字段使用以下约定词汇，支持跨文件检索。

### Layer（动作层次）

| tag | 含义 |
|-----|------|
| `detect` | 发现已有内容的问题，输出报告，不修改页面 |
| `discover` | 发现应建但尚未存在的内容（新词条/缺口/遗漏） |
| `fix` | 执行修复，直接修改文件 |
| `rule` | 将错误/经验沉淀为规则，防复发 |

### Behavior（行为特征）

| tag | 含义 |
|-----|------|
| `audit` | 结构化逐项核查，只报告 |
| `lint` | 自动化格式扫描 |
| `gate` | 阻塞性质量门（不通过则不推进） |
| `scan` | 全库范围扫描 |
| `batch` | 批量操作多个页面 |
| `sample` | 随机/分层抽样检查 |
| `rollback` | 支持或触发 git 回滚 |

### Target（作用对象）

| tag | 含义 |
|-----|------|
| `format` | 格式问题（标点/段落/HTML/表格） |
| `content` | 内容质量（废话/冗余/边界） |
| `citation` | 引文（blockquote/bibtex/相关性） |
| `pn` | PN 引注专项（格式/准确度/密度） |
| `wikilink` | 链接问题（截断/误链/断链/消歧） |
| `frontmatter` | 元数据字段（缺失/类型/值域） |
| `entity` | 实体标注（边界/类型/分类体系） |
| `quality` | 综合质量审计 |
| `history` | 修订历史记录 |
| `recent` | 最近变更记录 |
| `size` | 字数/体量变化检测 |
| `coverage` | 覆盖度/缺口分析（哪里还没覆盖） |
| `build` | 建立新内容（pilot/模板/类型） |

### 其他既有 tag（保留，不冲突）

| tag | 含义 |
|-----|------|
| `hallucination` | 专门针对 AI 幻觉检测与防控（引文捏造/事实幻觉/归因错误） |
| `evolve` | schema/结构演化相关 |
| `pilot` | 类型 pilot 建设阶段 |
| `template` | 模板生成/维护 |
| `type-system` | 类型体系设计 |
| `smoke-test` | 冒烟测试 |
| `deprecated` | 已废弃 gene |

## 快速检索示例

```bash
# 找所有阻塞性质量门
grep -l "gate" skills/gene/*.md

# 找所有支持批量操作的修复 gene
grep -l "batch" skills/gene/FIX*.md

# 找所有 PN 引注相关 gene
grep -rl "\bpn\b" skills/gene/*.md --include="*.md"

# 找所有 rule 层 gene（防复发）
grep -l '"rule"' skills/gene/*.md
```

## 新增汇总文档的规范

1. 文件名用英文 kebab-case，描述主题而非技术细节（如 `error-detection-correction.md` 而非 `chk-lnt-qlt-summary.md`）
2. 必须包含：主题简述 / 分组表格（gene + WU + 一句话定义）/ 使用时机或调度建议
3. 不得重复完整 gene 内容，只摘要
4. 更新本 README 的文档列表
