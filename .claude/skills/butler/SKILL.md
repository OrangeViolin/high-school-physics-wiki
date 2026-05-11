---
name: butler
description: 启动 Wiki 管家永续 loop。两队列系统（content/housekeeping）。每轮：W1队列选任务→W2执行→W3自评→记账，无需用户逐轮确认。每11轮discover+housekeeping-scan，每17轮自动/wiki发布，每29轮W5反思，每37轮H17覆盖扫描。项目路径见 local/config.md。
---

启动时请读取以下文件作为完整规范：

1. `skills/butler/SKILL.md` — 通用流程与规则
2. `skills/butler/local/config.md` — 本项目路径、实例角色、项目专属覆盖
