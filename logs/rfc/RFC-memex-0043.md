# RFC-memex-0043 处理日志

**RFC 标题**: [dskb] 受版权 corpus 处理：0-E 与 LAW.spec §二 矛盾 + 精确路径豁免不现实
**Source issue**: https://github.com/baojie/memex/issues/256（标题缺 RFC- 前缀，用户授权按 RFC 流程处理，编号顺延 0043）
**报告者 wiki**: dskb
**创建日期**: 2026-06-02

---

## ADM1 评审（2026-06-02）

### 矛盾定位

三份文档在 corpus 跟踪策略上各说各话：

| 文档 | 位置 | 默认值 |
|------|------|--------|
| `BIRTH.spec` 0-E | L239：语料文件在 Phase 3 导入后**默认纳入版本控制** | 跟踪 |
| `BIRTH.spec` 0-B | L80：`corpus/` 禁止出现在 `.gitignore` 中 | 跟踪（强制） |
| `LAW.spec` §二 | L26：corpus 文件均受版权保护，**不提交到 git** | 不跟踪 |
| `.gitignore.example` | L61：`corpus/` — 除非 LAW.md 写明版权豁免 | 跟踪（可精确路径豁免） |

两层脱节：
1. **默认值矛盾**：BIRTH 说"跟踪"、LAW 说"不跟踪"——wiki 建立者不知道该信哪个
2. **豁免方式不现实**：MUST-TRACK 只允许精确路径豁免（如 `corpus/raw/secret.pdf`），但对整本受版权书需排除：原始 epub + 转换 MD + 文本中间件 + 每张插图 + 章节全文 + 派生全文索引。逐文件列举不可维护且易漏
3. **Phase 3 流程冲突**：Phase 3 提交规则说"只 `git add corpus/`"——若 corpus/ 已 gitignore，此命令静默无效果

### 五维评分

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 三处矛盾真实存在，精确路径豁免对整本书不现实 |
| R 根因准确性 | 2/2 | BIRTH.spec 与 LAW.spec 各自写了相反的默认，MUST-TRACK 设计时未考虑整本版权书 |
| S 方案正确性 | 2/2 | Phase 0 用户选择模式：copyrighted → 排除（整目录），public-domain → 跟踪。不含代码风险 |
| I 影响范围   | 2/2 | 影响所有新建 wiki 的 BIRTH Phase 0；已有 wiki 不回溯 |
| X 变更风险   | 2/2 | 纯 spec 文案 + 模板变更。无脚本逻辑。决策发生在 Phase 0 显式交互中 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 矛盾清晰，提案方向合理。变更范围限 spec 文案 + 模板，零代码风险。

**规范预检**: OK
**安全预检**: OK

**GitHub issue**: https://github.com/baojie/memex/issues/256

---

## ADM2 实施（2026-06-02）

**实施清单**：

| # | 文件 | 改动 | 状态 |
|---|------|------|------|
| 1 | `BIRTH.spec.md` 0-B | 新增语料跟踪模式决策点 + 豁免规则放宽 | ✅ |
| 2 | `BIRTH.spec.md` 0-E | 删除"默认纳入版本控制"断言 | ✅ |
| 3 | `BIRTH.spec.md` Phase 3 | 提交规则增加 copyrighted 模式说明 | ✅ |
| 4 | `LAW.spec.md` §二 | 改为双模式描述，引用 0-B 决策 | ✅ |
| 5 | `.gitignore.example` | MUST-TRACK 中 corpus/ 改为条件性 | ✅ |

**Commits**:
- `[1720bfe](https://github.com/baojie/memex/commit/1720bfe)`: fix(spec): corpus 跟踪策略用户选择制，解决 0-E 与 LAW.spec 矛盾（RFC-memex-0043）
  > ⚠️ commit 尚未 push，URL 在 `git push` 后生效

---

## ADM3 Review（2026-06-02）

**结论**: faithful

| # | RFC 要求 | 实施状态 | 说明 |
|---|---------|---------|------|
| 1 | 0-B 决策点 + 豁免调整 | ✅ | corpus/ 移出禁止项，新增双模式选择 |
| 2 | 0-E 断言删除 | ✅ | "默认纳入" → "0-B已选定" |
| 3 | Phase 3 提交规则 | ✅ | 版权模式 git add 行为说明 |
| 4 | LAW.spec §二 | ✅ | 绝对断言改双模式 |
| 5 | .gitignore.example | ✅ | 条件化注释，指向 0-B |

**差异说明**: 无。
**回归风险**: 仅改 spec 模板和注释，不影响既有 wiki。
**Issue 关闭**: 是（commit `1720bfe`，push 后 URL 生效）
**RFC Status 更新**: implemented
