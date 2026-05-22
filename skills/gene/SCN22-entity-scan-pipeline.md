---
id: SCN22-entity-scan-pipeline
group: SCN
wu: 200
diff_limit: 每轮一个完整扫描周期（可选单类型）
sources: [tongjian, honglou]
scope: general
applicable: true
origin: tongjian corpus_discover.py（人/地/官三类型发现）+ discover_wanted.py（两阶段策略）+ honglou entity_discovery.py v4（6种实体模式）+ chapter-scan 逐章反思 + serendipity 随缘探索；2026-05 综合移植
tags: [discover, scan, entity, batch]
born: 2026-05-16
---

# SCN22 entity-scan-pipeline — 多类型实体全量扫描管线

**定义**：对 wiki 全文进行系统性实体扫描，分别对不同实体类型（人物/地点/官职/器物/概念/事件等）采用定制化发现策略，输出候选列表供建页或增补。适用于已建立语料和部分词条的中大规模 wiki。

## 为什么需要此动作

随着 wiki 增长，单靠手动添加词条会留下大量缺口。不同实体类型的分布规律和可发现性完全不同，需要一个管线一次性扫描所有类型：

| 类型 | 易发现方式 | 误报风险 |
|------|-----------|---------|
| 人物 | 称谓模式 + 姓氏过滤 | 中（通用词以姓开头） |
| 地点 | 后缀匹配 + 泛称过滤 | 低（后缀高度特化） |
| 官职/头衔 | 预定义词表 | 低（词表可控） |
| 器物 | 器物后缀匹配 | 中（器物名可能与普通词汇重叠） |
| 概念/术语 | broken wikilink + 外部知识 | 高（需要人工审核） |
| 动植物 | 后缀匹配 + 词典 | 低（生物学术语较固定） |

## 管线架构

```
SCN22 管线
├── 源1：已有词条深层扫描 ──── 对已有词条的关联发现
├── 源2：断链扫描 ──────────── broken wikilink 发现
├── 源3：语料模式发现 ──────── 按类型的定制化提取
├── 源4：逐章人工扫描 ──────── 人工逐章阅读发现
├── 源5：外部灵感发现 ──────── 外部知识驱动的盲区发现
│
├── 验证层 ────────────────── corpus_search 验证 + 交叉过滤
│
└── 输出 ──────────────────── 分类候选列表 → queue.md
```

## 发现策略详解

### 源1：已有词条深层扫描

对已有词条的"相关词条"节和正文中的 `[[wikilink]]` 进行分析，发现应建但未建的关联词条。

```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'wiki/scripts'))
from page_utils import strip_frontmatter

def scan_existing_links(pages_root):
    """从已有页面的 wikilink 中发现断链"""
    existing = load_all_page_ids(pages_root)
    broken = Counter()
    for f in pages_root.rglob('*.md'):
        text = f.read_text(encoding='utf-8')
        body = strip_frontmatter(text)
        for m in re.finditer(r'\[\[([^\[\]|]+?)(?:\|[^\[\]]+?)?\]\]', body):
            target = m.group(1).strip()
            if target not in existing and target not in STOPWORDS:
                broken[target] += 1
    return broken.most_common(100)
```

**优势**：利用已有链接网络的聚合效应，发现的是"wiki 自身认为重要"的候选。

### 源2：断链扫描

当 `源1` 结果不足时，从章节页正文中提取高频词。此方法的召回率高但精确度低，需要更强的过滤。

```python
from page_utils import strip_frontmatter  # 与 scan_existing_links 共享同一导入

def scan_chapter_frequency(pages_root, existing, min_freq=3):
    """从章节页面提取高频词作为候选补充"""
    freq = Counter()
    for f in sorted(pages_root.rglob('*.md')):
        if not is_chapter_file(f):  # 只扫章节页
            continue
        text = f.read_text(encoding='utf-8')
        body = strip_frontmatter(text)
        for word in re.findall(r'[一-鿿]{2,4}', body):
            if word not in existing and word not in STOPWORDS:
                freq[word] += 1
    return [(w, c) for w, c in freq.most_common(500) if c >= min_freq]
```

### 源3：语料模式发现

针对不同实体类型采用定制化提取模式。这是管线核心。

#### 模式 3A：人物发现

```python
SURNAMES = {'赵','钱','孙','李','周','吴','郑','王', ...}  # 常见姓氏

def discover_persons(text, existing, min_freq=3):
    """人物发现：称谓模式 + 姓氏过滤"""
    candidates = {}
    
    # 策略A：任命/封赏模式（高信度）
    for pat in [r'以([一-鿿]{2,4})为', r'(?:封|拜|立|加)([一-鿿]{2,3})(?:为|以|。)',
                r'使([一-鿿]{2,3})(?:为|将|率|攻|伐|守|镇|领|护)']:
        for m in re.finditer(pat, text):
            name = m.group(1)
            if name in existing: continue
            if any(c in SURNAMES for c in name):  # 含姓氏
                candidates[name] = candidates.get(name, 0) + 1
    
    # 策略B：称谓后缀模式（如 XX公、XX夫人、XX氏）
    for pat in [r'([一-鿿]{2,3})(?:公|侯|伯|子|男|夫人|氏|翁)']:
        for m in re.finditer(pat, text):
            name = m.group(0)
            if name in existing: continue
            candidates[name] = candidates.get(name, 0) + 1
    
    # 策略C：姓氏+2字名（三字人名）
    pat_surname3 = re.compile(r'([' + ''.join(SURNAMES) + r'])([一-鿿]{2})')
    for m in pat_surname3.finditer(text):
        name = m.group(0)
        if name in existing: continue
        candidates[name] = candidates.get(name, 0) + 1
    
    # 过滤：低于阈值、泛称、非姓氏起始
    return {k: v for k, v in candidates.items() if v >= min_freq}
```

**人物发现特有的挑战**：
- 单名人物（一字名）极易误报——必须结合姓氏且出现在特定上下文中
- 尊称/称号（如"太白""东坡"）需单独维护规则
- 不同作品的命名习惯差异大（三体是西式译名 vs 通鉴是中式姓名）

#### 模式 3B：地点发现

```python
PLACE_SUFFIX = {'州','郡','城','县','国','关','塞','驿','乡','镇','堡',
                '庵','寺','庙','观','阁','轩','亭','台','榭','廊','斋',
                '楼','堂','馆','苑','圃','园','洞','坡','岭','峰','坞',
                '桥','渡','津','埠'}

# 需排除的泛称（不是特定地名）
PLACE_GENERIC = {
    '京城','都城','城中','城外','郡城','县城','州城',
    '关中','关内','关外','塞外','塞内',
    '弃城','闭城','登城','据城','举城',
    '京师及郡',  # 非完整地名
}

def discover_places(text, existing, min_freq=3):
    """地点发现：1-3字专名 + 地点后缀"""
    pat = re.compile(r'([一-鿿]{1,3})(州|郡|城|县|关|塞|乡|镇|堡)')
    # 同时支持多字后缀的地名（如 大观园、怡红院）
    pat2 = re.compile(r'([一-鿿]{2,3})(庵|寺|庙|观|阁|轩|亭|台|榭|廊|斋|楼|堂|馆|苑|圃|园|洞|坡|岭|峰|坞|桥|渡|津|埠)')
    
    candidates = Counter()
    for prefix, suffix in re.findall(pat, text):
        full = prefix + suffix
        if full in existing or full in PLACE_GENERIC: continue
        if len(prefix) < 1: continue
        # 排除方位性单字前缀（东南西北前后） + 地点后缀
        if len(prefix) == 1 and prefix in '东南西北前后左右内外中旁':
            continue
        candidates[full] += 1
    
    for prefix, suffix in re.findall(pat2, text):
        full = prefix + suffix
        if full in existing: continue
        candidates[full] += 1
    
    return {k: v for k, v in candidates.items() if v >= min_freq}
```

#### 模式 3C：官职发现

```python
# 预定义官职词表（项目可裁剪）
COMMON_TITLES = [
    '丞相','太尉','司徒','司空','太守','刺史','尚书','仆射',
    '侍郎','郎中','都尉','校尉','长史','从事','主簿','县令',
    '郡守','监军','御史','大夫','将军','节度使','都督','总管',
    '中书令','侍中','尚书令','枢密使','参知政事',
    '大将军','骠骑将军','征东将军','镇西将军',
    # ... 按项目需要扩展
]

def discover_titles(text, existing, min_freq=3):
    """官职发现：全词从预定义词表匹配"""
    candidates = Counter()
    for title in COMMON_TITLES:
        if title in existing: continue
        count = text.count(title)
        if count >= min_freq:
            candidates[title] = count
    return dict(candidates.most_common(60))
```

#### 模式 3D：器物/动植物发现

通过预定义后缀列表提取，适合有大量实体名词的作品（如红楼梦）：

```python
# 器物后缀
OBJECT_SUFFIX = {'碗','杯','壶','瓶','盘','碟','盒','箱','柜','桌','椅',
                 '凳','床','帐','帘','屏','镜','钗','环','镯','戒','坠',
                 '佩','囊','袋','伞','灯','炉','鼎','釜','勺','匙',
                 '裙','袄','褂','袍','衫','履','靴','帽','轿','车','船'}

# 植物后缀  
PLANT_SUFFIX = {'梅','兰','菊','莲','荷','桂','薇','藤','蔓','蕊',
                '萼','松','柏','柳','槐','桐','枫','桃','杏','梨',
                '棠','榴','樱','芦','苇','萍','藻','菱','蒲'}

# 动物后缀
ANIMAL_SUFFIX = {'鹤','燕','雀','鸦','鹊','鹅','鸭','鸡','犬','狗','马',
                 '牛','羊','猴','狐','狸','狼','豹','虎','狮','鹿','兔',
                 '蝶','蜂','蝇','蚊','蚁','蛇','龙','凤','龟','鳖'}

def discover_suffixed_entities(text, existing, suffix_map, min_freq=2):
    """从2-3字前缀 + 后缀模式发现实体"""
    candidates = {}
    for suffix, etype in suffix_map.items():
        pat = re.compile(r'([一-鿿]{2,3}' + re.escape(suffix) + r')')
        for m in pat.finditer(text):
            word = m.group(0)
            if word in existing: continue
            if word in STOPWORDS: continue
            candidates.setdefault(word, {'count': 0, 'type': etype})
            candidates[word]['count'] += 1
    return {k: v for k, v in candidates.items() if v['count'] >= min_freq}
```

### 源4：逐章人工扫描

在批量管线之上，人工逐章阅读发现更精细的实体（适合文学叙事类 wiki）：

| 步骤 | 操作 |
|------|------|
| 1 | 读取一章原文（含段落编号） |
| 2 | 识别所有具名实体：人物/组织/地点/器物/概念/事件 |
| 3 | 对每个候选检查 `alias_index` 是否已存在 |
| 4 | 对 MISSING 的候选用 `corpus_search` 评估引用量 |
| 5 | 按命中数分类 P1(≥5) / P2(2-4) / P3(1) |
| 6 | 输出到 queue.md |

**适用场景**：当算法扫描的精确度不足（误报/漏报率高）时，人工逐章扫描可以作为补充或校验。具体实现参见 `chapter-scan` 技能。

### 源5：外部灵感发现

从外部知识（网络搜索、专业分析文章）反向发现 wiki 的盲区：

| 步骤 | 操作 |
|------|------|
| 1 | 从 wiki 随机抽取 1-3 个种子页面 |
| 2 | 以种子词为关键词搜索相关分析文章 |
| 3 | 提取文章中提及的文中实体 |
| 4 | 对照 wiki 检查是否已建页 |
| 5 | 对 MISSING 的候选做 corpus_search 验证 |
| 6 | 合格的写入 queue.md |

**适用场景**：上线中后期，算法扫描已趋饱和时。具体实现参见 `serendipity` 技能。

## 通用过滤规则

所有发现策略共享以下过滤：

| 过滤条件 | 说明 |
|---------|------|
| **停用词表** | 绝对不可能是实体的通用词（他/她/它、的/了/是、等/或/自……） |
| **泛称过滤** | 地点泛称（京城/都城/城中）、称谓泛称（小姐/姑娘/姐姐） |
| **已知排除** | 已有页面 ID、label、aliases 全覆盖排除 |
| **频次阈值** | 全文 ≥3 次（过低则信度不足） |
| **章节分散度** | 专名不应出现在全书过多章节（阈值通常为 15-25 章），散布过广的可能是通用词 |
| **姓氏起始** | 人物候选必须包含姓氏字符（避免非人名词被误匹配） |

## 优先级评分

对候选实体进行优先级评分，决定入队顺序：

```python
def score_candidate(name, freq, chapter_count, etype):
    """综合评分（0-100）"""
    freq_score = min(math.log10(freq + 1) * 30, 60)       # 频率权重
    chap_score = min(chapter_count / 20 * 20, 20)           # 章节散布权重
    bonus = 10 if len(name) >= 3 else 0                     # 长度加成
    type_weight = {
        'person': 1.5, 'place': 1.3, 'title': 1.2,
        'object': 1.0, 'plant': 0.8, 'animal': 0.8,
        'concept': 0.7,
    }
    return round((freq_score + chap_score + bonus) * type_weight.get(etype, 0.7), 1)
```

## 执行步骤

```
步骤1：准备
  ├── 构建已知全集：pages.json 的 slot/label/aliases
  ├── 准备停用词表和泛称过滤表
  └── 准备姓氏表、官职词表、各类后缀列表

步骤2：源1 — 深层扫描
  ├── 扫描所有页面 wikilink，统计断链频率
  └── 输出 Top 60 断链候选

步骤3：源2 — 断链补充扫描（若源1不足）
  ├── 扫描章节页高频词
  └── 过滤停用词 + 已知项

步骤4：源3 — 语料模式发现
  ├── 3A 人物发现（称谓模式 + 姓氏过滤）
  ├── 3B 地点发现（后缀匹配 + 泛称过滤）
  ├── 3C 官职发现（词表全词匹配）
  └── 3D 器物/动植物发现（后缀匹配）

步骤5：合并与去重
  ├── 合并所有源的候选
  ├── 去重（同词不同源只保留一次）
  └── 计算优先级评分

步骤6：验证
  ├── 对每个候选用 corpus_search 验证原文引用
  ├── 命中 ≥3 → NEW1-create-page
  ├── 命中 2  → C1 stub
  └── 命中 1  → C3 add-alias 或跳过

步骤7：输出
  ├── 按类型写入 queue.md
  └── 格式：类型 | 名称 | 评分 | 频次 | corpus 命中 | 建议动作
```

## 输出格式

```markdown
## 实体发现结果（YYYY-MM-DD）

### 人物（N 条）

| 优先级 | 名称 | 频次 | 章节 | corpus命中 | 建议动作 |
|--------|------|------|------|-----------|---------|
| 87.5 | XX | 45 | 12 | 8 | P1 NEW1-create-page |
| ... | ... | ... | ... | ... | ... |

### 地点（N 条）

### 官职（N 条）

### 器物（N 条）
```

## 与相关动作的分工

| 动作 | 定位 | 输入 | 输出 |
|------|------|------|------|
| **SCN22**（本动作） | 多类型全量实体发现 | 语料 + 已有词条 + 外部知识 | queue.md 候选列表 |
| SCN10 | 分类体系内的缺口发现 | wiki 内部分类 | 缺失分类词条 |
| SCN12 | 按卷/章发现的通用扫描 | 章节结构 | 全量候选 |
| SCN13 | 主题域穷举式发现 | 外部领域词汇表 | 按主题域归类的候选 |
| NEW1 | 单实体建页 | 候选名称 | wiki 页面 |
| chapter-scan | 逐章人工发现 | 原文章节 | queue.md 候选（高精度） |

## 各类型推荐发现策略

| 项目类型 | 重点类型 | 推荐策略组合 |
|---------|---------|------------|
| 古典史书（通鉴/史记） | 人物、地点、官职 | 源1 + 源3A/3B/3C |
| 叙事文学（红楼梦/三体） | 人物、地点、器物、事件 | 源1 + 源3A/3B/3D + 源4 |
| 科技百科（ai-history） | 概念、人物、组织 | 源1 + 源2 + 源5 |

## WU 说明

200 WU（含准备 20 WU + 源1扫描 30 WU + 源2扫描 20 WU + 源3各类型发现 70 WU + 合并去重验证 30 WU + 输出整理 30 WU）。单类型模式（仅扫描某一类）：60-80 WU。
