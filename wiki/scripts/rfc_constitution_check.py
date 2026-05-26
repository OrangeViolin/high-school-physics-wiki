#!/usr/bin/env python3
"""
RFC 宪法修改强制审批检查

检查 RFC 是否涉及 CONSTITUTION.md 修改。
若涉及，必须经过人工批准（status: pending-approval）方可实施。
供 ADM2 实施前调用，也支持独立调用。

用法:
    python3 wiki/scripts/rfc_constitution_check.py <rfc-file>
    python3 wiki/scripts/rfc_constitution_check.py --all    # 扫描 logs/rfc/ 下所有 RFC

退出码:
    0 — 通过（不涉及宪法修改，或已获人工批准）
    1 — 未通过（涉及宪法修改且未经批准）
"""

import sys
import re
import os
from pathlib import Path


RFC_LOG_DIR = Path("logs/rfc")
CONSTITUTION_PATTERNS = [
    r'CONSTITUTION\.md',
    r'宪法',
    r'constitution\.md',
]


def check_rfc(rfc_path: Path) -> tuple[bool, str]:
    """
    检查单个 RFC 文件。
    返回 (通过, 消息)。
    """
    if not rfc_path.exists():
        return False, f"文件不存在: {rfc_path}"

    text = rfc_path.read_text(encoding="utf-8")

    # 1. 扫描是否涉及宪法修改
    mentions_constitution = any(
        re.search(p, text, re.IGNORECASE) for p in CONSTITUTION_PATTERNS
    )
    if not mentions_constitution:
        return True, f"✅ {rfc_path.name}: 不涉及宪法修改，通过"

    # 2. 涉及宪法修改 → 检查 status 是否为 pending-approval
    fm_status = re.search(r'^status:\s*(.+)$', text, re.MULTILINE)
    if not fm_status:
        return False, f"⛔ {rfc_path.name}: 涉及宪法修改但 frontmatter 缺少 status 字段"

    status = fm_status.group(1).strip().lower()
    if status == "pending-approval":
        return True, f"✅ {rfc_path.name}: 涉及宪法修改，已获人工批准（pending-approval）"
    elif status in ("accepted", "implemented", "faithful"):
        return False, (
            f"⛔ {rfc_path.name}: 涉及宪法修改但 status 为 '{status}'，未经人工批准。\n"
            f"   必须先经用户确认，将 status 改为 pending-approval 后方可实施。"
        )
    else:
        return False, (
            f"⛔ {rfc_path.name}: 涉及宪法修改但 status 为 '{status}'（应为 pending-approval）。\n"
            f"   宪法修改必须经人工批准。"
        )


def scan_all() -> tuple[int, int]:
    """扫描 logs/rfc/ 下所有 RFC 日志文件。返回 (通过数, 总数)。"""
    if not RFC_LOG_DIR.exists():
        print(f"目录不存在: {RFC_LOG_DIR}")
        return 0, 0

    rfc_files = sorted(RFC_LOG_DIR.glob("RFC-*.md"))
    if not rfc_files:
        print(f"在 {RFC_LOG_DIR}/ 下未找到 RFC 日志文件")
        return 0, 0

    passed = 0
    total = len(rfc_files)
    for f in rfc_files:
        ok, msg = check_rfc(f)
        print(msg)
        if ok:
            passed += 1

    print(f"\n{'=' * 40}")
    print(f"总计: {passed}/{total} 通过")
    return passed, total


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    arg = sys.argv[1]

    if arg == "--all":
        passed, total = scan_all()
        sys.exit(0 if passed == total else 1)

    # 单个文件检查
    rfc_path = Path(arg)
    ok, msg = check_rfc(rfc_path)
    print(msg)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
