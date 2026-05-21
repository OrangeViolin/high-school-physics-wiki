#!/usr/bin/env python3
"""
check_size_loss.py — 原子操作后的字数损失审查。

数据依赖:
  reads: docs/wiki/history/**/<slug>.jsonl — 最新修订记录（v1/v2 格式，支持分桶）
  reads: docs/wiki/pages/**/<slug>.md      — 当前页面内容（支持分桶）
  reads: git show HEAD:<rel>               — 上一提交版本内容
  writes: stdout（JSON 结果），stderr（人类可读消息），不修改 wiki 文件

路径均通过 page_utils 动态解析，适用于所有 wiki 项目。

比较页面当前版本与上一 git 提交版本：
  - 关键节（## 参考文献 等）丢失：critical
  - 字数缩减 ≥ 阈值（默认 20%）：critical
  - 字数轻度缩减 10%–阈值：warning
  - 结果写入 stderr（供 butler 管道捕获），stdout 输出机器可读 JSON

用法:
    python3 wiki/scripts/butler/check_size_loss.py <slug> [--threshold 0.20]
    python3 wiki/scripts/butler/check_size_loss.py <slug> --quiet   # 仅返回退出码

退出码:
    0  — safe（字数正常或增加，无关键节丢失）
    1  — warning（轻度缩减 10%~阈值，需反思）
    2  — critical（关键节丢失 / 严重缩减，应 rollback）
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from page_utils import get_wiki_root, get_history, get_pages, find_page_file

# 默认关键节（项目未配置时使用）
_DEFAULT_CRITICAL_SECTIONS = ['## 参考文献', '## 引文']

# 需要保护的 frontmatter 字段（丢失即 critical）
PROTECTED_FM_FIELDS = [
    'sources:',
    'pn:',
]


def load_critical_sections(wiki_root: Path) -> list[str]:
    """从 local/config.md 读取 CRITICAL_SECTIONS；未配置则返回默认值。

    格式：CRITICAL_SECTIONS=参考文献,引文
    节名不含 '## ' 前缀，此处自动加上。
    """
    config_file = wiki_root / 'local' / 'config.md'
    if not config_file.exists():
        return _DEFAULT_CRITICAL_SECTIONS
    for line in config_file.read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if line.startswith('CRITICAL_SECTIONS='):
            raw = line.split('=', 1)[1].strip()
            names = [s.strip() for s in raw.split(',') if s.strip()]
            return [f'## {n}' for n in names]
    return _DEFAULT_CRITICAL_SECTIONS


def _rev_size(rev: dict) -> int:
    """兼容 v1（size）和 v2（sz）格式。"""
    return rev.get('sz') or rev.get('size', 0)


def _rev_summary(rev: dict) -> str:
    """兼容 v1（summary）和 v2（su）格式。"""
    return rev.get('su') or rev.get('summary', '')


def find_history_file(slug: str, hist_dir: Path) -> Path | None:
    """查找 history/<slug>.jsonl，兼容平铺和分桶两种目录结构。"""
    flat = hist_dir / f'{slug}.jsonl'
    if flat.exists():
        return flat
    matches = list(hist_dir.rglob(f'{slug}.jsonl'))
    return matches[0] if matches else None


def extract_sections(content: str) -> set[str]:
    return {line.strip() for line in content.splitlines()
            if line.strip().startswith('## ')}


def extract_fm_fields(content: str) -> set[str]:
    in_fm = False
    fields: set[str] = set()
    for line in content.splitlines():
        if line.strip() == '---':
            in_fm = not in_fm
            continue
        if in_fm and ':' in line:
            key = line.split(':')[0].strip() + ':'
            fields.add(key)
    return fields


def read_last_revision(h_file: Path) -> dict | None:
    """从 JSONL 文件读取最新一条修订记录（最后一行）。"""
    try:
        lines = [l for l in h_file.read_text(encoding='utf-8').splitlines() if l.strip()]
    except Exception as e:
        print(f'check_size_loss: 读取历史失败: {e}', file=sys.stderr)
        return None
    if not lines:
        return None
    try:
        return json.loads(lines[-1])
    except Exception as e:
        print(f'check_size_loss: 解析历史失败: {e}', file=sys.stderr)
        return None


def read_git_previous(page_file: Path, wiki_root: Path) -> str:
    """从 git 读取页面上一提交版本内容；若无则返回空字符串。

    使用 bytes 输出再手动 decode，避免 text=True 在非 ASCII 路径上的编码问题。
    """
    try:
        rel = page_file.relative_to(wiki_root)
        result = subprocess.run(
            ['git', 'show', f'HEAD:{rel.as_posix()}'],
            capture_output=True,
            cwd=str(wiki_root),
        )
        return result.stdout.decode('utf-8') if result.returncode == 0 else ''
    except Exception:
        return ''


def check(slug: str, threshold: float, quiet: bool) -> int:
    wiki_root = get_wiki_root()
    hist_dir  = get_history(wiki_root)
    pages_dir = get_pages(wiki_root)

    h_file = find_history_file(slug, hist_dir)
    if h_file is None:
        if not quiet:
            print(json.dumps({'slug': slug, 'verdict': 'skip', 'reason': 'no_history'}))
        return 0

    new_rev = read_last_revision(h_file)
    if new_rev is None:
        if not quiet:
            print(json.dumps({'slug': slug, 'verdict': 'skip', 'reason': 'empty_history'}))
        return 0

    new_size = _rev_size(new_rev)
    protected_sections = load_critical_sections(wiki_root)

    # 当前内容：从页面文件读取（支持分桶）
    page_file = find_page_file(slug, pages_dir)
    new_content = page_file.read_text(encoding='utf-8') if page_file else ''

    # 上一版本内容：从 git 取（不依赖 history 存全文）
    old_content = read_git_previous(page_file, wiki_root) if page_file else ''
    old_size = len(old_content.encode('utf-8')) if old_content else 0

    if old_size == 0:
        if not quiet:
            print(json.dumps({'slug': slug, 'verdict': 'skip', 'reason': 'no_previous_version'}))
        return 0

    loss_ratio = (old_size - new_size) / old_size

    old_sections = extract_sections(old_content)
    new_sections = extract_sections(new_content)

    verdict = 'safe'
    reasons = []

    # 关键节丢失
    lost_sections = [s for s in protected_sections
                     if s in old_sections and s not in new_sections]
    if lost_sections:
        verdict = 'critical'
        reasons.append(f'关键节丢失: {", ".join(lost_sections)}')

    # 关键 frontmatter 字段丢失
    old_fm = extract_fm_fields(old_content)
    new_fm = extract_fm_fields(new_content)
    lost_fm = [f for f in PROTECTED_FM_FIELDS if f in old_fm and f not in new_fm]
    if lost_fm:
        verdict = 'critical'
        reasons.append(f'frontmatter字段丢失: {", ".join(lost_fm)}')

    # 字数缩减检查
    if loss_ratio >= threshold:
        verdict = 'critical'
        reasons.append(f'字数缩减 {loss_ratio:.0%}（阈值 {threshold:.0%}）'
                       f'：{old_size} → {new_size} bytes')
    elif loss_ratio >= 0.10:
        if verdict == 'safe':
            verdict = 'warning'
        reasons.append(f'字数轻度缩减 {loss_ratio:.0%}：{old_size} → {new_size} bytes')

    result = {
        'slug': slug,
        'verdict': verdict,
        'old_size': old_size,
        'new_size': new_size,
        'loss_ratio': round(loss_ratio, 4),
        'lost_sections': lost_sections,
        'lost_fm_fields': lost_fm,
        'reasons': reasons,
        'action': _rev_summary(new_rev),
    }

    if not quiet:
        print(json.dumps(result, ensure_ascii=False))

    if verdict == 'critical':
        print(f'⛔ [check_size_loss] CRITICAL {slug}: {"; ".join(reasons)}', file=sys.stderr)
        return 2
    elif verdict == 'warning':
        print(f'⚠️  [check_size_loss] WARNING {slug}: {"; ".join(reasons)}', file=sys.stderr)
        return 1
    else:
        return 0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('slug', help='页面 slug')
    ap.add_argument('--threshold', type=float, default=0.20,
                    help='缩减比例阈值，超过则 critical（默认 0.20 = 20%%）')
    ap.add_argument('--quiet', action='store_true', help='不输出 JSON，仅返回退出码')
    args = ap.parse_args()

    sys.exit(check(args.slug, args.threshold, args.quiet))


if __name__ == '__main__':
    main()
