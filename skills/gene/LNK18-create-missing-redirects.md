---
id: LNK18-create-missing-redirects
group: LNK
wu: 5
diff_limit: 每轮一批
sources: [shiji-kb]
scope: general
applicable: true
origin: shiji-kb scripts/create_missing_redirects.py——高频缺失页面自动创建 redirect；2026-05 移植
tags: []
born: 2026-05-17
---

# LNK18 create-missing-redirects — 缺失页面重定向创建

**定义**：为高频缺失页面创建 redirect 文件。支持 JSON 映射文件或命令行直接指定 source→target 对。

与 LNK10 的区分：LNK10 是手动建单个 redirect，本动作是批量自动创建。

## 脚本

```bash
# 从 JSON 映射文件创建
python3 wiki/scripts/create_missing_redirects.py redirects.json

# 从命令行指定
python3 wiki/scripts/create_missing_redirects.py --map "汉武帝:刘彻" "吕太后:吕后"

# 指定页面目录
python3 wiki/scripts/create_missing_redirects.py --map "foo:bar" --pages-dir docs/wiki/pages
```

### 映射文件格式

```json
{
  "汉武帝": "刘彻",
  "吕太后": "吕后",
  "周庄王": "东周庄王"
}
```

## WU 说明

5 WU（映射准备 1 WU + 批量创建 3 WU + 验证 1 WU）。
