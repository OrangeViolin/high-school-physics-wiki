---
id: DSG2-apply-theme
group: DSG
wu: 10
diff_limit: 仅替换 docs/wiki/local/local.css
sources: [memex]
applicable: true
scope: general
tags: [setup, config]
born: 2026-05-25
---

# DSG2 apply-theme — 应用 Wiki 主题配色

从 `wiki/themes/` 选择并应用主题配色方案到当前 Wiki。

## 用途

- BIRTH Phase 2-C-1：首次选色
- 日常切换：随时更换 Wiki 整体配色

## 执行步骤

### 1. 列出可用主题（无参数时）

```bash
python3 -c "
import json
data = json.load(open('$MEMEX_ROOT/wiki/themes/metadata.json'))
for t in data:
    print(f\"{t['id']:2d}  {t['name']:12s}  [{t['category']:18s}]  {t['best_for']}\")
"
```

输出示例：

```
 1  深海蓝青       [dark-blue         ]  暗色启动页首选
 2  午夜钴蓝       [dark-blue         ]  通鉴、编年史类
 5  Dracula 经典   [dark-violet       ]  开发者、技术文档
31  宣纸古籍       [light-chinese     ]  史记、古籍点校类（首推）
...
```

### 2. 选择主题（带参数时）

支持三种参数形式，按优先级匹配：

| 参数形式 | 示例 | 匹配规则 |
|---------|------|---------|
| 数字 ID | `DSG2 31` | 精确匹配 `metadata.json` 的 `id` 字段 |
| slug | `DSG2 xuan-paper-classic` | 精确匹配 `slug` 字段 |
| 名称 | `DSG2 宣纸古籍` | 精确匹配 `name` 字段 |

### 3. 替换 local.css

```bash
# 输入校验：确认参数对应的主题存在
THEME_ID="$1"
MATCH=$(python3 -c "
import json, sys
data = json.load(open('$MEMEX_ROOT/wiki/themes/metadata.json'))
target = sys.argv[1]
for t in data:
    if target in (str(t['id']), t['slug'], t['name']):
        print(f\"{t['id']}|{t['filename']}|{t['name']}\")
        break
" "$THEME_ID")

if [ -z "$MATCH" ]; then
  echo "未找到匹配主题：「$THEME_ID」"
  exit 1
fi

ID=$(echo "$MATCH" | cut -d'|' -f1)
FILE=$(echo "$MATCH" | cut -d'|' -f2)
NAME=$(echo "$MATCH" | cut -d'|' -f3)

# 备份当前 local.css（如存在）
if [ -f "docs/wiki/local/local.css" ]; then
  cp docs/wiki/local/local.css "docs/wiki/local/local.css.bak"
  echo "已备份现有 local.css → local.css.bak"
fi

# 复制主题
cp "$MEMEX_ROOT/wiki/themes/$FILE" docs/wiki/local/local.css
echo "已应用主题：$NAME（$FILE）"
```

### 4. 验证

```bash
# 确认文件已替换
ls -la docs/wiki/local/local.css

# 确认 CSS 包含该主题的特征色值
grep -c "Accent color" docs/wiki/local/local.css || true
```

### 5. 查看渲染效果

```bash
# 如 wiki-daemon 正在运行，刷新浏览器即可
# 否则：
./wiki-daemon.sh start
```

## 回滚

```bash
# 恢复备份
cp docs/wiki/local/local.css.bak docs/wiki/local/local.css
# 或 git checkout
git checkout -- docs/wiki/local/local.css
```
