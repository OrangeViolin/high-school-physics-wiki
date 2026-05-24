---
id: ADM5-serial-exec
group: ADM
wu: 5
diff_limit: 无（执行动作不限）
sources: []
applicable: true
priority: H-P5（按需调用）
scope: general
tags: [serial, batch, exec]
born: 2026-05-24
---

# ADM5: 串行执行器

**定义**：对一组对象（文件或 PN）串行执行指定动作，严格按颗粒度一个一个处理，处理完一个间隔 5 秒再处理下一个。不得合并批量执行，不得并行执行。

## 适用场景

- 需要对列表中的每个元素执行同一操作，但要求操作之间有观察/中断窗口
- 操作涉及外部系统调用，需要速率控制
- 操作之间可能存在副作用依赖，必须按序串行

## 输入格式

### 对象列表定义

`objects` 是一个有序列表，支持两种对象类型：

| 类型 | 格式 | 示例 |
|------|------|------|
| 文件 | 文件路径（相对或绝对） | `docs/wiki/pages/ch/ch01.md` |
| PN | `NNN-PPP` 或 `NNN-PPP-SSS` | `001-042` |

对象列表可以以下列任一形式提供：

1. **显式列表**：在调用时直接列出对象
2. **文件列表**：来自 `git diff --name-only`、`find`、`grep -l` 等命令的输出
3. **模式匹配**：glob 或 grep 模式（在 Step 1 中解析为列表）

### 动作定义

`action` 是一个命令模板，其中 `{target}` 占位符在每步执行时替换为当前对象的值。

对于文件对象，额外提供以下占位符：

| 占位符 | 解析 | 示例 |
|--------|------|------|
| `{target}` | 对象原始值 | `docs/wiki/pages/ch/ch01.md` |
| `{slug}` | 文件名（不含扩展名） | `ch01-up-to-the-starting-line` |
| `{basename}` | 文件名（含扩展名） | `ch01.md` |
| `{dir}` | 所在目录 | `docs/wiki/pages/ch` |
| `{abspath}` | 绝对路径 | `/home/.../docs/wiki/pages/ch/ch01.md` |

对于 PN 对象：

| 占位符 | 解析 | 示例 |
|--------|------|------|
| `{target}` | 完整 PN | `001-042` |
| `{ch}` | 章节号 | `001` |
| `{pp}` | 段落号 | `042` |

## 执行铁律

1. **严格串行**：必须处理完一个才能开始下一个，不得将多个对象合并到一次调用
2. **5 秒间隔**：每个对象处理完毕后，必须等待 5 秒再处理下一个
3. **不可重排**：按输入列表的顺序执行，不得重排序或跳过
4. **失败继续**：单个对象处理失败不影响后续对象的处理（除非 action 本身要求终止）

## 执行步骤

### Step 0 — 解析输入

确认以下输入已提供：

- `objects`：对象列表（至少 1 个元素）
- `action`：动作命令模板（至少包含 `{target}` 占位符的使用）

若 `objects` 为空，输出"ADM5: objects 列表为空，跳过"并终止。

### Step 1 — 展开对象列表

若 `objects` 是以命令或模式给出的隐式定义，先展开为显式列表：

```bash
# 文件路径列表
git diff --name-only HEAD -- docs/wiki/pages/ | sort > /tmp/adm5_objects.txt

# 或 find 结果
find docs/wiki/pages/ -name "*.md" | sort > /tmp/adm5_objects.txt

# 或 grep -l 结果
grep -rl 'pattern' docs/wiki/pages/ | sort > /tmp/adm5_objects.txt

# 或 PN 列表（手动列举）
cat > /tmp/adm5_objects.txt << 'EOF'
001-042
001-043
001-044
EOF
```

将列表读入数组 `OBJECTS`，记录总数 `N`。

### Step 2 — 串行执行循环

```bash
N=${#OBJECTS[@]}
for ((i=0; i<N; i++)); do
    obj="${OBJECTS[$i]}"
    idx=$((i+1))
    echo "[$idx/$N] 处理: $obj"

    # 替换占位符
    cmd="${action//\{target\}/$obj}"
    # 若有其他占位符也逐一替换

    # 执行动作
    if eval "$cmd"; then
        echo "[$idx/$N] ✓ 成功: $obj"
    else
        echo "[$idx/$N] ✗ 失败: $obj (exit code: $?)"
    fi

    # 5 秒间隔（最后一个不等待）
    if [ $idx -lt $N ]; then
        echo "  等待 5 秒..."
        sleep 5
    fi
done
```

**重要**：此循环必须逐次执行，不得将多个 `obj` 拼接到一次命令调用中。`eval` 仅用于占位符替换后的命令展开，不改变串行语义。

### Step 3 — 报告汇总

输出执行统计：

```
ADM5 串行执行完成
━━━━━━━━━━━━━━━━━━━━━
对象总数: N
成功:     S
失败:     F
跳过:     SK
总耗时:   T 秒（含间隔）
```

## 错误处理

| 情况 | 行为 |
|------|------|
| 对象列表为空 | 终止，不执行任何动作 |
| 对象不存在（文件时） | 记录失败，继续下一个 |
| action 命令返回非零 | 记录失败和 exit code，继续下一个 |
| action 命令本身要求终止（如依赖失败） | 由调用方在 `action` 中处理，不受本基因限制 |
| 整个循环被手动中断（Ctrl+C） | 已完成的照常报告，未开始的不执行 |

## 输出格式

每次调用在 `logs/gene-express/` 追加一条记录：

```json
{
  "gene": "ADM5",
  "timestamp": "YYYY-MM-DD HH:MM:SS",
  "objects_count": N,
  "success": S,
  "fail": F,
  "action_summary": "<action 的简短摘要>",
  "elapsed_seconds": T
}
```

## 关系说明

ADM5 是**串行执行的控制抽象**，不包含领域逻辑。具体领域基因（如 SCN29-pn-reflect-discover、FIX 系列等）引用 ADM5 作为其执行协议，在上方叠加领域特定的输入输出规范。

ADM5 自身**不定义**：
- 对象的筛选条件（由调用方提供 `objects`）
- 动作的具体语义（由调用方提供 `action`）
- 输出的业务含义（由调用方解析汇总报告）

## 禁止事项

- ❌ 将多个对象合并到同一个命令中执行（如 `python3 script.py file1 file2 file3`）
- ❌ 使用 `&` 后台执行或 `xargs -P` 等并行机制
- ❌ 跳过 5 秒等待间隔
- ❌ 重排序或选择性跳过对象

## 调用示例

### 示例 1：对一批文件逐一执行 frontmatter 检查

```bash
# objects: skills/gene/ 下所有基因文件
# action: python3 -c "check frontmatter of {target}"

find skills/gene/ -name "*.md" | sort | while read f; do
    python3 -c "
import yaml, sys
with open('$f') as fh:
    raw = fh.read()
if not raw.startswith('---'):
    print('✗ 缺少 frontmatter')
    sys.exit(1)
parts = raw.split('---', 2)
meta = yaml.safe_load(parts[1])
for field in ['id', 'group', 'wu', 'scope']:
    if field not in meta:
        print(f'✗ 缺少 {field}')
"
    sleep 5
done
```

### 示例 2：对一批 PN 逐一查来源

```bash
# objects: PN 列表
# action: grep -n '\[{target}\]' docs/wiki/pages/**/*.md

for pn in 001-042 001-043 001-044; do
    echo "=== $pn ==="
    grep -n "\\[$pn\\]" docs/wiki/pages/**/*.md
    sleep 5
done
```
