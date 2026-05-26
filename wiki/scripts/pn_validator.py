#!/usr/bin/env python3
"""
pn_validator.py — PN 引用有效性校验模块。

校验页面中 `（NNN-PPP）` 或 `(NNN-PPP)` 格式的段落引用：
1. 段落存在性检查：sentence_index 中是否有对应条目
2. 关键词重叠检查：引文所在句与目标段落的关键词交集

用法:
    from pn_validator import validate
    issues = validate(content, sentence_index_dir, mode='warn')
"""

from __future__ import annotations
import json, re, sys
from collections import Counter
from pathlib import Path


# ── PN 引用提取 ───────────────────────────────────────────────────────────

# 匹配全角（中文）和半角（英文）括号内的 PN
# 两段：NNN-PPP（001-042），三段：VVV-NNN-PPP（GEN-033-042）
# NNN/VVV = 3 位大写字母或数字，PPP = 3–4 位数字
RE_PN_REF = re.compile(r'[（(]([A-Z0-9]{3}-\d{3,4}(?:-\d{3,4})?)[）)]')


def extract_pn_refs(text: str) -> list[tuple[str, str]]:
    """提取所有 PN 引用及其所在句。

    返回 [(pn, context_sentence), ...]
    context_sentence 是引文所在行（或前后行合并）。
    """
    refs = []
    lines = text.splitlines()
    for i, line in enumerate(lines):
        for m in RE_PN_REF.finditer(line):
            pn = m.group(1)
            # 取所在行作为上下文
            refs.append((pn, line.strip()))
    return refs


# ── 句子索引加载 ──────────────────────────────────────────────────────────

def load_sentence_index(sentence_index_dir: Path) -> dict[str, list[dict]]:
    """加载 sentence_index 目录中所有 JSONL 文件。

    返回 {nnn: [sentence_dict, ...]}，nnn 为三位数章节号。
    """
    index: dict[str, list[dict]] = {}
    if not sentence_index_dir.is_dir():
        return index
    for f in sorted(sentence_index_dir.glob('*.jsonl')):
        nnn = f.stem  # "001", "002" ...
        entries = []
        for line in f.read_text(encoding='utf-8').strip().splitlines():
            if line.strip():
                entries.append(json.loads(line))
        if entries:
            index[nnn] = entries
    return index


# ── 关键词提取 ────────────────────────────────────────────────────────────

# 中文 Unicode 范围
CJK_RE = re.compile(r'[一-鿿㐀-䶿]')
# 英文单词
WORD_RE = re.compile(r'[a-zA-Z]+')


def extract_keywords(text: str) -> set[str]:
    """提取关键词集合。

    中文：双字/三字 n-gram
    英文：单词（小写，去停用词）
    混合：两者并行提取
    """
    keywords: set[str] = set()

    # 英文单词
    words = WORD_RE.findall(text)
    stopwords = {'the', 'a', 'an', 'is', 'are', 'was', 'were', 'be', 'been',
                 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
                 'can', 'could', 'may', 'might', 'shall', 'should', 'to', 'of',
                 'in', 'on', 'at', 'for', 'by', 'with', 'from', 'as', 'and',
                 'or', 'but', 'if', 'this', 'that', 'it', 'its', 'they', 'them',
                 'their', 'we', 'us', 'our', 'you', 'your', 'he', 'she', 'him',
                 'her', 'his', 'not', 'no', 'nor', 'so', 'than', 'then', 'very'}
    for w in words:
        wl = w.lower()
        if wl not in stopwords and len(wl) >= 3:
            keywords.add(wl)

    # 中文双字/三字 n-gram
    chars = [c for c in text if CJK_RE.match(c)]
    for i in range(len(chars)):
        if i + 2 <= len(chars):
            keywords.add(chars[i] + chars[i+1])  # 双字
        if i + 3 <= len(chars):
            keywords.add(chars[i] + chars[i+1] + chars[i+2])  # 三字

    return keywords


def compute_overlap(text_a: str, text_b: str) -> float:
    """计算两段文本的关键词重叠度。

    返回 [0, 1] 的比值：交集大小 / 并集大小（并集为 0 时返回 1.0）。
    """
    ka = extract_keywords(text_a)
    kb = extract_keywords(text_b)
    union = ka | kb
    if not union:
        return 1.0
    inter = ka & kb
    return len(inter) / len(union)


# ── 主校验函数 ────────────────────────────────────────────────────────────

def validate(
    content: str,
    sentence_index_dir: str | Path | None = None,
    mode: str = 'warn',
    *,
    threshold: float = 0.02,
) -> list[dict]:
    """校验页面内容中的 PN 引用。

    参数:
        content: 页面 Markdown 内容
        sentence_index_dir: sentence_index 目录路径（自动发现时传 None）
        mode: 'off' | 'warn' | 'strict'
        threshold: 关键词重叠度阈值，低于此值判定为"可能无关"

    返回:
        [{"pn": str, "issue": str, "context": str, "target_text": str, ...}, ...]
    """
    if mode == 'off':
        return []

    # 自动发现 sentence_index 目录
    sid_dir: Path | None = None
    if sentence_index_dir:
        sid_dir = Path(sentence_index_dir)
    else:
        # 从 WIKI_ROOT 或 CWD 推断
        for candidate in [Path.cwd() / 'data' / 'sentence_index',
                          Path.cwd().parent / 'data' / 'sentence_index']:
            if candidate.is_dir():
                sid_dir = candidate
                break

    if sid_dir is None or not sid_dir.is_dir():
        issues = [{'pn': '', 'issue': 'sentence_index 目录未找到',
                   'context': '', 'target_text': '',
                   'mode': mode, 'severity': 'error'}]
        if mode == 'strict':
            print(f'⛔ sentence_index 目录未找到', file=sys.stderr)
            sys.exit(10)
        print('⚠ sentence_index 目录未找到，跳过 PN 校验', file=sys.stderr)
        return issues

    index = load_sentence_index(sid_dir)
    refs = extract_pn_refs(content)
    issues: list[dict] = []

    for pn, context in refs:
        parts = pn.split('-')
        # 三段 PN（VVV-NNN-PPP）取中间段作为章节号，两段 PN（NNN-PPP）取第一段
        nnn = parts[1] if len(parts) == 3 else parts[0]

        # 存在性检查
        chapter_entries = index.get(nnn, [])
        target_entries = [e for e in chapter_entries if e.get('pn') == pn]

        if not target_entries:
            issue = {
                'pn': pn,
                'issue': f'段落 {pn} 在 sentence_index 中不存在',
                'context': context,
                'target_text': '',
                'mode': mode,
                'severity': 'error',
            }
            issues.append(issue)
            _report_issue(issue, mode)
            continue

        # 关键词重叠检查
        target_text = ' '.join(e.get('text', '') for e in target_entries)
        overlap = compute_overlap(context, target_text)

        if overlap < threshold:
            issue = {
                'pn': pn,
                'issue': f'关键词重叠度 {overlap:.2%} 低于阈值 {threshold:.0%}，可能无关',
                'context': context,
                'target_text': target_text[:100],
                'overlap': overlap,
                'mode': mode,
                'severity': 'warning',
            }
            issues.append(issue)
            _report_issue(issue, mode)

    if mode == 'strict' and any(i['severity'] == 'error' for i in issues):
        sys.exit(11)

    return issues


def _report_issue(issue: dict, mode: str) -> None:
    """输出校验问题。"""
    pn = issue['pn']
    msg = issue['issue']
    ctx = issue['context']
    if issue['severity'] == 'error':
        print(f'  ✗ {pn}: {msg}', file=sys.stderr)
    else:
        overlap = issue.get('overlap', 0)
        print(f'  ⚠ {pn}: {msg}', file=sys.stderr)
        print(f'    引文: {ctx[:80]}', file=sys.stderr)
        print(f'    原文: {issue["target_text"][:80]}', file=sys.stderr)
        print(f'    重叠: {overlap:.1%}', file=sys.stderr)


# ── CLI 入口 ──────────────────────────────────────────────────────────────

def main() -> None:
    import argparse
    ap = argparse.ArgumentParser(description='PN 引用有效性校验')
    ap.add_argument('content_file', help='Markdown 内容文件路径，或 - 表示 stdin')
    ap.add_argument('--mode', choices=['off', 'warn', 'strict'], default='warn')
    ap.add_argument('--sentence-index', help='sentence_index 目录路径（默认自动发现）')
    ap.add_argument('--threshold', type=float, default=0.02,
                    help='关键词重叠度阈值（默认 0.02）')
    args = ap.parse_args()

    if args.content_file == '-':
        content = sys.stdin.read()
    else:
        content = Path(args.content_file).read_text(encoding='utf-8')

    issues = validate(content, args.sentence_index, args.mode, threshold=args.threshold)
    if issues:
        print(f'\n共发现 {len(issues)} 个 PN 校验问题（mode={args.mode}）', file=sys.stderr)
    else:
        print('✓ PN 校验全部通过', file=sys.stderr)


if __name__ == '__main__':
    main()
