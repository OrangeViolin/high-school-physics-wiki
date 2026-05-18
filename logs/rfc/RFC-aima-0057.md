# RFC-aima-0057 日志

**RFC ID**: RFC-aima-0057
**标题**: 压缩 recent.diff.jsonl：去上下文行 + 行内容改为 line hash
**来源 Wiki**: aima
**创建日期**: 2026-05-18
**GitHub Issue**: https://github.com/baojie/memex/issues/75

---

## ADM1 评审（2026-05-18）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 94 条修订已达 7.4 MB，单条章节 lint 530 KB，体积失控，问题真实 |
| R 根因准确性 | 2/2 | 上下文行（22%体积）+ 完整 Unicode 原文存储，两个根因均精准 |
| S 方案正确性 | 1/2 | A 正确；B 需新增 `_line_hash()` 函数，且 `diff/index.js:42` 直接渲染 `line` 字段，hash 不经解析将显示乱码，RFC 未涵盖 JS 更新 |
| I 影响范围   | 2/2 | 仅改 `recent.diff.jsonl` 格式，压缩比 14x，其他文件不受影响 |
| X 变更风险   | 1/2 | JS 消费方未更新时新格式会静默显示错误内容 |
| **总分**     | **8/10** | |

**决策**: accept-modified
**调整方向**: ADM2 须同步 (1) 新增 `_line_hash()` 函数；(2) 更新 `diff/index.js` 对 hash 字段调用 `resolveLineHash()` 解析后再构建 chunks。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/75

---

## ADM2 实施（2026-05-18）

实施清单：

| 项 | 内容 | 状态 |
|----|------|------|
| A 去上下文行 | `recent_diff_entry` 过滤 `op=" "` 行，只保留 `+`/`-` | ✓ |
| B 行内容改 hash | v2 格式下用 `_line_hash()` 替换原文（`_line_hash` 已存在） | ✓ |
| v0 兼容 | v0 格式保留原文（过滤上下文行但不改 hash） | ✓ |
| ADM1 补充：JS 更新 | `diff/index.js` 检测 hash 格式，调用 `resolveLineHash()` 异步解析 | ✓ |

语法验证：`py_compile` 通过；`node --check` 通过。

---

## ADM3 Review（2026-05-18）

**Commit**: 1186172

| 项 | RFC 要求 | 实际落地 | 结论 |
|----|----------|----------|------|
| A 去上下文行 | 过滤 `op=" "` | `if op in ("+", "-")` 过滤 | ✓ |
| B hash 替换 | `_line_hash()` 替代原文 | v2 路径实现 | ✓ |
| v0 兼容 | 保留原文 | `else` 分支保留 | ✓ |
| ADM1 JS 补充 | `resolveLineHash()` 解析 | `diff/index.js` 已更新 | ✓ |
| 向后兼容 | 旧格式正常读取 | 正则检测区分 hash/原文 | ✓ |

**结论**: faithful
**RFC 状态**: implemented
