---
name: SKILL_W10l_引文PN一致性
title: Wiki 内务整理 HKP11：引文 PN 一致性核查
description: 发现页面引文与原文不符、或 PN 编号指向错误段落的问题，写入核验队列交由 W7 修复。W10l 只负责发现，不执行引文修改。
---

# SKILL W10l: 引文 PN 一致性（HKP11）

> "引文是知识库的信用。一个错误的引文比没有引文危害更大——它以权威的姿态传播错误。"

---

## 一、何时执行

| 触发场景 | 优先级 |
|---|---|
| W6 `check_citations.py` 质检报告 issues 后，汇总到 HKP11 | P1 |
| 用户报告某页引文与原文不符 | P0 |
| 精品页建设（enrich）前的前置检查 | P1 |
| 每 30 轮迭代周期做一次全量扫描 | P2 |

**重要**：HKP11 只负责**发现候选**并写入核验队列，**修复由 W7 执行**。

---

## 二、发现候选

### 渠道 1：W6 check_citations 报告

```bash
# 查看 W6 产生的 issues
python3 -c "
import json
for line in open('wiki/logs/butler/citation_issues.jsonl'):
    d = json.loads(line)
    if d.get('status') == 'open':
        print(f\"{d['severity']}\t{d['page']}\t{d['content'][:40]}\")
"
```

### 渠道 2：corpus_search 交叉验证

对 PN 较多的页面，用 corpus_search 验证引文是否匹配：

```bash
python3 wiki/scripts/butler/corpus_search.py "引文关键字" --max 5
```

---

## 三、执行步骤

### Step 1：收集疑似 issues

从上述渠道收集疑似引文不一致条目。

### Step 2：快速初判（去噪）

| 初判结果 | 处理 |
|---|---|
| 引文明显与上下文不符 | 保留，写入 W7 队列 |
| 引文有细微差异（可能是版本/排印差异）| 保留，标注"可能是版本差异" |
| 引文看起来合理 | 标记为 `false_positive` 移出 |

### Step 3：写入 W7 执行队列

```bash
echo '{"page": "页面名", "pn": "005-023", "issue": "引文内容与原文不符", "severity": "P1", "status": "pending_w7", "discovered": "2026-05-09"}' \
    >> wiki/logs/butler/citation_issues.jsonl
```

在 `housekeeping_queue.md` 追加：

```markdown
- [ ] HKP11 | P1 | [[页面名]] | 引文PN(005-023)疑似不准确，待W7核验
```

---

## 四、成功标准

- [ ] 扫描完成，issues 列表更新
- [ ] 每条 issue 有：page/pn/issue/severity/status 字段
- [ ] false_positive 已标记排除
- [ ] 写入 W7 队列，等待 W7 执行修复
- [ ] 本轮未直接修改任何引文内容

---

## 五、与 HKP4 和 W7 的区分

| 场景 | 归属 |
|---|---|
| 页面有断言但完全没有 PN 引注 | HKP4（W10e）：溯源增补 |
| 页面有 PN 引注但引文内容与原文不符 | **HKP11（本文）**：发现 → W7 核验修复 |
| W7 执行核验和修复 | W7（`SKILL_W7_引文真实性核验.md`）|

---

## 相关路径

- `wiki/logs/butler/citation_issues.jsonl` — issues 存储
- `wiki/logs/butler/housekeeping_queue.md` — HKP11 任务队列
- [W7 引文真实性核验](SKILL_W7_引文真实性核验.md) — 执行引文核验和修复
- [W10e 原文溯源增补](SKILL_W10e_原文溯源增补.md) — HKP4，缺 PN 时走此流程
