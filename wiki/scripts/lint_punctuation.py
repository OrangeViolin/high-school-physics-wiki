#!/usr/bin/env python3
"""
lint_punctuation.py — 标点格式质量检查

从 shiji-kb lint_halfwidth_punct.py/fix_halfwidth_quotes.py 中提炼的通用标点格式规则：

检查项：
  1. 半角标点（CJK 上下文中 ,.;:!? 应使用全角）
  2. 引号配对（左引号和右引号数量一致）
  3. 全角标点间距（全角标点前后不应有空格）

用法：
  python3 wiki/scripts/lint_punctuation.py                        # 全库扫描
  python3 wiki/scripts/lint_punctuation.py --pages 概念 人物     # 指定页面
  python3 wiki/scripts/lint_punctuation.py --rules halfwidth      # 仅运行半角规则
  python3 wiki/scripts/lint_punctuation.py --fix                  # 自动修复
  python3 wiki/scripts/lint_punctuation.py --format json          # JSON 输出
"""

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from datetime import date
from page_utils import get_wiki_root, get_pages

WIKI_ROOT = get_wiki_root()
PAGES_DIR = get_pages(WIKI_ROOT)

# 规则注册表
RULES_REGISTRY = {
    "halfwidth": "CJK 上下文中半角标点检测",
    "quotes":    "引号配对检测",
    "spacing":   "全角标点间距检测",
}

# CJK 字符范围
CJK_RE = re.compile(r"[一-鿿㐀-䶿　-〿＀-￯]")

# 半角 → 全角映射（用于修复）
HALF_TO_FULL = {
    ",": "，",
    ".": "。",
    ";": "；",
    ":": "：",
    "!": "！",
    "?": "？",
    "(": "（",
    ")": "）",
}

# 需要检测的半角标点
HALFWIDTH_PUNCT = set(HALF_TO_FULL.keys())

# 全角标点（用于间距检测）
FULLWIDTH_PUNCT = set("，。！？；：、）】」』】）")


def is_cjk(ch: str) -> str | None:
    """检查字符是否为 CJK 或全角标点"""
    return CJK_RE.match(ch) if ch else None


# ── 规则 1：CJK 上下文中半角标点 ──────────────────────

def detect_halfwidth_in_cjk(text: str, filename: str) -> list[dict]:
    """
    检测 CJK 字符上下文中的半角标点。
    规则：CJK 文本中 ,.;:!? 应使用全角。
    例外：数字相邻（1.0）、英文缩写内部、URL/代码。
    """
    issues = []
    for i, ch in enumerate(text):
        if ch not in HALFWIDTH_PUNCT:
            continue

        prev_ch = text[i - 1] if i > 0 else ""
        next_ch = text[i + 1] if i < len(text) - 1 else ""

        prev_is_cjk = bool(is_cjk(prev_ch))
        next_is_cjk = bool(is_cjk(next_ch))

        # 至少一边是 CJK 才触发
        if not (prev_is_cjk or next_is_cjk):
            continue

        # 数字上下文排除
        if prev_ch.isdigit() or next_ch.isdigit():
            continue

        line_no = text[:i].count("\n") + 1
        ctx = text[max(0, i - 15) : i + 15].replace("\n", " ")

        issues.append({
            "file": filename,
            "line": line_no,
            "position": i,
            "type": "halfwidth_punct",
            "char": ch,
            "suggestion": HALF_TO_FULL.get(ch, ch),
            "context": ctx.strip(),
        })

    return issues


# ── 修复：半角→全角标点 ───────────────────────────────

def fix_halfwidth_punct(text: str) -> tuple[str, int]:
    """
    修复 CJK 上下文中的半角标点。
    返回 (fixed_text, changes_count)。
    跳过数字上下文。
    """
    result = []
    changes = 0
    i = 0
    while i < len(text):
        ch = text[i]
        if ch in HALF_TO_FULL:
            prev_ch = text[i - 1] if i > 0 else ""
            next_ch = text[i + 1] if i < len(text) - 1 else ""

            # 仅当至少一边是 CJK 时才替换
            if (is_cjk(prev_ch) or is_cjk(next_ch)) and not (prev_ch.isdigit() or next_ch.isdigit()):
                result.append(HALF_TO_FULL[ch])
                changes += 1
            else:
                result.append(ch)
        else:
            result.append(ch)
        i += 1
    return "".join(result), changes


# ── 规则 2：引号配对 ───────────────────────────────────

def check_quote_pairing(text: str, filename: str) -> list[dict]:
    """检查各种引号是否成对出现"""
    PAIRS = {
        "“": "”",   # ""（全角双引号）
        "‘": "’",   # ''（全角单引号）
        "「": "」",   # 「」
        "『": "』",   # 『』
    }
    issues = []
    for left, right in PAIRS.items():
        left_count = text.count(left)
        right_count = text.count(right)
        if left_count != right_count:
            issues.append({
                "file": filename,
                "type": "unpaired_quotes",
                "pair": f"{left} / {right}",
                "left_count": left_count,
                "right_count": right_count,
                "suggestion": f"左右引号数量不一致（{left_count} vs {right_count}）",
            })
    return issues


# ── 规则 3：全角标点间距 ───────────────────────────────

def check_space_around_fullwidth_punct(text: str, filename: str) -> list[dict]:
    """检测全角标点前后的多余空格"""
    issues = []
    for i, ch in enumerate(text):
        if ch not in FULLWIDTH_PUNCT:
            continue
        if i > 0 and text[i - 1] == " ":
            line_no = text[:i].split("\n").count("")  # rough line number
            issues.append({
                "file": filename,
                "line": line_no,
                "type": "space_before_punct",
                "char": ch,
                "position": i - 1,
                "suggestion": "删除全角标点前的空格",
            })
        if i < len(text) - 1 and text[i + 1] == " ":
            line_no = text[:i].split("\n").count("")
            issues.append({
                "file": filename,
                "line": line_no,
                "type": "space_after_punct",
                "char": ch,
                "position": i + 1,
                "suggestion": "删除全角标点后的空格",
            })
    return issues


# ── 自动修复全角标点间距 ──────────────────────────────

def fix_space_around_punct(text: str) -> tuple[str, int]:
    """删除全角标点前后的空格"""
    # 删除全角标点前的空格
    text = re.sub(r" ([，。！？；：、）】」』】）])", r"\1", text)
    # 删除全角标点后的空格
    text = re.sub(r"([，。！？；：、（【「『【]) ", r"\1", text)
    # 统计改动次数
    changes_before = sum(1 for m in re.finditer(r" ([，。！？；：、）】」』】）])", text))
    changes_after = sum(1 for m in re.finditer(r"([，。！？；：、（【「『【]) ", text))
    return text, changes_before + changes_after


# ── 报告生成 ───────────────────────────────────────────

def generate_report(all_issues: list[dict], fix_stats: dict) -> str:
    """生成格式化的报告文本"""
    type_counts = Counter(i["type"] for i in all_issues)

    lines = []
    lines.append("LNT2 报告：标点格式质量")
    lines.append("━" * 40)
    lines.append(f"扫描日期: {date.today().isoformat()}")
    lines.append("")

    lines.append("违规统计:")
    lines.append(f"  半角标点在 CJK 上下文: {type_counts.get('halfwidth_punct', 0)} 处")
    lines.append(f"  引号配对异常: {type_counts.get('unpaired_quotes', 0)} 处")
    lines.append(f"  标点间距异常: {type_counts.get('space_before_punct', 0) + type_counts.get('space_after_punct', 0)} 处")
    lines.append("")

    if fix_stats["total"] > 0:
        lines.append("自动修复:")
        if fix_stats["halfwidth"] > 0:
            lines.append(f"  半角→全角标点: {fix_stats['halfwidth']} 处")
        if fix_stats["spacing"] > 0:
            lines.append(f"  全角标点间距: {fix_stats['spacing']} 处")
        lines.append("")

    # 显示前 20 条详情
    details = [i for i in all_issues if i["type"] in ("halfwidth_punct",)]
    if details:
        lines.append("半角标点详情（前 20 条）:")
        for d in details[:20]:
            ctx = d.get("context", "")
            lines.append(f"  [{d['file']}:{d['line']}] '{d['char']}' → '{d['suggestion']}'  ...{ctx}...")
        if len(details) > 20:
            lines.append(f"  ... 还有 {len(details) - 20} 处")

    lines.append("━" * 40)
    return "\n".join(lines)


# ── 主入口 ─────────────────────────────────────────────


def main():
    parser = argparse.ArgumentParser(description="标点格式质量检查")
    parser.add_argument("--pages", nargs="+", help="指定页面 slug 列表")
    parser.add_argument("--rules", help="运行指定规则，逗号分隔：" + ",".join(RULES_REGISTRY))
    parser.add_argument("--fix", action="store_true", help="自动修复")
    parser.add_argument("--format", choices=["text", "json"], default="text")
    parser.add_argument("--pages-dir", default=str(PAGES_DIR), help="页面目录路径")
    args = parser.parse_args()

    pages_dir = Path(args.pages_dir)
    if not pages_dir.exists():
        print(f"[ERROR] 页面目录不存在: {pages_dir}", file=sys.stderr)
        sys.exit(1)

    # 规则选择
    selected_rules = set()
    if args.rules:
        for r in args.rules.split(","):
            r = r.strip()
            if r in RULES_REGISTRY:
                selected_rules.add(r)
            else:
                print(f"[WARN] 未知规则: {r}")
    else:
        selected_rules = set(RULES_REGISTRY.keys())

    # 页面收集
    if args.pages:
        md_files = [pages_dir / f"{slug}.md" for slug in args.pages]
    else:
        md_files = sorted(pages_dir.rglob("*.md"))

    all_issues = []
    fix_stats = {"halfwidth": 0, "spacing": 0, "total": 0}

    for md_file in md_files:
        if not md_file.exists():
            print(f"[WARN] 文件不存在: {md_file}")
            continue
        text = md_file.read_text(encoding="utf-8")

        # 跳过 frontmatter（---...---）
        body = re.sub(r"^---.*?---\n*", "", text, flags=re.DOTALL)
        filename = md_file.name

        # 规则 1：半角标点
        if "halfwidth" in selected_rules:
            all_issues.extend(detect_halfwidth_in_cjk(body, filename))

            if args.fix:
                fixed, changed = fix_halfwidth_punct(body)
                if changed > 0:
                    md_file.write_text(
                        text.replace(body, fixed), encoding="utf-8"
                    )
                    print(f"[FIX] 半角标点修复: {filename} ({changed} 处)")
                    fix_stats["halfwidth"] += changed

        # 规则 2：引号配对
        if "quotes" in selected_rules:
            all_issues.extend(check_quote_pairing(body, filename))

        # 规则 3：全角标点间距
        if "spacing" in selected_rules:
            all_issues.extend(check_space_around_fullwidth_punct(body, filename))

            if args.fix:
                fixed, changed = fix_space_around_punct(body)
                # 重新应用到全文（含 frontmatter）
                if changed > 0:
                    md_file.write_text(
                        text.replace(body, fixed), encoding="utf-8"
                    )
                    print(f"[FIX] 标点间距修复: {filename} ({changed} 处)")
                    fix_stats["spacing"] += changed

    fix_stats["total"] = fix_stats["halfwidth"] + fix_stats["spacing"]

    if args.format == "json":
        result = {
            "date": date.today().isoformat(),
            "issues": all_issues,
            "fix_stats": fix_stats,
        }
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(generate_report(all_issues, fix_stats))


if __name__ == "__main__":
    main()
