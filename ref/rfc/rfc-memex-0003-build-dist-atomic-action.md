# RFC-memex-0003: 新增 PRJ7-build-dist 原子动作

- **Source wiki**: memex
- **Target**: `skills/atomic/PRJ7-build-dist.md`（新建）
- **Status**: implemented
- **Date**: 2026-05-17
- **Issue**: https://github.com/baojie/memex/issues/33

## Problem

当前构建引擎 CDN bundle 需要手动执行 `bash wiki/scripts/dist_build.sh`，没有原子动作封装：

1. 开发者可能忘记重建 dist（修改引擎后直接部署，CDN 仍是旧版）
2. 构建后缺少自动验证（产物完整性、注释剥离、版本清单生成）
3. 版本化管理（RFC-memex-0002 新增的 dist-version.json 和内容哈希文件名）需要手动确认

## Proposed change

在 `skills/atomic/` 下新建 `PRJ7-build-dist.md` 原子动作，封装 dist 构建全流程：

### 原子动作定义

```yaml
---
> **命名备注**：本 RFC 写作时使用旧术语「原子动作」，2026-05-17 起统一更名为「基因」，见 RFC-memex-0013。
name: PRJ7-build-dist
description: 构建引擎 CDN bundle——运行 dist_build.sh，验证产物完整性、注释剥离、版本清单。
wu: 10
scope: memex-admin
sources: [memex]
---
```

### 执行步骤

1. **预检查**
   - 确认在 memex 仓库根目录
   - 检查 `wiki/scripts/dist_build.sh` 存在
   - check `git status` 无未提交的引擎文件修改（构建前应已提交）

2. **构建**
   - 运行 `bash wiki/scripts/dist_build.sh`
   - 捕获 stdout/stderr，确认构建成功

3. **验证**
   - `docs/dist/dist-version.json` 存在且含 `css` 字段
   - `docs/dist/css/main.<hash>.css` 存在（哈希与 version.json 一致）
   - `docs/dist/css/main.css` 存在（无版本副本）
   - `grep '@used-by' docs/dist/css/main.css` 返回空（注释已剥离）

4. **报告**
   - 输出版本化 CSS 文件名和哈希
   - 输出各产物体积
   - 成功/失败状态

### 后续扩展

JS core.js 和插件版本化落地后，在此原子动作中补充对应验证步骤。

## Test case

1. 在 memex 仓库根目录运行原子动作
2. 构建成功，无错误
3. 验证检查全部通过
4. 产物符合 `ref/spec/sys-asset-versioning.md` 规范

---

## Implementation

**Review**: faithful
**Date**: 2026-05-17
**Commits**:
- baojie/memex@3fcdb3e34d0f32b62c22f00f3de8efafee9ead79: implement RFC-memex-0003
