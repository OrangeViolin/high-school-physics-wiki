---
name: SKILL_W10c_词汇链接化
title: Wiki 内务整理 HKP2：词汇链接化
description: 扫描页面正文中未加 [[]] 的人名/机构名/概念词，为首次出现的词补充 wikilink，每轮最多补 5 个链接。
---

# SKILL W10c: 词汇链接化（HKP2）

> "链接是知识图谱的血脉。每补一条链接，就多一条知识流动的通道。"

---

## 一、何时执行

| 触发场景 | 优先级 |
|---|---|
| 主页面提及重要人物/机构/系统但无 `[[]]` | P0 |
| 高频人名在多页均无链接 | P1 |
| 普通页面有未链接的概念词 | P2 |

---

## 二、发现候选

### 批量扫描（推荐）

使用 `bulk_wikilink.py` 全量/增量扫描：

```bash
# 增量扫描：自上次提交以来修改的页面
python3 wiki/scripts/butler/bulk_wikilink.py --since HEAD

# 干跑预览（不实际写入）
python3 wiki/scripts/butler/bulk_wikilink.py --dry-run --limit 10
```

### 精准扫描

使用 `find_unlinked_entities.py` 优先找高频未链实体：

```bash
python3 wiki/scripts/butler/find_unlinked_entities.py --max-pages 8 --max-entities 5
```

---

## 三、执行步骤

### Step 1：运行增量 wikilink

```bash
python3 wiki/scripts/butler/bulk_wikilink.py --since HEAD
```

### Step 2：处理消歧义情形

| 情形 | 处理 |
|---|---|
| 词与页面名完全一致 | `[[词]]` |
| 页面名是 `词（限定词）` | `[[词（限定词）\|词]]` |
| 有消歧义页 | `[[词（限定词）\|词]]` 指向具体义项 |

---

## 四、成功标准

- [ ] 每个新增链接的目标页均存在（无红链）
- [ ] 只链首次出现，未重复链接同一词
- [ ] 原文字符未被修改（只添加了 `[[]]`）

---

## 五、工具

| 工具 | 用途 |
|---|---|
| `wiki/scripts/butler/bulk_wikilink.py --since HEAD` | 增量 wikilink 补充 |
| `wiki/scripts/butler/find_unlinked_entities.py` | 精准发现未链实体 |

---

## 相关路径

- `wiki/logs/butler/housekeeping_queue.md` — HKP2 任务队列
- [W10f 断链新建条目](SKILL_W10f_断链新建条目.md) — 目标页不存在时转 HKP5
