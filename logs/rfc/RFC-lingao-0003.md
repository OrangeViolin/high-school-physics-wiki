# RFC-lingao-0003 处理日志

**RFC 标题**: backfill_recent.py 改用文件 mtime 替代 git log
**Source wiki**: lingao
**创建日期**: 2026-05-27

---

## ADM1 评审（2026-05-27）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 问题描述清晰，有 lingao wiki 具体场景（800+ 章节页 + 150+ 节页未提交），可复现且影响面广 |
| R 根因准确性 | 2/2 | 根因定位精准：使用 git log 作为数据源 vs 文件系统当前状态，违反了"最近修改"直觉 |
| S 方案正确性 | 2/2 | mtime + content hash 方案简洁有效；去重依据选择 history 文件（per-page 权威记录）正确；边缘情况处理完整 |
| I 影响范围 | 2/2 | 影响所有使用 backfill_recent.py 的 wiki（memex / lingao / aima 等），非单 wiki 局限 |
| X 变更风险 | 1/2 | 核心数据管道从 git 切换到文件系统，虽已有 dry-run 模式且 history 分桶结构已实现，但属核心基础设施变更，需充分验证 |
| **总分** | **9/10** | |

**决策**: accept
**理由**: 问题真实、根因准确、方案设计完整且边缘情况充分考量。当前 backfill_recent.py 已实现 history 分桶结构和 content hash 去重，RFC 的主要变更（数据源切换）是在已有架构上的合理演进。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/206

---

## ADM2 实施（2026-05-27）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 新增 `--mode mtime` 数据源模式 | ✅ | `scan_by_mtime()` — `os.walk` + `os.path.getmtime` |
| 2 | 遍历 pages 全部分桶 | ✅ | 递归扫描 pages/v0/, pages/mu/, pages/v1/ 等 |
| 3 | 去重依据 history 文件最后一条 id | ✅ | `_nearest_history()` + last entry id 比对 |
| 4 | `--mode {git,mtime,hybrid}` 参数 | ✅ | 默认 git 向后兼容 |
| 5 | hybrid 混合模式 | ✅ | git 全量 → mtime 增量串联 |
| 6 | 边缘情况：touch/回退/空 recent | ✅ | rev_id + existing_recent 双重去重 |

**Commits**:
- `a57bac6`: implement RFC-lingao-0003: backfill_recent.py 改用文件 mtime 替代 git log

---

## ADM3 Review（2026-05-27）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
