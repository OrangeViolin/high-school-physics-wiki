#!/usr/bin/env bash
# run_bucket_tests.sh — 分桶结构完整测试套件
#
# 用法（在 memex 根目录运行）:
#   bash wiki/tests/run_bucket_tests.sh [--wiki <wiki_path>] [-v]
#
# 选项：
#   --wiki <path>  指定验证目标 wiki（默认: ../aima，相对于 memex 根目录）
#   -v             pytest verbose 模式
#
# 测试分层：
#   Layer 1  test_page_bucket.py      page_bucket() / page_path() 算法单元测试
#   Layer 2  test_page_utils.py       find_page_file() / iter_pages() 单元测试
#   Layer 3  test_crud_python.py      Python CRUD 场景集成测试
#   Layer 4  test_crud_frontend.mjs   前端 JS _pageFile() / _historyBucket() 测试
#   Layer 5  test_bucket_consistency.py  目标 wiki 端到端一致性验证

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MEMEX_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
WIKI_PATH=""
VERBOSE=""

# 解析参数
while [[ $# -gt 0 ]]; do
  case "$1" in
    --wiki) WIKI_PATH="$2"; shift 2 ;;
    -v|--verbose) VERBOSE="-v"; shift ;;
    *) echo "未知参数: $1"; exit 1 ;;
  esac
done

# 默认 wiki：aima
if [[ -z "$WIKI_PATH" ]]; then
  WIKI_PATH="$(cd "$MEMEX_ROOT/../aima" 2>/dev/null && pwd)" || true
fi

PASS=0; FAIL=0; SKIP=0

header() { echo; echo "══════════════════════════════════════════"; echo "  $1"; echo "══════════════════════════════════════════"; }
ok()   { echo "  ✓ $1"; ((PASS++)) || true; }
fail() { echo "  ✗ $1"; ((FAIL++)) || true; }
skip() { echo "  ~ $1 (跳过)"; ((SKIP++)) || true; }

cd "$MEMEX_ROOT"

# ─── Layer 1: page_bucket 算法 ────────────────────────────────────────────────
header "Layer 1: page_bucket() / page_path() 算法"
if python3 -m pytest wiki/tests/test_page_bucket.py $VERBOSE -q 2>&1; then
  ok "page_bucket 单元测试"
else
  fail "page_bucket 单元测试"
fi

# ─── Layer 2: page_utils ──────────────────────────────────────────────────────
header "Layer 2: find_page_file() / iter_pages()"
if python3 -m pytest wiki/tests/test_page_utils.py $VERBOSE -q 2>&1; then
  ok "page_utils 单元测试"
else
  fail "page_utils 单元测试"
fi

# ─── Layer 3: Python CRUD ─────────────────────────────────────────────────────
header "Layer 3: Python CRUD 集成测试"
if python3 -m pytest wiki/tests/test_crud_python.py $VERBOSE -q 2>&1; then
  ok "Python CRUD 测试"
else
  fail "Python CRUD 测试"
fi

# ─── Layer 4: 前端 JS ─────────────────────────────────────────────────────────
header "Layer 4: 前端 JS _pageFile() / _historyBucket()"
if command -v node &>/dev/null; then
  if node wiki/tests/test_crud_frontend.mjs; then
    ok "前端 JS 测试"
  else
    fail "前端 JS 测试"
  fi
else
  skip "node 未安装，跳过前端 JS 测试"
fi

# ─── Layer 5: 目标 wiki 端到端一致性 ─────────────────────────────────────────
header "Layer 5: 端到端一致性验证（$WIKI_PATH）"
if [[ -n "$WIKI_PATH" && -d "$WIKI_PATH" ]]; then
  # 将 AIMA_WIKI 路径传入 consistency 测试
  AIMA_OVERRIDE="$WIKI_PATH/docs/wiki"
  if [[ ! -d "$AIMA_OVERRIDE" ]]; then
    AIMA_OVERRIDE="$WIKI_PATH/wiki/public"
  fi
  if python3 -m pytest wiki/tests/test_bucket_consistency.py $VERBOSE -q \
      --override-ini="addopts=" 2>&1; then
    ok "端到端一致性测试"
  else
    fail "端到端一致性测试"
  fi
else
  skip "目标 wiki 路径不存在（$WIKI_PATH），跳过端到端测试"
fi

# ─── 汇总 ─────────────────────────────────────────────────────────────────────
echo
echo "══════════════════════════════════════════"
printf "  %-10s %d 通过  %d 失败  %d 跳过\n" "汇总:" "$PASS" "$FAIL" "$SKIP"
echo "══════════════════════════════════════════"

[[ $FAIL -eq 0 ]]
