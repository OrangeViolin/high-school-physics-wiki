# RFC-memex-0015: pn-source.json — PN 统一检索源文件

- **Source wiki**: memex（适用所有 wiki）
- **Target**: `wiki/scripts/build_pn_source.py`（新建）、`wiki/scripts/butler/ln2pn.py`（重构）、corpus search 相关脚本（重构）
- **Status**: implemented
- **Date**: 2026-05-19
- **Issue**: https://github.com/baojie/memex/issues/88

---

## Problem

当前 `ln2pn.py` 和 corpus search 脚本通过在**原始语料文件**中重新计数段落来推断 PN，与 wiki chapter 文件中的真实 PN 标注存在系统性偏差：

1. **PN 分配标准不同**：wiki 中 sidebar、图注、列表项、图说（Description）、代码块都单独分配了 PN，而脚本的段落计数逻辑无法复现这套规则。

2. **实验验证**：语料第 63914 行（PCFG 段落）被脚本判断为 `024-116`，但 wiki 里 `[024-116]` 实际对应的是 "Description"（图注说明文字），完全不同。

3. **维护困难**：每个脚本都各自实现一套"段落计数"逻辑，没有单一权威来源，任何 PN 重新编号后必须多处同步修改。

---

## Root Cause

PN 的权威定义在 **wiki chapter 文件**（`docs/wiki/pages/ch/Chapter-N.md`）的行内标注 `[NNN-PPP]` 里，但所有检索脚本都从原始语料出发自行计算，没有人消费这份权威数据。

---

## Proposed Change

### 核心设计

在 boot 流程完成 PN 标注后，新增一个构建步骤，将所有 wiki chapter 文件合并成单一 JSON 文件 `data/pn-source.json`，作为所有 PN 检索的**唯一权威来源**。

**key = PN 字符串**（如 `"024-002"`），**value = 剥离 wiki 标注后的纯文本段落**。检索脚本匹配到 value 文本后，key 直接就是 PN，无需二次推断。

### 1. pn-source.json 格式规范

```json
{
  "P01-001": "In which we see how a computer can use natural language...",
  "024-001": "About 100,000 years ago, humans learned how to speak...",
  "024-002": "To communicate with humans. In many situations it is convenient...",
  ...
}
```

顺序：按 PN 的章节顺序（前言 P01/P02 < 001 < 002 < ...），每章内按 PPP 升序。

**剥离规则**（从 wiki chapter 内容中去除，value 只含纯文本）：
- frontmatter（`---` 块整体）
- 页码标注：`[p:NNN]`
- anchor 标注：`[a:anchorname]`
- wikilink：`[[target|label]]` → `label`，`[[target]]` → `target`
- HTML 注释：`<!-- ... -->`
- 多行段落合并为单行（去除段内换行）

**保留**：所有文本内容（加粗斜体标记可选保留或剥离，建议剥除以利文本匹配）。

### 2. 构建脚本 `wiki/scripts/build_pn_source.py`

**输入**：
- `docs/wiki/pages/`（rglob 所有 `type: chapter` / `type: preface` 的 wiki 页面）
- 排序依据：frontmatter 中的 `chapter` 字段（整数排序）；前言页按 `pn_prefix`（P01 < P02 < 001）

**输出**：`data/pn-source.json`

**核心流程**：

```
1. 发现所有 chapter/preface 页面（type: chapter 或 type: preface）
2. 按章节顺序排序（pn_prefix 或 chapter 字段）
3. 对每个页面：
   a. 去掉 frontmatter
   b. 用正则逐行扫描：
      - 遇到 [NNN-PPP] 开头行 → 提取 PN，收集后续文本
      - 多行段落合并为单行
      - 剥离所有 wiki 标注（wikilink、页码、anchor、HTML 注释）
      - 写入 result[PN] = 纯文本
   c. 遇到下一个 [NNN-PPP] 或章节边界时，提交上一个 PN 的文本
4. 全部扫描完成后，json.dump → data/pn-source.json
   （indent=0，紧凑格式；顶层对象保持插入顺序，即 PN 章节顺序）
```

**章节页面发现方式**（可配置）：

优先从 `butler.json` 读取 `chapter_page_glob`（如 `"docs/wiki/pages/ch/Chapter-*.md"`），回退为自动扫描 frontmatter 中 `type: chapter` 的所有页面。

### 3. ln2pn.py 重构

原逻辑（在语料中数段落）完全替换为：

```
1. 确定目标行所属章节 NNN（从语料 CHAPTER 标题推断，保留现有逻辑）
2. 加载 data/pn-source.json（dict: PN → text）
3. 筛选出 key 以 NNN- 开头的条目（限定章节范围）
4. 提取目标行所在段落的文本（取连续非空行合并），归一化（小写、压缩空白、去 */_）
5. 对章节内所有 PN 条目的 value 做相同归一化，计算前缀匹配得分
6. 返回得分最高的 PN（key 直接就是 PN，无需推断）
7. 得分低于阈值（0.4）时报告"未找到精确匹配"，返回章节边界估算值
```

### 4. corpus search 重构

所有在原始语料上做全文检索的脚本，改为在 `data/pn-source.json` 上检索：

- 搜索关键词 → 遍历 value → 匹配 → key 直接是 PN，无需二次推断
- 检索范围更干净（已剥离 sidebar、HTML 注释等噪声）
- 支持按章节过滤（`key.startswith("024-")`）

### 5. boot 集成

在 `BIOS.spec.md` 中，`build_pn_source.py` 在 PN 标注完成阶段之后、corpus search 初始化之前运行：

```
Phase N: 构建 PN 检索源
  - 前置条件: docs/wiki/pages/ch/ 中所有 chapter 页面的 PN 标注已完成
  - 执行: python3 wiki/scripts/build_pn_source.py
  - 产出: data/pn-source.json
  - 幂等: 可重复执行，内容由 wiki 页面决定
```

---

## 影响范围

| 文件/脚本 | 变更类型 |
|-----------|---------|
| `wiki/scripts/build_pn_source.py` | 新建 |
| `wiki/scripts/butler/ln2pn.py` | 重构（去掉段落计数逻辑） |
| `BIOS.spec.md` | 新增构建步骤 |
| corpus search 相关脚本 | 重构检索入口 |
| `data/pn-source.json` | 新建（构建产物，不进 git 或加入 .gitignore） |

`data/pn-source.json` 是**构建产物**，不进版本控制，与 `docs/wiki/` 中的 wiki 页面内容保持同步（boot 时重建）。

---

## 不在本 RFC 范围内

- PN 标注本身的修改
- 多语言 wiki 的 pn-source 构建（可后续 RFC 扩展）
- pn-source.md 的增量更新（目前全量重建，后续可优化）

---

## 验证方案

```bash
# 1. 构建
python3 wiki/scripts/build_pn_source.py
python3 -c "import json; d=json.load(open('data/pn-source.json')); print(f'{len(d)} PN entries')"
# 应与 wiki chapter 中 PN 标注总数一致

# 2. 抽样核查
python3 -c "import json; d=json.load(open('data/pn-source.json')); print(d['024-002'][:80])"
# 期望: "About 100,000 years ago, humans learned how to speak..."

# 3. ln2pn 回归
WIKI_ROOT=/path/to/aima python3 wiki/scripts/butler/ln2pn.py --line 63914
# 期望: 匹配 pn-source.json 中与 "probabilistic context-free grammar" 相关的 PN
# 不再是错误的 024-116（图注 Description）
```
