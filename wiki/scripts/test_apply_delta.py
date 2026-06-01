#!/usr/bin/env python3
"""test_apply_delta.py — RFC-memex-0036 回归测试。

验证 v2_history._apply_delta：
  - 与 _compute_delta round-trip 闭合
  - 与 JS plugins/recent/line-resolver.js applyDelta 行为一致

运行：
    python3 wiki/scripts/test_apply_delta.py
"""
from __future__ import annotations

import sys
import random
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v2_history import _apply_delta, _compute_delta


def js_apply_reference(ln: list, dl: list) -> list:
    """JS applyDelta 的 Python 精确复刻——作为参照实现。

    必须与 plugins/recent/line-resolver.js 的 applyDelta 字节一致：

        for (const op of dl) {
          if (op[0] === 'del') result.splice(op[1], 1);
          else if (op[0] === 'ins') result.splice(op[1], 0, op[2]);
        }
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


# ── §B Round-trip 用例 ───────────────────────────────────────────────────────

ROUNDTRIP_CASES = [
    # (parent, current, 说明)
    (['A','B','C','D','E'], ['A','X','C','Y','E'], "双 replace 分散（触发原 bug）"),
    (['A','B','C','D','E'], ['A','X','Y','Z','C','D','E'], "单 replace 扩张"),
    (['A','B','C'], ['X','Y','Z'], "全替换"),
    (['A','B','C','D','E','F','G','H'], ['A','C','E','G'], "隔行删"),
    (['A'], ['A','B','C','D','E'], "大量插入"),
    (['A','B','C','D','E'], [], "全删"),
    ([], ['A','B','C'], "全增"),
    (list('ABCDEFGHIJ'), list('AZYXWVUTSR'), "整段重写保留首"),
    # 真实历史场景：尾声 page 的 markdown 风格
    (
        ['---', 'id: x', 'type: c', '---', '', '# v1', '', '段1', '', '段2', '', '段3'],
        ['---', 'id: x', 'type: c', '---', '', '# v2', '', '新段1', '', '新段2', '', '新段3', '', '新段4'],
        "markdown 多段替换 + 末尾新增",
    ),
]


def test_roundtrip():
    print("=== Round-trip 测试 ===")
    failed = 0
    for parent, current, desc in ROUNDTRIP_CASES:
        dl = _compute_delta(parent, current)
        result = _apply_delta(parent, dl)
        ok = result == current
        sign = "✓" if ok else "✗"
        print(f"  {sign} {desc}")
        if not ok:
            failed += 1
            print(f"    expected: {current}")
            print(f"    got:      {result}")
            print(f"    dl:       {dl}")
    assert failed == 0, f"{failed} round-trip case 失败"


def test_python_js_parity():
    """Python _apply_delta 必须与 JS 参照实现字节一致。"""
    print("\n=== Python/JS 行为一致性测试 ===")
    failed = 0
    for parent, current, desc in ROUNDTRIP_CASES:
        dl = _compute_delta(parent, current)
        py_result = _apply_delta(parent, dl)
        js_result = js_apply_reference(parent, dl)
        ok = py_result == js_result
        sign = "✓" if ok else "✗"
        print(f"  {sign} {desc}")
        if not ok:
            failed += 1
            print(f"    Python: {py_result}")
            print(f"    JS:     {js_result}")
    assert failed == 0, f"{failed} parity case 失败"


def test_random_fuzz(rounds: int = 200, seed: int = 42):
    """随机生成 (parent, current)，验证 round-trip 闭合 + Python/JS 一致。"""
    print(f"\n=== 随机 fuzz {rounds} 轮 (seed={seed}) ===")
    rng = random.Random(seed)
    alphabet = list("ABCDEFGHIJKLMNOP")
    failed_roundtrip = 0
    failed_parity = 0
    for _ in range(rounds):
        parent_len = rng.randint(0, 12)
        current_len = rng.randint(0, 12)
        parent = [rng.choice(alphabet) for _ in range(parent_len)]
        current = [rng.choice(alphabet) for _ in range(current_len)]
        dl = _compute_delta(parent, current)
        py_result = _apply_delta(parent, dl)
        js_result = js_apply_reference(parent, dl)
        if py_result != current:
            failed_roundtrip += 1
        if py_result != js_result:
            failed_parity += 1
    print(f"  round-trip 失败: {failed_roundtrip}/{rounds}")
    print(f"  parity 失败:     {failed_parity}/{rounds}")
    assert failed_roundtrip == 0 and failed_parity == 0


def test_compute_delta_reverse_order_invariant():
    """验证 _compute_delta 输出的 dl 必须按顺序执行才正确——
    若反向执行（旧 Python 版排序后批量执行的简化模型），结果不一致。
    """
    print("\n=== 验证 dl 顺序敏感 ===")
    parent = ['A','B','C','D','E']
    current = ['A','X','C','Y','E']
    dl = _compute_delta(parent, current)

    # 顺序执行 = 正确
    forward = _apply_delta(parent, dl)
    assert forward == current, f"顺序执行应得 {current}，实际 {forward}"

    # 模拟旧 Python 排序版（先 del 后 ins）
    def old_buggy_apply(ln, dl):
        result = list(ln)
        del_ops = sorted([op for op in dl if op[0] == "del"], key=lambda x: -x[1])
        ins_ops = sorted([op for op in dl if op[0] == "ins"], key=lambda x: -x[1])
        for op in del_ops:
            if op[1] < len(result):
                del result[op[1]]
        for op in ins_ops:
            result.insert(op[1], op[2])
        return result

    buggy = old_buggy_apply(parent, dl)
    assert buggy != current, \
        f"旧 Python 排序版本应该错（验证 bug 存在），但得到正确结果 {buggy}"
    print(f"  ✓ 顺序执行: {forward} (正确)")
    print(f"  ✓ 旧排序版: {buggy} (错乱，证 RFC 描述的 bug 存在)")


if __name__ == "__main__":
    try:
        test_roundtrip()
        test_python_js_parity()
        test_random_fuzz()
        test_compute_delta_reverse_order_invariant()
        print("\n✓ 所有测试通过")
    except AssertionError as e:
        print(f"\n✗ 测试失败: {e}")
        sys.exit(1)
