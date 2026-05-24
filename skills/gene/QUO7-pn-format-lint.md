---
id: QUO7-pn-format-lint
group: QUO
wu: 10
diff_limit: 自动修复
sources: [three-body]
applicable: true
scope: general
tags: [detect, fix, pn, citation, batch]
born: 2026-05-11
---

# QUO7 pn-format-lint — PN 引注格式检查

**定义**：对指定页面执行 PN 引注格式检查，自动修复可修模式，报告需手工处理的问题。支持批量全库扫描模式。

## 检测模式

| 编号 | 模式 | 自动修复 | 说明 |
|------|------|----------|------|
| A | 逗号分隔多 PN 在同一括号内 `（001-038，003-001）` | ✅ | 拆分为 `（001-038）（003-001）` |
| B | PN 在 blockquote 外独立成行 | ❌ | 需手工移入 blockquote 内部 |
| C | 多行 blockquote 末行 PN 未另起一行 | ❌ | 需手工为 PN 另起一行 |
| D | "至"在括号内 `（001-015至001-018）` | ✅ | 改为 `（001-015）至（001-018）` |
| E | 半角括号 `(001-023)` | ⚠️ | **仅 WIKI_LANG=zh** 时改为全角 `（001-023）`；WIKI_LANG=en 时半角为正确格式，跳过 |
| F | 位数错误 `（1-023）` / `（001-23）` | ✅ | 补零 |
| G | 斜杠/顿号合并多 PN `（001-038/002-001）` | ❌ | 拆分为 `（001-038）（002-001）` |
| H | 表格中裸 PN `| 001-054 |` | ✅ | 加括号：zh 用全角 `| （001-054） |`，en 用半角 `| (001-054) |` |
| I | PN 在 frontmatter description 中 | ❌ | 需手工移至正文 |
| J | 裸 PN 独立成行（无括号） | ❌ | 需手工加括号：zh 加全角，en 加半角 |
| K | 非章节页中方括号 PN `[001-023]` | ✅ | 改为半角圆括号 `(001-023)`（zh wiki 再由 Pattern E 转全角） |
| L | 相邻含 PN 的 blockquote 之间缺少空行 | ❌ | 在 blockquote 之间插入空行 |

## 前置条件

- 页面文件位于 `docs/wiki/pages/`
- 脚本自动检测 `local/config.md` 中的 `WIKI_LANG` 配置：
  - `WIKI_LANG=zh`（默认）：全角括号 `（）`，中文标点
  - `WIKI_LANG=en`：半角括号 `()`，英文标点

## 执行步骤

```bash
# 扫描所有页面
python3 wiki/scripts/butler/pn_format_lint.py

# 扫描 + 自动修复
python3 wiki/scripts/butler/pn_format_lint.py --fix

# 检查单个页面
python3 wiki/scripts/butler/pn_format_lint.py 词条名

# 指定项目
python3 wiki/scripts/butler/pn_format_lint.py --project /path/to/project
```

## 参考规则

- CONSTITUTION.md 第七节：PN（段落号）引注系统（zh/en 通用规则）
  - 行内引注括号：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`
  - 章节页段落标注：两种语言均用半角方括号 `[NNN-PPP]`
  - blockquote 引文 PN：另起一行，括号类型同行内引注
  - 多个 PN 并列：各用独立括号，不得逗号分隔
  - 范围格式：分隔词在括号外
  - 表格内 PN 列：与行内引注格式相同（按 WIKI_LANG）

## 后置检查

- `pn_format_lint.py` 报告零自动可修问题
- 残留项目（B/C/I/J）需手工处理
