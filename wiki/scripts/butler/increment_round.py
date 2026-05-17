#!/usr/bin/env python3
"""原子递增 round_counter.txt，输出新轮号。

⚠️  已废弃：此脚本仅作向后兼容保留。
    请改用 claim_round.py（创建持久轮次锁）+ release_round.py（释放）。
    increment_round.py 等同于 claim_round.py 但**不创建持久锁**，
    用于不涉及页面写入的轮次（W5 反思、publish）。
    此类轮次调用 record_action.py 时须加 --skip-lock-check。

用法：
    ROUND=$(python3 wiki/scripts/butler/increment_round.py)

使用 O_CREAT|O_EXCL 锁文件方案，对同进程多线程和跨进程均有效。
"""
import os, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from page_utils import get_wiki_root, get_logs_butler

_LOGS_BUTLER = get_logs_butler(get_wiki_root())
COUNTER  = _LOGS_BUTLER / "round_counter.txt"
LOCKFILE = _LOGS_BUTLER / "round_counter.lock"
MAX_WAIT = 10.0
RETRY_MS = 0.05


def _acquire_lock() -> None:
    deadline = time.monotonic() + MAX_WAIT
    while True:
        try:
            fd = os.open(str(LOCKFILE), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
            os.write(fd, str(os.getpid()).encode())
            os.close(fd)
            return
        except FileExistsError:
            if time.monotonic() > deadline:
                LOCKFILE.unlink(missing_ok=True)
            time.sleep(RETRY_MS)


def _release_lock() -> None:
    LOCKFILE.unlink(missing_ok=True)


def main() -> int:
    COUNTER.parent.mkdir(parents=True, exist_ok=True)
    _acquire_lock()
    try:
        raw = COUNTER.read_text(encoding="utf-8").strip() if COUNTER.exists() else ""
        last = raw.splitlines()[-1] if raw else ""
        val = int(last) + 1 if last.isdigit() else 1
        tmp = COUNTER.with_suffix(".tmp")
        tmp.write_text(str(val) + "\n", encoding="utf-8")
        os.replace(tmp, COUNTER)
    finally:
        _release_lock()
    print(val)
    return 0


if __name__ == "__main__":
    sys.exit(main())
