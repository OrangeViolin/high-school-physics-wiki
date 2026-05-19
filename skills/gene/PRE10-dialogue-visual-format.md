---
id: PRE10-dialogue-visual-format
group: PRE
wu: 20
diff_limit: 每章≤15行
sources: [three-body]
scope: literary-fiction
applicable: true
priority: P-P2
tags: []
born: 2026-05-17
---

# PRE10 dialogue-visual-format — 对话/引文视觉格式标准化

**定义**：管理原文章节中的长对话/引文视觉格式——长对话缩进规则、韵文换行规则、引文底色规则。兼顾源文本标记调整和前端渲染逻辑（CSS/JS）。

## 格式规则

### 规则一：长对话缩进

超过 100 字的连续对话段落使用缩进块格式：

```markdown
> 对话内容段落一。人物连续说话超过 100 字时，整体置于 blockquote 内。
>
> 如有分段，分段处保留空行。每段末尾不加分隔标记。
```

适用条件：
- 单段对话原文 > 100 字（含人物对白和叙述）
- 同一人物的连续长篇独白
- 多人对话中某人占主导的长篇发言

### 规则二：韵文换行

韵文（诗词、曲词、判词等）按行独立换行：

```markdown
> 韵文第一行
> 韵文第二行
> 韵文第三行
>
> （下阕/下一首）
> 韵文第四行
```

适用条件：
- 所有韵文体（诗词曲赋判词）
- 每行独立占一个 `> ` 行
- 章节/段落之间用空行隔开

### 规则三：引文底色

通过 CSS class 标记特殊底色的引文块：

```markdown
::: {.dialogue-speech}
人物名：对话内容全文。
:::
```

适用场景：
- 需要与前文叙述区分的长篇引文
- 官方文告、信件、奏章
- 人物梦境、幻觉、回忆内容

## CSS / JS 渲染规则

### CSS 样式

```css
/* 长对话缩进 */
blockquote.dialogue-long {
    margin: 1em 0;
    padding: 0.8em 1.2em;
    border-left: 3px solid var(--color-accent);
    background: var(--color-bg-subtle);
    line-height: 1.8;
}

/* 韵文换行 */
blockquote.verse {
    margin: 1em 0;
    padding: 0.5em 1.2em;
    border-left: none;
    font-family: var(--font-serif);
    line-height: 2;
    text-align: center;
}

/* 引文底色 */
.dialogue-speech {
    display: block;
    margin: 1em 0;
    padding: 1em 1.5em;
    background: var(--color-bg-highlight);
    border-radius: 4px;
    font-style: italic;
}
```

### JS 辅助逻辑（可选）

```javascript
// 自动将长对话 (>100字) 标记为 long-dialogue 类
document.querySelectorAll('blockquote').forEach(bq => {
    const text = bq.textContent.replace(/\s/g, '');
    if (text.length > 100 && !bq.classList.contains('verse')) {
        bq.classList.add('dialogue-long');
    }
});
```

## 执行步骤

### 步骤一：扫描长对话和长引文段落

```python
def scan_dialogues(markdown_text):
    """
    扫描全文，标记需要格式化的对话/引文段落：
    1. 识别 > 100 字的对话段落
    2. 识别韵文段落（诗词曲赋）
    3. 识别特殊文本（文告、信件、奏章、梦境）
    """
    paragraphs = markdown_text.split('\n\n')
    targets = {'long_dialogue': [], 'verse': [], 'special': []}
    
    for i, para in enumerate(paragraphs):
        clean = re.sub(r'\s', '', para)
        if len(clean) > 100 and '道' in para or '说' in para or '曰' in para:
            targets['long_dialogue'].append((i, para[:50]))
        # 韵文检测：逐行短句 + 押韵特征
        lines = para.strip().split('\n')
        if all(5 <= len(l.strip()) <= 20 for l in lines if l.strip()):
            targets['verse'].append((i, para[:50]))
        # 特殊文本检测
        special_markers = ['奏曰', '上书', '信曰', '书云', '梦']
        if any(m in para for m in special_markers):
            targets['special'].append((i, para[:50]))
    
    return targets
```

### 步骤二：按规则标记格式

对识别出的目标段落应用对应格式规则：

1. **长对话** → 包裹 blockquote，添加 `.dialogue-long` 类
2. **韵文** → 逐行 `> ` 格式，添加 `.verse` 类
3. **特殊引文** → 使用 `::: {.dialogue-speech}` fenced div

### 步骤三：确保不修改原文文字只调整格式标记

关键约束：
- **不得改动原文文字**（包括标点、空格、分段）
- 仅添加/修改格式标记（blockquote、class、fenced div）
- 操作前后验证文字完整性（参考 PRE8 的 `verify_no_data_loss`）

### 步骤四：检查渲染效果

- 使用 `bash wiki/wiki.sh` 启动本地预览
- 检查长对话缩进是否正确
- 检查韵文是否按行排列、居中
- 检查特殊引文底色是否区分明显
- 在移动端和桌面端分别查看

### 步骤五：同步前端 CSS/JS 规则

- 将 CSS 规则添加到引擎 `main.css` 中
- 如需 JS 辅助逻辑，添加到引擎对应 JS 文件中
- 确保样式不与现有主题冲突
- 测试暗色/亮色模式的显示效果

CSS 文件位置确认：

```bash
# 引擎 CSS 文件路径
docs/wiki/assets/css/main.css
# 或主题特定 CSS
docs/wiki/assets/css/themes/
```

## 不适用的情况

- 短对话（≤100字）保持原文 inline 格式不做处理
- 人物之间快速交替的对白（"A说"→"B说"→"A说"）不做合并
- 已有正确格式的引文段落不做重复处理

## 质量要求

- 文字零修改：格式调整前后原文不可增减一字
- 渲染一致性：同一类型在所有页面使用相同格式
- 前端兼容性：CSS 样式在所有支持的浏览器中一致
- 不破坏现有格式：已有 blockquote 段落不被重复包裹

## WU 说明

20 WU / 章（扫描标记 5 WU + 格式标记 6 WU + 渲染检查 5 WU + 前端同步 4 WU）。每额外 10 段加 5 WU。

仅适用于 honglou 来源。其他来源如需执行需调整扫描规则（如特殊标记词、文体特征）。
