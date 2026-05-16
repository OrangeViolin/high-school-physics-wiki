#!/usr/bin/env python3
"""
affiliation_infer.py — 从现有数据推断参考文献的 affiliation

数据源：
1. 已知从属关系的人物→机构映射（从 person pages 加载）
2. BibTeX publisher → 已知机构映射
3. BibTeX school/institution 字段
4. 内容描述中的机构关键词
5. 时间感知：对于跨机构研究者，根据发表年份选择正确机构

用法：
  python3 wiki/scripts/affiliation_infer.py           # 推断并输出按机构分类的结果
  python3 wiki/scripts/affiliation_infer.py --apply   # 直接写入 frontmatter
  python3 wiki/scripts/affiliation_infer.py --report  # 仅输出统计报告
  python3 wiki/scripts/affiliation_infer.py --batch N # 只处理前N篇（测试用）
"""
from __future__ import annotations
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGES_DIR = ROOT / "site" / "wiki" / "pages"

# ── 出版商 → 机构映射（仅限明确指向的） ──
PUBLISHER_MAP: dict[str, str] = {
    "MIT Press": "MIT",
    "Cambridge University Press": "剑桥大学",
    "Oxford University Press": "牛津大学",
    "Princeton University Press": "普林斯顿大学",
    "Stanford University Press": "斯坦福大学",
    "Harvard University Press": "哈佛大学",
    "University of Chicago Press": "芝加哥大学",
    "Yale University Press": "耶鲁大学",
    "Columbia University Press": "哥伦比亚大学",
    "Johns Hopkins University Press": "约翰斯·霍普金斯大学",
    "Cornell University Press": "康奈尔大学",
    "University of Pennsylvania Press": "宾夕法尼亚大学",
    "Duke University Press": "杜克大学",
    "University of Toronto Press": "多伦多大学",
    "National Academies Press": "美国国家科学院",
}

# ── 机构别名映射（不同名称指向同一个组织页面）──
ORG_ALIASES: dict[str, str] = {
    # 贝尔实验室
    "贝尔实验室": "贝尔实验室",
    "Bell Labs": "贝尔实验室",
    "Bell Laboratories": "贝尔实验室",
    "Bell Telephone Laboratories": "贝尔实验室",
    # MIT
    "MIT": "MIT",
    "Massachusetts Institute of Technology": "MIT",
    # 谷歌
    "谷歌": "谷歌",
    "Google": "谷歌",
    "Google DeepMind": "DeepMind",  # DeepMind 有独立页面
    # 微软
    "微软": "微软",
    "Microsoft": "微软",
    "Microsoft Research": "微软研究院",
    # IBM
    "IBM": "IBM",
    "International Business Machines": "IBM",
    "IBM Research": "IBM",
    "IBM T.J. Watson Research Center": "IBM",
    # CMU
    "卡内基-梅隆大学": "卡内基-梅隆大学",
    "Carnegie Mellon University": "卡内基-梅隆大学",
    "Carnegie-Mellon University": "卡内基-梅隆大学",
    "CMU": "卡内基-梅隆大学",
    # Stanford
    "斯坦福大学": "斯坦福大学",
    "Stanford University": "斯坦福大学",
    "Stanford": "斯坦福大学",
    # 加州大学伯克利分校
    "加州大学伯克利分校": "uc-berkeley",
    "UC Berkeley": "uc-berkeley",
    "University of California, Berkeley": "uc-berkeley",
    "Berkeley": "uc-berkeley",
    # 其他
    "SRI": "sri-international",
    "SRI International": "sri-international",
    "兰德公司": "兰德公司",
    "RAND Corporation": "兰德公司",
    "DeepMind": "DeepMind",
    "OpenAI": "OpenAI",
    "NVIDIA": "NVIDIA",
    "Intel": "Intel",
    "Xerox PARC": "施乐帕克研究中心",
    "PARC": "施乐帕克研究中心",
}

# ── 按时间线的人物机构映射（(名称模式, 截止年份, 机构)）──
# 用于处理跨机构研究者
TIME_AWARE_AUTHORS: list[tuple[re.Pattern, int, str, str]] = [
    # 辛顿：多伦多大学 → 2013 → 谷歌
    (re.compile(r"(辛顿|Hinton|Geoffrey Hinton|G\.?\s*Hinton)"), 2013, "多伦多大学", ""),
    (re.compile(r"(辛顿|Hinton|Geoffrey Hinton|G\.?\s*Hinton)"), 9999, "谷歌", ""),
    # 麦卡锡：MIT → 1962 → 斯坦福
    (re.compile(r"(麦卡锡|McCarthy|John McCarthy)"), 1962, "MIT", ""),
    (re.compile(r"(麦卡锡|McCarthy|John McCarthy)"), 9999, "斯坦福大学", ""),
    # 杨立昆：贝尔实验室 → 2003 → NYU
    (re.compile(r"(杨立昆|LeCun|Yann LeCun|Y\.?\s*LeCun)"), 2003, "贝尔实验室", ""),
    (re.compile(r"(杨立昆|LeCun|Yann LeCun|Y\.?\s*LeCun)"), 9999, "纽约大学", ""),
    # 乔姆斯基：MIT → 2017 → 亚利桑那大学
    (re.compile(r"(乔姆斯基|Chomsky|Noam Chomsky)"), 2017, "MIT", ""),
    (re.compile(r"(乔姆斯基|Chomsky|Noam Chomsky)"), 9999, "亚利桑那大学", ""),
    # 本吉奥：MIT → CIFAR → 蒙特利尔大学
    (re.compile(r"(本吉奥|Bengio|Yoshua Bengio|Y\.?\s*Bengio)"), 1998, "MIT", ""),  # 不确定精确年份
    (re.compile(r"(本吉奥|Bengio|Yoshua Bengio|Y\.?\s*Bengio)"), 9999, "蒙特利尔大学", ""),
]


def load_person_affiliations() -> dict[str, str]:
    """从 person pages 加载人名→所属机构映射"""
    mapping: dict[str, str] = {}
    for md_file in PAGES_DIR.rglob("*.md"):
        text = md_file.read_text(encoding="utf-8")
        m = re.search(r"^type:\s*(.*)", text, re.MULTILINE)
        if not m or m.group(1).strip() != "person":
            continue
        m_label = re.search(r"^label:\s*(.*)", text, re.MULTILINE)
        m_affil = re.search(r"^affiliation:\s*(.*)", text, re.MULTILINE)
        m_aliases = re.search(r"^aliases:\s*\[(.*)\]", text, re.DOTALL)
        m_id = re.search(r"^id:\s*(.*)", text, re.MULTILINE)
        if not m_affil:
            continue
        affil = m_affil.group(1).strip().strip('"').strip("'")
        if not affil:
            continue
        names = []
        if m_label:
            names.append(m_label.group(1).strip().strip('"').strip("'"))
        if m_aliases:
            parts = m_aliases.group(1).split(",")
            for p in parts:
                n = p.strip().strip('"').strip("'")
                if n:
                    names.append(n)
        if m_id:
            names.append(m_id.group(1).strip())
        for name in names:
            if name and len(name) > 1 and name not in mapping:
                mapping[name] = affil
    return mapping


def extract_bibtex_field(bib: str, field: str) -> str | None:
    m = re.search(rf"{field}\s*=\s*{{(.*?)}}", bib, re.DOTALL)
    if m:
        return m.group(1).strip()
    return None


def get_frontmatter_field(text: str, field: str) -> str | None:
    m = re.search(rf"^{field}:\s*(.*)", text, re.MULTILINE)
    if m:
        return m.group(1).strip().strip('"').strip("'")
    return None


def determine_affiliation(filepath: Path, person_mapping: dict[str, str]) -> str | None:
    text = filepath.read_text(encoding="utf-8")

    desc = get_frontmatter_field(text, "description") or ""
    label = get_frontmatter_field(text, "label") or ""
    year_str = get_frontmatter_field(text, "year") or ""
    year = 0
    try:
        year = int(year_str)
    except ValueError:
        pass

    # Extract BibTeX block
    bib_m = re.search(r"```bibtex\n(.*?)```", text, re.DOTALL)
    bib_text = bib_m.group(1) if bib_m else ""

    content_for_search = desc + " " + label

    # ── Strategy 1: BibTeX school field (thesis) ──
    if bib_text:
        school = extract_bibtex_field(bib_text, "school")
        if school:
            school_clean = re.sub(r"[{}]", "", school).strip()
            school_map = {
                "Princeton": "普林斯顿大学",
                "Harvard": "哈佛大学",
                "Stanford": "斯坦福大学",
                "MIT": "MIT",
                "Carnegie Mellon": "卡内基-梅隆大学",
                "University of Cambridge": "剑桥大学",
                "UC Berkeley": "uc-berkeley",
            }
            for key, val in school_map.items():
                if key.lower() in school_clean.lower():
                    return val

    # ── Strategy 2: BibTeX institution field ──
    if bib_text:
        inst = extract_bibtex_field(bib_text, "institution")
        if inst:
            inst_clean = re.sub(r"[{}]", "", inst).strip()
            for org_key, org_val in ORG_ALIASES.items():
                if org_key.lower() in inst_clean.lower():
                    return org_val

    # ── Strategy 3: 时间感知的作者匹配 ──
    if year > 0:
        for pattern, cutoff, org, _ in TIME_AWARE_AUTHORS:
            if pattern.search(content_for_search):
                if year <= cutoff:
                    return org
    # Fallback: 无年份或匹配不到时间段的
    for pattern, _, org, _ in TIME_AWARE_AUTHORS:
        if pattern.search(content_for_search):
            # 检查是否有默认
            pass  # 继续后面的策略

    # ── Strategy 4: Publisher mapping ──
    if bib_text:
        publisher = extract_bibtex_field(bib_text, "publisher")
        if publisher:
            pub_clean = re.sub(r"[{}]", "", publisher).strip()
            for pub_key, org in PUBLISHER_MAP.items():
                if pub_key.lower() in pub_clean.lower() and org:
                    return org

    # ── Strategy 5: 机构关键词匹配 ──
    # 先从最具体的匹配
    for keyword, org in sorted(ORG_ALIASES.items(), key=lambda x: -len(x[0])):
        if keyword in content_for_search:
            return org

    # ── Strategy 6: 人物→机构映射 ──
    # 之后再用从 person pages 加载的映射
    for name, affil in person_mapping.items():
        if len(name) >= 2 and name in content_for_search:
            return affil

    return None


def get_ref_id(filepath: Path) -> str:
    text = filepath.read_text(encoding="utf-8")
    return get_frontmatter_field(text, "id") or filepath.stem


def main():
    apply = "--apply" in sys.argv
    report = "--report" in sys.argv
    batch = None
    for arg in sys.argv:
        if arg.startswith("--batch="):
            batch = int(arg.split("=")[1])

    print("加载人物→机构映射...")
    person_mapping = load_person_affiliations()
    print(f"  加载了 {len(person_mapping)} 个人名映射")

    results: list[tuple[str, str | None, str]] = []

    for md_file in sorted(PAGES_DIR.rglob("*.md")):
        text = md_file.read_text(encoding="utf-8")
        m = re.search(r"^type:\s*(.*)", text, re.MULTILINE)
        if not m or m.group(1).strip() != "reference":
            continue

        ref_id = get_ref_id(md_file)

        if re.search(r"^affiliation:", text, re.MULTILINE):
            continue

        affil = determine_affiliation(md_file, person_mapping)
        results.append((ref_id, affil, md_file.name))

    # Filter by batch if specified
    if batch:
        results = results[:batch]

    # Stats
    inferred = sum(1 for _, a, _ in results if a)
    total = len(results)
    print(f"\n=== 统计 ===")
    print(f"可推断: {inferred}/{total} ({inferred*100//total}%)")
    print(f"待确定: {total - inferred}/{total}")

    if report or (not apply):
        print(f"\n--- 推断结果（按机构分类） ---")
        from collections import defaultdict
        affil_counts: dict[str, list[str]] = defaultdict(list)
        for ref_id, affil, fname in results:
            if affil:
                affil_counts[affil].append((ref_id, fname))
        for org in sorted(affil_counts):
            refs = affil_counts[org]
            print(f"\n{org} ({len(refs)}):")
            for ref_id, fname in refs[:15]:
                fp = PAGES_DIR / fname
                tp = fp.read_text(encoding="utf-8")
                lbl = get_frontmatter_field(tp, "label") or ref_id
                print(f"    {fname}: {lbl[:55]}")
            if len(refs) > 15:
                print(f"    ... 还有 {len(refs) - 15} 篇")
        return

    if apply:
        print(f"\n--- 写入 frontmatter ---")
        count = 0
        for md_file in sorted(PAGES_DIR.rglob("*.md")):
            text = md_file.read_text(encoding="utf-8")
            m = re.search(r"^type:\s*(.*)", text, re.MULTILINE)
            if not m or m.group(1).strip() != "reference":
                continue

            ref_id = get_ref_id(md_file)
            if re.search(r"^affiliation:", text, re.MULTILINE):
                continue

            affil = determine_affiliation(md_file, person_mapping)
            if not affil:
                continue

            lines = text.split("\n")
            insert_pos = None
            for i, line in enumerate(lines):
                if line.startswith("type:"):
                    insert_pos = i + 1
                    break
            if insert_pos is None:
                continue

            lines.insert(insert_pos, f"affiliation: {affil}")
            md_file.write_text("\n".join(lines), encoding="utf-8")
            count += 1
            if count % 20 == 0:
                print(f"  ... {count}")

        print(f"\n完成: {count} 篇已写入")


if __name__ == "__main__":
    main()
