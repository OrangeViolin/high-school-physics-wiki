---
id: NEW3-enrich-quality
group: A
wu: 30
diff_limit: 40行（升幅大时可放宽至60行）
sources: [ai-history, honglou, tongjian, three-body, shiji-kb]
applicable: true
---

# A3 enrich-quality — 质量升档

**定义**：专项提升质量等级（stub→basic→standard→featured），针对明确质量缺口补写。

## ⚠️ 铁律：禁止纯标签升级

A3 **绝对禁止**只修改 frontmatter 的 `quality:` 字段而不添加实质内容。必须：
- 先通过语料搜索找到新依据
- 新增至少 1 个内容节或 1 条带 PN 的引文块
- 先补内容，再改 `quality:` 字段

## 前置条件

- 页面质量 < featured
- 明确知道缺口（字数/节/PN 不足）

## 执行步骤

1. 运行 `compute_quality.py --dry-run` 诊断缺口（见 local/）
2. 确定目标档（未指定 → 当前 +1）
3. 按缺口补充（优先级：先补 PN/引文素材 → 再写散文 → 再加节）
4. 验证实际达到目标档门槛
5. 写入（通过脚本，非直接 Edit）

## 后置检查

- 质量等级从 X 升为 X+1
- append-only（已有内容完整保留）
- 每处新增有语料依据
