---
name: ADM6-rfc-submission-audit
group: ADM
description: 核验各 wiki ref/rfc/ 目录下的 RFC 文件是否已提交为 GitHub issue（baojie/memex）。五步流程：(1) 确定目标仓库，(2) 收集本地 RFC 编号，(3) 查询 GitHub issue，(4) 用正则匹配核验，(5) 输出未提交列表。
wu: 15
scope: memex-admin
applicable: true
sources: [memex]
tags: []
born: 2026-05-27---

# ADM6: RFC 提交状态批量核验

读取目标 wiki 的 `ref/rfc/` 目录，与 GitHub issue（baojie/memex）标题中包含的目标 wiki 标记做对比，找出已写 RFC 文件但未创建 issue 的条目。

## 适用范围

- **scope: memex-admin** — 仅在 memex 主仓库中执行，可核验各子 wiki
- 输入：目标 wiki 名（如 `aima`、`ggs`、`shengjing`）

---

## 执行步骤

### 1. 确定目标仓库

```bash
# 优先从 local/config.md 读取 RFC_REPO（若有）
grep '^RFC_REPO=' local/config.md 2>/dev/null | cut -d= -f2 || echo "baojie/memex"
```

默认仓库为 `baojie/memex`。

### 2. 收集本地 RFC

```bash
ls ref/rfc/rfc-<wiki>-*.md 2>/dev/null
```

用 `rfc-<wiki>-(\d{4})` 提取编号。

### 3. 查询 GitHub issue

```bash
gh issue list --repo baojie/memex --state all --limit 200 --json title,number
```

过滤标题含 `[<wiki>]` 前缀的 issue。

### 4. 匹配核验

从 issue 标题中用 `RFC[-a-zA-Z]*(\d{4})` 提取 RFC 编号，与本地编号做差集。

```python
import os, re, json, subprocess

local_dir = "ref/rfc/"
project = "aima"  # 由用户指定
repo = "baojie/memex"

local_nums = set()
for f in os.listdir(local_dir):
    m = re.search(rf"rfc-{project}-(\d{{4}})", f)
    if m:
        local_nums.add(int(m.group(1)))

result = subprocess.run(
    ["gh", "issue", "list", "--repo", repo, "--state", "all",
     "--limit", "200", "--json", "title,number"],
    capture_output=True, text=True)
issues = json.loads(result.stdout)

proj_issues = [i for i in issues if f"[{project}]" in i["title"].lower()]
submitted = set()
for i in proj_issues:
    m = re.search(r"RFC[-a-zA-Z]*(\d{4})", i["title"])
    if m:
        submitted.add(int(m.group(1)))

diff = local_nums - submitted
```

### 5. 输出结果

```python
if not diff:
    print(f"[{project}] 全部 RFC 已提交 ✅")
else:
    for n in sorted(diff):
        fs = [f for f in os.listdir(local_dir)
              if f.startswith(f"rfc-{project}-{n:04d}")]
        for f in fs:
            print(f"  NOT SUBMITTED: {f}")
```

---

## 注意事项

| 错误做法 | 正确做法 |
|---------|---------|
| 只在本地 repo 查 | 往 upstream memex repo 查（baojie/memex） |
| `RFC[-A]*(\d{4})` | `RFC[-a-zA-Z]*(\d{4})`（匹配 `AIMA`、`aima`、`SHENGJING` 等） |
| 依赖 GitHub label | 按标题 `[{project}]` 前缀过滤 |
| 忽略已关闭 issue | `--state all` 包含 closed |
