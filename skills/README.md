# skills/ — Butler 工作规范与知识库

本目录存放 Butler 自动化运维的所有工作规范文件（SKILL 系列）和原子任务库。

## 目录结构

```
skills/
├── README.md               # 本文件
├── gene/                   # 基因库（跨项目通用，367 个动作，364 活跃）
│   ├── README.md           # 前缀体系与动作完整索引
│   ├── ADM*.md             # ADM 组：memex 治理（RFC）
│   ├── AFF*.md             # AFF 组：机构关联
│   ├── APP*.md             # APP 组：应用构造
│   ├── BLK*.md             # BLK 组：批量操作
│   ├── CHK*.md             # CHK 组：质检清单
│   ├── COR*.md             # COR 组：语料校勘
│   ├── CRR*.md             # CRR 组：实体审查纠错
│   ├── EVT*.md             # EVT 组：事件提取
│   ├── FIX*.md             # FIX 组：错误修复（P0）
│   ├── FLD*.md             # FLD 组：字段/标签维护
│   ├── HKP*.md             # HKP 组：内务运维
│   ├── IMG*.md             # IMG 组：配图
│   ├── KLG*.md             # KLG 组：知识库管驭
│   ├── LNK*.md             # LNK 组：链接管理
│   ├── LNT*.md             # LNT 组：格式检查
│   ├── MEA*.md             # MEA 组：度量统计
│   ├── MTD*.md             # MTD 组：方法论
│   ├── NER*.md             # NER 组：实体消歧与分类
│   ├── NEW*.md             # NEW 组：新建页面
│   ├── ONT*.md             # ONT 组：本体构造
│   ├── PRE*.md             # PRE 组：预处理
│   ├── PRJ*.md             # PRJ 组：项目管理
│   ├── QLT*.md             # QLT 组：质量审计
│   ├── QUO*.md             # QUO 组：引文标注
│   ├── RCH*.md             # RCH 组：深化丰富
│   ├── REL*.md             # REL 组：关系构建
│   ├── RFT*.md             # RFT 组：重构整理
│   ├── RHT*.md             # RHT 组：修辞标注
│   ├── RSN*.md             # RSN 组：逻辑推理
│   ├── RUL*.md             # RUL 组：规则积累
│   ├── SAF*.md             # SAF 组：项目安全
│   ├── SCN*.md             # SCN 组：扫描发现
│   ├── SKL*.md             # SKL 组：技能
│   ├── SRH*.md             # SRH 组：搜索索引
│   ├── STC*.md             # STC 组：结构分析
│   ├── DSG*.md             # DSG 组：设计
│   └── local/              # 本项目专属设定与约定
│       ├── README.md
│       ├── _context.md     # 全局上下文（PN格式/工具/类型/质量标准）
│       ├── _script-status.md  # 脚本可用状态清单
│       └── *.md            # 各动作的本项目特殊设定
├── butler/                 # /butler skill 入口
│   ├── SKILL.md            # 管家启动规范（授权声明/启动流程/关键规则）
│   └── local/
│       ├── README.md
│       └── config.md       # 本项目路径与实例配置（需手动填写）
├── SKILL_W0_Butler管家总则.md
├── SKILL_W1_Butler探索队列.md
├── SKILL_W2_Butler基因表达.md
├── SKILL_W3_Butler质量标准.md
├── SKILL_W4_Butler评估检验.md
├── SKILL_W5_Butler反思自改.md
├── SKILL_W6_Butler标注规范.md
├── SKILL_W7_Butler幻觉控制.md
├── SKILL_W9_Butler图式反思.md
└── SKILL_W10_Butler内务整理.md
```

> PDF→corpus 校勘 workflow 见 [ref/spec/workflow-pdf-collation.md](../ref/spec/workflow-pdf-collation.md)。

## 关系说明

- `SKILL_W0–W10`：Butler 工作规范主干，定义调度逻辑、质量标准、评估流程等
- `gene/`：原子任务库，收录 367 个（364 活跃）跨 wiki 通用基因定义，是 W2 基因表达阶段的执行素材
- `gene/local/`：本项目的动作覆盖层，`_context.md` 提供全局上下文，各动作覆盖文件优先于 gene/ 中的通用定义
- `butler/SKILL.md`：`/butler` skill 入口，包含授权声明、启动流程与关键规则；路径由 `butler/local/config.md` 配置

## 读取顺序（Butler 调度时）

1. `SKILL_W0` 总则
2. `SKILL_W1` 探索与队列
3. `SKILL_W2` 基因表达（执行时从 `gene/<action>.md` 读取具体动作定义）
4. `SKILL_W3` 质量标准
5. `SKILL_W4` 评估与检验
6. `gene/local/_context.md`（本项目全局上下文）
