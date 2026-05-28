---
id: SRH1-build-fts-index
group: SRH
wu: 5
sources: [honglou, tongjian, shiji-kb]
scope: general
applicable: true
tags: []
born: 2026-05-17
---

# SRH1 build-fts-index — 全文索引构建

**定义**：将章节页面的 PN 段落提取为结构化全文检索索引（FTS index），输出前端搜索插件可消费的 JSON 文件。

## 触发条件（满足任一即必须执行）

1. 章节文件内容有变更（新增/修改/删除段落）
2. 发布前（`publish.sh` 中自动调用）
3. 用户明确要求重建全文索引

## 输出格式

```json
{
  "chapters": [{"n": 序号, "f": "page-id", "t": "标题"}],
  "entries": [{"c": 章节索引, "p": "NNN-PPP", "x": "段落文本"}]
}
```

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


- `chapters`：章节列表，`n` 为排序序号（1-based），`f` 为 page ID，`t` 为章节标题
- `entries`：段落条目，`c` 为 `chapters` 数组的 0-based 索引，`p` 为 PN 编号，`x` 为纯文本

## 配置项

各 Wiki 通过 `local/config/srh1.config.json` 提供项目级配置：

| 配置项 | 类型 | 默认值 | 说明 |
|--------|------|--------|------|
| `pagesDir` | string | `"docs/wiki/pages"` | 章节文件所在目录（相对 Wiki 根） |
| `outputPath` | string | `"docs/wiki/data/fts-index.json"` | 索引输出路径（相对 Wiki 根） |
| `pageType` | string | `"chapter"` | frontmatter type 过滤值 |
| `chapterNumField` | string | `"chapter_num"` | 章号 frontmatter 字段名 |
| `chapterTitleField` | string | `"chapter_title"` | 标题 frontmatter 字段名 |
| `idField` | string | `"id"` | ID frontmatter 字段名 |
| `paragraphJoin` | string | `" "` | 段落续行连接符 |
| `pnFormat` | string | `"{chapter_num:03d}-{pn_counter:03d}"` | PN 生成格式模板，用于推导匹配正则。参见 `pn_format_to_pattern()` |

## 调用方式

```bash
# 从 Wiki 根目录执行
python3 "$MEMEX_ROOT/wiki/scripts/build_fts_index.py" .

# 或指定 Wiki 根目录
python3 "$MEMEX_ROOT/wiki/scripts/build_fts_index.py" /path/to/wiki

# 自定义 PN 格式（覆盖配置文件的 pnFormat）
python3 "$MEMEX_ROOT/wiki/scripts/build_fts_index.py" . --pn-format "{pn_prefix}-{ppp:03d}"
```

PN 格式优先顺序：CLI `--pn-format` > `local/config/srh1.config.json` 的 `pnFormat` 字段 > 脚本内置默认值。

脚本自动在 Wiki 根目录下寻找 `local/config/srh1.config.json`。

### PN 格式模板 → 正则映射规则

| 模板写法 | 生成的正则 | 说明 |
|----------|-----------|------|
| `{varname:03d}` | `\d{3}` | 固定 3 位数字 |
| `{varname:04d}` | `\d{4}` | 固定 4 位数字 |
| `{varname}` （无格式说明） | `[A-Za-z0-9]+` | 一个或多个字母数字 |

## 铁律

- **禁止手工编辑**索引文件；所有更新必须通过重新运行构建脚本
- **输出路径必须**在 `publish.sh` 的发布范围内（`docs/wiki/` 或等效路径），否则索引不会随发布上线
- **如无章节页面**（无 `type: chapter` 页面），脚本应输出空索引 `{"chapters":[],"entries":[]}` 而非报错退出

## 本项目实现

见 `local/SRH1-build-fts-index.md`（各 Wiki 本地覆盖）。