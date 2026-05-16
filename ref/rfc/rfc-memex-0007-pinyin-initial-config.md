# RFC-memex-0007: 拼音首字过滤 — 补充 PINYIN_INITIAL 配置

- **Source wiki**: memex
- **Target**: `local/config/category.js`（新建）
- **Status**: proposed
- **Date**: 2026-05-17
- **Issue**:

---

## Problem

`wiki/public/plugins/category/index.js` 已完整实现拼音首字母过滤功能：

- 分类页条目数 ≥ 10 时，自动显示 A–Z 首字母筛选条
- `getPinyinInitial(label, pinyinInitial)` 查表返回首字母，查不到则归入 `#`
- 映射表从 `local/config/category.js` 的具名导出 `PINYIN_INITIAL` 读取

但 memex 目前没有 `local/config/` 目录，因此 `pinyinInitial` 始终为 `{}`，
所有条目都归入 `#`，筛选条不显示，功能形同虚设。

## Root Cause

memex 是从 ai-history 模板克隆的新 wiki，`local/config/category.js` 尚未创建。
shiji-kb 的 `PINYIN_INITIAL` 面向历史人名（姓氏字表），与 memex（AI 领域概念+人名）有所不同，不能直接复用。

## Proposed Change

新建 `local/config/category.js`，导出面向 memex 内容的汉字→拼音首字母映射表。

### memex 内容特征

memex wiki 以 AI、计算机、数学领域为主，条目类型包括：
- **人物**（person）：华人姓氏为主，兼有少量日韩人名
- **概念**（concept）：中文术语，如「神经网络」「强化学习」「注意力机制」
- **组织**（organization）：如「谷歌」「百度」「微软」「阿里」
- **事件**（event）：如「深度学习寒冬」「ImageNet 竞赛」

### 实施步骤

1. 创建 `local/config/` 目录
2. 新建 `local/config/category.js`，内容如下：

```js
// 汉字→拼音首字母映射，供 category 插件拼音过滤使用。
// 只需收录 wiki 中实际出现的汉字首字，缺失字自动归入 '#' 桶。
export const PINYIN_INITIAL = {
  A: '安埃奥',
  B: '百贝比布',
  C: '层超程',
  D: '大对低导',
  E: '鄂',
  F: '反分复冯',
  G: '高感谷规格',
  H: '核互混合汉',
  J: '机基计卷决加积极',
  K: '卡科',
  L: '联量类',
  M: '模目马',
  N: '脑内逆',
  O: '欧',
  P: '苹评',
  Q: '强全迁',
  R: '人认',
  S: '深生神数',
  T: '图推特腾',
  W: '网微',
  X: '小线学',
  Y: '语遥压阴有',
  Z: '自注张知转增',
};
```

3. 在后续内容增长过程中，遇到新的未覆盖首字，按需追加到对应字母桶。

### 验证方法

- 本地运行 `bash wiki/wiki.sh`，打开任一有 10+ 条目的分类页（如 `type:concept`）
- 顶部应出现 A–Z 筛选条，点击字母可过滤

## Non-Goals

- 不引入完整拼音库（pinyin.js 等），映射表保持手工维护
- 不修改 category 插件本身（代码已完善）
- 不处理非汉字条目（英文首字母由 `label[0].toUpperCase()` 直接处理）
