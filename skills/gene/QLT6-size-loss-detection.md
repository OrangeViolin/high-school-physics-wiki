---
id: QLT6-size-loss-detection
group: QLT
wu: 3
diff_limit: 每次edit后必须执行（非可选）
sources: [shiji-kb]
scope: general
applicable: true
origin: honglou SKILL_W4_Butler评估检验.md 步骤0.5；enrich_quality 批量操作导致13页原文引文节丢失后固化为铁律
tags: [detect, gate, size, rollback]
born: 2026-05-12
---

# QLT6 size-loss-detection — 字数损失危机检测

**定义**：每次对 wiki 页面进行内容编辑（enrich/expand/restructure）后，强制运行字数损失检测脚本，按三级阈值决定是否回滚。这是防止批量操作无声删除重要内容的最后防线。

**脚本位置**：`wiki/scripts/butler/check_size_loss.py`

## 为什么需要这个动作

**honglou 事故**：enrich_quality 批量操作在 13 个页面中删除了 `## 原文引文` 节，字数骤降 30% 以上但无任何错误提示。事故发现前这些页面已被提交并发布。

**根本问题**：LLM 在"精简"内容时会优先删除原文引用节（认为是"重复"），导致最有价值的内容反而被清除。字数骤降是内容损失的可靠代理指标。

## 三级阈值体系

| 级别 | 字数变化 | 动作 |
|------|---------|------|
| **Safe** | 增加或缩减 < 10% | 正常提交 |
| **Warning** | 缩减 10%–20% | 标注警告后提交；若同时发现其他问题则一并回滚 |
| **Critical** | 缩减 ≥ 20%，**或**关键节丢失 | **无条件立即回滚** |

**关键节铁律**：`CRITICAL_SECTIONS` 中任一节丢失属于 Critical，不受字数比例限制。

## 关键节白名单

各项目在 `local/config.md` 中配置，格式：

```
CRITICAL_SECTIONS=参考文献,引文
```

节名不含 `## ` 前缀，脚本读取时自动补全。未配置时使用默认值 `参考文献,引文`。

`local/config.md` 是项目私有配置（不进主仓），各 wiki 独立维护。

## 调用方式

```bash
# slug 为页面文件名（不含 .md），支持分桶路径
python3 wiki/scripts/butler/check_size_loss.py <slug>
python3 wiki/scripts/butler/check_size_loss.py <slug> --threshold 0.15
python3 wiki/scripts/butler/check_size_loss.py <slug> --quiet   # 仅返回退出码
```

退出码：`0` safe / `1` warning / `2` critical

脚本自动完成：
1. 通过 `page_utils.get_wiki_root()` 解析项目路径（无需 cd）
2. 在 `docs/wiki/history/**/` 查找 slug 的 history 文件（支持分桶）
3. 读取当前页面内容（`docs/wiki/pages/**/<slug>.md`，支持分桶）
4. 从 `git show HEAD:<rel>` 取上一提交版本作为对比基准
5. 读取 `local/config.md` 中的 `CRITICAL_SECTIONS`

## 集成到 butler 工作流（E2）

每轮 W2 编辑完毕后，出口质量门 E2 对每个 diff 页面调用：

```python
import subprocess
rc = subprocess.run(
    ['python3', 'wiki/scripts/butler/check_size_loss.py', slug],
    capture_output=True
).returncode

if rc == 2:
    raise RuntimeError(f'E2 CRITICAL: {slug} 内容损失，文件保持原状，请人工决定是否回滚')
elif rc == 1:
    log_warning(f'E2 WARNING: {slug} 字数轻度缩减')
```

## 已知陷阱

| 陷阱 | 说明 | 解决 |
|------|------|------|
| 首次建页 | 新页面 git 无前一版本，old_size=0 | 脚本已跳过（返回 skip / exit 0） |
| 合理精简被误判 | 删除冗余导致 Warning | Warning 不阻断，commit 附注 `⚠ size-warning` 即可 |
| 关键节被重命名 | `## 原文引文` 改为 `## 引文` 触发误报 | 更新 `local/config.md` 的 `CRITICAL_SECTIONS` |
| 跨 wiki 差异 | 不同项目保护节名称不同 | 各项目独立维护 `local/config.md` |

## WU 说明

3 WU（读配置 + 执行检测 + 处理 Warning/Critical）。每次编辑的必要附加步骤，不计入调用方 gene 的独立 WU。
