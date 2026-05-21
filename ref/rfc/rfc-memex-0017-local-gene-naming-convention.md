# RFC-memex-0017: 本地基因命名与覆盖规范

- **Status**: implemented
- **Date**: 2026-05-21
- **Issue**: https://github.com/baojie/memex/issues/114
- **Source wiki**: memex
- **Target**: `CONSTITUTION.md`（新增 §16 本地基因规范）

---

## Problem

`local/gene/` 目录在宪法 §0.2 仅以注释"本 wiki 独有的扩展基因"一笔带过，没有任何命名、创建、覆盖规范。

各 wiki 实例实际存在的 `local/gene/` 文件命名极不一致：

| 路径 | 命名风格 | 问题 |
|------|---------|------|
| `investor/local/gene/ocr-rules-invest518.md` | 完全自定义 | 无从查找，无法被 gene_lookup.sh 收录 |
| `investor/local/gene/CHK-TABLE-proofread.md` | memex 前缀但无序号 | 与 memex CHK 前缀冲突风险 |
| `aima/local/gene/QUO23-inline-pn-assertion-verify.md` | 与 memex QUO23 同名 | 事实上覆盖了 memex 基因，但无明文声明 |
| `aima/local/gene/QUO24-hybrid-pn-verify.md` | 类 memex 风格 | 与 memex QUO24 并存，语义模糊 |

缺失的规范：
1. 本地**新建**基因的命名约定
2. **覆盖** memex 基因的声明机制
3. 本地基因的 frontmatter 最低要求
4. 本地基因**升格**为 memex 基因的条件

## Root cause

宪法在 §0.2 定义了 `local/gene/` 目录，但没有对应的命名和使用规范节。RFC-memex-0016 实现的 `gene_lookup.sh` 已确立了查找优先级（`local/gene/ > skills/gene/`），但查找的前提是文件可被识别——不规范的命名会导致基因无法被正确索引或被误判为覆盖。

## Proposed change

在 `CONSTITUTION.md` 末尾新增 **§16 本地基因规范**，内容如下：

---

### §16 本地基因规范

> 适用于所有 wiki 实例的 `local/gene/` 目录。

#### 16.1 本地新基因命名

本 wiki 独有、不打算升格为 memex 通用基因的新基因，文件名格式：

```
LOCAL-<wiki名><两位序号>-<kebab-case描述>.md
```

示例：
- `LOCAL-investor01-table-proofread.md`
- `LOCAL-aima03-hybrid-pn-verify.md`
- `LOCAL-shijikb02-timeline-sanity.md`

**规则**：
- `<wiki名>` 取 `local/config.md` 中 `WIKI_NAME=` 的值，去除空格和特殊字符，全小写
- 序号从 01 起，同 wiki 内不重用
- `LOCAL-` 前缀大写，其余全小写
- 不得使用 memex 已有的三字母前缀（ADM/CHK/PRE 等），以免被 gene_lookup.sh 误判为覆盖

frontmatter 最低要求：

```yaml
---
id: LOCAL-<wiki名><序号>-<描述>
group: LOCAL
wu: <预估 WU>
scope: <wiki名>        # 明确声明只适用于本 wiki
applicable: true
born: YYYY-MM-DD
---
```

#### 16.2 覆盖 memex 基因

若本 wiki 需要修改 memex 基因的行为，在 `local/gene/` 下放**与 memex 同名**的文件，`gene_lookup.sh` 优先级机制（§0.2 + RFC-memex-0016）自动生效。

覆盖文件**必须**在 frontmatter 声明：

```yaml
---
id: <memex-gene-id>        # 与被覆盖基因相同
overrides: skills/gene/<memex-gene-id>.md
override_reason: <一句话说明差异原因>
born: YYYY-MM-DD
---
```

正文可只写与 memex 版本的**差异**，其余内容标注"同 memex 版本"。禁止整文复制 memex 基因再修改——正文必须用 `overrides:` 字段声明来源，便于同步 memex 上游更新。

#### 16.3 升格为 memex 基因

当本地基因满足以下任一条件时，应通过 RFC 升格为 memex 通用基因：
- 被 2 个或以上 wiki 独立使用
- 覆盖基因的修改被确认适用于所有 wiki

升格后，`local/gene/` 中原文件改为指向 memex 版本的单行 stub：

```markdown
> 本基因已升格为 memex 通用基因，见 `skills/gene/<id>.md`。
```

---

## Implementation

**Review**: faithful
**Date**: 2026-05-21
**Commits**:
- baojie/memex@85d1923: implement RFC-memex-0017: CONSTITUTION.md 新增 §16 本地基因规范

---

## Alternatives

**方案 B**：沿用 memex 三字母前缀，以 wiki 名作区分（如 `INV1-table-proofread.md`）。
- 缺点：容易与 memex 已有前缀混淆，gene_lookup.sh 无法通过前缀区分本地/memex 基因。

**方案 C**：不规定命名，只规定 frontmatter 中必须含 `scope: <wiki名>`。
- 缺点：文件名仍不规范，目录浏览时难以识别；gene_lookup.sh 无法利用文件名快速过滤。
