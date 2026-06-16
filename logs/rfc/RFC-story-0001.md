# RFC-story-0001: 登记本地调试端口 2014

- **来源 wiki**: story（《故事：材质、结构、风格和银幕剧作的原理》，罗伯特·麦基）
- **RFC 文件**: ref/rfc/rfc-story-0001-register-port-2014.md（story wiki 本地）
- **GitHub issue**: https://github.com/baojie/memex/issues/276
- **创建日期**: 2026-06-16

## ADM1 评审（2026-06-16）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 新建 wiki《故事》BIRTH Phase 1-A 需登记本地调试端口；CONSTITUTION §0.5 禁子 wiki 直写中央表，需求真实明确 |
| R 根因准确性 | 2/2 | 根因准确——需在中央协调表登记稳定、不冲突的端口，避免多 wiki 并行调试冲突 |
| S 方案正确性 | 2/2 | 在「已分配」表追加一行，遵循既有「领域纪念数字」体例；2014 = 《故事》中文版（周铁东译）天津人民出版社出版年；全表 grep 零命中，确未占用 |
| I 影响范围 | 1/2 | 单 wiki（story）+ 中央协调表，与 research-report-0001 / investor-0001 同档 |
| X 变更风险 | 2/2 | 文档级单行追加，无代码、无回归，易回滚 |
| **总分** | **9/10** | |

**决策**: accept
**理由**: 需求真实、根因准确、方案遵循既有体例，端口 2014 经全表复检零命中确未占用，文档级低风险。
**规范预检**: OK（正走 RFC 流程由 memex 维护者合入 sys-ports.md，合 §0.5）
**安全预检**: OK（2014 不在端口参考表任何系统/服务段内，本地静态预览场景无冲突）
**GitHub issue**: https://github.com/baojie/memex/issues/276

**注**: RFC 文件位于 story wiki 本地仓库，不在 memex 主仓库工作树内，Status 字段由 story wiki 侧维护；memex 侧仅负责 `ref/spec/sys-ports.md` 中央表登记与本日志。

## ADM2 实施（2026-06-16）

按 RFC Proposed change 落地：

| 项 | 文件 | 改动 | 状态 |
|----|------|------|------|
| 1 | ref/spec/sys-ports.md | 「已分配」表按端口升序在 1997/ggs 与 2019/death-stranding 之间插入 `2014 \| story \| 《故事》中文版（周铁东译）2014 年天津人民出版社出版` | ✓ |

**验证**:
- 全表 `grep 2014` 插入前零命中后插入
- 插入后复检：1997 → 2014 → 2019 → 2020，保持端口升序
- 文档级变更，无脚本需 py_compile

## ADM3 Review（2026-06-16）

逐项对照 RFC Proposed change：

| 项 | 期望 | 结果 |
|----|------|------|
| 1 | sys-ports.md「已分配」表追加 `2014 \| story \| …` | ✓ 已追加，按端口升序位于 1997/ggs 与 2019/death-stranding 之间 |

**结论**: faithful —— 仅追加 RFC 指定一行，保持升序，无范围外改动。
**RFC Status（memex 侧）**: implemented
**Commit**: 113489b（memex main）
**Issue**: #276 已关闭（completed）

## 订正（2026-06-16）：端口 2014 → 2001

**背景**: ADM2 初次实施依据 GitHub issue #276 正文/标题登记端口 **2014**。事后定位到 story
wiki 本地 RFC 源文件 `wikis/lzy/story/ref/rfc/rfc-story-0001-port.md`，其请求端口为 **2001**
（《故事》Robert McKee 周铁东译中文版初版年，中国电影出版社），与 issue 不符。

**裁决**: 按 /rfc-process 铁律「RFC 文件为权威源」，以 2001 为准（用户确认）。

| 项 | 改动 | 状态 |
|----|------|------|
| 1 | sys-ports.md：`2014 \| story \| …天津人民出版社…` → `2001 \| story \| …Robert McKee 周铁东译中文版出版年 2001`，仍位于 1997/2019 之间，升序不变 | ✓ |
| 2 | story wiki RFC 文件 `状态: proposed → implemented`，并补 Implementation 节记录订正 | ✓ |
| 3 | issue #276 追加订正评论（保持 closed，端口以 2001 为最终登记值） | ✓ |

**验证**: 全表 `grep 2001` 订正前零命中后插入；2001 在端口参考表各系统/服务段均无冲突。
