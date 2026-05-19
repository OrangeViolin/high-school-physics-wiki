---
id: FIX19-type-evolution
group: FIX
wu: 20
diff_limit: 页面 type 字段批量修改
sources: [three-body]
applicable: true
priority: F-P1
scope: general
tags: [evolve, detect, fix, entity]
born: 2026-05-14
---

# FIX19 type-evolution — 类型体系演进式治理

**定义**：审查 wiki 类型体系的完备性——检测重复/重叠类型标签，建议新增必要类型，执行类型迁移计划。

## 前置条件

- 全 wiki 页面 frontmatter 结构完整
- 已有类型分类文档或 schema 参考

## 执行步骤

1. 扫描全 wiki 所有页面，提取 frontmatter 中 type 字段的全部取值
2. 统计每个 type 下的页面数量
3. 检测语义重复或高度重叠的类型对（如"军事概念"vs"军事"、"人物"vs"角色"）
4. 分析各 type 页面量的合理性（某类型页面数异常多/少说明分类过粗/过细）
5. 向用户提交类型体系优化建议：
   - 建议合并的类型（附证据）
   - 建议拆分的类型
   - 建议新增的类型（覆盖当前遗漏的实体类别）
6. 用户确认后执行批量修正（frontmatter type 字段重写）
7. 更新质量文档和 schema 模板

## 后置检查

- 所有页面的 type 字段均为已批准列表中的值
- 无重复/重叠类型残留
- 类型文档已同步更新
