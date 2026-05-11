---
name: skill-butler-2
description: 人工智能简史 Wiki Butler 原子行动执行框架——WU计费、执行模板、fail条件；具体动作定义在 skills/atomic/ 目录
---

# SKILL W2: 原子行动执行框架

> 每轮只做一个原子动作。本 skill 定义执行规范（WU、输出格式、fail 条件）；可用动作的完整列表在 `skills/atomic/` 目录中动态查找。

---

## ⚠️ 页面写入铁律

**禁止直接用 Write/Edit 工具写 `wiki/public/pages/` 下的文件。**
所有页面操作必须通过以下脚本：

```bash
# 新建页面
python3 wiki/scripts/add_page.py SLUG - --summary "新增：SLUG" --author butler << 'EOF'
[完整页面内容]
EOF

# 编辑页面（须传入完整新内容；追加操作加 --enrich）
python3 wiki/scripts/edit_page.py SLUG - --summary "更新：SLUG" --author butler << 'EOF'
[完整新内容（必须保留旧版所有 ## 节）]
EOF
```

`edit_page.py` 内置保护：禁止丢失 frontmatter、禁止内容缩减超 40%（加 `--allow-shrink` 可覆盖）；同时自动调用 `record_revision.py` 记录修订历史和 `build_registry.py` 重建注册表。

---

## 动作目录（运行时查找）

**执行动作前，读取 `skills/atomic/` 目录获取可用动作列表。**

```bash
# 查看所有内容动作（NEW/QUO/LNK/SCN/BLK/IMG/FIX/MTD）
ls skills/atomic/{NEW,QUO,LNK,SCN,BLK,IMG,FIX,MTD}*.md 2>/dev/null | sort

# 查看某动作的完整定义
cat skills/atomic/NEW1-create-page.md

# 查看本项目的专属设定覆盖
cat skills/atomic/local/NEW1-create-page.md 2>/dev/null
```

**前缀含义**：

| 前缀 | 性质 | 说明 |
|------|------|------|
| `NEW` | 新建内容 | 创建或扩充页面 |
| `QUO` | 引文标注 | 添加 blockquote 和 PN 引注 |
| `LNK` | 链接管理 | 存根、断链、别名 |
| `SCN` | 扫描发现 | 发现缺失词条 |
| `BLK` | 批量操作 | 批量链接化、外部导入 |
| `IMG` | 配图 | 图片获取与生成 |
| `FIX` | 错误修复 | 恢复丢失内容（P0 最高优先级） |
| `MTD` | 方法论 | 方法论页（honglou 专用，本项目不适用）|

**内务动作（H 组）见 W10。**

---

## WU 计费概览

WU（工作量单位）从各动作文件的 frontmatter `wu` 字段读取。每轮目标 ≤ 1000 WU。

常用参考值（详情见各动作文件）：

| 动作 | WU |
|------|----|
| NEW1-create-page | 100 |
| NEW2-enrich-page | 50 |
| NEW3-enrich-quality | 30 |
| QUO1-add-quote | 20 |
| QUO2-add-pn-citations | 15 |
| QUO3-add-section | 30 |
| LNK1-stub | 40 |
| LNK2-fix-links | 10 |
| LNK3-add-alias | 5 |
| SCN1-discover | 50 |
| SCN2-chapter-scan | 120 |
| BLK3-wikilink-pass | 50 |
| FIX1~FIX3 | 2–3 |

---

## 执行规范

### 每轮输出模板

```
[R<N>] <动作代码> <动作名> | <目标词条> | <accept/fail/skip> | <简短说明>
WU: <消耗> | PN: <新增PN数> | diff: +<增加行>/-<删除行>
```

示例：
```
[R42] NEW1 create-page | 约翰·麦卡锡 | accept | 第1章人物，创建person页，4个h2节
WU: 100 | PN: 6 | diff: +85/-0

[R43] QUO2 add-pn-citations | 感知机 | accept | 为3条事实陈述补PN（005-012/023/041）
WU: 15 | PN: 3 | diff: +3/-3

[R44] LNK2 fix-links | 达特茅斯会议 | skip | broken link已有页面，无需修复
WU: 0 | skip reason: 目标页面已存在
```

### fail 条件

以下情况记 fail，**不写入页面文件**：

- corpus_search.py 无命中（0 条）
- PN 无法定位（ln2pn.py 报错）
- 尝试覆盖已有正文
- 页面 frontmatter 解析失败

---

## 动作选取优先级

1. **FIX 组**（P0）：check_size_loss.py 发现内容损失时，立即处理
2. **W1 queue.md P1**：corpus 命中充分的高优先级词条
3. **W1 queue.md P2**：常规内容建设
4. **SCN/BLK**：发现和批量任务，在队列为空时触发

---

## 相关 Skill

- [W0 总则](SKILL_W0_Butler总则.md)
- [W1 探索与队列](SKILL_W1_Butler探索与队列.md)
- [W3 质量标准](SKILL_W3_Butler质量标准.md)
- [W10 内务整理](SKILL_W10_Butler内务整理.md)
- [atomic/README.md](atomic/README.md) — 完整动作索引
- [atomic/local/_context.md](atomic/local/_context.md) — 本项目全局上下文
