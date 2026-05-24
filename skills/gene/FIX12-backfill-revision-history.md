---
id: FIX12-backfill-revision-history
group: FIX
wu: 25
diff_limit: 每轮≤200页回填
sources: [shiji-kb]
scope: general
applicable: true
origin: tongjian wiki backfill_recent.py批量为历史修改记录添加 recent/history 修订条目；解决早期词条缺失修订历史的问题；2026-05 实践
tags: [fix, history, recent, batch, edit]
born: 2026-05-12
---

# FIX12 backfill-revision-history — 批量回填修订历史

**定义**：通过解析 git log 提取历史提交中对页面文件的修改记录，逆向重建缺失的 `recent/` 和 `history/` 修订条目，使早期词条的修订历史完整化。

## 问题背景

Wiki 的修订追踪系统依赖每次页面写入时同步生成 `recent/<slug>.jsonl` 和 `history/<slug>.jsonl` 条目。但早期建立的词条（butler 系统上线之前）没有经过此流程，导致：
- `recent/` 目录缺少这些词条的修改记录
- `history/<slug>.jsonl` 文件不存在或为空
- 修订历史统计不准确

## 回填流程

```python
import subprocess, json, pathlib, re
from datetime import datetime

def get_git_log_for_file(slug: str, pages_dir: str) -> list:
    """从 git log 提取指定页面文件的修改历史"""
    filepath = f'{pages_dir}/{slug}.md'
    result = subprocess.run(
        ['git', 'log', '--follow', '--format=%H|%ai|%s', '--', filepath],
        capture_output=True, text=True
    )
    entries = []
    for line in result.stdout.strip().split('\n'):
        if not line:
            continue
        parts = line.split('|', 2)
        if len(parts) == 3:
            entries.append({
                'commit': parts[0][:12],
                'date': parts[1],
                'message': parts[2],
            })
    return entries

def backfill_page_history(slug: str, pages_dir: str, history_dir: str, recent_dir: str):
    """为单个页面回填修订历史"""
    history_file = pathlib.Path(f'{history_dir}/{slug}.jsonl')
    
    # 获取 git 历史
    git_entries = get_git_log_for_file(slug, pages_dir)
    if not git_entries:
        return 0
    
    # 读取已有历史（避免重复）
    existing_commits = set()
    if history_file.exists():
        for line in history_file.read_text().strip().split('\n'):
            if line:
                try:
                    entry = json.loads(line)
                    existing_commits.add(entry.get('commit', ''))
                except:
                    pass
    
    # 追加缺失的历史条目
    new_entries = [e for e in git_entries if e['commit'] not in existing_commits]
    if not new_entries:
        return 0
    
    with history_file.open('a') as f:
        for entry in reversed(new_entries):  # 按时间顺序追加
            record = {
                'slug': slug,
                'commit': entry['commit'],
                'date': entry['date'],
                'summary': entry['message'],
                'source': 'git-backfill',
            }
            f.write(json.dumps(record, ensure_ascii=False) + '\n')
    
    return len(new_entries)

def backfill_all(pages_dir: str, history_dir: str, recent_dir: str,
                 dry_run: bool = False) -> dict:
    report = {'total_pages': 0, 'backfilled': 0, 'total_entries': 0}
    
    for page_file in pathlib.Path(pages_dir).rglob('*.md'):
        slug = page_file.stem
        report['total_pages'] += 1
        
        history_file = pathlib.Path(f'{history_dir}/{slug}.jsonl')
        # 只回填缺失或极少条目的页面
        if history_file.exists():
            lines = [l for l in history_file.read_text().split('\n') if l.strip()]
            if len(lines) >= 3:  # 已有足够历史，跳过
                continue
        
        if not dry_run:
            count = backfill_page_history(slug, pages_dir, history_dir, recent_dir)
            if count > 0:
                report['backfilled'] += 1
                report['total_entries'] += count
    
    return report
```

## affiliation 标注回填（扩展用法）

```python
# 除修订历史外，FIX12 模式也适用于批量回填 frontmatter 字段
# 例如 affiliation_log.md 记录的 affiliation 推断过程

def backfill_frontmatter_field(slug: str, field: str, value: str):
    """为指定词条回填 frontmatter 字段（通过 edit_page.py）"""
    # 读取当前内容
    content = read_page(slug)
    if f'{field}:' in content.split('---')[1]:
        return False  # 已有该字段
    
    # 在 frontmatter 末尾插入字段
    # 通过 edit_page.py 写入（遵守页面写入铁律）
    inject_frontmatter_field(slug, field, value)
    return True
```

## 与 HKP 系列的区别

- **HKP52**（domain-field-backfill）：回填特定领域语义字段（cat/dynasty/event_type）
- **FIX12**：回填基础设施层面的修订历史记录，与页面内容无关

## WU 说明

25 WU（git log 解析 10 WU + 去重比较 5 WU + 历史文件写入 10 WU）。每额外100页 +5 WU。
