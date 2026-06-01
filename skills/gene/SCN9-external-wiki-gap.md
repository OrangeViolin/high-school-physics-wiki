---
id: SCN9-external-wiki-gap
group: SCN
wu: 60
diff_limit: queue.md ≤ 50行新增（一次性批量操作）
sources: [three-body]
applicable: true
origin: three-body 对话记录分析，2026-05（灰机wiki/Wikipedia对比分析发现52个缺失词条经验）
scope: general
tags: [discover, scan, coverage]
born: 2026-05-12
---

# D9 external-wiki-gap — 外部 Wiki 对比缺口分析

**定义**：通过对比外部 wiki（同主题的 Wikipedia 条目列表、粉丝 wiki 索引页等），系统性发现本 wiki 缺少的词条，批量写入队列。这是一种**一次性的大批量发现**，适合项目初期或主要词条建完后的扩充阶段。

## 与 SCN1/SCN8 的区别

| | SCN1/SCN8（内部扫描）| SCN9（外部对比）|
|---|---|---|
| 来源 | corpus 频率/broken link | 外部 wiki 的词条列表 |
| 发现方式 | 语料驱动 | **已知条目对比** |
| 适用时机 | 常规/应急 | **初期规划**或**阶段性扩充** |
| 产出规模 | 5-30 条/次 | 20-100 条/次 |

## 触发条件

- 项目初期，需要快速确立覆盖范围
- 主要词条已基本建完，寻找"粉丝共识中的重要词条"的遗漏
- 用户提供了外部 wiki URL 或 Wikipedia 分类页

## 两类外部来源

### 类型 A：Wikipedia 列表页

适合发现**有规范名称的主要词条**（Wikipedia 通常只收录比较重要的词条）。

```bash
# 用 WebFetch 抓取 Wikipedia 分类或列表页
# 示例：三体系列的 Wikipedia 角色列表
```

**处理流程**：
1. 抓取列表页，提取所有词条名（人物、技术、事件等）
2. 与 `pages.json` 对比，找出缺失词条
3. 对每个缺失词条做 `corpus_search` 验证命中数
4. 按命中数分 P1/P2/P3 写入 queue.md
5. **内容严格来自 corpus**：Wikipedia 描述只作参考，不引用

### 类型 B：粉丝 Wiki 索引页

适合发现**粉丝共识中重要但不在 Wikipedia 的词条**（如文化梗、细节设定、配角）。

**处理流程**：
1. 抓取粉丝 wiki 的分类/索引页（如角色列表、技术列表）
2. 提取所有词条名，与本 wiki 对比
3. 重要性分级：P1（主线事件/主要人物）/ P2（配角/组织）/ P3（存根）
4. 将对比分析保存至项目私有目录（`private/analysis/gap-*.md`）
5. 从最重要的开始批量写入 queue.md

**限制**：粉丝 wiki 内容质量参差不齐，只用作发现缺口，不作内容来源。

## 执行步骤（通用流程）

```bash
# 步骤一：导出已有词条
python3 -c "
import json
data = json.load(open('docs/wiki/pages.json'))
known = set()
for k, v in data['pages'].items():
    known.add(k)
    known.update(v.get('aliases', []))
with open('/tmp/known.txt', 'w') as f:
    f.write('\n'.join(sorted(known)))
print(f'已有: {len(known)} 个词条/别名')
"

# 步骤二：WebFetch 外部页面（见 local/ 配置具体 URL）
# 输出：/tmp/external_terms.txt（每行一个词条名）

# 步骤三：找出缺失词条
comm -23 <(sort /tmp/external_terms.txt) <(sort /tmp/known.txt) > /tmp/gaps.txt
echo "缺失词条: $(wc -l < /tmp/gaps.txt) 个"

# 步骤四：corpus 验证（批量）
while read term; do
  count=$(python3 wiki/scripts/butler/corpus_search.py "$term" --max 3 2>/dev/null | grep -c "^\[PN=")
  echo "$count $term"
done < /tmp/gaps.txt | sort -rn | head -50

# 步骤五：按命中数写入 queue.md
```

## 注意事项

- **内容必须来自 corpus**：外部 wiki 只作发现，内容必须从原文重新写作
- **对比结果保存私有目录**：`private/analysis/` 不发布到 wiki
- **一次性操作**：每个外部 wiki 对同一版本只需对比一次；外部 wiki 更新后可重跑
- **结合 SCN6 质量门**：通用词、单字词经 SCN6 过滤后再入队

## 后置检查

- queue.md 新增 ≥ 20 条有效候选（否则说明外部 wiki 与本 wiki 差异不大）
- 私有目录有对比分析记录（便于日后参考）
- 无已有页面被重复入队
