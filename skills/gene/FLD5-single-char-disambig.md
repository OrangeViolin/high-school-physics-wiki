---
id: FLD5-single-char-disambig
group: FLD
wu: 10
diff_limit: 每页1行（id 重命名）+ 入链修复
sources: [shiji-kb]
applicable: true
origin: honglou 对话记录分析，2026-05（45个单字页面批量消歧义改名经验）
scope: general
tags: [edit]
born: 2026-05-12---

# FLD5 single-char-disambig — 单字页面消歧义改名

**定义**：将 id 为单个汉字的 wiki 页面（`丈`、`凫`、`糖` 等）系统性地重命名为 `字_(类别)` 格式，消除歧义并与自动 wikify 产生的单字 wikilink 区分。

## 背景

自动 wikify 脚本（BLK3/BLK4）会在正文中将实体名自动转为 `[[wikilink]]`。当页面 id 是单个汉字时，任何含该字的词都可能被错误链接到该单字页面（如"[[丈]]夫"被链接到"丈"概念页）。单字页面消歧义是解决此问题的根本方案。

## 触发条件

- housekeeping-scan 发现存在 id 长度 = 1 的页面
- 自动 wikify 运行后，发现单字页面收到大量无关入链
- 用户明确请求清理单字页面

## 执行步骤

### 步骤一：发现所有单字页面

```bash
python3 -c "
import json
data = json.load(open('docs/wiki/pages.json'))
single_char = {k: v['label'] for k,v in data['pages'].items() if len(k) == 1}
print(f'单字页面共 {len(single_char)} 个:')
for k, v in sorted(single_char.items()):
    print(f'  {k}: {v}')
"
```

### 步骤二：确定消歧义类别

对每个单字，确定其语义类别：

| 类别 | 示例 | 消歧义后缀 |
|------|------|-----------|
| 概念/度量单位 | 丈、尺、寸 | `_(度量)` |
| 动植物 | 凫（野鸭）、鹰 | `_(动物)` 或 `_(鸟类)` |
| 食物 | 糖、盐 | `_(食物)` |
| 器具 | 壶、盏 | `_(器具)` |
| 文化概念 | 诔（悼文体裁）| `_(文体)` |
| 书法 | 斗方（书画格式）| `_(书画)` |

**命名规范**：`字_(类别)`，类别用 2-4 字中文短语，加括号区分于正文词汇。

### 步骤三：检查真实入链

```bash
# 查找实际引用该单字页面的入链（非自动 wikify 产生的）
python3 -c "
import json
bl = json.load(open('docs/wiki/backlinks.json'))
pages_with_links = {k: v for k, v in bl.items() if k in ['丈', '尺', '凫']}
for k, v in pages_with_links.items():
    print(f'{k}: {len(v)} 条入链')
    for link in v:
        print(f'  - {link[\"id\"]}')
"
```

大多数单字页面无真实入链（自动 wikify 产生的单字 wikilink 通常是 broken link，因为 wikify 不链接 len < 2 的词）。

### 步骤四：执行重命名

```bash
# 建新页（新 id），内容完整复制
python3 wiki/scripts/add_page.py 丈_\(度量\) - --summary "rename: FLD5 单字页消歧义 丈→丈_(度量)" --author butler << 'EOF'
[原页面完整内容，更新 id 字段]
EOF

# 原页面改为 REDIRECT
python3 wiki/scripts/edit_page.py 丈 - --summary "redirect: → 丈_(度量)" --author butler << 'EOF'
---
id: 丈
type: redirect
---

#REDIRECT [[丈_(度量)]]
EOF

# 修复真实入链（若有）
# 对每个有真实入链的页面，将 [[丈]] 改为 [[丈_(度量)|丈]]

# 重建注册表
python3 wiki/scripts/build_registry.py
```

## 注意事项

- **大多数无真实入链**：大量单字页面中，实际只有少数有真实入链，其余直接重命名即可
- **REDIRECT 页保留**：原单字 id 改为 REDIRECT，保证旧链接不失效
- **批量但逐一确认**：每次处理 5-10 个，重建注册表后验证，避免批量错误难以回滚
- **自动 wikify 后再运行**：在 BLK3/BLK4 大规模 wikify 后运行此动作，因为新 wikify 会暴露更多单字链接问题

## 后置检查

```bash
# 确认新页存在，原页已变为 REDIRECT
find docs/wiki/pages -name "丈_*.md"
grep "REDIRECT" "$(find docs/wiki/pages -name "丈.md" | head -1)"

# 确认注册表更新
python3 -c "import json; d=json.load(open('docs/wiki/pages.json')); print('丈_(度量)' in d['pages'])"
```
