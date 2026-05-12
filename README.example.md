# {{Wiki Name}}

{{One-sentence description of the wiki}}

遵循 [Memex Wiki 宪法](~/memex/CONSTITUTION.md)。
本地法律见 [LAW.md](LAW.md)。

## 目录结构

```
├── corpus/          原文语料
├── site/            发布网站（git submodule）
├── docs/            构建文档
├── data/            中间数据
├── local/           本地定制
└── ...
```

完整规范见 `~/memex/CONSTITUTION.md` §0.2。

## 快速开始

```bash
# 初始化 skills
MEMEX_ROOT="$HOME/memex"
ln -s "$MEMEX_ROOT/.claude/skills/butler" .claude/skills/butler
ln -s "$MEMEX_ROOT/.claude/skills/enrich" .claude/skills/enrich
ln -s "$MEMEX_ROOT/.claude/skills/wiki"   .claude/skills/wiki

# 本地预览
bash "$MEMEX_ROOT/wiki/wiki.sh"

# 发布
bash publish.sh
git add site && git commit -m "wiki: update" && git push
```

## 相关链接

- [Memex 共享代码库](~/memex)
- {{GitHub Pages URL}}
