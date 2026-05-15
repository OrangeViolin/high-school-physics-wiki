# Skill 工程化标准

定义 Memex 生态中所有 Skill 文档的质量标准、结构规范和最佳实践。

---

## 1. 质量等级

| 等级 | 标签 | 含义 | 验收标准 |
|------|------|------|----------|
| ★★★ | `stable` | 稳定 | 经过 ≥3 次真实使用验证，所有步骤可复现 |
| ★★☆ | `beta` | 可用 | 经过 ≥1 次验证，核心路径通过 |
| ★☆☆ | `draft` | 草稿 | 结构完整但未经实战检验 |

所有 Skill 必须标注质量等级（在 frontmatter 或文件首行注释中）。

---

## 2. 文件结构

### 2.1 标准模板

```markdown
---
name: skill-name              # 全局唯一，短横杠连接
title: Skill 中文标题          # 可选
description: 一句话说明        # 必要，what + when 的完整句子
wu: N                         # 可选，预估工作量（分钟）
scope: <project-name>         # 可选，适用项目
sources: [<project>]          # 可选，来源项目
---

# Skill 标题

> 一句话说明什么场景用这个 Skill。

---

## 执行步骤

### 1. 第一步

- [ ] 检查前置条件
- [ ] 执行操作
- [ ] 验证结果

### 2. 第二步

...

---

## 完成条件

- [ ] 条件 1 已满足
- [ ] 条件 2 已满足
```

### 2.2 章节顺序

1. **标题 + 一句话简介** — 用户判断"这个 Skill 是否解决我当前问题"
2. **执行步骤** — 按时间顺序的操作说明
3. **完成条件** — checklist，确认完成后才能结束

不应包含：大量背景说明、设计决策讨论、未经验证的备选方案。

---

## 3. 命名与组织

### 3.1 文件命名

```
分类前缀_NNN-英文-kebab-slug.md
```

| 前缀 | 类别 | 示例 |
|------|------|------|
| `AFF` | 关联归属 | `AFF1-affiliation-infer.md` |
| `BLK` | 批量操作 | `BLK1-bulk-wikilink.md` |
| `CHK` | 检查核验 | `CHK1-pn-verify.md` |
| `NEW` | 新增创建 | `NEW1-create-page.md` |
| `PRE` | 预处理 | `PRE7-chapter-pn-assign.md` |
| `RCH` | 研究调研 | `RCH1-research-topic.md` |
| `ADM` | 管理决策 | `ADM1-rfc-evaluate.md` |

前缀和编号构成全局唯一标识（如 `ADM1`），用于 butler 队列引用。

### 3.2 存放位置

| 类型 | 位置 |
|------|------|
| 通用原子动作 | `skills/atomic/<前缀><编号>-<slug>.md` |
| 复合 SKILL | `skills/SKILL_<编号><分类>.md` |
| 项目专用 | `skills/atomic/local/<前缀><编号>-<slug>.md` |
| 项目复合 SKILL | `skills/local/SKILL_<编号><分类>.md` |

### 3.3 编号规则

- 编号在各前缀内独立（`NEW1`、`NEW2`、`NEW3`…）
- 编号不因文件删除而补位（避免引用断裂）
- 不同前缀的编号无关联

---

## 4. 写作规范

### 4.1 语言

- 执行步骤使用**祈使句**（"创建…"、"运行…"、"验证…"）
- 避免第一人称（"我建议…"）和模糊修饰（"最好…"、"通常…"）
- 命令／脚本直接给出可复制代码块，不要只描述"运行 X 脚本"

### 4.2 步骤粒度

- 每条步骤应当是**一个不可再分的操作**或**一组紧密关联的操作**
- 单步描述不超过 5 行
- 如需判断分支，用 checklist 子项或分步骤展开

### 4.3 脚本引用

直接给出可执行的 shell 命令：

```bash
python3 wiki/scripts/build_registry.py wiki/public/pages --out wiki/public/pages.json
```

避免仅写"运行构建脚本"，除非上下文已明确。

### 4.4 检查清单

每篇 Skill 末尾以 checklist 形式列出**完成条件**，确保执行者知道何时结束：

```markdown
## 完成条件

- [ ] 注册表已重建
- [ ] 前端刷新可见新页面
- [ ] 无 lint 报错
```

---

## 5. 生命周期管理

### 5.1 创建

- 先确认同一功能没有已有 Skill（搜索 `skills/atomic/` 和 `skills/`）
- 使用标准模板创建

### 5.2 审查

每篇 Skill 在一轮真实使用后应回检：
- 步骤是否完整可复现？
- 命令是否仍有效？
- 有无遗漏的前置条件？

### 5.3 废弃

Skill 不再适用时：
- 在 frontmatter 添加 `status: deprecated`，注明替代者
- 不要在文件中移除内容和留空
- 清理但勒队列中对已废弃 Skill 的引用

---

## 6. 与 Butler 的关联

Butler 在执行原子动作时按以下规则读取 Skill：

1. 项目专属位置优先：`skills/atomic/local/<name>.md` 优先于 `skills/atomic/<name>.md`
2. 但勒 W2 步骤直接引用技能名称（如 `NEW1-create-page`）
3. Skill 的 `wu`（工作量，分钟）字段影响但勒的调度顺序

---

## 7. 反思与规则沉淀

Butler 每 N 轮（推荐 29 轮）执行一次 W5 反思，扫描 actions 日志识别系统性问题。以下模式分类和规则格式来自跨项目实践。

### 7.1 反思模式分类（A-H）

每次反思从 8 个维度检视：

| 维度 | 代码 | 检视内容 |
|------|------|----------|
| 失败聚集 | **A** | 同 action type 连续失败 → 前置条件过松？页面类型不适用？ |
| 成功规则化 | **B** | 某类操作反复成功且质量明显提升 → 应写入常规流程 |
| 阈值失调 | **C** | 队列积压 >50 条 → 发现频率过高；stub 占比 >40% → enrich 不足 |
| 质量抽查 | **D** | 随机抽 5 页逐项 Q-check，发现系统性问题写入规则 KB |
| 跨项目借鉴 | **E** | 扫描其他 Wiki 的 Skill 库，评估可移植性 |
| 编辑错误 | **F** | 检查近期操作的已知错误模式（格式错误、捏造引文、覆盖内容） |
| 架构检查 | **G** | 评估总页数、质量分布、覆盖率等指标，提案架构调整 |
| Dream Round | **H** | 每 3 次反思触发一次，从 reflect 语料归纳动作库空白，提案新原子动作 |

**保守原则**：
- 每次反思 ≤3 条规则修订（E/G/H 类另计）
- 优先改阈值，次之改流程，最后改结构
- 架构提案（G 类）必须暂停等待用户确认
- Dream Round 提案（H 类）不自动落地，写入提案池待批准
- 同一需求在日志中至少出现 3 次才有资格提案

### 7.2 规则知识库（quality_rules.md）格式

从反思中提炼的系统性规则采用结构化格式沉淀：

```markdown
## 规则 QR-N（YYYY-MM-DD 从 W5 R<轮次> 反思）

**适用类型**：[页面类型，如 person / concept / 全部]
**问题**：[描述问题现象]
**规则**：[具体可操作规则]
**来源**：R<轮次> W5 反思，<证据>
```

每条规则用 `QR-<序号>` 标识，独立文件存放于 `logs/butler/quality_rules.md`。Butler 的 Q-check 在 W3 标准基础上同时比对这些规则。

## 参考来源

- shiji-kb `doc/workflow/开发工作流程.md` §10.7 Skill 工程化
- shiji-kb `skills/SKILL_10f_Skill的提炼与转化.md`
- three-body `skills/SKILL_W5_Butler反思与自改.md`
- three-body `wiki/logs/butler/quality_rules.md`
- Memex `skills/SKILL_W2_Butler原子行动.md`
