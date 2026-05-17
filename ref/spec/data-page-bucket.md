# 大规模 Wiki 页面分片策略

> 当 `wiki/public/pages/` 下文件数超过数千时，单目录平铺导致 `ls`、`git status` 缓慢、文件浏览器卡顿等问题。本文档定义分片方案。
> 基于资治通鉴 Wiki（19,258 页面）的实践提炼。

---

## 1. 设计目标

1. **均衡分布** — 任何单桶不超过总文件数的 10%
2. **语义可理解** — 编辑者看到目录名能推断内容
3. **确定性** — 相同页面名永远映射到相同桶
4. **无运行时依赖** — 迁移时可用辅助库，运行时不依赖
5. **零重构** — 页面 ID、Wiki 链接、URL hash 均不变

---

## 2. 方案对比

| 方案 | 分布均匀度 | 语义性 | 实现复杂度 | 结论 |
|------|-----------|--------|-----------|------|
| 类型分片（person/concept/…） | 极差（人物可能占 30%+） | 强 | 低 | 不均匀 |
| **拼音前 2 字母** | 中等（最大 <8%） | 中 | 低 | **推荐** |
| 拼音首字母缩写 | 中等 | 中 | 中 | 类似 |
| Unicode hash | 最均匀 | 无 | 低 | 不保留语义 |
| 按内容属性分片 | 不可行（多数页面无此属性） | 强 | 高 | — |

---

## 3. 推荐算法：拼音分片

### 3.1 规则

```
输入：页面名 slug（不含 .md）
输出：2 字符桶名

1. 剥离前导标点符号（《》（）等）
2. 若首字符是 ASCII 字母或数字：
   → 取前 2 个字母数字（小写），不足补 "0"
3. 若首字符是 CJK 汉字：
   → 取第一字拼音的前 2 字母
   → 若拼音不足 2 字母（如 "阿"→"a"），取第二字首字母补足
   → 仍不足补 "0"
4. 若拼音库不可用：
   → fallback：取 UTF-8 编码前 2 字节的 hex
```

### 3.2 实现参考

```python
def page_bucket(slug: str) -> str:
    """返回桶名，如 '刘备' → 'li'"""
    ...

def page_path(slug: str) -> str:
    """返回相对路径，如 '刘备' → 'li/刘备.md'"""
    return f"{page_bucket(slug)}/{slug}.md"

def resolve_page_file(root: Path, slug: str) -> Path:
    """返回 Path 对象，查 pages/li/刘备.md"""
    return root / page_bucket(slug) / f"{slug}.md"
```

迁移时依赖拼音库（如 `pypinyin`），运行时不依赖（拼音库为可选导入，缺失时走 hex fallback）。

### 3.3 分布参考

实测 19,258 页面：

| 桶 | 文件数 | 占比 | 典型页面 |
|----|--------|------|---------|
| zh/ | 1,520 | 7.9% | 中国, 诸葛亮, 诸侯, 制, 主 |
| li/ | 1,165 | 6.0% | 刘备, 李广, 李斯, 礼, 利 |
| go/ | 1,121 | 5.8% | 公, 功, 宫, 共, 供养 |
| qi/ | 1,014 | 5.3% | 七国之乱, 齐, 前, 秦 |
| 其余 105 桶 | 1~989 | 其余 | — |

- 总桶数：109
- 最大桶占比：7.9%
- 平均桶大小：177 文件

---

## 4. 迁移策略

### 4.1 迁移脚本

一次性脚本扫描全部页面，计算桶名，用 `os.rename()`（同文件系统，零拷贝）移动文件：

```bash
python3 wiki/scripts/migrate_buckets.py [--dry-run]
```

### 4.2 受影响组件审计

分片后所有操作 pages 目录的脚本都需要适配：

| 模式 | 修改方式 | 示例 |
|------|---------|------|
| `glob("*.md")` | → `rglob("*.md")` | registry 构建、FTS 索引 |
| `os.listdir()` | → `rglob("*.md")` | 批量扫描脚本 |
| `f"pages/{slug}.md"` | → `resolve_page_file()` | add_page、edit_page |
| git diff 路径 | → 改用目录级路径 | wikilink 批量脚本 |

**审计建议**：迁移前对所有脚本做详尽审计，标记所有硬编码的平铺路径。实测在 19K 页面规模下，容易遗漏 5-7 处。

---

## 5. 前端兼容性

### 5.1 注册表扩展

`pages.lite.json` 中每条记录增加 `path` 字段：

```json
{
  "刘备": { "type": "person", "label": "刘备", "path": "li/刘备.md" }
}
```

### 5.2 渲染流程

```
用户点击 #刘备
  → registry.pages["刘备"].path  → "li/刘备.md"
  → fetch("pages/li/刘备.md")
  → 渲染
```

### 5.3 降级策略

若 registry 中某条无 `path` 字段，fallback 到 `pages/{slug}.md`，保持向前兼容。

---

## 6. History 分片

如果 `history/` 目录同样存在文件过多问题，可使用相同分片算法：

```
history/刘备.jsonl    →  history/li/刘备.jsonl
```

确保 history 和 pages 的目录结构一致，便于维护。前端通过 registry 中的 `path` 字段提取桶名。

---

---

## 7. 测试套件

`wiki/tests/` 提供五层自动化测试，覆盖分桶正确性的全链路：

| 层 | 文件 | 覆盖内容 |
|----|------|---------|
| L1 | `test_page_bucket.py` | `page_bucket()` / `page_path()` 算法：ASCII、CJK、Unicode、边界 |
| L2 | `test_page_utils.py` | `find_page_file()` / `iter_pages()`：平铺、分桶、混合、深层嵌套 |
| L3 | `test_crud_python.py` | Python CRUD：Create→registry path 正确；Read 定位；Update 就地；Delete 返回 None |
| L4 | `test_crud_frontend.mjs` | 前端 `_pageFile()` / `_historyBucket()` CRUD，附 aima 真实数据验证（38 页） |
| L5 | `test_bucket_consistency.py` | 端到端一致性：path 存在 / 无孤儿 / 算法对齐 / history 镜像 / lite 同步 / slug 匹配 / count 准确 |

```bash
# 一键运行全套（默认验证 aima wiki）
bash wiki/tests/run_bucket_tests.sh

# 指定目标 wiki
bash wiki/tests/run_bucket_tests.sh --wiki ~/work/knowledge/tongjian

# 单层运行
python3 -m pytest wiki/tests/test_page_bucket.py -v
node wiki/tests/test_crud_frontend.mjs
```

---

## 参考来源

- tongjian `ref/BUCKET_DESIGN.md`
- tongjian `ref/BUCKET_MIGRATION_RECORD.md`
- `ref/spec/directory-structure.md`
- `wiki/tests/` — 分桶正确性测试套件
