// 汉字→拼音首字母映射，供 category 插件拼音过滤使用。
// 只需收录 wiki 中实际出现的汉字首字，缺失字自动归入 '#' 桶。
//
// 使用方法：此文件在 local/config/category.js，
// category 插件通过 localConfig.PINYIN_INITIAL 读取。
//
// RFC: https://github.com/baojie/memex/issues/41
export const PINYIN_INITIAL = {
  A: '安埃奥阿',
  B: '百贝比布伯不',
  C: '层超程',
  D: '大对低导第',
  F: '反分复冯',
  G: '高感谷规格',
  H: '核互混合汉回',
  J: '机基计卷决加积极',
  K: '卡科开',
  L: '联量类列',
  M: '模目马',
  N: '脑内逆年',
  P: '苹评',
  Q: '强全迁前',
  R: '人认',
  S: '深生神数双算三',
  T: '图推特腾同',
  W: '网微文无',
  X: '小线学新',
  Y: '语遥压阴有应以',
  Z: '自注张知转增中',
};
