---
name: IMG11-image-caption-qa
group: IMG
description: 对 wiki 页面的 ::: image 块执行六类检查：C1 冒号数（3 非 4）、C2 caption 存在性、C3 原书可查（可选/epub）、C4 图片文件存在、C5 孤立图检、C6 epub 覆盖缺口（可选）。只报告，不修改。
wu: 10
scope: all-wikis
applicable: true
sources: [wiki]
tags: [image, caption, qa]
born: 2026-05-24---

# IMG11: 插图 caption 完整性检查

**定义**：对 wiki 页面中的 `::: image` 块执行多维自动化检查，发现语法错误、缺失 caption、图片文件缺失、孤立图片等问题。**只报告，不修改。**

## 检查项

| 项 | 内容 | 范围 |
|----|------|------|
| C1 | `::: image` 块的冒号数必须为 3（非 4） | 单页面 |
| C2 | `::: image` 块内必须有非空 caption 文本 | 单页面 |
| C3 | 无 caption 的图：检查 epub 是否有 imagenote（可选） | 需要 epub |
| C4 | `::: image` 引用的图片文件必须实际存在 | 单页面 |
| C5 | `docs/wiki/images/` 中无页面引用的孤立图片 | 全 wiki |
| C6 | 对照 epub，检查各章节插图覆盖缺口（可选） | 需要 epub |

## C1 冒号数检查

```python
import re, sys

def check_c1(filepath):
    issues = []
    text = open(filepath).read()
    lines = text.splitlines()
    for i, line in enumerate(lines, 1):
        m = re.match(r'^(:{3,})\s+image\b', line)
        if m and len(m.group(1)) != 3:
            issues.append(f"  line {i}: {line.strip()[:50]!r} 为 {len(m.group(1))} 冒号，应为 3")
    return issues
```

## C2 caption 存在性检查

```python
def check_c2(filepath):
    issues = []
    text = open(filepath).read()
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r'^:::\s+image\s+fig=(\S+)', line)
        if m:
            fig_id = m.group(1)
            # 收集块内容直到 :::
            block_lines = []
            i += 1
            while i < len(lines) and not re.match(r'^:::\s*$', lines[i]):
                block_lines.append(lines[i])
                i += 1
            # caption = 块内非图片行的非空文本
            caption_text = '\n'.join(
                l for l in block_lines
                if l.strip() and not l.strip().startswith('![')
            ).strip()
            if not caption_text:
                issues.append(f"  fig={fig_id}: 无 caption 文本")
        i += 1
    return issues
```

## C3 原书可查（可选，需 epub 解压目录）

```bash
# EPUB_DIR = epub 解压目录（各 wiki 自行配置）
# IMAGE_FILE = 图片文件名（如 image00123.jpeg）
grep -r "$IMAGE_FILE" "$EPUB_DIR"/*.xhtml | grep -q 'imagenote' \
  && echo "  原书有 caption" || echo "  原书无独立 caption"
```

## C4 图片文件存在检查

```bash
python3 << 'PYEOF'
import re
from pathlib import Path

WIKI_ROOT = Path(".")
pages_dir = WIKI_ROOT / "docs/wiki/pages"
images_dir = WIKI_ROOT / "docs/wiki/images"

missing = []
for md in pages_dir.rglob("*.md"):
    text = md.read_text(encoding="utf-8")
    for m in re.finditer(r'!\[.*?\]\((\.\./images/[^\)]+)\)', text):
        img_rel = m.group(1).replace("../images/", "")
        img_path = images_dir / img_rel
        if not img_path.exists():
            missing.append(f"  {md.relative_to(WIKI_ROOT)}: 缺失 images/{img_rel}")
for item in missing:
    print(item)
if not missing:
    print("  OK")
PYEOF
```

## C5 孤立图片检查

```bash
python3 << 'PYEOF'
import re
from pathlib import Path

WIKI_ROOT = Path(".")
pages_dir = WIKI_ROOT / "docs/wiki/pages"
images_dir = WIKI_ROOT / "docs/wiki/images"

# 已知例外（封面、扉页等）
EXCEPTIONS = {"cover.jpg", "cover.jpeg", "frontispiece.jpg"}

referenced = set()
for md in pages_dir.rglob("*.md"):
    text = md.read_text(encoding="utf-8")
    for m in re.finditer(r'!\[.*?\]\(\.\./(images/[^\)]+)\)', text):
        referenced.add(m.group(1))

orphans = []
for img in images_dir.iterdir():
    if img.name in EXCEPTIONS:
        continue
    rel = f"images/{img.name}"
    if rel not in referenced:
        orphans.append(f"  孤立: {rel}")
for item in orphans:
    print(item)
if not orphans:
    print("  OK（无孤立图片）")
PYEOF
```

## C6 epub 覆盖缺口（可选，需 epub 解压目录）

从 epub 各章 xhtml 提取 `<img>` 标签，与对应 wiki 章节页的 `::: image` 引用比对，报告缺口。实现依赖各 wiki 的 epub 目录结构，由执行者参照 ggs 实践自行适配。

## 汇总输出格式

```
IMG11: <文件路径>

C1 冒号数:    ✅ OK / ⚠️ line N: ...
C2 caption:   ✅ OK / ⚠️ fig=XXX: 无 caption 文本
C4 文件存在:  ✅ OK / ⚠️ 缺失 images/...
```

全 wiki 检查（C5/C6）单独运行，不集成入单文件 comply。

## WU 说明

10 WU = 扫描一个 wiki 全部章节页（含 C1–C5）。C6 另计。
