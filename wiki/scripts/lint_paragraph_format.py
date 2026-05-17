#!/usr/bin/env python3
"""
lint_paragraph_format.py — 段落格式质量检查

从 shiji-kb SKILL_02a2 回车规则中提炼的通用段落格式规则：

检查项：
  1. 引号内断行 — 同一对引号内出现换行
  2. 平行结构 — 3+ 结构相似的短句应每句一行
  3. 过度分段 — <30 字的过短段落
  4. 超长段落 — >800 字的段落

用法：
  python3 wiki/scripts/lint_paragraph_format.py                        # 扫描全部页面
  python3 wiki/scripts/lint_paragraph_format.py --pages 感知机 概念   # 只检查指定页面
  python3 wiki/scripts/lint_paragraph_format.py --rules quote,health   # 仅运行指定规则
  python3 wiki/scripts/lint_paragraph_format.py --fix                  # 自动修复（引号内断行）
  python3 wiki/scripts/lint_paragraph_format.py --verbose              # 详细输出
"""

import argparse
import re
import sys
from collections import Counter
from pathlib import Path
from page_utils import get_wiki_root, get_pages

WIKI_ROOT = get_wiki_root()
PAGES_DIR = get_pages(WIKI_ROOT)

# ── 规则选择 ──────────────────────────────────────────────

RULES_REGISTRY = {
    "quote": "引号内断行检查",
    "parallel": "平行结构拆行检查",
    "short": "过度分段检查（<30字）",
    "health": "段落健康度（平均长度/超长段落）",
}


# ── 规则 1：引号内断行 ──────────────────────────────────

QUOTE_PAIRS = [
    (r'“', r'”'),  # 中文双引号 ""
    (r'"', r'"'),            # 英文双引号
    (r'‘', r'’'),  # 中文单引号 ''
    (r"'", r"'"),            # 英文单引号
]


def check_quote_integrity(text: str, filepath: str) -> list[dict]:
    """检查引号内是否有换行符"""
    issues = []
    lines = text.split("\n")

    for open_q, close_q in QUOTE_PAIRS:
        in_quote = False
        quote_start_line = 0
        quote_text_chunks = []

        for line_no, line in enumerate(lines, 1):
            # 处理行内引号开关
            opens = line.count(open_q)
            closes = line.count(close_q)

            if not in_quote:
                if opens > 0:
                    in_quote = True
                    quote_start_line = line_no
                    quote_text_chunks = [line]
                    # 同行内关闭
                    if closes >= opens:
                        in_quote = False
                        quote_text_chunks = []
            else:
                quote_text_chunks.append(line)
                if closes > 0:
                    # 引号在此行关闭
                    if len(quote_text_chunks) > 1:
                        issues.append({
                            "file": filepath,
                            "line": quote_start_line,
                            "type": "quote_break",
                            "quote_text": " ".join(quote_text_chunks)[:100],
                            "suggestion": "将引号内文字合并为一行，断行移至右引号后",
                        })
                    in_quote = False
                    quote_text_chunks = []
                    # 处理额外关闭（同一行可能开闭多次）
                    remaining_closes = closes - opens
                    if remaining_closes > 0:
                        pass  # 嵌套引号等复杂情况暂不处理

    return issues


# ── 规则 2：平行结构检测 ────────────────────────────────

END_PUNCT_RE = re.compile(r"[。！？；]")
FUNC_WORD_RE = re.compile(r"[卒立生死崩薨即位封灭弑杀诛反侯王公相子弟兄父嗣代年岁月日]")


def detect_parallel_structure(text: str, filepath: str) -> list[dict]:
    """检测段落中是否有 3+ 相似短句应拆行"""
    issues = []
    paragraphs = re.split(r"\n\n+", text)

    for para_idx, para in enumerate(paragraphs):
        stripped = para.strip()
        if not stripped:
            continue

        # 忽略标题行和引用块
        if stripped.startswith("#") or stripped.startswith(">"):
            continue

        sentences = [s.strip() for s in END_PUNCT_RE.split(stripped) if len(s.strip()) > 5]

        if len(sentences) >= 3:
            lengths = [len(s) for s in sentences]
            avg_len = sum(lengths) / len(lengths)

            if avg_len <= 80:
                issues.append({
                    "file": filepath,
                    "line": para_idx + 1,
                    "type": "parallel_structure",
                    "sentences": len(sentences),
                    "avg_length": round(avg_len, 1),
                    "preview": sentences[0][:60] + "...",
                    "suggestion": "平行结构（3+短句），建议每句一行",
                })

    return issues


# ── 规则 3：过度分段检测 ────────────────────────────────

def detect_over_segmentation(text: str, filepath: str, threshold: int = 30) -> list[dict]:
    """检测过短段落（< threshold 字）"""
    issues = []
    paragraphs = re.split(r"\n\n+", text)

    for para_idx, para in enumerate(paragraphs):
        stripped = para.strip()
        if not stripped:
            continue

        # 忽略标题和引用
        if stripped.startswith("#") or stripped.startswith(">"):
            continue

        # 去掉 frontmatter（--- ... ---）
        clean = re.sub(r"^---.*?---\n*", "", stripped, flags=re.DOTALL)

        char_count = len(clean)
        if 0 < char_count < threshold:
            issues.append({
                "file": filepath,
                "line": para_idx + 1,
                "type": "over_segmentation",
                "length": char_count,
                "preview": clean[:60],
                "suggestion": f"段落仅 {char_count} 字，建议合并到相邻段落",
            })

    return issues


# ── 规则 4：段落健康度 ──────────────────────────────────

def paragraph_health(text: str, filepath: str) -> dict | None:
    """计算段落健康度指标，返回摘要或 None"""
    paragraphs = re.split(r"\n\n+", text)
    content_paras = []

    for para in paragraphs:
        stripped = para.strip()
        if not stripped or stripped.startswith("#") or stripped.startswith(">"):
            continue
        clean = re.sub(r"^---.*?---\n*", "", stripped, flags=re.DOTALL)
        content_paras.append(len(clean))

    if not content_paras:
        return None

    avg_len = sum(content_paras) / len(content_paras)
    short_ratio = sum(1 for l in content_paras if l < 30) / len(content_paras)
    long_paras = [l for l in content_paras if l > 800]
    max_len = max(content_paras)

    alerts = []
    if avg_len < 50:
        alerts.append("平均段落偏短（<50字），可能过度分段")
    elif avg_len > 300:
        alerts.append("平均段落偏长（>300字），建议检查是否可拆分")

    if short_ratio > 0.2:
        alerts.append(f"短段落（<30字）占比 {short_ratio:.0%}，超过 20% 阈值")

    if long_paras:
        alerts.append(f"超长段落（>800字）共 {len(long_paras)} 段，最大 {max_len} 字")

    return {
        "file": filepath,
        "type": "paragraph_health",
        "avg_length": round(avg_len, 1),
        "short_ratio": round(short_ratio, 3),
        "long_para_count": len(long_paras),
        "max_para_length": max_len,
        "total_paragraphs": len(content_paras),
        "alerts": alerts,
    }


# ── 自动修复（仅引号内断行） ────────────────────────────

def fix_quote_breaks(text: str) -> str:
    """尝试修复引号内断行：将引号块内的换行替换为空格"""
    # 处理中文双引号 —— 最简单情况：将 "" 内的 \n 合并
    for open_q, close_q in [("“", "”")]:
        result = []
        in_quote = False
        for line in text.split("\n"):
            opens = line.count(open_q)
            closes = line.count(close_q)
            if in_quote:
                if closes > 0:
                    in_quote = False
                    result.append(line)
                else:
                    # 引号内续行：去掉行首缩进，用空格连接
                    result.append(line.strip())
            else:
                result.append(line)
                if opens > closes:
                    in_quote = True
        text = "\n".join(result)
    return text


# ── 报告生成 ─────────────────────────────────────────────

def generate_report(all_issues: list[dict], health_reports: list[dict]) -> str:
    """生成格式化的报告文本"""
    type_counts = Counter(i["type"] for i in all_issues)

    lines = []
    lines.append("LNT1 报告：段落格式质量")
    lines.append("─" * 40)
    lines.append(f"扫描日期: {datetime.date.today().isoformat()}")
    lines.append("")
    lines.append("违规统计:")
    for rule_id, desc in RULES_REGISTRY.items():
        count = type_counts.get(rule_id, 0)
        lines.append(f"  {desc}: {count}")

    if health_reports:
        avg_lengths = [h["avg_length"] for h in health_reports]
        short_ratios = [h["short_ratio"] for h in health_reports]
        total_paras = sum(h["total_paragraphs"] for h in health_reports)
        long_count = sum(h["long_para_count"] for h in health_reports)

        lines.append("")
        lines.append("段落健康度:")
        lines.append(f"  平均段落长度: {round(sum(avg_lengths)/len(avg_lengths), 1)} 字")
        lines.append(f"  短段落占比: {round(sum(short_ratios)/len(short_ratios)*100, 1)}%")
        lines.append(f"  超长段落: {long_count}")
        lines.append(f"  总段落数: {total_paras}")

    details = [i for i in all_issues if i["type"] in ("quote_break", "over_segmentation")]
    if details:
        lines.append("")
        lines.append("详细清单:")
        for d in details[:30]:  # 最多显示30条
            loc = f"{d['file']}:{d['line']}"
            preview = d.get("preview", d.get("quote_text", ""))
            lines.append(f"  [{d['type']}] {loc} — {preview[:60]}")
        if len(details) > 30:
            lines.append(f"  ... 还有 {len(details) - 30} 条")

    lines.append("─" * 40)
    return "\n".join(lines)


# ── 主入口 ───────────────────────────────────────────────

import datetime  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description="段落格式质量检查")
    parser.add_argument("--pages", nargs="+", help="指定页面 slug 列表")
    parser.add_argument("--rules", help="运行指定规则，逗号分隔：" + ",".join(RULES_REGISTRY))
    parser.add_argument("--fix", action="store_true", help="自动修复引号内断行")
    parser.add_argument("--verbose", action="store_true", help="详细输出")
    parser.add_argument("--pages-dir", default=str(PAGES_DIR), help="页面目录路径")
    args = parser.parse_args()

    pages_dir = Path(args.pages_dir)
    if not pages_dir.exists():
        print(f"[ERROR] 页面目录不存在: {pages_dir}")
        sys.exit(1)

    # 规则过滤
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

    # 收集页面文件
    if args.pages:
        md_files = [pages_dir / f"{slug}.md" for slug in args.pages]
    else:
        md_files = sorted(pages_dir.rglob("*.md"))

    all_issues = []
    health_reports = []

    for md_file in md_files:
        if not md_file.exists():
            print(f"[WARN] 文件不存在: {md_file}")
            continue
        text = md_file.read_text(encoding="utf-8")

        # 自动修复（优先于检查）
        if args.fix and "quote" in selected_rules:
            fixed = fix_quote_breaks(text)
            if fixed != text:
                md_file.write_text(fixed, encoding="utf-8")
                print(f"[FIX] 修复引号断行: {md_file.name}")
                text = fixed

        # 引号检查
        if "quote" in selected_rules:
            all_issues.extend(check_quote_integrity(text, md_file.name))

        # 平行结构
        if "parallel" in selected_rules:
            all_issues.extend(detect_parallel_structure(text, md_file.name))

        # 过度分段
        if "short" in selected_rules:
            all_issues.extend(detect_over_segmentation(text, md_file.name))

        # 健康度
        if "health" in selected_rules:
            hr = paragraph_health(text, md_file.name)
            if hr:
                health_reports.append(hr)

        if args.verbose:
            print(f"[SCAN] {md_file.name} — 已检查 {len(all_issues)} 处问题")

    report = generate_report(all_issues, health_reports)
    print(report)


if __name__ == "__main__":
    main()
