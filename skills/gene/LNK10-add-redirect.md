---
id: LNK10-add-redirect
group: LNK
wu: 5
diff_limit: 新文件1行
sources: [shiji-kb]
applicable: true
priority: H-P2
scope: general
tags: []
born: 2026-05-10---

# LNK10 add-redirect — 建重定向页

**定义**：为已有页面的别名（aliases 字段中的值）新建独立 REDIRECT 文件，使 broken link 能自动解析。

## 与 C3 add-alias 的区别

- C3 add-alias：在已有页面加 alias（修改 frontmatter）
- LNK10 add-redirect：新建 `pages/{别名}.md` 文件（内容仅一行 REDIRECT）

## 触发条件

- 页面有 `aliases:` 字段，但部分别名没有对应的 REDIRECT 页面
- 或 broken link TARGET 确认为已有页面别名，但缺少 REDIRECT 文件

## 执行步骤

1. 确认别名对应的规范页面 id
2. 新建重定向页面（路径取决于分桶，脚本自动处理）：

   ```bash
   python3 wiki/scripts/add_page.py 别名 - --summary "redirect: → 规范页id" --author butler << 'EOF'
   ---
   id: 别名
   type: redirect
   ---
   #REDIRECT [[规范页id]]
   EOF
   ```

## 后置检查

- REDIRECT 文件存在
- 内容仅一行 `#REDIRECT [[...]]`
- alias_index 已更新
