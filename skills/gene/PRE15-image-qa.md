---
id: PRE15-image-qa
group: PRE
wu: 20
diff_limit: 每轮≤全量图片一次性处理
sources: []
scope: general
applicable: true
origin: ai-history PN分配前预处理工作记录第五轮；2026-05 实践
tags: []
born: 2026-05-17
---

# PRE15 corpus-image-qa — 语料图片质量检查

**定义**：检查 corpus/images/ 下所有提取图片的旋转方向、分辨率和内容完整性，修复因 PDF 提取工具缺陷导致的图片质量问题。是 PRE16（图片即表格检测）的前置步骤。

> 适用范围：PDF 来源 wiki（图片由 pdfimages/ppx/pdftoppm 提取）。epub 来源图片质量通常正常，可跳过或仅执行分辨率检查。

## 三类问题

| 问题类型 | 成因 | 判断标准 |
|---------|------|---------|
| 旋转方向错误 | PDF 内图片嵌入时有旋转元数据，提取工具未处理 | 图片中文字方向与阅读方向不符（90°/180°/270°偏转） |
| 分辨率过低 | 工具默认提取嵌入分辨率，部分 PDF 内嵌低清版本 | 图片宽度 < 600px，或放大后模糊难辨内容 |
| 内容截断 | PDF 提取区域计算错误，裁切了图片边缘 | 图片边缘文字/线条被切断，无留白 |

## 执行步骤

### 步骤一：批量扫描图片列表

```bash
# 列出所有图片及其基本信息
find corpus/images/ -name "*.png" -o -name "*.jpg" | sort > /tmp/img_list.txt

# 用 identify (ImageMagick) 批量检查尺寸和方向
while read f; do
    identify -format "%f: %wx%h\n" "$f"
done < /tmp/img_list.txt | tee /tmp/img_sizes.txt

# 标记宽度 < 600px 的候选
awk -F'[: x]' '{if ($3+0 < 600) print $1, $3"x"$4}' /tmp/img_sizes.txt
```

### 步骤二：旋转方向检查

```bash
# 用 exiftool 读取 EXIF Orientation（如果有）
exiftool -Orientation corpus/images/*.png 2>/dev/null

# 若无 EXIF，按文件名规律抽查（每隔 N 张人工打开确认）
# 特别关注：书中竖排版的图表、扫描分辨率变化处
```

修复命令（ImageMagick）：

```bash
# 顺时针90°旋转错误（图片呈逆时针90°方向）
magick corpus/images/87-1.png -rotate 90 corpus/images/87-1.png

# 180°旋转错误（图片上下颠倒）
magick corpus/images/391-1.png -rotate 180 corpus/images/391-1.png
```

### 步骤三：低分辨率图片重提取

```bash
# 从原始 PDF 重提取指定页的高清图片（300 DPI）
pdftoppm -r 300 -png -f PAGE_NUM -l PAGE_NUM corpus/raw/book.pdf /tmp/page
# 再用 ImageMagick 裁剪到目标图片区域
magick /tmp/page-PAGE_NUM.png -crop WxH+X+Y corpus/images/85-1.png

# 或用 pdfimages 批量提取高清嵌入图
pdfimages -all -f PAGE_NUM -l PAGE_NUM corpus/raw/book.pdf /tmp/imgs/
```

### 步骤四：内容截断检查

- 人工打开每张宽度 < 600px 的图片，判断是否有边缘截断
- 对含时间线、表格、流程图的图片重点检查（此类图片横向延伸，截断率高）
- 发现截断：同步骤三方式重提取，调整裁剪坐标

### 步骤五：输出 QA 报告

```markdown
## 图片 QA 报告

检查日期：YYYY-MM-DD
图片总数：N
图片目录：corpus/images/

| 图片文件 | 问题类型 | 处理方法 | 状态 |
|---------|---------|---------|------|
| 87-1.png | 旋转90° CCW | magick rotate 90 | 已修复 |
| 85-1.png | 内容截断 | pdftoppm 300DPI 重提取 | 已修复 |
| 66-1.png | 低分辨率 | pdfimages 重提取 | 已修复 |
```

## 与后续步骤的顺序关系

```
PRE15（图片质量修复）→ PRE16（图片即表格检测）→ PRE9（文字OCR校对）→ PRE6（断行修复）
```

图片修复必须先于 PRE16，否则旋转错误的图片无法正确判断是否含表格内容。

## WU 说明

20 WU（批量扫描 3 WU + 旋转抽查 5 WU + 低清重提取 6 WU + 截断检查 4 WU + QA 报告 2 WU）。图片数量多的 wiki 按比例增加。
