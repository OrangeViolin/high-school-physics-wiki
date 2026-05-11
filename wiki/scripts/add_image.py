#!/usr/bin/env python3
"""
add_image.py — 为 Wiki 页面搜索并下载主图像，自动注入 frontmatter。

用法:
    python3 wiki/scripts/add_image.py <slug>
    python3 wiki/scripts/add_image.py <slug> --dry-run
    python3 wiki/scripts/add_image.py <slug> --search "自定义搜索词"

工作流:
    1. 读取页面 label/type
    2. 搜索 Wikimedia Commons (人物肖像优先)
    3. 下载最佳结果 (400px 宽度，保留授权信息)
    4. 注入 image: images/ 到 frontmatter
    5. 记录来源到 images/sources.json

依赖: Python 标准库 (无需额外安装)
"""
import argparse
import json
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

COMMONS_API = "https://commons.wikimedia.org/w/api.php"
WIKIPEDIA_API = "https://en.wikipedia.org/w/api.php"
UA = "AIHistoryWiki/1.0 (image fetch; wiki project)"


# ── API 工具 ──────────────────────────────────────────────────────────────────

def api_get(params):
    params["format"] = "json"
    url = COMMONS_API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        print(f"  [error] API: {e}", file=sys.stderr)
        return None


def wikipedia_page_image(en_name):
    """通过 Wikipedia API 获取人物页面的主图（最可靠）。"""
    if not en_name:
        return None
    params = {
        "action": "query",
        "titles": en_name,
        "prop": "pageimages",
        "pithumbsize": "600",
        "format": "json",
    }
    data = api_get_wp(params)
    if not data:
        return None
    for page in data.get("query", {}).get("pages", {}).values():
        thumbnail = page.get("thumbnail", {})
        source = thumbnail.get("source")
        if source:
            return source
        # no thumbnail → try image prop
        pageimage = page.get("pageimage")
        if pageimage:
            return f"https://en.wikipedia.org/wiki/File:{urllib.parse.quote(pageimage.replace(' ', '_'))}"
    return None


def api_get_wp(params):
    url = WIKIPEDIA_API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        print(f"  [error] Wikipedia API: {e}", file=sys.stderr)
        return None


def search_commons(query, limit=10):
    data = api_get({
        "action": "query",
        "list": "search",
        "srsearch": query,
        "srnamespace": "6",
        "srlimit": str(limit),
    })
    if not data:
        return []
    return data.get("query", {}).get("search", [])


def get_image_info(title, width=400):
    data = api_get({
        "action": "query",
        "titles": title,
        "prop": "imageinfo",
        "iiprop": "url|size|extmetadata|mime",
        "iiurlwidth": str(width),
    })
    if not data:
        return None
    for page in data.get("query", {}).get("pages", {}).values():
        infos = page.get("imageinfo", [])
        if infos:
            return infos[0]
    return None


# ── 过滤与排序 ────────────────────────────────────────────────────────────────

BAD_KEYWORDS = [
    "coin", "seal", "ruins", "temple", "tomb", "inscription",
    "landscape", "flag", "map", "diagram", "graph", "chart",
    "screenshot", "poster", "stamp", "weapon", "armor",
]


def is_portrait(title, info):
    t = title.lower()
    for kw in BAD_KEYWORDS:
        if kw in t:
            return False
    if not any(t.endswith(ext) for ext in [".jpg", ".jpeg", ".png", ".gif"]):
        return False
    w = info.get("width", 0) or 0
    h = info.get("height", 0) or 0
    if w < 100 or h < 100:
        return False
    return True


def get_license(info):
    meta = info.get("extmetadata", {})
    lic = meta.get("LicenseShortName", {}).get("value", "")
    if not lic:
        lic = meta.get("License", {}).get("value", "unknown")
    lic_url = meta.get("LicenseUrl", {}).get("value", "")
    return lic, lic_url


def get_description(info):
    meta = info.get("extmetadata", {})
    desc = meta.get("ImageDescription", {}).get("value", "")
    desc = re.sub(r"<[^>]+>", "", desc).strip()
    return desc[:300] if desc else ""


# ── 搜索策略 ──────────────────────────────────────────────────────────────────

# 已知 AI 历史人物的英文名（Commons 搜索用英文更准确）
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
    "图灵": "Alan Turing",
    "申农": "Claude Shannon",
    "冯诺伊曼": "John von Neumann",
    "麦卡洛克": "Warren McCulloch",
    "皮茨": "Walter Pitts",
    "罗森布拉特": "Frank Rosenblatt",
    "明斯基": "Marvin Minsky",
    "乔姆斯基": "Noam Chomsky",
    "塞尔": "John Searle",
    "德雷弗斯": "Hubert Dreyfus",
    "魏森鲍姆": "Joseph Weizenbaum",
    "米德": "Carver Mead",
    "辛顿": "Geoffrey Hinton",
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
}


def build_queries(label, page_type="person"):
    en_name = KNOWN_EN.get(label, "")
    if page_type == "person":
        queries = []
        if en_name:
            queries = [
                f'"{en_name}" portrait photograph',
                f'"{en_name}" portrait',
                f'"{en_name}" photo',
                f'{en_name} scientist portrait',
            ]
        else:
            queries = [
                f"{label} portrait photograph",
                f"{label} portrait",
                f"{label} photo",
            ]
        # 如果 label 和 en_name 不同，追加英文+中文混合查询
        if en_name and en_name != label:
            queries.append(f"{en_name} {label} portrait")
        return queries
    else:
        base = en_name or label
        return [f"{base} illustration", f"{base}"]


def find_best_image(queries):
    candidates = []
    for query in queries:
        print(f"  [search] {query}", file=sys.stderr)
        results = search_commons(query, limit=10)
        for r in results:
            title = r["title"]
            info = get_image_info(title)
            if not info or not is_portrait(title, info):
                continue
            lic, lic_url = get_license(info)
            is_free = any(kw in lic.lower() for kw in
                          ["pd", "public domain", "cc0", "cc-by", "cc by", "cc-by"])
            candidates.append({
                "title": title,
                "thumb_url": info.get("thumburl", info.get("url", "")),
                "full_url": info.get("url", ""),
                "width": info.get("width", 0),
                "height": info.get("height", 0),
                "mime": info.get("mime", ""),
                "license": lic,
                "license_url": lic_url,
                "is_free": is_free,
                "description": get_description(info),
                "commons_page": "https://commons.wikimedia.org/wiki/"
                                + urllib.parse.quote(title.replace(" ", "_")),
            })
            time.sleep(0.25)
        if candidates:
            break
        time.sleep(0.5)

    if not candidates:
        return None
    # 优先自由授权 → 大尺寸
    candidates.sort(key=lambda x: (not x["is_free"], -(x["width"] * x["height"])))
    return candidates[0]


# ── 下载与本地保存 ────────────────────────────────────────────────────────────

def download_image(url, dest_path):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = resp.read()
        if len(data) < 1024:
            return False
        dest_path.write_bytes(data)
        return True
    except Exception as e:
        print(f"  [error] download: {e}", file=sys.stderr)
        return False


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


# ── Frontmatter 更新 ──────────────────────────────────────────────────────────

def add_image_to_frontmatter(page_file, img_rel):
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


# ── 主流程 ────────────────────────────────────────────────────────────────────

def main():
    ap = argparse.ArgumentParser(
        description="为 Wiki 页面搜索、下载图像并注入 frontmatter")
    ap.add_argument("slug", help="页面 slug（如 图灵）")
    ap.add_argument("--search", help="自定义搜索词（默认根据 label 自动生成）")
    ap.add_argument("--dry-run", action="store_true", help="仅搜索不下载")
    ap.add_argument("--dev", action="store_true", help="添加到 dev wiki 而非 public")
    args = ap.parse_args()

    slug = args.slug
    pages_dir = PAGES
    imgs_dir = IMGS

    # 读取页面信息
    page_file = pages_dir / f"{slug}.md"
    if not page_file.exists():
        print(f"✗ 页面不存在: {page_file}")
        sys.exit(1)

    text = page_file.read_text(encoding="utf-8")
    fm = re.match(r"^---\n(.*?)\n---", text, re.DOTALL)
    if not fm:
        print(f"✗ 无法解析 frontmatter: {page_file}")
        sys.exit(1)

    fm_text = fm.group(1)
    label = slug
    page_type = "person"
    for m in re.finditer(r"^(label|type):\s*(.+)$", fm_text, re.MULTILINE):
        k, v = m.group(1), m.group(2).strip().strip('"\'')
        if k == "label":
            label = v
        elif k == "type":
            page_type = v

    existing_img = None
    for m in re.finditer(r"^image:\s*(.+)$", fm_text, re.MULTILINE):
        existing_img = m.group(1).strip()
        break

    print(f"页面: {slug} (label={label}, type={page_type})")
    if existing_img:
        print(f"✓ 已有主图像: {existing_img}")
        sys.exit(0)

    # 搜索 — 优先 Wikipedia（已知英文名）
    en_name = KNOWN_EN.get(label, "")
    best = None
    wikipedia_url = None

    if en_name and not args.search:
        print(f"  [wiki] 查询 Wikipedia: {en_name}")
        wp_url = wikipedia_page_image(en_name)
        if wp_url:
            # Wikipedia thumbnail → 下载直链
            wikipedia_url = wp_url
            best = {
                "title": f"Wikipedia: {en_name}",
                "thumb_url": wp_url,
                "full_url": wp_url,
                "width": 600,
                "height": 600,
                "mime": "image/jpeg",
                "license": "fair use / Wikipedia",
                "license_url": "",
                "is_free": True,
                "description": f"{en_name} ({label})，来自 Wikipedia",
                "commons_page": f"https://en.wikipedia.org/wiki/{urllib.parse.quote(en_name.replace(' ', '_'))}",
            }
            print(f"  ✓ Wikipedia 主图: {wp_url}")

    if not best:
        queries = [args.search] if args.search else build_queries(label, page_type)
        print(f"搜索: {queries[0]}")
        best = find_best_image(queries)

    if not best:
        print(f"✗ 未找到合适的 {label} 图像")
        sys.exit(1)

    if not wikipedia_url:
        print(f"  候选: {best['title']}")
        print(f"  授权: {best['license']} ({'自由' if best['is_free'] else '需确认'})")
        print(f"  尺寸: {best['width']}x{best['height']}")
        print(f"  来源: {best['commons_page']}")

    # 确定扩展名
    ext = Path(best["title"].split(":")[-1]).suffix or ".jpg"
    file_name = f"{slug}{ext}"
    dest_path = imgs_dir / file_name
    img_rel = f"images/{file_name}"

    # 下载
    if dest_path.exists():
        print(f"  ✓ 文件已存在: {file_name}")
    elif args.dry_run:
        print(f"  [dry-run] 将下载 → {file_name}")
    else:
        url = best["thumb_url"] or best["full_url"]
        if not url:
            print("✗ 无下载 URL")
            sys.exit(1)
        print(f"  下载: {url}")
        ok = download_image(url, dest_path)
        if not ok:
            print("✗ 下载失败")
            sys.exit(1)
        print(f"  ✓ 已保存: {file_name} ({dest_path.stat().st_size // 1024}KB)")
        save_source(file_name, best["commons_page"], best["license"],
                    best.get("description", "") or best["title"])

    if args.dry_run:
        result = {"image": img_rel, "source": best["commons_page"],
                  "license": best["license"]}
        print(json.dumps(result, ensure_ascii=False))
        sys.exit(0)

    # 注入 frontmatter
    status = add_image_to_frontmatter(page_file, img_rel)
    if status == "has_image":
        print(f"  [skip] 已有 image 字段")
    elif status == "updated":
        print(f"  ✓ 已注入 image: {img_rel}")
    else:
        print(f"  ✗ frontmatter 注入失败")
        sys.exit(1)

    print(f"\n完成: http://localhost:1956/#{urllib.parse.quote(slug)}")


if __name__ == "__main__":
    main()
