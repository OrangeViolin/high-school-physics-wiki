---
id: EVV5-type-pilot-reflect
group: EVV
wu: 80
diff_limit: pilot 页≤10页，模板更新≤8个，补建页≤20页
sources: []
scope: general
applicable: true
origin: aima wiki Phase 8-B/C/D——通过10种类型示范页发现 wiki 特有节结构需求（## Chapter Coverage）、未链接实体缺口、质量基线；2026-05 实践
tags: [template, quality, pilot, type-system, evolution]
---

# EVV5 type-pilot-reflect — 类型 Pilot 进化循环

**定义**：wiki 类型体系定义完成后、批量内容生产启动前，为每种主要类型建一个示范性 pilot 页，通过质量评估和结构审查发现该 wiki 的特有需求，进化模板（`local/template/`）、建立质量基线、暴露未链接实体缺口，将发现固化为 memory 和模板文件。

## EVV 组定位

EVV（Evolution）组记录 wiki 通过反思-发现-修正循环实现结构性进化的机制。
与 MTD（方法论定义）的区别：MTD 描述"如何做某事"，EVV 描述"wiki 自身如何进化"。

## 触发条件

以下任一条件满足时执行：
- wiki 完成类型体系初始定义（第一次运行）
- 类型体系发生重大重定义（新增/合并/拆分 ≥3 个类型）
- 批量建页前的质量门（BIOS Phase 8 类节点）

## 执行步骤

### Step 1 — 确定 Pilot 覆盖

列出所有主要 `type`，每种选 1 个典型实体。选择标准：
- 语料中内容丰富、引注多
- 能代表该类型典型结构需求
- 在其他页面中被频繁提及

### Step 2 — 建立 Pilot 页

按现有模板建 `standard` 质量页，约 40–80 行，不追求完美。

### Step 3 — SCN14 质量评估

对全部 pilot 页运行 SCN14 评分矩阵，记录各维度得分，找出系统性缺失。

### Step 4 — 识别 Wiki 特有必选节（核心步骤）

审查每类 pilot 页，识别三类偏差：

1. **所有类型共有但模板未列的节**（项目特有定位节）
   - 例：AIMA wiki → `## Chapter Coverage`
2. **特定类型必需但通用模板缺失的节**
3. **通用模板有但本 wiki 不适用的节**（需删除或改名）

### Step 5 — 扫描未链接实体

扫描 pilot 页正文中出现但无 `[[wikilink]]` 的实体名称，区分：
- **已有页面** → 直接加链
- **无页面** → 进入 butler 内容队列

### Step 6 — 进化模板

按 Step 4 发现更新 `local/template/` 全部相关类型：
- 加入 wiki 特有必选节
- 修正节名偏差
- 新建缺失类型的模板文件

### Step 7 — 补建缺失页 + 修复 Wikilink

1. 为无页实体批量建 `basic` 质量页
2. 回头修复 pilot 页 wikilink
3. 更新 pages.json 注册表

### Step 8 — 固化到 Memory

写入 `local/memory/project_pilot_quality.md`：
- SCN14 评分表
- 节结构模式归纳（各类型必选/可选节）
- 对模板的修改清单

## 输出清单

| 产出 | 位置 |
|------|------|
| Pilot 页（standard） | `docs/wiki/pages/{bucket}/{slug}.md` |
| 进化后的类型模板 | `local/template/{type}-schema.md` |
| 质量评估报告 | `local/memory/project_pilot_quality.md` |
| 补建的缺失实体页（basic） | `docs/wiki/pages/` |

## 后置检查

- [ ] 每种主要类型有 pilot 页
- [ ] 所有模板包含 wiki 特有必选节
- [ ] SCN14 评分已记录在 memory
- [ ] 未链接实体已补链或进入队列

## 执行日志

每次执行完毕后，写入独立日志文件。

**文件路径**：`logs/gene-express/YYYY-MM-DD-EVV5-R{R}-{N}types-{主要发现}.md`

辅助信息规则：`{N}types` 为本次覆盖的类型数，`{主要发现}` 为最重要发现的 2-4 词简述（英文连字符分隔，≤25 字符）。

例：`2026-05-18-EVV5-R11-10types-chapter-coverage-section.md`
例：`2026-05-20-EVV5-R14-5types-template-gap-fixed.md`

**日志模板**：

```markdown
# EVV5 type-pilot-reflect R{R} — {N} 种类型，{主要发现简述}

- **日期**: YYYY-MM-DD
- **Wiki**: <wiki-name>
- **轮次**: R{R}
- **覆盖类型**: {列出本次执行的 type 列表}
- **Pilot 页数**: N

## 主要发现

### Wiki 特有必选节（Step 4）
| 节名 | 适用类型 | 决策 |
|------|---------|------|
| ## ... | all / <type> | 纳入模板 |

### 未链接实体统计（Step 5）
- 已有页面补链：N 处
- 无页面，进入队列：N 个

## 模板变更摘要（Step 6）

| 模板文件 | 变更类型 | 说明 |
|---------|---------|------|
| local/template/<type>-schema.md | 加节/改节名/新建 | ... |

## 后续触发

- [ ] butler 内容队列（无页实体）
- [ ] EVV2（若骨架需同步更新）
```

## WU 说明

80 WU（建 pilot 30 / 评估+识别 15 / 扫描未链接 10 / 进化模板 10 / 补建+修链 10 / memory 5）。
