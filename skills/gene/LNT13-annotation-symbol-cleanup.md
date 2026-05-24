---
id: LNT13-annotation-symbol-cleanup
group: LNT
wu: 30
diff_limit: 每轮 ≤1 页，diff ≤20行
sources: [shiji-kb]
scope: classical-chinese
applicable: true
priority: H-P1
tags: [fix, content, edit]
born: 2026-05-18
---

# LNT13 annotation-symbol-cleanup — 标注符号清理

**定义**：清理 wiki 页面正文中从 KG 标注文件泄漏的标注符号（`〖◆〗`、`〖;〗`、`⟦⟧`、`〘〙` 等），将其还原为干净文本（可顺手转为 wikilink）。每次处理一页，diff ≤ 20 行。

与 LNT8（古籍格式专项检查）的区别：LNT8 检查的是**标注文件**（chapter_md/*.tagged.md）的格式规范；LNT13 处理的是**wiki 页面**（docs/wiki/pages/（含分桶子目录）/*.md）中的标注符号泄漏——两者检查对象不同。

## 残留符号识别

```bash
# 全库扫描
find docs/wiki/pages -name "*.md" -exec grep -rl '〖\|⟦\|〘' {} + | head -20

# 定位具体行
grep -n '〖\|⟦\|〘' "$(find docs/wiki/pages -name "问题页.md" | head -1)"
```

## 符号清理规则

| 符号形式 | 清理结果 | 说明 |
|---------|---------|------|
| `〖◆实体〗` | `[[实体]]` | 实体标注 → wikilink（若有对应页面） |
| `〖◆显示\|规范〗` | `显示` | 消歧实体 → 只保留显示名 |
| `〖;职位〗` | `职位` | 职位标注 → 纯文本 |
| `⟦动词⟧` | `动词` | 动词标注 → 纯文本 |
| `〘※成语〙` | `成语` | 成语标注 → 纯文本 |
| `〖~X〗` | `X` | 异体字标注 → 规范字 |

**注意**：`〖◆显示|规范〗` 只保留**显示名**（竖线左侧），不保留规范名。

## 清理脚本

```python
# wiki/scripts/butler/clean_annotations.py
import re, sys

def clean(text):
    # 〖◆显示|规范〗 → 显示名
    text = re.sub(r'〖[◆%@#]\s*([^|〗]+)\|[^〗]+〗', r'\1', text)
    # 〖◆实体〗 → [[实体]]
    text = re.sub(r'〖◆\s*([^〗]+)〗', r'[[\1]]', text)
    # 〖;职位〗 → 职位
    text = re.sub(r'〖[;]\s*([^〗]+)〗', r'\1', text)
    # ⟦动词⟧ → 动词
    text = re.sub(r'⟦[^⟧]*?([^○◈⟧]+)⟧', r'\1', text)
    # 〘※成语〙 → 成语
    text = re.sub(r'〘[※]?\s*([^〙]+)〙', r'\1', text)
    # 〖~X〗 → X
    text = re.sub(r'〖[~]\s*([^〗]+)〗', r'\1', text)
    return text

if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8') as f:
        content = f.read()
    print(clean(content))
```

## 执行步骤

1. 扫描发现含标注符号的页面
2. 运行清理脚本生成清理后内容：
   ```bash
   python3 wiki/scripts/butler/clean_annotations.py $(find docs/wiki/pages -name "问题页.md" | head -1) > /tmp/cleaned.md
   ```
3. **验证全角引号未被破坏**（关键！）：
   ```bash
   grep -n '"' /tmp/cleaned.md   # 检查是否有半角引号混入
   ```
4. 确认 diff 合理（只有标注符号被清理，文字内容不变）
5. 写入页面：
   ```bash
   python3 wiki/scripts/edit_page.py SLUG - --summary "lnt13: 清理残留标注符号" --author butler << /tmp/cleaned.md
   ```
6. 每轮只处理 1 个页面，diff ≤ 20 行

## 严禁操作

- ❌ 不得将全角引号 `""` 替换为半角引号 `""`
- ❌ `〖◆X|Y〗` 中不得保留规范名 Y（只保留显示名 X）
- ❌ 不得同时处理多页（每轮一页保证可逆）

## 后置检查

- 页面中无 `〖`、`⟦`、`〘` 等标注符号
- 全角引号 `""` 未变为半角 `""`
- 原文字符（去除标注符号后）未被修改
- diff ≤ 20 行
