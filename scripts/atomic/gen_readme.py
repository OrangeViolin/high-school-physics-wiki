#!/usr/bin/env python3
"""Generate updated atomic README.md with scope columns."""
import re, os
from pathlib import Path

ATOMIC_DIR = Path(__file__).resolve().parent.parent.parent / "skills" / "atomic"
README_PATH = ATOMIC_DIR / "README.md"

# ── 1. Read all atomic files to extract scope ──
scope_map = {}
for f in sorted(ATOMIC_DIR.glob("*.md")):
    if f.name in ("README.md",):
        continue
    content = f.read_text(encoding="utf-8")
    m = re.search(r"^scope:\s*(\S+)", content, re.MULTILINE)
    if m:
        scope_map[f.stem] = m.group(1)

# ── 2. Collect description + WU from current README tables ──
# Pattern: | SLUG | WU | DESCRIPTION | STATUS/scope |
# We need to extract (slug, wu, desc, status) from sections that use "本项目"
# and sections that already use "scope"

table_rows = {}  # slug -> (wu, desc, status)
slug_order = []  # maintain order

with open(README_PATH) as f:
    lines = f.readlines()

# Parse all table rows across the file
slug_counts = {}
for line in lines:
    line_stripped = line.strip()
    if line_stripped.startswith("|") and not line_stripped.startswith("|---"):
        # Extract first 4 columns: file, WU, desc, status
        cols = [c.strip() for c in line_stripped.split("|")[1:-1]]
        if len(cols) >= 4:
            slug = cols[0].strip()
            wu = cols[1].strip()
            desc = cols[2].strip()
            status = cols[3].strip()
            # Only process known atomic action slugs
            if slug in scope_map:
                table_rows[slug] = (wu, desc, status)
                slug_order.append(slug)

# ── 3. Build per-prefix sections ──
prefixes = [
    ("AFF", "机构关联管理"),
    ("APP", "应用构造（渲染、游戏化、语义搜索）"),
    ("BLK", "批量操作（BLK1-10）"),
    ("CHK", "质检清单"),
    ("COR", "语料校勘（古籍文本校正、句读、翻译等）"),
    ("EVT", "事件提取（事件识别、年代审查、动词标注等）"),
    ("FIX", "错误修复（P0 最高优先级）"),
    ("FLD", "字段/标签维护"),
    ("HKP", "内务运维"),
    ("IMG", "配图"),
    ("KLG", "知识库管驭（颗粒度、覆盖度、成本、质量）"),
    ("LNK", "链接管理"),
    ("LNT", "格式检查（段落格式、标点质量、frontmatter 完整性）"),
    ("MEA", "度量统计（覆盖度、内容深度）"),
    ("MTD", "方法论（MTD1-4）"),
    ("NER", "实体消歧与分类（人名消歧、地名/官职分类等）"),
    ("NEW", "新建页面（不含 enrich 类）"),
    ("ONT", "本体构造（分类树、OWL/RDF本体升格）"),
    ("PRJ", "项目管理（Issue、Git、CHANGELOG、成本统计）"),
    ("PRE", "数据库构建等原子预处理步骤（PRE1-11）"),
    ("QLT", "质量审计"),
    ("QUO", "引文标注（QUO1-19）"),
    ("RCH", "深化丰富（从 NEW 迁出）"),
    ("RSN", "逻辑推理（生卒年推断、矛盾检测、可信度评估）"),
    ("REL", "关系构建（事件/人物/实体关系、SPO三元组）"),
    ("CRR", "实体审查纠错"),
    ("RFT", "重构整理"),
    ("RHT", "修辞标注"),
    ("RUL", "规则积累"),
    ("SAF", "项目安全配置（deny 列表、Git 安全）"),
    ("SCN", "扫描发现（SCN1-19）"),
    ("STC", "结构分析（篇章关系、词法、指代消解等）"),
]

def gen_table(prefix, use_scope_col=True):
    """Generate markdown table for a prefix section."""
    action_files = [f.stem for f in sorted(ATOMIC_DIR.glob(f"{prefix}*.md"))]

    if use_scope_col:
        result = "| 文件 | WU | 说明 | scope |\n|------|-----|------|-------|\n"
    else:
        result = "| 文件 | WU | 说明 | 本项目 |\n|------|-----|------|-------|\n"

    for slug in action_files:
        if slug not in scope_map:
            continue
        scope = scope_map[slug]
        wu, desc, _ = table_rows.get(slug, ("?", "?", "?"))
        if use_scope_col:
            result += f"| {slug} | {wu} | {desc} | {scope} |\n"
        else:
            # Keep original status
            result += f"| {slug} | {wu} | {desc} | {'?'} |\n"
    return result

# Determine which sections already use scope vs 本项目
scope_sections = {"APP", "COR", "EVT", "KLG", "MEA", "LNT", "NER", "ONT", "PRJ", "RSN", "REL", "SAF", "STC"}

# ── 4. Generate output ──
output = []
current_prefix = None
in_table = False
table_header_lines = 0

# Write the header and sections
# We'll construct the whole file

# Part 1: File header (lines 1-3)
output.append("# atomic/ — 原子任务定义库")
output.append("")
output.append("原子任务库，收录来自所有 wiki 项目（ai-history、honglou、tongjian、three-body、shiji-kb）的标准化原子动作定义。")
output.append("")
output.append("## 设计原则")
output.append("")
output.append("1. **通用性**：每个动作文件描述的是跨项目通用的逻辑，不含项目特定配置")
output.append("2. **完备性**：即使本项目不适用的动作也收录（`applicable: false`），方便迁移参考")
output.append("3. **前缀约定**：均为三字母缩写，取自英文动词/名词的首辅音字母")
output.append("4. **local 覆盖**：本项目的特殊设定放在 `local/` 子目录")
output.append("")

# Prefix table
prefixes_data = [
    ("AFF", "Affiliation", "4", "机构关联管理"),
    ("APP", "Application", "4", "应用构造（渲染、游戏化、语义搜索）"),
    ("BLK", "Bulk", "10", "批量操作（BLK1-10）"),
    ("CHK", "Checklist", "4", "质检清单"),
    ("COR", "Corpus", "8", "语料校勘（古籍文本校正、句读、翻译等）"),
    ("EVT", "Event", "4", "事件提取（事件识别、年代审查、动词标注等）"),
    ("FIX", "Fix", "21", "错误修复（FIX1-21）"),
    ("FLD", "Field", "8", "字段/标签维护"),
    ("HKP", "HouseKeePing", "23", "内务运维"),
    ("IMG", "Image", "9", "配图（IMG1-8）"),
    ("KLG", "KnowLedGe", "6", "知识库管驭（颗粒度、覆盖度、成本、质量）"),
    ("LNK", "LinK", "17", "链接管理"),
    ("LNT", "Lint", "3", "格式检查（段落格式、标点质量、frontmatter 完整性）"),
    ("MEA", "Measure", "1", "度量统计（覆盖度、内容深度）"),
    ("MTD", "Method", "3", "方法论（MTD1-4）"),
    ("NER", "Named Entity Recognition", "7", "实体消歧与分类（人名消歧、地名/官职分类等）"),
    ("NEW", "New/Enrich/Write", "26", "新建页面（不含 enrich 类）"),
    ("ONT", "Ontology", "2", "本体构造（分类树、OWL/RDF本体升格）"),
    ("PRJ", "Project", "6", "项目管理（Issue、Git、CHANGELOG、成本统计）"),
    ("PRE", "Preprocessing", "11", "数据库构建等原子预处理步骤（PRE1-11）"),
    ("QLT", "Quality", "9", "质量审计"),
    ("QUO", "Quotation", "19", "引文标注（QUO1-19）"),
    ("RCH", "enRich", "8", "深化丰富（从 NEW 迁出）"),
    ("RSN", "Reasoning", "5", "逻辑推理（生卒年推断、矛盾检测、可信度评估）"),
    ("REL", "Relation", "5", "关系构建（事件/人物/实体关系、SPO三元组）"),
    ("CRR", "CoRRect", "5", "实体审查纠错"),
    ("RFT", "Refactor", "9", "重构整理"),
    ("RHT", "RHetoric", "1", "修辞标注"),
    ("RUL", "Rule", "1", "规则积累"),
    ("SAF", "SAFety", "1", "项目安全配置（deny 列表、Git 安全）"),
    ("SCN", "SCaN", "19", "扫描发现（SCN1-19）"),
    ("STC", "STruCture", "8", "结构分析（篇章关系、词法、指代消解等）"),
]

output.append("## 前缀体系")
output.append("")
output.append("| 前缀 | 全称 | 文件数 | 说明 |")
output.append("|------|------|--------|------|")
for p, full, count, desc in prefixes_data:
    output.append(f"| {p} | **{full}** | {count} | {desc} |")
output.append("")

# Scope table
output.append("## scope 字段")
output.append("")
output.append("每个原子动作的 `scope` 字段声明该动作适用的文档类型：")
output.append("")
output.append("| 值 | 说明 | 适用项目 |")
output.append("|------|------|---------|")
output.append("| `general` | 通用，适用于所有 wiki 项目 | 所有项目 |")
output.append("| `classical-chinese` | 古籍文本处理专用 | shiji-kb, tongjian |")
output.append("| `literary-fiction` | 文学虚构类作品 | honglou, three-body |")
output.append("| `sci-fi` | 科幻类作品 | three-body |")
output.append("| `academic-text` | 学术/教科书类 | ai-history |")
output.append("")
output.append("## 动作索引")
output.append("")

# Generate each section
for prefix, desc in [
    ("AFF", "机构关联管理"),
    ("APP", "应用构造"),
    ("BLK", "批量操作"),
    ("CHK", "质检清单"),
    ("COR", "语料校勘"),
    ("EVT", "事件提取"),
    ("FIX", "错误修复（P0 最高优先级）"),
    ("FLD", "字段/标签维护"),
    ("HKP", "内务运维"),
    ("IMG", "配图"),
    ("KLG", "知识库管驭"),
    ("LNK", "链接管理"),
    ("LNT", "格式检查"),
    ("MEA", "度量统计"),
    ("MTD", "方法论"),
    ("NER", "实体消歧与分类"),
    ("NEW", "新建内容"),
    ("ONT", "本体构造"),
    ("PRJ", "项目管理"),
    ("PRE", "预处理"),
    ("QLT", "质量审计"),
    ("QUO", "引文标注"),
    ("RCH", "深化丰富"),
    ("RSN", "逻辑推理"),
    ("REL", "关系构建"),
    ("CRR", "实体审查纠错"),
    ("RFT", "重构整理"),
    ("RHT", "修辞标注"),
    ("RUL", "规则积累"),
    ("SAF", "项目安全"),
    ("SCN", "扫描发现"),
    ("STC", "结构分析"),
]:
    use_scope = prefix in scope_sections
    output.append(f"### {prefix} · {desc}")
    output.append("")
    output.append(gen_table(prefix, use_scope_col=use_scope))
    output.append("")

# Footer
output.append("**图例**：✅ 适用 | ⚠️ 部分适用 | ❌ 不适用")
output.append("")
output.append("> **废弃文件**：`FIX6-fix-emdash.md` 已废弃，功能合并入 `HKP31-fix-dash-density`。")
output.append("")

print("".join(output))
