# 页面分片迁移标准流程

> RFC-tongjian-0002。将 wiki `pages/` 从平铺结构迁移至分桶结构的标准流程。
> 详细算法设计见 `ref/spec/data-page-bucket.md`。

---

## 触发条件

`pages/` 文件数 > **5,000**。

检查方法：

```bash
find wiki/public/pages -maxdepth 1 -name "*.md" | wc -l
```

超过阈值后应立即规划迁移，避免 `git status` / `ls` 卡顿累积。

---

## 算法选择

| Wiki 语言 | 算法 | 说明 |
|-----------|------|------|
| 中文 wiki | 拼音前 2 字母 | 需 `pypinyin`；保留语义可读性 |
| 英文 wiki | ASCII 字母前 2 位 | 直接取首两个字母数字（小写） |
| 混合 / 其他 | 拉丁化后两字母 | NFD 正规化取 alpha；无法拉丁化时 UTF-8 hex |

**统一使用 `wiki/scripts/page_bucket.py` 的 `page_bucket()` 函数**，禁止各 wiki 自行实现。

---

## 迁移步骤

### 1. 预检与 dry-run

```bash
# 先 dry-run，确认文件分布
python3 wiki/scripts/migrate_buckets.py --dry-run

# 检查最大桶占比（建议 < 10%）
python3 wiki/scripts/migrate_buckets.py --dry-run --stats
```

### 2. 五轮审计（迁移前）

逐轮扫描，找出所有硬编码平铺路径：

| 轮次 | 范围 | 模式 |
|------|------|------|
| R1 | 核心脚本 | `glob("*.md")` → 改 `rglob` |
| R2 | 全部 wiki/scripts | `f"pages/{slug}.md"` → `resolve_page_file()` |
| R3 | Skill 文档 | `pages/<page>.md` 引用 |
| R4 | 原子动作 | 硬编码路径 |
| R5 | 全库 grep | `grep -r "pages/" --include="*.py"` |

### 3. 执行迁移

```bash
# 正式迁移（移动文件）
python3 wiki/scripts/migrate_buckets.py

# 重建注册表
python3 wiki/scripts/build_registry.py wiki/public/pages \
  --out wiki/public/pages.json \
  --out-lite wiki/public/pages.lite.json
```

### 4. 五层验证（17 项）

| 层 | 内容 | 项数 |
|----|------|------|
| L1 | 文件计数：迁移前后总数一致 | 1 |
| L2 | registry 完整性：每页有 path、type、label | 3 |
| L3 | 前端加载：抽检 10 页可正常渲染 | 1 |
| L4 | 脚本空跑：add_page、edit_page、build_backlinks 无报错 | 3 |
| L5 | Git 状态：无意外 untracked/deleted 文件 | 1 |
| 其余 | history 路径一致性、FTS 索引重建、wikilink 解析 | 8 |

参考 `tongjian/wiki/scripts/verify_buckets.py` 实现完整验证脚本。

迁移后可直接运行 memex 测试套件做系统级回归验证：

```bash
# 对迁移目标 wiki 运行全套分桶正确性测试（Python 52 项 + JS 29 项）
bash wiki/tests/run_bucket_tests.sh --wiki <目标wiki路径>
```

详见 `ref/spec/data-page-bucket.md` §7 和 `wiki/tests/` 目录。

### 5. 降级策略

若某条目 registry 中无 `path` 字段，前端自动 fallback 到 `pages/{pid}.md`（平铺路径），
不影响未迁移 wiki 的正常使用。

---

## 参考

- `ref/spec/data-page-bucket.md` — 算法设计、分布分析、测试套件说明
- `wiki/scripts/page_bucket.py` — 共享实现
- `wiki/tests/` — 分桶正确性测试套件（5 层，81 项）
- `tongjian/ref/BUCKET_MIGRATION_RECORD.md` — 实际迁移全记录（5 轮审计、11 脚本修复）
- `tongjian/wiki/scripts/verify_buckets.py` — 验证脚本参考实现
