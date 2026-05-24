---
id: SCN19-zero-revision-discovery
group: SCN
wu: 10
diff_limit: 报告最多 20 行
sources: [shiji-kb]
scope: general
applicable: true
priority: D-P2
tags: [detect, audit, history, edit]
born: 2026-05-14
---

# SCN19 zero-revision-discovery — 零修订页面检测

**定义**：发现存在页面但没有 revision 历史记录的无跟踪页面——这些页面可能是通过直接文件写入而非标准 wiki 接口创建的，缺少编辑追溯能力。

## 背景

标准 wiki 工作流要求所有页面通过 `add_page.py` / `edit_page.py` 创建或编辑，这两个脚本会自动调用 `record_revision.py` 写入 revision 记录。直接使用 Edit/Write 工具操作 `docs/wiki/pages/` 下的文件会绕过此机制，导致页面存在但无修订历史，无法溯源。

## Execution

1. **扫描页面文件**：列出 `docs/wiki/pages/` 下所有页面
   ```bash
   find docs/wiki/pages -name "*.md" | xargs -I{} basename {} .md | sort > /tmp/all_pages.txt
   ```
2. **检查 revision 记录**：检查 revision 目录和 recent 日志
   ```bash
   # 检查 revision 目录
   ls docs/wiki/revisions/ | sort > /tmp/all_revisions.txt
   # 检查 recent 日志
   grep -roh '\[\[[^]]*\]\]' docs/wiki/recent/*.md 2>/dev/null | sort -u > /tmp/all_recent_pages.txt
   # 取差集
   comm -23 /tmp/all_pages.txt /tmp/all_revisions.txt
   ```
3. **输出无跟踪页面列表**
4. **补 revision 记录**：对每个无修订记录的页面执行 FIX12 流程补记录
5. **建立提醒**：提醒团队使用标准编辑接口

## 输出格式

```
SCN19 零修订页面检测报告：YYYY-MM-DD
───────────────────────────────────
页面总数: XX
有 revision 记录: XX
零修订页面: XX
───────────────────────────────────
零修订页面列表:
  - page1.md
  - page2.md
  - ...
───────────────────────────────────
处理建议:
  1. 对以上页面执行 FIX12 流程补 revision 记录
  2. 提醒使用 add_page.py / edit_page.py 标准接口
```

## 后置检查

- 所有零修订页面已补 revision 记录
- recent 日志中可查询到这些页面的编辑记录

## WU 说明

10 WU（扫描 2 WU + 比对 2 WU + 报告 1 WU + 补记录 4 WU + 提醒 1 WU）。
