---
id: HKP40-batch-fix-3phase
group: HKP
wu: 20
diff_limit: 每轮≤100处自动修复
sources: [shiji-kb]
scope: general
applicable: true
origin: shiji-kb logs/reflection/entity_boundary_fix_log.md + SKILL_03f_实体边界错误综合反思.md，2026-05（75处边界错误从2处暴增到37.5倍的三阶段修复经验）
tags: []
born: 2026-05-12
---

# HKP40 batch-fix-3phase — 批量质量问题三阶段修复法

**定义**：对全库系统性质量问题（而非单点错误）采用**三阶段渐进式修复策略**：高置信度自动批量修复 → 中等置信度 TSV 人工审查 → 低置信度延迟处理。比一次性全量修复更安全，比逐条人工修复更高效。

## 适用场景

- 发现某类格式/标注/链接错误在全库**系统性**出现（不是单页孤立问题）
- 规模在 50~500 处之间（太少用 HKP13 直接修，太多考虑脚本全自动）
- 部分情况需要人工判断，不能全量自动修复

**典型案例（shiji）**：
- 发现 `诸〖;侯〗` → 应为 `〖#诸侯〗`：75 处，跨 29 章
- 初步扫描只发现 2 处，用户质疑后扩展规则发现 75 处（37.5 倍增长）

## 三阶段执行

### 阶段一：高置信度自动批量修复

**条件**：有明确的 regex 规则，误报率接近 0%（已用白名单过滤）

```bash
# 1. 先 dry-run 确认修复范围
python scripts/fix_batch.py --dry-run --pattern "HIGH_CONF"

# 2. 确认无误后执行，脚本自动备份
python scripts/fix_batch.py --apply --pattern "HIGH_CONF"
# → 自动备份到 backups/fix_YYYYMMDD_HHMMSS/

# 3. 验证修复
python scripts/lint_check.py
git diff | head -100
```

**shiji 规则示例**：
```python
HIGH_CONF_RULES = [
    {'pattern': r'诸〖;侯〗', 'replacement': '〖#诸侯〗', 'note': '诸侯是身份群体非官职'},
    {'pattern': r'诸〖;将〗', 'replacement': '〖#诸将〗'},
    {'pattern': r'群〖;臣〗', 'replacement': '〖#群臣〗'},
]
```

**wiki 项目通用化**（link/format 类）：
```python
HIGH_CONF_RULES = [
    {'pattern': r'> \n> （\d{3}-\d{3}）', 'replacement': ...},  # 孤独PN行
    {'pattern': r'\[\[([^\]]+)\]\]的', 'replacement': ...},     # 词边界
]
```

### 阶段二：中等置信度 TSV 人工审查

**条件**：有候选列表但存在误报，需要逐条人工判断

```bash
# 生成 TSV 审查表
python scripts/detect_batch.py --output review.tsv --pattern "MED_CONF"

# review.tsv 格式：
# 文件名  行号  原文  候选修复  说明  决定（留空待填）
```

**人工填写规则**：
- `Y` = 确认修复
- `N` = 跳过（误报）
- `?` = 需要进一步调查

```bash
# 根据审查结果批量应用
python scripts/apply_tsv_decisions.py review.tsv
```

**shiji 示例**：15,332 处候选 → 75 处真实错误（误报率 99.5%）→ TSV 过滤必不可少

### 阶段三：低置信度延迟处理

**条件**：不确定是否是错误，或修复需要额外上下文

```bash
# 记录到待查清单，不立即修复
echo "文件名:行号:原文:说明" >> wiki/memory/deferred-fixes.md
```

**处理时机**：
- 下次阅读该页面时顺带确认
- 专项质检轮次（HKP6）时集中处理
- 永远不强制修复不确定项

## 白名单机制（防止误报积累）

每次修复后，将确认为**误报**的模式加入白名单：

```
# wiki/memory/fix-whitelist.txt 格式
文件名  原始模式  说明（为什么这里是正确的）
贾宝玉.md  → 某特殊用法  因为...
```

白名单在下次扫描时自动过滤，避免重复误报。

## 修复前后检查清单

```
修复前：
  [ ] 已备份（脚本自动 or git commit）
  [ ] 规则在小样本（5-10处）上验证无误
  [ ] 建立 lint 基线（修复前的错误数）

修复后：
  [ ] lint 检查通过
  [ ] git diff 人工审查（重点看边界案例）
  [ ] 抽样验证修复效果（随机查 5 处）
  [ ] 修复统计已记录（X处，涉及Y个文件）
```

## 回滚机制

```bash
# 脚本自动备份
cp -r backups/fix_20260319_184003/ docs/wiki/pages/

# 或通过 git 回滚
git revert HEAD  # 如果已 commit
git checkout -- docs/wiki/pages/  # 如果未 commit
```

## 与其他动作的关系

| 场景 | 使用动作 |
|------|---------|
| 单页格式问题 | HKP13-format-check（直接手动修） |
| 全库系统性问题（50-500处）| **HKP40-batch-fix-3phase** |
| 全库系统性问题（500+处，规则明确）| 自动化脚本（脚本级别，无 WU）|
| 错误来源不明 | FIX5-audit-repair-queue（先扫描入队）|

## WU 说明

20 WU（阶段一自动修复 5 WU + 阶段二 TSV 审查 10 WU + 阶段三记录 5 WU）。规模超过 200 处时，阶段二可扩充到 20 WU。
