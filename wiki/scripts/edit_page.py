#!/usr/bin/env python3
"""edit_page.py — 编辑 wiki 页面并自动记录修订历史。

用法:
    python3 wiki/scripts/edit_page.py <slug> <content_file> \
        [--summary "更新: ..."] [--author butler]

    # 从 stdin 读取:
    cat new.md | python3 wiki/scripts/edit_page.py <slug> - --summary "..."

    # 允许修改原文引用节（去重/纠错专用）:
    python3 wiki/scripts/edit_page.py <slug> <file> --allow-citation-edit

铁律（不可绕过，除非显式传标志）:
    - 旧版有 ## 原文引用 节，新版必须保留 → 拒绝（退出码 2）
    - 旧版有 frontmatter（--- 开头），新版没有 → 拒绝（退出码 3）
    - 新版 size < 旧版 size × 0.6 → 拒绝（退出码 4）
    - 退出码 2 可加 --allow-citation-edit 跳过（仅限去重/纠错）
    - 退出码 3/4 可加 --allow-shrink 跳过（仅限 redirect/merge）
    - prose 段落含 ≥2 个 `——` → 拒绝（退出码 7，见 ref/散文质量强制规范.md）
    - prose 段落超阈值（英文 400 字/中文 200 字）→ 拒绝（退出码 8，见 ref/散文质量强制规范.md）
"""
from __future__ import annotations
import argparse, os, re, subprocess, sys
from pathlib import Path
from page_utils import get_wiki_root, get_pages, get_public, find_page_file


def _detect_lang(wiki_root: Path) -> str:
    config = wiki_root / 'local' / 'config.md'
    if config.exists():
        for line in config.read_text(encoding='utf-8').splitlines():
            if line.startswith('WIKI_LANG='):
                return line.split('=', 1)[1].strip()
    return 'zh'

_MEMEX = Path(__file__).resolve().parents[2]
WIKI_ROOT = get_wiki_root()
PAGES  = get_pages(WIKI_ROOT)
REC    = _MEMEX / "wiki/scripts/record_revision.py"
REG    = _MEMEX / "wiki/scripts/build_registry.py"

CITATION_SECTION = "## 原文引用"

# 散文质量阈值（见 ref/散文质量强制规范.md）
MAX_EMDASH_PER_PARA = 1      # 每段最多 1 个 ——
MAX_PARA_LEN = 400 if _detect_lang(WIKI_ROOT) == 'en' else 200  # 英文 400，中文 200


def _has_citation(text: str) -> bool:
    return any(line.strip() == CITATION_SECTION for line in text.splitlines())


# ── 散文质量检查 ──────────────────────────────────────────────────────────


def _fix_em_dashes(text: str) -> str:
    """自动修复：——这 → 。这 （跳过引文/代码块）。"""
    lines = text.splitlines(keepends=True)
    out = []
    skip_prefixes = (">", "```", "|---", "|")
    in_code = False
    for line in lines:
        stripped = line.lstrip()
        if stripped.startswith("```"):
            in_code = not in_code
        if in_code or any(stripped.startswith(p) for p in skip_prefixes):
            out.append(line)
        else:
            out.append(re.sub(r"——([于是但这又而那])", r"。\1", line))
    return "".join(out)


def _split_paras_skip_code(text: str) -> list[str]:
    """按 \\n\\n 分段，跳过 fenced code block 内部的段落。"""
    paras = re.split(r"\n\n+", text)
    in_code = False
    result = []
    for para in paras:
        is_in_code = in_code
        fence_count = len(re.findall(r"^```", para, flags=re.M))
        if fence_count % 2 == 1:
            in_code = not in_code
        if is_in_code or para.startswith("```"):
            continue
        result.append(para)
    return result


def _check_emdash_density(text: str) -> None:
    """硬拦截：prose 段落含 ≥MAX_EMDASH_PER_PARA+1 个 —— 则拒绝。"""
    paras = _split_paras_skip_code(text)
    for i, para in enumerate(paras, 1):
        stripped = para.strip()
        if not stripped or stripped.startswith((">", "#", "|", "```", "---")):
            continue
        dashes = len(re.findall("——", para))
        if dashes >= MAX_EMDASH_PER_PARA + 1:
            preview = stripped[:80].replace("\n", " ")
            print(
                f"⛔ 散文质量拦截（退出码 7）：第 {i} 段含 {dashes} 个 ——\n"
                f"   预览: {preview}…\n"
                f"   详见 ref/散文质量强制规范.md",
                file=sys.stderr,
            )
            sys.exit(7)


def _check_para_length(text: str) -> None:
    """硬拦截：prose 段落超 MAX_PARA_LEN 字则拒绝。"""
    paras = _split_paras_skip_code(text)
    for i, para in enumerate(paras, 1):
        stripped = para.strip()
        if not stripped or stripped.startswith((">", "#", "|", "```", "---")):
            continue
        length = len(stripped)
        if length > MAX_PARA_LEN:
            preview = stripped[:80].replace("\n", " ")
            print(
                f"⛔ 散文质量拦截（退出码 8）：第 {i} 段 {length} 字（上限 {MAX_PARA_LEN}）\n"
                f"   预览: {preview}…\n"
                f"   详见 ref/散文质量强制规范.md",
                file=sys.stderr,
            )
            sys.exit(8)


def _rebuild_registry() -> None:
    r = subprocess.run(
        [sys.executable, str(REG), str(PAGES),
         "--out", str(get_public(WIKI_ROOT) / "pages.json"),
         "--out-lite", str(get_public(WIKI_ROOT) / "pages.lite.json")],
        capture_output=True, text=True, cwd=WIKI_ROOT
    )
    if r.returncode == 0:
        print("✓ pages.json + pages.lite.json 已更新")
    else:
        print(f"⚠ pages.json 更新失败: {r.stderr.strip()}", file=sys.stderr)

def _pn_validate(content: str, wiki_root: Path, mode: str) -> None:
    if mode == "off":
        return
    sid_dir = wiki_root / "data" / "sentence_index"
    if not sid_dir.is_dir():
        print("⚠ data/sentence_index/ 不存在，跳过 PN 校验", file=sys.stderr)
        return
    from pn_validator import validate
    issues = validate(content, sid_dir, mode)
    if issues:
        print(f"  → 共 {len(issues)} 个 PN 校验问题（mode={mode}）", file=sys.stderr)



def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("slug", help="页面 slug（不含 .md）")
    ap.add_argument("content_file", help="内容文件路径，或 - 表示 stdin")
    ap.add_argument("--summary", default="")
    ap.add_argument("--author", default="butler")
    ap.add_argument("--allow-citation-edit", action="store_true",
                    help="允许修改/删除原文引用节（去重/纠错专用）")
    ap.add_argument("--allow-shrink", action="store_true",
                    help="允许 frontmatter 丢失或内容大幅缩减（redirect/merge 专用）")
    ap.add_argument("--allow-emdash", action="store_true",
                    help="跳过破折号密度和段落长度检查（合法成对插入语等边缘情况）")
    ap.add_argument("--skip-prose-check", action="store_true",
                    help="跳过散文质量硬拦截（PN-only 修正等不涉及 prose 内容的改动专用）")
    ap.add_argument("--enrich", action="store_true",
                    help="追加模式：检查旧版 ## 节全部保留，禁止替换已有节")
    ap.add_argument("--pn-validate", choices=["off", "warn", "strict"], default="warn",
                    help="PN 引用校验模式（默认 warn）")
    args = ap.parse_args()
    args.slug = args.slug.replace('[[', '').replace(']]', '').strip()

    target = find_page_file(args.slug, PAGES)
    if target is None:
        print(f"✗ 页面不存在: {PAGES / f'{args.slug}.md'}（请用 add_page.py）", file=sys.stderr)
        sys.exit(1)

    old_content = target.read_text(encoding="utf-8")

    if args.content_file == "-":
        new_content = sys.stdin.read()
    else:
        src = Path(args.content_file)
        if not src.exists():
            print(f"✗ 内容文件不存在: {src}", file=sys.stderr)
            sys.exit(1)
        new_content = src.read_text(encoding="utf-8")

    # 铁律0：原文引用节不得被非授权操作删除
    if not args.allow_citation_edit and _has_citation(old_content) and not _has_citation(new_content):
        print(
            f'⛔ 禁止写入：{args.slug} 旧版含 "{CITATION_SECTION}" 节，新版缺失。\n'
            f"   若确为去重/纠错操作，请加 --allow-citation-edit 标志。",
            file=sys.stderr,
        )
        sys.exit(2)

    # 铁律1：frontmatter 不得被非授权操作删除
    if not args.allow_shrink and old_content.lstrip().startswith("---") and not new_content.lstrip().startswith("---"):
        print(
            f"⛔ 禁止写入：{args.slug} 旧版含 frontmatter，新版缺失。\n"
            f"   若确为 redirect/merge 操作，请加 --allow-shrink 标志。",
            file=sys.stderr,
        )
        sys.exit(3)

    # 铁律2（追加模式）：旧版 ## 节必须全部保留（禁止替换）
    if args.enrich:
        old_sections = set(re.findall(r'^## (.+)$', old_content, re.MULTILINE))
        new_sections = set(re.findall(r'^## (.+)$', new_content, re.MULTILINE))
        lost = old_sections - new_sections - {'参见', '相关词条', '简介'}
        if lost:
            print(
                f"⛔ 禁止写入（--enrich 模式）：{args.slug} 以下旧节丢失：{lost}\n"
                f"   Append-Only 原则：只能追加新节，不能删除或替换已有节。",
                file=sys.stderr,
            )
            sys.exit(5)

    # 铁律2b：frontmatter 纯文本字段不得含 wikilink 语法 [[ ]]
    _BAD_FRONT_FIELDS = {'label', 'era', 'field', 'affiliation',
                         'nationality', 'born', 'died', 'publisher', 'isbn'}
    if new_content.lstrip().startswith("---"):
        fm_block = new_content.split("---", 2)
        if len(fm_block) >= 3:
            for line in fm_block[1].splitlines():
                m = re.match(r'^(\w+)\s*:\s*(.*)', line)
                if m and m.group(1) in _BAD_FRONT_FIELDS and '[[' in m.group(2):
                    print(
                        f"⛔ 禁止写入：frontmatter 字段 '{m.group(1)}' 含有 wikilink [[ ]]，"
                        f"该字段必须是纯文本。",
                        file=sys.stderr,
                    )
                    sys.exit(6)

    # 铁律3：禁止内容大幅缩减（新版 < 旧版 60%）
    old_size = len(old_content.encode("utf-8"))
    new_size  = len(new_content.encode("utf-8"))
    if not args.allow_shrink and old_size > 400 and new_size < old_size * 0.6:
        print(
            f"⛔ 禁止写入：{args.slug} 新版 {new_size}B 不足旧版 {old_size}B 的 60%。\n"
            f"   若确为 redirect/merge 操作，请加 --allow-shrink 标志。",
            file=sys.stderr,
        )
        sys.exit(4)

    # 散文质量自动修复 + 硬拦截（见 ref/散文质量强制规范.md）
    new_content = _fix_em_dashes(new_content)
    if not (args.allow_emdash or args.skip_prose_check):
        body = new_content
        if body.lstrip().startswith("---"):
            parts = body.split("---", 2)
            if len(parts) >= 3:
                body = parts[2]
        _check_emdash_density(body)
        _check_para_length(body)

    # PN 引用校验（写入前执行，strict 模式可拒绝写入）
    _pn_validate(new_content, WIKI_ROOT, args.pn_validate)

    target.write_text(new_content, encoding="utf-8")

    print(f"✓ 更新 {target}")

    r = subprocess.run(
        [sys.executable, str(REC), args.slug,
         "--summary", args.summary or (f"edit: {args.slug}" if _detect_lang(WIKI_ROOT) == 'en' else f"编辑: {args.slug}"),
         "--author", args.author],
        capture_output=True, text=True, cwd=WIKI_ROOT
    )
    print(r.stdout, end="")
    if r.returncode != 0:
        print(r.stderr, file=sys.stderr)
        sys.exit(r.returncode)

    _rebuild_registry()


if __name__ == "__main__":
    main()
