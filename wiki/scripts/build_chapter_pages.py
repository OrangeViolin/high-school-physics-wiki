#!/usr/bin/env python3
"""
Build chapter overview pages from corpus.
Adapt this script for your project's chapter structure.

Original: ai-history / build_chapter_pages.py
"""
# TODO: adapt for your project
# - Define CHAPTERS mapping (chapter number → title)
# - Set PAGES_DIR to your wiki/public/pages/ path
# - Customize frontmatter fields for your entity types
#
# ⚠️ chapter_map.json 生成规则（RFC-investor-0016）：
#   chapter_map 的键必须使用各页面 frontmatter 中的 pn_prefix 字段值，
#   绝不使用 enumerate 产生的顺序编号作键（顺序与 PN 前缀不一致会导致跳转错误）。
#
#   正确模式：
#     chapter_map = {}
#     for sid, _ in sections:
#         page_file = PAGES_DIR / f'{sid}.md'
#         if page_file.exists():
#             text = page_file.read_text(encoding='utf-8')
#             m = re.search(r'^pn_prefix:\s*"([^"]+)"', text, re.MULTILINE)
#             if m:
#                 chapter_map[m.group(1)] = sid
#
#   错误模式（禁止）：
#     chapter_map = {f'{i+1:03d}': sid for i, (sid, _) in enumerate(sections)}
#
# ⚠️ 所有书籍原文切分页（含前言、序言、目录、附录等）均应使用 type: chapter，
#   type: overview 仅用于 wiki 编辑者手工创建的综述页（RFC-investor-0015）。
raise NotImplementedError("Adapt this script for your project before use")
