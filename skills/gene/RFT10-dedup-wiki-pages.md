---
id: RFT10-dedup-wiki-pages
group: RFT
wu: 10
diff_limit: 每轮一组
sources: [shiji-kb]
scope: general
applicable: true
origin: shiji-kb scripts/dedup_wiki_pages.py——同一主题多版本页面合并；2026-05 移植
tags: [evolve, fix, entity, batch]
born: 2026-05-14
---

# RFT10 dedup-wiki-pages — 页面去重合并

**定义**：检测并合并同一主题的多版本页面。支持两种模式：
1. `--groups JSON`：预定义重复组（人工确认后）
2. `--detect`：基于文件名相似度自动检测候选组

自动按质量评分（字节数/行数/章节数/引用/表格）选择最优版本，用最短文件名作为规范名。

与 RFT1 的分工：RFT1 是 butler 执行的通用去重逻辑，本动作提供脚本级批量处理能力。

## 脚本

```bash
# 从 JSON 组定义文件执行
python3 wiki/scripts/dedup_wiki_pages.py --groups dup_groups.json

# 自动检测候选组（预览）
python3 wiki/scripts/dedup_wiki_pages.py --detect --dry-run

# 实际执行
python3 wiki/scripts/dedup_wiki_pages.py --detect
```

### 组定义文件格式

```json
{
  "四战之地": ["四战之地的缓冲国困境.md", "四战之地生存策略.md", "四战之地.md"],
  "围魏救赵": ["围魏救赵.md", "围魏救赵战术.md", "围魏救赵：桂陵与马陵之战.md"]
}
```

## WU 说明

10 WU（检测 2 WU + 评分 2 WU + 合并 4 WU + 验证 2 WU）。
