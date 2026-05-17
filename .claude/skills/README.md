# Memex Skills — 共享 Skill 注册表

本目录是多 wiki 项目的 **skill 共享中心**。各子 wiki 应通过 symlink 引用此处的 skill，避免副本分歧。

## 使用方式

```bash
# 在子 wiki 中创建 symlink（以 evolve 为例）
ln -s /home/baojie/memex/.claude/skills/evolve \
      /path/to/wiki/.claude/skills/evolve
```

目前只有 **aima** 完整使用 symlink；其余 wiki 为本地副本，存在版本漂移风险。

---

## 已共享 Skills

| Skill | 触发方式 | 功能简述 |
|-------|---------|---------|
| `beaver` | `/beaver` | 将书籍/文档/语料转化为结构化 wiki 页面（fact/narrative/skill 三类） |
| `butler` | `/butler` | Wiki 管家永续 loop：两队列（content/housekeeping），自动执行内容任务 |
| `chapter-scan` | `/chapter-scan` | 逐章扫描，发现遗漏的实体页面和改进建议 |
| `commit` | `/commit` | 按内容分组变更，逐组生成中文 commit 消息草稿 |
| `daily` | `/daily` | 补齐缺失的每日工作日志（对比 git 提交日期） |
| `editor` | `/editor` | 编委审稿：检查 butler 工作是否违反质量规范 |
| `enrich` | `/enrich PAGE` | 升级页面质量一档（stub→basic→standard→featured→premium） |
| `evolve` | `/evolve` | 读取 memex 变更通知，在子 wiki 中自动应用同步变更 |
| `msg` | `/msg [X]` | 根据 staged 内容生成中文 commit 消息草稿，不执行 commit |
| `norm-check` | `/norm-check <文件路径>` | 对任意文档执行规范合规检查（PN格式/wikilink/frontmatter/label唯一性/YAML特殊字符），输出结构化报告，只报告不修改 |
| `rfc` | `/rfc PATH` | 读取 RFC 文档，在 github.com/baojie/memex 创建对应 issue |
| `rfc-process` | `/rfc-process [N]` | memex 专属：处理单个 RFC issue（ADM1→ADM2→ADM3）|
| `serendipity` | `/serendipity` | 随机抽页面作灵感种子，网络搜索后发现并补齐真实缺口 |
| `why` | `/why` | 系统性诊断并纠正 bug、视觉异常、内容错误 |
| `wiki` | `/wiki` | 一键发布：重建注册表 → git commit（不自动 push）|

---

## 未移植 Skills（子 wiki 专有）

以下 skill 因深度依赖特定 wiki 的数据体系，**不适合泛化到 memex**，仅保留在原 wiki 中。

### `shiji-kb/map` — 谭图历史地图裁切

- **位置**：`~/work/knowledge/shiji-kb/.claude/skills/map/`
- **触发**：`/map PAGE`、`/map PAGE 时代`、`/map PAGE all`
- **功能**：根据页面 `coords` 字段，从谭其骧《中国历史地图集》扫描图中自动裁切对应时代（春秋/战国/秦/西汉/东汉/西周/商/夏）的地图截图，写入 frontmatter `images` 字段
- **专有依赖**：
  - 谭图扫描图源文件（本地大文件）
  - `map/references/map_extents.json`：每幅图的经纬度范围注册表
  - shiji-kb 页面的 `coords: [lon, lat]` 字段约定
  - `wiki/scripts/butler/record_revision.py`（shiji-kb 专用修订记录脚本）
- **不移植原因**：地图源文件和坐标体系完全绑定 shiji-kb，其他 wiki 无地理坐标需求

### `shiji-kb/quote` — 史记引文补全

- **位置**：`~/work/knowledge/shiji-kb/.claude/skills/quote/`
- **触发**：`/quote PAGE`
- **功能**：搜索实体标注文件（`chapter_md/*.tagged.md`）中对该页面实体的真实引用，过滤已引用段落，将新引文追加到页面的「史记引文」节
- **专有依赖**：
  - shiji-kb 实体标注格式：`〖@人名〗`、`〖=地名〗`、`〖◆国名〗`、`〖;角色〗`
  - `chapter_md/*.tagged.md`（shiji-kb 独有的标注语料）
  - 引文格式约定（`> 出自 [[NNN_章节名|章节名]]`）
- **不移植原因**：标注体系和语料完全专属于史记知识库，无法复用

---

## 新增 Skill 流程

1. 在本目录新建 `skill-name/SKILL.md`（必须含 `name:` 和 `description:` frontmatter）
2. 在此 README 的「已共享 Skills」表中登记
3. 在需要该 skill 的子 wiki 中创建 symlink
4. 若 skill 仅适用于单一 wiki，记录在「未移植 Skills」节，不创建 symlink
