#!/usr/bin/env python3
"""
batch_fix_meta.py — 批量填充 Wiki 页面缺失的 frontmatter 字段

当前支持：
- era:   通过 tags → era 映射推断年代（1950s / 1960s / … / 2020s）
- field: 通过 tags → field 映射推断研究领域

用法：
    python3 wiki/scripts/batch_fix_meta.py                     # 全量处理
    python3 wiki/scripts/batch_fix_meta.py --dry-run           # 预览，不写入
    python3 wiki/scripts/batch_fix_meta.py --limit 50          # 限前 50 页
    python3 wiki/scripts/batch_fix_meta.py --slug 图灵          # 只处理指定页
    python3 wiki/scripts/batch_fix_meta.py --field era         # 只填充 era 字段
    python3 wiki/scripts/batch_fix_meta.py --field field       # 只填充 field 字段
"""
import os, re, sys, argparse

# ── tag → era 映射 ──────────────────────────────────────────
TAG_ERA = {
    # 直接年代标签
    "1940s": "1940s", "1950s": "1950s", "1960s": "1960s",
    "1970s": "1970s", "1980s": "1980s", "1990s": "1990s",
    "2000s": "2000s", "2010s": "2010s", "2020s": "2020s",
    # 历史分期
    "AI诞生期": "1950s", "达特茅斯会议": "1950s",
    "第一次AI寒冬": "1970s", "第一次AI冬天": "1970s",
    "专家系统时代": "1980s", "第二次AI寒冬": "1990s",
    "深度学习革命": "2010s", "大模型时代": "2020s",
    "生成式AI": "2020s", "ChatGPT": "2020s",
    # 代表性事件所在年代
    "感知机": "1960s", "Perceptron": "1960s",
    "反向传播": "1980s", "BP算法": "1980s",
    "支持向量机": "1990s", "SVM": "1990s",
    "AlexNet": "2010s", "ImageNet": "2010s",
    "Transformer": "2010s", "BERT": "2010s",
    "GPT": "2020s", "GPT-3": "2020s", "GPT-4": "2020s",
}

# ── tag → field 映射 ────────────────────────────────────────
TAG_FIELD = {
    # 主要领域
    "机器学习": "机器学习", "深度学习": "深度学习",
    "神经网络": "神经网络", "强化学习": "强化学习",
    "自然语言处理": "自然语言处理", "NLP": "自然语言处理",
    "计算机视觉": "计算机视觉", "CV": "计算机视觉",
    "符号AI": "符号AI", "专家系统": "符号AI",
    "知识表示": "符号AI", "逻辑推理": "符号AI",
    "搜索算法": "搜索与规划", "规划": "搜索与规划",
    "机器人": "机器人", "自动驾驶": "机器人",
    "语音识别": "语音识别", "语音合成": "语音识别",
    "生成模型": "生成模型", "GAN": "生成模型",
    "大语言模型": "大语言模型", "LLM": "大语言模型",
    "注意力机制": "深度学习", "Transformer": "深度学习",
    "卷积神经网络": "深度学习", "CNN": "深度学习",
    "循环神经网络": "深度学习", "RNN": "深度学习",
    "图神经网络": "深度学习",
    # 交叉领域
    "AI安全": "AI安全", "对齐": "AI安全",
    "可解释AI": "可解释AI", "XAI": "可解释AI",
    "伦理": "AI伦理", "AI伦理": "AI伦理",
    # 基础理论
    "计算理论": "计算理论", "复杂度": "计算理论",
    "信息论": "信息论", "贝叶斯": "概率与统计",
    "概率论": "概率与统计", "统计学习": "概率与统计",
}

PAGES_DIR = os.path.normpath(
    os.path.join(os.path.dirname(__file__), "..", "public", "pages")
)

RE_FRONTMATTER = re.compile(r"\A(---\s*\n)(.*?)(\n---)", re.DOTALL)
RE_TAGS_INLINE = re.compile(r"^tags:\s*\[(.*?)\]$", re.MULTILINE)
RE_TAGS_BLOCK  = re.compile(r"^tags:\s*\n((?:\s+-\s+.+\n?)+)", re.MULTILINE)
RE_ERA   = re.compile(r"^era:\s*(.+)$", re.MULTILINE)
RE_FIELD = re.compile(r"^field:\s*(.+)$", re.MULTILINE)
RE_TYPE  = re.compile(r"^type:\s*(.+)$", re.MULTILINE)


def parse_tags(content: str) -> list[str]:
    m = RE_TAGS_INLINE.search(content)
    if m:
        return [t.strip().strip("\"'") for t in m.group(1).split(",") if t.strip()]
    m = RE_TAGS_BLOCK.search(content)
    if m:
        return [t.strip().lstrip("- ") for t in m.group(1).splitlines() if t.strip()]
    return []


def infer_from_tags(tags: list[str], mapping: dict) -> str | None:
    for tag in tags:
        if tag in mapping:
            return mapping[tag]
    return None


def insert_after_field(front_block: str, target_field: str, new_line: str) -> str:
    """在 front_block 中 target_field 行之后插入 new_line，找不到则追加到末尾。"""
    lines = front_block.splitlines(keepends=True)
    for i, line in enumerate(lines):
        if line.startswith(f"{target_field}:"):
            lines.insert(i + 1, new_line + "\n")
            return "".join(lines)
    # fallback：追加
    return front_block.rstrip("\n") + "\n" + new_line + "\n"


def process_page(slug: str, dry_run: bool, fill_fields: list[str]) -> dict:
    path = os.path.join(PAGES_DIR, f"{slug}.md")
    if not os.path.exists(path):
        return {"slug": slug, "status": "not_found"}

    with open(path, encoding="utf-8") as f:
        content = f.read()

    m = RE_FRONTMATTER.match(content)
    if not m:
        return {"slug": slug, "status": "no_frontmatter"}

    front_block = m.group(2)
    tags = parse_tags(front_block)

    # 跳过章节页
    ptype = (RE_TYPE.search(front_block) or {}).group and (RE_TYPE.search(front_block)).group(1).strip() if RE_TYPE.search(front_block) else ""
    if slug.startswith("第") or ptype == "chapter":
        return {"slug": slug, "status": "skipped_chapter"}

    changes = {}

    if "era" in fill_fields and not RE_ERA.search(front_block):
        era = infer_from_tags(tags, TAG_ERA)
        if era:
            changes["era"] = era

    if "field" in fill_fields and not RE_FIELD.search(front_block):
        field = infer_from_tags(tags, TAG_FIELD)
        if field:
            changes["field"] = field

    if not changes:
        return {"slug": slug, "status": "no_match", "tags": tags}

    new_front = front_block
    for key, val in changes.items():
        new_front = insert_after_field(new_front, "type", f"{key}: {val}")

    new_content = m.group(1) + new_front + m.group(3) + content[m.end():]
    if new_content == content:
        return {"slug": slug, "status": "unchanged"}

    if not dry_run:
        with open(path, "w", encoding="utf-8") as f:
            f.write(new_content)

    return {"slug": slug, "status": "fixed", "changes": changes, "tags": tags}


def main():
    parser = argparse.ArgumentParser(description="批量填充缺失的 frontmatter 字段")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--slug", type=str, default=None)
    parser.add_argument("--field", choices=["era", "field", "both"], default="both",
                        help="指定填充哪个字段（默认两个都填）")
    args = parser.parse_args()

    fill_fields = ["era", "field"] if args.field == "both" else [args.field]

    if args.slug:
        slugs = [args.slug]
    else:
        slugs = [f[:-3] for f in sorted(os.listdir(PAGES_DIR)) if f.endswith(".md")]
        if args.limit > 0:
            slugs = slugs[:args.limit]

    counts = {"fixed": 0, "skipped_chapter": 0, "no_match": 0, "not_found": 0,
              "no_frontmatter": 0, "unchanged": 0}

    for slug in slugs:
        result = process_page(slug, args.dry_run, fill_fields)
        counts[result.get("status", "unknown")] = counts.get(result.get("status", "unknown"), 0) + 1
        if result["status"] == "fixed":
            tag_str = ",".join(result.get("tags", [])[:5])
            changes_str = ", ".join(f"{k}={v}" for k, v in result["changes"].items())
            print(f"  ✓ {slug:30s} → {changes_str}  tags=[{tag_str}]")

    print(f"\n{'='*60}")
    print(f"结果统计{'（预览模式）' if args.dry_run else ''}:")
    for k, v in counts.items():
        if v:
            print(f"  {k:20s}: {v}")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()
