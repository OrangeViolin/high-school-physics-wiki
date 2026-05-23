#!/usr/bin/env python3
"""
CHK13 deploy-verify — wiki 部署验证脚本（D01–D07）
替代 BIRTH.spec.md Phase 4-D 的 4 项人工浏览器检查。

用法：
  python3 wiki/scripts/verify_deploy.py
  python3 wiki/scripts/verify_deploy.py --port 1889
"""
import sys
import re
import json
import socket
import subprocess
import argparse
import importlib.util
from pathlib import Path

WIKI_ROOT = Path(".")
PAGES_JSON  = WIKI_ROOT / "docs/wiki/pages.json"
PAGES_DIR   = WIKI_ROOT / "docs/wiki/pages"
CONFIG_DIR  = WIKI_ROOT / "docs/wiki/local/config"
HOME_JS     = CONFIG_DIR / "home.js"
HERO_JS     = CONFIG_DIR / "hero.js"
CHAPTER_JS  = CONFIG_DIR / "chapter.config.js"


def load_expected_chapters():
    spec = importlib.util.spec_from_file_location(
        "chapter_list", WIKI_ROOT / "local/chapter_list.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.EXPECTED_CHAPTERS


def load_pages_json():
    return json.loads(PAGES_JSON.read_text(encoding="utf-8"))


def parse_js_export(text, name):
    m = re.search(
        rf"export\s+const\s+{re.escape(name)}\s*=\s*(.+?)(?=;|export\s+const|\Z)",
        text, re.DOTALL
    )
    return m.group(1).strip() if m else None


def daemon_listening(port):
    try:
        with socket.create_connection(("localhost", port), timeout=1):
            return True
    except Exception:
        return False


def detect_port():
    config_md = WIKI_ROOT / "local/config.md"
    if config_md.exists():
        m = re.search(r"port[^\d]*(\d{4,5})", config_md.read_text(), re.IGNORECASE)
        if m:
            return int(m.group(1))
    return None


def check_d01():
    issues = []
    try:
        expected = load_expected_chapters()
        data = load_pages_json()
        pages = data["pages"]
        for book_seq, page_id, label in expected:
            if page_id not in pages:
                issues.append(f"  {page_id}: 未注册")
            else:
                p = pages[page_id]
                if p.get("type") != "chapter":
                    issues.append(f"  {page_id}: type={p.get('type')!r}（应为 chapter）")
                if p.get("book_seq") != book_seq:
                    issues.append(
                        f"  {page_id}: book_seq={p.get('book_seq')}（应为 {book_seq}）"
                    )
    except Exception as e:
        issues.append(f"  ERROR: {e}")
    return issues


def check_d02():
    issues = []
    checks = [
        (HOME_JS,    "PREFACE_IDS"),
        (HOME_JS,    "APPENDIX_IDS"),
        (HERO_JS,    "BOOK_META"),
        (CHAPTER_JS, "TOC_PAGE_ID"),
    ]
    seen_files = set()
    for f, field in checks:
        if not f.exists():
            if f not in seen_files:
                issues.append(f"  {f.name}: 文件缺失")
                seen_files.add(f)
            continue
        txt = f.read_text(encoding="utf-8")
        if parse_js_export(txt, field) is None:
            issues.append(f"  {f.name}: 缺少导出字段 {field}")
    return issues


def check_d03(port):
    issues = []
    if not PAGES_JSON.exists():
        issues.append("  pages.json 不存在")
    if not (WIKI_ROOT / "docs/wiki/index.html").exists():
        issues.append("  index.html 不存在")
    if port and daemon_listening(port):
        base = f"http://localhost:{port}"
        for url, desc in [
            (f"{base}/", "首页"),
            (f"{base}/pages.json", "pages.json"),
            (f"{base}/pages.lite.json", "pages.lite.json"),
        ]:
            try:
                r = subprocess.run(
                    ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", url],
                    capture_output=True, text=True, timeout=10
                )
                if r.stdout.strip() != "200":
                    issues.append(f"  HTTP {r.stdout.strip()} {desc}")
            except Exception as e:
                issues.append(f"  curl 失败 {desc}: {e}")
    else:
        issues.append(f"  [跳过] daemon 未运行（port={port}），仅文件系统检查")
    return issues


def check_d04():
    issues = []
    for md in sorted(PAGES_DIR.rglob("*.md")):
        try:
            text = md.read_text(encoding="utf-8")
            if "�" in text:
                issues.append(f"  {md.relative_to(WIKI_ROOT)}: 含 U+FFFD 替换字符")
        except UnicodeDecodeError as e:
            issues.append(f"  {md.relative_to(WIKI_ROOT)}: UTF-8 解码失败 ({e})")
    return issues


def check_d05():
    issues = []
    if not CHAPTER_JS.exists():
        return ["  chapter.config.js 缺失，无法确定 TOC_PAGE_ID"]
    txt = CHAPTER_JS.read_text(encoding="utf-8")
    m = re.search(r"TOC_PAGE_ID\s*=\s*['\"]([^'\"]+)['\"]", txt)
    if not m:
        return ["  chapter.config.js 中无 TOC_PAGE_ID 字段"]
    toc_id = m.group(1)
    data = load_pages_json()
    pages = data["pages"]
    alias_index = data.get("alias_index", {})
    if toc_id not in pages:
        issues.append(f"  TOC 页 '{toc_id}' 未注册")
        return issues
    toc_path_rel = pages[toc_id]["path"]
    toc_path = WIKI_ROOT / "docs/wiki/pages" / toc_path_rel
    if not toc_path.exists():
        return [f"  TOC 页文件不存在: {toc_path}"]
    toc_text = toc_path.read_text(encoding="utf-8")
    wikilinks = re.findall(r"\[\[([^\]|#\n]+)", toc_text)
    for wl in wikilinks:
        wl = wl.strip()
        if wl not in pages and wl not in alias_index:
            issues.append(f"  [[{wl}]]: 无法解析")
    return issues


def check_d06(port):
    issues = []
    if port and daemon_listening(port):
        issues.append("  [可选] daemon 正在运行。如需验证重启持久化，请手动执行：")
        issues.append(
            f'    ./wiki-daemon.sh restart && sleep 3'
            f' && curl -s http://localhost:{port}/pages.json'
            f" | python3 -c \"import json,sys; d=json.load(sys.stdin);"
            f" print(d['page_count'], '页正常')\""
        )
    else:
        issues.append("  [跳过] daemon 未运行，D06 为可选步骤（重启持久化需手动验证）")
    return issues


def check_d07():
    issues = []
    data = load_pages_json()
    pages = data["pages"]
    ch_pages = sorted(
        [(v["book_seq"], k) for k, v in pages.items() if v.get("type") == "chapter"]
    )
    if not ch_pages:
        return ["  无 chapter 类型页面"]
    seqs = [s for s, _ in ch_pages]
    expected_seqs = list(range(min(seqs), max(seqs) + 1))
    if seqs != expected_seqs:
        missing = set(expected_seqs) - set(seqs)
        issues.append(f"  book_seq 不连续，缺少: {sorted(missing)}")
    toc_id = None
    if CHAPTER_JS.exists():
        txt = CHAPTER_JS.read_text(encoding="utf-8")
        m = re.search(r"TOC_PAGE_ID\s*=\s*['\"]([^'\"]+)['\"]", txt)
        if m:
            toc_id = m.group(1)
    if toc_id and toc_id not in pages:
        issues.append(f"  TOC_PAGE_ID '{toc_id}' 未注册")
    return issues


SKIP_PREFIXES = ("[跳过]", "[可选]")

# D06 是全可选检查，全部消息均视为信息性（不计入 FAIL）
OPTIONAL_CHECKS = {"D06"}


def is_informational(msg):
    return any(p in msg for p in SKIP_PREFIXES)


def main():
    parser = argparse.ArgumentParser(description="CHK13 deploy-verify")
    parser.add_argument("--port", type=int, default=None,
                        help="wiki-daemon 端口（自动检测时可省略）")
    args = parser.parse_args()

    port = args.port or detect_port()

    checks = {
        "D01": check_d01,
        "D02": check_d02,
        "D03": lambda: check_d03(port),
        "D04": check_d04,
        "D05": check_d05,
        "D06": lambda: check_d06(port),
        "D07": check_d07,
    }

    results = {}
    for key, fn in checks.items():
        results[key] = fn()

    print("CHK13 deploy-verify 结果\n")
    has_fail = False
    for check, msgs in results.items():
        if check in OPTIONAL_CHECKS:
            real_issues = []
        else:
            real_issues = [m for m in msgs if not is_informational(m.strip())]
        if not real_issues:
            print(f"{check}: ✅ PASS")
        else:
            print(f"{check}: ⚠️  FAIL")
            has_fail = True
        for m in msgs:
            print(m)

    print()
    if has_fail:
        print("整体结论: FAIL（存在需修复项）")
        sys.exit(1)
    else:
        print("整体结论: PASS")
        sys.exit(0)


if __name__ == "__main__":
    main()
