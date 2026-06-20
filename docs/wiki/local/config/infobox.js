// WIKI_LANG = zh
export const FIELD_LABELS = {
  label: '名称', description: '简述',
  book: '所属教材', chapter: '相关章节',
  domain: '知识领域', type: '页面类型',
};
export const INFOBOX_SKIP = new Set(['id', 'type', 'quality', 'tags', 'coords', 'aliases']);
export const FIELD_GROUPS = [
  { label: '基本信息', fields: ['label', 'description', 'type', 'domain'] },
  { label: '教材关联', fields: ['book', 'chapter'] },
];
