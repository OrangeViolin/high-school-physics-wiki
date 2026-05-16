# RFC-memex-0012: 新增 find_page_file() 辅助函数支持分桶单页查找

- **Source wiki**: memex
- **Target**: `wiki/scripts/page_utils.py`（新建）；`skills/atomic/` 相关 spec 更新
- **Status**: implemented
- **Date**: 2026-05-17
- **Issue**: https://github.com/baojie/memex/issues/51

## Problem

当前 `skills/atomic/` 的多个 spec 和 `wiki/scripts/` 的脚本用直接路径拼接来查找单个 wiki 页面：

```python
# 常见模式 — 在分桶后失效
page_path = PAGES_DIR / f"{slug}.md"            # 文件实际在 PAGES_DIR/X/slug.md
exists = Path(f"wiki/public/pages/{slug}.md").exists()   # 同上
```

受影响的 spec 文件（2026-05-17 审计）：

| 文件 | 代码 |
|------|------|
| `FIX6-cot-text-repair.md` | `f = pages / f'{slug}.md'` |
| `FIX8-type-field-audit.md` | `pathlib.Path(f'wiki/public/pages/{slug}.md')` |
| `HKP33-queue-cleanup.md` | `pathlib.Path(f'wiki/public/pages/{slug}.md').exists()` |
| `HKP34-high-citation-enrich.md` | `f = pages_dir / f'{slug}.md'` |
| `SCN14-premium-quality-matrix.md` | `pathlib.Path(f'wiki/public/pages/{slug}.md')` |
| `QLT7-list-page-gap.md` | `pathlib.Path(f'wiki/public/pages/{list_slug}.md')` |

分桶结构下（如 aima 的 9 桶），页面文件实际路径为 `pages/{bucket}/{slug}.md`，直接拼接 `pages/{slug}.md` 找不到文件，`.exists()` 永远返回 `False`，导致操作静默失败。

## Root cause

缺少统一的单页路径解析函数。各脚本各自实现路径拼接，无法感知桶结构。`wiki/scripts/` 中没有共享的 `find_page_file(slug)` 工具，导致重复且脆弱的路径硬编码散落各处。

## Proposed change

### 1. 新建 `wiki/scripts/page_utils.py`

提供两个核心函数，供其他脚本 import：

```python
from pathlib import Path

def find_page_file(slug: str, pages_root: Path) -> Path | None:
    """
    在 pages_root 下查找 {slug}.md，兼容平铺和分桶两种结构。
    平铺：pages_root/{slug}.md
    分桶：pages_root/{bucket}/{slug}.md（任意深度）
    返回找到的第一个匹配路径，未找到返回 None。
    """
    # 先快速检查平铺路径（向后兼容，零开销）
    flat = pages_root / f"{slug}.md"
    if flat.exists():
        return flat
    # 递归搜索桶子目录
    matches = list(pages_root.rglob(f"{slug}.md"))
    return matches[0] if matches else None


def iter_pages(pages_root: Path, pattern: str = "*.md"):
    """
    遍历 pages_root 下所有匹配 pattern 的页面文件，兼容平铺和分桶。
    等价于 pages_root.rglob(pattern)，提供统一入口以便未来扩展。
    """
    yield from sorted(pages_root.rglob(pattern))
```

### 2. 更新受影响 spec 的代码示例

```python
# 修改前（各 spec 中）
page_path = PAGES_DIR / f"{slug}.md"
if not page_path.exists():
    ...

# 修改后
from wiki.scripts.page_utils import find_page_file
page_path = find_page_file(slug, PAGES_DIR)
if page_path is None:
    ...
```

### 3. 受影响的 spec 文件（代码示例更新）

```
skills/atomic/FIX6-cot-text-repair.md
skills/atomic/FIX8-type-field-audit.md
skills/atomic/HKP33-queue-cleanup.md
skills/atomic/HKP34-high-citation-enrich.md
skills/atomic/SCN14-premium-quality-matrix.md
skills/atomic/QLT7-list-page-gap.md
```

### 4. 将 `page_utils.py` 加入 BIOS.spec.md Phase 1 说明

在 Phase 1（引擎接通）的共享脚本说明中，提及 `page_utils.py` 是页面路径解析的标准工具，子 wiki 不应自行实现路径拼接逻辑。

## Alternatives considered

**方案 A：在每个脚本中各自实现 rglob fallback**  
代码重复，维护成本高；每次发现新脚本都要打补丁，治标不治本。

**方案 B：约定桶编号规则（固定首字母/数字映射），直接计算路径**  
耦合桶结构实现细节；不同 wiki 桶数量可能不同，不通用。

**方案 C：`add_page.py` / `edit_page.py` 返回路径，调用方用返回值**  
只解决创建/编辑场景，不解决"先查找再操作"的只读场景。
