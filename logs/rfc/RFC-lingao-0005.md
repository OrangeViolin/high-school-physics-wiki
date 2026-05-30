# RFC-lingao-0005: 全文索引构建支持按 wiki 自定义 PN 规则

- **Status**: implemented
- **Date**: 2026-05-28
- **Issue**: https://github.com/baojie/memex/issues/208
- **Source wiki**: lingao
- **Target**: memex 的 SRH1-build-fts-index 技能与 `wiki/scripts/build_fts_index.py`

## ADM1 评审（2026-05-28）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 问题明确。`build_fts_index.py:89` 硬编码 `(?:P\d{2}|\d{3,4})-\d{3,4}`，不支持 lingao 的 `pn_prefix-ppp` 格式 |
| R 根因准确性 | 2/2 | 根因精准——PN 匹配逻辑与 PRE7 一样硬编码，未抽象为可配置参数 |
| S 方案正确性 | 1/2 | 方向正确，但两个问题：① LAW.md 配置违反项目规范（配置应放 `local/config/`）；② f-string 模板用于生成 PN（PRE7）可工作，但 FTS 需要**解析** PN，需建立模板→正则的映射规则 |
| I 影响范围 | 1/2 | 直接影响 lingao；其余 wiki 默认行为不变 |
| X 变更风险 | 2/2 | 低风险。可选参数、默认行为不变 |
| **总分** | **8/10** | |

**决策**: accept-modified
**理由**: 方向正确，需调整配置源和解析方案。
**规范预检**: 需注意 — LAW.md 不适合放配置，应使用 `local/config/srh1.config.json`
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/208

---

## ADM2 实施（2026-05-30）

### 实施清单

| # | 项目 | 状态 | 说明 |
|---|------|------|------|
| 1 | `build_fts_index.py` 新增 `--pn-format` 参数 | ✅ | CLI 参数覆盖配置文件的 pnFormat |
| 2 | `local/config/srh1.config.json` 读取 `pnFormat` 字段 | ✅ | `load_config()` 合并默认配置与文件覆盖 |
| 3 | `pn_format_to_pattern()` 模板→正则映射 | ✅ | `{:03d}`→`\d{3}`，无格式→`[A-Za-z0-9]+` |
| 4 | 默认值 `{chapter_num:03d}-{pn_counter:03d}` 保持兼容 | ✅ | DEFAULT_CONFIG 中定义 |
| 5 | SRH1 基因文档更新 | ✅ | 补充 pnFormat 配置表、优先级规则、映射表 |
| 6 | Local override 示例补充 pnFormat | ✅ | `memex/skills/gene/local/SRH1-build-fts-index.md` |
| 7 | lingao 实例配置 `pnFormat` | ✅ | `lingao/local/config/srh1.config.json` |

### 涉及提交

- `f76574d` — 核心实现（前驱，早于 RFC 流程落地）
- `8f323e4` — memex local override 示例补充
- `d8fd1db6` — lingao 实例配置（lingao repo）

### 配置源抉择

ADM1 指出 LAW.md 不适合放配置，改为 `local/config/srh1.config.json`（`pnFormat` 字段）。优先级：CLI `--pn-format` > config file > 脚本内置默认值。

### 语法验证

```bash
python3 -m py_compile wiki/scripts/build_fts_index.py  # OK
```

### ADM3 pre-commit review

对照 RFC Proposed change + ADM1 调整方向逐项检查：全部 faithful。

---

## ADM3 Review（2026-05-30）

**对照 RFC Proposed change 逐项审查**：

| RFC 项目 | 实现 | 判断 |
|----------|------|------|
| 1. `--pn-format` CLI 参数 | `build_fts_index.py` L191-195, L219-220 | faithful |
| 2. 从 `local/config/srh1.config.json` 读取 | `load_config()` L40-53, `pnFormat` L222, ADM1 修正无误 | faithful |
| 3. 默认值兼容 | DEFAULT_CONFIG L34 `{chapter_num:03d}-{pn_counter:03d}` | faithful |
| 4. lingao 实例调用 | lingao config 已配置 `{pn_prefix}-{ppp:03d}` | faithful |
| 5. SRH1 技能文档 | 基因文件 pnFormat 配置表 + 优先级规则 + 映射表 | faithful |

**审查结论**: faithful

**Commit 引用**:
- `f76574d` (核心: `build_fts_index.py` + SRH1)
- `8f323e4` (local override 示例)
- lingao `d8fd1db6` (实例配置)

**评论**: 本次 RFC 实施涉及两个仓库，memex 侧提供通用能力，lingao 侧配置消费。核心代码已由作者提前落地，本次补全了文档示例和下游配置。
