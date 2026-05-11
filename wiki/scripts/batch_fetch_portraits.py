#!/usr/bin/env python3
"""
batch_fetch_portraits.py — 批量寻找人物页面头像。

策略:
  1. 遍历所有 type:person 且无 image: 的页面
  2. 通过 Wikipedia API 查询英文页面的主图
  3. 下载 400px 宽度版本，注入 frontmatter
  4. 每次 API 调用间隔 0.5s 以避免限流

用法:
    python3 wiki/scripts/batch_fetch_portraits.py
    python3 wiki/scripts/batch_fetch_portraits.py --dry-run
    python3 wiki/scripts/batch_fetch_portraits.py --only 麦卡锡
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent.parent
PUBLIC = ROOT / "public"
IMGS = PUBLIC / "images"
PAGES = PUBLIC / "pages"
SOURCES_JSON = IMGS / "sources.json"
EDIT_SCRIPT = ROOT / "scripts" / "edit_page.py"

UA = "AIHistoryWiki/1.0 (batch portrait fetch; wiki project)"
WP_API = "https://en.wikipedia.org/w/api.php"
COMMONS_API = "https://commons.wikimedia.org/w/api.php"

# 已知英文名映射（优先使用）
KNOWN_EN = {
    "图灵": "Alan Turing",
    "麦卡锡": "John McCarthy",
    "明斯基": "Marvin Minsky",
    "香农": "Claude Shannon",
    "纽厄尔": "Allen Newell",
    "司马贺": "Herbert Simon",
    "费根鲍姆": "Edward Feigenbaum",
    "辛顿": "Geoffrey Hinton",
    "霍普菲尔德": "John Hopfield",
    "维纳": "Norbert Wiener",
    "哥德尔": "Kurt Gödel",
    "丘奇": "Alonzo Church",
    "冯诺伊曼": "John von Neumann",
    "麦卡洛克": "Warren McCulloch",
    "皮茨": "Walter Pitts",
    "罗森布拉特": "Frank Rosenblatt",
    "乔姆斯基": "Noam Chomsky",
    "塞尔": "John Searle",
    "德雷弗斯": "Hubert Dreyfus",
    "魏森鲍姆": "Joseph Weizenbaum",
    "米德": "Carver Mead",
    "雷纳特": "Doug Lenat",
    "王浩": "Hao Wang",
    "吴文俊": "Wu Wenjun",
    "蔡汀": "Gregory Chaitin",
    "柯尔莫哥洛夫": "Andrey Kolmogorov",
    "阿兰·罗宾逊": "Alan Robinson",
    "约翰·艾伦·罗宾逊": "John Alan Robinson",
    "利克莱德": "J. C. R. Licklider",
    "戴维斯": "Martin Davis",
    "普特南": "Hilary Putnam",
    "科瓦尔斯基": "Robert Kowalski",
    "格罗斯伯格": "Stephen Grossberg",
    "霍兰德": "John Henry Holland",
    "寇扎": "John Koza",
    "瓦连特": "Leslie Valiant",
    "贾里尼克": "Frederick Jelinek",
    "萨顿": "Richard Sutton",
    "巴托": "Andrew Barto",
    "阿比卜": "Michael Arbib",
    "赫克-尼尔森": "Robert Hecht-Nielsen",
    "伯克斯": "Arthur Burks",
    "莱德伯格": "Joshua Lederberg",
    "渕一博": "Koichi Furukawa",
    "马库恩": "William McCune",
    "弗洛雷斯": "Fernando Flores",
    "维诺格拉德": "Terry Winograd",
    "韩丁": "William Hinton",
    "寒春": "Joan Hinton",
    "罗宾逊": "Abraham Robinson",
    "亚伯拉罕·罗宾逊": "Abraham Robinson",
    "乔治·罗宾逊": "George Robinson",
    "阿诺德": "Vladimir Arnold",
    "所罗门诺夫": "Ray Solomonoff",
    "莫尔": "Edward F. Moore",
    "塞弗里奇": "Oliver Selfridge",
    "米尔纳": "Robin Milner",
    "罗切斯特": "Nathaniel Rochester",
    "詹姆斯·穆尔": "James Moore",
    "戈登·摩尔": "Gordon Moore",
    "摩尔": "Gordon Moore",
    "德谟克利特": "Democritus",
    "亚里士多德": "Aristotle",
    "柏拉图": "Plato",
    "莱布尼茨": "Gottfried Wilhelm Leibniz",
    "笛卡尔": "René Descartes",
    "斯宾诺莎": "Baruch Spinoza",
    "休谟": "David Hume",
    "康德": "Immanuel Kant",
    "弗雷格": "Gottlob Frege",
    "罗素": "Bertrand Russell",
    "伯特兰·罗素": "Bertrand Russell",
    "怀特海": "Alfred North Whitehead",
    "维特根斯坦": "Ludwig Wittgenstein",
    "卡尔纳普": "Rudolf Carnap",
    "塔尔斯基": "Alfred Tarski",
    "哥德尔": "Kurt Gödel",
    "丘奇": "Alonzo Church",
    "克里尼": "Stephen Cole Kleene",
    "波斯特": "Emil Post",
    "图灵": "Alan Turing",
    "香农": "Claude Shannon",
    "维纳": "Norbert Wiener",
    "冯·诺伊曼": "John von Neumann",
    "冯诺伊曼": "John von Neumann",
    "麦卡洛克": "Warren McCulloch",
    "皮茨": "Walter Pitts",
    "罗森布拉特": "Frank Rosenblatt",
    "明斯基": "Marvin Minsky",
    "塞弗里奇": "Oliver Selfridge",
    "所罗门诺夫": "Ray Solomonoff",
    "麦卡锡": "John McCarthy",
    "纽厄尔": "Allen Newell",
    "司马贺": "Herbert Simon",
    "费根鲍姆": "Edward Feigenbaum",
    "布坎南": "Bruce Buchanan",
    "莱德伯格": "Joshua Lederberg",
    "肖特莱福": "Edward Shortliffe",
    "温斯顿": "Patrick Winston",
    "尼尔森": "Nils Nilsson",
    "霍恩": "Alfred Horn",
    "科瓦尔斯基": "Robert Kowalski",
    "科尔梅劳尔": "Alain Colmerauer",
    "米勒": "John McCarthy",
    "纽曼": "Max Newman",
    "麦克斯·纽曼": "Max Newman",
    "朱迪思·纽曼": "Judith Newman",
    "甘迪": "Robin Gandy",
    "古德": "Irving John Good",
    "杰克·古德": "Jack Good",
    "欧文·古德": "Irving John Good",
    "戴维斯": "Martin Davis",
    "普特南": "Hilary Putnam",
    "洛夫兰": "Donald Loveland",
    "王浩": "Hao Wang",
    "吴文俊": "Wu Wenjun",
    "科恩": "Paul Cohen",
    "库克": "Stephen Cook",
    "卡普": "Richard Karp",
    "列文": "Leonid Levin",
    "瓦连特": "Leslie Valiant",
    "蔡汀": "Gregory Chaitin",
    "柯尔莫哥洛夫": "Andrey Kolmogorov",
    "阿诺德": "Vladimir Arnold",
    "索洛维": "Robert Solovay",
    "马丁-洛夫": "Per Martin-Löf",
    "莱文": "Leonid Levin",
    "赫夫曼": "David Huffman",
    "香农": "Claude Shannon",
    "费诺": "Robert Fano",
    "哈夫曼": "David Huffman",
    "里德": "Irving Reed",
    "所罗门": "Solomon Golomb",
    "希利斯": "Danny Hillis",
    "伯纳斯-李": "Tim Berners-Lee",
    "杰斐逊": "Geoffrey Jefferson",
    "利克莱德": "J. C. R. Licklider",
    "泰勒": "Robert Taylor",
    "罗伯特·泰勒": "Robert Taylor",
    "爱德华·泰勒": "Edward Teller",
    "理查德·泰勒": "Richard Taylor",
    "恩格尔巴特": "Douglas Engelbart",
    "凯": "Alan Kay",
    "艾伦·凯": "Alan Kay",
    "拉里·罗伯茨": "Lawrence Roberts",
    "温顿·瑟夫": "Vint Cerf",
    "伯纳斯-李": "Tim Berners-Lee",
    "阿帕内特": "J. C. R. Licklider",
    "维诺格拉德": "Terry Winograd",
    "弗洛雷斯": "Fernando Flores",
    "塞尔": "John Searle",
    "德雷弗斯": "Hubert Dreyfus",
    "魏森鲍姆": "Joseph Weizenbaum",
    "温斯顿": "Patrick Winston",
    "霍夫曼": "David Huffman",
    "沃森": "Thomas J. Watson",
    "托马斯·沃森": "Thomas J. Watson",
    "莫奇利": "John Mauchly",
    "埃克特": "J. Presper Eckert",
    "冯诺伊曼": "John von Neumann",
    "格罗斯": "Jonathan Grudin",
    "泰格马克": "Max Tegmark",
    "博斯特罗姆": "Nick Bostrom",
    "库兹韦尔": "Ray Kurzweil",
    "赫拉利": "Yuval Noah Harari",
    "沃兹尼亚克": "Steve Wozniak",
    "乔布斯": "Steve Jobs",
    "盖茨": "Bill Gates",
    "拉里·佩奇": "Larry Page",
    "布林": "Sergey Brin",
    "扎克伯格": "Mark Zuckerberg",
    "马斯克": "Elon Musk",
    "贝佐斯": "Jeff Bezos",
    "黄仁勋": "Jensen Huang",
    "李飞飞": "Fei-Fei Li",
    "吴恩达": "Andrew Ng",
    "杨立昆": "Yann LeCun",
    "本吉奥": "Yoshua Bengio",
    "乔丹": "Michael I. Jordan",
    "杰弗里·辛顿": "Geoffrey Hinton",
    "图灵": "Alan Turing",
    "波斯纳": "Michael Posner",
    "卡尼曼": "Daniel Kahneman",
    "特韦尔斯基": "Amos Tversky",
    "诺姆·乔姆斯基": "Noam Chomsky",
    "哥德尔": "Kurt Gödel",
    "塔尔斯基": "Alfred Tarski",
    "布尔": "George Boole",
    "德摩根": "Augustus De Morgan",
    "皮尔斯": "Charles Sanders Peirce",
    "施罗德": "Ernst Schröder",
    "洛夫莱斯": "Ada Lovelace",
    "巴贝奇": "Charles Babbage",
    "杰文斯": "William Stanley Jevons",
    "希尔伯特": "David Hilbert",
    "阿克曼": "Wilhelm Ackermann",
    "策梅洛": "Ernst Zermelo",
    "弗兰克尔": "Abraham Fraenkel",
    "诺特": "Emmy Noether",
    "康托尔": "Georg Cantor",
    "戴德金": "Richard Dedekind",
    "克罗内克": "Leopold Kronecker",
    "庞加莱": "Henri Poincaré",
    "莱布尼茨": "Gottfried Leibniz",
    "牛顿": "Isaac Newton",
    "欧拉": "Leonhard Euler",
    "高斯": "Carl Friedrich Gauss",
    "黎曼": "Bernhard Riemann",
    "伽罗瓦": "Évariste Galois",
    "阿贝尔": "Niels Henrik Abel",
    "拉格朗日": "Joseph-Louis Lagrange",
    "拉普拉斯": "Pierre-Simon Laplace",
    "傅里叶": "Joseph Fourier",
    "诺伊曼": "John von Neumann",
    "玻尔兹曼": "Ludwig Boltzmann",
    "麦克斯韦": "James Clerk Maxwell",
    "普朗克": "Max Planck",
    "爱因斯坦": "Albert Einstein",
    "海森堡": "Werner Heisenberg",
    "薛定谔": "Erwin Schrödinger",
    "狄拉克": "Paul Dirac",
    "费米": "Enrico Fermi",
    "费曼": "Richard Feynman",
    "波尔": "Niels Bohr",
    "玻姆": "David Bohm",
    "玻恩": "Max Born",
    "索卡尔": "Alan Sokal",
    "达尔文": "Charles Darwin",
    "亚里士多德": "Aristotle",
    "柏拉图": "Plato",
    "笛卡尔": "René Descartes",
    "康德": "Immanuel Kant",
    "尼采": "Friedrich Nietzsche",
    "黑格尔": "Georg Hegel",
    "叔本华": "Arthur Schopenhauer",
    "洛克": "John Locke",
    "霍布斯": "Thomas Hobbes",
    "卢梭": "Jean-Jacques Rousseau",
    "伏尔泰": "Voltaire",
    "蒙田": "Michel de Montaigne",
}


def api_get(url, params):
    params["format"] = "json"
    full_url = url + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(full_url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        return None


def get_wikipedia_image(en_name):
    """通过 Wikipedia API 获取人物页面的主图。"""
    data = api_get(WP_API, {
        "action": "query",
        "titles": en_name,
        "prop": "pageimages",
        "pithumbsize": "400",
    })
    if not data:
        return None
    for page in data.get("query", {}).get("pages", {}).values():
        thumb = page.get("thumbnail", {}).get("source")
        if thumb:
            # 从 /thumb/ 路径提取原图 URL
            # .../thumb/a/a4/Foo.jpg/400px-Foo.jpg → .../a/a4/Foo.jpg
            if "/thumb/" in thumb:
                orig = thumb.replace("/thumb/", "/")
                orig = re.sub(r"/\d+px-[^/]+$", "", orig)
                return orig
            return thumb
    return None


def add_image_to_page(page_file, img_rel):
    text = page_file.read_text(encoding="utf-8")
    if re.search(r"^image:", text, re.MULTILINE):
        return "has_image"
    new_text = re.sub(
        r"(^---\s*\n(?:.*\n)*?)(^---)",
        lambda m: m.group(1) + f"image: {img_rel}\n" + m.group(2),
        text, count=1, flags=re.MULTILINE
    )
    if new_text != text:
        page_file.write_text(new_text, encoding="utf-8")
        return "updated"
    return "failed"


def save_source(file_name, source_url, license_str, description):
    sources = []
    if SOURCES_JSON.exists():
        sources = json.loads(SOURCES_JSON.read_text(encoding="utf-8"))
    existing = {s["file"] for s in sources}
    if file_name not in existing:
        sources.append({
            "file": file_name,
            "source": source_url,
            "license": license_str,
            "description": description,
        })
        SOURCES_JSON.write_text(
            json.dumps(sources, ensure_ascii=False, indent=2), encoding="utf-8"
        )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--only", help="只处理指定 slug")
    ap.add_argument("--delay", type=float, default=0.8, help="每次 API 间隔（秒）")
    args = ap.parse_args()

    # 收集需要处理的页面
    candidates = []
    for fname in sorted(os.listdir(PAGES)):
        if not fname.endswith(".md"):
            continue
        fpath = PAGES / fname
        content = fpath.read_text(encoding="utf-8")
        if not re.search(r"^type: person$", content, re.MULTILINE):
            continue
        if re.search(r"^image:", content, re.MULTILINE):
            continue

        pid = slug = fname[:-3]
        # 跳过年份页面和消歧页面
        if re.match(r'^\d+年', slug) or '消歧' in content:
            continue

        label = pid
        aliases = []
        for m in re.finditer(r"^(id|label|aliases):\s*(.+)$", content, re.MULTILINE):
            k, v = m.group(1), m.group(2).strip().strip("'\"")
            if k == "label":
                label = v
            elif k == "id":
                pid = v
            elif k == "aliases":
                # [Foo, Bar, ...]
                alias_text = m.group(2).strip()
                if alias_text.startswith('['):
                    alias_text = alias_text.strip('[]')
                    for a in re.split(r',\s*', alias_text):
                        a = a.strip().strip('"\'')
                        if a:
                            aliases.append(a)

        candidates.append((slug, pid, label, aliases))

    if args.only:
        candidates = [c for c in candidates if c[0] == args.only or c[1] == args.only]
        if not candidates:
            print(f"未找到: {args.only}")
            sys.exit(1)

    print(f"需处理: {len(candidates)} 个人物")
    if args.dry_run:
        print("（dry-run 模式）")

    # 统计
    stats = {"found": 0, "downloaded": 0, "updated": 0, "skipped": 0, "failed": 0}

    for i, (slug, pid, label, aliases) in enumerate(candidates):
        # 从 KNOWN_EN 或 aliases 中找英文名
        en_name = KNOWN_EN.get(label) or KNOWN_EN.get(slug) or ""
        if not en_name:
            # 遍历 aliases，找纯 ASCII 的（英文名）
            for a in aliases:
                if a and all(ord(c) < 128 for c in a):
                    en_name = a
                    break
        if not en_name:
            stats["skipped"] += 1
            if i < 20:
                print(f"  [{i+1}/{len(candidates)}] {label} — 跳过（无英文名）")
            continue

        sys.stdout.write(f"  [{i+1}/{len(candidates)}] {label} → {en_name} ... ")
        sys.stdout.flush()

        # 1. 查 Wikipedia
        img_url = get_wikipedia_image(en_name)
        if not img_url:
            print("✗ 无 Wikipedia 页面")
            stats["skipped"] += 1
            time.sleep(args.delay)
            continue

        # 2. 下载
        ext = os.path.splitext(img_url.split("/")[-1])[0]
        # 从 URL 判断扩展名
        url_path = urllib.parse.urlparse(img_url).path
        _, ext = os.path.splitext(url_path)
        if not ext or ext.lower() not in (".jpg", ".jpeg", ".png", ".gif", ".svg"):
            ext = ".jpg"

        file_name = f"{slug}{ext}"
        dest_path = IMGS / file_name
        img_rel = f"images/{file_name}"

        if dest_path.exists():
            print(f"已存在", end="")
            stats["found"] += 1
        elif not args.dry_run:
            req = urllib.request.Request(img_url, headers={"User-Agent": UA})
            try:
                with urllib.request.urlopen(req, timeout=30) as resp:
                    data = resp.read()
                if len(data) < 1024:
                    print("✗ 文件太小")
                    stats["failed"] += 1
                    time.sleep(args.delay)
                    continue
                dest_path.write_bytes(data)
                print(f"✓ ({len(data)//1024}KB)", end="")
                stats["downloaded"] += 1
                save_source(file_name, f"https://en.wikipedia.org/wiki/{urllib.parse.quote(en_name.replace(' ', '_'))}",
                           "Wikipedia / fair use", f"{en_name} ({label})，来自 Wikipedia")
            except Exception as e:
                print(f"✗ {e}", end="")
                stats["failed"] += 1
                time.sleep(args.delay)
                continue
        else:
            print(f"[dry-run] {img_url}", end="")

        # 3. 注入 frontmatter
        if args.dry_run:
            print()
        else:
            status = add_image_to_page(PAGES / f"{slug}.md", img_rel)
            if status == "updated":
                print(" → image 已注入")
                stats["updated"] += 1
            elif status == "has_image":
                print(" → 已有 image（跳过）")
            else:
                print(" → frontmatter 注入失败")
                stats["failed"] += 1

        time.sleep(args.delay)

    # 报告
    print(f"\n{'='*50}")
    print(f"结果: 找到 {stats['found']+stats['downloaded']}, "
          f"新下载 {stats['downloaded']}, "
          f"注入 {stats['updated']}, "
          f"跳过 {stats['skipped']}, "
          f"失败 {stats['failed']}")
    if not args.dry_run and stats["updated"] > 0:
        print(f"\n运行以下命令重建注册表:")
        print(f"  python3 wiki/scripts/build_registry.py wiki/public/pages --out wiki/public/pages.json --out-lite wiki/public/pages.lite.json")
        print(f"  python3 wiki/scripts/build_backlinks.py")


if __name__ == "__main__":
    main()
