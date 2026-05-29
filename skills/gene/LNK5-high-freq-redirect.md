---
id: LNK5-high-freq-redirect
group: LNK
wu: 10
diff_limit: 每次≤10页
sources: [shiji-kb]
scope: general
applicable: true
origin: shiji-kb 对话记录全量分析，2026-05（WantedPages高频别名→REDIRECT建页经验）
tags: [edit]
born: 2026-05-12
---

# C5 high-freq-redirect — 高频断链别名建 REDIRECT

**定义**：从 WantedPages 报告中找出出现**频率≥8次**且属于已有词条别名的断链，为其建立 REDIRECT 页，使该别名路由到正确词条，消除高频无效链接。

## 与 LNK2-fix-links 的区别

| | LNK2-fix-links | LNK5-high-freq-redirect |
|---|---|---|
| 操作对象 | 某页内的断链 wikilink | **全库高频**出现的别名断链 |
| 解决方式 | 修改链接文字 | 建立 **REDIRECT 页面** |
| 适用场景 | 少量偶发断链 | 同一别名在多页重复断链 |
| 典型例子 | 某页用了错误标题 | "项王"→项羽 出现17次 |

## 触发条件

- SCN7（WantedPages 扫描）发现某别名出现 ≥ 8 次
- 已知某个词条有多个常见称谓（如人名的字/号/官衔）
- 批量链接化（BLK3/BLK4）后发现高频别名仍是断链

## 执行步骤

### 步骤一：从 WantedPages 找高频别名

```bash
python3 wiki/scripts/butler/discover_by_broken_link.py --top 100 | head -50
# 筛选出：频率≥8 且是已有词条别名的项
```

手动判断：该断链名称是否是已有词条的另一称谓？
- 例："图灵" 是 "艾伦·图灵" 的常见简称
- 例："感知机" 是 "感知器" 的别称

### 步骤二：确认目标词条存在

```bash
python3 -c "
import json
data = json.load(open('docs/wiki/pages.json'))
print('图灵' in data['pages'])  # False（用简称）
print('艾伦·图灵' in data['pages'])  # True（用全称）
"
```

### 步骤三：建立 REDIRECT 页

```bash
python3 wiki/scripts/add_page.py "图灵" - --summary "LNK5: 高频别名REDIRECT→艾伦·图灵" --author butler << 'EOF'
---
id: 图灵
type: redirect
redirect_to: 艾伦·图灵
---

REDIRECT [[艾伦·图灵]]
EOF
```

### 步骤四：同步更新别名字段（可选）

若目标词条 aliases 字段未包含此别名，顺便更新：

```bash
python3 wiki/scripts/edit_page.py 艾伦·图灵 - --summary "LNK3: 补别名'图灵'" --author butler << 'EOF'
[在 frontmatter 的 aliases 中添加"图灵"]
EOF
```

## 注意事项

- **高频门槛可调整**：初期设 ≥ 8 次，词条数少时可降至 ≥ 5 次
- **REDIRECT 不等于别名**：建 REDIRECT 后，原词条 aliases 也应同步更新（LNK3）
- **消歧义场景除外**：若该名称指向多个词条（同名不同人），建消歧义页而非 REDIRECT
- **建 REDIRECT 前确认目标存在**：目标词条必须已存在，否则先建词条再建 REDIRECT

## WU 说明

10 WU / 个 REDIRECT 页（含 WantedPages 筛选 2 WU + 确认 + 建页 5 WU + 别名更新 3 WU）。批量时每轮处理 5-10 个，约 50 WU。
