---
id: QUO14-textual-criticism
group: QUO
wu: 15
diff_limit: 每轮≤20页
sources: [three-body]
scope: literary-fiction
applicable: true
origin: honglou 后四十回版本问题、脂本/程本差异；ai-history 同样存在多版本引文（书的不同版次、论文预印本与期刊版差异）
tags: [detect, audit, citation, content]
born: 2026-05-12
---

# QUO14 textual-criticism — 引文版本来源标注

**定义**：为 wiki 页面中的引文标注其**文本来源版本**（哪个版本/版次/手稿），并在不同版本存在实质差异时标注版本对比，确保引文的文献学可靠性。

## 适用场景

- **文学经典**：同一作品存在多个版本（脂本/程本，不同传抄本）
- **学术论文**：预印本（arXiv）与期刊正式版存在内容差异
- **历史文献**：古籍的不同刊本（汲古阁本/武英殿本等）
- **技术文档**：书籍的不同版次（第1版/第3版）

## frontmatter 字段

```yaml
# 在引用来源的页面（文献页/书籍页）中标注版本信息
editions:
  - label: 脂砚斋评本（甲戌本）
    year: 约1754
    authority: primary
  - label: 程甲本
    year: 1791
    authority: standard
  - label: 程乙本
    year: 1792
    authority: revised
```

## 引文标注格式

### 无版本争议时（简化标注）

```markdown
> 引文内容。（NNN-PPP，[版本简称]）
```

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


### 有版本差异时（完整标注）

```markdown
> [版本A]引文内容。
> （NNN-PPP，甲戌本）

**版本说明**：程乙本作"[略有差异的表述]"，两版在[关键词]上存在实质出入。本页采用甲戌本，原因：[简述理由]。
```

### 引文真实性存疑时

```markdown
> 引文内容。（NNN-PPP）

> ⚠️ **版本存疑**：此段仅见于程乙本，脂本中无对应段落，学界对其权威性存争议。
```

## 版本优先级规则

不同项目应预设版本优先级，明确"默认采用哪个版本"：

```yaml
# wiki/config/textual-policy.yaml
primary_edition: "甲戌本"   # 脂本优先
fallback_edition: "程甲本"  # 脂本缺失时用程甲本
note_threshold: "有实质差异时标注版本对比"
```

## 常见版本差异类型

| 类型 | 示例 | 处理方式 |
|------|------|---------|
| 字词差异 | "园"vs"苑" | 脚注说明，不影响主引文 |
| 段落增删 | 某段仅程本有 | blockquote 内标注版本来源 |
| 章回重组 | 脂本某回分两回 | PN 标注需指定版本 |
| 真伪争议 | 后四十回作者争议 | 标注为 `[续书]` 或 `[存疑]` |

## 与 QUO6（PN 核验）的关系

QUO6 核验 PN 格式，QUO14 核验 PN 所指的版本是否明确。两者组合使用：
- QUO6：这个 PN 格式对吗？
- QUO14：这个 PN 指向的是哪个版本的哪段？

## WU 说明

15 WU（含版本来源查证 8 WU + 标注格式化 4 WU + 版本差异说明 3 WU）。存在实质版本差异的引文每条额外增加 3 WU。