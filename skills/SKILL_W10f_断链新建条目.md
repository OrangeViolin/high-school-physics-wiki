---
name: SKILL_W10f_断链新建条目
title: Wiki 内务整理 LNK8：断链新建条目
description: 统计被多页引用但目标页不存在的断链（红链），优先为高频断链建立最小可用 stub 页面。
---

# SKILL W10f: 断链新建条目（LNK8）

> "红链是未来的蓝链。高频红链说明知识库缺少一块重要拼图。"

---

## 一、何时执行

| 触发场景 | 优先级 |
|---|---|
| 同一链接目标在 ≥ 3 个页面中出现，但目标页不存在 | P1 |
| RCH1（词汇链接化）发现词汇无对应页 | P1 |
| 1–2 个页面的引用红链 | P2 |

---

## 二、发现候选

```bash
# 查看高频断链（按引用频率排序）
python3 wiki/scripts/butler/discover_wanted.py --top 30
```

---

## 三、执行步骤

### Step 1：选候选

取引用频次 ≥ 3 且页面不存在的前 3 名。

### Step 2：判断类型

| 链接格式特征 | 推断类型 |
|---|---|
| 人名（研究者/科学家）| person |
| 系统/程序名 | system |
| 概念词 | concept |
| 理论名 | theory |
| 机构/实验室 | organization |
| 历史事件 | event |

### Step 3：建立 stub 页面

```markdown
---
id: 页面名
type: person
label: 页面名
quality: stub
tags: []
description: 一句话描述（含身份标识）
---

<!-- stub：待扩写。 -->
```

```bash
python3 wiki/scripts/add_page.py "页面名" /tmp/stub.md \
    --summary "w10f: 新建stub（高频断链，N处引用）"
```

---

## 四、成功标准

- [ ] 每轮最多建 3 个 stub
- [ ] stub 必须包含：id/type/label/quality/description
- [ ] 建立后原有红链变为有效蓝链

---

## 五、工具

| 工具 | 用途 |
|---|---|
| `wiki/scripts/butler/discover_wanted.py` | 扫描高频断链 |
| `wiki/scripts/add_page.py` | 建立新页面（自动记录 revision） |

---

## 相关路径

- `wiki/logs/butler/housekeeping_queue.md` — LNK8 任务队列
- [W10c 词汇链接化](SKILL_W10c_词汇链接化.md) — RCH1，发现词汇无页面时触发 LNK8
