# 出口质量门（EXIT-GATE）工序规范

**定义**：每轮 butler W2 执行完毕、commit 前，对本轮产出强制执行的质量检查序列。所有检查仅报告，不自动修改页面；FAIL 级别阻断 commit，WARN 级别记录但不阻断。

---

## 检查序列

| 步骤 | Gene | 工具 | 级别 | 说明 |
|------|------|------|------|------|
| E1 | CHK9 | `check_size_loss.py` 的前置依赖 | FAIL | 先确认 history/recent 已写入，后续 E2 才能正确工作 |
| E2 | QLT6 | `wiki/scripts/butler/check_size_loss.py` | FAIL | 字数损失 ≥20% 或关键节丢失，critical 立即阻断 |
| E3 | CHK6 | `/comply <页面>` | FAIL | 14 项结构合规（含 frontmatter N3），仅扫本轮 diff 页面 |
| E4 | QUO23 | corpus_search + 断言核验 | FAIL | 行内 PN 断言语义核验，仅扫本轮 diff 页面 |
| E5 | LNT14 | `wiki/scripts/lint_empty_wikilinks.py` | WARN | 空 wikilink `[[]]`，不阻断但记录 |

---

## 执行规则

**作用域**：E1–E5 均只检查**本轮编辑过的页面**，不扫全库。页面列表来源：

```bash
git diff --name-only HEAD docs/wiki/pages/
```

**短路原则**：E1 失败（history 未写入）→ 终止整个序列，要求先补调 `record_revision.py`，因为 E2 依赖 history 文件。

**失败处理**：

| 结果 | 动作 |
|------|------|
| E1 FAIL | 终止序列，补调 `record_revision.py <slug>`，重新执行 E1；若仍失败 → **终止 butler 循环** |
| E2 critical | 终止序列，报告损失详情，**不修改文件**，由人工决定是否回滚；**终止 butler 循环** |
| E2 warning | 记录警告，继续检查，commit 时附注 `⚠ size-warning` |
| E3–E4 FAIL | 进入修复循环：修改页面 → 重新执行失败步骤 → 通过后继续；修复失败 → **终止 butler 循环** |
| E5 WARN | 写入本轮 action 日志，循环正常继续 |

> **EXIT-GATE 是硬终止门**：任何 FAIL 级别的问题若无法在本轮内修复，butler 循环必须终止，等待人工介入后才能重启。WARN 级别不阻断循环。

---

## 调用模板（butler W2 后置）

```python
# 伪代码：W2 执行完毕后触发
edited_pages = get_diff_pages()   # git diff --name-only

for slug in edited_pages:
    # E1 — 足迹核验（CHK9）
    if not trail_ok(slug):
        run("python3 wiki/scripts/record_revision.py", slug)
        assert trail_ok(slug), "E1 FAIL: 补录 history 失败"

    # E2 — 字数损失（QLT6）
    rc = run("python3 wiki/scripts/butler/check_size_loss.py", slug)
    if rc == 2:
        abort("E2 CRITICAL: 内容损失，文件保持原状，请人工决定是否回滚")

    # E3 — CHK6（含 frontmatter N3）
    assert chk6(slug), "E3 FAIL: 页面结构不合规"

    # E4 — QUO23
    assert quo23(slug), "E4 FAIL: PN 断言核验未通过"

    # E5 — 空 wikilink（WARN）
    warn_if(lint_empty_wikilinks(slug), "E5 WARN: 空 wikilink")
```

---

## Gene 对照表

| 步骤 | Gene | 说明 |
|------|------|------|
| E1 | CHK9-edit-trail-verify | history + recent 足迹核验 |
| E2 | QLT6-size-loss-detection | 字数损失与关键节丢失检测 |
| E3 | CHK6-wiki-page-compliance | 14 项页面结构合规检查（含 frontmatter N3） |
| E4 | QUO23-inline-pn-assertion-verify | 行内 PN 断言语义核验 |
| E5 | LNT14-empty-wikilink-lint | 空 wikilink [[]] 检测（WARN） |

---

## 设计说明

**E1 在 E2 之前**：`check_size_loss.py` 读取 `history/<slug>.jsonl` 最新两条记录做对比；若 history 未写入，E2 无法工作（返回 skip）。CHK9 必须先确保足迹已落地。

**CHK6/QUO23 仅扫 diff**：全库扫描成本过高（CHK6 约 20 WU/页）；出口门只对本轮产出负责，历史遗留问题由 W5 反思周期处理。

**QLT6 与 check_size_loss.py 的关系**：QLT6 是该检测的 gene 定义（含背景、阈值体系、陷阱说明）；`check_size_loss.py` 是其脚本实现。两者一一对应。
