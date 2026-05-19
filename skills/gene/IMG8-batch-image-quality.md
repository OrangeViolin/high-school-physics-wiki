---
id: IMG8-batch-image-quality
group: IMG
wu: 15
diff_limit: 每轮≤20 图
sources: [shiji-kb]
scope: general
applicable: true
priority: I-P2
tags: []
born: 2026-05-17
---

# IMG8 batch-image-quality — 批量插图质量修复

**定义**：批量检查已有插图的视觉质量——头像裁剪合理、人脸可见、缩略图无变形、图片未损坏。对不合格的图片执行重采/替换。

## 检查维度

| 维度 | 标准 | 检测方法 |
|------|------|---------|
| 分辨率 | ≥ 200×200 px（头像） | `identify -format "%wx%h" image.jpg` |
| 人脸可见 | 头像中人物面部居中、无遮挡 | 人工目视抽查，或 AI face detection |
| 缩略图变形 | 宽高比与原图一致（误差<5%） | 对比原图与缩略图 aspect ratio |
| 图片损坏 | 可正常打开、解码 | `identify image.jpg 2>&1 || echo CORRUPTED` |
| 裁剪合理 | 头像不偏裁、不裁掉头顶/下巴 | 人工目视 |

## Execution

1. **扫描全 wiki**：遍历 `docs/wiki/pages/` 下所有页面，提取图片引用
   ```bash
   grep -rhoP '!\[.*?\]\(.*?\)' docs/wiki/pages/ | sort -u > /tmp/all_images.txt
   grep -rhoP 'src=".*?"' docs/wiki/ | sort -u >> /tmp/all_images.txt
   ```
2. **检查图片文件**：对每张图片执行质量检测
   ```bash
   for img in $(cat /tmp/all_images.txt); do
       imgpath="docs/wiki/$img"
       [ ! -f "$imgpath" ] && echo "MISSING: $img" && continue
       # 分辨率
       identify -format "%wx%h" "$imgpath" 2>/dev/null || echo "CORRUPTED: $img"
   done
   ```
3. **标记问题图片**：输出问题列表，按严重性排序
4. **批量修复**：对标记的图片执行重裁、重采、替换
5. **输出质量报告**

## 输出格式

```
IMG8 质量报告：YYYY-MM-DD
───────────────────────────
扫描总数: XX 图
合格: XX 图
问题:
  - 分辨率不足: XX 图（列表）
  - 缩略图变形: XX 图（列表）
  - 图片损坏: XX 图（列表）
  - 裁剪不合理: XX 图（列表）
  - 图片缺失: XX 图（列表）
───────────────────────────
修复建议: [具体操作建议]
```

## WU 说明

15 WU（扫描 3 WU + 检查 5 WU + 标记 2 WU + 修复 4 WU + 报告 1 WU）。增量批次 8 WU/轮。
