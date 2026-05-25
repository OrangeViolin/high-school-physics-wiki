---
id: LNT16-bucket-structure-lint
group: LNT
wu: 10
diff_limit: 只读（--fix 模式：每次移动 N 个文件）
sources: []
applicable: true
scope: general
tags: [lint, fix, structure, bucket]
born: 2026-05-25
---

# LNT16 bucket-structure-lint — pages/history 分桶结构检查与修复

**定义**：检查 `docs/wiki/pages/` 和 `docs/wiki/history/` 目录下是否存在直接放置的
`.md` 文件（即未进入分桶子目录的文件）。发现则报告；指定 `--fix` 时自动迁移到正确分桶，
并重建 `pages.json` / `pages.lite.json` 注册表。

**分桶规则**：由 `wiki/scripts/page_bucket.py` 的 `page_bucket(slug)` 函数决定（拉丁化前两字母原则）。

对应脚本：`wiki/scripts/lint_bucket_structure.py`

## 触发时机

**BIRTH 和 GROW 的每个 Phase 开始时检查一次**（作为 pre-flight 前置步骤），
确保分桶结构在整个生命周期内始终正确。

| Phase | 检查时机 |
|-------|---------|
| BIRTH Phase 0–10 | 每个 Phase 的 pre-flight 第一步 |
| GROW Phase 2/3/4/5 | Phase 初始化（3.0/5.0）或每 Phase 首轮 pre-flight |

## 执行命令

```bash
# 检查（只读，不修改）
python3 wiki/scripts/lint_bucket_structure.py

# 检查并修复（移动文件 + 重建注册表）
python3 wiki/scripts/lint_bucket_structure.py --fix

# 指定 wiki 根目录（多 wiki 环境）
WIKI_ROOT=/path/to/wiki python3 wiki/scripts/lint_bucket_structure.py --fix
```

## 检查规则

### B1 pages 根目录直接文件

`docs/wiki/pages/` 根目录下不应有任何 `.md` 文件，所有页面必须在分桶子目录中。

```
docs/wiki/pages/刘备.md          ← 错误，应在 docs/wiki/pages/li/刘备.md
docs/wiki/pages/About.md         ← 错误，应在 docs/wiki/pages/ab/About.md
docs/wiki/pages/li/刘备.md       ← 正确
```

### B2 history 根目录直接文件

`docs/wiki/history/` 根目录下不应有任何 `.md` 文件，所有历史版本必须在分桶子目录中。

```
docs/wiki/history/刘备.v1.md     ← 错误，应在 docs/wiki/history/li/刘备.v1.md
```

### B3 分桶名不一致（--fix 模式同时修复）

若文件已在某子目录下，但子目录名与 `page_bucket(slug)` 计算结果不一致（旧算法遗留），
也视为分桶错误，需迁移到正确子目录。

## --fix 执行流程

```python
for each 错误分桶文件:
    1. 计算正确桶名: bucket = page_bucket(slug)
    2. 确保目标目录存在: os.makedirs(target_dir, exist_ok=True)
    3. 检查目标路径无冲突: target.exists() → 报错并跳过
    4. 移动文件: shutil.move(src, target)
    5. 记录迁移日志

重建注册表:
    python3 wiki/scripts/build_registry.py docs/wiki/pages --out docs/wiki/pages.json
    （pages.lite.json 由 build_registry.py 同步输出）
```

## 输出格式

```
lint_bucket_structure:

B1 pages 根目录直接文件:
  - docs/wiki/pages/刘备.md → 应移至 docs/wiki/pages/li/刘备.md
  - docs/wiki/pages/about.md → 应移至 docs/wiki/pages/ab/about.md

B2 history 根目录直接文件:
  - docs/wiki/history/刘备.v1.md → 应移至 docs/wiki/history/li/刘备.v1.md

总计: 3 个文件分桶错误（B1=2, B2=1）
建议运行: python3 wiki/scripts/lint_bucket_structure.py --fix
```

`--fix` 模式额外输出：

```
已迁移: docs/wiki/pages/刘备.md → docs/wiki/pages/li/刘备.md
已迁移: docs/wiki/pages/about.md → docs/wiki/pages/ab/about.md
已迁移: docs/wiki/history/刘备.v1.md → docs/wiki/history/li/刘备.v1.md
重建注册表: docs/wiki/pages.json（共 N 页）
✅ 分桶修复完成，共迁移 3 个文件
```

## 后置检查

- [ ] `docs/wiki/pages/` 根目录无 `.md` 文件（只含子目录）
- [ ] `docs/wiki/history/` 根目录无 `.md` 文件（只含子目录）
- [ ] `pages.json` 注册表已重建（仅 --fix 模式）
- [ ] git add 包含迁移的文件路径变更和更新后的 `pages.json`

## WU 说明

10 WU（目录扫描 3 WU + 迁移执行 4 WU + 注册表重建 3 WU）。通常秒级完成。
