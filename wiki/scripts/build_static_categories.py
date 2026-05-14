#!/usr/bin/env python3
"""为每种页面类型生成静态分类索引页。

输出: wiki/public/pages/分类·<slug>.md

用法：
  python3 build_static_categories.py
  python3 build_static_categories.py --pages-dir wiki/public/pages --registry wiki/public/pages.json
  python3 build_static_categories.py --type-meta type_config.json
  python3 build_static_categories.py --dry-run
"""
import json
import os
import re
import argparse
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = SCRIPT_DIR.parent
DEFAULT_PAGES_DIR = PROJECT_DIR / 'public' / 'pages'
DEFAULT_REGISTRY = PROJECT_DIR / 'public' / 'pages.json'

# 默认类型元数据（可被 --type-meta JSON 覆盖）
DEFAULT_TYPE_META = {
    "person": {
        "label": "人物",
        "slug": "人物",
        "description": "所有人物角色",
        "tags": ["分类", "人物"],
    },
    "concept": {
        "label": "概念",
        "slug": "概念",
        "description": "核心概念、理论与思想",
        "tags": ["分类", "概念"],
    },
    "event": {
        "label": "事件",
        "slug": "事件",
        "description": "重大历史事件",
        "tags": ["分类", "事件"],
    },
    "place": {
        "label": "地点",
        "slug": "地点",
        "description": "重要地点与空间",
        "tags": ["分类", "地点"],
    },
    "organization": {
        "label": "组织",
        "slug": "组织",
        "description": "组织、机构与团体",
        "tags": ["分类", "组织"],
    },
    "technology": {
        "label": "科技",
        "slug": "科技",
        "description": "科技设备、工程与技术手段",
        "tags": ["分类", "科技"],
    },
    "theory": {
        "label": "理论",
        "slug": "理论",
        "description": "科学理论与规则",
        "tags": ["分类", "理论"],
    },
    "era": {
        "label": "纪元",
        "slug": "纪元",
        "description": "历史纪元与时代划分",
        "tags": ["分类", "纪元"],
    },
    "civilization": {
        "label": "文明",
        "slug": "文明",
        "description": "各类文明",
        "tags": ["分类", "文明"],
    },
    "weapon": {
        "label": "武器",
        "slug": "武器",
        "description": "武器与打击手段",
        "tags": ["分类", "武器"],
    },
}


def load_type_meta(path=None):
    """加载类型元数据，未指定则使用默认值。"""
    if path and os.path.exists(path):
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return DEFAULT_TYPE_META


def load_books_from_md(slug, pages_dir):
    """从页面文件的 books frontmatter 字段读取。"""
    md_path = pages_dir / f"{slug}.md"
    if not md_path.exists():
        return []
    text = md_path.read_text(encoding="utf-8")
    m = re.match(r"\A---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not m:
        return []
    try:
        # Minimal YAML key-value parser (no dependency on PyYAML)
        fm_lines = m.group(1).split('\n')
        for line in fm_lines:
            kv = re.match(r'^books:\s*\[(.*)\]', line)
            if kv:
                return [b.strip().strip('"\'') for b in kv.group(1).split(',') if b.strip()]
    except Exception:
        return []
    return []


def build_page_for_type(type_key, meta, pages, pages_dir):
    """为单个类型生成分类索引页内容。"""
    items = [(k, v) for k, v in pages.items() if v.get("type") == type_key]
    items.sort(key=lambda x: x[0])  # 按 page_id 排序

    label = meta["label"]
    slug = meta["slug"]
    desc = meta["description"]
    tags = meta["tags"]

    lines = [
        "---",
        f"id: 分类·{slug}",
        "type: list",
        f"label: {label}",
        f"aliases: [{label}, 分类·{slug}]",
        f"tags: {json.dumps(tags, ensure_ascii=False)}",
        f"description: {desc}",
        "quality: standard",
        "---",
        f"# {label}",
        "",
        f"{desc}。共 **{len(items)}** 个词条。",
        "",
    ]

    for k, v in items:
        entry_label = v.get("label", k)
        entry_desc = v.get("description", "")
        quality = v.get("quality", "")
        quality_mark = " ★" if quality in ("premium", "featured") else ""
        if entry_desc:
            lines.append(f"- [[{k}|{entry_label}]]{quality_mark} — {entry_desc}")
        else:
            lines.append(f"- [[{k}|{entry_label}]]{quality_mark}")
    lines.append("")

    # 相关词条节：链接到其他分类页
    lines.append("## 相关词条")
    lines.append("")
    type_meta = load_type_meta()  # Use default meta for cross-refs
    for other_key, other_meta in type_meta.items():
        if other_key != type_key:
            lines.append(f"- [[分类·{other_meta['slug']}]]")
    lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description='静态分类索引页生成')
    parser.add_argument('--pages-dir', type=Path, default=DEFAULT_PAGES_DIR)
    parser.add_argument('--registry', type=Path, default=DEFAULT_REGISTRY)
    parser.add_argument('--type-meta', default=None, help='类型元数据 JSON 文件路径')
    parser.add_argument('--dry-run', action='store_true', help='预览模式（不写入文件）')
    args = parser.parse_args()

    pages_dir = args.pages_dir
    registry_path = args.registry
    type_meta = load_type_meta(args.type_meta)

    data = json.loads(registry_path.read_text(encoding="utf-8"))
    pages = data["pages"]

    created = []
    for type_key, meta in type_meta.items():
        content = build_page_for_type(type_key, meta, pages, pages_dir)
        slug = meta["slug"]
        out_path = pages_dir / f"分类·{slug}.md"
        if args.dry_run:
            print(f"[DRY-RUN] 将写入 {out_path.name}")
            print(f"  内容预览 ({len(content)} chars)")
        else:
            out_path.write_text(content, encoding="utf-8")
        count = len([k for k, v in pages.items() if v.get("type") == type_key])
        print(f"  {out_path.name} ({count} entries)")
        created.append(str(out_path))

    if args.dry_run:
        print(f"\n[DRY-RUN] 将生成 {len(created)} 个分类页（未实际写入）")
    else:
        print(f"\n已生成 {len(created)} 个分类页。")
    return created


if __name__ == "__main__":
    main()
