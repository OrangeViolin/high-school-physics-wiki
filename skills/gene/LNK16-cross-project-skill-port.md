---
id: LNK16-cross-project-skill-port
group: LNK
wu: 20
diff_limit: 每轮≤5个技能文件移植
sources: [shiji-kb]
scope: general
applicable: true
origin: three-body→ai-history 技能迁移实践；发现不同项目的"local/"覆盖机制可以解决项目差异，但迁移时需要校验字段名/路径/命令是否适配；2026-04 实践
tags: [edit]
born: 2026-05-12---

# LNK16 cross-project-skill-port — 跨项目技能移植

**定义**：将一个 wiki 项目中成熟的基因文件移植到另一个 wiki 项目，通过检查字段名差异、路径差异、命令差异，生成 `skills/gene/local/` 下的覆盖文件（或确认直接可用），完成技能迁移。

## 为什么需要此动作

不同 wiki 项目（ai-history / honglou / three-body）在以下方面存在差异：
- **路径约定**：语料目录名不同（corpus/ vs text/）
- **脚本命名**：edit_page.py 参数可能不同
- **Frontmatter 字段**：各项目扩展不同字段
- **PN 格式**：三体用 `B-CC-PPP`，红楼用 `回-段`

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


直接复制技能文件会导致代码示例不适用。`local/` 覆盖机制允许只修改差异部分，保留通用逻辑。

## 移植流程

```
步骤1：选择源技能文件
  确认源技能 applicable: true（或在源项目中实际使用过）

步骤2：差异分析
  对比源项目与目标项目的：
  - 路径约定（CLAUDE.md 和 scripts/ 查看）
  - Frontmatter 字段（schema 对比）
  - 脚本命令差异（查看 CLAUDE.md 工作流节）
  - PN 格式（查看 QUO 相关文档）

步骤3：决策分支
  → 无差异：直接将源文件纳入目标项目技能库（applicable更新）
  → 有差异：创建 skills/gene/local/[原ID].md 覆盖文件

步骤4：创建覆盖文件
  只写需要修改的部分，在文件头注明 "覆盖自 [原ID]"

步骤5：验证
  按覆盖文件执行一次该技能，确认路径/命令可用
```

## 差异分析检查清单

```python
# 差异检查项（移植前逐一确认）
PORTING_CHECKLIST = [
    ('路径', 'wiki/corpus 是否存在', 'docs/wiki/pages 是否存在'),
    ('脚本', 'edit_page.py 参数格式', 'add_page.py 调用方式'),
    ('字段', 'type 的合法值域', 'frontmatter 扩展字段'),
    ('PN',   'PN 格式定义', 'PN 解析函数'),
    ('日志', 'butler log 路径', 'W5 反思文件路径'),
    ('构建', 'build_registry.py 命令', 'publish.sh 路径'),
]
```

## 覆盖文件格式

```markdown
---
id: [原ID]
overrides: [源项目]/[原ID]   # 标记覆盖来源
applicable: true              # 本项目适用
port_date: 2026-04-XX
port_changes:                 # 列出变更点
  - "corpus_dir: wiki/corpus → wiki/text"
  - "PN格式: B-CC-PPP → 回-段"
---

# 覆盖说明

仅覆盖以下部分，其余逻辑与原版相同：

## [需覆盖的节]

[项目特定的内容]
```

## 技能库同步策略

```
单向同步（推荐）：
  通用技能（FIX/QUO/HKP等）从"最先使用的项目"为基准
  各项目 local/ 目录保存项目特定覆盖

双向同步（谨慎）：
  当目标项目对某技能有改进时，反向提交到源项目
  需人工审核，避免破坏其他项目的 local/ 覆盖
```

## 移植优先级建议

| 技能前缀 | 移植优先级 | 理由 |
|---------|-----------|------|
| FIX | 高 | 修复类动作通常跨项目适用 |
| HKP | 高 | 管理类动作逻辑通用 |
| QUO | 中 | PN 格式差异需覆盖 |
| NEW | 低 | 页面结构差异较大 |
| PRE | 低 | 依赖项目特定脚本 |

## 已知陷阱

| 陷阱 | 说明 | 解决 |
|------|------|------|
| 覆盖文件写完整内容 | 覆盖文件变成原文件的副本 | 只写变更部分 |
| 忘记更新 applicable | 源文件 applicable: false 直接移植 | 移植时必须重新评估 |
| 路径硬编码 | 技能文件中硬编码了源项目路径 | 使用变量或检查清单 |

## WU 说明

20 WU（含差异分析 8 WU + 覆盖文件撰写 8 WU + 验证 4 WU）。每增加一个技能文件 +5 WU。