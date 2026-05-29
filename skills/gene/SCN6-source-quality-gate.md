---
id: SCN6-source-quality-gate
group: SCN
wu: 5
diff_limit: 仅写 skip 黑名单，不写 wiki 页面
sources: [shiji-kb]
applicable: true
origin: shiji-kb 对话记录分析，2026-05
scope: general
tags: [detect, gate, quality]
born: 2026-05-12
maintains: data/scan_blacklist.txt
---

# D6 source-quality-gate — 入队前数据源质量门

**定义**：在将外部数据源（语料频率统计、KG 实体索引、Wikipedia 等）的候选词条加入 queue.md 之前，执行合法性检验，过滤虚假或低质候选，避免建页后发现错误再回滚。

## 适用场景

- 从 `discover_by_broken_link.py` 或频率统计批量生成候选时
- 从 KG entity_index / alias 表批量生成候选时
- 从外部 API 批量拉取候选时

## 红旗信号（触发跳过）

以下情况命中任意一项 → **不入队**，记入 skip 黑名单并记录 rationale：

| 信号 | 说明 |
|------|------|
| 候选名过短（≤ 1 字）且**无类型消歧后缀** | 裸单字（如"李"、"王"、"马"）几乎必然消歧失败。**例外**：若候选已带类型消歧后缀（圆括号或方括号），如"马（动物）"、"马（姓氏）"、"李（果树）"、"李（姓氏）"，则视为合法 slug，按正常流程入队，不触发本红旗 |
| 候选名是通用词 | "算法"、"模型"、"计算机"等在 corpus 内无独特含义 |
| 候选在 corpus 命中 0 次 | 无语料依据，来源不可靠 |
| canonical 由不同词段拼合 | 如 KG 里 `刘舜` 实为虞舜，姓+名混淆 |
| 候选在某章节独占率异常高（>80%）| 可能是数据抽取时的实体边界错误 |
| 候选在 `data/scan_blacklist.txt` 非注释行中 | 直接跳过，不重复记录。该文件是黑名单权威来源，由 SCN6 维护的实体跳过记录和通用停用词组成。`discover_by_broken_link.py` 启动时自动加载 |

### 单字候选的类型消歧约定

裸单字（如 `马`、`李`、`王`、`周`）默认 skip，但若候选已带**类型消歧后缀**则放行：

| slug 形态 | 处置 | 例子 |
|----------|------|------|
| 裸单字 | skip（无消歧无法定位语义） | `马`、`李` |
| 单字 + 圆括号类型 | 入队 | `马（动物）`、`马（姓氏）`、`李（果树）`、`李（姓氏）` |
| 单字 + 方括号类型 | 入队（兼容 Wikipedia 风格） | `马[动物]`、`李[姓氏]` |

**生成方**（discover/KG）若识别出多义裸单字，应主动按 corpus 中实际指代生成带后缀的多个候选，而非只送一个裸单字让下游猜。括号内类型名应取自本 wiki 的 type 体系（如 `person`/`animal`/`surname`）的中文名，避免英文/拼音混入 slug。

## 执行步骤

1. 对每个候选词条执行上述红旗检验
2. **通过**：按正常优先级规则入队（P1/P2/P3）
3. **未通过**：
   - 记录到 `data/scan_blacklist.txt`（追加一行 slug）
   - 本次不入队，不建页
   - 若是 KG 数据质量问题，在 rationale 中注明，可反馈给 KG 层修复

## scan_blacklist.txt 格式

路径：`<wiki_root>/data/scan_blacklist.txt`（由 `page_utils.get_data_dir()` 解析）。纯文本文件，每行一个 slug，`#` 开头的行为注释：

```text
# 实体跳过示例
刘舜
李
```

**下游消费**：`wiki/scripts/butler/discover_by_broken_link.py` 启动时自动加载本文件，命中的 slug（大小写不敏感）直接从 broken-link 扫描结果中剔除。本文件包含 SCN6 维护的实体跳过记录和通用停用词（文件头部）。可用 `--blacklist` 参数显式指定其他路径。文件不存在时退化为无黑名单运行。

## 后置检查

- 入队词条均无红旗信号
- scan_blacklist.txt 有新增记录（若本次有跳过）
- 不写入任何 wiki 页面

## 与 SCN1 的关系

SCN1-discover 负责**生成**候选列表；SCN6 是在 SCN1 输出与 queue.md 写入之间的**过滤层**，可在 SCN1 结束后立即串联执行。
