#!/usr/bin/env python3
"""build_line_index.py — 全量扫描 pages/ 和 history/ 构建 line_index/ 桶文件。

用途：初始化或重建 v2 line-hash 行索引（992 个桶 JSON 文件）。
v2 格式中每个唯一行以 base62 hash 存储；本脚本扫描所有页面和历史记录，
收集所有出现过的行，写入 line_index/<bucket>.json。

用法：
  python3 build_line_index.py                         # 使用默认路径
  python3 build_line_index.py --public /path/to/public
"""
from __future__ import annotations
import argparse, hashlib, json, os, sys
from pathlib import Path
from page_utils import get_wiki_root, get_public

_MEMEX = Path(__file__).resolve().parents[2]
WIKI_ROOT = get_wiki_root()
PUBLIC = get_public(WIKI_ROOT)

_BASE62    = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
MIN_HASH_LEN = 6


def hash_bucket(h: str) -> str:
    return h[0] + format(_BASE62.index(h[1]) % 16, 'x')


def compute_hash(line: str, registry: dict[str, str]) -> str:
    full   = hashlib.sha256(line.encode("utf-8")).hexdigest()
    n      = int(full, 16)
    chars  = []
    while n:
        chars.append(_BASE62[n % 62])
        n //= 62
    b62 = ''.join(reversed(chars))
    for length in range(MIN_HASH_LEN, 17):
        h = b62[:length]
        if h not in registry or registry[h] == line:
            registry[h] = line
            return h
    raise RuntimeError(f"16位仍有碰撞: {line[:60]}")


def scan_pages(pages_dir: Path, buckets: dict[str, dict[str, str]]) -> int:
    count = 0
    for md in sorted(pages_dir.rglob("*.md")):
        for line in md.read_text(encoding="utf-8", errors="replace").splitlines():
            bucket = None
            full   = hashlib.sha256(line.encode("utf-8")).hexdigest()
            n      = int(full, 16)
            chars  = []
            while n:
                chars.append(_BASE62[n % 62])
                n //= 62
            b62 = ''.join(reversed(chars))
            bk  = hash_bucket(b62)
            reg = buckets.setdefault(bk, {})
            for length in range(MIN_HASH_LEN, 17):
                h = b62[:length]
                if h not in reg or reg[h] == line:
                    reg[h] = line
                    count += 1
                    break
    return count


def scan_history(history_dir: Path, buckets: dict[str, dict[str, str]]) -> int:
    count = 0
    for jl in sorted(history_dir.rglob("*.jsonl")):
        for raw in jl.read_text(encoding="utf-8", errors="replace").splitlines():
            raw = raw.strip()
            if not raw:
                continue
            try:
                entry = json.loads(raw)
            except json.JSONDecodeError:
                continue
            if entry.get("v") != 2:
                continue
            # snap: ln is space-separated hash string (hashes already in index from write-time)
            # delta: dl contains inline line content for ins ops
            for op in entry.get("dl", []):
                if op[0] == "ins" and len(op) >= 3:
                    line = op[2]
                    full = hashlib.sha256(line.encode("utf-8")).hexdigest()
                    n    = int(full, 16)
                    chars = []
                    while n:
                        chars.append(_BASE62[n % 62])
                        n //= 62
                    b62 = ''.join(reversed(chars))
                    bk  = hash_bucket(b62)
                    reg = buckets.setdefault(bk, {})
                    for length in range(MIN_HASH_LEN, 17):
                        h = b62[:length]
                        if h not in reg or reg[h] == line:
                            reg[h] = line
                            count += 1
                            break
    return count


def main() -> int:
    ap = argparse.ArgumentParser(description="重建 v2 line_index 桶文件")
    ap.add_argument("--public", default=str(PUBLIC),
                    help=f"docs/wiki 目录（默认 {PUBLIC}）")
    args = ap.parse_args()

    public       = Path(args.public)
    pages_dir    = public / "pages"
    history_dir  = public / "history"
    index_dir    = public / "line_index"
    index_dir.mkdir(parents=True, exist_ok=True)

    buckets: dict[str, dict[str, str]] = {}

    print("扫描 pages/ ...")
    n_pages = scan_pages(pages_dir, buckets) if pages_dir.exists() else 0
    print(f"  {n_pages} 行哈希（来自 pages）")

    print("扫描 history/ v2 entries ...")
    n_hist = scan_history(history_dir, buckets) if history_dir.exists() else 0
    print(f"  {n_hist} 行哈希（来自 history delta）")

    print(f"写入 {len(buckets)} 个桶文件 → {index_dir}")
    for bucket, reg in sorted(buckets.items()):
        path = index_dir / f"{bucket}.jsonl"
        lines = "\n".join(
            json.dumps({"h": h, "l": line}, ensure_ascii=False)
            for h, line in sorted(reg.items())
        ) + "\n"
        path.write_text(lines, encoding="utf-8")

    total = sum(len(v) for v in buckets.values())
    print(f"✓ 完成：{total} 条唯一行，{len(buckets)} 个桶")
    return 0


if __name__ == "__main__":
    sys.exit(main())
