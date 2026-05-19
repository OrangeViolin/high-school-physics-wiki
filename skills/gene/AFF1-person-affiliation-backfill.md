---
id: AFF1-person-affiliation-backfill
group: AFF
wu: 200
diff_limit: 每轮≤50人回填
sources: [shiji-kb]
scope: academic-text
applicable: true
origin: ai-history wiki 批量为597个人物词条推断并回填affiliation字段；通过正文wikilink提取+职业语境过滤+外部搜索三路合并；affiliation_log.md追踪推断过程；2026-05 实践
tags: []
born: 2026-05-12
---

# AFF1 person-affiliation-backfill — 人物词条 affiliation 批量推断

**定义**：批量扫描 `type=person` 词条的正文 wikilink，通过职业语境过滤识别机构关联，将推断结果写入 frontmatter `affiliation` 字段，并记录到 `affiliation_log.md` 保证可追溯性。

## 与 AFF2 的区别

| | AFF1 | AFF2 |
|--|------|------|
| 目标对象 | type=person 词条 | type=reference 词条 |
| 推断来源 | 正文中的 organization wikilink | 作者名→机构映射+BibTeX元数据 |
| 时间线感知 | 按任职年限区分多机构 | 按发表年份匹配跨机构学者 |

## 推断流程

```python
import re, pathlib, json

# 职业语境关键词（动词+介词，过滤掉"在X工作"之类的非职业提及）
CAREER_VERBS = ['任职', '加入', '就职', '创立', '共同创立', '担任',
                '博士', '博士后', '教授', '研究员', '工程师',
                '在', '于', '主持', '领导', '创始人']

def extract_affiliations_from_content(content: str, org_set: set) -> list:
    """从人物词条正文中提取机构关联"""
    results = []
    lines = content.split('\n')
    
    for line in lines:
        # 跳过 blockquote、标题、frontmatter
        if line.startswith('>') or line.startswith('#') or line.startswith('---'):
            continue
        
        # 提取行内 wikilink 目标
        links = re.findall(r'\[\[([^\]|]+)', line)
        for link in links:
            if link not in org_set:
                continue
            
            # 职业语境验证
            has_career_context = any(verb in line for verb in CAREER_VERBS)
            
            # 年份感知
            year_match = re.search(r'(\d{4})', line)
            year = int(year_match.group(1)) if year_match else None
            
            if has_career_context:
                results.append({'org': link, 'year': year, 'line': line.strip()})
    
    return results

def normalize_affiliation(raw: str, alias_map: dict) -> str:
    """标准化机构名（MIT→麻省理工学院，Google→谷歌等）"""
    return alias_map.get(raw, raw)

def backfill_person_affiliations(pages_dir: str, pages_json: dict,
                                  alias_map: dict, log_file: str,
                                  dry_run: bool = True) -> dict:
    org_set = {slug for slug, info in pages_json.items()
               if info.get('type') == 'organization'}
    
    report = {'processed': 0, 'backfilled': 0, 'skipped': 0}
    
    for slug, info in pages_json.items():
        if info.get('type') != 'person':
            continue
        if info.get('affiliation'):  # 已有则跳过
            continue
        
        content_path = pathlib.Path(f'{pages_dir}/{slug}.md')
        if not content_path.exists():
            continue
        
        content = content_path.read_text()
        affiliations = extract_affiliations_from_content(content, org_set)
        
        if not affiliations:
            # 降级：外部搜索（人工触发，不自动执行）
            report['skipped'] += 1
            continue
        
        # 去重+标准化
        normalized = list(dict.fromkeys(
            normalize_affiliation(a['org'], alias_map) for a in affiliations
        ))
        
        report['processed'] += 1
        
        if not dry_run:
            # 单值→字符串，多值→YAML数组
            value = normalized[0] if len(normalized) == 1 else normalized
            inject_frontmatter_field(slug, 'affiliation', value)
            
            # 记录推断过程
            log_entry = {
                'slug': slug,
                'affiliation': normalized,
                'source': 'wikilink-extract',
                'evidence': [a['line'] for a in affiliations[:3]],
            }
            with open(log_file, 'a') as f:
                import json
                f.write(json.dumps(log_entry, ensure_ascii=False) + '\n')
            
            report['backfilled'] += 1
    
    return report
```

## 多机构处理规则

```python
# 规则1：多值用 YAML 数组（不用逗号字符串）
affiliation: [麻省理工学院, 贝尔实验室]  # ✅
affiliation: "麻省理工学院, 贝尔实验室"  # ❌

# 规则2：时间线区分（人工处理，脚本只提取，不自动按年切割）
# Hinton: ≤2013→多伦多大学，>2013→谷歌
# 脚本提取两个机构，人工确认是否按年份拆分为不同时期词条

# 规则3：期刊/会议名不算 affiliation
SKIP_PATTERNS = ['学报', '期刊', 'Journal', 'Conference', 'Workshop', 'Proceedings']
```

## WU 说明

200 WU（首次全库推断：wikilink扫描 50 WU + 职业语境过滤 60 WU + 外部搜索补充 50 WU + 写入+记录 40 WU）。增量批次 30 WU/50人。
