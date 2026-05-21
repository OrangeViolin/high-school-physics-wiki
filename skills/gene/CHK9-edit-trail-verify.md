---
id: CHK9-edit-trail-verify
group: CHK
wu: 8
diff_limit: 仅报告，不修改文件
scope: general
applicable: true
tags: [detect, audit, trail, history, recent, gate]
born: 2026-05-21
---

# CHK9 edit-trail-verify — 编辑足迹核验

**定义**：对本轮 butler 编辑过的每个页面，验证：
1. **history** — `docs/wiki/history/**/<slug>.jsonl` 存在且含本轮写入的记录
2. **recent** — `docs/wiki/recent.lite.jsonl` 含该页面本轮写入的条目

**调用时机**：出口质量门 E6（每轮 W2 执行完毕后，commit 前）。

**原则**：只报告，不修改文件。修复方式是补调 `record_revision.py`。

---

## 输入

从 butler 上下文获取**本轮已编辑页面列表**，来源优先级：

1. 当轮 W2 执行记录（actions.jsonl 本轮条目中 `action_type` 含 `edit`/`enrich`/`new` 的 `target` 字段）
2. `git diff --name-only HEAD docs/wiki/pages/`（兜底，捕捉未通过 record_action 记录的改动）

两者取并集，去重，排除非页面文件。

```python
import subprocess, json, sys
from pathlib import Path
sys.path.insert(0, 'wiki/scripts')
from page_utils import get_wiki_root, get_pages

wiki_root = get_wiki_root()
pages_dir = get_pages(wiki_root)

# 从 git diff 获取本轮改动页面（slug 列表）
result = subprocess.run(
    ['git', 'diff', '--name-only', 'HEAD', str(pages_dir)],
    capture_output=True, text=True
)
slugs = set()
for line in result.stdout.splitlines():
    p = Path(line)
    if p.suffix == '.md' and 'pages' in p.parts:
        slugs.add(p.stem)
```

---

## T1 — history 足迹检查

对每个 slug，验证 history 文件存在且非空。

```python
import sys
from pathlib import Path
sys.path.insert(0, 'wiki/scripts')
from page_utils import get_wiki_root, get_public

wiki_root = get_wiki_root()
public    = get_public(wiki_root)
hist_dir  = public / 'history'

def find_history(slug: str) -> Path | None:
    """在 history/ 各子目录中查找 <slug>.jsonl（支持分桶）。"""
    # 直接路径（无分桶）
    direct = hist_dir / f'{slug}.jsonl'
    if direct.exists():
        return direct
    # 分桶路径
    for match in hist_dir.rglob(f'{slug}.jsonl'):
        return match
    return None

missing_history = []
for slug in sorted(slugs):
    hf = find_history(slug)
    if hf is None or hf.stat().st_size == 0:
        missing_history.append(slug)
```

---

## T2 — recent 足迹检查

对每个 slug，验证 `recent.lite.jsonl` 中存在 `"page": slug` 的条目。

```python
import json
from pathlib import Path
sys.path.insert(0, 'wiki/scripts')
from page_utils import get_wiki_root, get_public

wiki_root   = get_wiki_root()
public      = get_public(wiki_root)
recent_file = public / 'recent.lite.jsonl'

# 读取 recent 中所有页面名
recent_pages: set[str] = set()
if recent_file.exists():
    for line in recent_file.read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            entry = json.loads(line)
            recent_pages.add(entry.get('page', ''))
        except json.JSONDecodeError:
            pass

missing_recent = [s for s in sorted(slugs) if s not in recent_pages]
```

---

## 输出格式

```
edit-trail-verify: 本轮编辑 N 个页面

✓ T1 history 足迹   N 页通过
✗ T1 history 缺失   2 页：
  - 价值投资
  - 市盈率

✓ T2 recent 足迹    N 页通过
✗ T2 recent 缺失    1 页：
  - 市盈率

总计：2 项缺 history，1 项缺 recent
修复：python3 wiki/scripts/record_revision.py <slug> --summary "<本轮操作描述>"
```

全部通过时：

```
edit-trail-verify: 本轮编辑 N 个页面 — ✓ 全部通过
```

---

## 修复命令

对每个报告的 slug，运行：

```bash
python3 wiki/scripts/record_revision.py <slug> \
  --summary "chore: 补录本轮编辑足迹" \
  --author butler
```

`record_revision.py` 同时写入 history 和 recent，幂等，可重复运行。

---

## 与现有工具的关系

| 工具 | 职责 |
|------|------|
| `record_revision.py` | 写入 history + recent，CHK9 的修复工具 |
| `backfill_recent.py` | 从 git 历史批量回填，用于补救历史缺口 |
| `record_action.py` | 写 actions.jsonl，是 CHK9 T1/T2 输入来源之一 |
| `check_size_loss.py` | 检测内容净损失，与 CHK9 同属出口质量门 |

---

## WU 说明

8 WU（输入解析 2 / T1 history 扫描 3 / T2 recent 扫描 2 / 报告输出 1）。
