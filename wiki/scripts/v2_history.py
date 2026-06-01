#!/usr/bin/env python3
"""v2_history.py — v2 历史格式的共享核心函数。

提取自 record_revision.py，供 backfill_recent.py 与 record_revision.py 共用。

RFC-ggs-0024: https://github.com/baojie/memex/issues/162
"""
from __future__ import annotations
import difflib, hashlib, json, re
from datetime import datetime
from pathlib import Path

# ── 常量 ─────────────────────────────────────────────────────────────────────────
_BASE62       = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
MIN_HASH_LEN  = 6
SNAP_INTERVAL = 26   # 每 26 个 delta 插入一个 snap


# ── 工具函数 ────────────────────────────────────────────────────────────────────

def _hash_bucket(h: str) -> str:
    return h[0] + format(_BASE62.index(h[1]) % 16, 'x')


def _hex_to_base62(hex_str: str) -> str:
    n = int(hex_str, 16)
    if n == 0:
        return _BASE62[0]
    chars = []
    while n:
        chars.append(_BASE62[n % 62])
        n //= 62
    return ''.join(reversed(chars))


def _base62_id(sha256_hex: str) -> str:
    return _hex_to_base62(sha256_hex)[:6]


def _unique_rev_id(base_id: str, existing_ids: set[str]) -> str:
    """生成不与 existing_ids 冲突的 rev_id。

    内容相同（sha 相同）时 _base62_id 必然碰撞——典型场景是 revert
    (A→B→A) 或巧合恢复。本函数在冲突时返回 ``<base>.<n>`` 形态，
    n 从 2 起递增直到唯一。

    调用方应先单独判断"内容与 latest 相同则跳过"（不写入），再调用本函数。
    """
    if base_id not in existing_ids:
        return base_id
    n = 2
    while f"{base_id}.{n}" in existing_ids:
        n += 1
    return f"{base_id}.{n}"


def _rebuild_parent_content(entries: list[dict],
                            regs: dict[str, dict[str, str]]) -> str:
    """从 entries 重建最后一条对应的 content（snap→delta 链回放）。

    用于 backfill 计算 diff 时取真实 parent 内容，而非空字符串。
    返回值末尾不带换行（与 _diff 输入约定一致）。
    若 entries 为空或全部非 v2，返回 ""。
    """
    if not entries:
        return ""
    # 找到最近的 snap
    snap_idx = len(entries) - 1
    while snap_idx >= 0 and entries[snap_idx].get("t") != "snap":
        snap_idx -= 1
    if snap_idx < 0:
        return ""
    parent_ln = entries[snap_idx]["ln"].split()
    for j in range(snap_idx + 1, len(entries)):
        parent_ln = _apply_delta(parent_ln, entries[j].get("dl", []))
    parent_lines = [_resolve_line(h, regs) for h in parent_ln]
    return "\n".join(parent_lines) + "\n" if parent_lines else ""


def _load_registries(line_index_dir: Path) -> dict[str, dict[str, str]]:
    regs: dict[str, dict[str, str]] = {}
    for f in sorted(line_index_dir.glob("*.jsonl")):
        bucket: dict[str, str] = {}
        for raw in f.read_text(encoding="utf-8").splitlines():
            raw = raw.strip()
            if raw:
                entry = json.loads(raw)
                bucket[entry["h"]] = entry["l"]
        regs[f.stem] = bucket
    return regs


def _resolve_line(h: str, regs: dict[str, dict[str, str]]) -> str:
    return regs.get(_hash_bucket(h), {}).get(h, "")


def _line_hash(line: str, regs: dict[str, dict[str, str]]) -> str:
    full   = hashlib.sha256(line.encode("utf-8")).hexdigest()
    b62    = _hex_to_base62(full)
    bucket = _hash_bucket(b62)
    reg    = regs.setdefault(bucket, {})
    for length in range(MIN_HASH_LEN, 17):
        h = b62[:length]
        if h not in reg or reg[h] == line:
            reg[h] = line
            return h
    raise RuntimeError(f"16位仍有碰撞: {line[:60]}")


# ── Delta 操作 ──────────────────────────────────────────────────────────────────

def _compute_delta(parent_ln: list[str], current_ln: list[str]) -> list[list]:
    sm = difflib.SequenceMatcher(None, parent_ln, current_ln)
    ops = []
    for tag, i1, i2, j1, j2 in reversed(sm.get_opcodes()):
        if tag == "equal":
            continue
        if tag in ("delete", "replace"):
            for k in reversed(range(i1, i2)):
                ops.append(["del", k])
        if tag in ("insert", "replace"):
            for k in reversed(range(j1, j2)):
                ops.append(["ins", i1, current_ln[k]])
    return ops


def _apply_delta(ln: list[str], dl: list[list]) -> list[str]:
    """Apply delta operations to line list, in dl order.

    Matches JS ``applyDelta`` (plugins/recent/line-resolver.js) semantics:
    each op's index refers to the result state at that point in execution,
    not the original ``ln``. ``_compute_delta`` emits dl in reverse order
    so this sequential application keeps indices valid throughout.

    RFC-memex-0036: the previous implementation sorted del/ins separately
    and applied in batches, which broke ``_compute_delta``'s reverse-order
    invariant and caused 85% of liangjing's delta to diverge from JS output.
    """
    result = list(ln)
    for op in dl:
        if op[0] == "del":
            if op[1] < len(result):
                del result[op[1]]
        elif op[0] == "ins":
            idx = min(op[1], len(result))
            result.insert(idx, op[2])
    return result


# ── Diff 工具 ───────────────────────────────────────────────────────────────────

def _diff(old: str, new: str, context: int = 2) -> list[list[str]]:
    chunks = []
    for line in difflib.unified_diff(
        old.splitlines(keepends=True),
        new.splitlines(keepends=True),
        n=context,
    ):
        if line.startswith(("--- ", "+++ ", "@@ ")):
            continue
        op = line[0] if line else " "
        text = line[1:].rstrip("\n") if line else ""
        chunks.append([op, text])
    return chunks


# ── JSONL 工具 ──────────────────────────────────────────────────────────────────

def _read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    entries = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            try:
                entries.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return entries


# ── Frontmatter ─────────────────────────────────────────────────────────────────

def _extract_label(content: str) -> str | None:
    if not content.startswith("---"):
        return None
    end = content.find("\n---", 3)
    if end == -1:
        return None
    fm = content[3:end]
    m = re.search(r"^label:\s*['\"]?(.+?)['\"]?\s*$", fm, re.MULTILINE)
    return m.group(1).strip() if m else None


# ── 时间戳格式化 ────────────────────────────────────────────────────────────────

def _iso(dt: datetime) -> str:
    s = dt.strftime("%Y-%m-%dT%H:%M:%S%z")
    return s[:-2] + ":" + s[-2:] if not s.endswith("Z") else s
