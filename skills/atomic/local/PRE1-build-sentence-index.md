# PRE1 Build Sentence Index — memex Local Override

## Project-Specific Configuration

memex 的章节文件位于 `wiki/public/pages/`（而非 ai-history 的 `site/wiki/pages/`）。

## Script Paths

```bash
# 全量构建
python3 wiki/scripts/build_sentence_index.py \
  --pages-dir wiki/public/pages \
  --out-dir wiki/data/sentence_index

# 单章调试（如 003 章）
python3 wiki/scripts/build_sentence_index.py 003 \
  --pages-dir wiki/public/pages \
  --out-dir wiki/data/sentence_index
```

## 输出

```text
wiki/data/sentence_index/
├── 001.jsonl
├── 002.jsonl
└── ...
```
