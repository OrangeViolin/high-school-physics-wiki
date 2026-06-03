// Hero Gene — SVG 渲染器
// 将基因 DNA 表达为 SVG 元素，支持 CSS 变量继承
// RFC-munger-0003

export function renderLattice(trait, palette, cssVars = {}) {
  const { nodes, edges, hub } = trait;
  const W = 100, H = 100;
  const accent = cssVars.accent || palette[0];
  const textColor = cssVars.text || '#e0e0e0';
  const bgColor = cssVars.bg || 'transparent';

  const edgeLines = (edges || []).map(([i, j], idx) => {
    const ni = nodes[i], nj = nodes[j];
    if (!ni || !nj) return '';
    return `<line x1="${ni.x}%" y1="${ni.y}%" x2="${nj.x}%" y2="${nj.y}%"
      stroke="${accent}" stroke-opacity="0.15" stroke-width="0.3">
      <animate attributeName="stroke-opacity" values="0.15;0.4;0.15" dur="${(3 + idx % 4)}s" repeatCount="indefinite"/>
    </line>`;
  }).join('\n    ');

  const nodeCircles = nodes.map((n, i) => {
    const isHub = hub && n.label === hub.label;
    const r = isHub ? 4.5 : 2 + (i % 3);
    const col = palette[i % palette.length];
    return `<g>
      <circle cx="${n.x}%" cy="${n.y}%" r="${r}" fill="${col}" opacity="0.7"
        stroke="${accent}" stroke-width="${isHub ? 1.5 : 0.3}">
        <animate attributeName="r" values="${r};${r + (isHub ? 1 : 0.5)};${r}" dur="${(2 + i % 3)}s" repeatCount="indefinite"/>
      </circle>
      <text x="${n.x}%" y="${parseFloat(n.y) + (isHub ? 8 : 5)}%" text-anchor="middle"
        fill="${textColor}" font-size="${isHub ? 4 : 2.5}" opacity="0.8"
        font-family="sans-serif">${n.label}</text>
    </g>`;
  }).join('\n    ');

  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="100%" height="100%"
    style="background:${bgColor}">
    <defs>
      <radialGradient id="hero-glow" cx="50%" cy="40%" r="65%">
        <stop offset="0%" stop-color="${accent}" stop-opacity="0.12"/>
        <stop offset="100%" stop-color="${bgColor}" stop-opacity="0"/>
      </radialGradient>
      <filter id="hero-glow-filter"><feGaussianBlur stdDeviation="0.5" result="blur"/><feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    </defs>
    <rect width="${W}" height="${H}" fill="url(#hero-glow)"/>
    <g filter="url(#hero-glow-filter)">
      ${edgeLines}
      ${nodeCircles}
    </g>
  </svg>`;
}

export function renderNebula(trait, palette, cssVars = {}) {
  const { nodes, hub } = trait;
  const W = 100, H = 100;
  const accent = cssVars.accent || palette[0];
  const bgColor = cssVars.bg || 'transparent';

  // 从节点分布推断星云中心
  const cx = hub ? parseFloat(hub.x) : 50;
  const cy = hub ? parseFloat(hub.y) : 40;

  const blobs = palette.map((col, i) => {
    const ox = (i - palette.length/2) * 8;
    const oy = ((i % 3) - 1) * 6;
    return `<ellipse cx="${cx + ox}%" cy="${cy + oy}%" rx="${20 + i * 5}%" ry="${15 + i * 3}%"
      fill="${col}" opacity="0.08"><animate attributeName="opacity" values="0.08;0.15;0.08"
      dur="${(5 + i * 2)}s" repeatCount="indefinite"/></ellipse>`;
  }).join('\n    ');

  const particles = (nodes || []).map((n, i) => {
    return `<circle cx="${n.x}%" cy="${n.y}%" r="1.5" fill="${palette[i % palette.length]}"
      opacity="0.6"><animate attributeName="opacity" values="0.6;0.2;0.6"
      dur="${(2 + i % 4)}s" begin="${(i * 0.3).toFixed(1)}s" repeatCount="indefinite"/></circle>`;
  }).join('\n    ');

  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="100%" height="100%"
    style="background:${bgColor}">
    <defs>
      <radialGradient id="hero-glow-n" cx="${cx}%" cy="${cy}%" r="60%">
        <stop offset="0%" stop-color="${accent}" stop-opacity="0.15"/>
        <stop offset="100%" stop-color="${bgColor}" stop-opacity="0"/>
      </radialGradient>
    </defs>
    <rect width="${W}" height="${H}" fill="url(#hero-glow-n)"/>
    ${blobs}
    ${particles}
  </svg>`;
}

export function renderRadial(trait, palette, cssVars = {}) {
  const { nodes, hub } = trait;
  const W = 100, H = 100;
  const accent = cssVars.accent || palette[0];
  const textColor = cssVars.text || '#e0e0e0';
  const bgColor = cssVars.bg || 'transparent';
  const cx = hub ? parseFloat(hub.x) : 50;
  const cy = hub ? parseFloat(hub.y) : 40;

  const spokes = (nodes || []).map((n, i) => {
    const angle = (360 / nodes.length) * i;
    const dist = 35 + (i % 3) * 5;
    const nx = cx + dist * Math.cos(angle * Math.PI / 180);
    const ny = cy + dist * Math.sin(angle * Math.PI / 180);
    return `<g>
      <line x1="${cx}%" y1="${cy}%" x2="${nx}%" y2="${ny}%"
        stroke="${accent}" stroke-opacity="0.1" stroke-width="0.3"/>
      <circle cx="${nx}%" cy="${ny}%" r="${2 + (i % 2)}"
        fill="${palette[i % palette.length]}" opacity="0.7">
        <animate attributeName="opacity" values="0.7;0.3;0.7" dur="${(3 + i % 3)}s" repeatCount="indefinite"/>
      </circle>
      <text x="${nx}%" y="${ny + 4}%" text-anchor="middle" fill="${textColor}"
        font-size="2.5" opacity="0.8" font-family="sans-serif">${n.label}</text>
    </g>`;
  }).join('\n    ');

  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="100%" height="100%"
    style="background:${bgColor}">
    <defs>
      <radialGradient id="hero-glow-r" cx="${cx}%" cy="${cy}%" r="55%">
        <stop offset="0%" stop-color="${accent}" stop-opacity="0.2"/>
        <stop offset="100%" stop-color="${bgColor}" stop-opacity="0"/>
      </radialGradient>
    </defs>
    <rect width="${W}" height="${H}" fill="url(#hero-glow-r)"/>
    <circle cx="${cx}%" cy="${cy}%" r="${hub ? 5 : 3}" fill="${accent}" opacity="0.5"/>
    ${spokes}
  </svg>`;
}
