#!/usr/bin/env python3
"""
lint_gene_frontmatter.py — Gene / Skill 基础设施文件 Frontmatter 结构完整性检查

从 shiji-kb lint_skills.py / validate_skill_frontmatter.py 中提炼的通用规则：

检查维度：
  1. YAML 格式（--- 包裹）
  2. 必填字段存在性
  3. 字段类型正确性
  4. 值域合法性（scope、applicable 等）

用法：
  python3 wiki/scripts/lint_gene_frontmatter.py                          # 全库扫描
  python3 wiki/scripts/lint_gene_frontmatter.py --type gene            # 仅基因
  python3 wiki/scripts/lint_gene_frontmatter.py --type skill             # 仅 skill
  python3 wiki/scripts/lint_gene_frontmatter.py --only-issues            # 仅显示问题
  python3 wiki/scripts/lint_gene_frontmatter.py --report                 # 填写率报告
  python3 wiki/scripts/lint_gene_frontmatter.py --format json            # JSON 输出
"""

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILLS_DIR = ROOT / "skills"
ATOMIC_DIR = SKILLS_DIR / "gene"
SKILL_DIRS = [SKILLS_DIR, SKILLS_DIR / "butler"]

# ── Schema ──────────────────────────────────────────────────────

SCOPE_VALUES = {
    "general", "classical-chinese", "literary-fiction",
    "sci-fi", "academic-text",
}

GENE_FIELD_SCHEMA = {
    "id":          {"required": True,  "type": str,  "desc": "动作唯一标识"},
    "group":       {"required": True,  "type": str,  "desc": "前缀分组"},
    "wu":          {"required": True,  "type": (int, str), "desc": "工作单元数"},
    "diff_limit":  {"required": False, "type": str,  "desc": "差异限制说明"},
    "sources":     {"required": False, "type": list, "desc": "来源项目列表"},
    "scope":       {"required": False, "type": str,  "enum": SCOPE_VALUES, "desc": "适用领域"},
    "applicable":  {"required": False, "type": bool, "desc": "当前项目是否适用"},
    "origin":      {"required": False, "type": str,  "desc": "来源说明"},
}

SKILL_FIELD_SCHEMA = {
    "name":          {"required": True,  "type": str, "desc": "Skill 唯一名称"},
    "description":   {"required": True,  "type": str, "desc": "Skill 描述"},
    "compatibility": {"required": False, "type": str, "desc": "兼容性说明"},
    "version":       {"required": False, "type": str, "desc": "版本号"},
    "lastUpdated":   {"required": False, "type": str, "desc": "最后更新日期"},
}

# ── Frontmatter 解析 ────────────────────────────────────────────


def parse_frontmatter(content: str) -> tuple[dict | None, list[dict]]:
    """
    解析 markdown 文件的 frontmatter。
    返回 (fields_dict, errors)，errors 中的每项为 {"type": ..., "msg": ...}。
    """
    errors = []
    if not content.startswith("---\n"):
        # 尝试检查是否以 --- 开头但不一定在行首
        lines = content.split("\n")
        if lines and lines[0].strip() == "---":
            pass  # 容错：--- 前有 BOM 或空白
        else:
            return None, [{"type": "missing_frontmatter", "msg": "文件不以 --- 开头"}]

    parts = content.split("---\n", 2)
    if len(parts) < 3:
        return None, [{"type": "unclosed_frontmatter", "msg": "缺少闭合 ---"}]

    fm_text = parts[1].strip()
    if not fm_text:
        return {}, [{"type": "empty_frontmatter", "msg": "frontmatter 为空"}]

    return _parse_yaml_like(fm_text, errors)


def _parse_yaml_like(text: str, errors: list[dict]) -> tuple[dict, list[dict]]:
    """
    简易 YAML 解析（仅处理简单键值对、列表、多行值）。
    完整 YAML 解析可换用 PyYAML，此处保持无依赖。
    """
    fields = {}
    current_key = None
    current_value_lines = []
    in_list = False
    list_buffer = []

    for line in text.split("\n"):
        stripped = line.strip()

        # 多行值续行（缩进文本）
        if current_key and not stripped.startswith("-") and ":" not in line and line.startswith("  "):
            current_value_lines.append(stripped)
            continue

        # 保存前一个多行值
        if current_key and current_value_lines:
            fields[current_key] = " ".join(current_value_lines)
            current_value_lines = []

        # 列表项
        if stripped.startswith("- "):
            in_list = True
            list_buffer.append(stripped[2:].strip())
            continue
        else:
            if in_list and list_buffer:
                if current_key:
                    fields[current_key] = list_buffer
                list_buffer = []
                in_list = False

        # 新键值对
        if ":" in line:
            key, _, value = line.partition(":")
            current_key = key.strip()
            value = value.strip()

            # 跳过括号中的空值标记
            if value in ("", "''", '""'):
                value = None

            # 类型推断
            if value is None:
                fields[current_key] = None
            elif value.startswith("[") and value.endswith("]"):
                # 内联列表 [a, b, c]
                items = [v.strip().strip("'\"") for v in value[1:-1].split(",") if v.strip()]
                fields[current_key] = items
            elif value.lower() == "true":
                fields[current_key] = True
            elif value.lower() == "false":
                fields[current_key] = False
            elif value.isdigit():
                fields[current_key] = int(value)
            else:
                fields[current_key] = value

            current_key = None  # 已处理
            continue

        # 空行重置状态
        if not stripped:
            current_key = None
            current_value_lines = []

    # 收尾
    if in_list and list_buffer and current_key:
        fields[current_key] = list_buffer

    # 检查多行值中的未定义字段（类似 tags: 后面跟多行 - item）
    # 这在简易解析中不做复杂处理

    return fields, errors


# ── 校验 ────────────────────────────────────────────────────────


def validate_fields(fields: dict | None, schema: dict, filename: str) -> list[dict]:
    """根据 schema 校验字段"""
    issues = []
    if fields is None:
        return issues

    for field, rules in schema.items():
        value = fields.get(field)

        # 必填检查
        if rules.get("required") and (value is None or value == ""):
            issues.append({
                "file": filename,
                "type": "missing_required_field",
                "field": field,
                "msg": f"缺少必填字段: {field}",
            })
            continue

        if value is None or value == "":
            continue

        # 类型检查
        expected_type = rules.get("type")
        if expected_type and not isinstance(value, expected_type):
            issues.append({
                "file": filename,
                "type": "field_type_error",
                "field": field,
                "msg": f"字段 {field} 应为 {expected_type.__name__}，实际为 {type(value).__name__} (值: {value!r})",
                "expected": expected_type.__name__,
                "actual": type(value).__name__,
            })
            continue

        # 枚举检查
        enum_values = rules.get("enum")
        if enum_values and isinstance(value, str) and value not in enum_values:
            issues.append({
                "file": filename,
                "type": "field_value_error",
                "field": field,
                "msg": f"字段 {field} 值 '{value}' 不在允许集合 {sorted(enum_values)} 中",
                "value": value,
                "allowed": sorted(enum_values),
            })

    return issues


# ── 文件收集 ────────────────────────────────────────────────────


def collect_gene_files() -> list[Path]:
    """收集所有基因 markdown 文件"""
    files = []
    if ATOMIC_DIR.exists():
        for f in sorted(ATOMIC_DIR.glob("*.md")):
            if f.name != "README.md":
                files.append(f)
    return files


def collect_skill_files() -> list[Path]:
    """收集所有 skill markdown 文件"""
    files = []
    for d in SKILL_DIRS:
        if d.exists():
            for f in sorted(d.glob("*.md")):
                if f.name != "README.md":
                    files.append(f)
    return files


# ── 扫描与报告 ──────────────────────────────────────────────────


def scan_files(files: list[Path], schema: dict, label: str) -> dict:
    """扫描一组文件，返回校验结果"""
    result = {
        "label": label,
        "total": len(files),
        "fields": {},
        "issues": [],
        "file_issues_count": 0,
        "ok_count": 0,
    }

    # 初始化字段计数器
    for field, rules in schema.items():
        result["fields"][field] = {"required": rules.get("required", False), "filled": 0, "total": len(files)}

    for md_file in files:
        content = md_file.read_text(encoding="utf-8")
        fields, parse_errors = parse_frontmatter(content)
        file_issues = list(parse_errors)

        if fields is not None:
            file_issues.extend(validate_fields(fields, schema, md_file.name))

            # 统计字段填写
            for field, rules in schema.items():
                value = fields.get(field)
                if value is not None and value != "":
                    result["fields"][field]["filled"] += 1

        if file_issues:
            result["file_issues_count"] += 1
            result["issues"].extend(file_issues)
        else:
            result["ok_count"] += 1

    return result


def compute_fill_rates(results: list[dict]) -> dict:
    """计算整体填写率"""
    combined = {}
    for r in results:
        for field, stats in r["fields"].items():
            total = stats["total"]
            filled = stats["filled"]
            combined[field] = {
                "filled": filled,
                "total": total,
                "rate": round(filled / total * 100, 1) if total else 0,
                "required": stats.get("required", False),
            }
    return combined


def generate_report(results: list[dict]) -> str:
    """生成格式化的报告文本"""
    all_issues = []
    for r in results:
        all_issues.extend(r["issues"])

    type_counts = Counter(i["type"] for i in all_issues)
    total_files = sum(r["total"] for r in results)
    total_issues = len(all_issues)

    lines = []
    lines.append("LNT3 报告：Frontmatter 完整性")
    lines.append("━" * 40)
    lines.append(f"扫描日期: {date.today().isoformat()}")
    lines.append(f"扫描文件: {total_files}")
    lines.append("")

    for r in results:
        lines.append(f"{r['label']}（{r['total']} 个）:")
        for field, stats in r["fields"].items():
            req = "必填" if stats["required"] else "可选"
            lines.append(f"  {field} [{req}]: {stats['filled']}/{stats['total']} ({round(stats['filled']/stats['total']*100, 1) if stats['total'] else 0}%)")
        if r["total"] > 0:
            ok_pct = round(r["ok_count"] / r["total"] * 100, 1)
            lines.append(f"  完全合规: {r['ok_count']}/{r['total']} ({ok_pct}%)")
        lines.append("")

    lines.append("格式异常:")
    lines.append(f"  缺少 frontmatter: {type_counts.get('missing_frontmatter', 0)}")
    lines.append(f"  格式错误: {type_counts.get('unclosed_frontmatter', 0)}")
    lines.append(f"  必填字段缺失: {type_counts.get('missing_required_field', 0)}")
    lines.append(f"  字段类型错误: {type_counts.get('field_type_error', 0)}")
    lines.append(f"  值域错误: {type_counts.get('field_value_error', 0)}")
    lines.append("")

    if all_issues:
        lines.append("问题清单:")
        for issue in all_issues:
            loc = issue.get("file", "?")
            if issue["type"] == "missing_required_field":
                lines.append(f"  [{loc}] 缺少必填字段: {issue['field']}")
            elif issue["type"] == "field_type_error":
                lines.append(f"  [{loc}] {issue['msg']}")
            elif issue["type"] == "field_value_error":
                lines.append(f"  [{loc}] {issue['msg']}")
            elif issue["type"] == "missing_frontmatter":
                lines.append(f"  [{loc}] 缺少 frontmatter")
            elif issue["type"] == "unclosed_frontmatter":
                lines.append(f"  [{loc}] 缺少闭合 ---")
            elif issue["type"] == "empty_frontmatter":
                lines.append(f"  [{loc}] frontmatter 为空")
            else:
                lines.append(f"  [{loc}] {issue.get('msg', issue['type'])}")
        lines.append("")

    lines.append("━" * 40)
    return "\n".join(lines)


# ── 主入口 ──────────────────────────────────────────────────────


def main():
    parser = argparse.ArgumentParser(description="Skill/Atomic 文件 Frontmatter 结构完整性检查")
    parser.add_argument("--type", choices=["gene", "skill", "all"], default="all")
    parser.add_argument("--only-issues", action="store_true", help="仅显示有问题的文件")
    parser.add_argument("--report", action="store_true", help="输出填写率报告")
    parser.add_argument("--format", choices=["text", "json"], default="text")
    parser.add_argument("--skills-dir", default=str(SKILLS_DIR))
    args = parser.parse_args()

    skills_dir = Path(args.skills_dir)
    if not skills_dir.exists():
        print(f"[ERROR] 目录不存在: {skills_dir}", file=sys.stderr)
        sys.exit(1)

    results = []

    if args.type in ("gene", "all"):
        gene_files = collect_gene_files()
        result = scan_files(gene_files, GENE_FIELD_SCHEMA, "基因")
        results.append(result)

    if args.type in ("skill", "all"):
        skill_files = collect_skill_files()
        result = scan_files(skill_files, SKILL_FIELD_SCHEMA, "Skill")
        results.append(result)

    if args.format == "json":
        all_issues = [i for r in results for i in r["issues"]]
        fill_rates = compute_fill_rates(results)
        output = {
            "date": date.today().isoformat(),
            "total_files": sum(r["total"] for r in results),
            "results": results,
            "fill_rates": fill_rates,
            "total_issues": len(all_issues),
            "issues": all_issues if not args.only_issues else [i for i in all_issues if i["type"] != "missing_required_field"],
        }
        print(json.dumps(output, ensure_ascii=False, indent=2))
    else:
        print(generate_report(results))


if __name__ == "__main__":
    main()
