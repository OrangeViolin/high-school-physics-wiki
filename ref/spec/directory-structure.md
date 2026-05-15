# 目录结构规范

本文档定义 Memex 各层级（引擎 / 子 Wiki）的目录结构约定和决策规则。

**宪法优先**：子 Wiki 目录布局以 `CONSTITUTION.md §0.2` 为最终权威，本文档仅做补充说明和决策指南。

---

## 1. 分层结构

Memex 项目分为两层：

| 层级 | 位置 | 说明 |
|------|------|------|
| **引擎** | `$MEMEX_ROOT`（`~/memex/`）| 共享引擎、全局规范、ref 文档、原子动作 |
| **子 Wiki** | `~/knowledge/<wiki>/` | 独有内容、本地配置、构建产物 |

各层目录结构不同，下文分别说明。

---

## 2. 子 Wiki 目录结构

以 **`CONSTITUTION.md §0.2`** 为准：

```
wiki-root/
├── publish.sh               # 发布脚本
├── .claude/                  # Claude 配置
│   ├── settings.json
│   ├── commands/
│   └── skills/               # symlinks → $MEMEX_ROOT/.claude/skills/
├── corpus/                   # 原文语料（只读，不可修改）
├── docs/                     # 发布网站（git submodule）
│   └── wiki/
│       ├── pages/
│       ├── history/
│       ├── pages.json / pages.lite.json
│       ├── js/local/
│       └── index.html
├── ref/                      # 项目参考文档
├── logs/                     # 运行日志
│   ├── butler/               #   但勒日志、队列
│   └── build/                #   页面建立过程记录
├── data/                     # 核心数据资产
├── private/                  # 本地数据（gitignored）
├── labs/                     # 实验性工作
├── tmp/                      # 临时数据
├── local/                    # 本地定制（git 跟踪）
│   ├── atomic/               #   扩展原子动作
│   ├── config/               #   插件本地设定
│   ├── script/               #   本地脚本
│   ├── skills/               #   扩展 skills
│   └── memory/               #   本地积累知识
├── README.md / CHANGELOG.md
├── CLAUDE.md / LAW.md
└── .gitignore
```

> 完整定义见 `CONSTITUTION.md §0.2`。此处不重复，仅做索引。

---

## 3. Memex 引擎目录结构

引擎目录 `$MEMEX_ROOT` 的结构：

```
$MEMEX_ROOT/
├── CONSTITUTION.md           # 全局宪法
├── CLAUDE.md                 # 引擎 Claude 规则
├── README.md / CHANGELOG.md
│
├── ref/                      # 全局规范与参考
│   ├── spec/                 #   技术规范
│   │   ├── framework.md      #   Memex 框架概述
│   │   ├── purple-numbers.md #   Purple Numbers 规范
│   │   ├── directory-structure.md # 本文档
│   │   ├── skill-standards.md #   Skill 工程化标准
│   │   ├── rfc-process.md    #   RFC 流程
│   │   ├── i18n.md           #   国际化指南
│   │   ├── quality-levels.md #   质量等级定义
│   │   ├── dual-env-design.md #   双环境设计
│   │   └── common-ports.md   #   端口分配
│   └── rfc/                  #   RFC 文档
│
├── summary/                 # 架构演化、设计决策记录
│
├── wiki/                     # 共享引擎
│   ├── public/               #   SPA 前端
│   │   ├── plugins/          #     引擎插件
│   │   └── js/               #     JS 核心
│   ├── scripts/              #   引擎脚本
│   │   ├── butler/           #     但勒脚本
│   │   └── ...
│   ├── server/               #   开发服务器
│   └── wiki.sh               #   本地预览
│
├── skills/                   # 全局 Skill 文档
│   ├── atomic/               #   原子动作
│   └── SKILL_*.md            #   复合 SKILL
│
├── logs/                     # 引擎运行日志
├── local/                    # 引擎本地配置
├── data/                     # 引擎数据资产
│
├── docs/                     # 引擎文档站（可选）
├── corpus/                   # 引擎语料（可选）
├── private/                  # 私有内容（gitignored）
│
├── .claude/
│   └── skills/               # 全局 skills（子 wiki symlink 来源）
│
├── CONSTITUTION.md / CLAUDE.md
├── BIOS.spec.md / TODO.md
└── .gitignore
```

---

## 4. 目录职责矩阵

| 目录 | 受众 | 成熟度 | 版本控制 | 发布 |
|------|------|--------|----------|------|
| `corpus/` | 内部 | 原始/不可变 | 进 git | 不发布 |
| `docs/` | 外部用户 | 已定稿 | 进 git | GitHub Pages |
| `ref/` | 项目团队 | 推荐/规范 | 进 git | 不发布 |
| `logs/` | 内部 | 工具输出 | 进 git | 不发布 |
| `data/` | 内部 | 结构化资产 | 进 git | 选择性 |
| `local/` | 本 wiki | 定制配置 | **进 git** | 构建后随 docs/ |
| `private/` | 私有 | 草稿 | **不进 git** | — |
| `labs/` | 内部 | 实验性 | 进 git | 不发布 |
| `tmp/` | 内部 | 临时 | **不进 git** | — |

### 4.1 `corpus/` 内部结构

`corpus/` 存放原始语料及衍生版本，按处理阶段分层：

```
corpus/
├── raw/                      # 原始获取形态（PDF/TXT/EPUB，不可修改）
├── archive/                  # 分章/整理后的底本版本
│   ├── chapter/              #   分章文件（按章/卷/回拆分）
│   └── full/                 #   整本版本
├── processed/                # 经过清洗/校勘后的版本（可选）
└── reference/                # 参考资料（年表、底本对照等，可选）
```

各层规则：
- `raw/` — **只读**，原始获取的形态，不做任何修改
- `archive/` — 按内容结构拆分后的底本，是标注/分析的基础
- `processed/` — 经过清洗、校勘、格式化后的衍生版本
- `reference/` — 辅助工具资料（年表、地图、对照表等），不直接参与文本分析

各 wiki 可根据内容形态灵活调整（如 ai-history 语料为单文件，无需分章；tongjian 按卷保存），保持 `raw/` + `archive/` 两层基线即可。

---

## 5. 决策树

不确定文件放哪里时，按以下顺序判断：

```
文件要发布到 GitHub Pages 对外展示？
├── 是 → docs/
└── 否
    ↓
是原始语料/底本，不应修改？
├── 是 → corpus/
└── 否
    ↓
是技术规范、设计决策、操作指南？
├── 是 → ref/spec/
└── 否
    ↓
是工具/脚本的一次性输出？
├── 是 → logs/（临时）或 ref/（长期保留）
└── 否
    ↓
是结构化数据（词表、映射、TSV/JSON）？
├── 是 → data/
└── 否
    ↓
是实验性/草稿性质内容？
├── 是 → labs/ 或 private/
└── 否 → ref/
```

### 常见误区

| ❌ 错误 | ✅ 正确 |
|---------|---------|
| 工作日志放 `docs/` | 放 `logs/daily/` |
| 技术规范放 `docs/` | 放 `ref/spec/` |
| 草稿直接放根目录 | 放 `private/` 或 `labs/` |
| 脚本输出混在 `data/` | 工具输出放 `logs/`，资产放 `data/` |
| `local/` 配置不进 git | `local/` **进 git**（宪法 §0.2） |
| 但勒队列放根目录 | 放 `logs/butler/`（宪法 §0.2） |

---

## 6. `logs/` 内部结构

```
logs/
├── daily/                   # 每日工作日志
│   └── YYYY-MM-DD.md
├── butler/                  # 但勒队列、锁、计数器
│   ├── queue.md             #   内容任务队列
│   ├── housekeeping_queue.md #   内务任务队列
│   ├── round_counter.txt    #   轮次计数器
│   ├── queue_done.md        #   已完成内容归档
│   ├── housekeeping_done.md #   已完成内务归档
│   ├── round_<N>.lock       #   轮次锁
│   ├── round_counter.lock   #   计数器互斥锁
│   └── *.log                #   但勒运行日志
├── lint/                    # Lint 工具输出
├── build/                   # 页面建立过程记录
└── reports/                 # 周期报告
    ├── weekly/
    └── monthly/
```

---

## 7. 子 Wiki 初始化

BIOS Phase 0-B 执行（参见 `BIOS.spec.md`）：

- [ ] 按宪法 §0.2 创建目录结构
- [ ] 确认 `docs/` 的 git submodule 关系
- [ ] 运行 `init_security.py` 生成 `.claude/settings.json`
- [ ] 检查 `.gitignore` 已排除 `private/`、`tmp/` 等

---

## 参考来源

- `CONSTITUTION.md §0.2` — 子 Wiki 目录结构（最终权威）
- `BIOS.spec.md` Phase 0-B — 初始化流程
- shiji-kb `doc/README.md` — 目录职责定义
- shiji-kb `doc/workflow/开发工作流程.md` §13 — 文件组织规范
