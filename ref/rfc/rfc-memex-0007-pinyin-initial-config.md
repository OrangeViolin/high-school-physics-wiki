# RFC-memex-0007: 多语言首字过滤 — 补充 category 插件语言感知配置

- **Source wiki**: memex
- **Target**: `local/config/category.js`（新建）、`wiki/public/plugins/category/index.js`（扩展）
- **Status**: implemented
- **Date**: 2026-05-17
- **Issue**: https://github.com/baojie/memex/issues/41

---

## Problem

`wiki/public/plugins/category/index.js` 已完整实现拼音首字母过滤功能：

- 分类页条目数 ≥ 10 时，自动显示 A–Z 首字母筛选条
- `getPinyinInitial(label, pinyinInitial)` 查表返回首字母，查不到则归入 `#`
- 映射表从 `local/config/category.js` 的具名导出 `PINYIN_INITIAL` 读取

但 memex 目前没有 `local/config/category.js`，因此 `pinyinInitial` 始终为 `{}`，筛选条永远不触发。

更深层问题：**memex 是多语言 wiki**，条目 label 同时包含中文、英文、日文。
当前实现假设所有条目都是汉字，英文/日文条目无法通过拼音表归类，行为不一致：

| label 类型 | 当前行为 | 期望行为 |
|-----------|----------|---------|
| 英文（如 "AlexNet"） | `label[0].toUpperCase()` → `A`（已正确） | 同左，无需改动 |
| 中文（如「神经网络」） | 查 `PINYIN_INITIAL`，缺失归 `#` | 查表得 `S` |
| 日文假名（如「ディープ」） | 查不到，归 `#` | 需单独处理或归入 `#` |
| 日文汉字（如「東京」） | 查不到，归 `#` | 按日语读音处理，或保留 `#` |

## Proposed Change

### Part A：新建 `local/config/category.js`（中文映射表）

```js
// 汉字→拼音首字母映射，供 category 插件拼音过滤使用。
// 只需收录 wiki 中实际出现的汉字首字，缺失字自动归入 '#' 桶。
export const PINYIN_INITIAL = {
  A: '安埃奥阿',
  B: '百贝比布伯',
  C: '层超程',
  D: '大对低导',
  F: '反分复冯',
  G: '高感谷规格',
  H: '核互混合汉',
  J: '机基计卷决加积极',
  K: '卡科',
  L: '联量类',
  M: '模目马',
  N: '脑内逆',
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

### Part B：扩展 `getPinyinInitial` 支持多语言

在 `category/index.js` 中，将 `getPinyinInitial` 升级为语言感知版本：

```js
function getPinyinInitial(label, pinyinInitial) {
  const ch = label && label[0];
  if (!ch) return '#';

  // 英文/ASCII：直接取首字母大写
  if (/[A-Za-z]/.test(ch)) return ch.toUpperCase();

  // 数字：归入 '0-9' 桶（显示为 '#'）
  if (/\d/.test(ch)) return '#';

  // 日文假名（平假名 U+3040–U+309F，片假名 U+30A0–U+30FF）：归入 '#'
  // 若未来需要按行段（あ行=A、か行=K 等）排序，可在此扩展
  if (/[぀-ヿ]/.test(ch)) return '#';

  // 中文：查 PINYIN_INITIAL 表
  for (const [letter, chars] of Object.entries(pinyinInitial)) {
    if (chars.includes(ch)) return letter;
  }

  return '#';
}
```

### Part C：筛选条显示逻辑

- `#` 桶（数字/日文/未知）：统一显示为 `#` 按钮，放在末尾
- 英文首字母直接显示（已有）
- 中文按拼音首字母显示（依赖 Part A 映射表）
- 中英文条目混合时，筛选条自然合并，无需特殊处理

### 实施步骤

1. 创建 `local/config/` 目录，新建 `local/config/category.js`（Part A）
2. 更新 `category/index.js` 中的 `getPinyinInitial`（Part B）
3. 在 `buildFirstCharBarHtml` 中，将 `#` 桶按钮置于末尾
4. 本地验证：打开 `type:concept` / `type:person` 分类页，测试中英文混合过滤

## Non-Goals

- 不引入完整拼音库（pypinyin、pinyin.js 等）
- 不实现日文假名按行段（あ行/か行）排序——日文条目极少，归 `#` 即可
- 中文映射表手工维护，按需追加新字

## Implementation

**Review**: faithful
**Date**: 2026-05-17
**Commits**:
- baojie/memex@fb0ca75857e40e0c8a250ca25f5f079e05b7fbe3: implement RFC-memex-0007: 多语言首字过滤 — category 插件语言感知配置
