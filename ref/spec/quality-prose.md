# 散文质量强制规范

> **enrich / butler 等所有内容生成操作必须遵守。** 违反会被 `edit_page.py` 代码级拦截。

## 两条绝对禁令

### 禁令一：禁止用 `——` 连接句子

| ❌ 禁止写法 | ✅ 正确写法 |
|---|---|
| `「引文」——这说明……` | `「引文」。这说明` 或 `「引文」：这说明` |
| `X——Y——Z` | `X。Y。Z` 或 `X，Y，Z` |
| `X在于——Y` | `X在于：Y` |

**允许的三种破折号用法**：
1. 强调插入语（`A——B——A`）
2. 声音延长
3. 话题突转

**约束**：每段最多使用 **1 个 `——`**（即成对插入语 `A——B——A` 含 2 个标记，视为一次使用）。prose 层 `——` 总数目标：**清零**。

### 禁令二：每段不得超过 200 字

- 正文段落上限 200 字（按 `len()` 计算）
- 标题行、引用块（`> `）、列表项（`- `、`* `）不计
- 超长段落必须按逻辑拆分为多段

## 三层强制体系

| 层 | 位置 | 机制 | 能否绕过？ |
|---|---|---|---|
| **入口警示** | `enrich/SKILL.md` + `butler/SKILL.md` | agent 启动时即读入禁令横幅 | 软性，但下一层是硬的 |
| **自动修复** | `edit_page.py` → `_fix_em_dashes()` | 写文件前自动将 `——这` → `。这` | 无害，不绕过 |
| **硬拦截** | `edit_page.py` → `_check_emdash_density()` + `_check_para_length()` | 含 2+ `——` 或超 200 字段落拒绝写入 | ❌ **不可绕过** |

> **例外**：fenced code block（```` ``` ````）内部的段落不参与散文质量检查，避免 YAML/伪代码因含空行被拆段误拦。

第三层工作原理：`edit_page.py` 是 enrich-quality 写文件的**唯一通道**。每次写入前执行：

```python
new_content = _fix_em_dashes(new_content)        # 自动修复 ——这
_check_emdash_density(body)     # 铁律4：2+ —— → 退出码 7
_check_para_length(body)        # 铁律5：超 200 字 → 退出码 8
```

## 如果被拦截

退出码 7（破折号密度）或 8（段落超长）时，`edit_page.py` 会打印违规段落预览。处理方式：

1. 查看哪段有问题（终端会打印段落号 + 前 80 字预览）
2. 手动改写（拆分长段、替换 `——` 为规范标点）
3. 重新提交

辅助工具：
```bash
python3 scripts/gene/scan_dash_density.py              # 扫描全库
python3 scripts/gene/scan_dash_density.py PAGE_ID       # 检查单页
```

## 禁令三：正确去除 `【】` 括号

`corpus_search.py` 搜索结果为标注匹配位置，会将命中词用 `【】` 包裹返回。去除括号时两种错误模式必须避免：

### 模式 A：丢字

原文"神经网络"、搜索"网络" → 返回"神经【网络】" → 若删除 `【网络】` 得"神经"（错误！应为"神经网络"）。

当关键词是单字且出现在复音词中时最易发生，如 `马【鞭】子` → 错误去除得 `马子`。

**规则**：去除 `【】` 时只删除括号本身，**不得删除关键词**。`【关键词】` → `关键词`，而非空字符串。

### 模式 B：空 wikilink

原文已有 `[[词条]]` → 搜索返回 `[[【词条】]]` → 若将 `【词条】` 替换为 `[[词条]]` 得 `[[[[词条]]]]`（错误！应只去除 `【】` 保留 `[[词条]]`）。

**规则**：替换前检查关键词两侧是否有 `[[]]` 包裹，有则跳过替换。

### 检测工具

```bash
# 扫描全库 blockquote 中的丢字问题
python3 wiki/scripts/lint_missing_chars.py

# 自动修复（逐个确认）
python3 wiki/scripts/lint_missing_chars.py --fix
```

违反后果见 `ref/spec/writing-principles.md §2`（溯源测试）。

## 适用范围

此规范适用于所有使用 memex 引擎的 wiki 项目。各项目可在 `LAW.md` 中调整具体阈值（如允许 prose 层保留 1 处破折号），但**不得取消硬拦截**。

## 参考

- 血泪教训：红楼梦 wiki（2026-05-08）批量修复 11 页，每页 5–12 处 `——` 被滥用为句读
- 实现：`wiki/scripts/edit_page.py` 中的 `_fix_em_dashes()`、`_check_emdash_density()`、`_check_para_length()`
- 检测：`scripts/gene/scan_dash_density.py`
- 基因：`skills/gene/HKP31-fix-dash-density.md`
