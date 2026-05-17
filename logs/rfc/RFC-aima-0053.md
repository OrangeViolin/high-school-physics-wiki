# RFC-aima-0053 日志

**RFC ID**: RFC-aima-0053
**标题**: line_index 桶文件从 JSON 改为 JSONL 格式
**来源 Wiki**: aima
**创建日期**: 2026-05-18
**GitHub Issue**: https://github.com/baojie/memex/issues/71

---

## ADM1 评审（2026-05-18）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | JSON 全量重写确实产生大量噪音 diff，在 1000 页 wiki 中影响明显 |
| R 根因准确性 | 2/2 | JSON 对象序列化不支持追加，只能全量写入，根因精准 |
| S 方案正确性 | 1/2 | Python 端方案正确；但 RFC 完全未提及 JS 端 line-resolver.js 的更新（读取 .json 并 r.json()，改 .jsonl 后立即破坏 history/revision 页面） |
| I 影响范围   | 2/2 | 影响所有使用 line_index 的 wiki；git diff 噪音全面改善 |
| X 变更风险   | 1/2 | 遗漏 JS 端更新是高风险；迁移脚本缺失；"不保留向后兼容" 需显式迁移步骤 |
| **总分**     | **8/10** | |

**决策**: accept-modified
**调整方向**: ADM2 实施时必须同步更新 `wiki/public/plugins/recent/line-resolver.js`，将 `fetch .json + r.json()` 改为 `fetch .jsonl + 逐行解析`。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/71

---

## ADM2 实施（2026-05-18）

实施清单（对应 RFC Proposed Change A–E + ADM1 调整方向）：

| 项 | 文件 | 变更 | 状态 |
|----|------|------|------|
| A/B | `wiki/scripts/record_revision.py` | `_load_registries` 改用 `*.jsonl` 逐行解析；flush 改为追加写入 | ✓ |
| C | `wiki/scripts/build_line_index.py` | 输出格式从 `{bucket}.json` 改为 `{bucket}.jsonl`，每行 `{"h":…,"l":…}` | ✓ |
| D | `wiki/public/plugins/recent/line-resolver.js` | fetch `.jsonl`，逐行 `JSON.parse` 重建 map（ADM1 补充项） | ✓ |
| E | 三文件 glob/路径均已从 `*.json` → `*.jsonl` | — | ✓ |

语法验证：`py_compile` 通过；`node --check` 通过。

---

## ADM3 Review（2026-05-18）

**Commit**: 56d322a

| 项 | RFC 要求 | 实际落地 | 结论 |
|----|----------|----------|------|
| A 读流程 | `_load_registries` 改 `*.jsonl` 逐行解析 | 完全对应 | ✓ |
| B 写流程 | flush 追加写入，跳过已存在 hash | 完全对应 | ✓ |
| C build_line_index | 全量覆盖写 `.jsonl` | 完全对应 | ✓ |
| D JS 读取（ADM1 补充） | `fetch .jsonl` + 逐行解析 | 完全对应 | ✓ |
| E 扩展名 | 所有路径 `*.json` → `*.jsonl` | 三文件均已更新 | ✓ |

**结论**: faithful
**RFC 状态**: implemented
