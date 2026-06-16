# RFC-memex-0046: 词条建设技能缺少插图引用指引（插图只活在章节页）

- **Status**: implemented
- **Date**: 2026-06-16
- **Issue**: https://github.com/baojie/memex/issues/286
- **Source wiki**: memex-pro (src harness layer)
- **Target**: `.claude/skills/chapter-scan/SKILL.md`、`.claude/skills/enrich/SKILL.md`、`.claude/skills/editor/SKILL.md`

---

## Problem

BIRTH.spec.md:1641 要求词条页嵌入强相关插图，但执行词条建设的三个技能（chapter-scan / enrich / editor）全文零图片指引。插图被提取、被章节页展示后链路停止，词条页（wiki 核心价值单元）不引用任何书内插图——spec 规范没有执行抓手。

## Root cause

三个技能文件（`.claude/skills/chapter-scan/SKILL.md`、`.claude/skills/enrich/SKILL.md`、`.claude/skills/editor/SKILL.md`）均无图片嵌入步骤或图片检查步骤。图片流程在图片提取→章节页展示后中断，无延伸到词条建设工作流的任何指引。

## Proposed change

三技能各加一个轻量步骤（依赖 RFC-memex-0045 的 images.json，缺失时降级跳过）：

### chapter-scan

建词条队列时，按章节/PN 邻近查相关插图嵌入候选：

```bash
# 若 images.json 存在，按当前章节号筛选相关图片
python3 -c "
import json, os
f = 'docs/wiki/images.json'
if not os.path.exists(f): exit(0)
imgs = [i for i in json.load(open(f)) if i.get('chapter') == CHAPTER_NUM]
for img in imgs[:3]:
    print(img['path'], img.get('caption',''))
" 2>/dev/null
```

将命中的图片路径写入队列注释（`images/`+文件名，RFC-memex-0044 格式），供 butler W2 建页时参考。无插图 wiki 自动跳过。

### enrich

在执行检查清单中增加「相关插图」项：

- 检查目标词条是否已有 `:::image` 块或 frontmatter `image:` 字段
- 若无，查询 images.json 按 PN 邻近度筛选 1–3 张候选图片
- 将候选路径以 `:::image` 格式追加（`images/` 前缀，RFC-memex-0044）
- images.json 不存在 → 跳过该项，不报错

### editor

校验检查增加：
- 检查正文中 `:::image` 块引用的文件是否存在于 `docs/wiki/images/`
- 路径格式是否符合 `images/` 前缀约定（RFC-memex-0044）
- 将缺失文件报告为 🟡 重要问题，不阻断审查

### 共同约束

- 只引用 `docs/wiki/images/` 已有文件，不引用外部链接
- 路径统一使用 `images/` 前缀（RFC-memex-0044）
- 每词条 1–3 张为度
- 无 images.json 或 `docs/wiki/images/` 为空时，图片步骤自动降级跳过

## Alternatives considered

- 不加指引：词条建设永远不嵌图，spec 规范形同虚设
- 统一由 butler 在发布前补图：时机太晚，与词条创作脱节

## Implementation priority

P2 — 不影响当前 wiki 功能，属于体验完善。实施须在 RFC-memex-0044 和 RFC-memex-0045 完成后进行，或先行实施但图片步骤均走降级路径直至基础设施就绪。

---

## Implementation（2026-06-16）

经 /rfc-process（ADM1 accept → ADM2 → ADM3）合入三个技能文件：

- `.claude/skills/chapter-scan/SKILL.md` — 步骤 6「查相关插图」
- `.claude/skills/enrich/SKILL.md` — 检查清单「相关插图」项 + 嵌入节
- `.claude/skills/editor/SKILL.md` — 检查 G「插图引用有效性」

**结论**: faithful（先行实施，图片步骤均带降级守卫，基础设施就绪后自动生效）
**日志**: logs/rfc/RFC-memex-0046.md
**Issue**: #286
