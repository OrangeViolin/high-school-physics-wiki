# RFC-memex-0027: QUO7 i18n 支持——非 CJK 页面 PN 检查适配 WIKI_LANG

- **Status**: implemented
- **Date**: 2026-05-25
- **Issue**: https://github.com/baojie/memex/issues/152
- **Source wiki**: memex
- **Target**: `skills/gene/QUO7-pn-format-lint.md` + `wiki/scripts/butler/pn_format_lint.py`

---

## Problem

QUO7-pn-format-lint 及其配套脚本 `pn_format_lint.py` 目前完全假设 CJK 环境，所有检测模式和自动修复均硬编码中文字符（全角括号 `（）`、中文逗号 `，`、"至"等）。对于 `WIKI_LANG=en` 的非 CJK wiki（如 aima），会产生大量误报和误修。

具体冲突点：

| 模式 | zh（正确行为） | en（当前误报/误修） |
|------|---------------|-------------------|
| E 半角括号 | `(001-023)` 是错误，需修复为 `（001-023）` | `(001-023)` **是正确格式**，不应报告 |
| H 表格裸 PN | 补全角括号 `（001-054）` | 应补半角括号 `(001-054)` |
| A 逗号分隔 | `（001-038，003-001）` 含中文逗号 | `(001-038, 003-001)` 含英文逗号 |
| D 范围 | `（001-015至001-018）` 含"至" | `(001-015 to 001-018)` 或 `(001-015)-(001-018)` |
| J 裸 PN | 描述说"缺少全角括号" | 应说"缺少括号"，类型依语言 |
| K 方括号→圆括号 | → `（001-023）`（K→E 接力） | → `(001-023)` 即可，E 不应触发 |

## Root cause

1. QUO7 诞生于 three-body wiki（CJK-only），迁移到 memex 共享后未做 i18n 适配
2. `pn_format_lint.py` 不读取 `WIKI_LANG`（`local/config.md` 中的语言配置），所有模式无语言感知
3. 自动修复函数 `fix_issue()` 中全角括号 `（）` 是字面量硬编码，无语言分支

## Proposed change

### 1. `pn_format_lint.py` 改造

**1a. 添加 WIKI_LANG 检测**（复用 add_page.py 的 `_detect_lang()` 模式）：

```python
def _detect_lang(wiki_root: Path) -> str:
    config = wiki_root / 'local' / 'config.md'
    if config.exists():
        for line in config.read_text(encoding='utf-8').splitlines():
            if line.startswith('WIKI_LANG='):
                return line.split('=', 1)[1].strip()
    return 'zh'
```

**1b. 全局语言开关**：在 `main()` 中调用 `_detect_lang()`，将 `is_cjk`（或 `lang`）传入 `check_page()` 和 `fix_issue()`。

**1c. 模式级别改造**：

| 模式 | zh 行为 | en 行为 |
|------|---------|---------|
| E | 半角括号 → 全角（修复） | **跳过**（半角是正确格式） |
| H | 补全角括号 `| （001-054） |` | 补半角括号 `| (001-054) |` |
| A | 匹配中文逗号 `，` | 匹配英文逗号 `,`（正则增强，不分语言但双兼容） |
| D | 匹配"至" | 匹配" to "（正则增强） |
| J | 描述"缺少全角括号" | 描述"缺少括号" |
| K | → 半角 `(001-023)`（由 E 接力转全角） | → 半角 `(001-023)`（直接正确） |

**1d. 修复函数 `fix_issue()` 改造**：

```python
def fix_issue(pattern_id: str, text: str, is_cjk: bool = True) -> str:
    paren_left = '（' if is_cjk else '('
    paren_right = '）' if is_cjk else ')'
    ...
```

K 模式的 fix 不变（始终输出半角）；E 模式在 `is_cjk=False` 时跳过。

### 2. `QUO7-pn-format-lint.md` 更新

- 检测模式表增加"语言适配"列，说明各模式在 zh/en 下的差异
- 前置条件增加 WIKI_LANG 检测说明
- 参考规则中的 WIKI_LANG 说明补充 en 规则

---

## Alternatives considered

1. **按目录分离（zh/en 两套脚本）**：维护成本翻倍，不采纳
2. **仅在 gene 文档标注、不动脚本**：脚本误修会破坏 en wiki 数据，不可接受
3. **在 pn_patterns.py 中增加语言参数**：当前正则已集中在 pn_patterns.py，也可在此层做语言分支，但脚本层的 `_detect_lang()` 仍需要。推荐方案是脚本层感知语言、传给 check/fix，正则层保持纯模式匹配

---

## Implementation

**Review**: faithful
**Date**: 2026-05-25
**Commits**:
- baojie/memex@706bb0d0cf5239b7c644dc25c78b4fef84d1fa4d: feat(QUO7): RFC-memex-0027 QUO7 i18n 支持
