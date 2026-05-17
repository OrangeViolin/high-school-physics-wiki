#!/usr/bin/env python3
"""batch_person_rebuild.py — 重建所有人物页面（修复引文格式 + 处理重名消歧）。

用法:
    python3 wiki/scripts/batch_person_rebuild.py [--dry-run]

功能:
    1. 解析人名表，识别重名冲突，对冲突人名生成含名+姓的全中文名
    2. 用 blockquote 格式重写所有人物页面的原文引用：
           > 完整句子
           >
           > （NNN-PPP）
    3. 冲突组：创建全名页面（如 曼纽尔·布卢姆.md）+ 用消歧页替换旧的姓名页
"""
from __future__ import annotations
import argparse, os, re, subprocess, sys
from pathlib import Path
from collections import defaultdict
from page_utils import get_wiki_root, get_pages, get_public

_MEMEX = Path(__file__).resolve().parents[2]
WIKI_ROOT = get_wiki_root()
PAGES = get_pages(WIKI_ROOT)
EDIT  = _MEMEX / "wiki/scripts/edit_page.py"
ADD   = _MEMEX / "wiki/scripts/add_page.py"
RECRV = _MEMEX / "wiki/scripts/record_revision.py"
BREG  = _MEMEX / "wiki/scripts/build_registry.py"

# ── 全中文名映射（仅冲突组需要）────────────────────────────────────
FULL_CN_NAME: dict[str, str] = {
    # Manuel Blum / Avrim Blum / Lenore Blum
    "018-063": "曼纽尔·布卢姆",
    "018-064": "阿夫里姆·布卢姆",
    "018-065": "勒诺尔·布卢姆",
    # Edmund M. Clarke / Jim Clark / Keith Clark
    "018-200": "埃德蒙·克拉克",
    "018-201": "吉姆·克拉克",
    "018-202": "基思·克拉克",
    # Abraham Robinson / George Robinson / John Alan Robinson
    "018-245": "亚伯拉罕·罗宾逊",
    "018-246": "乔治·罗宾逊",
    "018-247": "约翰·艾伦·罗宾逊",
    # Edward Teller / Richard Taylor / Robert Taylor
    "018-363": "爱德华·泰勒",
    "018-364": "理查德·泰勒",
    "018-365": "罗伯特·泰勒",
    # David S. Johnson / Neville Johnson / William Ernest Johnson
    "018-427": "大卫·约翰逊",
    "018-428": "内维尔·约翰逊",
    "018-429": "威廉·约翰逊",
    # Hubert Dreyfus / Stuart Dreyfus
    "018-077": "休伯特·德雷弗斯",
    "018-078": "斯图尔特·德雷弗斯",
    # Irving John Good / Jack Good
    "018-125": "欧文·古德",
    "018-126": "杰克·古德",
    # Andrew Hodges / Wilfrid Hodges
    "018-165": "安德鲁·霍奇斯",
    "018-166": "威尔弗里德·霍奇斯",
    # Bertrand Russell / Stuart Russell
    "018-251": "伯特兰·罗素",
    "018-252": "斯图尔特·罗素",
    # Judith Newman / Max Newman
    "018-295": "朱迪思·纽曼",
    "018-296": "麦克斯·纽曼",
    # Joshua Tenenbaum / Marty Tenenbaum
    "018-360": "约书亚·塔南鲍姆",
    "018-361": "马蒂·塔南鲍姆",
    # David E. Shaw / Peter Shor
    "018-414": "大卫·肖",
    "018-415": "彼得·肖",
}


# ── 章节数据加载 ────────────────────────────────────────────────────

def load_chapter_segments() -> dict[str, list[tuple[str, str]]]:
    """返回 {chapter_slug: [(seg_id, body_text), ...]}"""
    chapters: dict[str, list[tuple[str, str]]] = {}
    for ch in sorted(PAGES.glob("第*章.md"),
                     key=lambda p: int(re.search(r'第(\d+)章', p.stem).group(1))):
        slug = ch.stem
        text = ch.read_text(encoding="utf-8")
        segs = re.findall(r'\[(\d{3}-\d{3})\](.*?)(?=\n\[|\n#{1,4} |\Z)', text, re.DOTALL)
        chapters[slug] = [(sid, body.strip()) for sid, body in segs]
    return chapters


# ── 句子提取 ─────────────────────────────────────────────────────────

_SENT_END = re.compile(r'[。！？]')


def extract_sentence(body: str, name: str) -> str:
    """从段落 body 中提取包含 name 的完整句子（不截断）。

    规则：
    1. 按中文句末标点（。！？）切割，保留标点，返回包含 name 的那一句。
    2. 如果整个段落只有一句话或找不到清晰的句子边界，返回整个段落（去掉多余空白）。
    """
    text = re.sub(r'\s+', ' ', body).strip()
    # 按句末标点切割，保留标点
    parts = _SENT_END.split(text)
    ends  = _SENT_END.findall(text)
    sentences = [p + (e or '') for p, e in zip(parts, ends + [''])]

    # 过滤掉空句
    sentences = [s.strip() for s in sentences if s.strip()]

    # 若只有一句（或无法切割），直接返回整段
    if len(sentences) <= 1:
        return text

    for sent in sentences:
        if name in sent:
            return sent

    # 找不到含 name 的句子，退路：返回整段
    return text


# ── 搜索出现位置 ─────────────────────────────────────────────────────

def find_occurrences(
    search_name: str,
    chapters: dict[str, list[tuple[str, str]]]
) -> list[tuple[str, str, str]]:
    """返回 [(chapter_slug, seg_id, sentence), ...]"""
    results = []
    flat_name = re.sub(r'\s+', '', search_name)
    for slug, segs in chapters.items():
        for sid, body in segs:
            if flat_name in re.sub(r'\s+', '', body):
                sent = extract_sentence(body, search_name)
                results.append((slug, sid, sent))
    return results


# ── 页面内容生成 ─────────────────────────────────────────────────────

def make_person_page(
    num: str,
    label: str,           # 页面显示名（全名或短名）
    en_name: str,
    search_name: str,     # 在原文中搜索用的中文名（通常是短名）
    occurrences: list[tuple[str, str, str]],
    is_disambig_member: bool = False,
    short_name: str = "",  # 短名（消歧时用，建立 redirect alias）
) -> str:
    aliases_list = [en_name]
    if short_name and short_name != label:
        aliases_list.insert(0, short_name)

    lines = [
        "---",
        f"id: {label}",
        "type: person",
        f"label: {label}",
        f"aliases: [{', '.join(aliases_list)}]",
        "tags: [人物]",
        'description: ""',
        f"name_list_id: 018-{num}",
        "---",
        "",
        f"## {label}",
        "",
        f"{en_name}",
        "",
        "## 原文引用",
        "",
    ]
    if occurrences:
        for slug, sid, sent in occurrences:
            # 确保句子末尾有句号再附上 PN
            sent_strip = sent.rstrip()
            lines += [
                f"> {sent_strip}（{sid}）",
                "",
            ]
    else:
        lines.append("（原文中未找到此人名的直接引用）")
        lines.append("")
    return "\n".join(lines)


def make_disambig_page(short_name: str, members: list[tuple[str, str, str]]) -> str:
    """生成消歧页：列出所有同名人物。members = [(full_cn_name, en_name, num), ...]"""
    lines = [
        "---",
        f"id: {short_name}",
        "type: person",
        f"label: {short_name}（消歧）",
        f"aliases: []",
        "tags: [人物, 消歧]",
        f'description: "同名消歧：{short_name}"',
        "---",
        "",
        f"## {short_name}",
        "",
        f"以下人物的中文译名均为「{short_name}」：",
        "",
    ]
    for full_cn, en, num in members:
        lines.append(f"- [[{full_cn}]]（{en}）")
    lines.append("")
    return "\n".join(lines)


# ── 写入工具 ─────────────────────────────────────────────────────────

def write_page_direct(slug: str, content: str) -> None:
    """直接写文件（批量用），之后统一重建注册表。"""
    (PAGES / f"{slug}.md").write_text(content, encoding="utf-8")


def record_rev(slug: str, summary: str) -> None:
    subprocess.run(
        [sys.executable, str(RECRV), slug,
         "--summary", summary, "--author", "butler"],
        capture_output=True, text=True, cwd=WIKI_ROOT
    )


def rebuild_registry() -> None:
    r = subprocess.run(
        [sys.executable, str(BREG), str(PAGES),
         "--out", str(get_public(WIKI_ROOT) / "pages.json"),
         "--out-lite", str(get_public(WIKI_ROOT) / "pages.lite.json")],
        capture_output=True, text=True, cwd=WIKI_ROOT
    )
    status = "✓" if r.returncode == 0 else "✗"
    print(f"  {status} pages.json 重建", file=sys.stderr)


# ── 主流程 ───────────────────────────────────────────────────────────

def parse_name_list() -> list[tuple[str, str, str]]:
    text = (PAGES / "人名对照.md").read_text(encoding="utf-8")
    results = []
    for num, raw_cn, en in re.findall(r'\[018-(\d+)\](\S+)\s+(.+?)(?=\n|\Z)', text):
        # [[全名|短名]] → 短名（冲突消歧格式）
        m = re.match(r'\[\[([^|]+)\|([^\]]+)\]\]', raw_cn.strip())
        if m:
            cn = m.group(2)   # 短名，用于冲突检测
        else:
            cn = re.sub(r'\[\[|\]\]', '', raw_cn).strip()
        results.append((num, cn, en.strip()))
    return results


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    print("加载章节段落…", file=sys.stderr)
    chapters = load_chapter_segments()

    print("解析人名表…", file=sys.stderr)
    persons = parse_name_list()

    # 找出重名冲突组
    from collections import Counter
    cn_counter: Counter = Counter(cn for _, cn, _ in persons)
    conflict_cns = {cn for cn, n in cn_counter.items() if n > 1}

    # 构建每个人的 label（全名 or 短名）
    label_map: dict[str, str] = {}   # num → final label
    for num, cn, en in persons:
        key = f"018-{num}"
        if cn in conflict_cns:
            label_map[num] = FULL_CN_NAME.get(key, cn)
        else:
            label_map[num] = cn

    # 按短名分组（消歧组）
    conflict_groups: dict[str, list[tuple[str, str, str]]] = defaultdict(list)
    for num, cn, en in persons:
        if cn in conflict_cns:
            key = f"018-{num}"
            full = FULL_CN_NAME.get(key, cn)
            conflict_groups[cn].append((full, en, num))

    written = 0
    slugs_written: list[str] = []

    # ── 1. 创建/更新消歧页 ────────────────────────────────────────────
    for short_name, members in conflict_groups.items():
        content = make_disambig_page(short_name, members)
        if args.dry_run:
            print(f"  [DISAMBIG] {short_name}.md → {[m[0] for m in members]}")
        else:
            write_page_direct(short_name, content)
            record_rev(short_name, f"消歧：{short_name}")
            slugs_written.append(short_name)
            written += 1

    # ── 2. 所有人物：创建/更新全名页面 ──────────────────────────────────
    for num, cn, en in persons:
        label = label_map[num]
        search_name = cn          # 原文中搜索用的是短名
        short_name  = cn if label != cn else ""

        occs = find_occurrences(search_name, chapters)

        content = make_person_page(
            num=num,
            label=label,
            en_name=en,
            search_name=search_name,
            occurrences=occs,
            is_disambig_member=(cn in conflict_cns),
            short_name=short_name,
        )

        if args.dry_run:
            print(f"  {'[NEW]' if not (PAGES/f'{label}.md').exists() else '[UPD]'}"
                  f" {label}.md  ({len(occs)} 引用)")
        else:
            write_page_direct(label, content)
            record_rev(label, f"重建引文: {label}")
            slugs_written.append(label)
            written += 1
            if written % 50 == 0:
                print(f"  已处理 {written}…", file=sys.stderr)

    if not args.dry_run:
        print("重建注册表…", file=sys.stderr)
        rebuild_registry()

    print(f"\n完成：写入 {written} 个页面", file=sys.stderr)


if __name__ == "__main__":
    main()
