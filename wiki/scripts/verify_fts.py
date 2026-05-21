#!/usr/bin/env python3
"""
验证全文检索（FTS）是否正常工作。
使用 Playwright 访问 search.html?q=<关键词>，检查返回结果数。

用法：
  python3 verify_fts.py --base-url http://localhost:7200 --query 价值
  python3 verify_fts.py --base-url http://localhost:7200  # 使用默认关键词列表

退出码：
  0 — 所有关键词均有命中
  1 — 至少一个关键词无命中或发生错误
"""

import argparse
import sys
import urllib.parse


def check_query(page, base_url: str, query: str) -> int:
    url = f"{base_url.rstrip('/')}/search.html?q={urllib.parse.quote(query)}"
    page.goto(url)

    # 等待结果渲染：.fts-hit（有结果）或 .fts-empty（无结果）
    page.wait_for_selector(".fts-hit, .fts-empty", timeout=10000)

    hits = page.locator(".fts-hit").count()
    summary = page.locator(".fts-summary").inner_text() if hits > 0 else "0 条"
    status = "✓" if hits > 0 else "✗"
    print(f"  {status}  「{query}」→ {hits} 条  ({summary.strip()})")
    return hits


def main():
    parser = argparse.ArgumentParser(description="FTS 搜索验证脚本")
    parser.add_argument("--base-url", default="http://localhost:8000", help="Wiki 本地地址")
    parser.add_argument("--query", nargs="+", help="一个或多个搜索关键词（不填则用默认列表）")
    args = parser.parse_args()

    queries = args.query if args.query else ["价值", "投资"]

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("错误：未安装 playwright。请运行：pip install playwright && playwright install chromium")
        sys.exit(1)

    print(f"目标：{args.base_url}")
    failed = []

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        for q in queries:
            try:
                hits = check_query(page, args.base_url, q)
                if hits == 0:
                    failed.append(q)
            except Exception as e:
                print(f"  ✗  「{q}」→ 出错：{e}")
                failed.append(q)
        browser.close()

    if failed:
        print(f"\n失败关键词：{failed}")
        sys.exit(1)
    else:
        print("\n全部通过")
        sys.exit(0)


if __name__ == "__main__":
    main()
