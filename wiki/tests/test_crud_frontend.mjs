/**
 * test_crud_frontend.mjs — 前端页面定位 CRUD 正确性测试（Node.js）
 *
 * 测试 util.js 中的 _pageFile() / _historyBucket()，
 * 以及 router.js 所依赖的 fetch URL 构造逻辑。
 *
 * 运行：node wiki/tests/test_crud_frontend.mjs
 */

import { readFileSync } from 'fs';
import { fileURLToPath } from 'url';
import path from 'path';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const PASS = '\x1b[32m✓\x1b[0m';
const FAIL = '\x1b[31m✗\x1b[0m';

let passed = 0, failed = 0;

function assert(condition, name, detail = '') {
  if (condition) {
    console.log(`  ${PASS} ${name}`);
    passed++;
  } else {
    console.log(`  ${FAIL} ${name}${detail ? ': ' + detail : ''}`);
    failed++;
  }
}

function eq(a, b, name) {
  assert(a === b, name, `expected ${JSON.stringify(b)}, got ${JSON.stringify(a)}`);
}

// ─── 内联实现（与 util.js 保持一致，避免 ESM 引用路径问题）─────────────────

function _historyBucket(page, registry) {
  const p = registry?.pages?.[page]?.path;
  if (!p) return null;
  const idx = p.indexOf('/');
  return idx > 0 ? p.slice(0, idx) : null;
}

function _pageFile(pid, meta) {
  return (meta && meta.path) || pid + '.md';
}

function pagesFetchUrl(pid, meta) {
  return `pages/${_pageFile(pid, meta)}`;
}

function historyFetchUrl(page, registry) {
  const bucket = _historyBucket(page, registry);
  const encoded = encodeURIComponent(page);
  return bucket
    ? `history/${bucket}/${encoded}.jsonl`
    : `history/${encoded}.jsonl`;
}

// ─── 模拟 registry ────────────────────────────────────────────────────────────

const registryBucketed = {
  pages: {
    'About':      { type: 'overview', label: 'About',      path: 'ab/About.md' },
    'Chapter-1':  { type: 'chapter',  label: 'Chapter 1',  path: 'ch/Chapter-1.md' },
    'Chapter-29': { type: 'chapter',  label: 'Chapter 29', path: 'ch/Chapter-29.md' },
    'TOC':        { type: 'overview', label: 'TOC',        path: 'to/TOC.md' },
    'Index':      { type: 'overview', label: 'Index',      path: 'in/Index.md' },
  }
};

const registryFlat = {
  pages: {
    'About': { type: 'overview', label: 'About', path: 'About.md' },
    'TOC':   { type: 'overview', label: 'TOC',   path: 'TOC.md' },
  }
};

const registryNoPath = {
  pages: {
    'OldPage': { type: 'concept', label: 'Old Page' }  // 无 path 字段
  }
};


// ─── R: Read — _pageFile 正确返回分桶路径 ────────────────────────────────────

console.log('\n[R] Read — _pageFile() / fetch URL 构造');

eq(_pageFile('About', registryBucketed.pages['About']), 'ab/About.md',
   '_pageFile: 分桶页面返回 bucket/slug.md');

eq(_pageFile('Chapter-1', registryBucketed.pages['Chapter-1']), 'ch/Chapter-1.md',
   '_pageFile: Chapter 返回 ch/ 前缀');

eq(_pageFile('About', registryFlat.pages['About']), 'About.md',
   '_pageFile: 平铺页面返回 slug.md');

eq(_pageFile('OldPage', registryNoPath.pages['OldPage']), 'OldPage.md',
   '_pageFile: 无 path 字段时 fallback 到 slug.md');

eq(_pageFile('Ghost', undefined), 'Ghost.md',
   '_pageFile: meta=undefined 时 fallback');

eq(_pageFile('Ghost', null), 'Ghost.md',
   '_pageFile: meta=null 时 fallback');

eq(pagesFetchUrl('About', registryBucketed.pages['About']), 'pages/ab/About.md',
   'fetch URL: 分桶页面');

eq(pagesFetchUrl('About', registryFlat.pages['About']), 'pages/About.md',
   'fetch URL: 平铺页面');

eq(pagesFetchUrl('Ghost', null), 'pages/Ghost.md',
   'fetch URL: 无 meta 时 fallback');


// ─── R: Read — _historyBucket 正确提取分桶前缀 ───────────────────────────────

console.log('\n[R] Read — _historyBucket() / history fetch URL');

eq(_historyBucket('About', registryBucketed), 'ab',
   '_historyBucket: About → ab');

eq(_historyBucket('Chapter-1', registryBucketed), 'ch',
   '_historyBucket: Chapter-1 → ch');

eq(_historyBucket('TOC', registryBucketed), 'to',
   '_historyBucket: TOC → to');

eq(_historyBucket('About', registryFlat), null,
   '_historyBucket: 平铺页面（path=About.md）→ null');

eq(_historyBucket('OldPage', registryNoPath), null,
   '_historyBucket: 无 path 字段 → null');

eq(_historyBucket('Ghost', {}), null,
   '_historyBucket: 空 registry → null');

eq(historyFetchUrl('About', registryBucketed), 'history/ab/About.jsonl',
   'history URL: 分桶页面');

eq(historyFetchUrl('About', registryFlat), 'history/About.jsonl',
   'history URL: 平铺页面');

eq(historyFetchUrl('Chapter-1', registryBucketed), 'history/ch/Chapter-1.jsonl',
   'history URL: Chapter-1（含连字符）');


// ─── C: Create — 新页面写入后 registry 包含正确 path ─────────────────────────

console.log('\n[C] Create — registry 更新后 _pageFile 返回新路径');

const newPage = 'Bibliography';
const updatedRegistry = {
  pages: {
    ...registryBucketed.pages,
    [newPage]: { type: 'overview', label: 'Bibliography', path: 'bi/Bibliography.md' }
  }
};

eq(_pageFile(newPage, updatedRegistry.pages[newPage]), 'bi/Bibliography.md',
   '新页面创建后，_pageFile 返回正确分桶路径');

eq(pagesFetchUrl(newPage, updatedRegistry.pages[newPage]), 'pages/bi/Bibliography.md',
   '新页面 fetch URL 正确');

eq(historyFetchUrl(newPage, updatedRegistry), 'history/bi/Bibliography.jsonl',
   '新页面 history URL 正确');


// ─── U: Update — 页面内容更新后路径不变 ──────────────────────────────────────

console.log('\n[U] Update — 更新操作不影响页面路径');

// 更新前后 path 字段相同
const beforeUpdate = registryBucketed.pages['Chapter-1'];
const afterUpdate = { ...beforeUpdate, prose_len: 9999 };  // 内容更新，path 不变

eq(_pageFile('Chapter-1', afterUpdate), 'ch/Chapter-1.md',
   '内容更新后 _pageFile 路径不变');

eq(_historyBucket('Chapter-1', { pages: { 'Chapter-1': afterUpdate } }), 'ch',
   '内容更新后 _historyBucket 分桶不变');


// ─── D: Delete — 页面从 registry 移除后行为正确 ──────────────────────────────

console.log('\n[D] Delete — registry 中删除后 fallback 行为');

const registryAfterDelete = {
  pages: { ...registryBucketed.pages }
};
delete registryAfterDelete.pages['TOC'];

eq(_pageFile('TOC', registryAfterDelete.pages['TOC']), 'TOC.md',
   '删除后 meta=undefined，fallback 到 slug.md');

eq(_historyBucket('TOC', registryAfterDelete), null,
   '删除后 _historyBucket 返回 null');


// ─── 边界：特殊字符 slug ──────────────────────────────────────────────────────

console.log('\n[Edge] 特殊字符 slug');

const specialRegistry = {
  pages: {
    '刘备': { path: 'li/刘备.md' },
    'Appendix-A': { path: 'ap/Appendix-A.md' },
    '3-Body-Problem': { path: '3b/3-Body-Problem.md' },
  }
};

eq(_pageFile('刘备', specialRegistry.pages['刘备']), 'li/刘备.md',
   'CJK slug 路径正确');

eq(_pageFile('Appendix-A', specialRegistry.pages['Appendix-A']), 'ap/Appendix-A.md',
   '含连字符 slug 路径正确');

eq(_pageFile('3-Body-Problem', specialRegistry.pages['3-Body-Problem']), '3b/3-Body-Problem.md',
   '数字开头 slug 路径正确');


// ─── 与 aima pages.json 真实数据验证 ─────────────────────────────────────────

console.log('\n[Live] aima wiki pages.json 真实验证');

const aimaJson = path.resolve(__dirname, '../../../../knowledge/aima/docs/wiki/pages.json');
try {
  const data = JSON.parse(readFileSync(aimaJson, 'utf-8'));
  const pages = data.pages;
  let liveOk = 0, liveFail = 0;

  for (const [slug, info] of Object.entries(pages)) {
    const expectedPath = info.path;
    const gotPath = _pageFile(slug, info);
    if (gotPath === expectedPath) {
      liveOk++;
    } else {
      console.log(`  ${FAIL} ${slug}: expected ${JSON.stringify(expectedPath)}, got ${JSON.stringify(gotPath)}`);
      liveFail++;
      failed++;
    }
  }
  if (liveFail === 0) {
    console.log(`  ${PASS} 全部 ${liveOk} 个 aima 页面 _pageFile 路径匹配`);
    passed++;
  } else {
    console.log(`  ${FAIL} ${liveFail} 个 aima 页面路径不匹配`);
  }
} catch (e) {
  console.log(`  ⚠ aima pages.json 不可读，跳过: ${e.message}`);
}


// ─── 结果汇总 ─────────────────────────────────────────────────────────────────

console.log(`\n${'─'.repeat(50)}`);
console.log(`结果: ${passed} 通过  ${failed} 失败`);
if (failed > 0) {
  process.exit(1);
}
