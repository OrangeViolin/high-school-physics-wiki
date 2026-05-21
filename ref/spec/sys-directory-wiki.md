# Wiki 实例目录结构规范

本文档定义**子 wiki 实例**（`~/knowledge/<wiki>/`）的目录结构约定，并标注哪些目录/文件来自 memex 引擎（symlink 或继承）。

Memex 引擎自身的目录结构见 [`sys-directory-memex.md`](sys-directory-memex.md)。

**最终权威**：`CONSTITUTION.md §0.2`，本文档为补充说明。

---

## 1. 顶层结构

以下结构以 `CONSTITUTION.md §0.2` 为准：

```
wiki-root/
├── publish.sh                    # 发布脚本：打包资源 → docs/wiki/
├── CLAUDE.md                     # 入口文件，说明如何载入所有内容
├── LAW.md                        # 宪法之下的本地法律
├── README.md / CHANGELOG.md / .gitignore
│
├── corpus/                       # 原文语料（只读，不可修改）
├── docs/                         # 发布网站（git submodule，对应 GitHub Pages 仓库）
│   └── wiki/                     # publish.sh 的目标目录
│       ├── pages/                #   构建好的页面（.md 文件）
│       ├── history/              #   页面修订历史
│       ├── pages.json / pages.lite.json
│       ├── js/
│       │   └── local/            #   local/config/ 编译产物
│       └── index.html            #   引用 CDN memex.min.js
│
├── ref/                          # 本 wiki 参考文档
│   └── journal/                  #   调查记录（非 butler 日志）
├── logs/                         # 运行日志
│   ├── butler/                   #   butler 日志、队列
│   └── build/                    #   页面建立过程记录
├── data/                         # 核心数据资产
├── local/                        # 本地定制（进 git，见第3节）
├── private/                      # 私有内容（gitignored）
├── labs/                         # 实验性工作
├── tmp/                          # 临时数据（gitignored）
│
└── .claude/
    ├── settings.json
    ├── commands/                 # 斜杠命令（symlink 或本地）
    └── skills/                   # 目录；各 skill 文件单独 symlink → $MEMEX_ROOT/.claude/skills/
```

> **注**：部分 wiki 在根目录下还有 `wiki/scripts/`（本地脚本）和 `wiki/logs/`，这是实践中自然形成的，宪法 §0.2 未列入。

---

## 2. 重用 Memex 的部分

| 本 wiki 路径 | 来源 | 重用方式 |
|-------------|------|---------|
| `.claude/skills/<name>` | `$MEMEX_ROOT/.claude/skills/<name>` | 各 skill 文件单独 symlink（目录本身不是 symlink）|
| `skills/gene/` | `$MEMEX_ROOT/skills/gene/` | 读取（不复制）；本地扩展放 `local/gene/` |
| 引擎脚本 | `$MEMEX_ROOT/wiki/scripts/` | 直接调用（`python3 "$MEMEX_ROOT/wiki/scripts/add_page.py"`）|
| `CONSTITUTION.md` | `$MEMEX_ROOT/CONSTITUTION.md` | 不复制、不 symlink；CLAUDE.md 直接引用路径 |

**本 wiki 只覆盖，不复制**：需要调整引擎行为时，在 `local/` 下放覆盖文件，而非复制引擎文件到本 wiki。

---

## 3. `local/` 内部结构

`local/` 存放本 wiki 对引擎的定制，**进 git**：

```
local/
├── config.md                     # 核心配置（WIKI_LANG、PORT、WIKI_NAME、MEMEX_ROOT 等）
├── butler/                       # butler 专属扩展（chapter-map.md、自定义规则等）
├── gene/                         # 扩展基因（覆盖或补充 $MEMEX_ROOT/skills/gene/）
├── config/                       # 插件本地设定（→ publish → docs/wiki/js/local/*.min.js）
├── template/                     # 页面图式模板（由 MTD3 生成，<type>-schema.md）
├── script/                       # 本 wiki 特有脚本
├── skills/                       # 本 wiki 扩展的 skills
└── memory/                       # 本 wiki 积累的知识（Claude memory）
```

**关键约定**：
- 页面模板放 `local/template/`，**不放** `local/skills/template/` 或 `skills/templates/`
- 基因覆盖放 `local/gene/`，执行优先级：`local/gene/` > `$MEMEX_ROOT/skills/gene/local/`（模板，有占位符）> `$MEMEX_ROOT/skills/gene/`（通用基因）
- **初始化时**：从 `$MEMEX_ROOT/skills/gene/local/` 复制 `_context.md` 和所需基因模板到本 wiki 的 `local/gene/`，填写 `{{...}}` 占位符

---

## 4. `logs/` 内部结构

宪法 §0.2 定义的基线：

```
logs/
├── butler/                       # Butler 队列与运行日志
│   ├── queue.md                  #   内容任务队列
│   └── housekeeping_queue.md     #   内务任务队列
└── build/                        # 页面建立过程记录
```

实践中常见扩展（非宪法强制）：`daily/`（工作日志）、`lint/`（lint 输出）、`evolve/` 等。

**注**：RFC 处理日志在 `$MEMEX_ROOT/logs/rfc/`，不在各 wiki 实例的 `logs/` 下。

---

## 5. `corpus/` 内部结构

```
corpus/
├── raw/                          # 原始获取形态（PDF/TXT/EPUB，只读）
├── archive/                      # 分章/整理后的底本
│   ├── chapter/                  #   分章文件
│   └── full/                     #   整本版本
├── processed/                    # 清洗/校勘后的版本（可选）
└── reference/                    # 辅助资料（年表、底本对照等，可选）
```

各 wiki 可按内容形态调整（如单文件语料无需分章），保持 `raw/` + `archive/` 两层基线。

---

## 6. 决策树

不确定文件放哪里时：

```
要发布到 GitHub Pages 对外展示？
├── 是 → docs/wiki/（由 publish.sh 生成，不手工编辑）
└── 否
    ↓
是原始语料/底本，不应修改？
├── 是 → corpus/
└── 否
    ↓
是本 wiki 的技术规范或操作指南？
├── 是 → ref/（本 wiki 参考文档）
└── 否
    ↓
是对引擎基因/脚本/skill 的覆盖？
├── 是 → local/gene/ 或 local/script/ 或 local/skills/
└── 否
    ↓
是页面类型模板？
├── 是 → local/template/
└── 否
    ↓
是结构化数据（词表/映射/JSON）？
├── 是 → data/
└── 否
    ↓
是实验性/草稿？
├── 是 → labs/ 或 private/
└── 否 → ref/
```

---

## 7. 常见误区

| ❌ 错误 | ✅ 正确 |
|---------|---------|
| 复制引擎脚本到本 wiki | 用 symlink 或 local/ 覆盖 |
| 模板放 `local/skills/template/` | 放 `local/template/` |
| 基因覆盖放根目录 | 放 `local/gene/` |
| `local/` 不进 git | `local/` **进 git**（宪法 §0.2）|
| Butler 队列放根目录 | 放 `logs/butler/` |
| 工作日志放 `ref/` | 放 `logs/daily/` |

---

## 8. 初始化检查清单

BIRTH Phase 0-B（参见 `$MEMEX_ROOT/BIRTH.spec.md`）：

- [ ] 按宪法 §0.2 创建目录结构
- [ ] 在 CLAUDE.md 中引用 `$MEMEX_ROOT/CONSTITUTION.md`（不 symlink）
- [ ] 为每个需要的 skill 在 `.claude/skills/` 下建立单独 symlink
- [ ] 运行 `init_security.py` 生成 `.claude/settings.json`
- [ ] 确认 `.gitignore` 已排除 `private/`、`tmp/`

---

## 参考来源

- `CONSTITUTION.md §0.2` — 子 wiki 目录结构（最终权威）
- [`sys-directory-memex.md`](sys-directory-memex.md) — 引擎目录结构
- `BIRTH.spec.md` Phase 0-B — 初始化流程
