#!/usr/bin/env python3
"""epub_to_txt.py — 将 epub 文件中的 XHTML 内容提取为纯文本。

用法:
    python3 wiki/scripts/epub_to_txt.py <epub_file> [--out <output.txt>]
"""
from __future__ import annotations
import argparse
import re
import zipfile
from pathlib import Path


def strip_tags(html: str) -> str:
    """简单去除 HTML 标签，保留文本内容。"""
    # 去除 script/style 块
    html = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', html, flags=re.DOTALL | re.IGNORECASE)
    # 块级标签前后加换行
    html = re.sub(r'<(p|div|h[1-6]|li|tr|br)[^>]*>', '\n', html, flags=re.IGNORECASE)
    html = re.sub(r'</(p|div|h[1-6]|li|tr)>', '\n', html, flags=re.IGNORECASE)
    # 去除其余标签
    html = re.sub(r'<[^>]+>', '', html)
    # 反转义 HTML 实体
    html = html.replace('&nbsp;', ' ').replace('&lt;', '<').replace('&gt;', '>') \
               .replace('&amp;', '&').replace('&quot;', '"').replace('&#160;', ' ')
    # 压缩多余空行
    html = re.sub(r'\n{3,}', '\n\n', html)
    return html.strip()


def extract_text_from_epub(epub_path: Path) -> str:
    """从 epub 中按 spine 顺序提取所有 XHTML 的文本。"""
    lines = []
    with zipfile.ZipFile(epub_path, 'r') as zf:
        names = zf.namelist()

        # 找 content.opf 确定 spine 顺序
        opf_path = None
        for n in names:
            if n.endswith('.opf'):
                opf_path = n
                break

        if opf_path:
            opf = zf.read(opf_path).decode('utf-8', errors='replace')
            # 提取 manifest href
            manifest = {}
            for m in re.finditer(r'<item[^>]+id="([^"]+)"[^>]+href="([^"]+)"', opf):
                manifest[m.group(1)] = m.group(2)
            # 提取 spine itemref
            spine_ids = re.findall(r'<itemref[^>]+idref="([^"]+)"', opf)
            opf_dir = str(Path(opf_path).parent)

            for item_id in spine_ids:
                href = manifest.get(item_id, '')
                if not href:
                    continue
                full = f"{opf_dir}/{href}" if opf_dir != '.' else href
                full = full.lstrip('./')
                # 标准化路径
                candidates = [full, f"OPS/{href}", href]
                content = None
                for c in candidates:
                    if c in names:
                        content = zf.read(c).decode('utf-8', errors='replace')
                        break
                if content:
                    text = strip_tags(content)
                    if text:
                        lines.append(text)
        else:
            # 无 opf，直接提取所有 xhtml
            for name in sorted(names):
                if name.endswith(('.xhtml', '.html', '.htm')):
                    content = zf.read(name).decode('utf-8', errors='replace')
                    text = strip_tags(content)
                    if text:
                        lines.append(text)

    return '\n\n'.join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('epub', help='epub 文件路径')
    ap.add_argument('--out', help='输出 txt 文件路径（默认同名 .txt）')
    args = ap.parse_args()

    epub_path = Path(args.epub)
    out_path = Path(args.out) if args.out else epub_path.with_suffix('.txt')

    print(f'提取: {epub_path} → {out_path}')
    text = extract_text_from_epub(epub_path)
    out_path.write_text(text, encoding='utf-8')
    print(f'完成，共 {len(text):,} 字符，{len(text.splitlines()):,} 行')


if __name__ == '__main__':
    main()
