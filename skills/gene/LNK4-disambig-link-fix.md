---
id: LNK4-disambig-link-fix
group: LNK
wu: 15
diff_limit: 每页≤5行
sources: [shiji-kb]
applicable: true
origin: shiji-kb 对话记录分析，2026-05
scope: general
tags: [edit]
born: 2026-05-12
---

# C4 disambig-link-fix — 消歧义驱动的断链修复

**定义**：修复 wiki 页面中的 broken wikilink，**在修复前强制完成消歧义**——确认该词在具体语境下指向哪个实体，再选择正确的目标页。

## 与 LNK2-fix-links 的区别

| | LNK2-fix-links | LNK4-disambig-link-fix |
|---|---|---|
| 适用链接 | 无歧义的断链（目标页缺失或名称错误）| **有歧义**的断链（同一词指向多个可能实体）|
| 是否消歧 | 否（直接修复或入队）| **是**（先消歧再修复）|
| WU | 10 | 15 |
| 前置 | discover_by_broken_link.py | 语境分析 + alias 表查询 |

## 什么是有歧义的断链

词条在 wiki 中出现 `[[词]]` 形式，但"词"可能指多个不同实体：

- 历史上同名（`[[宣王]]` 可能是周宣王、韩宣王、齐宣王等）
- 别称、称谓（`[[太祖]]` 在不同语境指不同朝代的开国皇帝）
- AI 领域：`[[图灵]]`（艾伦·图灵）通常无歧义，但 `[[Shannon]]`（不同语言版本）可能有

## 前置条件

- 页面存在 broken wikilink
- 该词条在 corpus 或 alias_index 中对应多个候选实体（或 discover_by_broken_link.py 无法自动确认目标）

## 执行步骤

### 步骤一：确认歧义

```bash
# 查看 alias_index 中该词的候选
python3 -c "
import json
idx = json.load(open('docs/wiki/pages.json'))
alias = idx.get('alias_index', {})
candidates = [v for k, v in alias.items() if '宣王' in k]
print(candidates)
"

# 语料中搜索该词的上下文
python3 wiki/scripts/butler/corpus_search.py "宣王" --context 30 --max 10
```

### 步骤二：语境判断

1. 读取包含该断链的页面，确认**语境**（属于哪个章节/年代/地域）
2. 对照 corpus_search 的上下文，判断该处"宣王"最可能指哪个实体
3. 若 alias_index 有精确匹配 → 直接确认；若无 → 根据语境人工判断

### 步骤三：修复链接

- **有确定目标**（如确认是"韩宣王"）且目标页已存在：
  ```
  [[宣王]] → [[韩宣王|宣王]]
  ```
- **有确定目标但目标页不存在**：
  1. 先执行 LNK1-stub 建 `韩宣王.md`（最小存根）
  2. 再改链接：`[[宣王]] → [[韩宣王|宣王]]`
  3. 本动作 WU 升为 15+40=55（含 stub）
- **语境不足以消歧**（罕见）：
  - 添加 `{{消歧义}}` 标记到来源页面，加入 housekeeping_queue 待人工处理
  - **不强行猜测**，宁可标记不处理

### 步骤四：写入

```bash
python3 wiki/scripts/edit_page.py SLUG - --summary "fix: C4 消歧义修复[[词]]链接" --author butler << 'EOF'
[修改后的完整页面内容]
EOF
```

## 禁止事项

- ❌ 在语境不明时强行选择目标（猜错比断链更难修复）
- ❌ 将有歧义词直接建为消歧义页（LNK4 不负责建消歧义页，那是 HKP15 的工作）
- ❌ 同时修复同一页面的多个歧义链接（逐一处理，每次只修一个）

## 后置检查

```bash
# 确认链接已修复
python3 wiki/scripts/butler/discover_by_broken_link.py --top 20
# 被修复的词从 broken links 列表消失

# 若建了 stub，确认修订历史存在
python3 -c "import json; d=json.load(open('docs/wiki/history/韩宣王.json')); print(d['latest_rev_id'])"
```

## 与 LNK2 的协作

建议工作流：LNK2 先处理所有**无歧义**断链（速度快），LNK4 再专项处理 LNK2 标记为"需消歧"的断链。两者不并行，避免同一词条被重复处理。
