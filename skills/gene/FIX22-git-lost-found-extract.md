---
id: FIX22-git-lost-found-extract
group: FIX
wu: 8
diff_limit: 事件驱动
sources: [shiji-kb]
scope: general
applicable: true
origin: shiji-kb scripts/git_lost_found_extract.py——从 git lost-found 恢复误删内容；2026-05 移植
tags: [fix, batch]
born: 2026-05-14
---

# FIX22 git-lost-found-extract — Git 丢失 blob 救援

**定义**：从 `.git/lost-found/other/` 中提取 blob，按首行内容自动分类（heading_md/frontmatter/html/text/other），dump 到 rescue 目录并生成摘要索引。误删文件后从 `git fsck --lost-found` 恢复的配套工具。

## 脚本

```bash
# 先运行 git fsck 产生 lost-found
git fsck --lost-found

# 提取并分类所有 blob
python3 wiki/scripts/git_lost_found_extract.py

# 仅提取 markdown 文件
python3 wiki/scripts/git_lost_found_extract.py --pattern "*.md"

# 指定输出目录
python3 wiki/scripts/git_lost_found_extract.py --output /tmp/rescue

# 预览（不 dump）
python3 wiki/scripts/git_lost_found_extract.py --dry-run
```

## WU 说明

8 WU（lost-found 扫描 1 WU + blob 提取 2 WU + 分类 2 WU + 索引生成 2 WU + 审查 1 WU）。
