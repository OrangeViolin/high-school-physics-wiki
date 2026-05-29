---
id: SCN1-discover
group: SCN
wu: 50
diff_limit: queue.md 10行
sources: [shiji-kb]
applicable: true
scope: general
tags: [discover, scan, wikilink, batch]
born: 2026-05-10
consumes: data/scan_blacklist.txt
---

# SCN1 discover — 发现词条

**定义**：运行发现工具，扫描 broken wikilinks 和高频未建页实体，从与该 wiki 主题相关的语料中发现值得建页的词条，批量写入 queue.md。

## 前置条件

无（周期任务，每 11 轮自动触发，也可手动）

## 执行步骤

1. 运行发现工具（见 local/）
2. 实体领域判别：对发现的每个候选，判断是否与本 wiki 主题直接相关。
   - 是 → 进入下一步（执行步骤 3）
   - 否（通用名词、其他领域的专名、与本 wiki 语境无关的实体）→ 直接跳过，不入队
3. 执行 **SCN6 质量门控**：对候选执行红旗检验（过短/通用词/语料命中 0 次/已在黑名单等任一命中则跳过）
4. 过滤规则（SCN6 通过后）：
   - 排除已在 queue.md 中的词条（去重）
   - 排除已有页面的词条
   - 排除 `data/scan_blacklist.txt` 非注释行中的 slug（SCN6 维护的黑名单 + 通用停用词）
   - broken link 引用次数 ≥ 3 → P1；1–2 次 → P2
5. 将新词条追加到 queue.md 对应优先级节

## queue.md 格式

```markdown
- [ ] P1 create | 词条名 | type | 说明（broken link × N 次）
```

## 后置检查

- queue.md 有新增条目，无重复
- 未将已有页面或黑名单中的 slug 重复入队
- `data/scan_blacklist.txt` 无新增条目（SCN1 不写入该文件，只读取—写入由 SCN6 负责）
