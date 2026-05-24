---
id: QUO21-pn-sentence-alignment-check
group: QUO
wu: 30
diff_limit: 每轮修复 ≤5 处，diff ≤20行
sources: [shiji-kb]
scope: classical-chinese
applicable: true
priority: H-P2（每20轮）
tags: [detect, fix, pn, citation, hallucination, edit]
born: 2026-05-18
---

# QUO21 pn-sentence-alignment-check — PN块句子对齐检测

**定义**：检测 wiki 页面中 PN 引注编号正确（该 PN 块确实含目标实体），但摘录的是 PN 块**第一句**而非含实体名的那句这一系统性错误，并修正为正确的句子。

与 QUO6（验证 PN 号是否存在）的区别：QUO21 验证同一 PN 块内"选对了正确的句子"——PN 号本身是对的，错误在于只取了块内第一句而没有找到含实体的那句。

## 典型误判模式

```
PN 043-47 对应原文块：
[47] 二年，败齐于灵丘。筑刚平以侵卫。…取我刚平。

错误引文（取第一句）：二年，败齐于灵丘。
正确引文（含实体"刚平"）：筑刚平以侵卫。/取我刚平。
```

## 前置条件

- `data/pn-source.json` 已构建（PRE20 输出）
- 页面含 `（NNN-NN）` 格式行内 PN 引注

## 批量检测

```python
# wiki/scripts/butler/check_pn_sentence_alignment.py
import re, json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from page_utils import get_wiki_root, get_pages, get_data_dir

WIKI_ROOT = get_wiki_root()
PAGES_DIR = get_pages(WIKI_ROOT)

# 加载 pn-source.json（权威 PN 文本索引）
pn_source: dict[str, str] = json.loads(
    (get_data_dir(WIKI_ROOT) / 'pn-source.json').read_text(encoding='utf-8')
)

def get_pn_block(chapter_num: str, pn_num: str) -> str:
    """从 pn-source.json 取指定 PN 的段落文本。"""
    key = f'{int(chapter_num):03d}-{int(pn_num):03d}'
    return pn_source.get(key, '')

for f in sorted(PAGES_DIR.glob('*.md')):
    content = f.read_text(encoding='utf-8')
    slug = f.stem
    for line in content.splitlines():
        m = re.search(r'\*\*出自.*?（(\d+)-(\d+)[^)]*）：\*\*\s*(.*)', line)
        if m and slug not in m.group(3):
            block = get_pn_block(m.group(1), m.group(2))
            if slug in block:
                for sent in re.split(r'[。！？]', block):
                    if slug in sent:
                        print(f'{slug}\t{m.group(1)}-{m.group(2)}\t正确句：{sent.strip()[:80]}')
                        break
```

## 执行步骤

1. 运行检测脚本，获得"slug / PN / 正确句"列表
2. 对每条结果，打开对应页面，定位当前错误引文
3. 将摘录句替换为含实体名的正确句（保留 PN 编号不变）
4. 用 `edit_page.py` 写入，diff ≤ 3行/处

## 修复规则

- PN 块内如有多句含目标实体，取**前2句**
- 只替换引文内容，不修改 PN 号和格式
- 修复后该行仍保持 `**出自…（NNN-NN）：** 正确引文` 格式

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


## 后置检查

- 修复页面中 slug 出现在引文句内
- PN 号未改变
- diff ≤ 20 行/轮