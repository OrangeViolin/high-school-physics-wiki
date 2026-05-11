# 原子动作: create-reference-page

创建参考文献 wiki 页面，从 `refman.py` 解析生成。

## 属性

- **WU**: 30
- **类型**: create
- **执行脚本**: `wiki/scripts/refman.py`

## 执行方式

```bash
python3 wiki/scripts/refman.py build --slug <SLUG> \
    --corpus corpus/人工智能简史3版定_fixed.txt \
    --ref-start 6282 --ref-end 6539 --no-contexts
```

脚本自动通过 `add_page.py` 写入，无需手动调用 add_page.py。

## 队列条目格式

```
- [ ] `create-reference-page | <slug> | 创建参考文献：<label>`
```

## 依赖

- `wiki/scripts/refman.py`
- 语料中参考文献区域行号 6282-6539
- 至少一个 `--corpus` 可访问的语料文件
