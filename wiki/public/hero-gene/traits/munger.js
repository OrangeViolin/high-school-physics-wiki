// Munger Wiki — 概念星格 trait（参考实现）
// 芒格之道：跨学科智慧格栅
// RFC-munger-0003

export default {
  book: '芒格之道',
  palette: ['#d4aa64', '#e8c478', '#8b1a1a', '#1a1410', '#5a7a5a'],
  hub: { label: '跨学科', x: 50, y: 40 },
  nodes: [
    { label: '安全边际',  x: 20, y: 28, group: 'invest' },
    { label: '能力圈',    x: 18, y: 58, group: 'invest' },
    { label: '护城河',    x: 35, y: 20, group: 'invest' },
    { label: '复利',      x: 62, y: 22, group: 'time' },
    { label: '长期主义',  x: 70, y: 45, group: 'time' },
    { label: '机会成本',  x: 55, y: 55, group: 'invest' },
    { label: '人类误判',  x: 30, y: 70, group: 'psych' },
    { label: '多元思维',  x: 65, y: 70, group: 'method' },
    { label: '能力圈边界',x: 45, y: 85, group: 'invest' },
    { label: '市场先生',  x: 80, y: 30, group: 'invest' },
  ],
  edges: [[0,1], [0,2], [1,6], [2,3], [3,4], [4,7], [5,8], [6,8], [7,8], [0,3], [1,5], [4,9]],
  style: 'lattice',
};
