# TODO

## 1. 页面分桶方案设计

**背景**：shiji-kb（20,833 页）和 tongjian（19,258 页）的单目录平铺已导致 `ls`/`git status` 缓慢。tongjian 已率先实现拼音分片（`ref/BUCKET_DESIGN.md`），需要将此经验泛化为共享规范。

**参考来源**：
- `tongjian/ref/BUCKET_DESIGN.md` — 拼音分片算法、方案对比、分布数据、历史分桶
- `tongjian/ref/BUCKET_MIGRATION_RECORD.md` — 迁移全记录：5 轮审计方法论、11 个脚本修复模式（CRITICAL/HIGH/MEDIUM）、Skill 文档 20+ 处修复、SPA 适配（`meta.path` + `_historyBucket()` 降级）、17 项验证清单（5 层 T1–T11）

**任务**：
- [ ] 在 `ref/` 下创建共享的分桶设计规范（泛化 tongjian 经验）
  - 分片算法选择：拼音前缀 vs hash vs 按类型，各 wiki 可按语言/内容选择
  - 触发阈值：页面 > 5,000 建议分桶
  - 分布目标：最大桶 ≤ 10%，与 `build_registry.py` 桶无关
  - 迁移模式：`os.rename()` 零拷贝，dry-run 先行
- [ ] 设计通用迁移审计方法论（借鉴 tongjian 5 轮递进扫描）
- [ ] 列出共享组件中需适配的路径模式清单：
  - `glob("*.md")` → `rglob("*.md")`
  - `os.listdir()` → `rglob()`
  - 硬编码 `PAGES / f"{slug}.md"` → `resolve_page_file()`
  - 前端 `fetch(pages/{pid}.md)` → 使用 `meta.path`
  - 前端 history 读取 → 从 path 提取桶名前缀
- [ ] 设计 registry `path` 字段规范 + 前向兼容降级（无 `path` 字段的旧记录回退平铺）
- [ ] 评估 shiji-kb 分桶优先级（其 20,833 页规模已超 tongjian）
- [ ] 设计验证脚本框架（借鉴 tongjian 5 层 17 项测试：文件系统 → 解析 → 脚本 → 数据完整性 → 边界）

## 2. Line-hash history 的 CDN 缓存 bug

**背景**：diff 插件查看版本差异时，会读取 `history/<bucket>/<page>.jsonl`（或 `recent.diff.jsonl`）中的行 hash 数据。若该文件被 CDN 缓存，页面编辑后新增的修订行（含 hash）可能命中旧缓存，导致 diff 渲染时找不到最新行而报错（`rev not found`）。

**任务**：
- [ ] 复现并确认问题：在有 CDN 的环境下编辑分桶页面后立即查看 `?diff=`，观察是否出现 `rev not found`
- [ ] 评估影响范围：`recent.diff.jsonl`、`history/<bucket>/<page>.jsonl`、归档文件三类路径中哪些可能被缓存
- [ ] 方案：在 `publish.sh` 或 Droplet 部署时对 history 文件设置 `Cache-Control: no-cache` 或短 TTL；或改用带版本戳的 URL（如 `?v=<ts>`）
- [ ] 考虑与 TODO #3（Droplet 部署方式优化）合并讨论

## 3. History 体积缩减方案

**背景**：各 wiki 的 `wiki/public/history/` 目录累积了大量修订历史 JSONL 文件，体积不断增长。

**参考来源**：
- `https://claude.ai/chat/279c18ec-1684-4012-bd74-33b6c86359ca` — 方案规划灵感

**当前探索**：tongjian 在实验 line hash 压缩方法——对每行 revision 记录做 hash，重复行仅存 hash 引用，消除冗余。但即使压缩后，海量小文件依然占用大量磁盘 inode 和元数据空间。

**长远方向**：history 数据最终应迁移到数据库（SQLite 或嵌入式 KV），数据库文件本身不进 git。这样既能解决小文件爆炸问题，又能获得查询效率提升。届时 wiki/public/ 目录下只保留 pages（内容页）供 git 版本管理，history 脱离 git 体系。

**任务**：
- [ ] 读取参考来源中的方案规划，形成设计文档
- [ ] 分析各 wiki history 当前体积和增长趋势
- [ ] 短期方案：line hash 压缩（消除冗余行）
- [ ] 长期方案：迁移到数据库（SQLite / 嵌入式 KV），数据库不进 git
- [ ] 评估方案对 `record_revision.py`、前端历史渲染、`check_size_loss.py`、`rotate_history_migrate.py` 等组件的影响
- [ ] 设计迁移路径（双向兼容：旧 JSONL 可读，新查询走 DB）

## 4. Droplet 部署方式优化

**背景**：当前通过 git push 部署到 Droplet。各 wiki public/ 目录下页面文件累积上万后，git push 体积越来越大，效率低下。

**任务**：
- [ ] 设计 git 之外的部署方案（rsync / scp / Droplet 直接 pull 特定目录 / 部署脚本绕过 git 历史等）
- [ ] 评估方案对现有 `publish.sh` / `/wiki` skill 的影响
- [ ] 确定各 wiki 的统一部署命令规范

## 5. Dist 版本管理

**背景**：不同 wiki 在演进过程中可能依赖不同版本的 core 或插件（如 `wiki/scripts/`、`wiki/plugins/`、`wiki/public/` 下的共享组件）。当某个 wiki 为了新功能升级了 dist 中的共享脚本，其他仍在旧流程上的 wiki 可能被意外破坏。目前没有机制记录「哪个 wiki 在哪个版本下工作正常」。

**任务**：
- [ ] 设计 dist 版本标注机制（给 dist 构建产物打版本号，或在 registry 中记录兼容版本）
- [ ] 确定版本切换策略（各 wiki 是否应锁定自己的 dist 版本？通过 git submodule / 独立分支 / 构建时选择 tag？）
- [ ] 评估对现有 `build_registry.py`、`publish.sh`、`wiki/wiki.sh` 等共享脚本的影响
- [ ] 设计兼容性测试或版本声明机制，避免升级时静默破坏
