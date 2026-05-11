---
id: HKP42-size-loss-detection
group: HKP
wu: 3
diff_limit: 每次edit后必须执行（非可选）
sources: [honglou]
applicable: true
origin: honglou SKILL_W4_Butler评估与检验.md 步骤0.5；enrich_quality 批量操作导致13页原文引文节丢失后固化为铁律
---

# HKP42 size-loss-detection — 字数损失危机检测

**定义**：每次对 wiki 页面进行内容编辑（enrich/expand/restructure）后，强制运行字数损失检测脚本，按三级阈值决定是否回滚。这是防止批量操作无声删除重要内容的最后防线。

## 为什么需要这个动作

**honglou 事故**：enrich_quality 批量操作在 13 个页面中删除了 `## 原文引文` 节，字数骤降 30% 以上但无任何错误提示。事故发现前这些页面已被提交并发布。

**根本问题**：LLM 在"精简"内容时会优先删除原文引用节（认为是"重复"），导致最有价值的内容反而被清除。字数骤降是内容损失的可靠代理指标。

## 三级阈值体系

| 级别 | 字数变化 | 动作 |
|------|---------|------|
| **Safe** | 增加或缩减 < 10% | 正常提交 |
| **Warning** | 缩减 10%–20% | 标注警告后提交；若步骤1同时发现其他问题则一并回滚 |
| **Critical** | 缩减 ≥ 20%，**或**关键节丢失 | **无条件立即回滚** |

**关键节铁律**：`## 原文引文`（或等效节名）丢失属于 Critical，不受字数比例限制。这是**不可妥协的强制条件**。

## 执行步骤

### 集成到编辑流程

```bash
# 伪代码：每次 edit_page.py 调用后自动触发
python3 wiki/scripts/check_size_loss.py \
    --before before_edit.txt \
    --after after_edit.txt \
    --critical-sections "原文引文,原文,引文"

# 返回值：
# exit 0 → Safe，继续
# exit 1 → Warning，人工确认
# exit 2 → Critical，自动回滚
```

### check_size_loss.py 核心逻辑

```python
import sys

def check_size_loss(before_path, after_path, critical_sections=None):
    before = open(before_path).read()
    after = open(after_path).read()
    
    before_len = len(before)
    after_len = len(after)
    
    # 关键节检查（最高优先级）
    if critical_sections:
        for section in critical_sections:
            if f'## {section}' in before and f'## {section}' not in after:
                print(f'CRITICAL: 关键节 "{section}" 丢失，立即回滚')
                sys.exit(2)
    
    # 字数比例检查
    if before_len == 0:
        sys.exit(0)
    
    loss_ratio = (before_len - after_len) / before_len
    
    if loss_ratio >= 0.20:
        print(f'CRITICAL: 字数减少 {loss_ratio:.1%}（≥20%），立即回滚')
        sys.exit(2)
    elif loss_ratio >= 0.10:
        print(f'WARNING: 字数减少 {loss_ratio:.1%}（10-20%），请人工确认')
        sys.exit(1)
    else:
        print(f'SAFE: 字数变化 {loss_ratio:+.1%}')
        sys.exit(0)
```

### 集成到 butler 工作流

```bash
# butler 每次调用 edit_page.py 的模板
git diff HEAD -- wiki/public/pages/${SLUG}.md > /tmp/before_${SLUG}.txt
python3 wiki/scripts/edit_page.py ${SLUG} ...
python3 wiki/scripts/check_size_loss.py \
    --before /tmp/before_${SLUG}.txt \
    --after wiki/public/pages/${SLUG}.md

if [ $? -eq 2 ]; then
    git checkout -- wiki/public/pages/${SLUG}.md
    echo "已回滚：${SLUG}"
fi
```

## 关键节白名单

不同项目的"关键节"名称不同，应在项目配置中定义：

```yaml
# wiki/config/quality-gates.yaml
critical_sections:
  - 原文引文      # honglou
  - 原文         # shiji
  - 主要贡献     # ai-history person pages
  - 主要著作     # ai-history person pages
```

## 已知陷阱

| 陷阱 | 说明 | 解决 |
|------|------|------|
| 首次建页误触发 | 新页面 before 为空，任何内容都是"增加" | 跳过 before 长度为 0 的情况 |
| 合理精简被误判 | 删除冗余内容导致 Warning | 人工确认 Warning 级别即可 |
| 关键节被重命名 | `## 原文引文` 改为 `## 引文` 触发误报 | 白名单支持多个等效节名 |

## WU 说明

3 WU（含配置关键节白名单 1 WU + 每次执行检测 1 WU + 处理 Warning/Critical 1 WU）。此动作是每次编辑的必要附加步骤，不计入原子动作的独立 WU。
