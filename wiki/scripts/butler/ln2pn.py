#!/usr/bin/env python3
"""
[DEPRECATED] — 不鼓励使用，仅保留向后兼容（来源: RFC-memex-0015）。

给定语料文件行号，返回对应的 PN（NNN-PPP）。

PN 权威来源：data/pn-source.json（由 build_pn_source.py 构建）。
通过对语料段落文本做归一化前缀匹配，在 pn-source.json 中定位 PN。

来源: RFC-memex-0015（原 RFC-aima-0045）

配置（local/config/butler.json，可选）：
  corpus_file      语料文件相对于 WIKI_ROOT 的路径
  chapter_pattern  章节标题正则（含一个捕获组为章节号）
  preface_pattern  前言标题正则
  preface_nnn      单前言 NNN 值（如 "P01"）；与 preface_nnn_map 二选一
  preface_nnn_map  多版前言映射 {"1":"P01","2":"P02","3":"P03"}

用法:
    python3 ln2pn.py --line 1234
    python3 ln2pn.py --line 1234 --corpus path/to/corpus.md
输出:
    章节: Chapter 5 (NNN=005), PN=005-023 (score=0.87)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from page_utils import get_wiki_root, get_local_config, get_data_dir

WIKI_ROOT = get_wiki_root()
_config_path = get_local_config(WIKI_ROOT) / "butler.json"
_config = json.loads(_config_path.read_text()) if _config_path.exists() else {}

_corpus_rel = _config.get("corpus_file")
CORPUS_FILE = (WIKI_ROOT / _corpus_rel) if _corpus_rel else None

RE_CHAPTER = re.compile(_config.get("chapter_pattern",
    r'^#{1,3}\s+(?:第\s*|Chapter\s+|CHAPTER\s+)(\d+)(?:\s*章)?'))
RE_PREFACE = re.compile(_config.get("preface_pattern",
    r'^#{1,3}\s+(?:第\s*([123])\s*版前言|Preface|前言)'))
_PREFACE_NNN_SINGLE = _config.get("preface_nnn", None)
_PREFACE_NNN_MAP    = _config.get("preface_nnn_map", {"1": "P01", "2": "P02", "3": "P03"})

MATCH_THRESHOLD = 0.35  # 归一化前缀匹配得分阈值


# ── text normalization ────────────────────────────────────────────────────

_BOLD_ITALIC = re.compile(r'\*{1,2}([^*]+)\*{1,2}')
_UNDERLINE   = re.compile(r'_{1,2}([^_]+)_{1,2}')


def _normalize(text: str) -> str:
    """lowercase + 压缩空白 + 去除加粗斜体标记。"""
    text = _BOLD_ITALIC.sub(r'\1', text)
    text = _UNDERLINE.sub(r'\1', text)
    return re.sub(r'\s+', ' ', text).strip().lower()


# ── corpus: chapter boundary detection ───────────────────────────────────

def build_section_map(lines: list[str]) -> list[tuple[int, str, str]]:
    """返回 [(start_0indexed, nnn_str, label), ...] 按顺序。"""
    sections: list[tuple[int, str, str]] = []
    for i, line in enumerate(lines):
        m = RE_PREFACE.match(line)
        if m:
            if _PREFACE_NNN_SINGLE is not None:
                nnn, label = _PREFACE_NNN_SINGLE, 'Preface'
            else:
                groups = m.groups()
                key = groups[0] if (groups and groups[0]) else '1'
                nnn = _PREFACE_NNN_MAP.get(key, f'P0{key}')
                label = f'第{key}版前言'
            sections.append((i, nnn, label))
            continue
        m = RE_CHAPTER.match(line)
        if m:
            n = int(m.group(1))
            nnn = str(n).zfill(3)
            label = f'Chapter {n}'
            sections.append((i, nnn, label))
    return sections


def _find_section(idx: int, sections: list[tuple[int, str, str]]) -> tuple | None:
    """返回 idx 所属章节 (start, nnn, label)，未找到返回 None。"""
    result = None
    for start, nnn, label in sections:
        if start <= idx:
            result = (start, nnn, label)
        else:
            break
    return result


# ── corpus paragraph extraction ───────────────────────────────────────────

def _extract_paragraph(idx: int, lines: list[str], sec_start: int) -> str:
    """返回 idx 所在段落的合并文本（在章节范围内）。"""
    # 向前找段落起始（遇到空行或章节标题停止）
    start = idx
    while start > sec_start:
        prev = lines[start - 1]
        if not prev.strip() or prev.startswith('#'):
            break
        start -= 1

    # 向后收集段落（遇到空行或标题停止）
    parts = []
    i = start
    while i < len(lines):
        ln = lines[i]
        if not ln.strip() or ln.startswith('#'):
            break
        parts.append(ln.strip())
        i += 1

    return ' '.join(parts)


# ── pn-source.json lookup ─────────────────────────────────────────────────

def load_pn_source(wiki_root: Path) -> dict[str, str]:
    path = get_data_dir(wiki_root) / 'pn-source.json'
    if not path.exists():
        print(
            f'[错误] pn-source.json 不存在：{path}\n'
            f'请先执行：python3 wiki/scripts/build_pn_source.py',
            file=sys.stderr,
        )
        sys.exit(1)
    return json.loads(path.read_text(encoding='utf-8'))


def _prefix_score(query: str, candidate: str, prefix_len: int = 80) -> float:
    """归一化前缀匹配得分（0-1）。"""
    q = query[:prefix_len]
    c = candidate[:prefix_len]
    if not q:
        return 0.0
    match = 0
    for a, b in zip(q, c):
        if a == b:
            match += 1
        else:
            break
    return match / max(len(q), 1)


def find_pn(para_text: str, nnn: str, pn_source: dict[str, str]) -> tuple[str | None, float]:
    """
    在 pn_source 中定位与 para_text 最匹配的 PN。
    只搜索 key 以 nnn- 开头的条目（限定章节范围）。
    返回 (pn_or_None, score)。
    """
    norm_query = _normalize(para_text)[:80]
    if not norm_query:
        return None, 0.0

    prefix = f'{nnn}-'
    best_pn, best_score = None, 0.0
    for pn, text in pn_source.items():
        if not pn.startswith(prefix):
            continue
        score = _prefix_score(norm_query, _normalize(text))
        if score > best_score:
            best_score = score
            best_pn = pn

    return best_pn, best_score


# ── corpus loading ────────────────────────────────────────────────────────

def load_corpus(corpus_path: Path) -> list[str]:
    if not corpus_path.exists():
        print(f'[错误] 语料文件不存在：{corpus_path}', file=sys.stderr)
        sys.exit(1)
    return corpus_path.read_text(encoding='utf-8').splitlines()


# ── main ──────────────────────────────────────────────────────────────────

def main() -> int:
    ap = argparse.ArgumentParser(description='行号转 PN（段落编号）')
    ap.add_argument('--line', type=int, required=True, help='1-indexed 行号')
    ap.add_argument('--corpus', help='语料文件路径（覆盖 butler.json corpus_file）')
    ap.add_argument('--json', action='store_true', help='JSON 格式输出')
    ap.add_argument('--threshold', type=float, default=MATCH_THRESHOLD,
                    help=f'匹配得分阈值（默认 {MATCH_THRESHOLD}）')
    args = ap.parse_args()

    if args.corpus:
        corpus_path = Path(args.corpus)
    elif CORPUS_FILE is not None:
        corpus_path = CORPUS_FILE
    else:
        print(
            f'[错误] 未配置语料文件。请在 {_config_path} 中设置 corpus_file，'
            f'或通过 --corpus 指定路径。',
            file=sys.stderr,
        )
        sys.exit(1)

    lines = load_corpus(corpus_path)
    idx = args.line - 1
    if idx < 0 or idx >= len(lines):
        print(f'[错误] 行号 {args.line} 超出范围（共 {len(lines)} 行）', file=sys.stderr)
        return 1

    sections = build_section_map(lines)
    section = _find_section(idx, sections)
    if section is None:
        if args.json:
            print(json.dumps({'pn': '000-000', 'section': '章节前', 'line': args.line,
                              'score': 0.0}, ensure_ascii=False))
        else:
            print(f'章节前（行 {args.line} 在第一章之前）')
        return 0

    sec_start, nnn, label = section

    pn_source = load_pn_source(WIKI_ROOT)

    para_text = _extract_paragraph(idx, lines, sec_start)
    pn, score = find_pn(para_text, nnn, pn_source)

    if pn is None or score < args.threshold:
        fallback = f'{nnn}-???'
        msg = (f'[warn] 未找到精确匹配（最高得分 {score:.2f} < 阈值 {args.threshold}）'
               f'，章节 {nnn}（{label}）')
        if args.json:
            print(json.dumps({
                'pn': fallback, 'nnn': nnn, 'section': label,
                'line': args.line, 'score': round(score, 3),
                'warn': '低置信度匹配',
            }, ensure_ascii=False))
        else:
            print(msg, file=sys.stderr)
            print(f'章节: {label} (NNN={nnn}), PN={fallback} (score={score:.2f})')
        return 0

    if args.json:
        ppp = pn.split('-', 1)[1] if '-' in pn else '???'
        print(json.dumps({
            'pn': pn, 'nnn': nnn, 'ppp': ppp,
            'section': label, 'line': args.line, 'score': round(score, 3),
        }, ensure_ascii=False))
    else:
        print(f'章节: {label} (NNN={nnn}), PN={pn} (score={score:.2f})')

    return 0


if __name__ == '__main__':
    sys.exit(main())
