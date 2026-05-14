---
id: SCN16-cross-project-diff
group: D
wu: 30
diff_limit: 报告最多 50 行
sources: [ai-history, honglou]
applicable: true
priority: D-P1
---

# SCN16 cross-project-diff — 跨项目全维度差异分析

**定义**：对兄弟 wiki 项目做全维度差异扫描——原子动作覆盖、质量规范、前端插件/CSS/renderer、脚本工具、butler 轮次设计、CLAUDE.md 规则。生成待移植建议，促进最佳实践在项目间同步。

## 适用场景

- 多个兄弟 wiki 项目能力不一致
- 一个项目有了新工具/规范，其他项目未同步
- 需要统一跨项目的质量管理标准
- 管理层需要了解各项目成熟度差距

## 前置条件

- 兄弟 wiki 项目在本地有完整 clone
- 各项目均处于可构建状态

## 执行步骤

1. **遍历所有兄弟 wiki 项目**
   - 确定项目列表（`ai-history`, `honglou`, `three-body` 等）
   - 确认各项目路径可访问

2. **对每个维度做 diff**

   | 维度 | 扫描内容 |
   |------|---------|
   | skills/ 目录 | 原子动作列表及其版本号 |
   | git log | 近期 commit 的模式和频率 |
   | 前端插件列表 | 和 engine 注册的插件 |
   | CSS | 自定义样式覆盖 |
   | renderer | 渲染器差异 |
   | config | 项目路径、注册表配置 |
   | 脚本工具 | `add_page.py`, `edit_page.py`, `publish.sh` 等 |
   | butler 轮次设计 | loop 队列、任务类型配置 |
   | CLAUDE.md | 项目规则和约束 |

3. **识别有差异但应一致的项**
   - 区分"故意差异"（因项目性质不同）和"意外差异"（因遗漏未移植）
   - 标注每项差异的严重程度（critical/major/minor）

4. **归类为建议移植/建议忽略/需手动评估**
   - 建议移植：明确受益且无副作用的差异项
   - 建议忽略：因项目定位不同导致的合理差异
   - 需手动评估：需要人工判断是否适用的差异项

5. **输出报告**
   - 格式见下方模板

## 输出格式

```
SCN16 跨项目差异报告
扫描日期：YYYY-MM-DD
项目对比：ai-history vs honglou vs three-body vs shiji-kb
─────────────────────────────────────────

【critical】建议立即移植
- 项目 X 有原子动作 Y，项目 Z 缺失 → 建议移植
- 项目 X 的 CLAUDE.md 有质量规范段，其他项目缺失 → 建议移植

【major】建议近期移植
- 项目 X 的 publish.sh 支持 --dry-run，其他项目未同步

【minor】建议择机同步
- 项目 X 的 CSS 样式版本高于其他项目

【info】建议忽略（合理差异）
- 项目 X 有 custom renderer（因语料格式不同）

─────────────────────────────────────────
总结：X 项建议移植（critical: N, major: N, minor: N）
```

## 后置检查

- 各项目 diff 结果可复现
- 建议移植项按优先级排序
- 手动评估项注明评估人和评估期限
