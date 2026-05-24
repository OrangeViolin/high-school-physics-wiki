---
id: FIX14-bibtex-wikilink-repair
group: FIX
wu: 10
diff_limit: 每轮全库扫描一次
sources: [shiji-kb]
scope: academic-text
applicable: true
origin: ai-history wiki 修复22个reference页面BibTeX代码块内部被错误注入的[[wikilink]]标记（自动链接化工具未跳过代码块）；lint_partial_wikilinks.py；2026-05 实践
tags: [fix, wikilink, citation, edit]
born: 2026-05-12
---

# FIX14 bibtex-wikilink-repair — BibTeX 块内 Wikilink 污染修复

**定义**：扫描全库 `type=reference` 页面的 ` ```bibtex ` 代码块内部，检测被自动链接化工具错误注入的 `[[wikilink]]` 标记，批量清除（保留显示文本）。

## 问题来源

BLK3/BLK4（自动链接化工具）在处理时未正确跳过代码块，将代码块内的作者姓名片段误链：

```bibtex
# 错误状态（wikilink 污染代码块）
@misc{attention,
  author={Vas[[瓦尼|wani]], Ash[[ish]] and others},
  ...
}

# 正确状态（纯文本代码块）
@misc{attention,
  author={Vaswani, Ashish and others},
  ...
}
```

## 检测与修复脚本

```python
import re, pathlib
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'wiki/scripts'))
from page_utils import strip_wikilinks

# 匹配 ```bibtex 代码块内容
BIBTEX_BLOCK = re.compile(r'```bibtex\n(.*?)\n```', re.DOTALL)

def strip_wikilinks_from_bibtex(bibtex_content: str) -> tuple[str, int]:
    """从 BibTeX 内容中删除 wikilink，保留显示文本。
    bibtex_content 是已从代码块中提取的纯文本，直接调用 strip_wikilinks。
    """
    cleaned = strip_wikilinks(bibtex_content, prefer="surface")
    count = bibtex_content.count('[[') - cleaned.count('[[')
    return cleaned, count

def fix_bibtex_blocks(content: str) -> tuple[str, int]:
    """修复页面内容中所有 BibTeX 块的 wikilink 污染"""
    total_count = 0
    
    def fix_block(m):
        nonlocal total_count
        block_content = m.group(1)
        fixed_content, count = strip_wikilinks_from_bibtex(block_content)
        total_count += count
        return f'```bibtex\n{fixed_content}\n```'
    
    fixed_content = BIBTEX_BLOCK.sub(fix_block, content)
    return fixed_content, total_count

def scan_and_fix_all(pages_dir: str, pages_json: dict, dry_run: bool = True) -> dict:
    report = {'checked': 0, 'fixed_files': 0, 'total_fixes': 0}
    
    for slug, info in pages_json.items():
        if info.get('type') != 'reference':
            continue
        
        content_path = pathlib.Path(f'{pages_dir}/{slug}.md')
        if not content_path.exists():
            continue
        
        content = content_path.read_text()
        if '```bibtex' not in content:
            continue
        
        report['checked'] += 1
        fixed, count = fix_bibtex_blocks(content)
        
        if count > 0:
            report['fixed_files'] += 1
            report['total_fixes'] += count
            if not dry_run:
                save_via_edit_page(slug, fixed)
    
    return report
```

## 防复发机制

修复后，同步更新 `bulk_wikilink.py` 和 `BLK4-semantic-wikilink-pass`，在代码块内添加保护：

```python
# 在 wikify 工具中添加代码块跳过逻辑
def is_inside_code_block(text: str, pos: int) -> bool:
    """检测 pos 位置是否在代码块内"""
    code_blocks = [(m.start(), m.end()) for m in re.finditer(r'```.*?```', text, re.DOTALL)]
    return any(start < pos < end for start, end in code_blocks)
```

## WU 说明

10 WU（全库扫描 3 WU + 代码块内 wikilink 识别 3 WU + 批量修复 4 WU）。已整合到 `lint_partial_wikilinks.py` 和 `build_registry.py` 的预检步骤。
