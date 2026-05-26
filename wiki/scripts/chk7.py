#!/usr/bin/env python3
"""
CHK7 — 新词条系统集成验证（对应 BIOS Phase 9-A）

检查项：
  S1 页面渲染  — #article 有内容，无崩溃
  S2 PN 引注   — a.pn-citation 可见（有引注时）
  S3 Infobox   — #infobox 字段可见，无 undefined
  S4 Wikilink  — .wikilink 存在（有链接时）
  S5 History   — #?history={slug} 有修订记录
  S6 Recent    — #Special:Recent 收录本词条
  S7 交叉验证  — History 与 Recent 最新时间戳一致

用法：
  python3 chk7.py --base-url http://localhost:7200 --slug 价值投资
  python3 chk7.py --base-url http://localhost:7200 --slug 安全边际

退出码：0 = 全部 pass/skip，1 = 至少一项 fail
"""

import argparse
import sys
import urllib.parse


LABELS = {
    'S1': '页面渲染',
    'S2': 'PN 引注',
    'S3': 'Infobox',
    'S4': 'Wikilink',
    'S5': 'History',
    'S6': 'Recent 收录',
    'S7': '交叉验证',
}
ICONS = {'pass': '✓', 'fail': '✗', 'skip': '−', 'warn': '△'}


def goto(page, url, selector='#article', timeout=10000):
    page.goto(url)
    page.wait_for_selector(selector, timeout=timeout)


def check_all(pw_page, base_url, slug):
    enc = urllib.parse.quote(slug)
    results = {}

    # S1 — 页面渲染
    goto(pw_page, f'{base_url}/#{enc}')
    text = pw_page.locator('#article').inner_text().strip()
    results['S1'] = ('pass', '主内容区可见') if text else ('fail', '#article 为空')

    # S2 — PN 引注
    anchors  = pw_page.locator('span.pn-label').count()
    citations = pw_page.locator('a.pn-citation').count()
    if anchors > 0 or citations > 0:
        results['S2'] = ('pass', f'PN 锚点 {anchors} 个，引注链接 {citations} 个')
    else:
        results['S2'] = ('skip', '未检测到 PN 锚点或引注（页面可能无 PN）')

    # S3 — Infobox
    ib = pw_page.locator('#infobox')
    hidden = ib.count() == 0 or ib.evaluate('el => el.hasAttribute("hidden")')
    if hidden:
        results['S3'] = ('skip', 'Infobox 未显示（该类型可能无 infobox）')
    else:
        ib_text = ib.inner_text()
        if 'undefined' in ib_text.lower():
            results['S3'] = ('fail', f'Infobox 含 undefined：{ib_text[:120]}')
        else:
            results['S3'] = ('pass', 'Infobox 可见，无 undefined')

    # S4 — Wikilink
    wl = pw_page.locator('a.wikilink').count()
    results['S4'] = ('pass', f'wikilink {wl} 个') if wl > 0 \
        else ('skip', '页面无 wikilink（词条尚无内链，属正常）')

    # S5 — History
    goto(pw_page, f'{base_url}/#?history={enc}')
    pw_page.wait_for_timeout(1500)
    hist_table = pw_page.locator('table.recent-changes.hist')
    if hist_table.count() == 0:
        results['S5'] = ('fail', 'History 表格未渲染')
    else:
        rows = pw_page.locator('table.recent-changes.hist tbody tr').count()
        results['S5'] = ('pass', f'{rows} 条修订记录') if rows > 0 \
            else ('fail', 'History 表格为空，无修订记录')

    # 取 History 最新时间戳供 S7 使用
    hist_times = pw_page.locator('table.recent-changes.hist td.rc-time').all_inner_texts()
    hist_latest = hist_times[0].strip().split('\n')[0] if hist_times else None

    # S6 — Recent 收录
    goto(pw_page, f'{base_url}/#Special:Recent')
    pw_page.wait_for_timeout(1500)
    rc_cells = pw_page.locator('td.rc-page').all_inner_texts()
    found_in_recent = any(slug in t for t in rc_cells)
    recent_time = None
    if found_in_recent:
        rows_el = pw_page.locator('table tr').all()
        for row in rows_el:
            if row.locator('td.rc-page').count() > 0:
                if slug in row.locator('td.rc-page').inner_text():
                    if row.locator('td.rc-time').count() > 0:
                        recent_time = row.locator('td.rc-time').inner_text().strip()
                    break
        results['S6'] = ('pass', '词条已收录')
    else:
        results['S6'] = ('fail', f'「{slug}」未出现在 Recent（检查了 {len(rc_cells)} 条）')

    # S7 — 交叉验证
    if hist_latest and recent_time:
        if hist_latest in recent_time or recent_time in hist_latest:
            results['S7'] = ('pass', f'时间戳一致：{hist_latest}')
        else:
            results['S7'] = ('warn', f'时间戳不一致 History={hist_latest} Recent={recent_time}')
    else:
        results['S7'] = ('skip', '无法提取时间戳（S5 或 S6 未通过）')

    return results


def main():
    parser = argparse.ArgumentParser(description='CHK7 新词条系统集成验证')
    parser.add_argument('--base-url', default='http://localhost:8000', help='Wiki 本地地址')
    parser.add_argument('--slug', required=True, help='词条 slug')
    args = parser.parse_args()

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print('错误：未安装 playwright。请运行：pip install playwright && playwright install chromium')
        sys.exit(1)

    print(f'目标：{args.base_url}  词条：{args.slug}\n')
    failed = []

    with sync_playwright() as p:
        browser = p.chromium.launch()
        pw_page = browser.new_page()
        try:
            results = check_all(pw_page, args.base_url.rstrip('/'), args.slug)
        finally:
            browser.close()

    for k in ('S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'S7'):
        status, msg = results.get(k, ('fail', '未执行'))
        print(f'  {ICONS.get(status, "?")}  {k} {LABELS[k]:<8} {msg}')
        if status == 'fail':
            failed.append(k)

    print()
    if failed:
        print(f'失败项：{failed}')
        print('请修复后重跑 CHK7，确认全部通过再进入 9-B 批量循环。')
        sys.exit(1)
    else:
        print('全部通过（warn/skip 项请人工确认）')
        sys.exit(0)


if __name__ == '__main__':
    main()
