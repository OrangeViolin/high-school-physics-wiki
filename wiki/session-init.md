# Wiki 会话初始化参考

> 本文档是 CONSTITUTION.md §2（页面编辑工具链）和 §0.8（会话启动强制检查）的快速参考版本，
> 供会话启动时快速确认编辑协议。详细规则以 CONSTITUTION.md 为准。

---

## 环境确认

```bash
# 确认 MEMEX_ROOT
echo $MEMEX_ROOT
# 若未设置：
# export MEMEX_ROOT="$HOME/memex"

# 确认共享脚本可用
ls "$MEMEX_ROOT/wiki/scripts/edit_page.py"
ls "$MEMEX_ROOT/wiki/scripts/add_page.py"
ls "$MEMEX_ROOT/wiki/scripts/record_revision.py"
```

---

## 编辑协议（铁律）

**绝对禁止直接使用 Edit / Write 工具修改 `docs/wiki/pages/` 下的文件。**

所有 wiki 页面写入必须经过共享脚本，以确保 wiki revision 历史完整性：

```bash
# 新建页面
python3 "$MEMEX_ROOT/wiki/scripts/add_page.py" SLUG - \
    --summary "add: SLUG" --author butler << 'EOF'
[完整页面内容]
EOF

# 编辑已有页面
python3 "$MEMEX_ROOT/wiki/scripts/edit_page.py" SLUG - \
    --summary "edit: SLUG" --author butler << 'EOF'
[完整新内容，必须保留旧版所有 ## 节]
EOF

# 手动补录 revision（直接 Edit 后的补救）
python3 "$MEMEX_ROOT/wiki/scripts/record_revision.py" SLUG \
    --summary "补录: 描述" --author butler
```

---

## 语义约定

- **"revision"、"历史"、"history"** 在 wiki 页面上下文中，默认指 **wiki page revision 系统**
  （`wiki/history/*.jsonl` 增量链 + `wiki/recent.lite.jsonl`），**非 git 历史**
- 编辑后检查：`recent.lite.jsonl` 是否新增了对应条目

---

## 已知绕过路径（禁止）

| 绕过方式 | 禁止原因 |
|---------|---------|
| 直接 Edit/Write `docs/wiki/pages/**/*.md` | 不触发 revision 记录 |
| 脚本写入页面但不调用 record_revision.py | 同上 |
| Python `open(path, 'w')` 直接写页面 | 同上 |

判断依据：**是否触发 revision 记录**，而非调用工具名。

---

## 违规补救

发现未记录 revision 的编辑后，立即补录：

```bash
python3 "$MEMEX_ROOT/wiki/scripts/record_revision.py" SLUG \
    --summary "补录: 描述" --author butler
```

脚本列表：`$MEMEX_ROOT/wiki/scripts/README.md`
