---
id: FLD8-office-table-name-audit
group: FLD
wu: 40
diff_limit: 每轮≤20个官职页审计
sources: [shiji-kb]
scope: classical-chinese
applicable: true
origin: tongjian wiki H21人名质量审计工具，通过六种误提取模式对官职历任表执行周期性人名质量检查；包含 is_valid_name() 六种过滤条件；2026-05 实践
tags: []
born: 2026-05-12---

# FLD8 office-table-name-audit — 官职历任表人名审计

**定义**：对官职页（type=organization）`## 历任列表` 中的人名执行六维度质量审计，识别规则正则在构建阶段漏过的误提取人名，形成周期性质量巡检机制。

## 与 FIX13 的区别

| | FIX13 office-table-duplicate-scan | FLD8 office-table-name-audit |
|--|----------------------------------|-------------------------------|
| 触发时机 | 发现问题后的修复动作 | 定期（每W周期）主动巡检 |
| 检测对象 | 重复记录 + 明显误提取 | 全量人名六维度审计 |
| 输出 | 修复建议列表 | 质量评分报告 + 历史趋势 |
| 自动修复 | 是（确信的情况） | 否（只报告，人工决策） |

## 六种过滤模式（is_valid_name() 的完整实现）

```python
import re

# 不应出现在人名中的开头字符（动词/介词/地名前缀）
_BAD_START = set('以由充迁除授拜加改赐遥兼权判知守以东西南北中上下内外河江山海')

# 不应出现在人名中的结尾字符（官职词/地名后缀）
_BAD_END = set('使司府院省道州郡县镇关岭塞山河湖')

# 官职词汇（如果人名本身就是官职词，则为误提取）
_POSITION_TERMS = {
    '节度使', '刺史', '都督', '太守', '观察使', '防御使',
    '经略使', '招讨使', '安抚使', '转运使', '留守',
    '侍郎', '尚书', '中书', '门下', '御史', '谏议',
    '翰林', '学士', '将军', '司马', '参军', '判官',
    '宰相', '丞相', '参政', '枢密', '知政', '平章',
    '同平章事', '检校',
}

# 地名/郡县前缀（防止"洛阳"被当作人名）
_COUNTY_PREFIXES = {'洛', '长', '汴', '晋', '魏', '燕', '蜀', '吴', '越', '楚'}

# 人名最大长度（超过4字几乎不是人名）
_MAX_LEN = 4

# 人名最小长度（单字不可靠）
_MIN_LEN = 2

def is_valid_name(name: str) -> tuple[bool, str]:
    """
    六维度人名有效性检查
    返回 (is_valid, reason)
    """
    # 维度1：长度
    if len(name) > _MAX_LEN:
        return False, f'too_long({len(name)})'
    if len(name) < _MIN_LEN:
        return False, f'too_short({len(name)})'
    
    # 维度2：开头字符
    if name[0] in _BAD_START:
        return False, f'bad_start({name[0]})'
    
    # 维度3：结尾字符
    if name[-1] in _BAD_END:
        return False, f'bad_end({name[-1]})'
    
    # 维度4：本身是官职词
    if name in _POSITION_TERMS:
        return False, 'is_position_term'
    
    # 维度5：地名前缀
    if name[0] in _COUNTY_PREFIXES and len(name) == 2:
        return False, f'likely_place({name})'
    
    # 维度6：数字/特殊字符
    if re.search(r'[0-9①②③\[\]（）]', name):
        return False, 'contains_special'
    
    return True, 'valid'
```

## 周期审计流程

```python
def periodic_audit(pages_dir: str, pages_json: dict,
                   audit_log_dir: str) -> dict:
    """
    周期性审计（建议每 W5 反思轮执行一次）
    """
    timestamp = datetime.now().isoformat()
    report = {
        'timestamp': timestamp,
        'pages_audited': 0,
        'total_names': 0,
        'invalid_names': [],
        'quality_score': 0.0,
    }
    
    for slug, info in pages_json.items():
        if info.get('type') not in ['organization', '官职']:
            continue
        
        content_path = pathlib.Path(f'{pages_dir}/{slug}.md')
        if not content_path.exists() or '## 历任列表' not in content_path.read_text():
            continue
        
        content = content_path.read_text()
        report['pages_audited'] += 1
        
        # 提取历任表人名
        names = re.findall(r'\|\s*\[\[([^\]]+)\]\]\s*\|', content)
        report['total_names'] += len(names)
        
        for name in names:
            valid, reason = is_valid_name(name)
            if not valid:
                report['invalid_names'].append({
                    'slug': slug,
                    'name': name,
                    'reason': reason,
                })
    
    total = report['total_names']
    invalid = len(report['invalid_names'])
    report['quality_score'] = (total - invalid) / total if total > 0 else 1.0
    
    # 保存审计日志（追加模式）
    log_file = pathlib.Path(f'{audit_log_dir}/office_name_audit.jsonl')
    with log_file.open('a') as f:
        f.write(json.dumps(report, ensure_ascii=False) + '\n')
    
    return report
```

## WU 说明

40 WU（全量扫描 10 WU + 六维度审计 15 WU + 报告生成 10 WU + 历史趋势分析 5 WU）。
