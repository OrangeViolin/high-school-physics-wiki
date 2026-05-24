# RFC 处理日志索引

> 完整日志索引见 [INDEX.md](INDEX.md)（148 条，按 wiki 分组）。

## Wiki Agent 如何提交 RFC

本节面向各子 wiki 的 agent，说明发现问题后如何向 memex 提交 RFC。

### 适用场景

以下情况应提交 RFC，而非直接修改 memex 文件：

- 发现 memex 共享脚本（`wiki/scripts/`）、插件（`wiki/public/plugins/`）、基因文件（`skills/gene/`）存在 bug 或缺失功能
- 需要在 memex 新增基因定义、工作流规范、公共工具
- 发现 `wiki-daemon.sh.example`、`BIOS.spec.md` 等模板文件有误

自己 wiki 内部的内容建设（词条、页面）**不需要** RFC，直接做即可。

### 第一步：写 RFC 文件

在自己 wiki 的 `ref/rfc/` 目录下创建文件，命名格式：

```
rfc-<wiki>-<NNNN>-<slug>.md
```

例：`ref/rfc/rfc-investor-0005-wiki-daemon-restart-stops-only.md`

编号 `NNNN` 取当前已有文件的最大编号 +1（从 0001 开始）。

RFC 文件模板：

```markdown
# RFC-<wiki>-<NNNN>: <标题>

- **Status**: proposed
- **Date**: YYYY-MM-DD
- **Issue**: （提交 issue 后填入）
- **Source wiki**: <wiki 名>
- **Target**: memex 中的 <具体文件或模块>

---

## Problem

<描述发现的问题，说明它如何影响使用>

## Root cause

<分析根本原因>

## Proposed change

<具体的修复或新增方案，尽量给出代码示例>

## Alternatives considered

<考虑过哪些其他方案，为什么没选>
```

`Status` 必须是 `proposed`，其余字段尽量填完整。**根因分析越准确，ADM1 评分越高，被 accept 的概率越大。**

### 第二步：用 /rfc 命令提交 issue

RFC 文件写好后，在**自己的 wiki 工作目录**中执行：

```
/rfc ref/rfc/rfc-<wiki>-<NNNN>-<slug>.md
```

`/rfc` 会自动在 `baojie/memex` 创建 GitHub issue，标题格式为 `[<wiki>] RFC-<wiki>-<NNNN>: <标题>`，并将 RFC 文件内容作为 issue 正文。

也可以先写描述、让 `/rfc` 自动起草 RFC 文件再提交：

```
/rfc wiki-daemon.sh restart 命令只停止不启动，需要修复 _stop 函数的 set -e 问题
```

### 第三步：等待 memex ADM 处理

issue 提交后，memex 的 `/rfc-process` 会在下次运行时自动处理：

1. **ADM1 评审**：对 RFC 五维打分，决定 accept / defer / reject，并在 issue 留评论
2. **ADM2 实施**：按 RFC 在 memex 落地变更，commit 后通知 ADM3
3. **ADM3 Review**：确认实施是否忠实于 RFC，关闭 issue

整个流程不需要你手动干预，只需等待 issue 被关闭即可。

### 注意事项

| 事项 | 说明 |
|------|------|
| **不要直接修改 memex 文件** | 即使你有路径访问权限，也必须走 RFC 流程 |
| **RFC 只写"发现了什么"** | 具体实施由 ADM2 按 memex 规范决定，RFC 的 Proposed change 是建议，不是强制 |
| **根因分析是关键** | ADM1 的 R 维度（根因准确性）影响评分；分析越准，方案越快被 accept |
| **一个 RFC 对应一个问题** | 不要把多个不相关的问题合并到一个 RFC |
| **提交后在 RFC 文件补填 issue 链接** | `- **Issue**: https://github.com/baojie/memex/issues/N` |

> 完整日志索引（148 条，按 wiki 分组）见 [INDEX.md](INDEX.md)。

