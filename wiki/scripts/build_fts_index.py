#!/usr/bin/env python3
"""
build_fts_index.py — 通用全文索引构建脚本（SRH1）

从章节页面提取 PN 段落文本，生成前端搜索插件可消费的 fts-index.json。
通过 Wiki 根目录下 local/config/srh1.config.json 进行项目级配置。

参见: skills/gene/SRH1-build-fts-index.md
来源: RFC-memex-0010

用法:
  python3 wiki/scripts/build_fts_index.py .                              # 当前目录为 Wiki 根
  python3 wiki/scripts/build_fts_index.py /path/to/wiki
  python3 wiki/scripts/build_fts_index.py . --pn-format "{pn_prefix}-{ppp:03d}"
"""

import json
import re
import sys
from pathlib import Path
from page_utils import get_wiki_root, strip_wikilinks, strip_frontmatter


# ── 默认配置 ────────────────────────────────────────────────────────────────

DEFAULT_CONFIG = {
    "pagesDir": "docs/wiki/pages",
    "outputPath": "docs/wiki/data/fts-index.json",
    "pageType": "chapter",
    "chapterNumField": "chapter_num",
    "chapterTitleField": "chapter_title",
    "idField": "id",
    "paragraphJoin": " ",
    "pnFormat": "{chapter_num:03d}-{pn_counter:03d}",
}


# ── 配置加载 ────────────────────────────────────────────────────────────────

def load_config(wiki_root: Path) -> dict:
    """加载 Wiki 本地 SRH1 配置，缺失字段用默认值。"""
    config_path = wiki_root / "local/config/srh1.config.json"
    config = dict(DEFAULT_CONFIG)

    if config_path.is_file():
        try:
            overrides = json.loads(config_path.read_text(encoding="utf-8"))
            config.update(overrides)
        except (json.JSONDecodeError, OSError) as e:
            print(f"⚠️  配置解析失败 ({config_path}): {e}")
            print("   使用默认配置")

    return config


# ── 文本处理 ────────────────────────────────────────────────────────────────

def clean_text(text: str) -> str:
    """清理 wikilinks、HTML 注释及各类标记噪声。"""
    text = strip_wikilinks(text, prefer="page")
    text = re.sub(r'<!--.*?-->', '', text, flags=re.DOTALL)
    text = re.sub(r'\[p:\d+\]', '', text)
    text = re.sub(r'\[a:[^\]]+\]', '', text)
    text = re.sub(r'<sup>\d+</sup>', '', text)
    return text.strip()


def pn_format_to_pattern(pn_format: str) -> str:
    """将 PN 格式模板转换为段落提取正则表达式。

    转换规则：
      - `{varname:03d}` → `\\d{3}`（固定 3 位数字）
      - `{varname:04d}` → `\\d{4}`（固定 4 位数字）
      - `{varname}`     → `[A-Za-z0-9]+`（无格式说明时用宽字母数字匹配）
      - 其余字符自动 re.escape

    Examples:
      '{chapter_num:03d}-{pn_counter:03d}' → '\\d{3}-\\d{3}'
      '{pn_prefix}-{ppp:03d}'              → '[A-Za-z0-9]+-\\d{3}'
    """
    parts: list[str] = []
    last = 0
    for m in re.finditer(r'\{(\w+)(?::([^}]*))?\}', pn_format):
        if m.start() > last:
            parts.append(re.escape(pn_format[last:m.start()]))
        fmt = m.group(2)  # e.g. '03d'
        if fmt and fmt.endswith('d'):
            digits_match = re.search(r'0*(\d+)', fmt)
            if digits_match:
                n = int(digits_match.group(1))
                parts.append(r'\d{' + str(n) + '}')
            else:
                parts.append(r'\d+')
        else:
            parts.append(r'[A-Za-z0-9]+')
        last = m.end()
    if last < len(pn_format):
        parts.append(re.escape(pn_format[last:]))
    return ''.join(parts)


def parse_frontmatter(content: str) -> dict:
    """提取 YAML frontmatter 为 dict。"""
    fm = {}
    m = re.match(r'^---\s*\n(.*?)\n---', content, re.DOTALL)
    if m:
        for line in m.group(1).split("\n"):
            if ":" in line:
                key, _, val = line.partition(":")
                fm[key.strip()] = val.strip().strip("\"'")
    return fm


def parse_paragraphs(content: str, join_with: str = " ",
                     pn_pattern: str | None = None) -> list[tuple[str, str]]:
    """提取 [PN] 标记的段落，返回 [(pn, text), ...]。

    pn_pattern: PN 匹配正则字符串（不含捕获组；调用方会将此值包裹在捕获组中）。
                默认 `[A-Za-z0-9]+-\\d{3,4}` 兼容多种格式。
    """
    rest = strip_frontmatter(content)

    if pn_pattern is None:
        pn_pattern = r'[A-Za-z0-9]+-\d{3,4}'
    pn_re = re.compile(r'^\[(' + pn_pattern + r')\]\s*(.*)')

    paragraphs: list[tuple[str, str]] = []
    current_pn: str | None = None
    current_lines: list[str] = []

    for line in rest.split("\n"):
        if line.startswith("#"):
            continue
        pn_match = pn_re.match(line)
        if pn_match:
            if current_pn is not None and current_lines:
                text = join_with.join(current_lines).strip()
                if text:
                    paragraphs.append((current_pn, text))
            current_pn = pn_match.group(1)
            current_lines = [pn_match.group(2)]
        elif current_pn is not None and line.strip():
            current_lines.append(line.strip())

    if current_pn is not None and current_lines:
        text = join_with.join(current_lines).strip()
        if text:
            paragraphs.append((current_pn, text))

    return paragraphs


def pn_prefix_to_seq(pn_prefix: str) -> int:
    """从 pn_prefix 字段推导排序序号：'030' → 30，'P03' → -3。"""
    if re.match(r'^\d{3,4}$', pn_prefix):
        return int(pn_prefix)
    m = re.match(r'^P(\d+)$', pn_prefix)
    if m:
        return -int(m.group(1))
    return 0


def parse_chapter(content: str, config: dict,
                 pn_pattern: str | None = None) -> tuple[dict, list[tuple[str, str]]]:
    """解析单章 frontmatter + 段落，返回 (章信息, 段落列表)。"""
    fm = parse_frontmatter(content)

    # 排序编号：chapter_num → book_seq → chapter → pn_prefix → 0
    raw_seq = fm.get(config["chapterNumField"],
              fm.get("book_seq", fm.get("chapter")))
    if raw_seq is not None:
        seq = int(raw_seq)
    else:
        pn_prefix = fm.get("pn_prefix", "")
        seq = pn_prefix_to_seq(pn_prefix) if pn_prefix else 0

    title = fm.get(config["chapterTitleField"], fm.get("label", "")).strip("\"'")
    cid = fm.get(config["idField"], "").strip("\"'")

    chap_info = {"n": seq, "f": cid, "t": title}
    paragraphs = parse_paragraphs(content, config["paragraphJoin"], pn_pattern)

    return chap_info, paragraphs


# ── 主流程 ──────────────────────────────────────────────────────────────────

def main():
    # ── 参数解析 ──────────────────────────────────────────────────────────
    args = [a for a in sys.argv[1:]]
    pn_format_override: str | None = None
    if '--pn-format' in args:
        i = args.index('--pn-format')
        if i + 1 < len(args):
            pn_format_override = args[i + 1]
            # 从 args 中移除，避免干扰路径参数
            args = args[:i] + args[i + 2:]

    # ── 确定 Wiki 根目录 ──────────────────────────────────────────────────
    if args:
        wiki_root = Path(args[0]).resolve()
    else:
        wiki_root = get_wiki_root()

    if not wiki_root.is_dir():
        print(f"❌ 无效的 Wiki 根目录: {wiki_root}")
        sys.exit(1)

    # 防御性检查：传入 public 目录（如 docs/wiki）而非项目根时给出警告
    # 特征：有 pages/ 子目录但没有 local/ 目录
    if (wiki_root / "pages").is_dir() and not (wiki_root / "local").is_dir():
        print(f"⚠️  警告：传入路径疑似 public 目录而非 wiki 项目根")
        print(f"   当前参数: {wiki_root}")
        print(f"   应传入 wiki 项目根（如 '.'），而非 docs/wiki")

    config = load_config(wiki_root)

    # ── PN 格式 → 正则（CLI 覆盖 > 配置文件） ──────────────────────────────
    if pn_format_override is not None:
        pn_format = pn_format_override
    else:
        pn_format = config.get("pnFormat", DEFAULT_CONFIG["pnFormat"])
    pn_pattern = pn_format_to_pattern(pn_format)

    pages_dir = wiki_root / config["pagesDir"]
    output_path = wiki_root / config["outputPath"]

    if not pages_dir.is_dir():
        print(f"⚠️  页面目录不存在: {pages_dir}")
        print(f"   输出空索引")
        _write_empty(output_path)
        return

    # 扫描章节
    raw_chapters: list[tuple[dict, list[tuple[str, str]]]] = []
    # 去重键：优先 pn_prefix（字符串，volume 方案下形如 VVV-NNN，跨卷唯一），
    # 回退 seq（int，standard 单卷方案）。避免双卷各 1–8 章碰撞为 8 章。
    seen: set = set()

    for fpath in sorted(pages_dir.rglob("*.md")):
        try:
            content = fpath.read_text(encoding="utf-8")
        except OSError as e:
            print(f"  ⚠️  无法读取 {fpath.name}: {e}")
            continue

        fm = parse_frontmatter(content)
        if fm.get("type") != config["pageType"]:
            continue

        try:
            chap_info, paragraphs = parse_chapter(content, config, pn_pattern)
        except Exception as e:
            print(f"  ⚠️  解析失败 {fpath.name}: {e}")
            continue

        pn_prefix = fm.get("pn_prefix", "")
        dedup_key = pn_prefix if pn_prefix else chap_info["n"]
        if dedup_key in seen:
            continue
        seen.add(dedup_key)
        # 暂存 pn_prefix 供排序使用（不写入最终 chap_info 以保持索引 schema）
        raw_chapters.append((chap_info, paragraphs, pn_prefix))

    if not raw_chapters:
        print(f"⚠️  未找到 type={config['pageType']} 的章节页面")
        print(f"   输出空索引")
        _write_empty(output_path)
        return

    # 排序：优先 pn_prefix（volume 方案下 VVV-NNN 字符串排序保证卷内章序），
    # 再以 seq 为次键作 standard 方案兼容。
    raw_chapters.sort(key=lambda x: (x[2], x[0]["n"]))

    # 构建索引
    chapters: list[dict] = []
    all_entries: list[dict] = []

    for idx, (chap_info, paragraphs, _pn_prefix) in enumerate(raw_chapters):
        chapters.append(chap_info)
        for pn, raw_text in paragraphs:
            clean = clean_text(raw_text)
            if clean:
                all_entries.append({"c": idx, "p": pn, "x": clean})

    index = {"chapters": chapters, "entries": all_entries}

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(index, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )

    size = output_path.stat().st_size
    print(f"Chapters : {len(chapters)}")
    print(f"Entries  : {len(all_entries)}")
    print(f"Output   : {output_path}")
    print(f"Size     : {size:,} bytes ({size / 1024:.0f} KB)")


def _write_empty(output_path: Path):
    """写出空索引，避免前端加载时报错。"""
    empty = {"chapters": [], "entries": []}
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(empty, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
