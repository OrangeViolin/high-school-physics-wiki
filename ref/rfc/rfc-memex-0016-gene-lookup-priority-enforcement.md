# RFC-memex-0016: gene-lookup 优先级强制执行

- **Status**: implemented
- **Date**: 2026-05-20
- **Issue**: https://github.com/baojie/memex/issues/101
- **Source wiki**: memex
- **Target**: `wiki/scripts/gene_lookup.sh`（新建）、`skills/SKILL_W0_Butler管家总则.md`（修改）、`skills/SKILL_W2_Butler基因表达.md`（修改）

---

## Problem

基因查找优先级规则（`local/gene/ > skills/gene/local/ > skills/gene/`）目前只在 SKILL_W2 第 48 行以提示词形式存在。

存在以下漏洞：
1. W10、butler/SKILL.md 等调用基因的地方直接写 `cat skills/gene/<ID>.md`，绕过优先级规则
2. 用户手动触发基因时，Claude 不一定读到 W2，可能直接找 `skills/gene/`
3. 长对话 context 压缩后 W2 内容被摘要，规则失效
4. 没有任何代码层面的保障，完全依赖提示词被正确读取和遵守

结果：各 wiki 在 `local/gene/` 放置的覆盖基因可能被忽略，实际执行的是 memex 原版基因。

## Root cause

规则定义在单一提示词文件（W2）中，没有同步到其他调用入口，也没有对应的可执行代码作为后盾。提示词层的规则对 LLM 执行路径的约束力弱于代码层。

## Proposed change

### 1. 新建 `wiki/scripts/gene_lookup.sh`

实现三级查找逻辑，**返回文件路径**（不输出内容）：

```bash
#!/usr/bin/env bash
# 用法: gene_lookup.sh <GENE-ID>
# 返回: 找到的基因文件路径（到 stdout），找不到则 exit 1
#
# 优先级: local/gene/ > skills/gene/local/ > skills/gene/

set -euo pipefail

ID="${1:?需要提供基因 ID，如 NEW1-create-page}"

CANDIDATES=(
    "local/gene/${ID}.md"
    "skills/gene/local/${ID}.md"
    "skills/gene/${ID}.md"
)

for f in "${CANDIDATES[@]}"; do
    if [ -f "$f" ]; then
        echo "$f"
        exit 0
    fi
done

echo "gene_lookup: 未找到基因 ${ID}" >&2
exit 1
```

调用方式：
```bash
# 获取路径
GENE_FILE=$(bash wiki/scripts/gene_lookup.sh NEW1-create-page)

# 读取内容
cat "$(bash wiki/scripts/gene_lookup.sh NEW1-create-page)"
```

### 2. 修改 `skills/SKILL_W0_Butler管家总则.md`

在"铁律"或"执行规范"节加入：

> **查找基因文件铁律**：任何需要读取基因定义的操作，必须通过
> `bash wiki/scripts/gene_lookup.sh <ID>` 获取文件路径，
> 禁止直接 `cat skills/gene/<ID>.md`。
> 此规则优先于 W2 及其他 skill 中的任何相反描述。

### 3. 修改 `skills/SKILL_W2_Butler基因表达.md`

将"动作目录（运行时查找）"节的 bash 示例替换为：

```bash
# 查找基因文件（正确方式）
bash wiki/scripts/gene_lookup.sh <GENE-ID>

# 示例：获取路径后读取
cat "$(bash wiki/scripts/gene_lookup.sh NEW1-create-page)"
```

删除原有的三段分开的 `ls`/`cat` 示例，保留优先级说明文字（作为人类可读的解释，脚本是执行层）。

## 实施顺序

1. 创建 `wiki/scripts/gene_lookup.sh` 并 `chmod +x`
2. 修改 W0，加入铁律
3. 修改 W2，替换示例片段
4. （可选）扫描 W10、butler/SKILL.md 中的直接 `cat skills/gene/` 调用并替换

## Implementation

**Review**: faithful
**Date**: 2026-05-20
**Commits**:
- baojie/memex@6daab0739be6be453af69374df84e682a1004b22: implement RFC-memex-0016: gene-lookup 优先级强制执行
