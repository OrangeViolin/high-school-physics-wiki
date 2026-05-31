---
id: FIX12-backfill-revision-history
group: FIX
wu: 25
diff_limit: 单次执行 backfill_recent.py 全量回填，不直接编辑页面
sources: [shiji-kb]
consumes: wiki/scripts/backfill_recent.py
maintains: docs/wiki/history/{bucket}/, docs/wiki/recent.lite.jsonl, docs/wiki/recent.diff.jsonl, docs/wiki/line_index/
scope: general
applicable: true
origin: memex shared, 2026-05（v2 history 架构落地后定型）
tags: [fix, history, recent, batch, edit]
born: 2026-05-12
---

# FIX12 backfill-revision-history — 批量回填修订历史

**定义**：调用共享脚本 `wiki/scripts/backfill_recent.py --mode git`，从 git 历史反推 wiki 页面的修订记录，重建缺失或不完整的 `docs/wiki/history/{bucket}/<slug>.jsonl`（镜像 pages 分桶结构）以及全局 `recent.lite.jsonl` / `recent.diff.jsonl`。本基因是脚本的标准调用流程封装，不内嵌实现。

**与 FIX27 的分工**：FIX12 与 [FIX27-mtime-incremental-backfill](FIX27-mtime-incremental-backfill.md) 共用同一脚本（`backfill_recent.py`），通过 `--mode` 切换：

| | FIX12 | FIX27 |
|---|---|---|
| 模式 | `--mode git` | `--mode mtime` |
| 触发条件 | 首次建历史 / git 历史完整 / 大批量缺口（SCN19 触发） | 日常增量维护 / git 历史不可用（rsync 部署、detached HEAD） |
| 时序精度 | 精确到 commit 时间戳 | 使用当前时间（无历史时间） |
| diff 质量 | 基于 parent commit 的精确 diff | 基于已存快照重建的近似 diff |
| 速度 | 随提交数增长变慢 | 与文件数线性 |
| 调用频率 | 偶发（SCN19/CHK7 失败时） | 周期（butler housekeeping） |
| WU | 25 | 15 |

**`--mode hybrid` 的归属**：先 git 后 mtime，等价于"FIX12 打底 + FIX27 补漏"，按主导阶段归入 FIX12 调用流程（参见 Step 2 模式选择决策树）。

## 问题背景

修订追踪由 `add_page.py` / `edit_page.py` 在每次写入时同步生成。butler 上线前建立的早期词条、外部导入的词条、未走标准接口写入的页面会出现以下症状：

- `docs/wiki/history/{bucket}/<slug>.jsonl` 缺失或仅含 1–2 行
- `docs/wiki/recent.lite.jsonl` 中查不到该页历史
- v2 history 表格（参见 CHK7 S5）渲染为空或只显示首版

FIX12 是上述症状的修复路径，通常由 SCN19（零修订页面检测）触发。

## 与 v2 history 架构的对接

| 层 | 文件 | FIX12 作用 |
|----|------|-----------|
| per-page | `docs/wiki/history/{bucket}/<slug>.jsonl` | 按 v2 snap/delta 结构补齐每页历史，**路径镜像 pages 分桶**（任意深度子目录） |
| 全局轻量 | `docs/wiki/recent.lite.jsonl` | 滚动窗口（WINDOW_SIZE=1000）追加全局记录 |
| 全局 diff | `docs/wiki/recent.diff.jsonl` | line-hash 形式的差异日志 |
| line-index | `docs/wiki/line_index/{bucket}.jsonl` | 行哈希去重索引，与 history snap/delta 联动 |
| 归档 | `wiki/logs/recent/` | 超出窗口部分自动归档 |

**分桶规则**：history 路径完全镜像 pages 路径。脚本通过 `page_utils.find_page_file(slug, PAGES)` 定位源 `.md`，取 `rel = src.relative_to(PAGES)`，写入 `HIST / rel.with_suffix('.jsonl')`。FIX12 调用方**不需要也不应**手动构造 history 路径——平铺 `docs/wiki/history/<slug>.jsonl` 与分桶 `docs/wiki/history/{bucket}/<slug>.jsonl` 两种形态共存，由 `find_page_file` 自动兼容。

rev_id 为 `base62(sha256[:6])`，由脚本统一生成，不能由 FIX12 手工注入。

## 执行流程（三步）

### Step 1 — dry-run 验证（必需）

```bash
python3 wiki/scripts/backfill_recent.py --mode git --dry-run
```

观察输出：

- 待写入的 page-commit 对数（应接近 `git log --oneline -- docs/wiki/pages/ | wc -l`）
- 没有写文件的日志（"--dry-run：不写文件。"）
- 任何 stderr 报错或路径解析异常

**通过标准**：dry-run 报告的页面集合覆盖 SCN19 输出的零修订列表，且无脚本级异常。

### Step 2 — 执行回填

```bash
python3 wiki/scripts/backfill_recent.py --mode git
```

注意：

- 默认 `--mode git` 走 `git log --reverse` 序列化提交，按时间序写入
- 若 git 历史断裂（如仓库切分前的页面），改用 `--mode mtime` 用文件 mtime 兜底（RFC-lingao-0003）
- `--mode hybrid` 先 git 后 mtime，处理"部分页面有 git 历史、部分只剩 mtime"的混合情形

### Step 3 — 抽样验证

从 SCN19 零修订列表中**抽 5 个页面**逐一核查。因为 history 镜像 pages 分桶，**禁止硬编码 `docs/wiki/history/<slug>.jsonl`**，必须递归查找：

```bash
# 检查 per-page history（兼容平铺和分桶）
for slug in <slug1> <slug2> ... ; do
  echo "=== $slug ==="
  histfile=$(find docs/wiki/history -name "${slug}.jsonl" -print -quit)
  if [ -z "$histfile" ]; then
    echo "  ✗ history 文件未生成"
    continue
  fi
  wc -l "$histfile"
  head -1 "$histfile" | python3 -m json.tool
done

# 检查 recent.lite 是否包含（recent.lite 为全局单文件，无分桶）
grep -c '"page":"<slug>"' docs/wiki/recent.lite.jsonl
```

或用 Python 复用脚本同款解析：

```bash
python3 -c '
from pathlib import Path
import sys; sys.path.insert(0, "wiki/scripts")
from page_utils import get_wiki_root, get_pages, get_history, find_page_file
WIKI = get_wiki_root(); PAGES = get_pages(WIKI); HIST = get_history(WIKI)
for slug in ["<slug1>", "<slug2>"]:
    src = find_page_file(slug, PAGES)
    if src is None: print(slug, "✗ page not found"); continue
    hp = HIST / src.relative_to(PAGES).with_suffix(".jsonl")
    print(slug, "→", hp, "exists:", hp.exists(), "lines:",
          len(hp.read_text().splitlines()) if hp.exists() else 0)
'
```

**通过标准**：

- 每个抽样页对应的 history `.jsonl` 文件（无论平铺还是分桶位置）存在且行数 ≥ 1
- 首行可被 `json.tool` 解析为合法 v2 记录（含 `rev_id`、snap/delta 字段）
- `recent.lite.jsonl` 含该 slug 的至少一条记录
- 浏览器打开页面时，v2 history 表格按 CHK7 S5 渲染（7 列富文本）

## 模式选择决策树

```
SCN19 报告 → 检查页面来源
  ├─ 来自 git 仓库（有 commit 历史）       → --mode git    （FIX12 本职）
  ├─ 来自外部导入（无 git 历史，仅 mtime） → --mode mtime  （转交 FIX27）
  └─ 混合来源（部分有 git、部分只有 mtime）→ --mode hybrid （FIX12 主导，内含 FIX27 兜底）
```

> 若 SCN19 报告**全部**零修订页都属于 mtime-only 类（如灾备恢复后），应直接调用 FIX27 而非 FIX12，避免 git 模式空扫的浪费。

## 与 HKP 系列的区别

- **HKP52** domain-field-backfill：回填特定**领域语义字段**（cat / dynasty / event_type），写入 frontmatter
- **FIX12**：回填**基础设施层修订历史**，写入 history/recent 双轨日志，不动 frontmatter，不动页面正文

## 与上下游基因的对接

| 上游 | 输入到 FIX12 | 用途 |
|------|------------|------|
| **SCN19** zero-revision-discovery | 零修订 slug 列表 | 确定回填目标集合 |
| **CHK7** S5/S6 | history 渲染异常 / recent 收录缺失的失败案例 | 触发 FIX12 调查 |

| 下游 | 由 FIX12 触发验证 | 验证内容 |
|------|------------------|---------|
| **CHK7** S5 页面 History | 7 列富文本表格渲染 | 回填后的 history.jsonl 能被前端正确消费 |
| **CHK7** S6 Recent Changes 收录 | recent.lite.jsonl 查询命中 | 回填后的 recent 日志可被首页"最近更新"读取 |

## 后置检查

- [ ] 零修订列表的每个 slug，在 `docs/wiki/history/` 下都能用 `find -name '<slug>.jsonl'` 找到对应文件（位置由 pages 分桶决定）且 ≥ 1 行
- [ ] `docs/wiki/recent.lite.jsonl` 行数较回填前增加，且新增行 `ts` 字段合法
- [ ] 抽样 5 个页面，浏览器打开后 v2 history 表格按 CHK7 S5 渲染
- [ ] 若执行了 `--mode mtime`，记录在调用日志中说明 git 历史断裂的原因

## WU 说明

25 WU（dry-run 5 WU + 执行 10 WU + 抽样验证 5 WU + 调用日志 5 WU）。批量 > 500 页时 +5 WU。

## 相关

- [FIX27-mtime-incremental-backfill](FIX27-mtime-incremental-backfill.md) — 姐妹基因：同脚本 `--mode mtime`，负责日常增量与 git-less 场景，调用决策见上方"与 FIX27 的分工"表
- [SCN19-zero-revision-discovery](SCN19-zero-revision-discovery.md) — 上游：发现零修订页面（注：SCN19 当前内容仍引用 v1 的 `docs/wiki/revisions/` 与 `docs/wiki/recent/*.md`，已与 v2 架构脱节，待后续 RFC 同步重写）
- [CHK7-new-page-system-check](CHK7-new-page-system-check.md) — 下游：S5/S6 验证 history/recent 渲染
- backfill_recent.py — RFC-ggs-0024（v2 history 架构）、RFC-lingao-0003（`--mode mtime` 兜底）
