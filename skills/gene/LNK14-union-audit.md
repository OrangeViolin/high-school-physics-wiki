---
id: LNK14-union-audit
group: LNK
wu: 30
diff_limit: 每轮≤10页
sources: [shiji-kb]
scope: general
applicable: true
origin: shiji-kb 对话记录全量分析，2026-05（发现23处REDIRECT前未完成内容并入的经验）
tags: [detect, audit, wikilink, edit]
born: 2026-05-12---

# LNK14 union-audit — REDIRECT 合并完整性审计

**定义**：审计 wiki 中现有 REDIRECT 页面，检查被重定向的来源页在改为 REDIRECT 前是否已将**独有内容**完整并入目标页，发现并修复"内容孤岛"式的不完整合并。

## 问题来源

当页面 A 被合并到页面 B 并改为 REDIRECT 时，正确流程是：
1. 将 A 中 B 没有的内容先 append 到 B
2. 再将 A 改为 REDIRECT

但实践中常跳过步骤 1，导致 A 的独有内容（引文、别名、描述、关联词条）永久丢失。

## 与 HKP15-deduplicate 的区别

| | HKP15-deduplicate | LNK14-union-audit |
|---|---|---|
| 时机 | **建立** REDIRECT 前 | **已有** REDIRECT 的事后审计 |
| 方向 | 防患于未然 | 发现并修复遗漏 |
| 操作 | 合并+REDIRECT | 审计→补回缺失内容 |

## 触发条件

- 发现某 REDIRECT 页面在历史 git 提交中曾有实质内容
- HKP10（全库健康扫描）发现 REDIRECT 数量异常增加
- 定期内务审计（每 50 轮一次）

## 执行步骤

### 步骤一：列出所有 REDIRECT 页

```bash
python3 -c "
import json, pathlib
data = json.load(open('docs/wiki/pages.json'))
redirects = [(k, v.get('redirect_to','')) for k,v in data['pages'].items() if v.get('type')=='redirect']
print(f'共 {len(redirects)} 个REDIRECT页')
for src, dst in redirects[:20]:
    print(f'  {src} → {dst}')
"
```

### 步骤二：检查每个 REDIRECT 的历史内容

```bash
# 查看该页面在改为 REDIRECT 前的最后一个实质版本
git log --all --oneline -- ':(glob)docs/wiki/pages/**/来源页.md' | head -5
git show COMMIT_HASH:$(find docs/wiki/pages -name "来源页.md" | head -1) | head -50
```

判断：来源页的以下内容是否已在目标页中：
- [ ] 独有引文（blockquote + PN）
- [ ] 独有别名
- [ ] 独有描述信息
- [ ] 独有的"相关词条"链接

### 步骤三：补回缺失内容

```bash
# 将来源页独有内容 append 到目标页
python3 wiki/scripts/edit_page.py 目标页 - --summary "LNK14: union审计补回来源页独有内容" --author butler --enrich << 'EOF'
[来源页的独有引文/相关词条等]
EOF
```

### 步骤四：记录审计结果

将审计结果写入 `wiki/memory/union-audit-log.md`：
- 已审计的 REDIRECT 列表
- 发现并补回内容的记录
- 无问题的确认记录

## 注意事项

- **REDIRECT 本身不删除**：即使发现内容损失，也不还原来源页，只补充目标页
- **优先审计近期 REDIRECT**：最近 30 天建立的 REDIRECT 遗漏率最高
- **区分"空页转 REDIRECT"和"有内容页转 REDIRECT"**：前者无需审计
- **自动化限制**：git 历史检索较慢，每轮人工审计 5-10 个即可

## WU 说明

30 WU（含 git 历史检索 15 WU + 内容比对 10 WU + 补回 5 WU）。批量审计时每轮处理 5-10 个。
