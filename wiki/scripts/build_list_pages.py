#!/usr/bin/env python3
"""
Generate thematic list pages using ::: query blocks.
Output: wiki/public/pages/列表·<name>.md

::: query fence syntax:
  ::: query
  <yaml params>
  :::
"""
from pathlib import Path
from page_utils import get_wiki_root, get_pages

WIKI_ROOT = get_wiki_root()
PAGES_DIR = get_pages(WIKI_ROOT)


def qblock(params: str) -> str:
    return "::: query\n" + params.strip() + "\n:::"


LIST_PAGES = [

    # ── 按时代 ──────────────────────────────────────────────────────────────
    {
        "slug": "列表·1950年代词条",
        "label": "1950年代词条",
        "description": "人工智能诞生期（1950s）的人物、系统与事件",
        "tags": ["分类", "1950s", "列表"],
        "intro": "1950年代是人工智能的诞生期，图灵提出可计算性理论，1956年达特茅斯会议正式确立「人工智能」这一名称。",
        "sections": [
            ("人物", """title: 人物
type_any: [person]
era: 1950s
sort: label
display: list
limit: 200"""),
            ("系统与程序", """title: 系统与程序
type_any: [system]
era: 1950s
sort: label
display: list
limit: 200"""),
            ("事件与概念", """title: 事件与概念
type_any: [event, concept, theory]
era: 1950s
sort: label
display: list
limit: 200"""),
        ],
        "seealso": ["列表·1960年代词条", "达特茅斯会议"],
    },
    {
        "slug": "列表·1960年代词条",
        "label": "1960年代词条",
        "description": "人工智能早期探索期（1960s）的人物、系统与事件",
        "tags": ["分类", "1960s", "列表"],
        "intro": "1960年代AI研究者充满乐观，感知机、LISP语言与早期自然语言处理程序相继出现。",
        "sections": [
            ("人物", """title: 人物
type_any: [person]
era: 1960s
sort: label
display: list
limit: 200"""),
            ("系统与程序", """title: 系统与程序
type_any: [system]
era: 1960s
sort: label
display: list
limit: 200"""),
            ("事件与概念", """title: 事件与概念
type_any: [event, concept, theory]
era: 1960s
sort: label
display: list
limit: 200"""),
        ],
        "seealso": ["列表·1950年代词条", "列表·1970年代词条"],
    },
    {
        "slug": "列表·1970年代词条",
        "label": "1970年代词条",
        "description": "第一次AI寒冬（1970s）的人物、系统与事件",
        "tags": ["分类", "1970s", "列表"],
        "intro": "1970年代遭遇第一次AI寒冬，Lighthill报告使英国政府削减资助，但专家系统开始崛起。",
        "sections": [
            ("人物", """title: 人物
type_any: [person]
era: 1970s
sort: label
display: list
limit: 200"""),
            ("系统与程序", """title: 系统与程序
type_any: [system]
era: 1970s
sort: label
display: list
limit: 200"""),
            ("事件与概念", """title: 事件与概念
type_any: [event, concept, theory]
era: 1970s
sort: label
display: list
limit: 200"""),
        ],
        "seealso": ["列表·1960年代词条", "列表·1980年代词条"],
    },
    {
        "slug": "列表·1980年代词条",
        "label": "1980年代词条",
        "description": "专家系统繁荣与第二次AI寒冬（1980s）",
        "tags": ["分类", "1980s", "列表"],
        "intro": "1980年代专家系统风靡一时，日本第五代计算机计划启动，但随后爆发第二次AI寒冬。反向传播算法也在这一时期重新被发现。",
        "sections": [
            ("人物", """title: 人物
type_any: [person]
era: 1980s
sort: label
display: list
limit: 200"""),
            ("系统与程序", """title: 系统与程序
type_any: [system]
era: 1980s
sort: label
display: list
limit: 200"""),
            ("事件与概念", """title: 事件与概念
type_any: [event, concept, theory]
era: 1980s
sort: label
display: list
limit: 200"""),
        ],
        "seealso": ["列表·1990年代词条"],
    },
    {
        "slug": "列表·1990年代词条",
        "label": "1990年代词条",
        "description": "机器学习崛起与统计方法主导期（1990s）",
        "tags": ["分类", "1990s", "列表"],
        "intro": "1990年代统计方法和机器学习逐渐取代符号AI，支持向量机、贝叶斯方法兴起，深蓝击败国际象棋世界冠军。",
        "sections": [
            ("人物", """title: 人物
type_any: [person]
era: 1990s
sort: label
display: list
limit: 200"""),
            ("系统与程序", """title: 系统与程序
type_any: [system]
era: 1990s
sort: label
display: list
limit: 200"""),
            ("事件与概念", """title: 事件与概念
type_any: [event, concept, theory]
era: 1990s
sort: label
display: list
limit: 200"""),
        ],
        "seealso": ["列表·2000年代词条"],
    },
    {
        "slug": "列表·2000年代词条",
        "label": "2000年代词条",
        "description": "深度学习前夜（2000s）",
        "tags": ["分类", "2000s", "列表"],
        "intro": "2000年代互联网带来大数据，GPU计算兴起，深度置信网络预训练方法使神经网络复兴成为可能。",
        "sections": [
            ("人物", """title: 人物
type_any: [person]
era: 2000s
sort: label
display: list
limit: 200"""),
            ("系统与程序", """title: 系统与程序
type_any: [system]
era: 2000s
sort: label
display: list
limit: 200"""),
            ("事件与概念", """title: 事件与概念
type_any: [event, concept, theory]
era: 2000s
sort: label
display: list
limit: 200"""),
        ],
        "seealso": ["列表·2010年代词条"],
    },
    {
        "slug": "列表·2010年代词条",
        "label": "2010年代词条",
        "description": "深度学习革命（2010s）",
        "tags": ["分类", "2010s", "列表"],
        "intro": "2010年代深度学习革命重塑AI格局：AlexNet（2012）、AlphaGo（2016）、Transformer（2017）相继问世，AI进入主流视野。",
        "sections": [
            ("人物", """title: 人物
type_any: [person]
era: 2010s
sort: label
display: list
limit: 200"""),
            ("系统与程序", """title: 系统与程序
type_any: [system]
era: 2010s
sort: label
display: list
limit: 200"""),
            ("事件与概念", """title: 事件与概念
type_any: [event, concept, theory]
era: 2010s
sort: label
display: list
limit: 200"""),
        ],
        "seealso": ["列表·2020年代词条"],
    },
    {
        "slug": "列表·2020年代词条",
        "label": "2020年代词条",
        "description": "大语言模型与生成式AI时代（2020s）",
        "tags": ["分类", "2020s", "列表"],
        "intro": "2020年代GPT-3、ChatGPT、Stable Diffusion等大型模型引发生成式AI热潮，AI能力边界快速扩展。",
        "sections": [
            ("人物", """title: 人物
type_any: [person]
era: 2020s
sort: label
display: list
limit: 200"""),
            ("系统与程序", """title: 系统与程序
type_any: [system]
era: 2020s
sort: label
display: list
limit: 200"""),
            ("事件与概念", """title: 事件与概念
type_any: [event, concept, theory]
era: 2020s
sort: label
display: list
limit: 200"""),
        ],
        "seealso": ["列表·2010年代词条"],
    },

    # ── 按类型 ──────────────────────────────────────────────────────────────
    {
        "slug": "列表·人物",
        "label": "人物",
        "description": "人工智能简史中的所有人物词条",
        "tags": ["分类", "人物", "列表"],
        "intro": "以下为本 Wiki 收录的所有人物词条，涵盖研究者、工程师、哲学家与企业家。",
        "sections": [
            ("全部人物", """title: 全部人物
type_any: [person]
sort: label
display: table
fields: [label, era, affiliation, description]
field_labels:
  era: 年代
  affiliation: 机构
limit: 500"""),
        ],
        "seealso": ["列表·机构", "列表·系统与程序"],
    },
    {
        "slug": "列表·系统与程序",
        "label": "系统与程序",
        "description": "人工智能简史中的所有AI系统、程序与模型词条",
        "tags": ["分类", "系统", "列表"],
        "intro": "以下为本 Wiki 收录的所有系统/程序词条，从早期的逻辑理论家到当代大语言模型。",
        "sections": [
            ("全部系统", """title: 全部系统
type_any: [system]
sort: label
display: table
fields: [label, era, description]
field_labels:
  era: 年代
limit: 500"""),
        ],
        "seealso": ["列表·人物", "列表·概念与理论"],
    },
    {
        "slug": "列表·概念与理论",
        "label": "概念与理论",
        "description": "人工智能简史中的核心概念、理论与方法",
        "tags": ["分类", "概念", "列表"],
        "intro": "以下为本 Wiki 收录的概念、理论与方法词条，涵盖符号主义、连接主义、强化学习等各大范式。",
        "sections": [
            ("全部概念与理论", """title: 全部概念与理论
type_any: [concept, theory]
sort: label
display: list
limit: 500"""),
        ],
        "seealso": ["列表·人物", "列表·系统与程序"],
    },
    {
        "slug": "列表·机构",
        "label": "机构与实验室",
        "description": "人工智能简史中的研究机构、实验室与企业",
        "tags": ["分类", "机构", "列表"],
        "intro": "以下为本 Wiki 收录的研究机构与组织词条，包括大学实验室、企业研究院与非营利组织。",
        "sections": [
            ("全部机构", """title: 全部机构
type_any: [organization]
sort: label
display: list
limit: 300"""),
        ],
        "seealso": ["列表·人物"],
    },

    # ── 按质量 ──────────────────────────────────────────────────────────────
    {
        "slug": "列表·精选词条",
        "label": "精选词条",
        "description": "质量达到 featured/premium 级别的词条，按质量分从高到低排列",
        "tags": ["分类", "精选", "列表"],
        "intro": "以下词条质量评级为 **featured**（精品）或 **premium**（旗舰），内容充实、有引文支撑。",
        "sections": [
            ("精选人物", """title: 精选人物
type_any: [person]
quality: featured
sort: quality_score
order: desc
display: table
fields: [label, era, quality_score]
field_labels:
  quality_score: 质量分
limit: 200"""),
            ("精选概念与理论", """title: 精选概念与理论
type_any: [concept, theory]
quality: featured
sort: quality_score
order: desc
display: table
fields: [label, quality_score]
field_labels:
  quality_score: 质量分
limit: 200"""),
            ("精选系统", """title: 精选系统
type_any: [system]
quality: featured
sort: quality_score
order: desc
display: table
fields: [label, era, quality_score]
field_labels:
  quality_score: 质量分
limit: 200"""),
        ],
        "seealso": ["列表·待完善词条"],
    },
    {
        "slug": "列表·待完善词条",
        "label": "待完善词条",
        "description": "质量为 stub/basic 级别的词条，内容需要充实",
        "tags": ["分类", "待完善", "列表"],
        "intro": "以下词条内容尚不充实，有待进一步扩写和补充引文。",
        "sections": [
            ("基础级（basic）", """title: 基础级（basic）
quality: basic
tags_not: [章节]
sort: label
display: list
limit: 300"""),
            ("存根级（stub）", """title: 存根级（stub）
quality: stub
tags_not: [章节]
sort: label
display: list
limit: 300"""),
        ],
        "seealso": ["列表·精选词条"],
    },
]


def build_page(entry: dict) -> str:
    slug = entry["slug"]
    label = entry["label"]
    desc = entry["description"]
    tags = entry["tags"]
    intro = entry.get("intro", "")
    sections = entry.get("sections", [])
    seealso = entry.get("seealso", [])

    tags_yaml = "[" + ", ".join(tags) + "]"

    lines = [
        "---",
        f"id: {slug}",
        "type: list",
        f"label: {label}",
        f"aliases: [{label}]",
        f"tags: {tags_yaml}",
        f"description: {desc}",
        "quality: standard",
        "---",
        f"# {label}",
        "",
        intro,
        "",
    ]

    for item in sections:
        heading, query_yaml = item
        lines.append(f"## {heading}")
        lines.append("")
        lines.append(qblock(query_yaml))
        lines.append("")

    if seealso:
        lines.append("## 相关词条")
        lines.append("")
        for ref in seealso:
            lines.append(f"- [[{ref}]]")
        lines.append("")

    return "\n".join(lines)


def main():
    created = []
    for entry in LIST_PAGES:
        content = build_page(entry)
        slug = entry["slug"]
        out_path = PAGES_DIR / f"{slug}.md"
        out_path.write_text(content, encoding="utf-8")
        print(f"  {out_path.name}")
        created.append(str(out_path))

    print(f"\nGenerated {len(created)} list pages.")
    return created


if __name__ == "__main__":
    main()
