# RFC-memex-0033: 时区插件——设置可选本地时区，时间按本地显示

- **Status**: implemented
- **Date**: 2026-05-27
- **Issue**: https://github.com/baojie/memex/issues/198
- **Source wiki**: memex
- **Target**: `wiki/public/plugins/timezone/`（新插件目录）及各时间显示插件

---

## Problem

当前 wiki 中所有时间相关的地方（recent changes、history、文章时间戳等）均以服务器原始时间显示，缺少时区概念。用户在不同时区查看时，看到的时间与实际本地时间不一致，造成困惑。

具体问题：

1. **无时区意识**：所有时间存储/显示使用服务器本地时间或 UTC，未考虑用户所在时区
2. **存储格式不统一**：各插件可能以不同格式存储时间（字符串、Date 对象等），无法统一转换
3. **设置缺失**：无用户可配置的时区设置入口

## Root cause

Wiki 各插件在实现时间显示功能时，直接使用 `new Date().toString()` 或服务器返回的原始时间字符串，未在显示层做时区转换。数据层也未统一采用 Unix timestamp（UTC + 时区无关）作为存储格式。

## Proposed change

### 1. 时间存储标准化

所有涉及时间记录的插件（recent、history、bookmark 等），将时间存储格式统一为 **Unix timestamp（毫秒）**：

```js
// 存储时
store.timestamp = Date.now();  // 或 new Date().getTime()

// 传输时（API/JSON）
{ "time": 1716800000000 }
```

### 2. 新建 timezone 插件

目录：`wiki/public/plugins/timezone/`

包含：
- **设置面板**：在 wiki 设置（Settings）页面添加时区选择下拉框
  - 默认值：`Intl.DateTimeFormat().resolvedOptions().timeZone`（浏览器自动检测）
  - 可选值：IANA timezone 列表（如 `Asia/Shanghai`、`America/New_York`、`Europe/London` 等）
  - 存入 `localStorage` 或插件配置
- **格式化工具函数**：导出 `formatLocalTime(timestamp, timezone?)` 函数
  - 内部使用 `Intl.DateTimeFormat` 进行时区转换
  - 支持自定义格式（日期、时间、相对时间）
- **Hook 集成**：注册 `core.hooks.onFormatTime`，供其他插件调用

### 3. 改造现有时间显示插件

以下插件的时间显示改为调用 `formatLocalTime()`：

| 插件 | 改动点 |
|------|--------|
| recent changes | 列表中的时间戳改为本地时区显示 |
| history | 版本时间改为本地时区显示 |
| （其他涉及时间显示的插件） | 按同样方式改造 |

### 4. 设置页集成

在 `wiki/public/js/settings.js`（或对应设置页面）加入时区选择器，使用 timezone 插件提供的配置。

### 5. BIRTH 初始化询问

在 BIRTH 初始化流程中新增一步，询问用户默认时区：

```
Step: 选择默认时区
Prompt: 你的本地时区是？(默认: Asia/Shanghai)
Options: IANA timezone 列表
```

BIRTH 将用户选择的时区写入 `local/config.md`，作为该 wiki 实例的默认时区配置：

```
TIMEZONE=Asia/Shanghai
```

timezone 插件在初始化时读取此配置作为默认值，用户后续可在设置页面覆盖。

---

## 实施清单

1. 新建 `wiki/public/plugins/timezone/index.js`：插件核心（设置 + 格式化函数）
2. 新建 `wiki/public/plugins/timezone/README.md`：插件说明
3. 改造 recent changes 插件时间显示
4. 改造 history 插件时间显示
5. 在设置页面加入时区选择器
6. BIRTH 初始化流程增加时区询问，写入 `local/config.md`
7. 检查并改造其他涉及时间显示的插件

## Implementation

**Review**: faithful
**Date**: 2026-05-27
**Commits**:
- baojie/memex@e8c2c9c61234b62eb029fd6cb01a7e2d3f1ebfae: feat(plugins): 实现 RFC-memex-0033 时区插件
