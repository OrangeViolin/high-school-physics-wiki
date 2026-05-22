---
id: CHK7-new-page-system-check
group: CHK
wu: 30
diff_limit: 仅报告，不修改被检查页面
sources: [wiki]
scope: general
applicable: true
priority: H-P1
tags: [smoke-test, render, plugin, history, recent, pilot]
born: 2026-05-18
---

# CHK7 new-page-system-check — 新页面系统集成核验

**定义**：在刚通过 `add_page.py` 创建（或大幅修改）一个页面后，由观察者（当前为人工，未来为 agent）执行的系统集成 checklist。逐项核验页面在 wiki 引擎中的渲染、插件、历史和最近变更是否全部正常，确认端到端链路无断裂后才放行后续建页流程。

适用于 **Phase 8 的 8-A 试建阶段**（单页验证），也可用于任何大型批量建页前的预热检验。

## 触发条件

- Phase 8-A：当前类型的第一个 pilot 页刚建立，进入批量循环前必须通过本核验
- 可选：SCN27 每批 5 页建完后，人工抽查 1 页运行本 checklist

## 执行步骤

### Step 1 — 确认被检查页面信息

记录：
- slug / label
- 建页时间
- 浏览器访问地址：`http://localhost:{PORT}/?page={slug}`

### Step 2 — 执行 7 项核验

在浏览器中打开页面，逐项检查：

#### S1 页面渲染

- [ ] 页面能正常加载，无空白/崩溃
- [ ] 正文各节标题与内容可见，无乱码
- [ ] 侧边栏/导航区正常

#### S2 PN 引注插件

- [ ] 正文中的 `(NNN-PPP)` / `[NNN-PPP]` 格式已被插件识别并渲染（加上链接或 tooltip）
- [ ] 点击或悬浮 PN 引注有正确响应（若插件支持）
- [ ] 无原始括号字符串残留未被处理

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


#### S3 Infobox

- [ ] Infobox 区域正常显示，字段无 `undefined` / `null`
- [ ] 所有 frontmatter 字段在 infobox 中正确呈现
- [ ] 无空白字段行（可选字段为空时应隐藏，不显示空行）

#### S4 Wikilink 与 Anchor

- [ ] 正文 `[[...]]` wikilink 已渲染为可点击链接
- [ ] 点击已存在的 wikilink → 跳转目标页面正常（无 404）
- [ ] 若页面含页内锚点（`$anchor`）：点击 TOC 条目可跳到对应段落
- [ ] 若页面有跨页 wikilink 锚点（`[[页面$anchor]]`）：跳转正确

#### S5 页面 History

- [ ] 页面底部或侧边栏有 History 入口
- [ ] 点击 History：能看到本次建页的修订记录（时间戳、摘要、行数变化）
- [ ] v2 history 格式正确（7 列富文本表格）
- [ ] 无 JS 报错（浏览器控制台无红色错误）

#### S6 Recent Changes 收录

- [ ] 访问 `Special:Recent`（或首页 Recent 区域）
- [ ] 本次建页的词条出现在最近变更列表中
- [ ] 显示的 label 正确（非 id/slug 裸字符串）
- [ ] 时间戳和摘要信息正确

#### S7 Recent/History 交叉验证

- [ ] Special:Recent 中点击该词条 → 能进入词条页
- [ ] 词条页 History 中显示的修订与 Recent 中的记录一致（时间戳吻合）
- [ ] 若有 `backfill_recent.py` 尚未运行，确认至少当前编辑已实时进入 recent

### Step 3 — 汇总结果

逐项填写核验结果：

```
CHK7 核验报告：{slug}
日期：YYYY-MM-DD  Wiki：{wiki-name}

S1 页面渲染        ✓ / ✗ {备注}
S2 PN 引注插件     ✓ / ✗ {备注}
S3 Infobox         ✓ / ✗ {备注}
S4 Wikilink/Anchor ✓ / ✗ {备注}
S5 页面 History    ✓ / ✗ {备注}
S6 Recent 收录     ✓ / ✗ {备注}
S7 交叉验证        ✓ / ✗ {备注}

结论：全部通过 → 进入循环 / 发现 N 项问题 → 阻塞，须先修复
```

### Step 4 — 处置

**全部通过**：在 `local/BIRTH.md` Phase 8-A 节记录"CHK7 通过"，进入 SCN27/EVV5/EVV6 循环。

**有失败项**：
- 若为渲染/插件 bug → 提交 RFC，修复后重跑 CHK7
- 若为内容问题（PN 写法错误、wikilink 目标不存在）→ 修正页面，重跑对应检查项
- **不得带着未解决的 CHK7 失败项进入批量建页循环**

## 输出

本 gene **只产出核验报告**（记录在日志或直接写入 BIRTH.md 8-A 节），不修改被检查页面。

若需要记录为独立日志（大型 wiki 推荐）：

**文件路径**：`logs/gene-express/YYYY-MM-DD-CHK7-{slug}-{结论}.md`

结论取值：`pass`（全通过）、`blocked`（有阻塞项）。

## WU 说明

30 WU（浏览器核验 20 / 汇总报告 5 / 处置决策 5）。