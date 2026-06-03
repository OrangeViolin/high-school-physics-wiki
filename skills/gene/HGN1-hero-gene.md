---
name: HGN1-hero-gene
group: HGN
description: 基因引擎 + SVG 渲染器，将书的 DNA（书名、配色、核心概念、连线）表达为 Hero 背景 SVG，支持任意 wiki 复用。每个 wiki 通过 trait 文件定义自己的"基因"。
wu: 60
scope: memex
applicable: true
sources: [memex]
tags: [hero, gene, svg, frontend]
born: 2026-06-04
---

# HGN1: Hero Gene

## 架构

```
wiki/public/hero-gene/
├── gene.js          # 基因引擎：接收 trait + CSS 变量，输出 SVG
├── renderer.js      # SVG 渲染器：将基因 DNA 表达为 SVG 元素
├── traits/          # 各 wiki 独有的"性状"
│   ├── munger.js    # 芒格之道：概念星格布局
│   └── ...          # 其他 wiki 的 trait
└── README.md        # 使用说明
```

## 使用方式

### 1. 创建 wiki 专属 trait

```js
// docs/wiki/local/config/hero-traits/munger.js
export default {
  book: '芒格之道',
  palette: ['#d4aa64', '#e8c478', '#8b1a1a', '#1a1410'],
  hub: { label: '跨学科', x: 50, y: 40 },
  nodes: [
    { label: '安全边际', x: 20, y: 28, group: 'invest' },
    { label: '能力圈',   x: 18, y: 58, group: 'invest' },
    // ...
  ],
  edges: [[0,1], [0,2]],
  style: 'lattice',  // lattice | nebula | radial
};
```

### 2. 在 hero.config.js 中调用

```js
// docs/wiki/local/config/hero.config.js
import { renderHeroSVG } from '{{CDN_BASE}}/hero-gene/gene.js';
import trait from './hero-traits/munger.js';

export function buildHeroBackground() {
  const svg = renderHeroSVG(trait, {
    bg: 'var(--hero-bg)',
    accent: 'var(--accent)',
    text: 'var(--hero-text)',
  });
  return `<div class="hero-cosmos">${svg}</div>`;
}
```

### 3. 无 trait 时的 fallback

不配置 trait 时，gene 引擎自动生成随机粒子背景。
