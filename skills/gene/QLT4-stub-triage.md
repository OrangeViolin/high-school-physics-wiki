---
id: QLT4-stub-triage
group: QLT
wu: 30
diff_limit: 只写 queue.md / queue.md
sources: [shiji-kb]
applicable: true
priority: H-P3（每37轮偏移）
scope: general
tags: [detect, audit, quality]
born: 2026-05-10---

# QLT4 stub-triage — 存根优先级排序

**定义**：重新评估所有 stub 页面的优先级——高引用 stub 升为 P1，长期无人关注的 stub 降为 P3。

## 触发时机

每 37 轮偏移（`round % 37 == 19`）或手动触发。

## 执行步骤

1. 列出所有 stub 页面：
   ```bash
   python3 -c "
   import json
   d = json.load(open('docs/wiki/pages.json'))
   stubs = [k for k,v in d['pages'].items() if v.get('quality')=='stub']
   print(f'stub总数: {len(stubs)}')
   for s in stubs[:20]: print(s)
   "
   ```
2. 与 discover_by_broken_link.py 输出交叉：找出被引用次数 ≥ 3 的 stub
3. 将高引用 stub 升级为 queue.md P1 enrich 任务
4. 记录分析结果

## 后置检查

- queue.md 有新增的高优先级 stub 条目
- 没有修改任何 wiki 页面
