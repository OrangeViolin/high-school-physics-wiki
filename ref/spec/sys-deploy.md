# Wiki 部署规范

> 适用于 memex 多 Wiki 共享引擎架构下各子 wiki 的发布与服务器部署。

---

## 一、三种部署目标

| 目标 | 托管方 | 适用 wiki | 技术路径 |
|------|--------|----------|---------|
| **GitHub Pages** | GitHub | 默认方案（宪法 §0.2） | `docs/` 作 submodule，push submodule repo |
| **Droplet（wiki-1）** | 自有 VPS + Nginx | 需要自定义域名/功能 | `git subtree` 推送 gh-pages 分支；服务器定期 pull |
| **Cloudflare Pages** | Cloudflare | aima 等（见 sys-dual-env.md） | CF 直接监听 GitHub 主仓库，自动构建 |

**git subtree + gh-pages 方案专属于 Droplet 部署路径。** 不要将它与 GitHub Pages 的 submodule 方案混用。

---

## 二、架构图

### GitHub Pages（方案一）

```
开发机
  └── publish.sh → docs/wiki/
       └── cd docs && git push    → GitHub repo（gh-pages source）
                                         │
                                  GitHub Pages CDN → 浏览器
```

### Droplet VPS（方案二）

```
开发机
  └── publish.sh → docs/wiki/
       └── git subtree push --prefix=docs/wiki origin gh-pages
                                         │
                              GitHub gh-pages 分支（中转）
                                         │
                              wiki-1 wiki-sync.sh（每 5 分钟 cron）
                              git clone --depth 1 → rsync
                                         │
                              /var/www/wikis/<name>/ → Nginx → 浏览器
```

### Cloudflare Pages（方案三）

```
开发机
  └── publish.sh → docs/wiki/
       └── git push origin main
                  │
           Cloudflare Pages 监听 → 自动构建 → CDN → 浏览器
```

详见 [`sys-dual-env.md`](sys-dual-env.md)。

---

## 三、本地仓库结构（宪法 §0.2）

```
wiki-root/
├── publish.sh               # 发布脚本：打包资源 → docs/wiki/
├── docs/                    # 发布根目录（submodule 或普通目录，因方案而异）
│   └── wiki/                # publish.sh 的输出目标
│       ├── pages/           #   构建好的页面（.md 文件）
│       ├── history/         #   页面修订历史
│       ├── pages.json       #   注册表
│       ├── pages.lite.json  #   精简注册表
│       ├── js/local/        #   local/config/ 编译产物
│       └── index.html       #   引用 CDN memex.min.js
├── corpus/                  # 原文语料（不发布）
├── data/                    # 数据资产（不发布）
├── local/                   # 本 wiki 定制（不发布）
└── ref/                     # 参考文档（不发布）
```

**gh-pages 分支的根目录**（Droplet 方案）对应 `docs/wiki/` 的全部内容，服务器拉取后直接由 Nginx 服务。

---

## 四、Droplet 方案：初始化 gh-pages 分支

首次执行一次：

```bash
# 1. 确保 docs/wiki/ 已有初始内容并已提交到 main
bash publish.sh
git add docs/wiki/
git commit -m "wiki: 初始构建产物"
git push origin main

# 2. 用 subtree 创建 gh-pages 分支
git subtree push --prefix=docs/wiki origin gh-pages
```

完成后，GitHub `gh-pages` 分支的根目录即为 `docs/wiki/` 的内容。

---

## 五、Droplet 方案：日常发布流程

```bash
# 1. 构建发布产物
bash publish.sh

# 2. 提交到 main
git add docs/wiki/
git commit -m "wiki: 更新页面"
git push origin main

# 3. 推送到 gh-pages 分支（供 wiki-1 拉取）
git subtree push --prefix=docs/wiki origin gh-pages
```

可将步骤 3 写入 `publish.sh` 末尾（仅 Droplet 方案）：

```bash
#!/usr/bin/env bash
set -euo pipefail

if [[ -n "$(git status --porcelain)" ]]; then
  echo "Error: 工作区有未提交的更改" >&2
  exit 1
fi

BRANCH=$(git rev-parse --abbrev-ref HEAD)
if [[ "$BRANCH" != "main" ]]; then
  echo "Error: 当前不在 main 分支（在 $BRANCH）" >&2
  exit 1
fi

# 构建注册表（各 wiki 补充具体构建命令）
python3 "$MEMEX_ROOT/wiki/scripts/build_registry.py" docs/wiki/pages \
  --out docs/wiki/pages.json \
  --out-lite docs/wiki/pages.lite.json

git push origin main
git subtree push --prefix=docs/wiki origin gh-pages

echo "发布完成"
```

> **注**：`/wiki` skill 调用 `wiki/scripts/wiki_commit.sh`，是宪法 §1.2 的授权提交路径。

---

## 六、subtree push 冲突处理

`git subtree push` 偶尔因远程 `gh-pages` 历史分叉而失败。

**方式 A（推荐）**：强制重建 gh-pages 分支

```bash
git push origin "$(git subtree split --prefix=docs/wiki main)":gh-pages --force
```

**方式 B**：先拉取再推

```bash
git subtree pull --prefix=docs/wiki origin gh-pages
git subtree push --prefix=docs/wiki origin gh-pages
```

`gh-pages` 由 subtree 单向生成，不在该分支上直接提交，方式 A 更省心。

---

## 七、服务器端同步（Droplet 专属）

### 7.1 目录约定

```
/var/www/wikis/
├── honglou/          ← honglou.memify.wiki
├── tongjian/         ← tongjian.memify.wiki
├── shiji/            ← shiji.memify.wiki
└── threebody/        ← threebody.memify.wiki
```

每个目录直接存放 wiki 的 HTML/MD 文件，**不含 `.git/`**。

### 7.2 同步脚本

`/usr/local/bin/wiki-sync.sh`：

```bash
#!/usr/bin/env bash
set -euo pipefail

declare -A WIKIS=(
  ["baojiexigua/wiki-honglou"]="/var/www/wikis/honglou"
  ["baojiexigua/wiki-tongjian"]="/var/www/wikis/tongjian"
  ["baojiexigua/wiki-shiji"]="/var/www/wikis/shiji"
  ["baojiexigua/wiki-threebody"]="/var/www/wikis/threebody"
)

TMPROOT=$(mktemp -d)
trap "rm -rf $TMPROOT" EXIT

for repo in "${!WIKIS[@]}"; do
  target="${WIKIS[$repo]}"
  tmpdir="$TMPROOT/$(basename $repo)"

  echo "[$(date -Iseconds)] Syncing $repo -> $target"

  # 浅克隆 gh-pages 分支（--depth=1 只取最新快照，文件层级 100% 完整）
  git clone \
    --branch gh-pages \
    --single-branch \
    --depth 1 \
    "https://github.com/${repo}.git" \
    "$tmpdir"

  rm -rf "$tmpdir/.git"

  mkdir -p "$target"
  rsync -a --delete "$tmpdir/" "$target/"

  echo "[$(date -Iseconds)] 已更新 $target"
done
```

```bash
chmod +x /usr/local/bin/wiki-sync.sh
```

### 7.3 Cron 调度

```cron
# 每 5 分钟同步一次所有 wiki
*/5 * * * * /usr/local/bin/wiki-sync.sh >> /var/log/wiki-sync.log 2>&1
```

### 7.4 Nginx 配置

```nginx
server {
    listen 443 ssl http2;
    server_name ~^(?<wiki>[a-z0-9-]+)\.memify\.wiki$;

    root /var/www/wikis/$wiki;
    index index.html;

    # 防御性兜底：拒绝所有点开头路径（.git、.env 等）
    location ~ /\. {
        deny all;
        return 404;
    }

    location / {
        try_files $uri $uri/ $uri.html =404;
    }
}
```

---

## 八、安全保证

| 保证项 | 实现方式 |
|--------|---------|
| 服务器无 `.git/` | 同步脚本 `rm -rf "$tmpdir/.git"` 后再 rsync |
| 服务器无脚本/语料 | gh-pages 分支天然只含 `docs/wiki/` 内容 |
| 防御性兜底 | Nginx `location ~ /\.` 拒绝所有点开头路径 |
| 原子更新 | 先克隆到临时目录，再 `rsync --delete` 替换 |
| 历史与源码不外泄 | `corpus/`、`data/`、`local/` 不进 `docs/wiki/` |

---

## 九、常见操作速查

| 场景 | 命令 |
|------|------|
| 日常发布（Droplet） | `bash publish.sh` |
| 强制重建 gh-pages 分支 | `git push origin "$(git subtree split --prefix=docs/wiki main)":gh-pages --force` |
| 服务器手动触发同步 | `sudo /usr/local/bin/wiki-sync.sh` |
| 查看同步日志 | `tail -f /var/log/wiki-sync.log` |
| 删除 gh-pages 分支重来 | `git push origin --delete gh-pages` |

---

## 十、注意事项

1. **不要在 `gh-pages` 分支上直接 commit**——它应完全由 `git subtree push` 单向生成
2. **`docs/wiki/` 路径不要改名**——`--prefix` 参数依赖固定路径
3. **首次推送历史较长时较慢**——subtree 会重写整段历史；后续增量很快
4. **`publish.sh` 须先于 subtree push 执行**——确保 `pages.json` 等注册表文件已更新
5. **`docs/wiki/` 不得包含敏感构建产物**——发布前在 `publish.sh` 里过滤 `.env`、调试日志等

---

## 参考

- `CONSTITUTION.md §0.2` — wiki 目录结构（docs/ 为 submodule 的 GitHub Pages 原始约定）
- [`sys-directory-wiki.md`](sys-directory-wiki.md) — wiki 实例目录详解
- [`sys-dual-env.md`](sys-dual-env.md) — Cloudflare Pages 方案与本地开发双兼容设计
- [`sys-ports.md`](sys-ports.md) — 本地预览端口约定
