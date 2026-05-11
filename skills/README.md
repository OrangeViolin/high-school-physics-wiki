# skills/ — Butler 工作规范与知识库

本目录存放 Butler 自动化运维的所有工作规范文件（SKILL 系列）和原子任务库。

## 目录结构

```
skills/
├── README.md               # 本文件
├── atomic/                 # 原子任务定义库（跨项目通用）
│   ├── README.md
│   ├── A*.md               # A 组：内容创建
│   ├── B*.md               # B 组：引文与 PN
│   ├── C*.md               # C 组：存根与链接
│   ├── D*.md               # D 组：发现
│   ├── E*.md               # E 组：批量操作
│   ├── G*.md               # G 组：配图
│   ├── H*.md               # H 组：内务整理（Housekeeping）
│   ├── R*.md               # R 组：错误修复
│   ├── S*.md               # S 组：方法论页（特殊）
│   └── local/              # 本项目专属设定与约定
│       ├── README.md
│       ├── _context.md     # 全局上下文（PN格式/工具/类型/质量标准）
│       └── *.md            # 各动作的本项目特殊设定
├── SKILL_W0_Butler总则.md
├── SKILL_W1_Butler探索与队列.md
├── SKILL_W2_Butler原子行动.md   # 旧版（保留兼容）
├── SKILL_W3_Butler质量标准.md
├── SKILL_W4_Butler评估与检验.md
├── SKILL_W5_Butler反思与自改.md
├── SKILL_W6_Butler原文标注规范.md
├── SKILL_W7_引文真实性核验.md
├── SKILL_W9_Butler页面图式反思.md
├── SKILL_W10_Butler内务整理.md  # 旧版（保留兼容）
├── SKILL_W10c_词汇链接化.md
├── SKILL_W10e_原文溯源增补.md
├── SKILL_W10f_断链新建条目.md
├── SKILL_W10l_引文PN一致性.md
├── SKILL_H0_移植清单.md
└── SKILL_PDF校勘流程.md
```

## 新旧关系

- `SKILL_W2_Butler原子行动.md`：旧版原子行动文件，继续有效（优先级较高）
- `atomic/`：新版分离式原子任务库，包含跨 wiki 汇总的所有动作定义
- 两者并存期间，执行时以 `SKILL_W2` 为准；`atomic/` 作为参考和扩展来源

## 读取顺序（Butler 调度时）

1. `SKILL_W0` 总则
2. `SKILL_W1` 探索与队列
3. `SKILL_W2` 原子行动（或 `atomic/` 中的对应文件）
4. `SKILL_W3` 质量标准
5. `SKILL_W4` 评估与检验
6. `atomic/local/_context.md`（本项目全局上下文）
