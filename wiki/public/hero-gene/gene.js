// Hero Gene Engine — 基因引擎
// 接收 trait（书 DNA）+ CSS 变量，输出 Hero SVG
// RFC-munger-0003
// Usage:
//   import { renderHeroSVG } from '{{CDN_BASE}}/hero-gene/gene.js';
//   const svg = renderHeroSVG(trait, cssVars);
//   document.getElementById('hero').innerHTML = svg;

import { renderLattice, renderNebula, renderRadial } from './renderer.js';

export function renderHeroSVG(trait, cssVars = {}) {
  if (!trait || !trait.nodes || trait.nodes.length === 0) {
    return _fallbackParticles(cssVars);
  }

  const style = trait.style || 'lattice';
  const palette = trait.palette || ['#4a90d9', '#7b68ee', '#2c3e50'];

  switch (style) {
    case 'nebula':  return renderNebula(trait, palette, cssVars);
    case 'radial':  return renderRadial(trait, palette, cssVars);
    default:        return renderLattice(trait, palette, cssVars);
  }
}

function _fallbackParticles(cssVars = {}) {
  const count = 30;
  const circles = Array.from({ length: count }, (_, i) => {
    const cx = 5 + Math.random() * 90;
    const cy = 5 + Math.random() * 90;
    const r = 1 + Math.random() * 3;
    const opacity = 0.2 + Math.random() * 0.5;
    const delay = (Math.random() * 5).toFixed(1);
    return `<circle cx="${cx}%" cy="${cy}%" r="${r}" fill="${cssVars.accent || '#888'}"
      opacity="${opacity}"><animate attributeName="opacity" values="${opacity};${(opacity*0.3).toFixed(2)};${opacity}"
      dur="${3 + Math.random() * 4}s" begin="${delay}s" repeatCount="indefinite"/></circle>`;
  }).join('\n    ');

  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100%" height="100%"
    style="background:${cssVars.bg || 'transparent'}">
    <defs>
      <radialGradient id="hero-glow" cx="50%" cy="40%" r="60%">
        <stop offset="0%" stop-color="${cssVars.accent || '#888'}" stop-opacity="0.15"/>
        <stop offset="100%" stop-color="${cssVars.bg || 'transparent'}" stop-opacity="0"/>
      </radialGradient>
    </defs>
    <rect width="100" height="100" fill="url(#hero-glow)"/>
    ${circles}
  </svg>`;
}
