---
id: SKL1-skill-page-build
group: SKL
wu: 150
diff_limit: 100行
sources: [any-rulebook-corpus]
applicable: true
scope: general
tags: [skill-page, rule-formalize, type-system]
born: 2026-06-01
---

# SKL1 skill-page-build — 程序型规则页生成

**定义**：从语料中提取一组**可机器执行的规则**，按目标 quality 档位（basic / standard / featured）生成 type=skill 页面。同一基因覆盖建页与升档全流程，按 `target_quality` 参数分支。

适用语料：投资策略书、交易系统手册、医疗诊断流程、法律审查清单、运维 runbook —— 任何"输入 → 规则集 → 输出"型程序化知识。

## 前置条件

- 目标 slug 在 `queue.md` P1/P2，或显式传入
- 目标 wiki `local/template/skill-schema.md` 存在（缺失则退出，提示用户先建模板）
- 目标 wiki `local/data/field_dictionary.md` 存在（standard 档及以上需要）
- 语料搜索能定位"规则总纲段落 + 每条规则原文段落"，PN 命中 ≥ 3

## 前置读 LAW

执行前先读目标 wiki 的 `LAW.md`：
- **§三 PN 映射规则**
- **§五 slug 命名规范**

## 执行步骤

### Step 1 — 语料搜索（共用）

```bash
WIKI_ROOT=$PWD python3 "$MEMEX_ROOT/wiki/scripts/butler/corpus_search.py" "{规则名}" --max 15
```

至少要定位到：
- 1 条**总纲** PN（规则整体提出的段落）
- 每条规则各 1 条**规则原文** PN

⚠️ 只能使用 corpus_search.py 返回的 PN，禁止自行推导。

### Step 2 — 加载 schema 与字段字典

```bash
test -f local/template/skill-schema.md || { echo "缺 skill-schema.md，退出"; exit 1; }
cat local/template/skill-schema.md
# standard 档及以上还需读：
test -f local/data/field_dictionary.md && cat local/data/field_dictionary.md
```

### Step 3 — 按 target_quality 分档填充

> **铁律：每句有据**。所有断言必须有 PN 或可推断的来源；§5 失效条件必须**来自书中明确提及**或**链接到本 wiki 内已建好的 case 页**，不允许 LLM 臆造。

| 目标档位 | 必填节 |
|---|---|
| **basic** | §1 元信息、§2 原文依据（总纲 PN + 每条规则 PN）、§3 人读规则表 |
| **standard** | basic + §4 机读伪代码、§5 失效条件、§7 调优参数、§8 依赖关联 |
| **featured** | standard + §6 历史表现（链接已有文献/事件页）、§9 修订记录 |

**§4 机读伪代码字段**（standard 档起强制）：

```yaml
skill: <id>
version: 0.1
inputs: {universe, as_of_date, ...}
required_data: [<field_name>, ...]   # 每个字段必须在 field_dictionary.md
pre_filter: [...]
filters:
  - {id: F1_name, expr: ..., rationale: ...}   # 与 §3 表格逐行对应
combine: AND_ALL | AND_N_OF_M | ...
actions: {on_pass: [...], on_fail: [...]}
outputs: {passed: [...], rejection_reasons: {...}}
```

### Step 4 — 写入并 record_revision

```bash
WIKI_ROOT=$PWD python3 "$MEMEX_ROOT/wiki/scripts/add_page.py" {slug} - \
  --summary "SKL1: 新建 skill 页 {label}，{quality} 档" << 'EOF'
[frontmatter + 正文]
EOF
```

## 后置检查（CHK 三件套）

每项失败即本次 SKL1 调用不通过，必须修复后重跑。

- **SKL1-CHK-A**：§2 必须含**总纲 PN** + **每条规则的 PN**（数量 = §3 表格行数）；全部 PN 必须在 `data/sentence_index/` 中
- **SKL1-CHK-B**（standard 档及以上）：§3 表格行数 = §4 `filters[]` 长度；每行 `id` 一一对应
- **SKL1-CHK-C**（standard 档及以上）：§7 调优参数列出的每个 `param_name` 必须有默认值，且默认值与 §4 伪代码中实际使用的常量一致

## 常见错误

- ❌ 用 Write/Edit 直接写 `docs/wiki/pages/**/*.md`（违反 RFC-investor-0020，必须走 add_page.py）
- ❌ §5 失效条件凭"投资常识"编造（必须来自书中或链接 case 页）
- ❌ §3 写了 5 条规则，§4 伪代码只有 4 个 filters（CHK-B 不过）
- ❌ §7 写 `pe_threshold: 默认 15`，§4 伪代码却用 `pe <= 20`（CHK-C 不过）

## 与其它 gene 的关系

- **NEW1-create-page**：通用建页 gene；遇到 `type=skill` 时应**路由到 SKL1**，而非自己处理
- **enrich**：通用升档 gene；`type=skill` 页面的升档**必须**调 SKL1（指定更高 `target_quality`），不能用通用 enrich 路径
- **CHK14-zero-pn-detect**：通用零 PN 检查；SKL1-CHK-A 是其在 skill 类型上的加强版（要求"三处 PN"而非"任一 PN"）
