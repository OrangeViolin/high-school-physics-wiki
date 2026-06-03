---
id: RCH2-enrich-grade
group: RCH
wu: 30
diff_limit: 40行（升幅大时可放宽至60行）
sources: [shiji-kb]
applicable: true
scope: general
tags: []
born: 2026-05-10
---

# RCH2 enrich-grade — 质量升档

**定义**：专项提升质量等级（stub→basic→standard→featured→premium），针对明确质量缺口补写。

## 前置读 LAW

开始执行前，先阅读目标 wiki 的 LAW.md：
- **§三 段落编号（PN）映射规则** — PN 格式、括号风格
- **§五 页面 slug 命名规范** — slug 格式约定

## ⚠️ 铁律：禁止纯标签升级

RCH2 **绝对禁止**只修改 frontmatter 的 `quality:` 字段而不添加实质内容。必须：
- 先通过语料搜索找到新依据
- 新增至少 1 个内容节或 1 条带 PN 的引文块
- 先补内容，再改 `quality:` 字段

## 前置条件

- 页面质量 < premium
- 明确知道缺口（字数/节/PN 不足）

## ⚠️ Pre-flight：质量分布门控

升档前必须检查全库质量分布是否已超上限。若目标质量档已达全局上限，拒绝本次升档：

```python
def check_upgrade_allowed(slug, current_quality, target_quality, pages_json):
    entries = [v for k,v in pages_json.items()
               if v.get('type') not in ('chapter','overview','list')]
    total = len(entries)

    if target_quality == 'premium':
        n_premium = sum(1 for v in entries if v.get('quality')=='premium')
        if n_premium / total >= 0.05:
            return False, f'premium {n_premium}/{total}={n_premium/total:.1%} ≥ 5% 上限'

    if target_quality in ('featured', 'premium'):
        n_top = sum(1 for v in entries if v.get('quality') in ('featured','premium'))
        if n_top / total >= 0.10:
            return False, f'featured+ {n_top}/{total}={n_top/total:.1%} ≥ 10% 上限'

    return True, ''
```

检查失败时跳过本次升档，butler/grow 自动转向其他可执行 gene（NEW1/QRY2/RFT2 等）。

上限阈值见 `GROW.spec.md §0` 质量分布上限表。

## 执行步骤

1. 运行 `compute_quality.py --dry-run` 诊断缺口（见 local/）
2. 确定目标档（未指定 → 当前 +1）
3. 按缺口补充（优先级：先补 PN/引文素材 → 再写散文 → 再加节）

> **铁律：每句有据**。补充的每段散文必须基于语料搜索结果撰写，每句断言标注来源 PN。不得以通用知识填充字数——若某段话无法标注 PN，说明它不属于原文范围，不应出现在正文中。

4. 验证实际达到目标档门槛
5. 写入（通过脚本，非直接 Edit）

## PN 引注格式（非章节页）

- **间接引用（总结转述）**：句末 `(NNN-PPP)`，禁止使用方括号 `[NNN-PPP]`
- **直接引用（原文复述）**：`>` blockquote 包裹，末行单独一行 `> (NNN-PPP)`
- **禁止**：`[NNN-PPP]` 是章节页段落锚点格式，非章节页不得使用

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


## 后置检查

- 质量等级从 X 升为 X+1
- append-only（已有内容完整保留）
- [ ] **每句有据**：新增内容逐句标注了 PN，无脱离原文的断言
- 新增 PN 使用圆括号格式，无方括号 `[NNN-PPP]`