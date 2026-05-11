---
id: SCN7-wanted-pages-scan
group: D
wu: 30
diff_limit: wanted_pages.json + queue.md ≤ 20行新增
sources: [ai-history, honglou, shiji-kb, tongjian, three-body]
applicable: true
origin: shiji-kb 对话记录分析，2026-05
---

# D7 wanted-pages-scan — 红链频率扫描（WantedPages）

**定义**：全库扫描所有 `[[wikilink]]`，统计指向不存在页面的红链频率，生成 WantedPages 排行，并将高频候选批量写入 queue.md。

## 与 SCN1 的区别

| | SCN1-discover | SCN7-wanted-pages-scan |
|---|---|---|
| 触发方式 | 每 11 轮自动 | 按需/大规模写入后 |
| 发现方式 | 语料频率 + broken link 快速扫 | **全库** wikilink 精确统计 |
| 输出 | queue.md 追加若干条目 | `wanted_pages.json` 全量排行榜 + queue.md |
| 适用时机 | 常规运行 | 批量建页/迁移操作之后，作为后效检查 |

## 触发时机

以下情况后应运行 SCN7：

1. BLK 类批量操作（BLK3/BLK4/BLK5/BLK6）完成后
2. 大量新页面建立后（如一次建 ≥ 50 页）
3. 大规模 wikilink 化之后

## 执行步骤

```bash
# 生成完整 WantedPages 排行（全库扫描）
python3 wiki/scripts/butler/discover_wanted.py --top 100 --output-json wiki/public/data/wanted_pages.json

# 查看结果
python3 -c "
import json
data = json.load(open('wiki/public/data/wanted_pages.json'))
for item in data[:20]:
    print(f\"{item['count']:3d} 次  [[{item['slug']}]]\")
"
```

2. 对结果应用 SCN6 质量门（过滤通用词/单字词）
3. 写入 queue.md：

```markdown
- [ ] P1 create | 词条A | person | 红链 ×15 次（大规模建页后WantedPages #1）
- [ ] P1 create | 词条B | concept | 红链 ×12 次
- [ ] P2 create | 词条C | event | 红链 ×5 次
```

## 入队阈值

| 引用次数 | 优先级 |
|---------|--------|
| ≥ 10 次 | P1 |
| 5–9 次  | P2 |
| 3–4 次  | P3 |
| < 3 次  | 不入队 |

## 后置检查

- `wanted_pages.json` 已更新（内容数量与扫描结果一致）
- queue.md 新增条目已去重（不重复录入已在队列中的词条）
- 未将已有页面加入队列

## 规律：批量操作的后效

> shiji-kb 经验：BLK6（外链迁移）将 604 个文件的旧外链改成 wikilink 后，SCN7 扫描发现 `[[齐]]`（93 入链）、`[[楚]]`（84 入链）等立即跃升为高优候选——这是批量操作的自然"后效"，应标准化为 BLK 操作的收尾步骤。
