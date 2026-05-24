---
id: LNK17-inline-disambig-note
group: LNK
wu: 20
diff_limit: 每轮≤30处注入
sources: [shiji-kb]
scope: general
applicable: true
origin: tongjian wiki 为同名历史人物添加行内消歧注"（按：通鉴另有...，非同一人。）"；解决同名异人在词条正文中造成的读者困惑；2026-05 实践
tags: []
born: 2026-05-12---

# LNK17 inline-disambig-note — 行内消歧注注入

**定义**：在词条正文中首次出现同名但不同人的 wikilink 旁，注入行内消歧注 `（按：通鉴另有…，非同一人。）`，帮助读者区分同名历史人物，无需跳转到消歧义页。

## 与 NEW19 的区别

| | NEW19 homonym-disambig | LNK17 inline-disambig-note |
|--|----------------------|---------------------------|
| 操作层 | 建立消歧义页 / 重命名词条 | 在已有词条正文注入行内说明 |
| 触发条件 | 同名词条冲突时的结构处理 | 正文中引用到同名异人时的阅读辅助 |
| 作用范围 | 全局（词条命名层） | 局部（单页正文层） |

## 行内注格式

```markdown
# 正确格式
[[李晟]]（按：通鉴另有德宗朝[[李晟]]，非同一人。）

# 简化格式（同朝代不同时期）
[[李晟]]（按：另有中唐武将李晟，字良器，非同一人。）

# 含PN的格式（有精确来源时）
[[李晟]]（按：通鉴另有同名将领，见（192-003），非同一人。）
```

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


## 检测触发条件

```python
import re

def find_inline_disambig_needs(content: str, slug: str, pages_json: dict) -> list:
    """
    检测正文中需要注入行内消歧注的位置
    返回 [(wikilink_text, suggested_note, position), ...]
    """
    # 找出正文中所有 wikilink
    WIKILINK = re.compile(r'\[\[([^\]|]+)(?:\|[^\]]*)?\]\]')
    
    needs = []
    seen = set()
    
    for m in WIKILINK.finditer(content):
        target = m.group(1)
        
        if target in seen or target == slug:
            continue
        seen.add(target)
        
        # 检查是否有同名但不同ID的词条
        homonyms = find_homonyms(target, pages_json)
        if len(homonyms) > 1:
            # 检查是否已有消歧注
            after_link = content[m.end():m.end()+30]
            if '（按：' not in after_link:
                needs.append({
                    'target': target,
                    'pos': m.end(),
                    'homonyms': homonyms,
                    'suggested_note': generate_disambig_note(target, homonyms, pages_json),
                })
    
    return needs

def find_homonyms(name: str, pages_json: dict) -> list:
    """找出所有同名词条（label 或 aliases 包含此名）"""
    homonyms = []
    for slug, info in pages_json.items():
        if info.get('label') == name or name in info.get('aliases', []):
            homonyms.append(slug)
    return homonyms

def generate_disambig_note(name: str, homonym_slugs: list, pages_json: dict) -> str:
    """生成消歧注文本"""
    descriptions = []
    for slug in homonym_slugs[:2]:  # 最多引用2个
        info = pages_json.get(slug, {})
        desc = info.get('description', slug)[:20]
        descriptions.append(desc)
    
    if len(descriptions) == 1:
        return f'（按：通鉴另有{descriptions[0]}，非同一人。）'
    else:
        return f'（按：通鉴另有同名人物，请注意区分。）'
```

## 注入规则

```
1. 只在正文首次出现该 wikilink 时注入（避免重复）
2. 注入位置：紧跟在 [[target]] 之后
3. 如果目标页已有 `disambiguation: true` 标记，则注入更详细的说明
4. 已有消歧注的位置不重复注入
5. 词条简介（description 字段）不注入（保持简洁）
```

## 消歧注适用场景

此模式在多项目共存的 wiki 中同样适用，例如：
- 多个同名人物（人名冲突）
- 同一名称既指人物又指奖项/概念的消歧
- 不同领域同名概念的区分

## WU 说明

20 WU（同名检测 5 WU + 位置定位 5 WU + 注入执行 5 WU + 验证 5 WU）。