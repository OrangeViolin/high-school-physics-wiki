---
name: CHK13-deploy-verify
group: CHK
description: wiki 部署验证（D01–D07）：章节完整性、配置字段、HTTP/文件可达、编码洁净度、TOC wikilink 解析、导航字段连续性。替代 BIRTH.spec.md Phase 4-D 的 4 项人工浏览器检查。
wu: 3
scope: all-wikis
applicable: true
sources: [ggs]
tags: [deployment, verification, phase4]
born: 2026-05-24
rfc: RFC-ggs-0007---

# CHK13: 部署验证

**定义**：对本地 wiki 实例执行七项自动化检查，替代 Phase 4-D 的人工浏览器验证。**只报告，不修改。**

## 前置条件

- `local/chapter_list.py` 已定义 `EXPECTED_CHAPTERS`（CHK12 前置条件，已有）
- `docs/wiki/pages.json` 已生成

## 检查项

| 项 | 内容 | 前置 |
|----|------|------|
| D01 | `pages.json` 章节完整性：EXPECTED_CHAPTERS 全部注册，type/book_seq 正确 | pages.json |
| D02 | `home.js` / `hero.js` / `chapter.config.js` 关键字段存在 | 配置文件 |
| D03 | HTTP 可达（首页/pages.json）+ 文件系统（index.html/pages.json 存在）| 文件系统；HTTP 需 daemon |
| D04 | 所有 wiki 页面 UTF-8 洁净（无 U+FFFD）| pages 目录 |
| D05 | TOC 页 wikilink 全部可解析至 pages.json | pages.json + TOC 页 |
| D06 | ⚠️ 可选：daemon restart 后 D03 持久化（需手动验证）| daemon |
| D07 | 章节 `book_seq` 连续无缺口；TOC_PAGE_ID 已注册 | pages.json |

## 用法

```bash
python3 wiki/scripts/verify_deploy.py
# 若已知端口
python3 wiki/scripts/verify_deploy.py --port 1889
```

脚本位于 `$MEMEX_ROOT/wiki/scripts/verify_deploy.py`，各 wiki 从项目根目录执行。

## 输出格式

```
CHK13 deploy-verify 结果

D01: ✅ PASS
D02: ✅ PASS
D03: ✅ PASS
  [跳过] daemon 未运行（port=None），仅文件系统检查
D04: ✅ PASS
D05: ✅ PASS
D06: ✅ PASS
  [可选] daemon 正在运行。如需验证重启持久化，请手动执行：...
D07: ✅ PASS

整体结论: PASS
```

## 注意事项

- D06 为可选步骤：脚本仅打印手动验证指令，不自动执行 daemon restart
- D03 HTTP 检查需 daemon 已启动；未启动时降级为文件系统检查（不报 FAIL）
- 配置文件路径：`docs/wiki/local/config/`（非 `local/config/`）

## WU 说明

3 WU = 扫描一个 wiki 全部章节页（D04）+ 注册表校验（D01/D05/D07）。
