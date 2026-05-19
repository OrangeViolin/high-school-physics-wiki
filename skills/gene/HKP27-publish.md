---
id: HKP27-publish
group: HKP
wu: 20
diff_limit: git commit
sources: [shiji-kb]
applicable: true
priority: H-P3（每17轮）
scope: general
tags: []
born: 2026-05-17
---

# HKP27 publish — 发布 Wiki

**定义**：执行 wiki 发布流程：重建注册表 → 同步静态文件 → git commit → push。

## 触发时机

- 每 17 轮（`round % 17 == 0`）
- 或距上次发布 > 15 轮
- 或手动触发

## 前置条件

- 无 fail 状态的未完成锁
- 有实质性内容变更（有新增/修改页面）

## 执行步骤（通用）

1. 重建注册表：`python3 wiki/scripts/build_registry.py`
2. 运行发布脚本（同步 site/）：`bash wiki/scripts/publish.sh`
3. git add（仅相关目录）
4. git commit（含轮次信息的消息格式，见 local/）
5. git push

## commit 消息格式（通用）

```
wiki: butler R<起始>-R<当前> 新建<X>页 更新<Y>页
```

## 后置检查

```bash
git log --oneline -1
# 看到新 commit
```

（具体脚本路径和 git add 路径见 local/HKP27-publish.md）
