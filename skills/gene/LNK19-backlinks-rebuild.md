---
id: LNK19-backlinks-rebuild
group: LNK
wu: 10
diff_limit: 1文件（backlinks.json）
priority: H-P2
scope: general
applicable: true
sources: []
tags: []
born: 2026-05-19---

# LNK19 backlinks-rebuild — 重建反向链接索引

**定义**：运行 `build_backlinks.py` 重建 `docs/wiki/backlinks.json`，确保前端 backlinks 面板与页面链接关系保持同步。

## 触发场景

- 新增或删除页面后
- 批量修改 wikilink 后（BLK3/BLK4/LNK2 等基因执行完毕）
- 发现前端 backlinks 面板数据陈旧或缺失时
- `pages.json` 注册表重建后

## 执行步骤

1. 确认当前目录为项目根（`WIKI_ROOT` 能被 `page_utils` 自动识别）
2. 运行重建命令：
   ```bash
   python3 wiki/scripts/build_backlinks.py --stats
   ```
3. 确认输出中写入路径为 `docs/wiki/backlinks.json`，并记录覆盖页数与总链接数
4. 将更新后的文件加入暂存区：
   ```bash
   git add docs/wiki/backlinks.json
   ```

## 后置检查

- `docs/wiki/backlinks.json` 修改时间已更新
- 输出行"覆盖 N 个被引用页，共 M 条反向链接"中 N、M 均大于零
- 若 N 或 M 为零，检查 `pages.json` 是否最新（先运行 `build_registry.py`）

## 注意

- 本基因仅更新 `backlinks.json`，不修改任何页面文件
- 若需同时重建注册表，先执行 `python3 wiki/scripts/build_registry.py`，再执行本基因
- `--stats` 参数会额外打印被引用最多的 Top 10 页面，可省略
