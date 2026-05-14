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

## 2. History 体积缩减方案

**背景**：各 wiki 的 `wiki/public/history/` 目录累积了大量修订历史 JSONL 文件，体积不断增长。

**参考来源**：
- `https://claude.ai/chat/279c18ec-1684-4012-bd74-33b6c86359ca` — 方案规划灵感

**任务**：
- [ ] 读取参考来源中的方案规划，形成设计文档
- [ ] 分析各 wiki history 当前体积和增长趋势
- [ ] 设计方案（压缩/归档/截断/差分存储等）
- [ ] 评估方案对 `record_revision.py`、前端历史渲染、`check_size_loss.py` 等组件的影响
- [ ] 设计迁移路径（向后兼容）

## 3. Droplet 部署方式优化

**背景**：当前通过 git push 部署到 Droplet。各 wiki public/ 目录下页面文件累积上万后，git push 体积越来越大，效率低下。

**任务**：
- [ ] 设计 git 之外的部署方案（rsync / scp / Droplet 直接 pull 特定目录 / 部署脚本绕过 git 历史等）
- [ ] 评估方案对现有 `publish.sh` / `/wiki` skill 的影响
- [ ] 确定各 wiki 的统一部署命令规范
