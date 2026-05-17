#!/usr/bin/env python3
"""link_name_list.py — 为人名对照.md 中每个人名加上 wikilink。

规则：
  - 无冲突：[[阿比卜]] Michael Arbib
  - 有冲突（消歧）：[[伯特兰·罗素|罗素]] Bertrand Russell
"""
from __future__ import annotations
import os, re, subprocess, sys
from pathlib import Path
from collections import Counter
from page_utils import get_wiki_root, get_pages

_MEMEX = Path(__file__).resolve().parents[2]
WIKI_ROOT = get_wiki_root()
PAGES = get_pages(WIKI_ROOT)
EDIT  = _MEMEX / "wiki/scripts/edit_page.py"

# 全中文名映射（与 batch_person_rebuild.py 保持一致）
FULL_CN_NAME: dict[str, str] = {
    "018-063": "曼纽尔·布卢姆",  "018-064": "阿夫里姆·布卢姆",  "018-065": "勒诺尔·布卢姆",
    "018-200": "埃德蒙·克拉克",  "018-201": "吉姆·克拉克",       "018-202": "基思·克拉克",
    "018-245": "亚伯拉罕·罗宾逊","018-246": "乔治·罗宾逊",       "018-247": "约翰·艾伦·罗宾逊",
    "018-363": "爱德华·泰勒",    "018-364": "理查德·泰勒",       "018-365": "罗伯特·泰勒",
    "018-427": "大卫·约翰逊",    "018-428": "内维尔·约翰逊",     "018-429": "威廉·约翰逊",
    "018-077": "休伯特·德雷弗斯","018-078": "斯图尔特·德雷弗斯",
    "018-125": "欧文·古德",      "018-126": "杰克·古德",
    "018-165": "安德鲁·霍奇斯",  "018-166": "威尔弗里德·霍奇斯",
    "018-251": "伯特兰·罗素",    "018-252": "斯图尔特·罗素",
    "018-295": "朱迪思·纽曼",    "018-296": "麦克斯·纽曼",
    "018-360": "约书亚·塔南鲍姆","018-361": "马蒂·塔南鲍姆",
    "018-414": "大卫·肖",        "018-415": "彼得·肖",
}


def main() -> None:
    name_list_path = PAGES / "人名对照.md"
    text = name_list_path.read_text(encoding="utf-8")

    # 解析所有人名，确认冲突组
    pattern = r'\[018-(\d+)\](\S+)\s+(.+?)(?=\n|\Z)'
    persons = [(num, cn.strip(), en.strip()) for num, cn, en in re.findall(pattern, text)]
    cn_counter = Counter(cn for _, cn, _ in persons)
    conflict_cns = {cn for cn, n in cn_counter.items() if n > 1}

    def replace_entry(m: re.Match) -> str:
        raw_num = m.group(1)
        cn      = m.group(2).strip()
        en      = m.group(3).strip()
        key     = f"018-{raw_num}"

        if cn in conflict_cns:
            full = FULL_CN_NAME.get(key, cn)
            link = f"[[{full}|{cn}]]"
        else:
            link = f"[[{cn}]]"

        return f"[018-{raw_num}]{link} {en}"

    new_text = re.sub(pattern, replace_entry, text)

    # 用 edit_page.py 写入（含修订历史）
    tmp = Path("/tmp/wiki_namelist_linked.md")
    tmp.write_text(new_text, encoding="utf-8")
    r = subprocess.run(
        [sys.executable, str(EDIT), "人名对照", str(tmp),
         "--summary", "人名对照：为所有人名添加 wikilink",
         "--author", "butler",
         "--allow-shrink"],
        capture_output=True, text=True, cwd=ROOT
    )
    tmp.unlink(missing_ok=True)
    if r.returncode == 0:
        print("✓ 人名对照.md 已更新")
    else:
        print(f"✗ 失败: {r.stderr.strip()}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
