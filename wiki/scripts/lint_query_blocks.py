#!/usr/bin/env python3
"""
lint_query_blocks.py — QRY3 query 块完整性与语法检查

用法:
  python3 wiki/scripts/lint_query_blocks.py <file_or_dir> [--validate-fields pages.json] [--type list]

返回码:
  0 = 无 error 级别问题
  1 = 有 error 级别问题
"""
import argparse
import json
import pathlib
import re
import sys
import yaml

KNOWN_FILTER_FIELDS = {
    'type', 'type_any', 'tags', 'quality',
    'born', 'died', 'year', 'era', 'field',
    'affiliation', 'nationality', 'region',
    'birthday', 'fate', 'cat', 'dynasty', 'event_type',
}
DISPLAY_KEYS = {'display', 'fields', 'field_labels', 'sort', 'order', 'limit', 'title'}
COMPUTED_FIELDS = {'total_refs', 'total_chapters', 'quality_score'}
VALID_DISPLAY = {'table', 'list'}

Issue = dict  # {line, code, severity, msg}


def extract_query_blocks(content: str) -> list[tuple[int, str]]:
    """返回 [(起始行号, block内容), ...]，起始行为 ::: query 所在行"""
    blocks = []
    lines = content.splitlines()
    in_block = False
    start = 0
    buf = []
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        if not in_block and re.match(r'^:::\s+query\s*$', stripped):
            in_block = True
            start = i
            buf = []
        elif in_block:
            if stripped == ':::':
                blocks.append((start, '\n'.join(buf)))
                in_block = False
                buf = []
            else:
                buf.append(line)
    # 未关闭的块也收录（Q2 会报错）
    if in_block:
        blocks.append((start, '\n'.join(buf)))
    return blocks


def parse_block_params(block_body: str) -> dict | None:
    """解析 query 块内的 YAML，失败返回 None"""
    try:
        return yaml.safe_load(block_body) or {}
    except yaml.YAMLError:
        return None


def check_file(path: pathlib.Path, pages_json: dict | None) -> list[Issue]:
    content = path.read_text(encoding='utf-8')
    issues: list[Issue] = []

    # Q1: 空格缺失（:::query 无空格）
    for i, line in enumerate(content.splitlines(), 1):
        if re.match(r'^:::[a-zA-Z]', line.strip()):
            issues.append({'line': i, 'code': 'Q1', 'severity': 'error',
                           'msg': f"缺少空格: {line.strip()!r} → 应为 '::: {line.strip()[3:]}'"})

    # Q2: 关闭符缺失
    lines = content.splitlines()
    in_block = False
    block_start = 0
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        if not in_block and re.match(r'^:::\s+query\s*$', stripped):
            in_block = True
            block_start = i
        elif in_block and stripped == ':::':
            in_block = False
    if in_block:
        issues.append({'line': block_start, 'code': 'Q2', 'severity': 'error',
                       'msg': f'::: query 块（line {block_start}）未关闭，缺少结尾 :::'})

    # Q3–Q8: 逐块语义检查
    for block_line, block_body in extract_query_blocks(content):
        params = parse_block_params(block_body)

        if params is None:
            # Q7: YAML 解析失败
            issues.append({'line': block_line, 'code': 'Q7', 'severity': 'error',
                           'msg': f'line {block_line}: query 块 YAML 解析失败（缩进或冒号格式错误）'})
            continue

        # Q3: 未知字段名
        all_known = KNOWN_FILTER_FIELDS | DISPLAY_KEYS | COMPUTED_FIELDS | {'label', 'aliases', 'description'}
        for key in params:
            if key not in all_known:
                issues.append({'line': block_line, 'code': 'Q3', 'severity': 'warning',
                               'msg': f'未知字段名: {key!r}（可能拼写错误，或需添加到 KNOWN_FILTER_FIELDS）'})

        # Q4: 空结果预检（需要 pages.json）
        if pages_json:
            target_type = params.get('type')
            type_any = params.get('type_any') or []
            if isinstance(type_any, str):
                type_any = [type_any]
            all_types = ([target_type] if target_type else []) + type_any

            if all_types:
                entries = [v for v in pages_json.get('pages', {}).values()
                           if v.get('type') in all_types]
                if not entries:
                    issues.append({'line': block_line, 'code': 'Q4', 'severity': 'warning',
                                   'msg': f'type={all_types} 无匹配词条，query 结果为空'})
                else:
                    for key, val in params.items():
                        if key in DISPLAY_KEYS | {'type', 'type_any', 'tags'}:
                            continue
                        if isinstance(val, str) and val.upper() == 'NOT NULL':
                            filled = [e for e in entries if e.get(key)]
                            rate = len(filled) / len(entries) if entries else 0
                            if rate < 0.05:
                                issues.append({'line': block_line, 'code': 'Q4', 'severity': 'error',
                                               'msg': f'字段 {key!r} 覆盖率仅 {rate*100:.0f}%（{len(filled)}/{len(entries)}），结果近乎为空'})
                            elif rate < 0.30:
                                issues.append({'line': block_line, 'code': 'Q4', 'severity': 'warning',
                                               'msg': f'字段 {key!r} 覆盖率 {rate*100:.0f}%（{len(filled)}/{len(entries)}），建议先用 FLD9 补全至 ≥30%'})

        # Q5: display 值合法性
        display = params.get('display')
        if display and display not in VALID_DISPLAY:
            issues.append({'line': block_line, 'code': 'Q5', 'severity': 'error',
                           'msg': f'非法 display 值: {display!r}，合法值: table / list'})

        # Q6: fields 列有效性
        fields = params.get('fields', [])
        if isinstance(fields, list):
            valid_fields = KNOWN_FILTER_FIELDS | COMPUTED_FIELDS | {'label', 'aliases', 'description'}
            for f in fields:
                if f not in valid_fields:
                    issues.append({'line': block_line, 'code': 'Q6', 'severity': 'warning',
                                   'msg': f'fields 列含未知字段: {f!r}（该列可能静默空白）'})

        # Q8: NOT NULL 大小写提示
        for key, val in params.items():
            if isinstance(val, str) and val.lower() == 'not null' and val != 'NOT NULL':
                issues.append({'line': block_line, 'code': 'Q8', 'severity': 'warning',
                               'msg': f'字段 {key!r} 的 NOT NULL 建议统一用大写: NOT NULL'})

    return issues


def get_page_type(path: pathlib.Path) -> str | None:
    """从 frontmatter 读取 type 字段"""
    content = path.read_text(encoding='utf-8')
    if not content.startswith('---'):
        return None
    end = content.find('\n---', 3)
    if end == -1:
        return None
    fm_text = content[3:end]
    m = re.search(r'^type:\s*(\S+)', fm_text, re.MULTILINE)
    return m.group(1) if m else None


def main():
    parser = argparse.ArgumentParser(description='QRY3 query 块 lint 检查')
    parser.add_argument('target', help='文件路径或目录')
    parser.add_argument('--validate-fields', metavar='PAGES_JSON',
                        help='提供 pages.json 路径，启用 Q4 空结果预检')
    parser.add_argument('--type', metavar='PAGE_TYPE',
                        help='仅检查指定 type 的页面（如 list）')
    args = parser.parse_args()

    pages_json = None
    if args.validate_fields:
        try:
            pages_json = json.load(open(args.validate_fields, encoding='utf-8'))
        except Exception as e:
            print(f'警告: 无法加载 {args.validate_fields}: {e}', file=sys.stderr)

    target = pathlib.Path(args.target)
    if target.is_file():
        files = [target]
    else:
        files = sorted(target.glob('*.md'))

    if args.type:
        files = [f for f in files if get_page_type(f) == args.type]

    total_errors = 0
    total_warnings = 0

    for path in files:
        issues = check_file(path, pages_json)
        if not issues:
            continue

        errors = [i for i in issues if i['severity'] == 'error']
        warnings = [i for i in issues if i['severity'] == 'warning']
        total_errors += len(errors)
        total_warnings += len(warnings)

        print(f'\nlint_query_blocks: {path}')
        for issue in sorted(issues, key=lambda x: x['line']):
            severity_tag = '[ERROR]  ' if issue['severity'] == 'error' else '[WARNING]'
            print(f"  {severity_tag} line {issue['line']:4d}  {issue['code']}  {issue['msg']}")
        print(f"  {len(issues)} issues ({len(errors)} errors, {len(warnings)} warnings)")

    if total_errors + total_warnings > 0:
        print(f'\n总计: {total_errors} errors, {total_warnings} warnings，共 {len(files)} 页面')

    sys.exit(1 if total_errors > 0 else 0)


if __name__ == '__main__':
    main()
