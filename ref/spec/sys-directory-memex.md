# Memex 引擎目录结构规范

本文档定义 **memex 引擎自身**（`$MEMEX_ROOT`）的目录结构约定。

子 Wiki 实例的目录结构见 [`sys-directory-wiki.md`](sys-directory-wiki.md)。

---

## 1. 顶层结构

```
$MEMEX_ROOT/                      # 通常为 ~/work/knowledge/memex/
├── CONSTITUTION.md               # 全局宪法（最终权威）
├── CLAUDE.md                     # 引擎 Claude 规则
├── BIRTH.spec.md                  # 子 wiki 启动流程模板
├── README.md / CHANGELOG.md
│
├── ref/                          # 全局规范与参考文档
│   ├── spec/                     #   技术规范（见第2节）
│   ├── rfc/                      #   memex 自身提交的 RFC 提案文档
│   └── summary/                  #   技术架构摘要
│
├── skills/                       # 全局 Skill 定义（见第3节）
│   ├── gene/                     #   原子基因库（313+ 个基因）
│   └── SKILL_W*.md               #   复合 butler skill
│
├── wiki/                         # 共享引擎代码
│   ├── public/                   #   SPA 前端（plugins/、js/）
│   ├── scripts/                  #   引擎脚本（butler/、gene/ 等）
│   ├── server/                   #   开发服务器
│   ├── templates/                #   页面模板
│   ├── tests/                    #   引擎测试
│   └── wiki.sh                   #   本地预览入口
│
├── scripts/                      # 引擎维护脚本（基因管理等）
│   └── gene/                     #   基因库辅助脚本
│
├── docs/                         # 引擎构建产物
│   └── dist/                     #   编译后的 SPA 前端（JS/CSS/plugins，供各 wiki CDN 引用）
│
├── logs/                         # 引擎运行日志
│   ├── daily/                    #   日志
│   └── rfc/                      #   当前 RFC 日志（见第4节，uppercase 命名）
│
├── local/                        # 引擎本地配置（进 git）
├── private/                      # 私有内容（gitignored）
│
└── .claude/
    └── skills/                   # 全局 skills（子 wiki 单独 symlink 各文件）
```

---

## 2. `ref/spec/` 内部约定

`ref/spec/` 是**全局规范文档**的唯一存放位置，按前缀分类：

| 前缀 | 内容 | 示例 |
|------|------|------|
| `sys-` | 系统/目录结构规范 | `sys-directory-memex.md` |
| `data-` | 数据格式规范（PN、history、K值等）| `data-pn.md` |
| `quality-` | 质量标准 | `quality-levels.md` |
| `content-` | 内容写作规范 | `content-classical-text.md` |
| `meta-` | 框架/流程规范 | `meta-rfc.md` |
| `workflow-` | 跨步骤操作流程 | `workflow-premium-page-build.md` |
| `skill-` | Skill 工程标准 | `skill-commit-gate.md` |

**关键约定**：
- `workflow-*.md` 放 `ref/spec/`，**不放** `skills/workflow/`（该目录不存在）
- 引擎技术规范放 `ref/spec/`；RFC 日志放 `logs/rfc/`；基因定义放 `skills/gene/`

---

## 3. `skills/` 内部约定

```
skills/
├── gene/                         # 原子基因库
│   ├── README.md                 #   索引 + 统计（每次新增基因后更新）
│   ├── {PREFIX}{N}-{slug}.md    #   基因定义文件
│   └── local/                   #   wiki 实例起始模板（含 _context.md、各基因覆盖模板）
├── SKILL_W0_Butler总则.md        # 复合 butler skill（W0–W10）
├── SKILL_W1_*.md
└── ...
```

**命名约定**：
- 基因文件名：`前缀大写 + 序号 + 连字符 + slug`（如 `QUO21-pn-sentence-alignment-check.md`）
- 序号不复用（即使删除也保留空位，避免跨项目引用错位）
- 新基因加入后必须更新 `gene/README.md` 统计行

---

## 4. RFC 相关目录约定

两个目录职责完全不同：

| 目录 | 职责 | 命名格式 |
|------|------|---------|
| `ref/rfc/` | memex **自身**提交的 RFC 提案文档 | `rfc-memex-{NNNN}-{slug}.md` |
| `logs/rfc/` | **所有来源** RFC 的 ADM 处理日志（包括 memex、aima、shiji-kb 等）| `RFC-{wiki}-{NNNN}.md` |

`logs/rfc/` 日志由 `/rfc-process` skill 维护，每条包含 ADM1（评审）、ADM2（实施）、ADM3（Review）三节。

---

## 5. 常见误区

| ❌ 错误 | ✅ 正确 |
|---------|---------|
| workflow 文档放 `skills/workflow/` | 放 `ref/spec/workflow-*.md` |
| 基因统计不更新 | 新增/删除基因后立即更新 `gene/README.md` 统计行 |
| RFC 处理日志放 `ref/rfc/` | `logs/rfc/` 才是 ADM 处理日志；`ref/rfc/` 是 memex 自己的提案文档 |
| 引擎规范放根目录 | 放 `ref/spec/` |
