#!/usr/bin/env python3
"""
lint_html.py — HTML 质量检查

从 shiji-kb lint_html.py 移植，去除 entity 类名等 shiji 专用检查，
保留通用 HTML 质量检查维度。

检查项：
  1. HTML 标签闭合/嵌套
  2. 编码声明
  3. <title> 标签
  4. 异常字符转义（< > & 在纯文本中）
  5. 资源链接（CSS/JS）可配置
  6. 文件大小/行数统计

用法：
  python3 wiki/scripts/lint_html.py <文件或目录>
  python3 wiki/scripts/lint_html.py --rules structure,encoding pages/
  python3 wiki/scripts/lint_html.py --format json docs/*.html
"""

import argparse
import json
import re
import sys
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from collections import Counter


class HTMLStructureParser(HTMLParser):
    """HTML 结构解析器，检查标签闭合"""

    def __init__(self):
        super().__init__()
        self.tag_stack = []
        self.errors = []
        self.self_closing = {
            "area", "base", "br", "col", "embed", "hr", "img",
            "input", "link", "meta", "param", "source", "track", "wbr",
        }

    def handle_starttag(self, tag, attrs):
        if tag not in self.self_closing:
            self.tag_stack.append(tag)

    def handle_endtag(self, tag):
        if tag in self.self_closing:
            return
        if not self.tag_stack:
            self.errors.append(f"多余的闭合标签 </{tag}>")
        elif self.tag_stack[-1] != tag:
            self.errors.append(
                f"标签嵌套错误: 期望 </{self.tag_stack[-1]}>, 实际 </{tag}>"
            )
        else:
            self.tag_stack.pop()

    def check_complete(self):
        if self.tag_stack:
            self.errors.append(
                f"未闭合标签: {', '.join(f'<{t}>' for t in self.tag_stack)}"
            )


RULES_REGISTRY = {
    "structure": "HTML 结构完整性（标签闭合/嵌套/必需标签）",
    "encoding": "字符编码声明",
    "title": "<title> 标签检查",
    "chars": "特殊字符转义",
    "resources": "资源引用检查",
}


class HTMLLinter:
    def __init__(self, file_path: Path):
        self.file_path = file_path
        self.content = file_path.read_text(encoding="utf-8")
        self.lines = self.content.split("\n")
        self.issues = []

    # ── 规则 1: HTML 结构 ──────────────────────────────

    def check_structure(self):
        parser = HTMLStructureParser()
        try:
            parser.feed(self.content)
            parser.check_complete()
        except Exception as e:
            self.issues.append({
                "file": self.file_path.name,
                "type": "html_parse_error",
                "msg": str(e),
            })
            return

        for err in parser.errors:
            self.issues.append({
                "file": self.file_path.name,
                "type": "html_structure",
                "msg": err,
            })

        # 检查必需的顶级标签
        for tag in ["html", "head", "body"]:
            if f"<{tag}" not in self.content.lower():
                self.issues.append({
                    "file": self.file_path.name,
                    "type": "html_structure",
                    "msg": f"缺少必需标签: <{tag}>",
                })

    # ── 规则 2: 编码声明 ───────────────────────────────

    def check_encoding(self):
        if not re.search(r'<meta\s+charset\s*=\s*["\']?utf-?8["\']?\s*/?>', self.content, re.I):
            self.issues.append({
                "file": self.file_path.name,
                "type": "encoding",
                "msg": "缺少 UTF-8 编码声明 <meta charset=\"UTF-8\">",
            })

    # ── 规则 3: 标题 ───────────────────────────────────

    def check_title(self):
        m = re.search(r"<title>([^<]*)</title>", self.content)
        if not m:
            self.issues.append({
                "file": self.file_path.name,
                "type": "title",
                "msg": "缺少 <title> 标签",
            })
        elif not m.group(1).strip():
            self.issues.append({
                "file": self.file_path.name,
                "type": "title",
                "msg": "<title> 内容为空",
            })

    # ── 规则 4: 特殊字符转义 ───────────────────────────

    def check_chars(self):
        content_no_tags = re.sub(r"<[^>]+>", "", self.content)
        # 检查未转义的 <（不在 HTML 标签内）
        unescaped_lt = re.findall(r"(?<!&lt;)<(?![\w/!?])", content_no_tags)
        if unescaped_lt:
            self.issues.append({
                "file": self.file_path.name,
                "type": "unescaped_chars",
                "msg": f"纯文本中发现 {len(unescaped_lt)} 处未转义的 <",
            })

    # ── 规则 5: 资源引用 ───────────────────────────────

    def check_resources(self):
        css_links = re.findall(r'<link\s+[^>]*href="([^"]+\.css)"', self.content)
        js_links = re.findall(r'<script\s+[^>]*src="([^"]+\.js)"', self.content)

        # 检查相对路径是否存在
        base = self.file_path.parent
        for href in css_links + js_links:
            if href.startswith(("http://", "https://", "//")):
                continue
            target = (base / href).resolve()
            if not target.exists():
                self.issues.append({
                    "file": self.file_path.name,
                    "type": "missing_resource",
                    "msg": f"资源不存在: {href}",
                })

    # ── 主入口 ─────────────────────────────────────────

    def lint(self, selected_rules: set[str]):
        checks = {
            "structure": self.check_structure,
            "encoding": self.check_encoding,
            "title": self.check_title,
            "chars": self.check_chars,
            "resources": self.check_resources,
        }
        # 文件信息（总是收集）
        file_info = {
            "file": self.file_path.name,
            "size": len(self.content),
            "lines": len(self.lines),
        }
        self.issues.append({
            "file": self.file_path.name,
            "type": "_info",
            "msg": f"{file_info['size']}B/{file_info['lines']}行",
        })

        for rule in selected_rules:
            if rule in checks:
                checks[rule]()

        return self.issues


def generate_report(all_issues: list[dict]) -> str:
    issues_by_file: dict[str, list[dict]] = {}
    for issue in all_issues:
        fn = issue["file"]
        issues_by_file.setdefault(fn, []).append(issue)

    type_counts = Counter(i["type"] for i in all_issues if not i["type"].startswith("_"))
    total_errors = sum(v for k, v in type_counts.items())

    lines = []
    lines.append("LNT4 报告：HTML 质量检查")
    lines.append("━" * 40)
    lines.append(f"扫描日期: {date.today().isoformat()}")
    lines.append(f"扫描文件: {len(issues_by_file)}")
    lines.append("")

    if type_counts:
        lines.append("问题统计:")
        for t, c in type_counts.most_common():
            label = RULES_REGISTRY.get(t, t) if t in RULES_REGISTRY else t
            lines.append(f"  {t}: {c}")
        lines.append("")

    for fn, issues in sorted(issues_by_file.items()):
        info = [i for i in issues if i["type"] == "_info"]
        real = [i for i in issues if not i["type"].startswith("_")]
        size_info = info[0]["msg"] if info else ""
        if real:
            lines.append(f"[{fn}] {size_info}")
            for issue in real:
                lines.append(f"  ✗ {issue['msg']}")
        else:
            lines.append(f"[{fn}] ✓ ({size_info})")

    lines.append("")
    lines.append("━" * 40)
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="HTML 质量检查")
    parser.add_argument("paths", nargs="+", help="HTML 文件或目录")
    parser.add_argument("--rules", help="运行指定规则，逗号分隔")
    parser.add_argument("--format", choices=["text", "json"], default="text")
    args = parser.parse_args()

    selected = set()
    if args.rules:
        for r in args.rules.split(","):
            r = r.strip()
            if r in RULES_REGISTRY:
                selected.add(r)
            else:
                print(f"[WARN] 未知规则: {r}", file=sys.stderr)
    else:
        selected = set(RULES_REGISTRY.keys())

    # 收集文件
    html_files = []
    for p in args.paths:
        path = Path(p)
        if path.is_file():
            if path.suffix in (".html", ".htm"):
                html_files.append(path)
        elif path.is_dir():
            html_files.extend(sorted(path.glob("*.html")))
            html_files.extend(sorted(path.glob("*.htm")))
        else:
            print(f"[WARN] 路径不存在: {path}", file=sys.stderr)

    if not html_files:
        print("[ERROR] 未找到 HTML 文件", file=sys.stderr)
        sys.exit(1)

    all_issues = []
    for f in html_files:
        linter = HTMLLinter(f)
        all_issues.extend(linter.lint(selected))

    if args.format == "json":
        result = {
            "date": date.today().isoformat(),
            "files": len(html_files),
            "issues": all_issues,
            "total_issues": sum(1 for i in all_issues if not i["type"].startswith("_")),
        }
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(generate_report(all_issues))


if __name__ == "__main__":
    main()
