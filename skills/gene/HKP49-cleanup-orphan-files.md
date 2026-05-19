---
id: HKP49-cleanup-orphan-files
group: HKP
wu: 8
diff_limit: 每轮一次
sources: [shiji-kb]
scope: general
applicable: true
origin: shiji-kb scripts/cleanup_orphan_files.py——文件名 vs frontmatter id 不一致检测与清理；2026-05 移植
tags: []
born: 2026-05-14
---

# HKP49 cleanup-orphan-files — 孤立文件清理

**定义**：检测 pages 目录中文件名与 frontmatter id 字段不一致的文件，支持四种分类处理：STALE_COPY（改名残留，可安全删除）、NAME_MISMATCH_IN_REG（需重命名）、ORPHAN_NO_REG（无注册信息）、CONTENT_MISMATCH（内容填错实体，保留待修）。

## 脚本

```bash
# 预览（不修改）
python3 wiki/scripts/cleanup_orphan_files.py --dry-run

# 删除 + 重命名
python3 wiki/scripts/cleanup_orphan_files.py --delete --rename

# 指定目录
python3 wiki/scripts/cleanup_orphan_files.py --pages-dir docs/wiki/pages --registry docs/wiki/pages.json
```

## WU 说明

8 WU（扫描 2 WU + 比对 3 WU + 审查 2 WU + 操作 1 WU）。
