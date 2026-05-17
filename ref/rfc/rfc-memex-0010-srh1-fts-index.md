# RFC-memex-0010: 新增 SRH1-build-fts-index 原子动作 — FTS 全文索引统一构建

- **Source wiki**: memex
- **Target**: `skills/atomic/SRH1-build-fts-index.md`（新建）、`wiki/scripts/build_fts_index.py`（重写为通用脚本）
- **Status**: implemented
- **Date**: 2026-05-17
- **Issue**: https://github.com/baojie/memex/issues/45

---
> **命名备注**：本 RFC 写作时使用旧术语「原子动作」，2026-05-17 起统一更名为「基因」，见 RFC-memex-0013。

## Problem

全文检索（FTS）是 Wiki 知识库的基础设施之一，当前各 Wiki 实现存在以下问题：

### 重复代码，维护成本高

四个 Wiki（honglou、tongjian、memex、shiji-kb）各自有独立的 FTS 构建脚本，核心逻辑相同但存在大量碎片化差异：

| 差异点 | honglou | tongjian | memex | shiji-kb |
|--------|---------|----------|-------|----------|
| 路径策略 | 硬编码绝对路径 | 相对 Path | 相对 os.path | 相对 Path |
| type 过滤值 | `"chapter"` | `"章节"` | `"chapter"` | 无（文件名匹配）|
| 章号字段 | `chapter_num` | `vol_num`/`chapter_num` | `book_seq`/`chapter_num`/`chapter` | 无 frontmatter |
| 标题字段 | `chapter_title` | `vol_title`/`chapter_title` | `label`/`chapter_title` | 无 frontmatter |
| 标记清理 | wikilink only | wikilink only | wikilink only | wikilink+标注符号 |

这些差异导致：
- 同一 bug 需要在 4 个脚本中各修一次
- 新 Wiki 启动时无从参考该用哪个版本
- memex 的 FTS 索引为空（28 字节）因为 type 检查不匹配

### 无原子动作定义

当前没有任何原子动作文件描述 FTS 构建的触发条件、输出规范和质量要求。新 Wiki 接入 FTS 需要自行 reverse-engineer 现有脚本。

### 未接入发布流水线

四个 Wiki 中只有 tongjian 的 `publish.sh` 自动调用 FTS 构建，其他 Wiki 需要手动运行或依赖过时的索引文件。

## Proposed change

### Part A：新建 SRH1-build-fts-index 原子动作

在 `skills/atomic/SRH1-build-fts-index.md` 定义 FTS 索引构建的标准流程：

```yaml
---
id: SRH1-build-fts-index
group: SRH
wu: 5
sources: [honglou, tongjian, shiji-kb]
scope: general
applicable: true
---
```

**前缀说明**：`SRH` = Search，预留 SRH2（搜索排名）、SRH3（搜索建议）等扩展空间。

### Part B：统一构建脚本

将 `wiki/scripts/build_fts_index.py` 重写为通用脚本，通过读取 `docs/wiki/local/config/srh1.config.js` 获取项目级配置。

**统一输出格式**（保持不变，与现有前端兼容）：

```json
{
  "chapters": [{"n": 序号, "f": "page-id", "t": "标题"}],
  "entries": [{"c": 章节索引, "p": "NNN-PPP", "x": "段落文本"}]
}
```

**配置项**（`local/config/srh1.config.js`）：

```js
export const SRH1_CONFIG = {
  pagesDir: 'wiki/public/pages',      // 章节文件目录
  outputPath: 'wiki/public/data/fts-index.json',  // 输出路径
  pageType: 'chapter',                 // frontmatter type 过滤值
  chapterNumField: 'chapter_num',      // 章号 frontmatter 字段名
  chapterTitleField: 'chapter_title',  // 标题 frontmatter 字段名
  idField: 'id',                       // ID frontmatter 字段名
  paraPattern: '[NNN-PPP]',           // 段落标记正则
  paragraphJoin: ' ',                  // 多行段落连接符
}
```

### Part C：接入 publish.sh

在各 Wiki 的 `publish.sh` 中统一插入 FTS 构建步骤：

```bash
python3 "$MEMEX_ROOT/wiki/scripts/build_fts_index.py" .
```

脚本从当前目录（Wiki 根目录）自动寻找 `local/config/srh1.config.js`。

## Implementation Steps

1. 新建 `skills/atomic/SRH1-build-fts-index.md`（原子动作定义）
2. 重写 `wiki/scripts/build_fts_index.py` 为通用脚本（读取项目级 config）
3. 为 honglou 创建 `docs/wiki/local/config/srh1.config.js`（替换其硬编码脚本）
4. 为 tongjian 创建 `docs/wiki/local/config/srh1.config.js`（替换其独立脚本）
5. 为 shiji-kb 创建对应配置文件
6. 更新各 Wiki `publish.sh` 接入 FTS 构建
7. 清理各 Wiki 旧的独立 FTS 脚本（标记 deprecated）

## Non-Goals

- 不改变 FTS 索引的 JSON 格式（前端 consumer 无需修改）
- 不引入新的搜索算法（保持客户端 `indexOf` 匹配）
- 不涉及句子库（句子库由 PRE1 覆盖）
- 不涉及服务端搜索（保持纯客户端 FTS）

## Alternatives considered

**方案 A：保留各 Wiki 独立脚本，只加原子动作定义**
不解决代码重复问题，各 Wiki 的 FTS bug 仍需分别修复。

**方案 B：做成 npm 包或独立库**
过度设计。FTS 构建是 150 行级别的简单脚本，通过 config 文件参数化足矣。

**方案 C：不接入 publish.sh，保持手动运行**
历史经验证明手动运行很快被遗忘（memex 即为实例），导致索引过时。

## Implementation

**Review**: faithful
**Date**: 2026-05-17
**Commits**:
- baojie/memex@d182825752a59f1ac53cb44930c3ebfd3c00c82d: implement RFC-memex-0010: 新增 SRH1-build-fts-index 原子动作 — FTS 全文索引统一构建
