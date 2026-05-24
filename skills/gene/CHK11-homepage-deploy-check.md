---
name: CHK11-homepage-deploy-check
group: CHK
description: 首页/部署可访问性标准化核验（L1–L6 六层检查体系）。L1–L5 可用 curl 自动完成，L6 人工浏览器确认。用于 BIRTH Phase 9-E 本地验证和部署后回归验证。
wu: 20
scope: memex-admin
applicable: true
sources: [memex]
tags: [verification, deployment, homepage]
born: 2026-05-22
rfc: RFC-aima-0074---

# CHK11: 首页/部署可访问性标准化核验

对本地运行的 wiki 实例执行六层检查，验证首页和关键可访问性完整。执行前确认 wiki-daemon 已启动（`./wiki-daemon.sh start`）。

## 前置变量

```bash
PORT=<项目端口，见 local/config.md>
BASE=http://localhost:$PORT
```

---

## L1 HTTP 可达性

```bash
curl -s -o /dev/null -w "首页        %{http_code}\n" $BASE/
curl -s -o /dev/null -w "pages.json  %{http_code}\n" $BASE/pages.json
curl -s -o /dev/null -w "plugins.json %{http_code}\n" $BASE/plugins.json
```

全部应为 `200`。

---

## L2 静态资产

```bash
curl -s -o /dev/null -w "memex.min.css  %{http_code}  %{size_download}B\n" $BASE/css/memex.min.css
curl -s -o /dev/null -w "memex.min.js   %{http_code}  %{size_download}B\n" $BASE/js/memex.min.js
curl -s -o /dev/null -w "memex.min.js.map %{http_code} %{size_download}B\n" $BASE/js/memex.min.js.map
```

全部 `200` 且 size > 0。

---

## L3 数据文件

```bash
# pages.json — 注册表格式合法
curl -s $BASE/pages.json | python3 -c "
import json,sys
d=json.load(sys.stdin)
print(f'pages_count={d[\"page_count\"]}, generated={d[\"generated\"]}')
"

# plugins.json — 插件列表可加载
curl -s $BASE/plugins.json | python3 -c "
import json,sys
d=json.load(sys.stdin)
print(f'{len(d)} plugins loaded')
"
```

两个文件均应 JSON 格式合法且字段完整。

---

## L4 配置文件

```bash
for f in local/LocalSettings.js local/config/types.js local/config/hero.js \
         local/config/home.js local/config/infobox.js local/config/variables.js \
         local/config/i18n.config.js local/config/srh1.config.json; do
  echo -n "$f = "
  curl -s -o /dev/null -w "%{http_code}\n" "$BASE/$f"
done
```

全部应为 `200`（文件不存在时 404，需确认项目是否使用该配置）。

---

## L5 Plugin 可访问性

```bash
curl -s $BASE/plugins.json | python3 -c "
import json,sys,subprocess
plugins=json.load(sys.stdin)
for p in plugins:
    name=p if isinstance(p,str) else p.get('id',p.get('name',''))
    r=subprocess.run(['curl','-s','-o','/dev/null','-w','%{http_code}',
                      f'http://localhost:\$PORT/plugins/{name}/index.js'],
                     capture_output=True, text=True)
    print(f'plugins/{name}/index.js  {r.stdout}')
"
```

全部应为 `200`。

---

## L6 ⚠️ 人工检查（浏览器）

| 检查项 | 操作 | 预期 |
|--------|------|------|
| 首页布局 | 打开 `$BASE/` | topnav、搜索框、slogan 正常显示 |
| 文章页渲染 | 点击任意词条 | 正文、wikilink、PN 引注正常渲染 |
| Infobox | 查看词条右侧 | 信息框字段完整 |
| 搜索 | 搜索任意词 | 结果列表、高亮正常 |
| 设置面板 | 点 Settings | 面板弹出/收起正常 |
| Special 页 | 点 All Pages | 列表分页正常 |
| 控制台 | F12 → Console | 无未捕获异常 |

---

## 故障诊断

| 失败表现 | 常见原因 | 排查命令 |
|---------|---------|---------|
| CSS/JS 404 | ENGINE_DIR 错误或 bundle 未构建 | `ls $ENGINE_DIR/css/ $ENGINE_DIR/js/` |
| plugin 404 | dist 缺 plugin 目录 | `ls $ENGINE_DIR/plugins/*/index.js` |
| pages.json 格式异常 | registry 未重建 | `python3 $REGISTRY_SCRIPT $PUBLIC_DIR/pages --out $PUBLIC_DIR/pages.json` |
| FTS 无结果 | fts-index.json 未构建 | `python3 $MEMEX_ROOT/wiki/scripts/build_fts_index.py .` |
| config 404 | 文件未生成或路径错误 | `ls local/config/` |

---

## 验证报告模板

```
CHK11 验证报告 — <wiki名> <日期>
L1 HTTP 可达性:   PASS / FAIL（详情）
L2 静态资产:      PASS / FAIL（详情）
L3 数据文件:      PASS / FAIL（详情）
L4 配置文件:      PASS / FAIL（详情）
L5 Plugin 可访问性: PASS / FAIL（详情）
L6 人工检查:      PASS / FAIL（详情）
整体结论: PASS / FAIL
```
