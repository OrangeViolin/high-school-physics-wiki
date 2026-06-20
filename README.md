# 高中物理 Wiki

人教版普通高中教科书·物理（2019版）全套6册知识库。

遵循 [Memex Wiki 宪法](~/memex/CONSTITUTION.md)。
本地法律见 [LAW.md](LAW.md)。

## 目录结构

```
├── corpus/          原文语料（OCR提取的教材正文）
├── docs/wiki/       发布站点（由 publish.sh 生成）
├── wiki/pages/      源页面（markdown + YAML frontmatter）
├── data/            中间数据
├── local/           本地定制
└── ...
```

完整规范见 `~/memex/CONSTITUTION.md` §0.2。

## 快速开始

```bash
# 本地预览
bash wiki/wiki.sh

# 发布
bash publish.sh
```

## GitHub Pages

`https://orangeviolin.github.io/high-school-physics-wiki/`
