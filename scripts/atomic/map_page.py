#!/usr/bin/env python3
"""
map_page.py — 从历史地图集为 wiki 页面裁切地图

从 coords 坐标匹配地图范围注册表，裁切对应区域，
append-only 写入 frontmatter images 字段，调用 record_revision.py。

用法（从仓库根执行）：
  python3 scripts/atomic/map_page.py PAGE_ID [时代] [--write] [--crop-deg N]

本地配置（skills/atomic/local/config.md）：
  map_atlas_dir: corpus/谭图       # 地图集目录
  map_extents: references/map_extents.json  # 范围注册表路径
  map_credit: 谭其骧《中国历史地图集》     # 图片来源署名
  map_default_exclude: [东汉]              # 默认排除的时代
"""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("✗ 请先安装 Pillow: pip install Pillow", file=sys.stderr)
    sys.exit(1)

# ── 路径查找 ────────────────────────────────────────────────────────────────

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
if not (REPO_ROOT / "wiki").is_dir():
    for c in [Path.cwd(), Path.cwd().parent]:
        if (c / "wiki").is_dir():
            REPO_ROOT = c
            break

PAGES_DIR = REPO_ROOT / "wiki" / "public" / "pages"
OUT_DIR   = REPO_ROOT / "wiki" / "public" / "images"

# ── Local 配置 ──────────────────────────────────────────────────────────────

LOCAL_CONFIG = REPO_ROOT / "skills" / "atomic" / "local" / "config.md"

def _read_config() -> dict:
    cfg: dict = {}
    if not LOCAL_CONFIG.exists():
        return cfg
    text = LOCAL_CONFIG.read_text(encoding="utf-8")
    for m in re.finditer(r"^(\w+):\s*(.+)$", text, re.MULTILINE):
        cfg[m.group(1)] = m.group(2).strip()
    return cfg

config = _read_config()

ATLAS_DIR = REPO_ROOT / config.get("map_atlas_dir", "corpus/谭图")
EXTENTS   = (Path(config.get("map_extents", "references/map_extents.json"))
             if "map_extents" in config
             else REPO_ROOT / "references" / "map_extents.json")
if not EXTENTS.is_absolute():
    EXTENTS = REPO_ROOT / EXTENTS

CREDIT_TEXT = config.get("map_credit", "")

default_exclude_raw = config.get("map_default_exclude", "东汉")
DEFAULT_EXCLUDE = set(
    s.strip() for s in default_exclude_raw.strip("[]").split(",") if s.strip()
)

# ── 默认参数 ──────────────────────────────────────────────────────────────────

DEFAULT_CROP_DEG = 3.0
DEFAULT_QUALITY  = 88
MAX_OUTPUT_WIDTH = 2000

# ── Frontmatter 解析 ──────────────────────────────────────────────────────────

def read_frontmatter(page_path: Path) -> dict:
    text = page_path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not m:
        return {}
    fm = {}
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        k, _, v = line.partition(":")
        fm[k.strip()] = v.strip().strip('"\'')
    coords_raw = fm.get("coords", "")
    m2 = re.search(r"\[([0-9.]+),\s*([0-9.]+)\]", coords_raw)
    if m2:
        fm["_coords"] = [float(m2.group(1)), float(m2.group(2))]
    return fm


def find_page(page_id: str) -> Path | None:
    direct = PAGES_DIR / f"{page_id}.md"
    if direct.exists():
        return direct
    for p in PAGES_DIR.glob("*.md"):
        if p.stem == page_id:
            return p
    return None

# ── 地图匹配 ──────────────────────────────────────────────────────────────────

def load_extents() -> list[dict]:
    return json.loads(EXTENTS.read_text(encoding="utf-8"))["maps"]


def _centrality(lon: float, lat: float, m: dict) -> float:
    lon_w, lon_e = m["lon_range"]
    lat_s, lat_n = m["lat_range"]
    cx = (lon - lon_w) / (lon_e - lon_w)
    cy = (lat - lat_s) / (lat_n - lat_s)
    dist = ((cx - 0.5) ** 2 + (cy - 0.5) ** 2) ** 0.5
    return 1.0 - dist


def maps_for_period_and_coords(
    lon: float, lat: float,
    period: str | None,
    extents: list[dict],
) -> list[dict]:
    candidates = []
    for m in extents:
        if period and period not in m["periods"]:
            continue
        lon_w, lon_e = m["lon_range"]
        lat_s, lat_n = m["lat_range"]
        if not (lon_w <= lon <= lon_e and lat_s <= lat <= lat_n):
            continue
        candidates.append(m)

    if not candidates:
        return []

    best: dict[tuple, tuple] = {}
    for m in candidates:
        key = (m["periods"][0], m["priority"])
        c = _centrality(lon, lat, m)
        if key not in best or c > best[key][0]:
            best[key] = (c, m)

    per_period: dict[str, tuple] = {}
    for (fp, pri), (_, m) in best.items():
        if fp not in per_period or pri < per_period[fp][0]:
            per_period[fp] = (pri, m)

    result = [m for _, m in per_period.values()]
    result.sort(key=lambda x: (x["periods"][0], x["priority"]))
    return result

# ── 裁切核心 ──────────────────────────────────────────────────────────────────

def crop_map(
    atlas_file: str,
    lon: float, lat: float,
    extent: dict,
    crop_deg: float,
    out_path: Path,
) -> tuple[bool, str]:
    src = ATLAS_DIR / atlas_file
    if not src.exists():
        return False, f"源文件不存在: {src}"

    img = Image.open(src)
    W, H = img.size

    cl, ct, cr, cb = extent["content"]
    cx0 = int(cl * W); cx1 = int(cr * W)
    cy0 = int(ct * H); cy1 = int(cb * H)

    lon_w, lon_e = extent["lon_range"]
    lat_s, lat_n = extent["lat_range"]
    lon_span = lon_e - lon_w
    lat_span = lat_n - lat_s

    content_px_w = cx1 - cx0
    content_px_h = cy1 - cy0

    nx = (lon - lon_w) / lon_span
    ny = (lat_n - lat) / lat_span

    px = cx0 + nx * content_px_w
    py = cy0 + ny * content_px_h

    px_per_deg_x = content_px_w / lon_span
    px_per_deg_y = content_px_h / lat_span
    half_x = crop_deg * px_per_deg_x
    half_y = crop_deg * px_per_deg_y

    left   = max(cx0, int(px - half_x))
    top    = max(cy0, int(py - half_y))
    right  = min(cx1, int(px + half_x))
    bottom = min(cy1, int(py + half_y))

    if right - left < 50 or bottom - top < 50:
        return False, f"裁切区域过小 ({right-left}×{bottom-top}px)"

    cropped = img.crop((left, top, right, bottom))

    cw2, ch2 = cropped.size
    if cw2 > MAX_OUTPUT_WIDTH:
        ratio = MAX_OUTPUT_WIDTH / cw2
        cropped = cropped.resize((MAX_OUTPUT_WIDTH, int(ch2 * ratio)), Image.LANCZOS)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    cropped.save(out_path, "JPEG", quality=DEFAULT_QUALITY, subsampling=0)
    w2, h2 = cropped.size
    return True, f"{w2}×{h2}px"

# ── 主流程 ────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="从历史地图集裁切地图")
    parser.add_argument("page_id", help="页面 ID")
    parser.add_argument("period", nargs="?", default=None,
                        help="时代；'all' = 所有匹配时代")
    parser.add_argument("--crop-deg", type=float, default=DEFAULT_CROP_DEG,
                        help=f"裁切半径度数（默认 {DEFAULT_CROP_DEG}）")
    parser.add_argument("--list-maps", action="store_true", help="只列出匹配的地图")
    parser.add_argument("--include", metavar="时代", action="append", default=[],
                        help="强制包含默认排除的时代")
    parser.add_argument("--exclude", metavar="时代", action="append", default=[],
                        help="额外排除的时代")
    parser.add_argument("--write", action="store_true",
                        help="自动写入 frontmatter + 调用 record_revision.py")
    args = parser.parse_args()

    page_path = find_page(args.page_id)
    if not page_path:
        print(f"✗ 未找到页面: {args.page_id}", file=sys.stderr)
        sys.exit(1)

    fm = read_frontmatter(page_path)
    coords = fm.get("_coords")
    if not coords:
        print(f"✗ 页面 {args.page_id} 无 coords 字段", file=sys.stderr)
        sys.exit(1)

    lon, lat = coords
    label = fm.get("label", args.page_id)
    print(f"[map] 页面: {label}  坐标: [{lon}, {lat}]")

    if not EXTENTS.exists():
        print(f"✗ 地图范围注册表不存在: {EXTENTS}", file=sys.stderr)
        sys.exit(1)

    extents = load_extents()

    period = args.period
    if period and period.lower() == "all":
        period = None

    matching = maps_for_period_and_coords(lon, lat, period, extents)

    if period is None and DEFAULT_EXCLUDE:
        exclude_set = (DEFAULT_EXCLUDE - set(args.include)) | set(args.exclude)
        if exclude_set:
            before = len(matching)
            matching = [m for m in matching if m["periods"][0] not in exclude_set]
            if before - len(matching):
                print(f"  （跳过 {before - len(matching)} 张）")

    if not matching:
        print(f"✗ 未找到覆盖 [{lon}, {lat}] 的地图", file=sys.stderr)
        sys.exit(1)

    if args.list_maps:
        print(f"\n匹配到 {len(matching)} 张地图：")
        for m in matching:
            print(f"  [{m['periods']}] {m['file']}")
        return

    results = []
    print(f"\n裁切 {len(matching)} 张地图：")
    for m in matching:
        out_period = m["periods"][0]
        out_name = f"{out_period}-{args.page_id}.jpg"
        out_path = OUT_DIR / out_name
        ok, msg = crop_map(m["file"], lon, lat, m, args.crop_deg, out_path)
        status = "✓" if ok else "✗"
        print(f"  {status} {out_name}  {msg}")
        if ok:
            results.append({
                "period": out_period,
                "file": f"images/{out_name}",
                "label": m["label"],
            })

    if not results:
        print("\n无成功裁切结果")
        sys.exit(1)

    new_entries = []
    for r in results:
        caption = (f"{r['period']}时期{label}及周边地区"
                   + (f"（{CREDIT_TEXT} {r['label']}）" if CREDIT_TEXT else ""))
        new_entries.append({"file": r["file"], "caption": caption})

    print(f"\n─── frontmatter images ───")
    print("images:")
    for e in new_entries:
        print(f"  - file: {e['file']}")
        print(f"    caption: {e['caption']}")
    if CREDIT_TEXT:
        print(f"image_credit: {CREDIT_TEXT}")
    print("──────────────────────────")

    if args.write:
        _write_frontmatter_and_record(page_path, args.page_id, new_entries, results)


def _write_frontmatter_and_record(page_path: Path, page_id: str,
                                   new_entries: list[dict],
                                   results: list[dict]) -> None:
    text = page_path.read_text(encoding="utf-8")
    m = re.match(r"^(---\n)(.*?)(\n---\n)(.*)", text, re.DOTALL)
    if not m:
        print("✗ --write: 找不到 frontmatter", file=sys.stderr)
        return

    fm_raw = m.group(2)
    body = m.group(4)
    existing_files = set(re.findall(r"^\s*-\s*file:\s*(.+)$", fm_raw, re.MULTILINE))
    to_add = [e for e in new_entries if e["file"] not in existing_files]

    if not to_add:
        print("= --write: 所有图片已存在，跳过写入")
        return

    new_yaml_lines = []
    for e in to_add:
        new_yaml_lines.append(f"  - file: {e['file']}")
        new_yaml_lines.append(f"    caption: {e['caption']}")

    if re.search(r"^images:", fm_raw, re.MULTILINE):
        if "image_credit:" in fm_raw:
            fm_new = fm_raw.replace(
                "\nimage_credit:",
                "\n" + "\n".join(new_yaml_lines) + "\nimage_credit:", 1)
        else:
            lines = fm_raw.splitlines()
            out, in_images, inserted = [], False, False
            for line in lines:
                out.append(line)
                if line.startswith("images:"):
                    in_images = True
                elif in_images and not line.startswith("  "):
                    if not inserted:
                        out[-1:-1] = new_yaml_lines
                        inserted = True
                    in_images = False
            if not inserted:
                out.extend(new_yaml_lines)
            fm_new = "\n".join(out)
    else:
        fm_new = fm_raw.rstrip()
        fm_new += "\nimages:\n" + "\n".join(new_yaml_lines)
        if CREDIT_TEXT:
            fm_new += f"\nimage_credit: {CREDIT_TEXT}"

    body = _append_map_note(body, results[:len(to_add)])
    page_path.write_text("---\n" + fm_new + "\n---\n" + body, encoding="utf-8")
    periods = "、".join(r["period"] for r in results[:len(to_add)])
    print(f"✓ --write: 已追加 {len(to_add)} 条 images（{periods}）")

    record_script = REPO_ROOT / "wiki" / "scripts" / "record_revision.py"
    if not record_script.exists():
        record_script = REPO_ROOT / "wiki" / "scripts" / "butler" / "record_revision.py"
    if record_script.exists():
        summary = f"map: 新增{len(to_add)}张历史地图（{periods}）"
        subprocess.run(
            [sys.executable, str(record_script), page_id,
             "--summary", summary, "--author", "map"],
            cwd=REPO_ROOT)


def _append_map_note(body: str, results: list[dict]) -> str:
    MAP_MARKER = "**配图**："
    if MAP_MARKER in body:
        return body

    map_labels = "、".join(r['label'] for r in results)
    note_line = f"\n**配图**：{CREDIT_TEXT} {map_labels}等 {len(results)} 幅。\n" if CREDIT_TEXT else ""

    geo_pat = re.compile(r"(## 地理位置(?:与建置)?)(.*?)(?=\n## |\Z)", re.DOTALL)
    m = geo_pat.search(body)
    if m:
        section = m.group(0).rstrip()
        return body[:m.start()] + section + note_line + body[m.end():]

    insert_pat = re.compile(r"(?=\n## (?:相关章节|史记引文|历代|相关人物))")
    ins = insert_pat.search(body)
    new_section = f"\n## 地理位置\n{note_line}" if note_line else ""
    if ins:
        return body[:ins.start()] + new_section + body[ins.start():]
    return body.rstrip() + new_section


if __name__ == "__main__":
    main()
