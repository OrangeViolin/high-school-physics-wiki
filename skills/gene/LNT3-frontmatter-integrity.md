---
id: LNT3-frontmatter-integrity
group: LNT
wu: 10
diff_limit: 每轮全库扫描
sources: [shiji-kb]
scope: general
applicable: true
origin: shiji-kb SKILL_08f/SKILL_10f 实践——lint_skills.py（Skill 文档结构检查）、validate_skill_frontmatter.py（元数据验证）；2026-05 移植
tags: [detect, lint, frontmatter]
born: 2026-05-14
---

# LNT3 frontmatter-integrity — Frontmatter 结构完整性检查

**定义**：检查技能/基因（skill/gene）文件的 frontmatter 结构完整性——YAML 格式、必填字段、字段类型、值域合法性。与 HKP47 互补：HKP47 检查 **wiki 页面** frontmatter，本动作检查 **skill/gene 定义文件** frontmatter。

## 检查维度

```python
LINT_DIMENSIONS = {
    'format': 'YAML 格式——frontmatter 以 --- 正确包裹',
    'required_fields': '必填字段——id/group/wu 等是否存在',
    'field_types': '字段类型——id 为字符串、sources 为列表等',
    'field_values': '值域合法性——scope 值在允许集合内',
}
```

## 字段 Schema

### 基因（gene/）文件

```python
ATOMIC_FIELD_SCHEMA = {
    'id':       {'required': True,  'type': str,
                 'desc': '动作唯一标识，如 LNT3-frontmatter-integrity'},
    'group':    {'required': True,  'type': str,
                 'desc': '前缀分组，如 LNT'},
    'wu':       {'required': True,  'type': (int, str),
                 'desc': '工作单元数'},
    'sources':  {'required': False, 'type': list,
                 'desc': '来源项目列表'},
    'scope':    {'required': False, 'type': str,
                 'enum': ['general', 'classical-chinese', 'literary-fiction',
                          'sci-fi', 'academic-text'],
                 'desc': '适用领域'},
    'applicable': {'required': False, 'type': bool,
                   'desc': '当前项目是否适用'},
}
```

### Skill 文件

```python
SKILL_FIELD_SCHEMA = {
    'name':        {'required': True,  'type': str},
    'description': {'required': True,  'type': str},
    'compatibility': {'required': False, 'type': str},
    'version':     {'required': False, 'type': str},
    'lastUpdated': {'required': False, 'type': str},
}
```

### Meta 文件

```python
META_FIELD_SCHEMA = {
    'name':        {'required': True,  'type': str},
    'description': {'required': True,  'type': str},
}
```

## 检测方法

```python
def validate_frontmatter_format(content: str) -> list[dict]:
    """检查 frontmatter 格式"""
    if not content.startswith('---\n'):
        return [{'type': 'missing_frontmatter'}]
    
    parts = content.split('---\n', 2)
    if len(parts) < 3:
        return [{'type': 'unclosed_frontmatter'}]
    
    issues = []
    fm_text = parts[1]
    
    # 解析 YAML 字段
    fields = {}
    current_key = None
    for line in fm_text.split('\n'):
        if ':' in line:
            key, _, value = line.partition(':')
            fields[key.strip()] = value.strip()
        elif line.startswith('  ') and current_key:
            # 列表续行
            fields[current_key] += line.strip()
    
    return fields
```

### 内容完整性检查

```python
def check_gene_integrity(gene_dir: str) -> dict:
    """检查所有基因文件的 frontmatter 完整性"""
    ATTAINABLE_FIELDS = ['id', 'group', 'wu', 'sources', 'scope', 'applicable']
    report = {field: 0 for field in ATTAINABLE_FIELDS}
    report['_total'] = 0
    
    for md_file in sorted(Path(gene_dir).glob('*.md')):
        if md_file.name == 'README.md':
            continue
        report['_total'] += 1
        content = md_file.read_text()
        fields = parse_frontmatter(content)
        
        for field in ATTAINABLE_FIELDS:
            if field in fields and fields[field]:
                report[field] += 1
    
    for field in ATTAINABLE_FIELDS:
        report[f'{field}_rate'] = round(
            report[field] / report['_total'] * 100, 1
        ) if report['_total'] else 0
    
    return report
```

## 脚本

```bash
# 检查所有技能/基因 frontmatter
python scripts/lint_gene_frontmatter.py --dir skills/

# 仅检查基因
python scripts/lint_gene_frontmatter.py --dir skills/gene/ --type gene

# 仅检查有问题的文件
python scripts/lint_gene_frontmatter.py --dir skills/ --only-issues

# 输出填写率报告
python scripts/lint_gene_frontmatter.py --dir skills/ --report
```

## 输出格式

```
LNT3 报告：Frontmatter 完整性 — YYYY-MM-DD
────────────────────────────────────────
扫描文件: N

基因（N 个）:
  id 字段: N (XX.X%)
  group 字段: N (XX.X%)
  wu 字段: N (XX.X%)
  sources 字段: N (XX.X%)
  scope 字段: N (XX.X%)
  applicable 字段: N (XX.X%)

格式异常:
  缺少 frontmatter: N
  格式错误: N
  必填字段缺失: N

问题清单:
  [file.md] 缺少 id 字段
  [file.md] scope 值不在允许集合内
  ...
────────────────────────────────────────
```

## 与 HKP47 的分工

| 维度 | HKP47 | LNT3 |
|------|-------|------|
| 检查对象 | wiki 页面（pages/*.md） | skill/gene 定义文件 |
| 字段体系 | type/label/description/born/died | id/group/wu/sources/scope/name |
| 检查方式 | 基于 pages.json 注册表 | 直接扫描 .md 文件目录 |
| 输出 | 每页 vs schema 的违规项 | 填写率统计 + 格式错误 |

## WU 说明

10 WU（目录扫描 2 WU + 格式检查 3 WU + 字段填写率 3 WU + 报告生成 2 WU）。
