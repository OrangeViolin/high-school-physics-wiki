# Wiki 架构相关 Git 提交（基于文件路径过滤）

收集时间：2026-05-13
过滤标准：仅保留变更了以下类型文件的提交：
- 构建脚本 (build_*)
- 服务器代码 (serve.js/py, wiki.sh, daemon)
- JS 核心模块 (core/hooks/registry/router/parser/renderer 等)
- 插件 (plugins.json, plugins/ 目录)
- 本地配置 (wiki/public/local/)
- 工具脚本 (Python/bash 工具)
- 模板、CSS 框架、测试、部署配置
- Butler/AI 技能系统 (skills/, CLAUDE.md)

---
# 史记 (shiji-kb)
---

共 630 条架构相关提交

## [a2bf8d19a58d] (2026-05-09 18:12)
**新增审计与修复脚本：内容不匹配检测、frontmatter ID 修复、backfill**

Files: scripts:, - 新增 audit_content_mismatch.py / v2：检测页面内容与历史记录不匹配, - 新增 fix_frontmatter_id.py：修复 frontmatter id 字段多余引号, - 新增 fix_real_mismatches.py：修复实际内容不匹配, - 更新 cleanup_orphan_files.py：增强清理逻辑, - 新增 wiki/scripts/butler/backfill_recent.py：修订记录补录脚本


## [05c15cca76b9] (2026-05-09 18:11)
**更新 Butler 运行日志：行动记录、引用问题、队列与反思**

Files: logs:, - 更新 actions.jsonl（新增 8 条行动记录）, - 新增 citation_issues.jsonl（引用问题扫描结果）, - 更新 queue.md / round_counter.txt, - 新增 recent.188.jsonl（归档批次）, - 新增 W5 反思记录 2026-05-09_R12176


## [a2ce0f7415e0] (2026-05-09 15:19)
**新增 wikilink 修复与页面维护脚本**

Files: scripts:, - 新增 fix_wikilink_backslash.py：修复 wikilink 中多余反斜杠, - 新增 fix_wikilink_targets.py：wikilink 目标规范化（加章节编号前缀）, - 新增 batch_add_quotes.py：批量补引文, - 新增 cleanup_orphan_files.py：清理孤儿文件, - 新增 create_missing_redirects.py：创建缺失的重定向页


## [8d73fe670600] (2026-05-09 04:00)
**更新运行日志：Butler 行动记录、每日日志、反思与最近更新**

Files: logs:, - 新增 467 条 Butler 行动记录（actions.jsonl）, - 更新 housekeeping_queue.md / queue.md / round_counter.txt, - 新增每日日志 2026-05-05, - 新增最近更新记录 recent.186~187, - 新增 W5 反思记录 2026-05-06_R12093


## [62e0a448242a] (2026-05-09 03:52)
**更新 Butler 原子行动目录：新增 audit-completeness 与 refactor 动作**

Files: skills:, - 新增 `audit-completeness` 动作（2 WU）：扫描页面信息完整性, - 新增 A₂ 组（页面重构）：`refactor` 动作（5 WU，实验性）, - 更新动作计数 23→24, - 优先级队列新增 refactor 入口


## [a06996c6bb42] (2026-05-09 03:43)
**新增实体索引构建脚本**

Files: scripts:, - 新增 build_entity_concordance.py：构建实体同现索引, - 新增 build_entity_first_appearance.py：构建实体首次出现索引


## [151a6a1d4463] (2026-05-06 14:02)
**断链修复×65页+30处文内修复 · R12040→12089**

Files: docs/wiki/pages（新建重定向页 ×20）：, - 章节号修正：036→035蔡世家、孙武吴起列传→065、齐桓公列传→032, - 人物别称：卫庄公蒉聩→卫庄公、穰侯魏冉→穰侯、田威王→齐威王、田宣王→齐宣王, - 时间线子项：英布×3/淮南王谋反→相关时间线/事件页, - 其他：韩王信卢绾列传→093（重建）, docs/wiki/pages（新建实体页 ×45）：, - 人物：石厚/石不疑/班/魏公孙喜/韩暴鸢/平（燕昭王）/田威王/田宣王, - 人物：公子婴齐/楚熊艰/赵王煖訾/乌维单于/亳王/荆王刘贾/夷伯/懿子


## [130b5cf7ef52] (2026-05-06 13:47)
**断链修复×50页+40处文内修复 · R11988→12038**

Files: docs/wiki/pages（新建重定向页 ×20）：, - 时间线子项：彭越×3/灌婴×2/韩信井陉之战→各自征战时间线, - 别称修正：项羽破釜沉舟→背水一战、句践灭吴→越王勾践灭吴、白马盟约→白马之盟, - 人物别称：真定王→常山宪王、泗水王→刘永、知伯（知瑶）→知伯、梁国→梁孝王, - 章节redirect：祁善置/壤→曹参征战时间线, docs/wiki/pages（新建实体页 ×30）：, - 概念：汉初三杰/合纵/孙子兵法/叔孙通定朝仪/凿壁借光/战国策略, - 神话/上古：娥皇女英（已建）、周纣王


## [36c43a5f07ee] (2026-05-06 13:33)
**断链修复×67页+26处文内修复 · R11911→11986**

Files: docs/wiki/pages（新建重定向页 ×25）：, - 章节号修正：058→060三王世家、046→049外戚世家、080→076平原君、文帝本纪→孝文本纪、老子列传→063, - 列传别称：郅都/义纵列传→122酷吏列传、公孙弘列传→112平津侯、吕须列传→009吕太后本纪, - 事件别名：秦国崛起→商鞅变法、废肉刑诏→缇萦上书、列侯就国诏→汉文帝即位诏书, - 时间线子项：周勃从沛灭秦/击代定燕/诛吕立文帝→周勃征战时间线、诛吕氏→吕氏之乱, - 其他：代国→代郡、汉光武帝→光武帝、霍光传→霍光列传、黄老之治（已建）、韩王信列传→093, docs/wiki/pages（新建实体页 ×42）：, - 人物：东王公、淄川王刘贤、齐王刘将闾、宋闵公、娥皇、女英


## [ada2dd48c3d8] (2026-05-06 13:12)
**断链修复×27页 · R11884→11910**

Files: docs/wiki/pages（重定向页）：, - 韩王信列传 → 093_韩信卢绾列传, - 淳于髡列传/优旃列传 → 126_滑稽列传, - 蔡世家 → 035_管蔡世家, - 黄霸列传 → 黄霸, - 六国世家 → 015_六国年表, - 魏公子毋忌 → 信陵君, - 赵隐王如意 → 刘如意


## [b05b6ee51b2c] (2026-05-06 13:01)
**断链修复×40+页 · 实体存根×30 · 章节重定向×10 · R11843→11882**

Files: docs/wiki/pages（章节重定向）：, - 036_郑世家 → 042_郑世家（章号错误）, - 058_五宗世家 → 059_五宗世家（章号错误）, - 子贡列传 → 子贡（无独立列传）, docs/wiki/pages（征战时间线子条目重定向）：, - 项梁项羽会稽起兵/新安坑秦卒/荥阳广武对峙 → 项羽征战时间线, docs/wiki/pages（人名简称/别名重定向）：, - 晋重耳 → 重耳、员 → 伍子胥、高皇 → 汉高祖


## [c7de3ec0db19] (2026-05-06 12:03)
**断链修复×80+页 · 实体存根×50 · 章节重定向×15 · R11736→11841**

Files: docs/wiki/pages（章节重定向 redirect 页）：, - 036_陈涉世家 → 048_陈涉世家（章号错误）, - 陈平世家 → 056_陈丞相世家, - 随会/先轸/叔向列传 → 各人物页（三人无独立列传）, - 贾生/屈原列传 → 084_屈原贾生列传, - 095_韩信卢绾列传 → 093（章号错误）, - 090_酷吏列传 → 122（章号错误）, - 汉景/宣帝本纪 → 汉景帝/汉宣帝


## [9419ad42c5c8] (2026-05-06 09:45)
**断链修复×30+页 · 实体存根×25 · 章节重定向×6 · R11686→11734**

Files: docs/wiki/pages（章节重定向 redirect 页）：, - 076_廉颇蔺相如列传 → 081_廉颇蔺相如列传（章号错误，修复2处断链）, - 077_信陵君列传 → 077_魏公子列传（章节名差异，修复2处断链）, - 张汤列传 → 张汤（修复2处断链）, - 武帝本纪 → 012_孝武本纪（修复2处断链）, docs/wiki/pages（新建实体页修复断链）：, - 散关（大散关），关中西门，坐标107°E/34°N（2处断链）, - 越王无诸：东越国建立者（2处断链）


## [de5ca30dac3f] (2026-05-06 05:00)
**语义列表页×7 + 断链修复redirect×9 + 实体页×5 · R11662→11685**

Files: docs/wiki/pages（新建语义查询列表页）：, - 史记工程列表：水利/防御/道路/宫殿，:::query多块, - 史记诸侯国列表：216条邦国，战国七雄/春秋/汉代/上古分类, - 史记成语典故列表：320条，精品筛选+来源分布表, - 史记边疆民族列表：135条，按章节来源分5块, - 史记女性人物列表：约120条，后妃/太后/公主/才女, - 史记地理水系列表：水域212/山脉180/关隘40/区域106, - 史记官职体系列表：1008条，三公九卿对照表


## [f5edac24c47a] (2026-05-06 03:52)
**高引用页面深度优化：齐/楚/秦/赵/汉/天下/淮 + 七国之乱配图**

Files: docs/wiki/pages:, - 齐：standard → featured（新增姜齐/田齐叙事、马陵之战、稷下学宫、乐毅伐齐、田单复国等完整历史）, - 楚：redirect → featured（从重定向到楚姓改为完整邦国页，含祝融起源/楚庄王称霸/屈原/楚怀王/秦灭楚）, - 秦：redirect → featured（从重定向到秦姓改为完整邦国页，含商鞅变法/白起/秦始皇统一/秦朝速亡）, - 赵：redirect → featured（从重定向到赵姓改为完整邦国页，含三家分晋/胡服骑射/长平之战/王翦灭赵）, - 汉：standard → featured（重写为完整王朝叙事，含建国/吕后专权/文景之治/汉武帝北击匈奴）, - 天下：standard → featured（深化政治哲学，含天命/礼制/禅让/统一天下/太史公天下观）, - 淮：standard → featured（补充四渎地位/大禹治淮/楚越分界/楚汉渡口/七国之乱/经济地理）


## [eab84963cecb] (2026-05-06 02:51)
**docs: 新增别名冲突分析文件 + pages.json 同步更新**

Files: docs/data:, - 新增 alias_conflicts.json（别名冲突分析，13677 条记录）, docs/wiki:, - pages.json：同步七国之乱 sources 字段更新, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [036f507aab22] (2026-05-06 02:46)
**补齐8天工作日志 + 七国之乱页面大幅深化**

Files: logs/daily:, - 新增 2026-04-24 至 2026-05-04 共8天缺失日志（含微信群通知）, docs/wiki/pages:, - 七国之乱：七国参与者表格细化（新增封地/实力/战略/结局列 + 未参战方子表）, - 七国之乱：战争经过扩写为5阶段（起兵部署/吴楚战略分歧/梁国守御/断粮崩溃/齐路赵国）, - 七国之乱：新增4张地图（geomap势力总图 + 进攻路线/败走路线/齐路route各一）, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [b1554a96aa88] (2026-05-05 03:05)
**知识量快照更新 + W5反思归档 + build_recent.py 写入 db-config**

Files: wiki/data:, - knowledge_latest.json: 知识量 809174→808924（生成时间 2026-05-01T08:50:59）, - knowledge_timeline.jsonl: 追加新快照记录, wiki/memory/reflections:, - 新增 8 篇 W5 反思（R10813/R10928/R11114/R11170/R11379/R11485/R11608 + arch）, 覆盖 2026-04-28 至 2026-05-01, labs/db-in-browser/db/build_recent.py:, - 构建完成后自动写入 db-config-recent.json 的 fileSize 字段


## [3eec9efea22d] (2026-05-05 03:02)
**R11630→11641 butler 日志更新（standard→featured ×10页）**

Files: wiki/logs/butler:, - round_counter: 11630→11641, - queue.md: 新增 P1第三十批（R11631-11640，×10页，3987→3932B档）, - actions.jsonl: 追加 R11630-11641 行动记录, wiki/logs/recent:, - 新增 recent.185.jsonl（500条最近活动快照）


## [c0e11b8069dc] (2026-05-05 02:57)
**CLAUDE.md 补共享规则引用 + TODO.md 标记地图功能已完成**

Files: CLAUDE.md:, - 文件头新增跨项目共享铁则引用（shared-rules.md）说明, TODO.md:, - 标记"某个地名当时的地图"为已完成（wiki 地图联动，issue #43，2026-04-27）


## [6457b4e20fea] (2026-05-05 02:54)
**butler skill 更新多实例支持 + pre-commit hook 路径修复**

Files: .claude/skills/butler/SKILL.md:, - 新增 --instance/--focus 启动参数，支持多实例并发（太史令/注疏者/列传家等）, - 每轮新增领锁/释放锁操作规范（claim_round → set-page → check-page → release_round）, - commit 频率 17 轮→23 轮, - 输出格式加入实例名标注, .githooks/pre-commit:, - 修复路径：wiki/public → docs/wiki（docs/wiki 已从符号链接改为实体目录）


## [6e2955d67ce0] (2026-05-05 02:34)
**docs/wiki 符号链接→实体目录首次发布（20001页，featured=1556，知识量=808924）**

Files: docs/wiki:, - 删除旧符号链接（原指向 ../wiki/public）, - 新增实体目录，含全部 20001 个 wiki 页面（20411 文件）, - 新增 130 章史记历史 jsonl 快照, - 新增 CSS、数据文件（registry.json、knowledge_latest.json、backlinks.json 等）, - 新增 vendor/sql（sqlite.wasm 离线搜索支持）


## [8dd51366b56a] (2026-04-30 17:26)
**wiki: R10814-10830 premium-upgrade × 13页（子之·荀卿·朱家·王夫人·审食其·吴王刘濞·义帝·穨当·州吁·子夏·唐都·杨仆·周苛），知识量 812917**

Files: wiki/public/pages:, - premium-upgrade × 13: 子之·荀卿·朱家·王夫人·审食其·吴王刘濞·义帝·穨当·州吁·子夏·唐都·杨仆·周苛, - 各页添加跨章节互见节（featured→premium）, - W5反思R10813, wiki/logs/butler:, - actions R10793-R10830 记账, - queue.md 更新（清空旧候选，新增第二批）, - round_counter: 10830


## [ca85d5c02aed] (2026-04-28 11:49)
**wiki: 223 basic/standard别名页→REDIRECT（跨质量层别名清理）**


## [76021d620503] (2026-04-28 11:48)
**wiki: 115 basic/standard别名页→REDIRECT（→standard规范页）**


## [7280b9779113] (2026-04-28 11:48)
**wiki: 91 basic别名页→REDIRECT（basic→basic规范页）**


## [1f7a1b8f1053] (2026-04-28 11:47)
**wiki: 452 basic别名页→REDIRECT（→premium/featured/standard规范页）**


## [df3dd37eba7f] (2026-04-28 11:40)
**wiki: 6个quality为空的页面修正（redirect/disambiguation字段规范化）**


## [3cf9b095a25d] (2026-04-28 11:32)
**wiki: 37 stub别名页改为REDIRECT（→featured/standard规范页）**


## [5df55e177b2b] (2026-04-28 11:31)
**wiki: 79 stub别名页改为REDIRECT（→premium规范页）**


## [eb0b23ecdb1d] (2026-04-28 10:01)
**premium-upgrade: 8页 featured→premium（batch 83，R10475-10482）**

Files: wiki/public/pages:, - 新增历代评价 南宫括、刘贾、刘良、刘爽、刘孝、刘嫖、公孙遂、公子纠, - quality: featured → premium（8页）, - premium总计 535页, wiki/logs/butler:, - actions.jsonl 追加 R10475-10482, - round_counter.txt → 10482


## [cbb09e61cda7] (2026-04-28 09:58)
**premium-upgrade: 8页 featured→premium（batch 82，R10467-10474）**

Files: wiki/public/pages:, - 新增历代评价 蔡哀侯、董翳、直不疑、涉何、柴武、杨何、唐姬、司马安, - quality: featured → premium（8页）, - premium总计 527页, wiki/logs/butler:, - actions.jsonl 追加 R10467-10474, - round_counter.txt → 10474


## [e378f59336fd] (2026-04-28 09:54)
**premium-upgrade: 8页 featured→premium（batch 81，R10459-10466）**

Files: wiki/public/pages:, - 新增历代评价 公子光、兒宽、鲍叔牙、颛顼、韩婴、陈轸、郑缪公、邹忌, - quality: featured → premium（8页）, - premium总计 519页, wiki/logs/butler:, - actions.jsonl 追加 R10459-10466, - round_counter.txt → 10466


## [6f5d6a87601d] (2026-04-28 09:51)
**premium-upgrade: 8页 featured→premium（batch 80，R10451-10458）**

Files: wiki/public/pages:, - 新增历代评价 盗跖、申包胥、王翦、孟贲、孙林父、墨子、商瞿、卫成公, - quality: featured → premium（8页）, - premium总计 511页, wiki/logs/butler:, - actions.jsonl 追加 R10451-10458, - round_counter.txt → 10458


## [94136614e0f4] (2026-04-28 09:47)
**premium-upgrade: 8页 featured→premium（batch 79，R10443-10450）**

Files: wiki/public/pages:, - 新增历代评价 傅说、韩广、陈皇后、辕固生、赵武、赵始成、苏秦、窦广国, - quality: featured → premium（8页）, - premium总计 503页, wiki/logs/butler:, - actions.jsonl 追加 R10443-10450, - round_counter.txt → 10450


## [d3a75f625964] (2026-04-28 09:44)
**premium-upgrade: 8页 featured→premium（batch 78，R10435-10442）**

Files: wiki/public/pages:, - 新增历代评价 田甲、王朔、张唐、庄助、商纣王、共叔段、公孙诡、公子成, - quality: featured → premium（8页）, - premium总计 495页, wiki/logs/butler:, - actions.jsonl 追加 R10435-10442, - round_counter.txt → 10442


## [d687f0b6601c] (2026-04-28 09:40)
**premium-upgrade: 8页 featured→premium（batch 77，R10427-10434）**

Files: wiki/public/pages:, - 新增历代评价 韩嫣、韩宣惠王、陈成公、闽越王郢、郑武公、羊胜、程婴、秦舞阳, - quality: featured → premium（8页）, - premium总计 487页, wiki/logs/butler:, - actions.jsonl 追加 R10427-10434, - round_counter.txt → 10434


## [e87e5e1be417] (2026-04-28 09:36)
**premium-upgrade: 8页 featured→premium（batch 76，R10419-10426）**

Files: wiki/public/pages:, - 新增历代评价 陈胜、刘迁、葛婴、蔡昭侯、薄姬、邓通、邹阳、陈武, - quality: featured → premium（8页）, - premium总计 479页, wiki/logs/butler:, - actions.jsonl 追加 R10419-10426, - round_counter.txt → 10426


## [e7f4b691a27f] (2026-04-28 01:32)
**wiki: standard品质人物页补生平节 R9317-9416 ×100页**

Files: pages:, - 批量补充 standard 品质人物页 ## 生平节（100页）, - 刘氏宗室系列：刘不疑/刘义/刘买/刘信/刘商/刘喜等, - 春秋战国系列：叔詹/召忽/卫满/市被/巫臣/哀姜等, - 汉初功臣系列：华寄/卢卿/将夜/屠睢/居股等, - 方士文化：李少君/卢生/安期生等, butler:, - R9317-9416 expand-content × 100 accept


## [dec2b85bd239] (2026-04-28 01:15)
**wiki: standard品质人物页补生平节 R9292-9316 ×30页**

Files: pages:, - 批量补充 standard 品质人物页 ## 生平节（30页）, - 涵盖不害、不识、东郭先生、代王、伯阳甫、代王（文帝子）等, - 所有条目含史记出处链接, butler:, - R9292-9316 expand-content × 30 accept, - K-score: 847028.7


## [97a29a0a499d] (2026-04-28 00:08)
**skills: 更新 Butler commit 频率及 WU 目标**

Files: skills:, - W0: 批量 commit 频率 % 17 → % 23，上下文窗口注释同步, - W2: 每轮 WU 目标 500 → 1000，commit 频率说明同步为 23 轮


## [15168c7b87d3] (2026-04-27 22:46)
**wiki: R8561-8580 expand-content ×20页，K=843149.96**

Files: wiki/pages:, - 新增 ## 生平节：郑吉、郑哀公、郑姬、郑子良、郑季、郑布、郑幽王、郑忠、郑昭君、郑硃, - 新增 ## 生平节：郑突、郑繻公、郑釐公、郡守、郤宛、郤氏、郤称、郤縠、郤缺、郤至, butler:, - round_counter: 8580, - pages.json / knowledge 重建


## [5fb2796aad3d] (2026-04-27 22:44)
**wiki: R8541-8560 expand-content ×20页，K=843067.16**

Files: wiki/pages:, - 新增 ## 生平节：邓都尉、邢夫人、邢山、邢说、邦巽、邯郸午、邳郑、邴显、邴歜、邵信臣, - 新增 ## 生平节：邵滑、邵骚、郅他、郅氏、郈昭伯、郏敖、郏敖子平夏、郏敖子莫、郑共公、郑厘公, butler:, - round_counter: 8560, - pages.json / knowledge 重建


## [f7aa1a6806c4] (2026-04-27 22:42)
**wiki: R8521-8540 expand-content ×20页，K=842959.57**

Files: wiki/pages:, - 新增 ## 生平节：辛甲、辛胜、辟光、辟兵、辰嬴、边伯、边通、连称、逄丑父、逢丑父, - 新增 ## 生平节：逢同、逢蒙、邑姜、邓侯、邓光、邓国邓侯、邓女、邓宗、邓章、邓说, butler:, - round_counter: 8540, - pages.json / knowledge 重建


## [35086a9f19b1] (2026-04-27 22:41)
**wiki: R8501-8520 expand-content ×20页，K=842862.70**

Files: wiki/pages:, - 新增 ## 生平节：赵贤、赵造、赵郝、赵雍、越人勇、越人蒙、越常寿过、越繇王、路中大夫、路人子最, - 新增 ## 生平节：路充国、輓父、车令、车千秋、轩丘豹、辕涛涂、辕终古、辛伯、辛廖、辛武贤, butler:, - round_counter: 8520, - pages.json / knowledge 重建


## [82c5fed9dce1] (2026-04-27 22:39)
**wiki: R8491-8500 expand-content ×10页，K=842747.22（里程碑：第8500轮）**

Files: wiki/pages:, - 新增 ## 生平节：赵王孙、赵王遂、赵疵、赵种、赵稷、赵籍、赵茄、赵衍、赵袑、赵调, butler:, - round_counter: 8500（17×500里程碑）, - pages.json / knowledge 重建


## [4d602fe56ba7] (2026-04-27 22:38)
**wiki: R8471-8490 expand-content ×20页，K=842695.74**

Files: wiki/pages:, - 新增 ## 生平节：赵幽缪王、赵广汉、赵弟、赵怱、赵惠王、赵成、赵成公、赵成子、赵成季、赵护, - 新增 ## 生平节：赵援、赵文、赵既、赵昭王、赵景叔、赵朝、赵梁、赵浣、赵爵、赵献子, butler:, - round_counter: 8490, - pages.json / knowledge 重建


## [3e37c1955e42] (2026-04-27 22:36)
**wiki: R8451-8470 expand-content ×20页，K=842607.37**

Files: wiki/pages:, - 新增 ## 生平节：赵主父、赵亥、赵仓唐、赵他、赵伯鲁、赵何、赵俊、赵偃、赵充、赵光, - 新增 ## 生平节：赵共、赵共王、赵固、赵国赵桓子、赵夷吾、赵婴、赵子兒、赵宣孟、赵将夜、赵希, butler:, - round_counter: 8470, - pages.json / knowledge 重建


## [a6084d8d3a16] (2026-04-27 22:34)
**wiki: R8431-8450 expand-content ×20页，K=842533.95**

Files: wiki/pages:, - 新增 ## 生平节：购由、贲生、贲育、贲郝、费中、费仲、费昌、费王、贾举、贾佗, - 新增 ## 生平节：贾偃、贾华、贾嘉、贾姬、贾季、贾寿、贾成、赤松子、赤泉侯、赧王延, butler:, - round_counter: 8450, - pages.json / knowledge 重建


## [2413cda86d42] (2026-04-27 22:32)
**wiki: R8411-8430 expand-content ×20页，K=842436.94**

Files: wiki/pages:, - 新增 ## 生平节：讙兜、许中翁、许倩、许君、许嘉、许国许君、许延寿、许瘛、许章、许翁孙, - 新增 ## 生平节：许钧、诸儿、诸兒、谒者令肩、谬忌、谭伯、豆如意、贞伯、负羁、贡禹, butler:, - round_counter: 8430, - pages.json / knowledge 重建


## [6ddb4ed651d3] (2026-04-27 22:31)
**wiki: R8391-8410 expand-content ×20页，K=842349.82**

Files: wiki/pages:, - 新增 ## 生平节：蟜牛、衡父、衡胡、袁哙、袁生、袁种、裨灶、裨王长、褚大、褚广, - 新增 ## 生平节：襃后、襄王郑、西乞秫、西周武公、西门君、要离、角里先生、解狐、解福、言偃, butler:, - round_counter: 8410, - pages.json / knowledge 重建


## [1ba83397d496] (2026-04-27 22:29)
**wiki: R8371-8390 expand-content ×20页，K=842268.70**

Files: wiki/pages:, - 新增 ## 生平节：薛广德、薛文、蘧瑗、虙戏、虙羲、虞公、虞初、虞君、虞帝、虞帝舜, - 新增 ## 生平节：虞胡公、虞遂、虢仲、虢君、虢文公、蚡冒、蛊逢、蜀侯煇、蜀相壮、蝉封, butler:, - round_counter: 8390, - pages.json / knowledge 重建


## [b219364c3fc8] (2026-04-27 22:27)
**wiki: R8351-8370 expand-content ×20页，K=842188.39**

Files: wiki/pages:, - 新增 ## 生平节：蔡宣侯、蔡寅、蔡平侯庐、蔡悼侯东国、蔡成侯朔、蔡文侯、蔡昭公、蔡桓侯、蔡灵侯般、蔡穆侯, - 新增 ## 生平节：蔡缪侯肸、蔡贼利、蔡赐、蕑忌、薄吾、薄夫人、薄皇后、薄诱忌、薛兄、薛宣, butler:, - round_counter: 8370, - pages.json / knowledge 重建


## [83d58bcde365] (2026-04-27 22:25)
**wiki: R8331-8350 expand-content ×20页，K=842080.60**

Files: wiki/pages:, - 新增 ## 生平节：荣如、荣旂、莫如、莫摇、莱侯、菑川孝王、菑川王刘贤、菑川靖王、萧丞相、萧相国, - 新增 ## 生平节：萧桐侄子、萧桐叔子、萧系、董渫、董荼吾、蒯成侯周緤、蔡伯、蔡侯齐、蔡元侯、蔡厘侯, butler:, - round_counter: 8350, - pages.json / knowledge 重建


## [8398ab12e8e6] (2026-04-27 22:23)
**wiki: R8301-8330 expand-content ×20页，K=841972.46**

Files: wiki/pages:, - 新增 ## 生平节：胡陽、胶东王刘雄渠、胶西缪王刘端、脩己、脩成君、脩成子仲、臣扈、臣胜、臧兒、自为, - 新增 ## 生平节：臼季、舅父、舜弟象、节王、芮伯、芮姬、苏射、苏意、苏昌、苏駔, - 新增 ## 生平节：若木、英在、范宣子、范昭子、范曾、范生、范痤、范齐、荀骓、荣公, butler:, - round_counter: 8330, - pages.json / knowledge 重建


## [6098a13c40cb] (2026-04-27 22:21)
**wiki: R8291-8300 expand-content ×10页，K=841805.29**

Files: wiki/pages:, - 新增 ## 生平节：终古、缪靖侯、罢军、翁孟、翟婢、考公、肥诛、胜客、胜屠公、胡阳, butler:, - round_counter: 8300, - pages.json / knowledge 重建


## [3b3d6fde2156] (2026-04-27 19:14)
**wiki: R7025-7039 expand-content×13 晋卿楚汉多类人物生平节补充**

Files: wiki/pages:, - 新增生平节：范皋绎、范蜎、荀寅、荀栎、荀欣、荣伯、荷丈人, - 新增生平节：莒子、莽通、萧奋、萧文终、葛伯、葛嬴、董公、董叔, butler:, - actions.jsonl 追加 R7025-7039, - round_counter.txt → 7040


## [68368c6df507] (2026-04-27 19:12)
**wiki: R7005-7024 expand-content×18 春秋战国秦汉多类人物生平节补充**

Files: wiki/pages:, - 新增生平节：绮里季、羲和、聂翁壹、考叔、肃灵公, - 新增生平节：胡武、胡毋生、胡衍、胥童、胥轩、臧固, - 新增生平节：臧昭伯、臧衍、舜华、芮子, - 新增生平节：苏角、若敖、范吉射、范文子、范昆, butler:, - actions.jsonl 追加 R7005-7024, - round_counter.txt → 7025


## [50971d287524] (2026-04-27 19:07)
**wiki: R6992-7004 expand-content×13 商周秦汉人物生平节补充**

Files: wiki/pages:, - 新增生平节：申功、疵、盛桥、直相如、石申、硃房、硃虎, - 新增生平节：秦武王后、穆叔、穆生、筮史敢、管夫人、繁延寿, butler:, - actions.jsonl 追加 R6992-7004, - round_counter.txt → 7005


## [04b1ce348b38] (2026-04-27 19:05)
**wiki: R6973-6991 expand-content×17 楚熊氏+王氏+西周春秋人物生平节补充**

Files: wiki/pages:, - 新增生平节：熊渠、熊绎、熊延、熊徇（楚国早期君主）, - 新增生平节：燕太子、狐毛、狐突、献舞、王先生, - 新增生平节：王子朝、王孙满、王季历、王音, - 新增生平节：甫侯、甯殖、甯越、甯陵君咎、田太公、申徒狄, butler:, - actions.jsonl 追加 R6973-6991, - round_counter.txt → 6992


## [f5964b384477] (2026-04-27 19:01)
**wiki: R6956-6972 expand-content×15 楚汉战国人物生平节补充**

Files: wiki/pages:, - 新增生平节：梁婴父、梁鱣、楚屈匄、楚成王江羋、楚熊严、楚申无宇、樊迟, - 新增生平节：武安侯、武襄君、武阳君、段干朋、沈诸梁, - 新增生平节：浑邪、渠弥、灌将军、灌彊、烛庸, butler:, - actions.jsonl 追加 R6956-6972, - round_counter.txt → 6973


## [90a80a792cd7] (2026-04-27 18:58)
**wiki: R6941-6955 expand-content×15 春秋战国至汉代人物生平节补充**

Files: wiki/pages:, - 新增生平节：景叔、景座、景王太子、景翠、暴胜之, - 新增生平节：曹声公野、曹子、曹戴伯苏、曹梁, - 新增生平节：李假、李宗、李禹、林父、栾公、桓发, wiki/data:, - 更新 knowledge_latest.json（K=836738 pages=20221）, - 更新 pages.json 注册表, butler:


## [2b7a4ddc3949] (2026-04-27 18:55)
**wiki: R6920-6940 expand-content×18 多字段人物生平节补充**

Files: wiki/pages:, - 新增生平节：彊瞻、当时、当阳君、彭离、御寇、徵舒, - 新增生平节：惠文后、惠公元、戚姬, - 新增生平节：房君蔡赐、戴王、敬仲、振铎, - 新增生平节：文君、无宇、无诡、春平君、昭子、晏平仲, wiki/data:, - 更新 pages.json 注册表, butler:


## [6160ab2814f7] (2026-04-27 18:50)
**wiki: R6902-6919 expand-content×16 张氏人物系列生平节补充**

Files: wiki/pages:, - 新增生平节：张卬、张丑、张孟同、张寿、张当居、张德, - 新增生平节：张忠、张王、张生、张禹、张章、张类、张谭、张贺, - 新增生平节：太公望吕尚、季连, wiki/data:, - 更新 knowledge_latest.json / knowledge_timeline.jsonl（K=836528 pages=20221）, - 更新 pages.json 注册表, butler:


## [ba6348987ccd] (2026-04-27 18:43)
**wiki: R6869-6901 expand-content×30 人物生平节批量补充**

Files: wiki/pages (共30页新增生平节):, - 功臣列侯: 庄不识/丁义/丁疾, - 春秋战国: 不礼(田不礼)/安阳君(公子章)/世父/乐颀/乔如/中行献子/中行寅/公孙归父/公孙余假/公孙翩/公孙纠/南宫牛/司马翦/叶阳君/卜子夏/中潏, - 周/秦: 周太子历(季历)/安国君(秦孝文王)/仓颉/子奢(伍奢)/晋公子重耳, - 汉代: 城阳景王(刘章)/公孙昆邪/公孙昧/公孙季功/公孙子(公孙弘尊称)/大禄, butler:, - actions.jsonl: +30条(R6869-6901), - round_counter: →6902


## [8d418a18c340] (2026-04-27 18:20)
**wiki: R6851-6867 expand-content×5 + premium-upgrade×1 + W5反思 + housekeeping更新**

Files: wiki/pages:, - 新增生平节: 菑川懿王/陈申公/公孙敢/傅则/蔡景侯, - premium-upgrade: 成皋(featured→premium, prose 721→1009), - 更新: 伍子胥/蔡悼侯/萧何/廉颇/袁盎/管仲/黄帝/尧/吕尚/周文王/周武王/姬旦 等, butler:, - W5反思报告: wiki/memory/reflections/2026-04-27_R6823_W5.md, - 架构洞察: arch_2026-04-27.md, - housekeeping_queue: 新增H-premium-image/H10-batch/W13-gap条目


## [61b595c025c1] (2026-04-27 16:33)
**config: wiki-server.log 移出版本库 + pages.json 更新**

Files: .gitignore:, - 新增 wiki/logs/wiki-server.log 排除规则, wiki/logs:, - 删除 wiki-server.log（纳入 .gitignore，不再跟踪）, wiki/public:, - pages.json 更新（rebuild_registry 重新生成）, wiki/scripts:, - build_plugins.py 微调输出格式


## [fdded1a0ce68] (2026-04-27 16:25)
**history: 全量迁移 history/*.json → history/*.jsonl（20226 页）**

Files: wiki/public/history:, - 删除 20226 个 .json 文件（revisions 倒序 JSON 对象格式）, - 新增 20226 个 .jsonl 文件（每行一条修订，正序，末行最新）


## [202f44f8bcd4] (2026-04-27 16:24)
**scripts: build_plugins.py 去除逐插件打印输出**


## [aaf96ce5ff58] (2026-04-27 16:22)
**scripts: history 迁移为 JSONL 格式（后端全面升级）**

Files: wiki/scripts/butler:, - 新增 migrate_history_to_jsonl.py：一次性迁移脚本，将 history/*.json 转为正序 JSONL, - record_revision.py 重写：写 history/<page>.jsonl（正序追加末行，flock 排他锁）, - backfill_size_before.py 适配 JSONL 正序读写（revs[i-1] 为 parent）, - build_coverage_map.py：glob *.jsonl，读末行（最新）取 content, - check_scale.py、delete_page.py：glob/注释更新为 .jsonl, wiki/scripts:, - build_registry.py：读 hist_jsonl 末行取 size 和 revision_count


## [97297f11d4b4] (2026-04-27 16:02)
**docs: recent.json→recent.jsonl 文档全面更新 + 117注疏补充 section**

Files: wiki/doc:, - README.md、frontend.md、recent-log.md 全面更新：recent.json→recent.jsonl，描述 JSONL 格式、滚动窗口 1000 条、归档批次 500 条, docs/notes_cache:, - 117-notes.json 为各注疏条目补充 sentence_id 和 section 字段（篇节归属）


## [b0e28b195d2e] (2026-04-27 15:59)
**skills: W8 更新 recent.json→recent.jsonl 引用**

Files: skills:, - SKILL_W8_精品页建设方法论.md 更新 git add 示例中的 recent.json 为 recent.jsonl


## [4faf1956eeb4] (2026-04-27 15:59)
**scripts: rebuild_recent.py 适配 recent.jsonl + 补入4页最新修订**

Files: scripts:, - rebuild_recent.py 重构：切换为 JSONL 格式读写，排除 content 字段，WINDOW_SIZE=1000, - migrate_recent_window.py 注释更新：recent.json→recent.jsonl, wiki/public:, - recent.jsonl 补入殷契/秦惠公/韩懿侯/雍王 4条最新修订


## [f6bfe93d5c02] (2026-04-27 15:53)
**butler日志 · R6820-6822 + W5反思×2 + 归档批次×2**

Files: wiki/logs/butler/actions.jsonl：, - R6820 expand-content 殷契（frontmatter修复id:汝南王→殷契，新增生平节）, - R6821 expand-content 秦惠公（frontmatter修复id:秦扬→秦惠公，新增生平节）, - R6822 expand-content 韩懿侯（新增生平节）, wiki/logs/butler/queue.md、round_counter.txt：更新任务队列与轮次计数, wiki/logs/recent/recent.174.jsonl、recent.175.jsonl（新增）：, - 修订日志归档批次，各500条, wiki/memory/reflections/2026-04-27_R6079_W5.md（新增）：R6079 W5 阶段反思


## [874ff72b3b54] (2026-04-27 15:50)
**skills: 新增 /commit 分组提交助手 + msg/W0/W10v 更新**

Files: .claude/skills/commit/SKILL.md（新增）：, - /commit 技能：按内容领域分组处理变更，每次调用处理一组, - 分组优先级：scripts > skills > frontend > pages > history > logs > docs > config > other, - 流程：git add → diff → 生成消息 → 写临时文件 → 输出 git commit 命令, .claude/skills/msg/SKILL.md：, - 补充步骤5-7：生成唯一临时文件名、写入文件、输出 git commit -F 命令, skills/SKILL_W0_Butler总则.md：, - actions.jsonl 记账必须包含 reflection 字段（本轮异常/发现，无则写"无异常"）


## [a547f145cd86] (2026-04-27 15:48)
**scripts: recent.json→recent.jsonl 迁移 + 117三家注 anchor 匹配脚本**

Files: wiki/scripts/butler/record_revision.py：, - recent.json 改为 recent.jsonl（每行一条 JSON）, - 滚动窗口读写逻辑改用 splitlines() + json.loads per line, - 归档编号改为从现有文件推断（而非依赖 rotations 字段）, wiki/scripts/butler/backfill_size_before.py：, - 同步更新 recent.json → recent.jsonl 读写逻辑, wiki/scripts/butler/check_scale.py：, - RECENT_JSON → RECENT_JSONL，total_revisions 改为行数统计


## [08950ddbeb3b] (2026-04-27 15:20)
**修复 Windows checkout 非法路径（issue #97）**

Files: wiki/public/pages + history（82个 git mv）：, - 去除 Fact/Skill 前缀（如"Fact 003："→去掉前缀）, - 更新对应 .md 的 frontmatter（id/canonical_name 字段）, wiki/public/pages + history（16个 git rm）：, - 去前缀后与已有同名页冲突，删除带前缀的旧版本, wiki/public/pages（5个 git rm）：, - 删除 Special:Statistics/知识量 的 .md 文件（由代码生成）, - 删除 Special:About/WantedPages 的 history .json 文件


## [f87d7dafb0bc] (2026-04-27 09:13)
**expand×17（R6410-6425）+ 2×消歧义 + 周元王/周匡王/孟懿子/解扬/宋桓公等人物页**

Files: wiki/public/pages:, - 新增/扩写 周元王·周匡王·孟懿子·宋哀公·宋桓公 等东周春秋人物, - 新增 安期（消歧义：安期生仙人+戴侯国侯）, - 新增 解扬（楼车反言传晋君命·字子虎·楚庄王赦归上卿）, - 延续前轮：屈完·魏侈·带·子驷·仇牧 已在 R6418 完成, - 重建 pages.json（20258页）· 计算知识量 K=837577, wiki/logs/butler:, - round_counter: 6425


## [3741db1519e4] (2026-04-27 08:08)
**expand×16（R6359-6374）卫皇后/田成子/太戊午/徐尚/吕须/齐晏孺子/王廖/子纠/临江哀王/卫太子/赵隐王/周灵王/卫女/王吸/张仲/卫慎公**

Files: wiki/public/pages:, - 新增生平节×16，person质量页全量扩写（quality:standard）, - 覆盖历史跨度：商朝（中纻）→春秋战国→西汉初, wiki/logs/butler:, - round_counter: 6374, - actions.jsonl: R6359-6374记录


## [195566619db5] (2026-04-27 06:46)
**新增expand×17（姬辄/吴臣/三父/鞠/田会/冥/句望等）+REDIRECT×1（诡诸→晋献公）· R6299-6306 Butler维护批次**

Files: wiki/pages:, - expand 姬辄：卫出公辄·父子争位·孔子正名论背景, - expand 吴臣：长沙成王·吴芮子·非刘氏诸侯王, - expand 三父：秦国权臣·废太子立出子·武公诛三族, - expand 鞠：周族远祖·不窋之子·公刘之父, - expand 田会：廪丘之反·齐宣公卒年·田和代齐前夕, - expand 冥：殷远祖·契后第六代·曹圉之子, - expand 句望：舜的曾祖父·颛顼后裔·微为庶人


## [3c6bc7ae81d1] (2026-04-26 22:39)
**插件加载顺序重构：semantic-block 提前（load_order 55→40）；scan_plugins.py 按 load_order 排序**

Files: wiki/public/:, - 更新 plugins.json：semantic-block 移至 math 之后、backlinks 之前（与 load_order 一致）；修复末尾缺少换行符, - 更新 plugins/semantic-block/plugin.json：load_order 55 → 40（确保 infobox/meta 在路线图之前渲染）, wiki/scripts/:, - 更新 scan_plugins.py：目录遍历改为按 plugin.json 中 load_order 字段排序（无 plugin.json 默认 50）


## [b0469c77dc39] (2026-04-26 22:12)
**调整插件注册顺序，保证route能渲染**

Files: wiki/public/plugins/:, - 更新 footnote/index.js：移除 isEnabled() localStorage 开关检查（脚注插件始终启用）, - 更新 math/index.js：移除 isEnabled() 开关及 Special:Settings 控制注释（数学公式始终启用）, - 更新 math/plugin.json：删除 settings_key 字段（不再受 Settings 页控制）, - 新增 geomap/plugin.json：geomap 插件元数据（load_order: 56）, wiki/public/:, - 更新 plugins.json：route-map 移至 semantic-block 之后；geomap 名称改为"地理概览地图"


## [d20ee304972b] (2026-04-26 21:39)
**新增 geomap 图钉地图插件；项羽分封地图页；地名坐标修正×6**

Files: wiki/public/plugins/:, - 新增 geomap/index.js：::: geomap 块渲染，多地点图钉地图（无路线连线）, · 从 place_coords.json 查询坐标，渲染 Leaflet 图钉 + 弹窗标签, · 语法：places: 地名:标签, 地名:标签, ..., - 更新 route-map/index.js：支持自定义宽高（height/width/square 参数）, - 更新 plugins.json：注册 geomap 插件, wiki/public/pages/:, - 新增 项羽分封地图.md（type=map）：前206年项羽分封十八诸侯，用 geomap 展示十九封国都城位置


## [8d98e09171e4] (2026-04-26 21:20)
**新增 wiki-daemon.sh 守护进程管理脚本；.gitignore 排除 subprocess 目录**

Files: wiki/:, - 新增 wiki-daemon.sh：Wiki 服务守护进程管理（start/stop/restart/status/log）, · 自动构建语义数据库（semantic.json）后启动 Node.js 服务, · PID 文件管理（/tmp/shiji_wiki.pid）；日志写入 wiki/logs/wiki-server.log, · 从仓库根或 wiki/ 子目录均可调用, 根目录:, - 更新 .gitignore：新增 subprocess 排除项


## [be412a64dc51] (2026-04-26 21:15)
**新增 /enrich 和 /quote 插件 Skill（页面质量升级与引文补全）**

Files: .claude/skills/enrich/:, - 新增 SKILL.md：/enrich PAGE [目标档] 触发器, · 五档门槛定义（stub/basic/standard/featured/premium）, · 分档执行策略（补引文、写散文、加节、加图）, · 调用 compute_quality.py 诊断 + edit_page.py 写入, - 新增 references/section_templates.md：各类型页面的节结构模板, .claude/skills/quote/:, - 新增 SKILL.md：/quote PAGE 触发器


## [5f044d2bf992] (2026-04-26 21:14)
**纠错-实体分类×2 + 伍子胥成语标注（040/066/096/101）**

Files: chapter_md/:, - 修复 040_楚世家：〖@蔡哀侯|蔡国蔡哀侯〗→ 〖@蔡哀侯〗（消歧义页已合并，改为规范名）, - 修复 096_张丞相列传：〖^材官蹶张〗→ 〖;材官蹶张〗（名物→官职）, - 修复 101_袁盎晁错列传：〖•材官蹶张〗→ 〖;材官蹶张〗（器物→官职）, kg/entities/data/:, - 更新 entity_index.json：材官蹶张合并入 official（count=2，096/101章）；蔡国蔡哀侯别名修正为蔡哀侯, docs/:, - 更新 official.html：新增材官蹶张（1215→1216条）


## [73afcbbe23c8] (2026-04-26 21:08)
**Butler 调度升级：WU 上限、新动作、delete_page 改造、registry 增强**

Files: skills/:, - 更新 SKILL_W0_Butler总则.md：, · 新增 invocation 启动强制检查（W5 间隔 >50 轮时优先补做反思）, · 周期任务步骤8强制不得跳过；删除已迁移的 reflections/ 目录引用, - 更新 SKILL_W2_Butler原子行动目录.md：, · WU 目标 200 → 500；commit 频率 17 轮 → 23 轮, · 新增 `enrich-biography` 动作（WU=15，质量升 featured）, · 新增 `add-war-map` 动作（WU=5，优先调用 /map skill）


## [1912870e3b8c] (2026-04-26 21:07)
**新增时间线页建设规范与"详细参见"配套 skill（H25/W10x-y）**

Files: skills/:, - 新增 SKILL_W10y_时间线页建设.md（H10y）：, · type=timeline 页面的 frontmatter 规范、段落结构、:::route 地图用法, · 触发条件：人物 ≥3 event 且跨 ≥3 年，或多阶段战争, · 样本：曹参征战时间线（前209—前196）, - 新增 SKILL_W10x_详细参见.md（H25）：, · 为章节页（event/chapter）添加指向时间线/分析/综合页的"详细参见"引用, · 判断标准：专题页已存在 + 章节页是其子集 + 章节页尚无 wikilink


## [5500592e4688] (2026-04-26 21:06)
**精品页标准调整：featured 去掉配图门槛；曹参页散文丰富**

Files: skills/:, - 更新 SKILL_W3_Butler质量标准.md（v0.5）：, · featured 不再要求配图（图片改为 premium 加分项）, · featured 门槛：≥3节 + (PN≥3 或引文行≥5) + 散文≥200字, · 新增 W2 `enrich-biography` 动作（以蔡哀侯页为模板）, - 修复 SKILL_W8_精品页建设方法论.md：编辑报告路径更新为 wiki/memory/reflections/, wiki/public/:, - 丰富 曹参.md 散文：


## [8303da312463] (2026-04-26 21:04)
**谭图地名索引补充 crop 坐标；修复逢泽错误配图；夏全图限制说明**

Files: corpus/谭图/:, - 更新 place_index.json：为三山、中人、刚平等地名条目补充 crop 坐标和 image_file 路径, wiki/public/:, - 修复 逢泽.md：删除错误的"夏-逢泽.jpg"配图（夏·全图实际显示西北，不含中原）, · 配图从 7 幅更正为 6 幅, - 更新 逢泽 地图图片×6（商/战国/春秋/秦/西周/西汉）, skills/:, - 更新 SKILL_W10v_地名地图截图.md：添加夏全图（1-05）禁用中原地名的警告


## [d22e03954506] (2026-04-26 21:03)
**新增名物实体与姓氏数据导入脚本；修复材官蹶张重复条目**

Files: wiki/scripts/:, - 新增 import_mingwu.py：名物实体 append-only 导入, · 支持 artifact/official/institution/tribe/astronomy/biology 六类, · 为无 wiki 页的实体创建新页；为缺「史记引文」节的页面追加该节, · 支持 --dry-run 和 --types 过滤, - 新增 import_xingshi.py：姓氏数据 append-only 导入, · 为人物页追加 xing/shi/ming/zi frontmatter（仅填缺失字段）, · 为缺失的 {xing}姓.md 创建姓氏类型页面


## [82cf79660c85] (2026-04-26 21:02)
**反思目录迁移至 wiki/memory/，新增 W5 反思文件×13 + 编辑报告×8**

Files: wiki/memory/reflections/:, - 新建目录（迁移自 wiki/logs/butler/reflections/）, - 新增 W5 反思×7（2026-04-22 R5/11/20/39/50/58/131）, - 新增 W5 反思×2（2026-04-23 R131 知识指标、2026-04-25 R4964）, - 新增架构提案×2（2026-04-23 arch、2026-04-25 arch_escalation）, - 新增编辑报告×8（刘邦/孔子/张良/汉文帝/秦始皇/陈平/韩信/项羽）, skills/:, - 更新 SKILL_W5_Butler反思与自改.md：反思路径改为 wiki/memory/reflections/，命名格式改为 YYYY-MM-DD_RNNNN_W5[_topic].md


## [484cad47f0aa] (2026-04-26 20:54)
**三家注分发脚本与分发记录（14042条注释 → 74%到实体页）**

Files: scripts/:, - 新增 import_sanjia_to_entities.py：按锚点实体分发三家注到 wiki 页面, · 解析 tagged.md 建立字符→实体映射，用 before_context 定位注释锚点, · 无法定位实体时 fallback 到章节页；注释<2条的实体页跳过, · 支持 --dry-run / --stats / 单章节模式, - 新增 import_sanjia_to_wiki.py：将三家注追加到章节 wiki 页面（append-only）, - 新增 export_sanjia_mapping.py：导出三家注分发记录到 labs/sanjia/, - 新增 undo_sanjia_chapter_pages.py：移除章节页中的 ## 三家注 节（撤销工具）


## [9c17018e5c49] (2026-04-26 20:52)
**新增战争索引 append-only 导入脚本**

Files: scripts/:, - 新增 import_war_index.py：将 wars.json 中的 war_id / source_count 追加写入战争页面 meta 块, · 有 meta 块 → 在块内追加；无 meta 块 → 从 frontmatter 后新建, · source_count > 1 时追加 ## 各章节记载 节（仅在不存在时）, · 跳过 redirect 页面；绝不覆盖原有内容, · 支持 --dry-run 预览模式


## [e84f1bb775f0] (2026-04-26 20:51)
**新增 /map 技能与 route-map 坐标脚本（H24 地图工作基础设施）**

Files: .claude/skills/map/:, - 新增 /map 技能（SKILL.md + map_page.py + map_extents.json）, · 支持 /map PAGE [时代] --write 一步裁切 + 写入 frontmatter + 记修订, · 内置坐标考证优先级（三家注 → 汉书地理志 → 谭图目视）, wiki/scripts/:, - 新增 build_place_coords.py：从 pages/ 提取 coords 生成 place_coords.json，供 route-map 插件查询, skills/:, - 更新 SKILL_W10v_地名地图截图.md：补充 Step 0.5 坐标考证步骤（文献优先级 + 检索方式）


## [edd44da79d93] (2026-04-26 20:38)
**H23 综合批量发布：征战时间线×13 / 地名页×170+ / 谭图配图×52 / 插件 README×7**

Files: wiki/pages:, - 新增 征战时间线页×13（韩信/项羽/卫青/霍去病/李广/灌婴/英布/周勃/曹参/彭越/樊哙等）, - 新增 地名页×~160（三山/上党郡/令狐/伊阙/丹水/漳河/潍水等战地/郡县名）, - 新增 漳河、潍水 河流专页, wiki/public/images:, - 新增 谭图配图×52（令狐/伊阙/围津/叶阳/平阳/平阴/新安/孟津/商等）, wiki/public/plugins:, - 新增 README 文档×7（backlinks/footnote/math/place-map/pn-citation/route-map/semantic-block/semantic-query）


## [dd076adb4b13] (2026-04-26 19:29)
**H23 地图批量 R6035-6051：新增谭图配图×49页**

Files: wiki/images:, - 新增 49 幅历史地图截图（谭其骧《中国历史地图集》）, - 覆盖地名：新秦中/浙江/济阳/阳山/巫郡/曲阳/若水/金城/德水/武阳/夏屋/富陵/安平/榆关/谷口/逢泽/端氏/羊肠/钟离/盐氏/新中/番阳/刚平/南河/回中/历山/三山/羽山/钧台/庆都/滇池/平原津/狐父等, wiki/pages:, - 更新 frontmatter：image/image_caption/image_credit/coords 字段, wiki/logs/butler:, - actions.jsonl 记录 R6035-6051 共 17 轮动作


## [d42c7474bbda] (2026-04-26 14:40)
**新增REDIRECT×3（项王/相如/顷襄王）+扩展×3（太子建/阳虎/冒顿）+W14洞察队列 · R5851-5857 内务整理**

Files: wiki/public:, - 新增 REDIRECT：项王→项羽（17处断链）、相如→蔺相如（17处）、顷襄王→楚顷襄王（8处）, - 扩展 太子建：新增子嗣节（白公胜，来源066-6/042-39）, - 扩展 阳虎：新增在晋事赵简子节（来源卫康叔世家§34）, - 链接化 冒顿（featured）：月氏×2、东胡×1、阏氏×2、匈奴×1, wiki/logs/butler:, - 新建 insight_queue.md：W14首次生成4条洞察（CHAIN/COMPARE/CROSSREF/BLANK）, - 更新 actions.jsonl·round_counter·queue


## [5e32f3f410b0] (2026-04-26 14:10)
**新增REDIRECT×3（吕后/周公旦/刘盈）+链接化×4（二世皇帝/分封制/北地/三家分晋）· R5841-5847 H2/H5 内务整理**

Files: wiki/pages:, - 新增 吕后.md → [[吕雉]] REDIRECT（修复77处断链）, - 新增 周公旦.md → [[周公]] REDIRECT（修复26处断链）, - 新增 刘盈.md → [[汉惠帝]] REDIRECT（修复18处断链）, - 链接化 二世皇帝：沙丘政变×1、沙丘之谋×1, - 链接化 分封制：周公旦×2（表格内）, - 链接化 北地：匈奴×1、汉文帝×1, - 链接化 三家分晋：晋国×1、知伯×1、晋阳×1


## [9ffdbe801391] (2026-04-26 13:55)
**新增 7 个内务整理脚本并同步更新 W6/W10/W11-W14 系列 skill**

Files: wiki/scripts/butler（新增）:, - build_sentence_index.py：W13 句子索引构建，从 tagged.md 生成 sentence_index/XXX.jsonl, - build_coverage_map.py：W13 覆盖映射构建，分析每句的覆盖类型, - coverage_report.py：W13 覆盖率报告与 gap 优先级队列生成，支持全局/单章/gap 模式, - check_citation_count.py：扫描"引用 N 次"声明与实际引文数量的一致性, - find_unlinked_entities.py：扫描正文中出现但未加 [[]] 链接的实体名, - discover_homepage_new.py：扫描首页精品页中尚未打「首页精品」tag 的页面, - restore_shiji_citations.py：从修订历史中恢复被 expand 操作删除的 ## 史记引文节


## [1ba75d7b3a0b] (2026-04-26 13:50)
**新增 fetch_image.py：为精品页从 Wikimedia Commons 搜索并下载配图**

Files: wiki/scripts/butler:, - 新增 fetch_image.py：按页面类型（person/story/place 等）构造多策略搜索查询，调用 Wikimedia Commons API 筛选合规图片（CC 协议），下载到 wiki/public/images/，写入 sources.json 记录来源和授权信息；若未找到则输出 AI 绘图提示词；支持 --dry-run 模式


## [21a9dc077b0f] (2026-04-26 13:49)
**新增 wiki/doc/idea.md：用户灵感记录文件，Butler 每轮自动读取并执行待处理想法**

Files: wiki/doc:, - 新增 idea.md：Butler 可执行的灵感队列，支持 [ ] 待处理 / [x] 已完成格式；已含首条执行记录（仓中鼠/厕中鼠等抽象概念词条候选）


## [0b49414b2b8e] (2026-04-26 13:47)
**重构 Butler 反思循环：W5 触发改为 round mod 29 强制机制，新增字数损失审查**

Files: wiki/scripts/butler:, - 更新 PROMPT.md（v2.1→v2.2）：W5 触发从"≥20条未反思"改为 round_counter mod 29 强制触发（任何模式不可绕过）；W11/W10内部轮次全改为质数, - 更新 edit_page.py：新增史记引文节保护（未加 --allow-citation-edit 时禁止删改）；新增 size guard（新版<旧版60%时拒绝写入，退出码4）；新增 frontmatter 消失保护（退出码3）, - 更新 record_revision.py：修订记录新增 size_before 字段，输出显示 delta, - 新增 check_size_loss.py：原子操作后字数损失审查，区分 safe/warning/loss 三级, - 新增 backfill_size_before.py：为所有历史修订记录补全 size_before 字段, skills:, - 更新 SKILL_W5_Butler反思与自改.md：废弃"≥20条"触发，改为 mod 29 强制周期；新增模式 F（扫描对话日志编辑错误）


## [c27d9e494f95] (2026-04-26 13:45)
**featured-upgrade×9页（卫灵公/孙叔敖/宋义/文种/智伯/燕太子丹/秦献公/秦穆公/穰侯）+ 精品页 skill 更新**

Files: wiki/public:, - 升级 9 页 quality: standard → featured（卫灵公/孙叔敖/宋义/文种/智伯/燕太子丹/秦献公/秦穆公/穰侯）, - 各页新增 ## 跨章节互见 节，引入非本传章节的他人原文评价, - 更新 pages.json（格式压缩为单行 JSON）, skills:, - 更新 SKILL_W8_精品页建设方法论.md：成功标准改为"引文为主降低分析比重"；太史公曰节改为完整原文+简要陈述；新增跨章节互见要求, - 更新 SKILL_W10h_精品页增补.md：扫描目标从"未标记 featured"改为识别 premium 候选, - 更新 SKILL_W10u_首页精品页升级.md：触发条件改为 compute_quality.py 评出新 premium 后


## [40100d9457e7] (2026-04-26 13:41)
**新增五级质量评估体系（stub/basic/standard/featured/premium）及自动化计算脚本**

Files: wiki/scripts:, - 新增 compute_quality.py：自动计算并写入每个 wiki 页面的 quality 标签，支持 --dry-run 和单页模式, - 更新 compute_knowledge.py：featured_count 改为 quality_counts 字典，按五级分别统计页面数量, - 更新 build_registry.py：registry 字段从 featured 布尔值改为 quality 字符串；新增从 semantic.json 注入 birth_ce/death_ce 字段；images 数组支持提取第一张图, skills:, - 更新 SKILL_W3_Butler质量标准.md（v0.4）：引入五级质量标签定义；新增§八"编辑后质量标签重评"铁律；明确 only premium 可上首页


## [7910bd62a1f5] (2026-04-26 13:40)
**recent 日志扩容并补齐 size_before 字段，新增 build_recent.py 构建 SQLite 数据库**

Files: wiki/logs/recent:, - 更新 recent.1–47.jsonl：全部历史记录补齐 size_before 字段（修改前页面大小）, - 新增 recent.48–164.jsonl：新增 117 个分页文件，收录最新修订记录（每页 500 条）, wiki/public:, - 更新 recent.json：同步最新变更记录, labs/db-in-browser/db:, - 新增 build_recent.py：从 wiki/logs/recent/*.jsonl 构建 recent_changes SQLite 数据库，供浏览器端查询使用


## [49b27617bedf] (2026-04-26 13:39)
**升级两个实体导入脚本：引文格式改为 pn-citation 格式，新增 --force 覆盖参数**

Files: kg/entities/scripts:, - 更新 import_person_wiki_batch.py：新增 chapter_num()/pn_cite() 辅助函数，引文位置格式从 §pn 改为（NNN-pn）（兼容 pn-citation 插件）, - 更新 import_person_wiki_batch.py：新增 strip_shiji_section()，支持删除已有 ## 史记引文 节；update_page_content() 新增 force 参数，main() 新增 --force 命令行参数, - 更新 import_chengyu_wiki.py：同步应用 pn-citation 引文格式（§pn → （NNN-pn））, - 更新 import_chengyu_wiki.py：新增 strip_shiji_section()，update_page_content() 新增 force 参数，main() 新增 --force 命令行参数


## [2a0f52458cc7] (2026-04-26 11:57)
**R5798→5813：premium-upgrade ×16页 + commit R5814**

Files: wiki/public/pages:, - 新增跨章节互见节：季康子/韩嫣/邹阳/石奋/李蔡/赵括/卫康叔/赵武灵王, - 新增跨章节互见节：刘如意/刘章/楚惠王/蒯通/赵孝成王/郑当时, - 新增跨章节互见节：邹衍/王离（上轮遗漏补录）, - quality standard→featured：上述16页, wiki/logs/butler:, - round_counter: 5814, - actions.jsonl: 新增16条记录


## [2a68df887a82] (2026-04-26 11:01)
**R5764→5779：premium-upgrade ×16页 + 跨章节互见×16组**

Files: wiki/public/pages:, - 新增 跨章节互见 节：孙膑、刘赐、秦孝文王、晋厉公、老子、栾布, - 新增 跨章节互见 节：申屠嘉、伊尹、刘武、楚成王、范蠡、魏无忌, - 新增 跨章节互见 节：秦武王、薄太后、夫差、陈皇后, - 以上16页 quality standard→featured, wiki/logs/butler:, - round_counter: 5779, - actions.jsonl +17条


## [358ee9d3ce44] (2026-04-26 08:22)
**R5644→5661：premium-upgrade ×17页 + skill更新（多章节互见）**

Files: wiki/public/pages:, - 升级 featured: 田蚡、梁孝王、田荣、楚平王、仲由、齐景公、樊哙、子贡, - 升级 featured: 秦昭王、彭越、窦婴、商鞅、平原君、章邯、陈豨、周成王、公孙弘、赵简子、晁错、卫青、灌婴、商汤、范睢、苏秦、灌夫、汲黯、周勃、荆轲、吴起、曹参（R5628-5643延续）, skills:, - SKILL_W8: 新增步骤1b 跨章节互见搜索（必须执行）, - SKILL_W2: premium-upgrade 加入跨章节互见强制要求


## [3a11e4d41102] (2026-04-26 01:06)
**R5322→5338：expand×26页 + redirect×16页 + registry重建**

Files: wiki/public/pages:, - expand-content: 颛顼/侯生/陈留/泗/齐孝公/郑襄公/殽/卫戴公/关东/江南/温/公子, - expand-content: 洛阳/垓下/郦山/郑桓公/东周桓王/东周威烈王/蔡景侯/洛/雒, - expand-content: 康叔/襃姒/赵夙/聊城/汾阴/齐平公/子西/太伯/蔡叔, - H1-redirect: 孝文皇帝→汉文帝/孝惠帝→汉惠帝/晏子→晏婴/犀首→公孙衍, - H1-redirect: 子胥→伍子胥/昭帝→汉昭帝/荆王→刘贾/梁惠王→魏惠王, - H1-redirect: 惠帝→汉惠帝/塞王→司马欣/硃公→范蠡/驺忌子→邹忌/齐孝王→刘将闾, - H1-redirect: 夏禹→大禹/姬光→公子光/吴王阖庐→公子光


## [c242048b05eb] (2026-04-25 23:19)
**R5254→5270：全库元数据批量完善×万页+孤立overview全覆盖×113页+year相关章节×622+expand×2**

Files: wiki/public:, - 新增/更新 description：taishigongyue×126页、sanwen×97页、year×622页、concept×239页、entity类型×5591页, - 新增 sources：entity/story/overview/concept/event/place/state/侯国 各类型全覆盖, - 新增 相关章节：story/overview/concept/sanwen/event/place/state/侯国/entity/person/year 全类型覆盖, - 新增 相关人物：story页面名字匹配×316页，person页面×3736页, - 修复 shihao页面sources字段（73页，改用ch_ref_re匹配）, - 手动补全孤立overview页×113页（无sources、无章节引用的页面全部完成）, - expand-content：城阳顷王（生平+推恩令背景）、宋平公（弭兵之会背景）


## [a70fee326949] (2026-04-25 22:24)
**R5215→5240：君号全库标注×79条+AllPages君号过滤修复+pn补全×5400页+history重算×3578页**

Files: wiki/public/pages:, - 新增 君号条目页×6（type=jun）, - 更新 person/official页添加jun_title:true标记×67页（激活君号过滤）, - 补全 pn字段×4655页（pn-citation插件格式修正）, wiki/public/js:, - 修复 renderer.js：jun分面计数含jun_title页，过滤亦匹配jun_title, - renderer.js：AllPages分面改为按数量降序排列, wiki/scripts:


## [a1aa2e8be02e] (2026-04-25 19:59)
**新增 H21首页精品页升级 Skill + W2原子行动目录重构（WU批量模式）**

Files: skills:, - 新增 SKILL_W10u_首页精品页升级.md（H21任务：扫描首页页面、逐页质量核查、补图/补pn/去重、加「首页精品」tag）, - 更新 SKILL_W10_Butler内务整理.md：注册 H21 任务入目录，每10轮触发 discover_homepage_new.py 扫描, - 更新 SKILL_W10i_标签分类增补.md：新增「严禁在正文插入tags行」规范节（含验证脚本）, - 更新 SKILL_W2_Butler原子行动目录.md：重构为 WU 批量模式（100WU/轮），新增 expand-content/premium-upgrade/fix-citation 动作，重组动作分组, - 更新 SKILL_W5_Butler反思与自改.md：新增"E.队列候选健康"检查步骤（expand/upgrade 候选池扫描脚本，确保队列≥30+10候选）


## [1797c42313e6] (2026-04-25 16:59)
**R5042→5049：housekeeping×7轮 + 假阳性标记×11组 + REDIRECT冯唐论将——识将知人之道**

Files: butler:, - R5042-5048 actions.jsonl 追加7条记录, - round_counter.txt 更新至 5049, - housekeeping_queue.md：标记假阳性11组（推恩令/宋襄公/周公/七国之乱/王温舒/吴楚七国/赵武灵王/田氏代齐/冯唐论将组）, - citation_issues.jsonl 新增（check_citations 1027条记录）, wiki页面:, - 冯唐论将——识将知人之道 → REDIRECT 冯唐论将, - 穰侯魏冉与秦国外戚政治 更新


## [3ea8851fe2e2] (2026-04-25 16:41)
**R5016→5041：add-pn-sourcing ×26页，find_unsourced队列清零**

Files: wiki/logs/butler:, - queue.md 简化重置（用户操作）, - R5016-5041：为以下26页新增 sources+pn 字段：, 蔡昭侯/褚先生/赵始成/赵成侯/赵肃侯/越王句践/越石父/辕固生/郁成王, 郑国渠/郑安平/郑成公/郑文公/郑昭君/郑简公/郑缪公/釐负羁/阳文君, 雕渠难/韩公叔/韩千秋/韩景侯/韩武子/鲁谒居/齐中御府长信/齐桓侯, wiki/public:, - 26页 pn/sources 字段更新，find_unsourced 队列清零


## [51e6913f6eb2] (2026-04-25 16:28)
**R4999→5015：add-pn-sourcing ×13页 + 新增 recent.html/sqlite**

Files: wiki/logs/butler:, - R4999-5015：为曹丘生/曹伯阳/曹共公/曹叔振铎/李太后/梁共王/梁平王/梁怀王/楚考烈王/燕文侯/燕王喜/王先生/王子城父/直不疑/秦灵公/繇君丑/绮里季 新增 sources+pn, wiki/public:, - 新增 recent.html（最近更新页面展示）+ recent.sqlite3 + sql vendor, - 17页 pn/sources 字段更新


## [17d72b5c1bdc] (2026-04-25 16:08)
**R4995→R4998：add-pn-sourcing ×3 + queue清理**

Files: wiki/logs/butler:, - 标记5条cite-doc-report假阳性（秦始皇/韩信/张良/司马迁/孔子页面均已有[^life]）, - R4996-R4998：为晋穆侯/晋鄂侯/曲沃庄伯新增sources+pn字段, wiki/public/pages:, - 晋穆侯: sources=[晋世家] pn=(039-4), - 晋鄂侯: sources=[晋世家] pn=(039-14), - 曲沃庄伯: sources=[卫康叔世家,晋世家,楚世家] pn=(037-12)(039-12)(039-14)(039-15)(040-13)


## [ce28f542b77e] (2026-04-25 15:56)
**新增 wiki_size_drops 分析 + fix_citation_blocks 脚本 + 前端文档更新**

Files: labs:, - 新增 wiki_size_drops.tsv：451条页面体积骤降记录（REDIRECT合并导致），含前后摘要和版本对比, scripts:, - 新增 fix_citation_blocks.py：修复引文块两类格式问题（blockquote 空行 + PN 前缀补全）, wiki/doc/frontend.md:, - 更新 插件表格：补充 pn-citation / backlinks / place-map 三个插件的 hook 说明, - 新增 Special 页路由、footnote 插件、core.registerSpecialPage() API 文档, wiki/logs/recent:


## [3bc24baa5291] (2026-04-25 15:51)
**R4950后续：add-event-timeline补录修订 + 76个wiki页面内容更新**

Files: wiki/public/pages（76页）:, - 更新 三晋/上官大夫/上官桀/东周/东囿公/东海王摇等人物页（生平大事节）, - 新增 京（郑地）、汉孝景帝、魏（含子条目）等页面, - 更新 多页 [^life] 脚注引用（生卒年推断）, wiki/public/history（32条）:, - 补录 add-event-timeline revision 记录（enrich_timeline.py 修复后回填）, wiki/public:, - 更新 pages.json：9384页，知识量 284042


## [27017de4db3e] (2026-04-25 15:49)
**Butler 改为永续 loop agent：新增 /butler skill，W0 明确循环语义与暂停条件**

Files: .claude/skills:, - 新增 .claude/skills/butler/SKILL.md：项目级 /butler 调用入口，定义授权声明、启动流程、每轮输出格式, skills:, - 更新 SKILL_W0_Butler总则：§一 新增"永续 Agent，不是单次命令"段落, - 更新 SKILL_W0_Butler总则：§六 重命名为"永续 Loop 生命周期"，步骤10加"↩ 立即进入下一轮"，新增暂停条件表（4种停止场景）


## [a28c4d478332] (2026-04-25 15:39)
**重构 labs/map：拆分 CHGIS 与地图集预处理为独立子目录**

Files: labs/map:, - 新增 README.md：说明 chgis/ 和 atlas_preprocess/ 两个子项目, - 新增 chgis/ 目录：迁入 shiji_chgis.py、shiji_chgis.png、CHGIS V6 数据文件及 coords_cache.json, - 删除 labs/map/ 根目录下的旧版 coords_cache.json、shiji_chgis.* 和 data/ 文件（已迁入 chgis/）, - 新增 atlas_preprocess/ 目录：《中国历史地图集》扫描图预处理脚本套件（8个脚本 + README）, scripts:, - 新增 add_place_coords.py：批量为 wiki 地名/邦国页面写入 CHGIS 坐标，优先本地 DBF，回落 TGAZ API


## [e77e41cf1bdb] (2026-04-25 15:38)
**新增 footnote 插件 + 重构 Special 页路由系统**

Files: wiki/public/plugins/footnote:, - 新增 index.js：脚注插件，受 Settings 控制，回跳符号改为 ↑, - 新增 markdown-it-footnote.js：本地 UMD 文件（脱离 CDN 依赖）, wiki/public/js:, - 更新 core.js：新增 core.specialPages 和 core.registerSpecialPage() API, - 更新 router.js：新增 Special:Recent 路由；页内锚点（脚注）拦截滚动逻辑，补偿 topnav 高度, - 更新 renderer.js：首页/翻页链接改用 Special:Recent, - 更新 special.js：SPECIAL_PAGES 统一加 label 字段；Special:All 自动从 SPECIAL_PAGES + core.specialPages 发现；getPluginDefs() 每次强制刷新


## [8a22225875d5] (2026-04-25 15:37)
**新增W10子SKILL体系：H2-H20各任务类型独立规范文件（17个），重写W10为质量迭代主循环**

Files: skills:, - 重写 SKILL_W10_Butler内务整理：从执行文档改为总调度循环，含6项健康度指标、H1-H20索引表、10轮迭代节奏、队列兜底策略, - 新增 SKILL_W10b_消歧义页改造（H16）：建新页→改原页→更新反向链接三步流程，含京（郑地）实例, - 新增 SKILL_W10c_词汇链接化（H2）：discover_kg.py，仅链首次出现, - 新增 SKILL_W10d_重定向页管理（H3）：reflection_scan.py --aspect alias, - 新增 SKILL_W10e_原文溯源增补（H4）：find_unsourced.py，置信度≥0.8阈值, - 新增 SKILL_W10f_断链新建条目（H5）：≥3页引用才建条目, - 新增 SKILL_W10g_随机页面优化（H6）：shuf抽5页，只诊断不执行


## [6dad6be69383] (2026-04-25 13:46)
**重构Butler自学习体系：新增W13/W14，扩展W10内务类型至H20，重写W0永续进化闭环**

Files: skills/W0:, - 重写进化闭环图（单线→多路反馈，含三队列输入、W5/W9/W11/W13/W14反馈路径）, - 新增§五"学习记忆体系"（wiki/memory写入时机、老化规则）, - 新增§七"健康指标"（8项可测量指标，连续恶化触发W5强制分析）, - 生命周期补入周期任务（round%10扫描/round%17 commit/round%20反思）, - 状态文件布局补全 insight_queue、sentence_index/、coverage_map/、health_report.jsonl, - Skill分工表新增"反馈输出给"列, skills/W1:


## [aa18c45aea18] (2026-04-25 12:53)
**R2500→2533 add-event-timeline × 34轮（卫青/梁孝王/陈馀/窦婴/李广等29页添加生平大事）**

Files: wiki/public:, - 29 个人物页添加生平大事区（卫青21条/陈馀12条/梁孝王15条/李广13条/窦婴13条/田横9条等）, - K: 279,219 → 279,109, wiki/logs/butler:, - 新增 34 条 actions.jsonl 记录, - round_counter: 2499 → 2533


## [8f043d750d89] (2026-04-25 12:52)
**R2466→2499 add-event-timeline × 34轮（尧/商鞅/袁盎/姬旦/公孙弘/黄歇等28页成功添加生平大事）**

Files: wiki/public:, - 28 个人物页添加生平大事区（含尧19条/商鞅15条/袁盎15条/公孙弘13条/黄歇14条/韩安国10条/姬旦10条/二世皇帝12条等）, - K: 279,337 → 279,219, wiki/logs/butler:, - 新增 34 条 actions.jsonl 记录, - round_counter: 2465 → 2499


## [16ce6d6a7bda] (2026-04-25 12:51)
**R2436→2465 add-event-timeline × 30轮（英布/曹参/周勃/白起/周亚夫等15页成功添加生平大事）**

Files: wiki/public:, - 15 个人物页添加生平大事区：英布/曹参/周勃/周亚夫/白起/蒙恬/章邯/灌婴/夏侯婴/樊哙/彭越/王贲/项庄/郦食其/季布, - 更新 pages.json 与知识量快照, - K: 279,392 → 279,337（质量分重算）, wiki/logs/butler:, - 新增 30 条 actions.jsonl 记录, - round_counter: 2435 → 2465


## [c89d701e11f9] (2026-04-25 12:49)
**R2419→2435 add-event-timeline × 17轮（管叔/田儋/王翳/李少君/齐顷公等5页成功添加生平大事）**

Files: wiki/public:, - 5 个人物页添加生平大事区：管叔/田儋/王翳/李少君/齐顷公, - 更新 pages.json 与知识量快照, - K: 279,400 → 279,392（微调）, wiki/logs/butler:, - 新增 17 条 actions.jsonl 记录, - round_counter: 2418 → 2435


## [3e587249c506] (2026-04-25 12:40)
**R1942→2418 person/event页批量丰富476轮×17轮清账（K: 279,029→279,400，+371）**

Files: wiki/public:, - 丰富 526 个页面（person/event/place/concept 等类型）, - 更新 recent.json（最近变更列表）, - 知识量 K: 279,029 → 279,400（+371）, - 链接命中率: 98.9%，总页数: 8,846, wiki/logs/butler:, - 新增 455 条 actions.jsonl 记录, - round_counter: 1942 → 2418


## [d6b17310ee17] (2026-04-24 21:07)
**写入append-only原则至CLAUDE.md/W0/W2**

Files: CLAUDE.md:, - 新增 §3「严禁替换已有内容（Append-Only原则）」, - 明确规则：节/字段不存在才追加，已存在则跳过不覆盖, - 记录2026-04-24血泪教训（136页史记引文节被误替换）, skills:, - SKILL_W0 不变量第6条：只追加不替换，去重是后续工序, - SKILL_W2 永远禁止列表：新增替换/覆盖既有section条目


## [51df695b7ab0] (2026-04-24 19:17)
**新建20国诸侯世系表，K=266946，links=98.6%**

Files: wiki/pages:, - 新建 晋成侯/晋孝侯/晋穆侯等 21 个晋国早期君主页（butler R1768积压）, - 更新 周/秦/楚/齐/晋/鲁/燕/宋/卫/陈/蔡/郑/曹/赵/魏/韩/吴/越/汉/商 20国页, 各国新增「历代君主」表格（序号·君主链接·在位始终·年数）, wiki/data:, - pages.json 更新（8638页，13503别名）, - knowledge_latest.json / knowledge_timeline.jsonl 更新（K=266946）, - recent.json 更新


## [eb0bc2d3113e] (2026-04-24 18:20)
**R1702-R1717 butler：新建13页（人物）+ 别名补全 + K=261854 links=98.5%**

Files: wiki/public/pages:, - 新增 孔氏（西汉南阳大铁商，129章）, - 新增 常頞（秦将，开辟五尺道，116章）, - 新增 宋留（陈胜部将，降秦被车裂，048章）, - 新增 头兰（西南夷首领，阻滇道被诛，116章）, - 新增 无是公（司马相如大赋虚构人物，117章）, - 新增 出子（先秦秦君，五岁即位六年被弑，005章）, - 新增 蜚廉（殷末秦祖，善走，秦赵共祖，005章）


## [d98e02c01051] (2026-04-24 18:14)
**R1684-R1701 butler：新建20页（人物）+ K=261229 links=98.5%↑**

Files: wiki/public/pages:, - 新增 文君（卓文君，司马相如之妻，117章）, - 新增 开章（淮南王谋反关键人物，118章）, - 新增 无采（衡山王刘赐之女，118章）, - 新增 鲁谒居（张汤宠吏，张汤为其摩足，122章）, - 新增 狄山（博士，守边被匈奴斩首，122章）, - 新增 昆莫（乌孙王，神话身世，与汉结盟，123章）, - 新增 岑娶（昆莫之孙，纳汉翁主，123章）


## [d07c4487b290] (2026-04-24 18:07)
**R1667-R1683 butler：新建14页（人物）+ K=260193 links=98.4%**

Files: wiki/public/pages:, - 新增 嬓（战国田单列传背景人物，082章）, - 新增 张尚（西汉楚相，七国之乱死节，050章）, - 新增 宦者平（西汉宦官，向仓公学脉，105章）, - 新增 徐甲（西汉宦官，使齐议联姻，052章）, - 新增 刘志（齐悼惠王子，安都侯→济北王，052章）, - 新增 李太后（西汉梁共王之母，罍樽之争，058章）, - 新增 任王后（西汉梁平王王后，058章）


## [640fb7eea12a] (2026-04-24 17:58)
**R1650-R1666 butler：新建9页（人物）+ W11类型审计 + K=259464 links=98.4%**

Files: wiki/public/pages:, - 新增 常山宪王（汉景帝子刘舜，059章）, - 新增 少姬（管仲之爱妾，062章）, - 新增 李宗（老子之子，魏将封段干，063章）, - 新增 李假（老子后裔，仕汉文帝，063章）, - 新增 田豹（齐国田氏成员，064章）, - 新增 魏相田文（魏武侯相，与吴起竞相，065章）, - 新增 郑硃（平原君使楚随行，076章）


## [c1acf7a41275] (2026-04-24 17:49)
**R1633-R1649 butler：新建16页（人物）+ K=258998 links=98.4%**

Files: wiki/pages:, - 新建 张子卿（吕后宠信大谒者，田生游说对象）, - 新建 定国（燕王，乱伦被诛，燕国除为郡）, - 新建 郢人（揭发燕王定国乱伦）, - 新建 刘肥（西汉齐悼惠王，高祖长庶子）, - 新建 鄂君（关内侯，为萧何辩功获封安平侯）, - 新建 盖公（胶西黄老学者，曹参之师）, - 新建 郑穆公（春秋郑君，郑灵公之父）


## [38e637b75f3a] (2026-04-24 17:42)
**R1616-R1632 butler：新建14页（人物）+ 别名补全 + K=258417 links=98.4%**

Files: wiki/pages:, - 新建 齐中御府长信（仓公医案患者，热病气）, - 新建 邢说（楚汉战争楚将，靳歙击破）, - 新建 目夷（春秋宋大夫，字子鱼，宋襄之仁典故）, - 新建 华督（春秋宋太宰，弑殇公）, - 新建 子韦（春秋宋国星官，荧惑守心典故）, - 新建 庄生（战国楚国隐士，朱公救子故事）, - 新建 王偃（战国宋国末君宋康王）


## [63c115b27569] (2026-04-24 17:33)
**R1599-R1615 butler：新建17页（人物）+ 别名补全 + K=257800 links=98.3%**

Files: wiki/pages:, - 新建 虮虱（战国韩太子之争失败者，在楚为质）, - 新建 韩景侯（战国韩君，名虔，伐郑取雍丘）, - 新建 阳生（春秋齐悼公，田乞所立，后被鲍牧弑）, - 新建 韩武子（春秋晋国大夫，韩氏受封始祖）, - 新建 韩列侯（战国韩君，聂政刺侠累时期）, - 新建 陈宣公（春秋陈国君主）, - 新建 陈哀公（春秋陈国君主，司徒招弑之）


## [11542928dd4b] (2026-04-24 17:27)
**R1582-R1598 butler：新建11页（人物）+ K=257126 links=98.3%**

Files: wiki/pages:, - 新建 硃英（春申君食客，预警李园之祸）, - 新建 王齮（战国秦将，围邯郸使子楚逃归）, - 新建 田市（秦末齐王，被项羽徙封后遭田荣杀）, - 新建 田角（秦末齐相，田假属下，逃赵）, - 新建 田间（秦末齐将，田假属下，逃赵）, - 新建 项冠（楚汉战争楚将，被灌婴靳歙击破）, - 新建 孟舒（西汉云中守，长者典范）


## [359ff7fc6a5d] (2026-04-24 17:20)
**R1565-R1581 butler：新建9页（人物）+ W11审计通过 + K=256526 links=98.3%**

Files: wiki/pages:, - 新建 霍嬗（冠军侯，霍去病之子）, - 新建 籍福（武安侯田蚡亲信，调停人）, - 新建 李冰（战国蜀郡守，都江堰建造者）, - 新建 新垣平（汉文帝时方士，夷三族）, - 新建 许广汉（汉宣帝岳父，平恩侯）, - 新建 董忠（汉宣帝高昌侯，揭发霍禹谋反）, - 新建 楚考烈王（战国楚王，春申君之主）


## [9f03d3067922] (2026-04-24 17:12)
**R1548-R1564 butler：新建17页 + 多处别名补全 + K=256036 links=98.3%**

Files: wiki/pages:, - 新建 燕文侯（苏秦在此获资助出使六国）, - 新建 靳尚（楚怀王佞臣，受贿释放张仪）, - 新建 王龁（白起后继续围邯郸的秦将）, - 新建 李园（伏死士杀春申君，楚幽王父）, - 新建 王蠋（齐国义士，忠臣不事二君殉节）, - 新建 郑安平（范睢举荐后率军降赵）, - 新建 毛公（赵国处士，劝信陵君回魏破秦）


## [d3ebc53437c3] (2026-04-24 17:04)
**R1531-R1547 butler：新建17页 + 多处别名补全 + K=255401 links=98.3%**

Files: wiki/pages:, - 新建 卫平（宋元王时卜者）、宋元王（龟策列传）, - 新建 季平子（鲁国三桓，驱逐鲁昭公）、姬哙（燕王禅位子之引发大乱）, - 新建 陈桓公（春秋陈国君主）、郑文公（春秋郑国君主，烛之武时期）, - 新建 毋恤（即赵襄子，三家分晋奠基者）、毕万（魏国祖先，晋大夫）, - 新建 田臧（陈胜义军将领，杀吴广夺军权）, - 新建 越石父（晏婴知己，管晏列传）, - 新建 赵良（秦国隐士，苦谏商鞅归退）


## [c7b299db9cf8] (2026-04-24 16:56)
**R1514-R1530 butler：新建13页 + W11修复127事件页frontmatter + K=254805**

Files: wiki/pages:, - 新建 韩辽、乌骓（匈奴使节；项羽爱马）, - 新建 韩公叔（战国韩大臣）、丁义（宣曲侯功臣）, - 新建 韩千秋（南越校尉）、尼谿参（朝鲜尼谿相，杀右渠降汉）, - 新建 辕固生（儒林齐诗博士）、石奢（循吏楚昭王相）、李离（循吏晋文公理官）, - 新建 孔甲（夏代君主）、计然（范蠡之师经济思想家）, - 新建 史厌（周国策士）、赵歇（秦末赵王）, - 更新 秦始皇（补别名秦始皇帝）


## [06043bfa7bab] (2026-04-24 16:46)
**R1497-R1513 butler：新建17页（人物/概念）+ K=254104 links=98.2%**

Files: wiki/pages:, - 新建 赵歇（秦末赵王，张耳陈馀拥立，被韩信所俘）, - 新建 江充（汉武帝时酷吏，以巫蛊之祸陷害太子刘据）, - 新建 史厌（战国周国策士，劝周君以离间术阻秦借道伐韩）, - 新建 且居、雕渠难（汉文帝时匈奴使节）, - 新建 卫山（汉使谕降朝鲜，和谈破裂被汉武帝处死）, - 新建 司马安、吕台、卫成公（人物补全）, - 更新 刘如意（补别名赵如意）


## [02e1b11fa827] (2026-04-24 16:32)
**新增 section_pn_index：各章节小节首段 PN 索引，并更新 sections_data**

Files: data:, - 新增 section_pn_index.json：各章节各小节标题 → 首段 PN 的映射（2778行）, kg/structure/data:, - 更新 sections_data.json：各节新增 anchor 字段（首段 PN），标题去除实体标注符号, scripts:, - 新增 build_section_pn_index.py：从 tagged.md 提取各小节首段 PN 的构建脚本, wiki/scripts:, - 新增 add_section_pn_links.py：为 wiki 页面添加 section-PN 跳转链接的脚本


## [57b03998928f] (2026-04-24 16:30)
**001五帝本纪：删除2处多余的 ::: 分隔符**

Files: chapter_md:, - 删除 [19] 段后的 ::: 分节符, - 删除 [20.3] 段后的 ::: 分节符, docs/chapters:, - 同步更新 HTML：删除对应的 <div class="note-box"> 开闭标签


## [991b20a0ccc0] (2026-04-24 16:29)
**删除 wiki revisions 数据及相关脚本（迁移/废弃）**

Files: data/wiki/revisions:, - 删除 25个页面的编辑历史 .jsonl 文件（黄帝、孔子、刘邦、周文王等）, scripts:, - 删除 wiki_revisions.py：revision 数据管理脚本, - 删除 wiki_init_revisions.py：revision 初始化脚本, - 删除 build_wiki_history.py：wiki 历史构建脚本, - 删除 wiki_edit.py：wiki 编辑辅助脚本


## [04abf91633ae] (2026-04-24 16:28)
**新增 labs/db-in-browser：浏览器端 SQLite 数据查询实验原型**

Files: labs/db-in-browser:, - 新增 README.md：实验说明文档, - 新增 db/build.py：构建 SQLite 数据库脚本, - 新增 db/shiji.sqlite3：史记数据库文件, - 新增 public/index.html：浏览器端查询界面（sql.js）, - 新增 public/db-config.json：数据库配置, - 新增 public/shiji.sqlite3：前端用数据库文件, - 新增 public/vendor/：sql.js + WebAssembly 依赖


## [53046e3d4aa3] (2026-04-24 14:12)
**R1140-R1156 butler：新建16页（地理/人物/邦国/redirect）+ K=128132**

Files: wiki/pages 新增地理(place):, - 方与（楚汉沛地，曹参/周勃征战）, - 柯（管仲柯地守信典故）, - 偃→主父偃（redirect）, - 河上（黄河岸边，穰苴御晋燕）, - 蕲（陈胜首攻目标，秦末起义序幕）, - 蒲（卫国城邑，孔子过蒲）, - 辽东（秦长城东端，蒙恬所至）


## [c5e4b5d03058] (2026-04-24 14:09)
**新增韵文导入脚本，build_registry 支持 essay_type 字段**

Files: wiki/scripts:, - 新增 import_yunwen.py：从 data/yunwen.json 批量导入139篇韵文（赞/诗歌/赋）, · 自动剥离标注符号、提取 PN、处理重复标题（一/二）, · 通过 add_page.py 写入，保留修订历史, - 更新 build_registry.py：将 essay_type 字段纳入 pages.json, · 前端 Special:AllPages 散文类型分面因此可展示 赞(123)/诗歌(11)/赋(5) 等子类


## [8d2bbfc55d7e] (2026-04-24 14:05)
**R1135-R1139 butler：新建5页（地理/概念）+ K=127517**

Files: wiki/pages 新增:, - 明堂（concept，天子礼制建筑，汉武帝封禅）, - 河西（concept，吴起守/商鞅收，秦魏争夺要地）, - 新城（place，白起初展军威，秦韩边境）, - 清河（place，汉代河北郡国，外戚相关）, wiki/data:, - 更新 knowledge_latest.json（K=127517，+129）, - 更新 actions.jsonl（R1135-R1139）


## [a86403fbfcd6] (2026-04-24 14:03)
**R1118-R1134 butler：新建18页（地理/邦国/人物）+ K=127388**

Files: wiki/pages 新增地理(place):, - 婴→夏侯婴（redirect）, - 上党（长平之战导火索，天下之脊）, - 九江（英布九江王，禹贡水系）, - 临晋（魏国黄河渡口，河西战略要地）, - 上谷（汉代北方边郡，抗匈奴前线）, - 睢阳（梁孝王都城，彭越游击/梁园文化）, - 甄（齐国城邑，穰苴阿甄执法）


## [8ca2e387a932] (2026-04-24 13:57)
**R1089-R1117 butler：新建27页（地理/人物/概念/消歧）+ K=126792**

Files: wiki/pages 新增地理(place):, - 陶（定陶，范蠡陶朱公/穰侯封陶）, - 陇西（李广故乡，秦汉西北边郡）, - 鄢（白起攻鄢郢）, - 阿（齐国城邑，穰苴执法/孙膑用兵）, - 观津（赵国城邑，乐毅伐齐/窦婴相关）, - 河外（魏国黄河以南领土，合纵连横概念）, - 武遂（韩国城邑，甘茂伐韩）


## [5e182643fdc3] (2026-04-24 13:55)
**调整 wiki 导航栏与首页搜索框布局**

Files: wiki/public/css:, - 新增 .topnav-inner（max-width:960px 居中容器），topnav 内容与正文左边对齐, - 首页隐藏 topnav 小搜索框（body.is-home .topnav-search { display:none }）, - 删除 .topnav .spacer-sm（已无用）, - 首页大搜索框缩小：padding 1em→0.55em，font-size 1.4em→1.1em, wiki/public/index.html:, - topnav 内容包入 .topnav-inner div, - 小搜索框移至 brand 右侧（与正文左对齐）


## [7cf5fd2f68ac] (2026-04-24 13:44)
**R1072-R1088 butler：新建12页（地理/州郡/封国）+ K=122992**

Files: wiki/pages:, - 新增 曲沃（place，曲沃之乱，晋国旁支代翼）, - 新增 栎阳（place，秦献公迁都，商鞅变法据点）, - 新增 沙丘（place，赵武灵王/秦始皇崩亡地）, - 新增 番禺（place，南越国都城，赵佗建国）, - 新增 濮阳（place，卫国都城帝丘，荆轲/汲黯）, - 新增 甘泉（place，汉武帝行宫，泰一祠，蒙恬直道）, - 新增 蔡（state，春秋蔡国，管蔡世家）


## [4d4245c9860d] (2026-04-24 13:37)
**将 recent 归档路径从 wiki/public/log/ 迁移至 wiki/logs/recent/**

Files: wiki/scripts/butler/:, - 更新 record_revision.py：LOG_DIR 改为 ROOT/'wiki/logs/recent'，更新注释和 print 输出, - 更新 migrate_recent_window.py：LOG_DIR 同步修改，更新 docstring 和 print 输出, wiki/logs/recent/:, - 迁移 12 个归档文件从 wiki/public/log/ 至 wiki/logs/recent/（git rename）, wiki/doc/:, - 更新 recent-log.md：文件位置表和归档路径描述同步修正


## [c1cebfbae37d] (2026-04-24 13:30)
**R998-R1071 butler：新建45页（地理/人物/概念）+ K=122344**

Files: wiki/public/pages:, - 新增地理页：河/江/淮/海/山川/东海/东国/山东/河南/雍/沛/丰/砀/晋阳/云中/常山, - 新增地理页：蜀/巴/巴蜀/郢/宛/三秦/武关/下邳/上郡/淮南/淮阳/城阳/临济/莒/虞, - 新增国/朝：夏/宋/越/商→殷/唐→尧, - 新增人物：鲧/启/益（伯益）, - 新增概念：中国/天下/京师/山川/东国, - 新增消歧：丰/吕, - 新增redirect：纣→商纣王/北平康侯→张苍/王子城父(stub)


## [e60a3c9ed9b9] (2026-04-24 13:28)
**优化 wiki 首页加载速度：gzip 传输 + 去除冗余字段 + 插件并行加载**

Files: wiki/server:, - 新增 serve.py gzip 动态压缩（对所有 .json 请求，按 Accept-Encoding 判断）, pages.json 传输量 2.6 MB → 238 KB（降 91%）, wiki/scripts:, - 删除 build_registry.py 中 _score_parts 字段输出（仅构建时使用，不应进 pages.json）, pages.json 文件体积 2.61 MB → 1.96 MB（降 25%）, - 重新生成 pages.json, wiki/public/js:


## [ab4f40d2f50a] (2026-04-24 13:14)
**重构 recent.json 为滚动窗口设计，确保前端始终可显示 500 条修订记录**

Files: wiki/scripts/butler/:, - 更新 record_revision.py：WINDOW_SIZE=600，ARCHIVE_BATCH=100；, recent.json 保持最近 600 条滚动窗口，超限时归档最旧 100 条至 log/, - 新增 migrate_recent_window.py：一次性迁移脚本，, 将历史分散的归档文件合并重整为新格式（支持 --run 执行）, wiki/public/:, - 迁移 recent.json：1627 条历史记录重整，滚动窗口 600 条，rotations=12, wiki/doc/:


## [d6ec6478d501] (2026-04-24 13:11)
**修复AllPages翻页404 + H4溯源增补49页 + 知识量K=120915**

Files: wiki/public/js:, - 修复 router.js：Special:AllPages?page=N 翻页链接路由匹配失败导致404, wiki/public/pages:, - 新增/更新多个历史人物页（含溯源增补 H4 批次）, wiki/public/history:, - 新增 50+ 个页面的 history 快照, wiki/public/data:, - 更新 knowledge_latest.json：K=120915，featured=1105，links=91.7%


## [c2faf2245fd5] (2026-04-24 11:57)
**迁移 wiki Butler 日志路径：logs/wiki_butler → wiki/logs/butler，新增 memory 系统和 wiki/doc 文档**

Files: 日志迁移:, - 删除旧目录 logs/wiki_butler/（含 actions/failures/queue/reflections/schema_patterns 等全部文件）, - 新建 wiki/logs/butler/（内容完全同步）, - 新建 wiki/memory/（MEMORY.md 索引 + rules/rule_001.md 首条规则：pn 与 event_ids 独立）, 脚本/引用更新（27个文件）:, - 更新 wiki/scripts/butler/ 下所有脚本路径引用, - 更新 wiki/server/serve.py、want.js 路径引用, - 更新 scripts/bot_lint_agent.py、verify_quotes_agent.py、check_citations.py


## [428538ea0f69] (2026-04-24 11:36)
**R951 H4溯源增补×8（最终批次，H4池清零）+ 提交**

Files: wiki/public/pages:, - 溯源增补 伯夷叔齐→[周本纪,孔子世家,伯夷列传], - 溯源增补 司马迁→[秦始皇本纪,平津侯主父列传], - 溯源增补 审食其→[项羽本纪,高祖本纪,吕太后本纪], - 溯源增补 春申君→[楚世家,赵世家,陈涉世家], - 溯源增补 秦始皇→[秦本纪,秦始皇本纪,项羽本纪,高祖本纪], - 溯源增补 秦昭王→[周本纪,秦始皇本纪,燕召公世家,陈杞世家,楚世家], - 溯源增补 秦灭六国→[项羽本纪,历书,匈奴列传]


## [6e8bfbb094e3] (2026-04-24 11:31)
**R950 H4溯源增补×3 + 定期提交（R950=950%5==0）**

Files: wiki/public/pages:, - 溯源增补 齐襄王→[孟子荀卿列传,孟尝君列传,穰侯列传,范睢蔡泽列传], - 溯源增补 齐釐公→[匈奴列传,郑世家], - 溯源增补 齐顷公→[晋世家,鲁周公世家,齐太公世家], logs/wiki_butler:, - 轮次计数器: 950, - 队列标记 3 项完成（H4池接近耗尽，共找到11条）


## [c28fa55a124d] (2026-04-24 11:30)
**R948-949 H4溯源增补×14 + 早期提交（39文件变更）**

Files: wiki/public/pages:, - 溯源增补 鲁桓公→[鲁周公世家,齐太公世家]、鲁申公→[儒林列传,魏其武安侯列传], - 溯源增补 鲁隐公→[周本纪,燕召公世家,管蔡世家,齐太公世家], - 溯源增补 鲍叔牙→[楚世家,管晏列传,齐太公世家]、鸡鸣狗盗→[孟尝君列传], - 溯源增补 齐威王→[晋世家,楚世家,燕召公世家,越王句践世家,齐太公世家], - 溯源增补 齐宣王→[燕召公世家,田敬仲完世家,魏世家], - 溯源增补 齐庄公→[晋世家,田敬仲完世家,齐太公世家], - 溯源增补 齐悼惠王→[吕太后本纪,高祖本纪]、齐惠公→[鲁周公世家]


## [55c271d41362] (2026-04-24 11:28)
**R946-947 H4溯源增补×14 + 早期提交（38文件变更）**

Files: wiki/public/pages:, - 溯源增补 魏其侯→[外戚世家,孝景本纪,梁孝王世家,魏其武安侯列传], - 溯源增补 魏安釐王→[高祖本纪,魏公子列传]、魏惠王→[楚世家,秦本纪,赵世家], - 溯源增补 魏成子→[魏世家]、魏文侯→[乐书,晋世家,楚世家,赵世家], - 溯源增补 魏武侯→[孙子吴起列传,晋世家,魏世家], - 溯源增补 魏襄王→[孟尝君列传,张仪列传,田敬仲完世家,苏秦列传], - 溯源增补 鲁元公主→[吕太后本纪,张耳陈馀列传,高祖本纪,齐悼惠王世家], - 溯源增补 鲁句践→[刺客列传]、鲁哀公→[吴太伯世家,孔子世家]


## [161f61f38fd8] (2026-04-24 11:25)
**R944-945 H4溯源增补×16 + 定期提交（R945=945%5==0）**

Files: wiki/public/pages:, - 溯源增补 陈厉公→[田敬仲完世家,陈杞世家,齐太公世家]、陈灵公→[陈杞世家], - 溯源增补 陈皇后→[外戚世家,酷吏列传], - 溯源增补 霍去病→[佞幸列传,卫将军骠骑列传,外戚世家,平津侯主父列传], - 溯源增补 韩哀侯→[刺客列传,晋世家,郑世家], - 溯源增补 韩安国→[万石张叔列传,吴王濞列传,梁孝王世家,魏其武安侯列传], - 溯源增补 韩宣子→[吴太伯世家,晋世家,楚世家,赵世家,郑世家]、韩宣王→[苏秦列传,赵世家], - 溯源增补 韩昭侯→[孟尝君列传,留侯世家,老子韩非列传,赵世家]


## [1019b0aa3263] (2026-04-24 11:23)
**R942-943 H4溯源增补×16 + 早期提交（41文件变更）**

Files: wiki/public/pages:, - 溯源增补 赵简子→[卫康叔世家,秦本纪,赵世家,鲁周公世家], - 溯源增补 赵肃侯→[燕召公世家,苏秦列传]、赵襄子→[晋世家,赵世家,魏世家], - 溯源增补 路博德→[匈奴列传,南越列传,卫将军骠骑列传], - 溯源增补 辕终古→[东越列传]、郑厉公→[郑世家], - 溯源增补 郑庄公→[周本纪,郑世家]、郑当时→[平准书,河渠书,魏其武安侯列传], - 溯源增补 郑武公→[老子韩非列传]、郦食其→[淮阴侯列传,留侯世家,高祖本纪], - 溯源增补 钩弋夫人→[外戚世家]、长安君→[秦始皇本纪,赵世家]


## [09195f2dabdd] (2026-04-24 11:21)
**R941 H4溯源增补×8 + 早期提交（35文件变更）**

Files: wiki/public/pages:, - 溯源增补 赵惠文王→[乐毅列传,平原君虞卿列传,廉颇蔺相如列传,魏公子列传], - 溯源增补 赵敬侯→[晋世家,魏世家]、赵文子→[吴太伯世家,晋世家], - 溯源增补 赵武灵王→[乐毅列传,匈奴列传], - 溯源增补 赵王刘遂→[楚元王世家]、赵王歇→[秦始皇本纪,项羽本纪,高祖本纪], - 溯源增补 赵王迁→[廉颇蔺相如列传,楚世家,燕召公世家,赵世家], - 溯源增补 赵破奴→[匈奴列传,卫将军骠骑列传], logs/wiki_butler:


## [c3f2ec33bfd3] (2026-04-24 11:20)
**R939-940 H4溯源增补×16 + 定期提交（R940=940%5==0）**

Files: wiki/public/pages:, - 溯源增补 老莱子→[仲尼弟子列传,老子韩非列传], - 溯源增补 芮良夫→[周本纪]、荣夷公→[周本纪], - 溯源增补 萧何第一→[萧相国世家]、落下闳→[历书,平津侯主父列传], - 溯源增补 董仲舒→[儒林列传,十二诸侯年表,平津侯主父列传], - 溯源增补 蔺相如→[廉颇蔺相如列传,赵世家]、薄太后→[外戚世家,孝文本纪,高祖本纪], - 溯源增补 虢石父→[周本纪]、衡山王→[孝文本纪,项羽本纪,高祖本纪], - 溯源增补 西乞术→[秦本纪]、西王母→[司马相如列传,大宛列传,赵世家]


## [6c0b7105e689] (2026-04-24 11:18)
**R937-938 H4溯源增补×16 + 早期提交（41文件变更）**

Files: wiki/public/pages:, - 溯源增补 秦孝公/庄襄王/惠王/文公/武王/献公/穆公/缪公（秦系8人）, - 溯源增补 秦舞阳→[刺客列传,匈奴列传], - 溯源增补 秦襄公→[六国年表,封禅书,晋世家,秦始皇本纪,秦本纪], - 溯源增补 程不识→[李将军列传,魏其武安侯列传], - 溯源增补 窦太后→[孝景本纪,孝武本纪,封禅书]、窦广国→[外戚世家,张丞相列传], - 溯源增补 籍少公→[游侠列传]、系雩浅→[匈奴列传]、老上单于→[匈奴列传,大宛列传], logs/wiki_butler:


## [78f055d6a79c] (2026-04-24 11:16)
**R936 H4溯源增补×11 + 早期提交（31文件变更）**

Files: wiki/public/pages:, - 溯源增补 申不害→[老子韩非列传,韩世家]、申不害相韩→[韩世家], - 溯源增补 申公巫臣→[吴太伯世家,晋世家], - 溯源增补 申包胥→[伍子胥列传,秦本纪,范睢蔡泽列传], - 溯源增补 申叔时→[楚世家,陈杞世家], - 溯源增补 申屠嘉→[孝景本纪,张丞相列传,袁盎晁错列传], - 溯源增补 白乙丙→[晋世家,秦本纪], - 溯源增补 百里奚→[孟子荀卿列传,晋世家,老子韩非列传,鲁仲连邹阳列传]


## [0f498f3e155c] (2026-04-24 11:15)
**R935 H4溯源增补×11 + 定期提交（R935=935%5==0）**

Files: wiki/public/pages:, - 溯源增补 燕太子丹→[楚世家,樗里子甘茂列传,燕召公世家,秦始皇本纪,魏世家], - 溯源增补 燕惠王→[乐毅列传]、燕易王→[苏秦列传], - 溯源增补 燕昭王→[燕召公世家,苏秦列传,赵世家]、燕王哙→[苏秦列传], - 溯源增补 王夫人→[外戚世家,孝武本纪,封禅书,楚世家,赵世家], - 溯源增补 王温舒→[万石张叔列传,东越列传,平准书,酷吏列传], - 溯源增补 王然于→[司马相如列传,西南夷列传], - 溯源增补 田不礼→[赵世家]、田子方→[儒林列传,魏世家]、田禄伯→[吴王濞列传]


## [9610f7a76518] (2026-04-24 11:13)
**R934 H4溯源增补×11 + 早期提交（31文件变更）**

Files: wiki/public/pages:, - 溯源增补 楚顷襄王→[春申君列传,楚世家], - 溯源增补 樊於期→[刺客列传,鲁仲连邹阳列传], - 溯源增补 樗里子→[楚世家,樗里子甘茂列传,魏世家], - 溯源增补 段干木→[儒林列传,魏世家], - 溯源增补 泾阳君→[田敬仲完世家,秦本纪,苏秦列传], - 溯源增补 浑邪王→[匈奴列传,卫将军骠骑列传,平准书], - 溯源增补 淮南厉王→[屈原贾生列传,淮南衡山列传,袁盎晁错列传,郦生陆贾列传,高祖本纪]


## [06cd4272a608] (2026-04-24 11:12)
**R933 H4溯源增补×11 + 早期提交（31文件变更）**

Files: wiki/public/pages:, - 溯源增补 楚平王→[吴太伯世家,宋微子世家,秦本纪,管蔡世家], - 溯源增补 楚庄王→[周本纪,秦本纪,鲁周公世家,齐太公世家], - 溯源增补 楚怀王→[秦本纪,项羽本纪,高祖本纪], - 溯源增补 楚悼王→[孙子吴起列传,范睢蔡泽列传], - 溯源增补 楚惠王→[管蔡世家,陈杞世家]、楚成王→[宋微子世家,鲁周公世家,齐太公世家], - 溯源增补 楚文王→[楚元王世家,管蔡世家], - 溯源增补 楚昭王→[吴太伯世家,秦本纪,管蔡世家]


## [524784778ff0] (2026-04-24 11:11)
**R932 H4溯源增补×11 + 早期提交（31文件变更）**

Files: wiki/public/pages:, - 溯源增补 李左车→[淮阴侯列传], - 溯源增补 李广利→[大宛列传,李将军列传], - 溯源增补 李延年→[乐书,外戚世家,孝武本纪,封禅书,平津侯主父列传], - 溯源增补 杨季主→[游侠列传]、柳下惠→[仲尼弟子列传,孔子世家], - 溯源增补 桑弘羊→[万石张叔列传,平准书,平津侯主父列传], - 溯源增补 桓将军→[吴王濞列传], - 溯源增补 梁孝王→[外戚世家,孝景本纪,绛侯周勃世家]


## [ae57e64c5706] (2026-04-24 11:09)
**R931 H4溯源增补×11 + 早期提交（32文件变更）**

Files: wiki/public/pages:, - 溯源增补 晋文公→[周本纪,秦本纪], - 溯源增补 晋景公→[晋世家,赵世家,郑世家,鲁周公世家,齐太公世家], - 溯源增补 晋武公→[晋世家]、晋灵公→[晋世家], - 溯源增补 晋献公→[三代世表,吴太伯世家,秦本纪,齐太公世家], - 溯源增补 晋襄公→[卫康叔世家,晋世家,秦本纪,赵世家,鲁周公世家], - 溯源增补 晋顷公→[伍子胥列传,赵世家,韩世家,魏世家], - 溯源增补 曹无伤→[项羽本纪,高祖本纪]、曼丘臣→[韩信卢绾列传,高祖本纪]


## [bc4881cb9f5a] (2026-04-24 11:08)
**R930 H4溯源增补×11 + 定期提交（R930=930%5==0）**

Files: wiki/public/pages:, - 溯源增补 慎夫人→[外戚世家,孝文本纪,袁盎晁错列传], - 溯源增补 戚夫人→[吕太后本纪,高祖本纪]、新垣衍→[鲁仲连邹阳列传], - 溯源增补 晋厉公→[秦本纪,管蔡世家,赵世家,郑世家], - 溯源增补 晋哀侯→[晋世家]、晋孝侯→[晋世家,楚世家], - 溯源增补 晋定公→[吴太伯世家,周本纪,秦本纪], - 溯源增补 晋平公→[乐书,吴太伯世家,秦本纪,鲁周公世家], - 溯源增补 晋悼公→[秦本纪,郑世家,鲁周公世家,齐太公世家]


## [d78bc7aa63c8] (2026-04-24 11:07)
**R929 H4溯源增补×12 + 早期提交（32文件变更）**

Files: wiki/public/pages:, - 溯源增补 宾须无→[楚世家]、屈侯鲋→[魏世家]、屠岸贾→[赵世家,韩世家], - 溯源增补 崇侯虎→[周本纪,殷本纪]、帝颛顼→[五帝本纪], - 溯源增补 平原君→[孝武本纪,封禅书,赵世家], - 溯源增补 庄青翟→[张丞相列传,魏其武安侯列传], - 溯源增补 张相如→[万石张叔列传,匈奴列传,孝文本纪,张释之冯唐列传], - 溯源增补 张辟彊→[吕太后本纪]、张释之→[太史公自序], - 溯源增补 弥子瑕→[佞幸列传,老子韩非列传]、徐夫人→[刺客列传]


## [61bf1eb6bca2] (2026-04-24 09:47)
**新增 SKILL_W10a 去重合并规范，更新 W10/W2/W3/W8**

Files: skills:, - 新增 SKILL_W10a_Butler去重合并.md：H1 融合操作8步规范（Union→反思→REDIRECT），, 含误判情形（系列页/人物子页）、每轮限制、REDIRECT 格式、脚本工具, - 更新 SKILL_W10_Butler内务整理.md：新增 H4 溯源增补任务类型；, H1 详细步骤迁移至 W10a；每 10 轮触发行动升级为3项, - 更新 SKILL_W2_Butler原子行动目录.md：新增 source-with-pn 原子动作, - 更新 SKILL_W3_Butler质量标准.md：v0.3 新增 source_match_rules, （min_name_chars: 3）及2条溯源红旗


## [c40a6f9e36f8] (2026-04-24 09:47)
**新增 SKILL_W12 语义查询与列表页规范**

Files: skills:, - 新增 SKILL_W12_语义查询与列表页.md：::: query 块语法、, 过滤参数（相等/数组包含/_min/_max范围）、显示模式（list/table）、, 可查询字段表、registry 扩展路径、技术实现说明


## [236510a4eff3] (2026-04-24 09:19)
**R910 P1 H1剩余冗余页×4合并完成 K=117582**

Files: wiki/pages:, - 汉初经济政策 → REDIRECT（文帝七步法/币制演变/历史意义并入规范页）, - 功臣世家的传代困境 → REDIRECT→功臣世家传代魔咒（内容已被涵盖）, - 庄子寓言说理完整方法论 → REDIRECT（预期效果层次表并入规范页）, - 豫让击衣、漆身吞炭 补充：众人/国士名言、刺客列传源、event_id, logs/wiki_butler:, - round_counter.txt → 910（每5轮定期commit）, - housekeeping_queue.md P1 H1全部标记完成


## [a12294e25525] (2026-04-24 09:16)
**R909早提交：P1 H1冗余页×12合并+假阳性×6标记+P0×3标记完成**

Files: wiki/pages:, - 赵高说李斯识别抵御 → REDIRECT（jaccard=0.62）, - 汉代削藩三路径 → REDIRECT（jaccard=0.58，核心洞察并入）, - 武王分封十弟权力结构设计 → REDIRECT（jaccard=0.61，处罚细节并入）, - 蔡仲改行复封六步制度 → REDIRECT（jaccard=0.56，流程图/再犯决策点并入）, - 周苛守荥阳死 → REDIRECT（jaccard=0.50，枞公/魏豹/招降条件并入）, - 朱家藏季布 → REDIRECT（jaccard=0.45，叙事段落并入）, - 尧命羲和制历 → REDIRECT（jaccard=0.33，event_id并入）


## [8c6dc4dbf6bb] (2026-04-24 01:17)
**R320 build_registry再修：slug(文件名)入alias_index，links率84.1%；新增泰山stub**

Files: wiki/scripts:, - build_registry.py: 同时索引 slug（文件名去.md）和 pid（frontmatter id）, - 效果：四战之地生存策略/存亡国之后裔等异名页面全部解析，links=84.1%, wiki/pages:, - 新增 泰山（五岳之首，封禅圣地，type=place）


## [c84b1989df5f] (2026-04-24 00:56)
**R300 build_registry修复：slug入alias_index，links率79.8%→82.8%，K=99019**

Files: wiki/scripts:, - build_registry.py: alias_index 新增 pid（页面slug），章节ID（如043_赵世家）现可被wikilink解析, - 效果：别名数 6062→6196，links率 79.8%→82.8%（+3%），K=99019, wiki/pages:, - R291-300 stubs: 婴齐/王稽/刘媪/子反/文姜/鲁昭公/田轸/刘建/伊即轩/祖伊（已在上轮提交）


## [31bd2ddc19bb] (2026-04-23 23:46)
**R196-200 stub×5（芒卯/燕后/刘太公/荣夷公/韩冯）K=76078**

Files: wiki/pages:, - 新增 芒卯.md（stub，R196，魏将，穰侯攻魏走芒卯）, - 新增 燕后.md（stub，R197，赵太后之女，嫁燕为后）, - 新增 刘太公.md（stub，R198，刘邦父，alias太上皇）, - 新增 荣夷公.md（stub，R199，周厉王宠臣，alias荣公）, - 新增 韩冯.md（stub，R200，韩国纵横家，与张仪并列）, logs/wiki_butler:, - actions.jsonl R196-200 新增5条记录


## [268542baf53a] (2026-04-23 23:43)
**R191-195 fix-broken-link×7 + stub×5（四贵消歧+高陵/弥子瑕/楼缓/吕礼）K=75677**

Files: wiki/pages:, - 修复 范睢说秦昭王三事 [[华阳]]×5→[[华阳君|华阳]]；[[泾阳]]×2→[[泾阳君|泾阳]]（R191）, - 新增 高陵君.md（stub，R192，秦昭王四贵，alias高陵）, - 新增 弥子瑕.md（stub，R193，卫国宠臣，alias弥子，韩非子说难例证）, - 新增 楼缓.md（stub，R194，赵/秦纵横家，虞卿辩论对手）, - 新增 吕礼.md（stub，R195，齐/秦纵横家，孟尝君信中提及）, logs/wiki_butler:, - actions.jsonl R191-195 新增5条记录


## [afea80c1941f] (2026-04-23 23:41)
**R186-190 fix-broken-link×25 + stub×3（单字消歧+庄青翟/公子比）K=75490**

Files: wiki/pages:, - 修复 皋陶谟.md [[禹]]×15 → [[大禹|禹]]（单字别名不注册）（R186）, - 修复 群臣奏请封王/汉武帝立三王册书 [[汤]]×10 → [[商汤|汤]]（R187）, - 修复 群臣奏请封王.md [[去病]]×5 → [[霍去病|去病]]（R188）, - 新增 庄青翟.md（stub，R189，汉武帝丞相，alias青翟）, - 新增 公子比.md（stub，R190，楚灵王弟，alias子比）, logs/wiki_butler:, - actions.jsonl R186-190 新增5条记录


## [5f672298dec5] (2026-04-23 23:38)
**R181-185 fix-broken-link×23 + stub×4（简称消歧+长安君/商汤/大禹/皋陶）K=75388**

Files: wiki/pages:, - 修复 韩安国谏梁王.md [[安国]]×9/[[诡]]×7/[[胜]]×7 简称消歧（R181）, - 新增 长安君.md（stub，R182，赵太后幼子，触龙说赵太后主角）, - 新增 商汤.md（stub，R183，殷商开国，aliases含汤/成汤/天乙）, - 新增 大禹.md（stub，R184，治水圣君，aliases含禹/帝禹/夏禹）, - 新增 皋陶.md（stub，R185，尧舜司法圣人，aliases含咎繇）, logs/wiki_butler:, - actions.jsonl R181-185 新增5条记录


## [4c11d8e6ab38] (2026-04-23 23:36)
**R176-180 fix-broken-link×18 + stub×1（单字简称消歧+商纣王）K=75199**

Files: wiki/pages:, - 新增 商纣王.md（stub，R179，殷末帝辛，aliases含纣/帝辛/纣王）, - 修复 韩信汉中对.md [[信]]×8→[[韩信|信]]；移除误标[[威王]]（R176）, - 修复 淳于髡讽谏齐威王.md [[髡]]×4→[[淳于髡|髡]]（R177）, - 修复 广武君献策.md [[信]]×5→[[韩信|信]]（R177）, - 修复 曹参论守法无为.md [[参]]×8→[[曹参|参]]（R178）, - 修复 祖伊告纣.md [[纣]]×9→[[商纣王|纣]]（R180）, logs/wiki_butler:


## [d499d1636b01] (2026-04-23 23:33)
**R171-175 fix-broken-link×12 + stub×1（[[孝公]][[简公]][[庄王]][[武公]]消歧+晋武公）K=72009**

Files: wiki/pages:, - 新增 晋武公.md（stub，R174，曲沃代翼后第一代晋侯）, - 修复 商鞅变法三辩/李斯谏逐客书/蔡泽说范睢/贾谊过秦论上/过秦论中 [[孝公]]×9 → [[秦孝公|孝公]]（R171）, - 修复 李斯上书言赵高.md [[简公]]×2 → [[齐简公|简公]]（R172）, - 修复 春申君说秦昭王.md [[庄王]] → [[楚庄王|庄王]]（R173）, - 修复 039_晋世家.md [[武公]] → [[晋武公|武公]]（R175）, logs/wiki_butler:, - actions.jsonl R171-175 新增5条记录


## [2db04edf51c0] (2026-04-23 23:25)
**R166-170 fix-broken-link×8 + stub×1（[[宣王]][[成王]][[威王]]消歧+韩宣王）K=66714**

Files: wiki/pages:, - 新增 韩宣王.md（stub，R167，苏秦合纵游说对象）, - 修复 伯阳甫论三川地震.md [[宣王]]×2 → [[周宣王|宣王]]（R166）, - 修复 苏秦说韩王合从.md [[宣王]]×2 → [[韩宣王|宣王]]（R168）, - 修复 周公摄政还政/娄敬谏都关中/群臣奏请封王/蔡泽说范睢功成身退 [[成王]]×5 → [[周成王|成王]]（R169）, - 修复 齐宣王.md [[威王]]×2 → [[齐威王|威王]]（R170）, logs/wiki_butler:, - actions.jsonl R166-170 新增5条记录


## [27ae5567ae38] (2026-04-23 23:22)
**R161-165 fix-broken-link×4 + stub×1（[[威王]][[襄王]]消歧+楚顷襄王）K=66424**

Files: wiki/pages:, - 新增 楚顷襄王.md（stub，R161，楚怀王之子熊横）, - 修复 楚臣以弋喻霸业.md [[襄王]]×2 → [[楚顷襄王|襄王]]（R162）, - 修复 邹忌以琴喻治国.md [[威王]]×3 → [[齐威王|威王]]（R163）, - 修复 淳于髡讽谏齐威王.md [[威王]]×3 → [[齐威王|威王]]（R164）, - 修复 苏秦说楚王合从.md [[威王]]×2 → [[楚威王|威王]]（R165）, logs/wiki_butler:, - actions.jsonl R161-165 新增5条记录


## [b47221238d55] (2026-04-23 23:01)
**R131-135 新增邦国页×2 + stub×3（楚/齐/雍王/刘舜/张楚楚隐王）K=63158**

Files: wiki/public/pages/:, - 新增 楚.md（type=state，邦国，P0用户请求）, - 新增 齐.md（type=state，邦国，P0用户请求）, - 新增 雍王.md（=章邯，79引用）, - 新增 刘舜.md（81引用）, - 新增 张楚楚隐王.md（=陈胜，71引用）, logs/wiki_butler/:, - actions.jsonl 追加 R131-135 行动记录


## [4267fca5d971] (2026-04-23 22:24)
**建立 Butler KB 目录规范：logs/wiki_butler/kb/ + W5/W7/W9/W11 写入规则**

Files: logs/wiki_butler/kb/:, - 新建 README.md：目录规范（位置/命名/写入规则/读取规范）, - 新建 w5_ops.md：操作知识库骨架（行动成功/失败/废弃路径）, - 新建 w7_citations.md：引文知识库骨架（真实直引/转述/章节可信度）, - 新建 w9_schemas.md：Schema知识库骨架（各类型页面定稿规则，含R121散文分段规则）, - 新建 w11_taxonomy.md：分类知识库骨架（类型判断规则，含R122批量修正记录）, skills/:, - W5/W7/W9/W11 各追加「KB 写入规则」章节（写什么/不写什么/格式/用途）


## [7cea37e04015] (2026-04-23 22:05)
**删除操作留日志：record_revision --action delete + W2 delete-page 动作**

Files: wiki/scripts/butler/record_revision.py:, - 新增 --action 参数（edit/delete，默认edit）, - delete 模式：在 history JSON 的修订条目加 action:delete 标记, - delete 模式：在 per-page JSON 根节点加 deleted:true / deleted_at 字段, - 调用方须在 git rm 之前调用，保留页面最终快照, skills/SKILL_W2_Butler原子行动目录.md:, - 新增 reclassify 动作（W11审计候选的分类修正）, - 新增 delete-page 动作：先 record_revision --action delete，再 git rm，history JSON 保留


## [e9c0b06fde1a] (2026-04-23 21:58)
**W2+PROMPT 更新：accept 后只暂存，每5轮批量 commit**

Files: skills/SKILL_W2_Butler原子行动目录.md:, - 删除 每动作↔1个commit 规则, - 新增 accept→git add暂存，/wiki每5轮批量commit, - 新增 observe类动作（update-wanted-pages等）仍需立即commit的例外说明, - 更新 执行步骤模板（step8/10/11）, wiki/scripts/butler/PROMPT.md:, - 修改 accept步骤：git add暂存，不立即commit


## [9abc3fd5c377] (2026-04-23 21:41)
**新增综述(overview)类型 + W11概念分类元反思Skill + 152页分类修正**

Files: wiki/public/js/util.js:, - 新增 overview='综述' 类型标签, wiki/public/pages:, - 修正 152个无类型页面 → type: overview（ontology导入的方法论/综述页）, - 迁移 5个 topic → concept（九州/五服制度/洪范九畴/纪传体/孔子弟子）, - 迁移 2个 topic → overview（司马迁的史学思想/如何阅读史记）, - topic 类型彻底清零, skills/SKILL_W11_概念分类元反思.md:


## [9753ddd0b41c] (2026-04-23 21:25)
**散文全文分段修复 + 想要按钮仅限404页 + stub×37 + 深化×17 K=62705（散文回车→段落，〖{标记清除，已有页面不显示想要按钮）**

Files: wiki/public/pages:, - 修复 129篇散文页全文分段（单换行→空行分段，撤销错误合并）, - 修复 22页 〖{X〗 标注标记残留（补充 { 类型到清洗正则）, - 修复 6页 三重空行压缩, - 新增 37个stub页（信期/公仪休/公子成/华阳君等人物 + 34篇方法论topic页）, - 深化 17页精品页更新, wiki/public/js/renderer.js:, - 修复 已有页面（auto_generated:true）不再显示想要此页面按钮


## [8fd0b800aa0a] (2026-04-23 15:11)
**R110-R114 精品页×9 + stub×9 + 深化×3 K=59692（李陵/李广利/郭解/冯唐/羊胜/邹阳/韩嫣/严助/王恢）**

Files: wiki/public/pages:, - 新增精品页 羊胜、邹阳、韩嫣（R112：梁孝王周边 + 武帝幸臣）, - 新增精品页 严助、李陵、王恢（R113：汉武帝轴·才臣·降将·首倡者）, - 新增精品页 郭解、冯唐、李广利（R114：游侠/直谏/外戚将领）, - 新增stub×9：公孙诡/枚皋/庄忌/朱买臣/伍被/唐蒙/申屠嘉/缇萦/魏尚, - 深化修复 周亚夫（事件编号+3偏移+伪造太史公曰）, - 深化修复 梁孝王（W6×3：千秋万岁/东苑/梁园引号）, - 深化修复 田蚡（W6×4：鬼见scene/太史公曰verbatim/独揽丞相verbatim）


## [8535871a47b8] (2026-04-23 14:04)
**修订历史改为 h1 标签页 + 分类页拼音过滤 + Python 静态服务器**

Files: wiki/public/js/renderer.js:, - 修改 修订历史链接从页面底部移至 h1 标签（src-tab hist-tab 样式）, - 更新 分类列表首字过滤阈值 100→20，改用 data-alpha 拼音首字母属性, - 新增 PINYIN_INITIAL 拼音首字母映射表（覆盖史记常用人名）, wiki/public/css/main.css:, - 更新 .firstchar-btn 最小宽度/内边距/text-align，改善字母按钮外观, wiki/public/data:, - 更新 knowledge_latest.json / knowledge_timeline.jsonl（butler 轮次快照）


## [08be4f8d9eb3] (2026-04-23 12:50)
**新增37页history快照 + 更新recent.json + 新增rebuild_recent.py脚本**

Files: wiki/public/history:, - 新增 37 个页面的 history JSON（新页：乐乘/司马欣/司马谈/司马错/吴芮/曹咎/田荣/臧荼/陈余/括母/南宫括/原宪/澹台灭明/子张/唐都/壶遂/落下闳/杨何/郭开/赵葱/闵子骞/许历等）, - 新增 10 个概念页 history（功高震主的生存之道/四战之地生存策略/弱者逆袭强者的战略方法论/霸权建立与维持方法论/马陵之战诱敌伏击战术/鲍叔式人才识别方法/危机中的逆向思维/家族传承的生存之道等）, - 更新 6 个已有页面的 history（子贡/廉颇/张耳/晏婴进谏艺术/李广/远交近攻）, wiki/public/recent:, - 更新 recent.json（重整条目排序）, - 更新 recent-archive/2026-04.json（新增归档条目）, - 更新 recent-archive/index.json


## [e7e546e18b40] (2026-04-23 12:43)
**修复插件 hook API（.tap→.add）+ 更新 SKILL_W2 rebuild-registry 说明**

Files: wiki/plugins:, - 修复 backlinks/index.js：onBoot、onAfterRender 改用 .add() 注册 hook, - 修复 math/index.js：onAfterRender 改用 .add() 注册 hook, skills:, - 更新 SKILL_W2 rebuild-registry 条目：补充 build_backlinks.py 和 backlinks.json


## [ce72faa14ccd] (2026-04-23 12:29)
**将 #?all 路由改名为 Special:AllPages**


## [5829c0d2fbc9] (2026-04-23 12:18)
**新增 W7 引文核验（三层流水线）+ wiki 反向引用功能**

Files: scripts:, - 新增 build_backlinks.py：扫描 pages/*.md 的 [[wikilink]]，生成 backlinks.json（800页→600目标/3496链接）, - 更新 verify_quotes_agent.py：W6b→W7，增加 PN 正确性核验、_pn_matches()、get_wiki_context()、l2_repair()（替换+上下文检查二合一）；修复 _strip_md bug 和重复 issue 去重, wiki/public:, - 新增 plugins/backlinks/index.js：onBoot 加载 backlinks.json，onAfterRender 注入"被以下页面引用"区块, - 新增 backlinks.json：预构建反向引用索引（157KB）, - 更新 plugins.json：注册 backlinks 插件, - 更新 css/main.css：新增 .backlinks/.bl-heading/.bl-body/.bl-group/.bl-group-label/.bl-link 样式


## [c49cb918c02d] (2026-04-23 10:27)
**新增 Butler 引文核验运行时状态文件**

Files: logs/wiki_butler:, - 新增 quote_cache.json：引文真实性核验缓存（4条记录，含 ok/fabricated 状态）, - 新增 verify_state.json：W6b 增量核验游标状态（已检页面列表 + cursor）


## [498856bea7c5] (2026-04-23 10:26)
**新增 wiki 历史记录批量生成脚本，补录近期修订归档**

Files: scripts:, - 新增 generate_wiki_history.py：为缺失 history 文件的 wiki 页面批量生成初始 revision 记录（ontology-import 来源）, wiki/recent-archive:, - 更新 2026-04.json：补录 24 条修订归档条目, - 更新 index.json：total_archived 1785 → 1809


## [3ae656d7f7bc] (2026-04-23 10:25)
**wiki 全部页面加首字过滤栏与类型折叠（可扩展性改进 T1）**

Files: wiki/js/renderer.js:, - 新增 buildFirstCharBarHtml()：从 label 列表提取唯一首字，生成过滤按钮栏, - 新增 setupFirstCharFilter()：绑定首字过滤点击事件（CSS hide，不重建 DOM）, - 更新 renderAll：非 person 组默认折叠（▶/▼ 点击展开），person 组附加首字过滤栏, - 更新 renderCategory：超过 20 项时附加首字过滤栏，绑定过滤事件, wiki/css/main.css:, - 新增 .all-group-header / .all-group-chevron / .all-group-body 折叠样式, - 新增 .firstchar-bar / .firstchar-btn / .firstchar-btn.active 过滤栏样式


## [0bc67cb2794a] (2026-04-23 10:23)
**新增 W6b 增量引文真实性核验 agent**

Files: scripts:, - 新增 verify_quotes_agent.py：三层流水线（L0缓存→L1规则→L2 LLM），, 已验证引文不重复检查，每次处理一个页面，LLM 每轮最多调用 8 次, skills:, - 新增 SKILL_W6b_引文真实性核验.md：触发时机、持久化文件、butler 集成规范, - 更新 SKILL_W2_Butler原子行动目录.md：D 组新增 verify-citations 动作, wiki/scripts/butler:, - 更新 PROMPT.md：新增 W6b 触发条件（每 10 次 trail/explore 或 queue 为空时）


## [25a603eac577] (2026-04-23 07:10)
**新增 pn-citation 引文链接插件：（NNN-MMM）→章节段落锚**

Files: wiki/plugins/pn-citation:, - 新增 index.js：JS 插件，onAfterRender 展开两种引文形式, （wikilink展开形式 + 纯文本形式）为章节原文段落链接, - 新增 plugin.json：插件元数据, wiki/public/data:, - 新增 chapter_map.json：130章编号→文件名映射（供JS/Python共用）, wiki/scripts/render_html.py:, - 新增 expand_pn_citations()：Python 静态渲染侧同步处理


## [e9f6a8945e6a] (2026-04-23 07:08)
**基于第五轮实体反思重建全站 HTML 输出：章节页、实体页、知识图谱索引全量更新**

Files: docs/chapters:, - 更新 001–130 章全部 129 个章节 HTML（实体链接/标注重新渲染）, docs/entities:, - 更新 23 个实体分类页（person/place/official/concept 等），人名条目增至 6276 个, docs/data:, - 更新 alias-index.json、search-index.json（与实体索引同步）, kg:, - 更新 entity_index.json（段落–实体对应关系精简，去除多余段落引用）


## [e9ca3a74c901] (2026-04-23 06:23)
**语义块插件：去除 settings_key，增加核心插件状态显示**

Files: wiki/public/plugins/:, - 更新 semantic-block/plugin.json：移除 settings_key（语义块为核心插件，始终运行，无需开关）, - 更新 plugins.json：同步移除 semantic-block 的 settings_key 字段, wiki/public/js/:, - 更新 special.js：getPluginDefs 增加 corePlugin 标记（无 settings_key 的插件视为始终运行）, - 更新 special.js：Special:Plugins 页新增"🔵 核心插件，始终运行"状态，"已激活插件"列表自动包含核心插件


## [613d7edd164d] (2026-04-23 05:40)
**wiki 章节页：引文摘要延长至约20字、以标点为界 + 添加实体/事件连接**

Files: wiki/scripts/butler/add_chapter_summary.py:, - 新增 _best_snippet()：找最接近 target=20 字的标点位置截断, - 原逻辑 {3,35}? 非贪婪（取最短匹配）→ 现取最近标点边界, - 全量重跑 130 章，章节结构引文从 5-8 字延长至 15-25 字, scripts/build_chapter_wiki_links.py（新增）:, - 从 tagged.md 提取高频 〖@〗〖=〗〖◆〗 实体，有 wiki 页用 [[wikilink]], - 从 kg/events/data/ 读取事件索引，生成结构化事件表, - 全量更新 130 章，新增"主要实体"和"本章事件"两节


## [1ce8e386424f] (2026-04-23 05:35)
**为 130 章 wiki 页添加主要实体与事件连接**

Files: 新增脚本 scripts/build_chapter_wiki_links.py：, - 从 chapter_md/NNN_*.tagged.md 提取 〖@〗〖=〗〖◆〗 频次最高实体, - 从 kg/events/data/NNN_*_事件索引.md 提取结构化事件列表, - 人物有 wiki 页面用 [[wikilink]]，否则链接至 entities/person.html, - 事件名匹配 wiki 页（垓下之战、白登之围等）自动用 [[wikilink]], - 生成内容用 <!-- auto: entities+events --> 标记，可幂等重跑, docs/wiki/pages/ 全部 130 章：, - 新增"## 主要实体"节（人物 / 地点 / 邦国）


## [8cfecb3a0057] (2026-04-23 05:26)
**btw: topnav 加搜索框，支持 datalist 补全**


## [37832b053394] (2026-04-23 04:32)
**修复主页页面数不更新：/wiki skill 加入自动重建注册表步骤**

Files: wiki skill:, - Step 0 新增：每次发布前自动跑 build_registry.py + compute_knowledge.py, 确保新增页面后 pages.json 和 knowledge_latest.json 同步更新, wiki/public/data:, - 刷新 knowledge_latest.json / knowledge_timeline.jsonl（K=17847, pages=361）, - 刷新 pages.json（同步 featured_count 等统计字段）


## [ce5a1610a95f] (2026-04-23 04:21)
**W6质检编辑接口规范化：页面修改必须写修订记录**

Files: skills:, - 更新 W0 不变量§3：写入wiki页面后必须调用record_revision.py，人工和脚本同等要求, wiki/scripts/butler:, - check_citations.py：fix_critical修复页面后自动调用record_revision.py写入修订历史, - check_citations.py：新增import subprocess, wiki/public:, - 补录韩王信W6质检修复的修订记录（revision history条目）, - Butler精品页新增：帝喾、晋厉公、燕昭王


## [1d5c0614e690] (2026-04-23 04:05)
**韩王信 W6质检修复编造引文 + Butler 精品页扩写×30+（魏文侯/里克/赵孟成王等）**

Files: wiki/public/pages:, - 修复 韩王信：删除编造引文生为汉臣死为汉鬼，替换为093原文今仆亡匿山谷间……势不可耳, - 新增/扩写 秦武王、赵奢、魏武侯、魏豹等30+精品页, logs/wiki_butler:, - 新增 citation_issues.jsonl（W6离线质检首轮扫描结果，456处critical待处理）


## [dc920354a69d] (2026-04-23 03:13)
**Butler 精品页扩写×3 + 深化×1（赵简子/周厉王/陈豨/伊尹）K=16741**

Files: wiki/public/pages:, - 新增 赵简子（神游医案、范中行之乱、选毋恤为嗣）, - 新增 周厉王（道路以目、国人暴动、共和行政前841年）, - 新增 陈豨（与韩信密谋、叛乱、韩信因此被杀）, - 深化 伊尹（补充放太甲历史争议：儒法两家解读）, wiki/public/pages.json + data/registry.json:, - featured 97 → K=16741.68


## [f90019f01554] (2026-04-23 03:11)
**Butler 精品页扩写×12 + 修复featured计数 + 章节查看原文链接**

Files: wiki/public/pages:, - 新增 楚平王（弑君夺位、费无忌谗言、逼走伍子胥）, - 新增 楚灵王（楚王好细腰、问鼎、政变饿死）, - 新增 李牧（大破匈奴、宜安败秦、反间计冤杀）, - 新增 燕召公（甘棠遗爱、共和行政、藏太子）, - 新增 齐湣王（乐毅伐齐、淖齿杀湣王）, - 新增 窦太后（黄老之治、溺爱梁孝王、压制武帝）, - 新增 晋献公（假道伐虢、骊姬之乱）


## [34dc762836b4] (2026-04-23 02:58)
**Butler 精品人物页扩写 ×8（张苍/梁孝王/淳于意/韩安国/秦献公/吕禄/楚昭王/秦庄襄王）**

Files: wiki/public/pages:, - 新增 张苍（计相丞相、绪正律历、九章算术）, - 新增 梁孝王（七国之乱守睢阳、梁园文士）, - 新增 淳于意（仓公诊籍、缇萦救父废肉刑）, - 新增 韩安国（死灰复然、说太后、马邑失机）, - 新增 秦献公（废人殉、迁都栎阳、石门大捷）, - 新增 吕禄（诸吕掌北军、郦寄说服交权）, - 新增 楚昭王（吴入郢、申包胥哭秦庭）


## [cc35e478ef6b] (2026-04-23 02:53)
**Butler 精品人物页扩写 ×23 + Special:知识量动态页 + 源码查看路由**

Files: wiki/public/js:, - 新增 renderSpecialKnowledge（Special:知识量 动态渲染，含K折线图）, - 新增 renderSource（#?source=页名 查看页面 Markdown 源码）, - 更新 router.js（Special:知识量 路由、#?source 路由）, - 更新 renderer.js（renderSource 导出）, - 更新 special.js（buildKChart + renderSpecialKnowledge）, wiki/public/pages（精品页扩写 ×23）:, - 主父偃、乐毅、仲由、伊尹、卢绾、吴起、周亚夫、商鞅、张骞


## [36c74f3b8d93] (2026-04-23 02:19)
**Butler 插件系统 + Special页路由 + 19个精品人物页扩写**

Files: logs/wiki_butler:, - 更新 butler_actions.log、queue.md, wiki/scripts:, - 新增 scan_plugins.py（扫描 plugins/ 目录自动生成 plugins.json）, - 更新 butler/record_revision.py（小修）, - 更新 butler/bootstrap.sh, wiki/public/plugins:, - 新增 math/（KaTeX 数学公式渲染插件，受 Special:Settings 控制）


## [b539deddb771] (2026-04-23 01:59)
**Butler v8 知识量度量 + 130章节页批量生成 + 随机页路由**

Files: logs/wiki_butler:, - 新增 reflections/2026-04-23-v8-knowledge-metric.md（第8轮反思：引入K度量、诊断链接缺口）, - 更新 actions.jsonl（新增8条行动记录）, - 新增 butler_actions.log, - 更新 queue.md（反思后任务队列）, wiki/scripts:, - 新增 compute_knowledge.py（计算全站K值，追加timeline快照）, - 新增 butler/generate_chapter_pages.py（批量生成130章节stub页，降低死链率）


## [24a8c0870689] (2026-04-22 19:49)
**Butler 精品页样本 × 5 + SKILL_W0 移除"消化不生产"约束 (user-req-10/11)**

Files: wiki/public/pages (5 个精品页多源综合):, - 更新 刘邦.md: 原文引用 + 他人评价 + 典故成语 + 制度 + 互见法 (285→570 行), - 更新 项羽.md: 刘邦互见法对手, 第 2 精品页 (235→470 行), - 更新 孔子.md: 至圣, 司马迁直承《春秋》精神源头, 第 3 精品页 (224→448 行), - 更新 司马迁.md: 作者本人, 家世/史学思想/体例全维展开, 第 4 精品页 (235→470 行), - 更新 秦始皇.md: 第 5 精品页, 一统/郡县制/《过秦论》互见法 (+260 行), wiki/public/history:, - 同步 5 个精品页新 revision (内联 content)


## [3c06cb23f066] (2026-04-22 19:19)
**SKILL 09e 新增「叙事化讲故事（林汉达风格）」章节**

Files: skills/SKILL_09e_故事创作.md:, - 新增 §9 叙事化讲故事：与 SKILL 01h 白话翻译的分工对比, - 新增 6 条改写法则（时间词/补背景/口语化/拆长句/心理描写/保留核心）, - 新增 烽火戏诸侯「原文 → 直译 → 讲故事」三版对照, - 新增 7 条自检清单 + 批量 Agent 推进的 5 条经验, - 更新 §十二状态：513 个故事已完成林汉达风格全量改写（2026-04-22）


## [f55b6617b913] (2026-04-22 19:08)
**故事专题白话文全面润色为林汉达《上下五千年》讲故事风格**

Files: data/stories + docs 镜像:, - 更新 120 章共 513 个故事的白话译文, - 从直译文言转为叙事化口语：补背景、拆长句、对话口语化（"那时候""谁知""——"等）, - 本纪 001-006 由主会话手写；046-060 世家部分为早期代理；其余 007-045、061-130 由 16 个并行代理分批完成, - 原文、标题、摘要、source_pns 保持不变, docs/special:, - 更新 special_index.html 标注「林汉达风格润色」, 清理:


## [3f4f195559a2] (2026-04-22 19:05)
**Butler 精品页样本 × 5 + SKILL_W0 移除"消化不生产"约束 (user-req-10/11)**

Files: wiki/public/pages (5 个精品页多源综合):, - 更新 刘邦.md: 原文引用 + 他人评价 + 典故成语 + 制度 + 互见法 (285→570 行), - 更新 项羽.md: 刘邦互见法对手, 第 2 精品页 (235→470 行), - 更新 孔子.md: 至圣, 司马迁直承《春秋》精神源头, 第 3 精品页 (224→448 行), - 更新 司马迁.md: 作者本人, 家世/史学思想/体例全维展开, 第 4 精品页 (235→470 行), - 更新 秦始皇.md: 第 5 精品页, 一统/郡县制/《过秦论》互见法 (+260 行), wiki/public/history:, - 同步 5 个精品页新 revision (内联 content)


## [8efef4afe254] (2026-04-22 18:28)
**Butler user-req-7/8 归档翻页+Diff视图 · 第6轮反思 + bug-fix-v7 时间线严格匹配**

Files: wiki/public/pages:, - 新增 35 个人物 stub 页 (任安/刘兴居/刘敬/卜商/太子丹/季札/宋义/宋微子/宋景公/崔杼/帝喾/帝颛顼/张释之/戚夫人/扁鹊/晋孝侯/栾布/楚惠王/王温舒/王黄/田横/石奋/秦文公/苏建/蒯通/蔡泽/薄太后/衡山王/赵王歇/郑当时/陆贾/颜回/魏武侯/鲁哀公/齐惠公), - bug-fix-v7: 171 页 timeline 全量重写 (消除单字别名误伤: 鲁桓公曾串入"三桓/齐桓公"相关事件), - 多轮 batch-create-stub-enrich + batch-add-tag-enrich (13+13+8+13), - 同步 pages.json, wiki/public/history:, - 新增 35 个新 stub 页的 per-page JSON (内联 content), - recent.json 同步 · recent-archive/2026-04.json +2530 行 · index.json count 493→624


## [530c5c55c522] (2026-04-22 18:11)
**Butler 归档翻页 + diff 视图 + 25 stub (user-req-7/8)**

Files: wiki/public/pages:, - 新增 25 个人物 stub 页 (2 批: 15+10): 刘武·卫灵公·卫顷侯·叔带·吴太伯·周康王·周昌·城阳惠王·姬僚·孙武·晋厉公·晋定公·晋成公·晋靖侯·楚文王·比干·燕昭王·王离·秦孝文王·荀瑶·郑厉公·长沙定王·魏豹·鲁定公·鲁桓公, - 2 轮 batch-add-tag-enrich (15+10 页), - 同步 pages.json, wiki/public/history:, - 新增 25 个 stub 页的 per-page JSON (内联 content), - recent.json 同步 · recent-archive/2026-04.json 扩充, wiki/public/recent-archive:


## [d63284a8d182] (2026-04-22 18:04)
**history 存储升级：1159 小文件 → 166，content 内联到 per-page JSON (user-req-6)**

Files: wiki/public/history:, - 删除 993 个 per-rev md 副本 (history/<slug>/<rev>.md), - 更新 166 个 per-page JSON: revisions[].content 内联原 md 内容, - 删除所有 per-slug 目录, 每页只剩一个 JSON 文件, - 文件数 -86%, 体积 -72% (5.3M → 1.5M), wiki/scripts/butler:, - 新增 migrate_history_to_json.py: 一次性迁移脚本, 读旧 .md 写入 JSON content 字段, 再删除旧目录, - 更新 record_revision.py: 停止写独立 .md 文件, 改为直接 inline 到 JSON (新增 content 字段)


## [ca1bdb5254d1] (2026-04-22 17:44)
**Butler 第5轮反思 · 新增 15 stub + 时间线全量 enrich + 标注清理 + 外链批量**

Files: wiki/public/pages:, - 新增 15 个人物 stub 页 (公孙贺/刘长/叔孙通/嫪毐/秦襄公/蒙骜/赵孝成王/赵惠文王/赵文子/赵武灵王/赵衰/里克/鲁景公/齐简公/齐襄王), - 更新 149 个既有页:, - enrich-timeline-full (90 页批量加"生平大事"区), - add-event-timeline-batch2 (30 页 top 30-60 refs 加时间线), - link-external-docs-batch (151 页加 docs/entities/person.html 外部索引链), - fix-timeline-annotations (146 页: 标注清理, 清 〖TYPE value〗/⟦TYPE verb⟧ 保留 value), - clean-stub 条件扩展 (tags≥3 OR cite OR timeline → 去 stub 标记, 14 页)


## [34087875f32e] (2026-04-22 17:32)
**Butler 应用 w5-v4 + user-req-4 深度优先 · 新增 28 stub + 生平大事批量填充**

Files: wiki/public/pages:, - 新增 28 个人物 stub 页 (乐毅/伊尹/伯嚭/公孙敖/刘如意/卫康叔/吴起/宋平公/宋襄公/张敖/晋惠公/晋悼公/晋景公/晋灵公/晋襄公/晋顷公/楚元王/汉宣帝/汉昭帝/王陵/秦献公/秦武王/范增/范蠡/贾谊/霍去病/韩非/鲁仲连), - 更新 107 个既有页: 多轮 add-tag-batch (9+15+13) · cite-doc-report-batch · add-event-timeline-batch (top 13 refs 页加"生平大事"区), wiki/public/history:, - 新增 28 个 stub 页的 per-page JSON + 对应 revision md, - 同步 recent.json (+1984 条), wiki/scripts/butler:, - 新增 discover_doc.py: 扫 doc/lifespan_inference 输出 P2 cite-doc-report 候选 (w5-v4-13)


## [46288a9a3efd] (2026-04-22 17:20)
**Butler 第3-4轮反思 · 新增 79 个 stub + quality_score 叙述加成 · 分页 + All 页 UI**

Files: wiki/public/pages:, - 新增 79 个人物 stub 页 (中山靖王/主父偃/仲由/公孙卿/刘濞/卢绾/后稷/吕产/吕禄/吴王阖闾/周亚夫/周厉王/周宣王/商鞅/姜句践/姬夫差/张汤/张苍/张骞/晋哀侯/晋平公/晋献公/晏婴/曹参/李广/李牧/梁孝王/楚平王/楚庄王/楚成王/楚昭王/楚灵王/樊哙/汉武帝/汲黯/淮南厉王/淳于意/灌夫/燕召公/田单/田常/田文/田蚡/秦子婴/秦孝公/秦庄襄王/秦惠王/窦太后/窦婴/管子/老子/苏代/英布/蒙恬/蔡共侯/蔡夷侯/蔡庄侯/赵奢/赵括/赵敬侯/赵襄子/郦食其/陈馀/韩安国/韩王信/魏冉/魏惠王/魏文侯/魏无忌/鲁隐公/黄歇/齐威王/齐宣王/齐庄公/齐悼惠王/齐景公/齐桓公/齐湣王/齐襄公), wiki/public/history:, - 新增 79 个 per-page JSON + 158 条 revision md 副本, - 同步 recent.json (+1585 条 entries, 移除 50 条限制), wiki/public (UI):, - 更新 css/main.css: 新增分页条 / All 页分组 / 首页导航链接样式 · +99 行, - 更新 js/renderer.js: renderHome 按 quality_score 排序, renderRecent 支持分页 (每页 50), 新增 renderAll (按 type 分组组内按质量降序)


## [f437b2515ac4] (2026-04-22 17:12)
**故事页目录精简+锚点跳转修复**

Files: docs/special:, - 修复 querySelector 对数字开头 ID（如 #007-08）报错，改用 getElementById 实现 hash 跳转, - 重构目录样式为每章一行紧凑展示：去掉摘要、每个故事改为带边框的小标签，同章故事并列, - 调整样式：章节间加虚线分隔、故事标签悬停变深棕高亮


## [66238c9d6b61] (2026-04-22 16:55)
**散文专题：新增 010 文帝 18 条诏 + 012 武帝 5 条诏议（107→130）**

Files: data/sanwen_manifest.json:, - 新增 010 孝文本纪 18 条诏令（含三家类别）, · 诏令：即位诏 / 废相坐律诏 / 不急立太子诏 / 封从代功臣 / 遣列侯就国诏 / 日食求言诏, / 开籍田 / 除诽谤妖言诏 / 列侯就国诏二 / 除祕祝诏 / 除肉刑诏 / 祀官致敬诏, / 郊祀诏 / 和亲匈奴诏, · 对答：废相坐律答辞 / 推让诸王 / 封诸子王议 / 露台答辞, - 新增 012 孝武本纪 5 条长篇（≥43 字，过滤方士对话短句）, · 诏令：封乐通侯诏（75）/ 封禅大赦诏（156）


## [1a80227539e1] (2026-04-22 16:52)
**Butler 应用 proposal-6/7 · 新增 8 个 stub + 33 页补 tag + quality_score**

Files: wiki/public/pages:, - 新增 8 个 stub 人物页: 卫青·赵胜·吕尚·灌婴·周勃·晁错·子贡·赵简子, - 更新 25 个既有页 frontmatter: 批量补 tag (3 轮 add-tag-batch, 共涉及 33 页次), - 同步 pages.json / recent.json 索引, wiki/public/history:, - 新增 8 个 stub 页的 per-page history JSON (卫青/吕尚/周勃/子贡/晁错/赵简子/赵胜/灌婴), - 追加 33 条新 revision md 副本, 更新 25 个既有页的 per-page JSON, wiki/scripts:


## [e17903f1665f] (2026-04-22 16:43)
**史记故事专题收尾：新增 29 章故事正文 + catalog 补全 source_pns + 全部标 done**

Files: data/stories:, - 新增 29 个章节故事正文: 076-085 (10 章 · 世家中段)、096-110 (15 章 · 列传前半)、117-120 (4 章 · 列传后半), - 更新 catalog.json: 批量补全 source_pns 段落引用, 已撰写故事全部标为 done (+3633 / -956), - 更新 001.json: 五帝本纪 3 条补 status=done, - 更新 028.json: 封禅书 2 条将半角引号转为全角引号, docs/special:, - 镜像同步 data/stories 全部改动 (含 111-116 6 章旧镜像补录), - 更新 README.md: 专题 14 描述 "草稿 · 已撰写 9" → "全部撰写完成"


## [3e22bf570d90] (2026-04-22 16:41)
**Butler 第二轮反思 + wiki 新增 11 个人物页 + 修订系统落地**

Files: wiki/public/pages:, - 新增 11 个人物页: 公孙弘·周成王·姬旦·张良·秦始皇·萧何·蔺相如·赵高·陈豨·韩信·如何阅读史记, - 更新 司马迁·汉文帝 infobox, - 同步 pages.json / recent.json 索引, wiki/public/history:, - 新增 10 个人物 per-page history JSON (公孙弘/周成王/姬旦/张良/秦始皇/萧何/蔺相如/赵高/陈豨/韩信/如何阅读史记), - 补录 21 条既有页的历史 md 副本 (伍子胥/司马迁/周文王/孔子/尧/廉颇/彭越/晋文公 等), - 更新 20 个已有 per-page JSON 的 revision 列表


## [122f90e9ec2f] (2026-04-22 16:32)
**第五轮按章实体反思：001-015 本纪/年表 + 027 天官书深度，约 1200+ 处修正**

Files: doc/entities/第五轮按章实体反思:, - 新增 16 篇反思报告（001-015 + 027）, · 001 五帝本纪（44）· 002 夏本纪（61）· 003 殷本纪（77）· 004 周本纪（~149）, · 005 秦本纪（~140+）· 006 秦始皇本纪（65）· 007 项羽本纪（~260）, · 008 高祖本纪 · 009 吕太后本纪（~103）· 010 孝文本纪 · 011 孝景本纪（19）, · 012 孝武本纪 · 013 三代世表（~91）· 014 十二诸侯年表（~175）· 015 六国年表（14）, · 027 天官书（天文深度反思）, chapter_md:


## [914163805998] (2026-04-22 16:19)
**Butler 进化框架 SKILL_W0-W5 + W5 反思驱动首轮自改：stub 模板 59→20 行**

Files: skills:, - 新增 SKILL_W0_Butler总则：进化闭环 + 六不变量 (小步/可逆/留痕/自改/禁编造/消化不生产), - 新增 SKILL_W1_Butler探索与食物收集：食材发现与聚合, - 新增 SKILL_W2_Butler原子行动目录：原子动作定义, - 新增 SKILL_W3_Butler质量标准：打分与红线, - 新增 SKILL_W4_Butler评估与检验：行动前后评估流程, - 新增 SKILL_W5_Butler反思与自改：skill 自我迭代机制, wiki/scripts:


## [34ea38f44db7] (2026-04-22 16:17)
**wiki 修订历史 + Butler 自动化：新增 50 个人物 history 页 · 18 个新页面 · 修订追踪**

Files: wiki/public:, - 新增 history/ 目录：50 个人物历史页面（前端渲染修订时间线）, - 新增 pages/ 15 个人物页面（伍子胥/周文王/尧/廉颇/彭越/晋文公/李斯/楚怀王/秦缪公/管仲/袁盎/陈平/项梁/黄帝）+ 1 个专题页（司马迁的史学思想）, - 新增 recent.json：最近修订聚合列表, - 更新 index.html：顶栏加"最近修订"入口, - 更新 js/renderer.js：新增 renderRecent/renderHistory/renderRevision；正文底部加"查看修订历史"链接, - 更新 js/router.js：新增 #?recent / #?history / #?revision 路由, - 更新 css/main.css：修订历史/最近修订表格样式


## [09a5f05150eb] (2026-04-22 16:15)
**史记中的故事：新增专题 14 · 513 个故事目录 + 51 个已撰写**

Files: data/stories:, - 新增 catalog.json：130 章 · 513 个独立故事目录（按 PN 定位）, - 新增 101 章故事 JSON（001-130，按需）, - 已撰写完整原文+白话文 51 个（001-004 本纪全部完成 + 007 鸿门宴等）, docs/special:, - 新增 stories.html：TOC + 双栏原文/白话排版，点标题跳带标注章节, - 新增 data/stories/ 网页镜像（95 章 + catalog）, - 更新 README.md：新增第 14 节"史记中的故事"说明


## [34c15f50e42e] (2026-04-22 15:18)
**ontology v2 第4轮：完成 033-046 世家段骨架 + 报告迁移（62 SKU）**

Files: 计划:, - 更新 TODO.md + labs/planning/ontology_v2_完成计划.md 进度, kg/ontology/ontology-v2/chapters/chapter_033（鲁周公世家）:, - 补 skill_001/002/003.md 摄政还政/继承纷争/抑制三桓三篇, kg/ontology/ontology-v2/chapters/chapter_034-038（五家 empty 章节全新建）:, - 034 燕召公世家：6 facts + 3 skills（含黄金台招贤、乐毅伐齐）, - 035 管蔡世家：5 facts + 3 skills（含三监之乱）, - 036 陈杞世家：5 facts + 3 skills（含陈完奔齐、田氏之源）


## [32115f02f05b] (2026-04-22 14:12)
**wiki 加 API + 分类页 + 语义 tag + GitHub Pages 发布路径**

Files: 新增:, - 首页大搜索框 + 代表人物卡片 + 折叠全部列表, - 分类页 (MediaWiki Category 风格): #?type=X / #?tag=Y 路由, 按 refs 降序列出, - 每页底部分类 tag (rel="tag" 语义化标记, 链回分类页), - Top 10 页面: 项羽/孔子/汉文帝/司马迁/汉景帝/吕雉/秦昭襄王/周武王/二世皇帝 (刘邦手写保留), - 实体统计 API: GET /api/query?kind=entity_facts&id=<canonical>, JSON DB + Bearer 鉴权, - 发布方案: docs/wiki → ../wiki/public symlink, GitHub Pages 透过服务, 零复制, wiki/server/api (新):


## [c6f20c5d3f8c] (2026-04-22 14:08)
**wiki 加 API + 分类页 + 语义 tag + GitHub Pages 发布路径**

Files: 新增:, - 首页大搜索框 + 代表人物卡片 + 折叠全部列表, - 分类页 (MediaWiki Category 风格): #?type=X / #?tag=Y 路由, 按 refs 降序列出, - 每页底部分类 tag (rel="tag" 语义化标记, 链回分类页), - Top 10 页面: 项羽/孔子/汉文帝/司马迁/汉景帝/吕雉/秦昭襄王/周武王/二世皇帝 (刘邦手写保留), - 实体统计 API: GET /api/query?kind=entity_facts&id=<canonical>, JSON DB + Bearer 鉴权, - 发布方案: docs/wiki → ../wiki/public symlink, GitHub Pages 透过服务, 零复制, wiki/server/api (新):


## [220136de11cd] (2026-04-22 13:19)
**生卒年 v4：原文 ground truth + 君主/非君主约束分治 + WIP 横幅**

Files: kg/entities/scripts/infer_lifespans.py:, - 新增 load_event_details：解析事件索引"详细事件记录"区，抽取每条, event 的原文引用/段落定位，作为死亡/出生声明的逐字证据, - 证据链每条锚点事件后附一行"· 原文：…"（strip_tags 后的纯文本）, - 死亡语义分治：, · 不及物动词（崩/薨/卒/自刎/自杀/腰斩/伏诛/赐死/身死/遇害/驾崩/死）→, 取紧邻动词前最近的 tagged 人名为死者, · 及物动词（诛/弑/戮/斩/杀/刎）→ 取紧邻动词后最近的 tagged 人名为死者


## [3d35e82e3cd0] (2026-04-22 12:54)
**生卒年推理 v3：事件时间线+常识约束 + 1800 人推理档案**

Files: kg/entities/scripts/infer_lifespans.py:, - 新增 load_person_event_timeline：按人物聚合所有事件索引出现年份，, 作为生年/卒年推理的主证据源, - 新增常识约束组：MAX_LIFESPAN=85、MIN_ADULT_AGE=15、MAX_RULER_ACCESSION_AGE=70、, POST_DEATH_BUFFER=15；无直接点值时，生年取"首次出现≥15岁 ∩ 最后出现≤85岁, ∩ 即位0-70岁"交集, - 扩展死亡关键词：新增 腰斩/伏诛/自刎/自杀/自尽/自戕/自焚/赐死/身死/遇害/, 诛/弑/戮/刎/死（含边界消歧，排除死罪/死士/生死等），修复项羽、李斯、扶苏、


## [5f1d80881db6] (2026-04-22 11:18)
**wiki 目录重组：所有 wiki 代码收拢到 wiki/ 下, public/ 与 server/ 分离**

Files: 结构:, - 新增 wiki/public/    HTTP 根 (原 wiki/ 顶层内容全部迁入), - 新增 wiki/server/    Node 服务器 (不公开), - 新增 wiki/scripts/   构建期工具 (Python, 不公开), 迁移:, - wiki/{index.html,css,js,pages,pages.json,plugins,plugins.json} → wiki/public/, - scripts/wiki/serve.js       → wiki/server/serve.js, - scripts/wiki/build_registry.py → wiki/scripts/build_registry.py


## [333d6268b56d] (2026-04-22 11:11)
**史记 wiki 重构：迁移到顶层 wiki/，拆 JS 模块 + 插件系统 + 启动脚本**

Files: 迁移:, - wiki_v0 从 labs/prototypes/ 提到顶层 wiki/, - 旧 app.js 拆成 9 个 ES Module (core/hooks/router/parser/renderer/registry/frontmatter/wikilink/util), - style.css → css/main.css, - 删除 labs/prototypes/wiki_v0/ 下全部旧文件, wiki/js:, - 新增 core.js：入口+插件加载器 (MediaWiki 风格 hook 系统), - 新增 parser.js：MD 解析主流水线 (frontmatter + wikilink 保护/展开 + onBefore/After hook)


## [2750f0b3733d] (2026-04-22 11:09)
**生卒年 v2 消歧重构：union-find 聚合别名，修复 547 → 571 人的误合并与漏合并**

Files: kg/entities/scripts/infer_lifespans.py:, - 重构 build_alias_map：并查集替代链式 resolve，把 reign_aliases、, entity_aliases 单 canonical、v1 note 短别名、国名前缀、缪↔穆 全部, 作为边；多 canonical 歧义仅在"所有 canonical 已同簇"时才建边, - 跳过 1 字 surface：len(surface)<2 不参与任何别名边，避免 `子→孔子`, 与 `子→郑子`（国名前缀）两路冲突把孔子错并入郑子, - v1 note 边放宽：note 不再要求指向 rulers 键，只要是 ≤5 字合法人名, 即建边，让 `梁孝王 note="刘武"` 能触发合并


## [05ebc4dd36ec] (2026-04-22 11:07)
**新增 /daily skill + 可浏览成果 URL 规则 + 补齐 2 天日志**

Files: .claude/skills:, - 新增 daily skill：扫描 logs/daily/ 与 git 提交日期（按 07:00 边界）对比缺口，逐日调用 generate_log.py 并按 SKILL_10b 补写微信通知；不执行 git add/commit，不补齐今天, skills:, - 更新 SKILL_10b §3.2：新增「可浏览成果 URL」规则，每条 bullet 下一行缩进最多 3 个 URL，基准域名 baojie.github.io/shiji-kb/；附列入/不列入判定清单, logs/daily:, - 新增 2026-04-20.md：成语〘※〙50 章批量标注 + 04-15~04-19 日志回补 + person.html 4 列生成守卫（含 2 个成果 URL）, - 新增 2026-04-21.md：白话翻译 130 章全库 + 三家注全量落地 + 别名模糊搜索 + 邦国 11 类分类 + 成语第二轮反思 + 官职全库清零 + 014/015 年表反思（含 8 个成果 URL）


## [f5a192ba2e03] (2026-04-22 10:56)
**人物生卒年推理 v2：525 人区间估算 + build_year_map parser 修复**

Files: kg/entities/scripts:, - 新增 infer_lifespans.py：按 SKILL 07a 合并 reign_periods + 文本模式（立X年卒/, 生X岁立/享年X岁）+ 事件索引 + v1 外部数据，别名归并（国名前缀/缪↔穆/v1 note）, - 新增 render_lifespan_page.py：按时代分组的表格页，生/卒各挂 mini 置信度徽章, - 置信度拆生/卒两路：年表或原文明确的路 = high，reign_periods 派生的生年 = low, kg/entities/data:, - 新增 person_lifespans_v2.json：525 人，卒年 high×455 / 生年 high×3 / 合计 525, docs/special:


## [08ca926d2f96] (2026-04-22 09:28)
**史记 wiki 最初版：设计 spec + 浏览器端渲染原型 + 单页 demo**

Files: labs/planning:, - 新增 史记wiki设计v1.md：minimal 设计规格（页面模型/模板/链接/LLM 集成策略三层模型）, labs/prototypes/wiki_v0:, - 新增 index.html：壳页面 + markdown-it/js-yaml CDN 引入, - 新增 app.js：浏览器端运行时渲染器（248 行，哈希路由/frontmatter/wikilink 占位符保护/infobox）, - 新增 style.css：样式（中文衬线/信息盒/断链视觉/首页列表）, - 新增 pages.json：注册表示例（1 页 / 11 别名）, - 新增 pages/刘邦.md：首个 demo 页面（属性表 + 章节分布 + 生平大事 + 相关人物 + 相关主题）


## [f528542b944b] (2026-04-22 09:27)
**编年索引注入人物生卒：77人124事件 + 编年表附录自动同步**

Files: kg/chronology/scripts:, - 新增 build_lifespan_events.py：从 person_lifespans.json 筛选明确纪年, （排除"传说"/"约"），按生卒年聚类别名并选主名，与章节事件索引的, 生/卒事件去重后派生 LIFE-* 合成事件, - 新增 sync_chronology_md.py：将派生结果同步为史记编年表.md 的, "附录：主要人物生卒年"，使用 AUTO-GENERATED 标记区块幂等替换, kg/chronology/data:, - 新增 person_lifespan_events.json：77 人 124 事件，覆盖前7世纪至前1世纪


## [6775a6a826c7] (2026-04-22 08:49)
**身份分类系统建立 + 027天官书第五轮反思 + 纪年数据修正**

Files: kg/entities (身份分类):, - 新增 classify_identities.py：14 大类 L1-L3 打分分类器（君主/宗室皇族/后妃侍妾/臣属泛称/士人儒生/百姓庶民/爵衔通称/宾客门徒/血缘亲属 等）, - 新增 rebuild_identity_html.py：独立的 identity.html 重建入口, - 新增 identity_categories.json / identity_confidence.json（1878 条身份词分类）, chapter_md (027 天官书 第五轮反思):, - 更新 027_天官书：方位星官补全 〖!东宫〗〖!南宫〗〖!西宫〗〖!北宫〗，五行字 〖!火〗〖!金〗〖!水〗系统归位，星名 〖!髦头〗〖!罕车〗〖!权〗〖!衡〗〖!端门〗〖!掖门〗等复合星官标注完整，五帝等天文概念 〖_〗 归神灵类, doc/entities:, - 新增 第五轮按章实体反思/027_天官书_第五轮反思报告.md：天文概念漏标系统性修正的工作记录


## [168b9f411bad] (2026-04-22 08:34)
**人物分类体系审计 + 误标大清理：person.html 误标 365→45（-88%）**

Files: kg/entities/scripts:, - 更新 classify_persons.py 规则护栏：, · TTL_CLASS_MAP 5 个邦国 path（吴/燕/赵/鲁/齐）由 CAT_MIS 改为 CAT_RULER，与晋/楚对齐, · L4 X侯 规则补 state 前缀判断，春秋诸侯（晋武侯/齐成侯/韩烈侯/蔡穆侯…）归诸侯君主, · L2/L4.5 专题章护栏：国名+爵号（周太王/陈出公/燕昭王）不再被仲尼弟子/封禅/货殖列传覆盖, · SUFFIX_RULES 补"美人/婕妤/孺子" → 后妃, · EXPLICIT_MYTHICAL 移除奄息/仲行/针虎（子车氏三良非上古神话）, · EXPLICIT_RETAINER 移除赵朔/赵武/魏武子（晋卿非家臣门客）


## [17689698fa1c] (2026-04-22 08:12)
**重建实体索引页面：同步 rN 锚点与 identity/person 分类更新**

Files: docs/entities:, - person.html：按类别筛选器与置信度徽章更新，表格行锚点（#pn-rN）生效, - identity.html：身份分类首次上线（分类徽章、置信度透明度）, - place/official/feudal-state：分类徽章样式更新, - 其余 17 类（artifact/astronomy/.../verb-*）：同步重建, docs/css:, - 更新 entity-index.css：配合分类徽章与筛选器新增样式


## [8fb21047ffcd] (2026-04-22 08:06)
**索引溯源对齐十表行锚点：表格内实体引用由段落号改为 rN**

Files: kg/entities/scripts:, - 新增 build_entity_index.py 的 _build_table_row_anchors：按 render_shiji_html.py 同一规则为每张表格数据行生成 rN 锚点，显式 [rN] 优先、否则章内累计计数, - 更新 extract_entities_from_file：表格数据行 current_para 改用 rN，非表格行维持原段落号提取, - 更新 _para_sort_key：同章内数字段落在前、rN 锚点在后，兼容混排排序, - 同步 extract_aliases_from_tags.py：内联消歧对的 refs 使用同一行锚点映射, - 附带：build_entity_index.py 接入 identity 分类文件；extract_aliases_from_tags.py 补齐 ruler canonical 国名前缀归一化, kg/entities/data:, - 重建 entity_index.json：十表章节（013/014-022）表格内实体的 refs 由上一个 [N.N] 段落号改为对应 rN（如 020 黄帝 2.3 → r77）


## [e1b4d819f7fa] (2026-04-22 07:53)
**管线总览文档同步更新：新增 pipeline.svg 大图 + 补齐 01i/03k + 纳入 28 个 references 三级 SKILL**

Files: skills:, - 新增 pipeline.svg 全局管线调用大图（14 元技能 + 89 管线技能 + 跨阶段依赖蓝色虚线箭头）, - 更新 SKILL_00_管线总览.md：顶部增 SVG 链接；01 阶段架构图补 01i OCR 影印分支和 01h 依赖说明；新增 §1.3《跨阶段依赖》表（10 条编号与依赖不一致项）, - 更新 SKILL_00 索引表：补 01i、03k 两项二级 SKILL；纳入 references/ 下全部 28 个三级 SKILL（01a1/01d1-6/01e-r/01f-b-c/02a1-2/02b1-2/02b2z/02e1/03a1/03c1/04f1/05d1/08b1/10c1/10f1-4）, INDEX.md:, - 新增 pipeline.svg 顶部链接, - 补 01i、03k 两行, - 更新统计：管线技能 87→89、总计 129→131、日期 04-21→04-22


## [7efb612b3faa] (2026-04-22 07:35)
**OCR 整理 Skill 重构 + fix_quotes_scoped 脚本落地 + 01f/01i/10f 边界澄清**

Files: Skill 重构:, - 删除 SKILL_10i：其与 10f（Skill 撰写元规范）分工不清，且本质是项目复盘而非元技能, - 更新 SKILL_01i：吸收 10i 方法论；首章新增与 01f 的清晰分工表——01f 专管标点规范，01i 专管 OCR 工序, - 新增 §五 OCR 错字模式归纳（"防"字 13 种语义）, - 新增 §六 引号作用域修复算法：改为引用脚本而非伪代码, - 新增 §七 LLM 句读三类系统偏差及前置提示模板, - 新增 §八 工作量估算：按规模分级推荐策略, 脚本工具:


## [a57f9b3072c2] (2026-04-22 07:23)
**修复 PN 锚点跳转偏移：多次对齐 + 视口呼吸空间**

Files: docs/js/heading-pinyin.js:, - 新增 hash-scroll-fix 逻辑：用 MutationObserver 监测 DOM 变化，10 秒观察窗口内每次静默 500ms 就重新 scrollIntoView 到初始 hash, - 覆盖拼音注、三家注、白话翻译等异步 fetch 晚到的渲染路径，避免只对齐一次后被后续注入撑偏, - 监听 wheel/touchmove/keydown 做用户手动滚动探测，用户一旦干预立即停止修正, - 加入诊断日志 [hash-scroll-fix] pn-X: scrollY X → Y，便于后续排查, docs/css/shiji-styles.css:, - 修复 .para-num 添加 scroll-margin-top: 80px，让 PN 落在视口顶端下方 80px 处，避免紧贴顶边难以辨认


## [506760dd11a7] (2026-04-22 07:09)
**白话翻译 v2 提示词迭代落地 + 外部语料双参考诊断管线**

Files: doc/spec:, - 新增 SPEC_白话翻译质量提升.md：以"迭代反思出更好的翻译 Agent 提示词"为北极星，六阶段路线图（对齐 → 三栏对照 → 分歧检测 → 术语表 → 规则归纳 → 回归评估）, scripts:, - 新增 align_external_translations.py：把 hunterhug 段译与白话史记对齐到本库 PN 粒度, - 新增 build_triple_diff_report.py：生成原文/本库/hunterhug/白话史记 四栏对照, - 新增 extract_terminology_from_external.py：从外部译本统计 surface 消失率，识别术语翻译倾向, - 新增 evaluate_v2.py：v1 vs v2 对同一章逐指标对比（PN/半角/文言动词/礼记误译/年龄岁/hunterhug 相似度）, - 新增 lint_halfwidth_punct.py：译文半角标点全角化（保护 〖〗⟦⟧〘〙 内的 marker 字符）


## [765ec854800f] (2026-04-22 07:00)
**三家注数据统计报告 + 抽取分析脚本归档**

Files: reports:, - 新增 三家注数据统计.md：130 章总览（14042 锚点 / 17825 条目）、按体裁, 分布、笺注密度 Top-20 章、题材抽样（引经据典 32.2% / 音读注音 18.1% /, 地名考证 6.7% / 人名生平 6.4%）、最常被引注家与典籍（《括地志》927 次, 居首）、第 1 章三家注示例、数据完整性说明（对 wiki 1:1、对点校本 ≤ 2, 条/章）, labs/sanjia:, - 新增 README.md：本目录脚本索引与用法


## [451d1b3f31a5] (2026-04-22 06:43)
**三家注全量落地：v4 抽取修复漏条 + 100% 匹配算法 + 前端开关**

Files: scripts:, - 新增 parse_sanjia_notes_v4.py：三种标签对称宽松 regex，修复 v3 对, 集解/索隱的非贪 .*? 遇嵌套 <span> 时漏抽（丢失 ~57% 集解、~72% 索隱）, 全库抽取条目数：14042 anchors / 17825 items，对 wikisource 源 HTML 1:1 完全一致, data/notes（130 章 JSON）:, - 全量更新：条目数从约 6500 翻倍到 17825；源-我 1:1 对齐, 集解 6727，索隱 6040，正義 5058, docs/notes_cache（130 章简体缓存）:


## [4db9a2d0fd03] (2026-04-22 06:38)
**文档刷新：CHANGELOG 补 4/20-4/22、TODO 系统重构、README 核心成果对齐 v4.1**

Files: CHANGELOG.md:, - 新增 2026-04-22 条目：SKILL_01i OCR 影印古籍句读排版方法论 + 《读史记十表》首例, - 新增 2026-04-21 条目：18 commit 归档（白话翻译全库、三家注、别名搜索、邦国/官职分类、年表反思、外部语料入库等）, - 新增 2026-04-20 条目：成语〘※〙批量标注 + 日志补齐 + person.html 列退化修复, TODO.md:, - 新增"《读史记十表》句读与排版"优先任务 + 关联 SKILL_01i, - 新增"实体标注反思管线"状态汇总（人名/官职/地名/邦国/谥号五条线进展）, - 归档 2026-04-22 两大里程碑：白话翻译+三家注落地、OCR 句读工序开工


## [1c05e2f17f1b] (2026-04-22 05:44)
**别名模糊搜索落地 + 搜索系统 SPEC 化 + 发布脚本挂入索引构建**

Files: doc/spec:, - 新增 SPEC_搜索系统.md：索引结构、strip_markup 规则、客户端 API、UI 契约、别名模糊搜索设计（称谓检测算法 + 已知数据限制）, - 更新 README.md：SPEC 清单加入搜索系统, skills:, - 更新 SKILL_09d：190 → 108 行，瘦身为设计纲要（现状一览 / 能力分类 / 数据依赖 / 设计原则 / 歧义底线 / 下游入口），细节指向 SPEC, scripts:, - 新增 build_alias_index.py：双源合并（entity_aliases.json + entity_index.json）→ surface 变体表，排除 identity 类型，数据驱动称谓检测（≥2 强分量则剔除），输出 docs/data/alias-index.json, docs/js/search.js:


## [93cd6337385e] (2026-04-22 05:31)
**白话翻译全库精修：surface 翻译 + 成语渲染 + 消歧显示 + JSON 解析容错**

Files: scripts:, - 新增 translate_surface.py：批量把文言 surface 改写为白话, · 时间：岁→年（时长语境）、岁馀→一年多、十馀X→十多X、X日→X天、明日→第二天、终日→整天、岁时→每年按时, · 地名：江→长江、河→黄河、淮→淮河、济/汉/洛/渭/泾/泗/沂 加水后缀、雒→洛（全部含雒地名）, · 天文：太白→金星|太白、荧惑→火星|荧惑、辰星/岁星/填星/镇星 等古称 → 现代行星名消歧, · 典籍：六经简称 诗/书/易/礼/乐 → 全称消歧, · 身份：黔首/黎民/黎庶/黔黎 → 百姓消歧, · 自动清理 `〖T X|Y〗（Z）` 中 Z∈{X,Y} 的冗余解释括号


## [1bbe93ad6e63] (2026-04-22 04:43)
**史记 130 章白话翻译全库落地 + 消歧继承与演化机制**

Files: doc/translation:, - 新增 003-130 共 128 章白话文译文（PN 逐一对齐，空父级 PN 补齐占位）, - 表章 013-022 仅译散文部分，跳过表体, - 完整保留 18 类实体标注、动词/成语标注、消歧语法, - 对话统一半角引号, docs/translations:, - 重新生成 130 份章节 JSON，语义标注在 Python 端渲染为 HTML, - 白话模式消歧显示"surface（规范名）"格式（如 羽（项羽））


## [bf9a1fdf224e] (2026-04-22 04:21)
**三家注阅读选项落地：集解索隐正义行下展示 + 段落锚定**

Files: scripts:, - 新增 build_sanjia_cache.py：opencc t2s 把 data/notes/*.json 繁体笺注转, 简体缓存到 docs/notes_cache/，供前端快速加载, docs/notes_cache:, - 新增全 130 章 + index 的简体三家注 JSON 缓存（131 文件）, docs/js:, - 新增 sanjia-notes.js：加载缓存 → 章节全文拼接匹配（before+after 精确定位，, fallback 到 before_context ≥4 字符）→ 按 insertPos 映射回所在段落 → 插入


## [b77dbce53377] (2026-04-22 03:00)
**邦国分类首轮落地：11 类体系 + 侯国并入邦国 + 204 条 100% 分类**

Files: skills:, - 新增 SKILL_03k_邦国分类.md：11 类分类体系（上古方国/朝代/周代诸侯/秦末列国/汉诸侯王国/汉侯国/外邦/合称/泛称 + 3 条误标子类 tribe-mis/place-mis/split）, - SKILL_03k: L1-L5 pipeline 设计（L1 白名单 / L2 章节消歧 / L2.5 rulers.json + feudal_state_wordlist / L3 共现+三家注 / L4 字形启发式 / L5 并列传播）, - SKILL_03k: 明确朝代与合称为合法子类（非误标）；真·误标仅部族/地名/待拆分三条, - SKILL_03k: 明确"侯国也算邦国"—— 新增 cat-han-marquis 类与 cat-han-vassal 并列, - 更新 SKILL_03e_按类型反思.md：03e2 表格加入邦国行, kg/entities/scripts:, - 新增 classify_feudal_states.py：完整 L1-L5 分类 pipeline，rulers.json 类型守卫（外邦/秦末不叠加周代诸侯）


## [6bfcc6717884] (2026-04-22 02:56)
**人名分类反思清零 + person.html 4 列退化三重守卫**

Files: kg/entities/scripts:, - classify_persons.py: 新增 L4 姓氏前缀规则（姬/熊/姒/嬴）、含"太子/王子"规则、"国名+国名+爵号"模式, - classify_persons.py: L2 专题列传 1-ref 放宽（扩 13 章：067/105/110/113-116/119/121-129 等）, - classify_persons.py: 新增 L4.5 章节上下文兜底（世家/本纪/年表/汉代列传/封禅书/天官书/诸侯王年表）, - classify_persons.py: 新增 alias-only canonical 补全（启动时扫 entity_aliases.json 补入 persons 字典）, - classify_persons.py: 白名单批量补录 500+ 条（吴国先世谱系/楚王熊姓/汉功臣侯家族链/春秋战国大夫/孔门弟子/商山四皓/后妃/方士等）, - 成效：未分类 1319 → 0（占比 26.8% → 0.0%）, - build_entity_index.py: _assert_person_html_four_columns 扩为三重校验（结构 + 列行数一致 + 最低条目数≥5000）


## [d2e9dd70d8e0] (2026-04-21 21:11)
**谥号公消歧下游重建：年表 ruler 改消歧格式 + HTML/索引全库刷新**

Files: kg/chronology:, - 更新 year_ce_map.json：鲁定公等条目的 ruler 改为消歧格式（"鲁定公"→"定公|鲁定公"），新增 ruler_key 字段, docs/entities:, - 更新 index.html：人名 4554→4559 条目 / 36862→36985 出现；编年 884→888 条目, - 更新 person.html：含消歧 5943→5948、规范名 4559；刷新各拼音字母计数, - 更新 timeline.html：先秦早期 231→235；各年引用数随消歧微调, - 更新 search-index.json：同步, docs/chapters:


## [349d970ad920] (2026-04-21 21:06)
**SKILL_03e 按类型反思重构为父子结构 + 沉淀细分分类方法论**

Files: skills:, - 重写 SKILL_03e 为薄路由/总入口，区分两种场景（03e1 跨类型迁移 / 03e2 按类型反思纠错）, - 新增 references/SKILL_03e1_跨类型迁移.md：保留三阶段法（always/context/new_candidates），清理过时条目，标注仍 pending 的 TODO（〖^制度〗→〖:礼仪〗 ~500 处、〖=地名〗→〖◆邦国〗 残余）, - 新增 references/SKILL_03e2_按类型反思纠错.md：主线"发现误标→诊断→纠错"，含 8 种发现途径、3 类诊断（源头错/分类器错/边界模糊）、L1-L5 分层决策、R1-R7 反思节奏, - 更新 INDEX.md：登记 03e1/03e2，刷新日期至 2026-04-21，补齐其他新 skill 条目, doc/entities:, - 新增 实体细分分类与纠错方法论.md（1085 行）：沉淀自 2026-04 地名/官职/人名三条工作流，含六步法、L1-L5 框架详解、R1-R7 每轮动作、置信度函数、evidence 包、白名单审计、六条核心教训, - 更新 README.md：顶部加方法论指引，补齐地名反思/官职反思/人名反思 三个新子目录


## [2a3f4580a1ff] (2026-04-21 20:44)
**官职分类反思：新增级别分类 + 取消古爵 + 谥号公转人名消歧**

Files: kg/entities/scripts:, - classify_officials.py 新增 CAT_JIBIE 级别分类（20 条秩禄/位次通称：二千石/千石/长吏/佐史 等）, - classify_officials.py 取消 CAT_GUJU 古爵分类，移除 X公/X伯 古爵 suffix 启发式, - classify_officials.py 泛称迁出 31 条封君到爵位（孟尝君/平原君/春申君/武安君 等）, - classify_officials.py 王号迁出 22 条外邦王到外邦职（浑邪王/月氏王/楼兰王 等）+ 泛称王（大王/君王/天王/真王/假王）归泛称, - build_entity_index.py 更新 CSS 映射（新增 cat-jibie，删除 cat-guju）, kg/entities/data:, - 更新 entity_index.json（重扫 chapter_md 后的实体索引）


## [15acfccf7dd2] (2026-04-21 20:37)
**实体标注统计目录规整：新增 README + v4.1 报告 + 统计脚本**

Files: doc/entities/实体标注统计:, - 新增 README，说明两条口径（tagged.md 原始扫描 vs index.html 别名合并）与生成方法, - 新增 实体标注统计报告_v4.1.md（总计 15,141 条目 / 126,577 出现，官职 −22.1% 迁出至身份）, - 新增 每周实体数量统计.md（从 data/ 迁入，补入 04-20 行 + 04-17/04-20 差异表）, - 更新 v3.0 / v4.0 报告：去除 ===== 分隔符，改用 markdown 标题；头部提示指向 v4.1, scripts:, - 新增 generate_entity_stats_report.py：固化 v4.x 报告的扫描逻辑（正则剥离消歧 | 后缀，按规范名去重），支持 --version/--stdout/--json, skills:


## [f6da11a81eb1] (2026-04-21 19:52)
**全库知识索引重建：官职误标全清零 + HTML/索引全量刷新**

Files: kg/entities/data:, - 修复 official_confidence.json 8 条 float 格式错误（佐弋/监/直指使/右/轻车将车/渠/右贤/正）转为 dict {cat: conf}, - 更新 shihao_index.json / verb_index.json（重建谥号与动词索引）, docs/entities:, - 重建 24 个实体 HTML（person/place/official/time/dynasty/feudal-state/institution/tribe/identity/artifact/astronomy/biology/quantity/mythical/book/ritual/legal/concept + 4 动词类）, - official.html 砍掉 3600 行：人名误标/身份误标/谥号误标/误标 共 296 条全清零, - timeline.html 精简 12000 行：873 年份、3082 事件, - 更新 index.html 实体首页


## [7c3578b360d9] (2026-04-21 17:23)
**015 六国年表深度反思补标 + 秦始皇段 12 处年份补句号**

Files: chapter_md:, - 015 六国年表：人名补标（屈饨、桑君、𪸩|煇、晁/改/操/章 等庶长、英/错/腾/景伯/建/斯离/桑、高/婴）, - 015 六国年表：地名补标（巫、怀城、垣、衍、郕、都、庞、庞戏城、阿旁、温）, - 015 六国年表：邦国/家族补标（莒、杞、夏、范）, - 015 六国年表：身份/名物/数量补标（黔首、腊、嘉平、三十六郡、三十四县、三十万、列城九）, - 015 六国年表：秦始皇 27-37 年及二世 2、3 年共 12 处年份后补句号, - 015 六国年表：时间标注纠错（大索二〖%十日〗 → 〖%二十日〗）, - 005/031/034/036/037/040/043/045/046/047/065/069/073/079/080/086/088/094/114/130：同步消歧修正


## [8d6f96d840ed] (2026-04-21 10:23)
**修复 10 章年表 CSS 路径错误 + 渲染器加硬约束**

Files: docs/chapters/:, - 修复 013-022 年表 HTML 的 ../../css/ → ../css/，../../js/ → ../js/, （commit d018ab3f 渲染时误引入多一层 ..，GitHub Pages 加载 CSS 失败）, render_shiji_html.py:, - 更新 默认输出路径改为 docs/chapters/，不再落在源 .md 同级目录, - 新增 输出路径必须位于 docs/ 子树内的硬约束（越界直接抛 RuntimeError）, - 新增 CSS 相对路径解析后必须指向存在文件的校验, - 删除 旧的 try/except 静默回退分支（是原 bug 的温床）


## [42f55918b31a] (2026-04-21 09:11)
**成语 HTML 渲染优化 + 055 留侯世家点校**

Files: scripts/:, - render_chengyu_html.py：索引标签与位置链接添加章节号前缀（"001 五帝本纪"）；, 关键词加粗改按内部标点（，、；。）分句拆分，兼容"车同轨，书同文"等多句式成语, data/:, - chengyu.json/.md：加入孺子可教标注, - chengyu_summarized.json/.md：运筹帷幄等总结性条目刷新（PN 映射 + 整句上下文）, kg/:, - vocabularies/data/史记成语典故.md：055 留侯世家段落微调


## [c637dcd00391] (2026-04-21 08:38)
**成语识别工作流：第二轮反思 + 词典扩充 + 双轨数据架构**

Files: chapter_md/:, - 更新 36 章标注：实体/动词→成语整体重写（完璧归赵/四面楚歌/鸿鹄之志等 54 处），去除非成语短标（画一/智囊/凿空/不食言）, - 新增手工标注：孺子可教、不食周粟、扬扬自得、不可胜数、养虎自遗患消歧, kg/vocabularies/data/史记成语典故.md:, - 修正误归属（唇亡齿寒/过犹不及/悬梁刺股/狡兔三窟 从史记剔除）, - 迁章：当断不断→052，以貌取人→067，重足而立→120, - 新增：055 留侯世家段落、061/062/092 点校条目, - 基于《中华成语大词典》交叉搜索扩充 194 条至 547 条


## [21abcf33ef4a] (2026-04-20 18:11)
**修复 person.html 3 列退化：build_entity_index 补齐 4 列生成路径**

Files: kg/entities/scripts:, - build_entity_index.py: 新增 build_person_rows 共用辅助函数（别名行 + 未覆盖规范名）, - build_entity_index.py: main 里 person 类型改走 generate_person_page，不再被 generate_type_page 覆盖为 3 列, - build_entity_index.py: 新增 _assert_person_html_four_columns 守卫，缺 entry-canonical 列直接抛错, - rebuild_entity_htmls.py: 复用 bei.build_person_rows，删除本地重复实现；写盘前调用同一守卫, docs/entities:, - person.html: 重建为 4 列（surface｜规范名｜标签｜出处），5817 条 / 4430 规范人名, docs/data:


## [b6d15698f2c7] (2026-04-20 18:05)
**补齐 04-15 ~ 04-19 工作日志 + CHANGELOG + 清理 0 提交空日志**

Files: logs/daily:, - 新增 2026-04-15.md（第三轮079-130收尾+第四轮001-020启动+散文集43篇索引，10次提交）, - 新增 2026-04-16.md（第四轮021-080推进+君号索引85条+散文集扩至92篇+全文检索，12次提交）, - 新增 2026-04-17.md（第四轮全书闭环+引文索引199典籍+避讳专题379处+标注覆盖率体系，16次提交）, - 新增 2026-04-18.md（官职21类+地名14类分类体系+置信度函数SKILL_08f+v4.0统计，12次提交）, - 新增 2026-04-19.md（人物分类树3682人+修辞标注层〘※〙+/msg skill，12次提交）, - 删除 2026-03-06.md、2026-03-27.md、2026-04-07.md ~ 2026-04-12.md（8 个 0 提交空日志）, - 更新 INDEX.md：补齐 04-15 ~ 04-19 条目，更新总计 37 个工作日


## [a1b42e386458] (2026-04-20 08:20)
**成语〘※〙标注全量处理：新增批量脚本 + 更新50章标注 + 重建HTML**

Files: scripts:, - 新增 annotate_chengyu.py：批量为001-129章添加成语标注, - 新增 extract_chengyu_tagged.py：从标注文件提取成语数据, - 更新 compute_annotation_coverage.py、lint_text_integrity.py、lint_symbol_conflicts.py、semantic_tags.py、build_search_index.py：兼容成语标注层, chapter_md:, - 更新 50章 .tagged.md：批量添加〘※〙成语标注, data:, - 更新 chengyu.json / chengyu.md：从标注文件重建成语数据


## [552f6c05f695] (2026-04-20 03:16)
**新增本地 skill：/msg 生成 git 缓存区中文提交消息草稿**

Files: .claude/skills:, - 新增 msg/SKILL.md：定义 /msg 指令，只分析缓存区、不执行 git add/commit、输出中文提交消息草稿


## [d678214226cf] (2026-04-20 03:15)
**修复标注错误 + 重建实体索引**

Files: chapter_md:, - 修复 004 周本纪：〖=泽〗 → 泽（泛指，非专名）, - 修复 015 六国年表：〖=城〗 → 城（泛指）, - 修复 044 魏世家：〖=垝〗〖=津〗 → 〖=垝津〗（分拆地名合并）, - 修复 051 荆燕世家：〖$十馀〗〖=县〗 → 〖$十馀县〗（数量短语修正）, - 修复 073 白起王翦列传：〖=寝〗 → 〖=寝|寝邑〗（补消歧）, - 修复 117 司马相如列传：去除洲淤、平陵侯的误标, kg/entities:


## [367443d6c126] (2026-04-20 03:10)
**地名索引多轮反思：修复误标、分类清理、脚本兼容新别名格式**

Files: kg/entities/data:, - place_categories.json：修正误标7处（县/城/川/泽/津/洲淤/平陵侯）, - place_categories.json：清理郡（146→130）、州（21→13）、国家（52→37）中的错误分类, - place_categories.json：合并宫室+苑囿→城邑，神话地理→虚构, - place_confidence.json：同步以上分类修正, kg/entities/scripts:, - build_entity_index.py：兼容 entity_aliases.json 新格式（list of objects）, - fix_broken_tags.py：同上兼容修复


## [7f2364ce4c5e] (2026-04-20 03:08)
**修复修辞标注渲染问题**

Files: render_shiji_html.py:, - 修复单引号替换 raw string 中 \' 输出字面反斜杠的 bug, docs/css/shiji-styles.css:, - .idiom 改用 text-decoration dotted，替代 background-image tile 对齐方案, 原方案红点无法与汉字逐一对齐, docs/chapters/130_太史公自序.html:, - 重新生成，消除 \' 符号


## [5e2f528cfdbc] (2026-04-20 03:00)
**新增修辞标注层〘※〙：成语实验标注 + HTML 朱批圈点渲染**

Files: 标注层设计:, - 新增 SKILL_02j_修辞标注.md：三层框架（实体/修辞/事件），〘〙括号，※=成语, - 更新 SKILL_01g：补充修辞层为 §2.2.2，三层并列说明, - 更新 skills/INDEX.md：添加 02j 条目, - 更新 CLAUDE.md：三层标注互斥规则, 130章实验:, - 标注 16 处成语：移风易俗、名山大川、运筹帷幄 等, - 消歧 6 处：殊途同归、世易时移 等（史记为出处者不加|）


## [65d2ee598c28] (2026-04-20 02:21)
**人物分类树扩充：1832 → 3682 人 + 时序排序 + 4 新概念**

Files: kg/taxonomy/person.ttl:, - 新增 1850 人实例（insert_missing_persons.py 自动插入，来自 person_categories.json）, - 新增 4 个概念节点：地方官、平民刑徒、家臣门客、先秦宗室, - 为全部 134 个 owl:Class 写入 :order 时序属性（add_class_order.py）, - 真实未分类缺口：2174 → 1061（高频 ≥50 次全部入树）, docs/kg/person_tree.html:, - 子节点按 :order 时序排序（上古→夏→商→周→春秋→战国→秦→楚汉→汉初→汉中后）, - 顶部新增 AI 自动生成免责声明


## [600e6aae3850] (2026-04-20 02:04)
**person.html 重建为四列：surface / canonical / 标签 / 出处**

Files: docs/css/entity-index.css:, - 新增 .entry-canonical 列（140px，规范名专用，surface≠canonical 时显示）, - 新增人名 15 类身份配色（cat-emperor / cat-ruler / cat-consort 等）, 及对应 cat-chip active 状态, - 响应式布局（≤640px）：grid-template-rows 声明 3 行；, 地名/官职默认 entry-category 行2；, body.person-index 覆盖为 entry-canonical 行2 + entry-category 行3；, entry-right 改用 grid-row: 1/-1 自动跨越所有行


## [dc6a55573be1] (2026-04-19 18:11)
**人名分类第三轮反思：L2/L3 扩展 + 白名单批量，未分类 1461 → 1319**

Files: classify_persons.py:, - L2 新增 067_仲尼弟子列传 → 学者文士（+21）, - L3 新增模式：幸臣/宦者/侍医 → 近臣奇人, - EXPLICIT_EMPEROR：帝俈/汉宣帝/隐王等 +5, - EXPLICIT_RULER：杞国君主系列/吴臣/毋知/康叔封等 +16, - EXPLICIT_CONSORT：嫘祖/燕后/大任/郑袖/魏媪/卫媪等 +12, - EXPLICIT_CHANCELLOR：祝午/赵郝/司马靳-昌-无泽链/乐叔/冯敬等 +55, - EXPLICIT_SCHOLAR：驺奭/石申/鲋/颜路/樊迟/徐延徐襄等 +10


## [4e9fe1b37ac9] (2026-04-19 18:09)
**人物分类树：补全夏朝帝王 + 重命名 SKILL_06e**

Files: kg/taxonomy/person.ttl:, - 夏类补入 9 位缺失帝王：少康、后帝相、帝槐、帝芒、帝泄、帝扃、帝廑、帝皋、帝发, - 修正夏后帝启、夏桀归类（夏代→夏）, - 总实例数 1825 → 1828, kg/taxonomy/person_taxonomy.md:, - 重生，夏类 7人→18人, skills/SKILL_06e_概念分类树构建.md:, - 重命名自 SKILL_06e_分类树总结.md


## [93a1a1be64ee] (2026-04-19 18:08)
**人物分类树：从 person.ttl 自动生成可交互树（130 类 / 1824 人）**

Files: docs/kg/:, - person_tree.html: 完整重写，由 build_person_tree_html.py 从 TTL 生成, - 9 大分支（王室/臣/策士/诸子百家/社会人物/方术/外邦/虚构人物/疑似误标）, - details/summary 折叠树，前两层默认展开, - 搜索框（类 + 人名）+ 展开全部/折叠/重置, - 人物芯片含全文出现次数，计数标签区分子树总数和直接实例, kg/taxonomy/scripts/:, - build_person_tree_html.py: 新增，解析 person.ttl → docs/kg/person_tree.html


## [2eb14ebdf5aa] (2026-04-19 17:44)
**人物分类体系：SKILL_03j 人名分类 + 概念分类树 + 别名 4 列结构**

Files: skills:, - 新增 SKILL_03j_人名分类（16 类身份分类 + L1-L5 决策链，仿 03h/03i 工作流）, - 新增 SKILL_06e_分类树总结（已有本体的增量维护：缺口分析→别名归并→归类→TTL 自洽→重生 MD）, - 更新 SKILL_03b_人名消歧：别名 4 列结构（3322 条 / 550 歧义短名）、Top 15 歧义表、v3.0 时间线, - 更新 SKILL_06 子工序表，接入 06e, 数据:, - 新增 person_categories.json（3118 人已分类，两轮反思：将相 1155 / 诸侯君主 791 / 宗室 389 / 帝王 219）, - 新增 person_confidence.json、alias_conflicts.json（585 条歧义短名）


## [d6781d49a412] (2026-04-18 16:57)
**官职分类第二/三轮反思：全量覆盖 + 细分误标（18→21 类）**

Files: skills:, - SKILL_03i 分类体系扩至 21 类：新增 家臣/人名误标/身份误标/谥号误标/待拆分, - 迭代日志追加 5 轮规则累积, 脚本:, - classify_officials.py 大规模扩充：, · 第二轮：规则扩充落地，未分类 260 → 0, · 第三轮：新增 EXPLICIT_IDENTITY_MIS/EXPLICIT_SHIHAO_MIS/EXPLICIT_NEED_SPLIT 白名单, · 新增 EXPLICIT_JUNLI_VASSAL + 动态 _is_vassal_official()：汉诸侯国官强制归郡国长吏


## [f23377bd69a4] (2026-04-18 16:26)
**官职实体分类体系：仿 SKILL_03h 地名分类工作流（18 类 + 多标签）**

Files: skills:, - 新增 SKILL_03i_官职分类：18 类 + L1-L5 流水线 + 迭代日志, 脚本:, - 新增 classify_officials.py：L1 白名单 + L2/L2.5 章节+汉书百官表 + L3 共现 + L4 后缀 + L5 并列传播, - 新增 extract_hanshu_baiguan.py：从汉书卷十九提取 116 项白名单, - 新增 dump_blank_officials.py：未分类条目上下文导出, - 新增 rebuild_official_html.py：仅重建 official.html, - 更新 build_entity_index.py：分类徽章通用化（支持 place + official）


## [7df4ada9b61e] (2026-04-18 15:50)
**新增 SKILL_08f 置信度函数设计 + 按章反思规律库 v2 升级**

Files: 新增 Skill:, - skills/SKILL_08f_置信度函数设计.md: 通用置信度函数设计方法论, (反思归纳→分层信号→阈值标定)，含地名分类三阶段实例, 规律库升级 v1 → v2:, - skills/references/SKILL_03c1-v2-rules.md (新增，1098 行), · 按章反思规律库 v2 压缩版，134 条规律, · 8 个子区划分：A.0 红线 / A.1-7 分类 / B 邦国氏族 / C 单字消歧 /, D 领域专项 / E 格式残留


## [d43be851da14] (2026-04-18 15:44)
**地名分类反思第四-七轮：梯度策略 + 置信度 UI + 白名单审计**

Files: 反思档案 (doc/entities/地名反思/):, - 新增 第四轮_策略.md：梯度资源策略（置信度越低投入越多，T0-T4）, - 新增 第四轮_反思报告.md：T4 批次 17 条领域知识修正 + 5 条 Agent 深研, - 新增 第五轮_反思报告.md：T3 Agent 批次 + 徽章置信度 UI 实现, - 新增 第六轮_反思报告.md：T1(≥0.90) 抽样质量保证，修正 HAN_VASSAL, 侯国/王国概念混淆 9 条, - 新增 第七轮_反思报告.md + 第七轮_白名单审计.md：全量 910 项, EXPLICIT_* 静态审计，5 条明确纠错


## [c9156fe2971b] (2026-04-18 12:56)
**地名分类第三轮反思：证据富化 + 规则微调**

Files: 证据基础设施 (kg/entities/scripts/):, - 新增 build_evidence_bundles.py：为每个 place 构建证据包, · 上下文窗口：chapter_md 中前后各 30 字 × 6 处, · 共现实体：同句范围内的其它 tag (官职/人名/制度/动词 等), · 三家注段落：裴骃/司马贞/张守节注释中的相关片段, - 新增 analyze_evidence.py：基于证据包扫描三类信号, · 三家注关键词 (X县/X山/X水/X国 等 16 种), · 共现官职 (太守/令/丞 等 → 推断郡县级)


## [215fa7c5c054] (2026-04-18 12:43)
**地名分类第二轮反思：源头修正 + 虚构分类 + 置信度函数**

Files: 源头修正 (chapter_md/):, - 新增 fix_source_mislabeled.py：dry-run + --apply 两种模式, - 移除 29 处"误标"tag（乾封/五帝/善置/水滨/室/平陵侯/湘君/深泽侯/须如/, 贰师/青波/清波 等，全部为典故/官号/修辞虚指）, - 拆分 20 处"待拆分"复合地名（新丰鸿门→新丰+鸿门、泰山梁父→泰山+梁父, 等，涉 25 个章节）, - 保留全部原文汉字，仅改动 〖= 与 〗 标记, 分类体系 (kg/entities/scripts/classify_places.py):


## [6da9b48b5c62] (2026-04-18 11:58)
**地名分类体系：新增 place 地段二级分类（14 类 + 多标签）**

Files: 分类器 (kg/entities/scripts/):, - 新增 classify_places.py：10 层级分类（L1 显式白名单 / L2 侯者年表 /, L2.5 汉书地理志 / L3 动词+三家注上下文 / L4 后缀启发式 / L5 并列传播），, 支持多标签输出 [cat, cat, ...]，覆盖率 2116/2116, - 新增 extract_hanshu_dili.py：从 corpus/other/汉书.txt 解析 104 郡 + 1049 县, - 新增 dump_blank_places.py：未分类条目上下文导出（支持 --轮次参数）, - 新增 rebuild_place_html.py / rebuild_entity_htmls.py：免扫描快速重建, - 更新 build_entity_index.py：新增 PLACE_CATEGORY_CSS、多徽章渲染、


## [438acefe8592] (2026-04-18 11:24)
**散文集 HTML 按句切分长段 + 专项索引分项数量**

Files: scripts/render_sanwen_html.py:, - 新增 _split_long_para：显示文本超 300 字的段落按 。！？ 切分，每句独立成段, - 句末标点连同后随闭合引号/括号（"'」』)）作为整体边界，避免 。" 被切开, - 新增 _rescue_orphan_close_quotes：源数据将 " 孤立放在 [N] 段号行的情形，, 将段首闭合引号挪回上一段末, - 新增 _display_chars（保留实体名的显示长度）用于切分阈值判断, docs/special/sanwen.html + sanwen.pdf:, - 按新逻辑重新渲染；最长单段 1268 → ~180 字


## [0ba243768eb1] (2026-04-18 10:00)
**第四轮反思汇总分析 + 全库实体/动词数量统计更新 v4.0**

Files: doc/entities/第四轮反思汇总分析/ (新增):, - 新增 第四轮按章实体反思总结报告（130章，~8,684处修正，规律库100→134条）, - 新增 第四轮反思_新规律建议汇总（34条入库规律 + A74/A95/A87/A110 三条修订）, - 新增 第四轮反思_SKILL更新建议（SKILL 更新实施方案）, doc/entities/实体标注统计/:, - 新增 实体标注统计报告_v4.0.md（18类名词 + 4类动词，15,331 条目 / 126,101 次标注）, - 更新 v3.0 标注已被 v4.0 取代, skills/:


## [26388a20a7c3] (2026-04-18 05:44)
**第四轮实体反思全部完成：实体索引 + HTML 全书重建**

Files: kg (核心数据重建):, - entities/data/entity_index.json:, 实体条目 17,988 → 18,062（+74）, 出现次数 126,881 → 129,164（+2,283）, 23 类实体（18 名词 + 4 动词 + 1 复合）, - disambiguation_map.json: 对应消歧映射同步, - chronology/data/: reign_periods · year_ce_map · year_state_map, 三张纪年表联动更新


## [973dcc28035e] (2026-04-18 05:41)
**字级词性分析 v2：去重 + 补高频字 + 新增歧义字 Lint**

Files: scripts/pos_analysis.py:, - 修路径：ROOT 常量替换老硬编码 /home/baojie/work/shiji-kb/, - 字表清理：去重 15 处重复（忠/尤/甚/汝/或/被 组内；又/则/即/, 与/立/徙/迁/贬/授 跨组）, - 字表增补：发语词 盖/唯/惟 · 否定 靡 · 范围 各 · 时序 始 ·, 政治动词 免/黜/谪 · 军事 屠/袭 · 仪态 拜/跪 · 情感 哀/泣/伤 ·, 言说 议/道 · 位移 涉/渡 · 形容 敬/恭/让 · 数量 半 · 量词 镒/钧, - 新增 AMBIGUOUS_CHARS = {臣,君,子,夫,卿,公,王}：既虚既实的


## [e9feb7870fed] (2026-04-18 05:38)
**字级词性分析 v2：去重 + 补高频字 + 新增歧义字 Lint**

Files: scripts/pos_analysis.py:, - 修路径：ROOT 常量替换老硬编码 /home/baojie/work/shiji-kb/, - 字表清理：去重 15 处重复（忠/尤/甚/汝/或/被 组内；又/则/即/, 与/立/徙/迁/贬/授 跨组）, - 字表增补：发语词 盖/唯/惟 · 否定 靡 · 范围 各 · 时序 始 ·, 政治动词 免/黜/谪 · 军事 屠/袭 · 仪态 拜/跪 · 情感 哀/泣/伤 ·, 言说 议/道 · 位移 涉/渡 · 形容 敬/恭/让 · 数量 半 · 量词 镒/钧, - 新增 AMBIGUOUS_CHARS = {臣,君,子,夫,卿,公,王}：既虚既实的


## [ab37c14ef075] (2026-04-18 05:36)
**新增引文索引专项：199种典籍 · 三级分类 · 覆盖84章**

Files: data (新增):, - citations.json/md：以〖{典籍〗实体标签为主线的全书引用清单, 199 种典籍 · 引文 38 条 · 提及 499 条 · 疑似概念 61 条, · 泛引（语/谚/野语/鄙语）41 条 · 覆盖 84 章, - 分类：六经 · 诗经/尚书/易经篇章 · 经传 · 诸子 · 兵家, · 辞赋 · 史籍, scripts (新增):, - extract_citations.py：三级分类提取


## [21270f443ae2] (2026-04-18 05:33)
**新增事故复盘文档 + rescue 脚本归档为通用 git 恢复工具链**

Files: doc/incidents (新增):, - 2026-04-17 事故复盘：50 章 tagged.md 丢失与恢复, - 精确定位根因（reflog 追踪）：amend 已推送 commit, f957237b → 0d03260d 后 git pull --tags 在 checkout, 阶段覆盖未提交的工作区内容, - 含 5 步恢复 playbook 与长期防御建议, scripts (新增 3 个通用 git 恢复工具):, - git_lost_found_extract.py（从 .git/lost-found 按章提 blob）


## [6c7944e094cc] (2026-04-18 04:36)
**新增标注覆盖率量化体系：字级统计 + 候选实体发现 + 配套 skill**

Files: ## 统计分析工具（scripts/）, 新建:, - compute_annotation_coverage.py (227 行)：扫描全书计算汉字级标注覆盖率, - 输出：总字数 / 已标注 / 未标注 / 各类型分布, - 支持与历史数据对比, - find_candidate_entities.py (270 行)：基于词频与上下文挖掘未标注候选实体, - 输出单章 TSV + 全局 summary, - analyze_error_patterns.py (514 行)：标注错误模式扫描（嵌套/边界/旧格式）


## [f846295ab6a2] (2026-04-18 03:20)
**新增史记避讳改字专题：8 条规则 + 379 处实例全书扫描**

Files: data:, - taboo_characters.rules.json：8 条避讳规则（7 帝讳 + 1 家讳 + 2 疑似）, - 汉高祖讳"邦"→"国"（156 处 41 章）, - 汉文帝讳"恒"→"常"（152 处 51 章）, - 汉景帝讳"启"→"开"（21 处 14 章）, - 汉武帝讳"彻"→"通"（28 处 9 章）, - 秦始皇讳"政/正"→"端"（2 处 1 章）, - 司马谈家讳"谈"→"同"（19 处 6 章）


## [c9616bdf63ab] (2026-04-18 03:02)
**建立 04f1 动词规律库 + 03c1 扩展 6 条新规律（A111-A116）**

Files: skills/references/SKILL_04f1-rules.md (新建, 648 行):, - SKILL-04f 动词标注的配套规律库，对齐 03c1 模式, - 8 类动词体系：V.1 军事 ⟦◈⟧ / V.2 刑罚 ⟦◉⟧ / V.3 政治 ⟦○⟧ /, V.4 经济 ⟦◇⟧ / V.6 祭祀 ⟦⧗⟧ / V.7 言说 ⟦◎⟧ /, V.8 家族 ⟦♂⟧ / V.9 位移 ⟦⇨⟧, - V0 红线：A70 同步（严禁修改动词格式）, - V5 补标候选清单（第一档 14 词 620 处 / 第二档 7 词 1150 处）, - 关键实战教训：V10a 所食分化、V13a "X兵/X卒" 禁标


## [f1a8a668977c] (2026-04-18 02:53)
**君号索引补全 7 条封号人名 + 修复 JSON 语法**

Files: data/jun_titles.json:, - 补全 7 条 name="不详"的封号人名, - JUN-020 代成君 → 赵周（伯鲁之子，据《赵世家》）, - JUN-054 奉春君 → 刘敬（原名娄敬）※ 修正原误标"叔孙通", - JUN-055 稷嗣君 → 叔孙通（据《刘敬叔孙通列传》）, - JUN-057 临平君 → 靳歙（据《傅靳蒯成列传》）, - JUN-066 鄱君 → 吴芮（据《东越列传》）, - JUN-067 闽君 → 摇（东海王）（据《东越列传》）


## [4204a10e0d73] (2026-04-18 02:52)
**散文集 092 段 6 条目改名"韩信汉中对"并重建**

Files: data:, - 更新 sanwen_manifest.json: 092 淮阴侯列传段 6 title, 由"韩信论项羽汉王优劣"改为更著名的"韩信汉中对"（范围未变，[6-6]）, - 重建 sanwen.{json, md}（92 篇总量不变）, docs/special:, - 重新渲染 sanwen.{html, pdf, json, md}


## [0d03260de128] (2026-04-17 05:55)
**第四轮实体反思HTML重建 + 新增君号索引专项**

Files: docs/chapters:, - 130篇章节HTML重建（反映081-130标注更新）, docs/entities:, - 全部实体索引页重建（person/official/identity等23类）, kg:, - 更新 entity_index.json、disambiguation_map.json, - 更新年表数据（reign_periods/year_ce_map/year_state_map）, 新增君号索引:


## [f54d09e92abb] (2026-04-17 05:09)
**散文集扩容至92篇 + 排列重构 + 字数标注**

Files: 散文集（56→92篇 · 覆盖40章 · 44,983字）:, - 新增"谏言"类型（15篇）：皋陶谟/祭公谋父/召公止谤/触龙说赵太后等, - 苏秦合从五国（5篇）、张仪连横五国（5篇）, - 韩非子说难、须贾说穰侯、春申君说秦昭王, - 范睢上秦昭王书、范睢说昭王三事、虞卿赂齐制秦, - 038 箕子陈洪范扩至完整九畴[9-19], - 130 六家要旨合并为完整一篇、论六经扩至[27-35], - 移除107魏其灌夫之死（叙事非散文）


## [1a9feaadca7b] (2026-04-17 01:52)
**散文集扩容重建（56→76篇）+ 谥号消歧规则**

Files: 散文集:, - 新增"谏言"类型（15篇）：皋陶谟/祭公谋父/召公止谤/触龙说赵太后/冯唐论将等, - 策论新增：胡服骑射论/蔡泽说范睢/商鞅变法三辩/韩信论项汉优劣等, - 130 司马谈论六家要旨合并为完整一篇[7-17]，论春秋与六经扩至[27-35], - 038 箕子陈洪范扩至完整九畴[9-19]，类型改为谏言, - 移除107魏其灌夫之死（叙事非散文）, - 覆盖38章，7种类型, scripts:


## [073a157799e2] (2026-04-16 23:38)
**全书段落格式规范化 + 回车规则脚本与Skill**

Files: scripts:, - 新增 split_lineage_paragraphs.py：四路径自动检测平行结构段落并按句号拆行, - parallel: 骨架相似度检测（世系链、封国概述等）, - enumeration: 密集命名列举（曰密度检测）, - chronicle: 纪年编年（时间标注密度检测）, - short-list: 极短句列举（龟策列传占卜条目等）, skills:, - 新增 SKILL_02a2_回车规则.md：段落内换行标准（含骨架算法说明）


## [fdfa0070fd17] (2026-04-16 14:08)
**加入全文检索 + 重排首页头部 + 更新项目简介数据**

Files: docs:, - 新增 index.html 搜索框（h1 下方，带放大镜图标，680px）, - 新增 "项目简介 ▼" 触发器放入 h1 右侧，折叠时完全隐藏, - 修复 .section-header h2 被全局 h2 覆盖导致的本纪/世家等标题不可见, - 更新项目简介统计：标注 123,106 次、段落 9,588、事件 3,197、关系 7,637、实体索引 14,186、别名 591、消歧 4,287、字数 57.7 万, - 新增 search.html 全部结果页（50 条/页，带 « ‹ 1 2 3 › » 分页，URL ?q=&page=）, docs/js:, - 新增 search.js：导出 window.ShijiSearch（loadIndex/searchAll/makeSnippet/chapterUrl）


## [a61f96c9841f] (2026-04-16 13:23)
**第四轮按章反思 021-030 + 八书深度系统反思**

Files: chapter_md (021-030):, - 021 王子侯表（8 年号消歧）, - 022 将相名臣表（~180：28 年号+10 漏标+80 深度+50 侯号切分+6 补注）, - 023 礼书（10 群体称谓）, - 024 乐书（10 乐名•+孔子@）, - 025 律书（41：12 地支+五音21+方位词+旋玑玉衡）, - 026 历书（207：26 年号+岁阳岁阴古名 160+历法 17+干支对应 4）, - 027 天官书（76：14 基础+56 深度+6 五行）


## [838cb974fab5] (2026-04-16 04:09)
**第四轮按章反思 011-020 + 全书批量清理 + 规律库扩充**

Files: chapter_md (011-020):, - 011 孝景/012 孝武（171）/013 三代世表/014 十二诸侯表（978=32+646+300）, - 015 六国表（11+699）/016 月表（6+17+138）/017 汉诸侯王表（19+11）, - 018 功臣侯表（7+406）/019 惠景侯表（1+11）/020 建元侯表（22+49）, - 104 田叔列传军事动词补注（15）, - 093 韩王信标注统一（〖@韩信〗/〖◆韩〗王〖@信〗→〖@韩王信〗；〖@信〗→|韩王信）, 全书批量清理:, - 88 处〖?{黄帝|高辛|契|后稷}〗→〖@〗（13 章）


## [3bb9ed3bd1fa] (2026-04-16 02:41)
**第四轮按章反思 001-010 章 + 规律库重构**

Files: chapter_md (001-010):, - 完成第四轮按章实体反思, - 累计修正 ~180 处（时长/纪年消歧、群体补标、人名消歧、, 帝王自称统一#身份、讳称拆分等）, - 004_周本纪 pilot 79 处 |纪年 显式消歧, - 009/010 单字名密集消歧（刘氏诸王 / 刘兴居 / 柴奇等）, doc/entities/第四轮按章实体反思:, - 新增 11 份章节报告（001-010 + SKILL_03c1 去重归位审查）


## [930267e19f46] (2026-04-16 01:00)
**重建实体索引与章节HTML，应用「制度→名物」类型重命名**

Files: docs/chapters（130章 HTML 重新渲染）:, - 全部章节 HTML 同步更新：实体类型 ^ 标签 title 由「制度」更新为「名物」, - 同步 SKILL-03c1 规律应用后的标注修正（亲属/身份归类、人名消歧、群体称谓等）, docs/entities（实体索引页重建）:, - 各类型实体页全量重建（artifact/astronomy/biology/book/concept/dynasty/feudal-state/identity/institution/legal/mythical/official/person/place/quantity/ritual/time/timeline/tribe）, - institution.html 标题与描述更新为「名物」, - 动词类页面（verb-military/verb-penalty）同步更新, kg（知识图谱数据更新）:


## [ae0df0ab822b] (2026-04-15 15:19)
**散文集扩充至56篇：新增名篇书信/策论，优化Scanner与标题**

Files: scripts:, - scan_sanwen_candidates.py: 触发器兼容 〖•书〗/〖•诏〗/〖•疏〗 tag-wrap, （修复 080 乐毅书等 5 处漏检）；新增"上书言"、"从狱中上书"、, "乃为书…书曰"、"作书曰"等模式；H2 模式扩展 书谏/书谕/射…书, - build_sanwen_manifest.py: 新增 MANUAL_ENTRIES 去重逻辑（覆盖同, 位置 auto 条目）；扩充 DROP/END_OVERRIDE/RENAME, data / docs/special:, - 散文集从 43 篇扩充至 56 篇


## [0d2720b27996] (2026-04-15 14:28)
**docs(logs): 补齐04-08至04-14工作日志并同步CHANGELOG/INDEX**

Files: logs/daily:, - 新增 04-08 ~ 04-12 五日太史公曰无提交日志, - 新增 04-13 实体CSS v5.7+典籍渲染修复日志, - 新增 04-14 白话翻译系统+43章第三轮反思日志, - 更新 INDEX.md：补齐3月末及4月所有有提交日条目, CHANGELOG.md:, - 补齐 04-06 ~ 04-14 条目，列出所有相关commit id


## [c50b7b35446a] (2026-04-15 12:03)
**新增散文集专项索引：43篇独立文章（诏令/奏疏/书信/檄文/策论/议论）**

Files: scripts:, - 新增 scan_sanwen_candidates.py 扫描 130 章的触发短语与 H2 标题, - 新增 build_sanwen_manifest.py 精选 manifest（DROP/RENAME/END_OVERRIDE 规则）, - 新增 extract_sanwen.py 按段落区间抽取并去除 ::: 围栏、> 引用、## 小标题, - 新增 render_sanwen_html.py 渲染 HTML/PDF（段落化，无首行缩进）, - 新增 dump_dropped_sanwen.py 导出被剔除条目供审阅, data:, - 新增 sanwen_manifest.json（43 条精选）


## [e28c320f3071] (2026-04-15 06:56)
**docs(entities): 重建实体索引并更新章节实体标注**

Files: docs/chapters:, - 更新 058/071-077/084/090/096/103/108/114-116/127-128 等章节实体标注, docs/entities:, - 更新各类实体页面（person/place/identity/official/legal/artifact/biology/concept/time/timeline/quantity 等）, - 更新 verb-military、verb-penalty 动词实体页面, - 更新 index.html 索引, kg:, - 重建 entity_index.json


## [eec77d58ff9e] (2026-04-15 04:08)
**docs(entities): 重建实体索引，新增动词类实体页面**

docs(entities): 重建实体索引，新增动词类实体页面
  docs/entities:
  - 新增 verb-military.html、verb-penalty.html、verb-political.html 三类动词实体页面
  - 更新各类实体页面（artifact/book/concept/identity/place/time等）
  kg/entities:
  - 更新 build_entity_index.py，支持动词类实体
  - 重建 entity_index.json


## [1a1994384613] (2026-04-14 17:56)
**docs(entities): 重建实体索引，更新040-060章实体标注**

Files: docs/entities:, - 重构全部18类实体页面（官职1980→1936条，精简重复条目）, - 更新 person.html、place.html、official.html 等页面统计数据, docs/chapters:, - 更新 040/043-050/057/059/060 章实体链接


## [c1c6e4244273] (2026-04-14 16:54)
**feat(translation): 优化白话翻译视觉设计，实现Python端语义标注预渲染**

Files: 样式优化:, - 采用黑体字体（无衬线）与原文宋体形成对比, - 使用淡蓝色背景（#f0f8ff）和钢青色边框（#4682B4），区别于原文米黄色, - 增加圆角和阴影效果，营造"卡片"式现代感, - 新增::before伪元素显示"白话译文"标签, - 完善移动端响应式和打印样式, 渲染机制升级:, - 新增 scripts/generate_translation_json.py 生成工具


## [89f1012f121e] (2026-04-14 15:48)
**feat(translation): 完善白话翻译显示机制，实现与智能分段联动**

Files: 核心改进:, - 重新设计翻译数据格式为JSON，支持前端动态加载, - 实现在每个PN段落后动态插入白话文内容, - 白话翻译与智能分段功能完全联动（子段落翻译同步折叠）, 前端显示(docs/js/settings-panel-config.js):, - updateModernTranslation()：异步加载translations/NNN.json, - 在每个PN段落后插入<div class="modern-translation">, - 智能分段时，隐藏子段落的翻译（data-hidden-by-merge）


## [f2301e92c874] (2026-04-14 15:41)
**feat(translation): 启动白话文翻译系统实验**

Files: 新增白话翻译功能:, - 添加"白话翻译"显示控制选项到docs设置面板, - 实现001_五帝本纪前5个PN段落的实验性白话翻译, - 创建SKILL_01h_白话翻译规范文档, 显示控制(docs/js/settings-panel-config.js):, - 新增modern-translation配置项（默认关闭）, - 实现updateModernTranslation()函数（占位版本）, - 确保白话翻译不受拼音和繁简转换影响


## [ac747825e791] (2026-04-14 07:27)
**docs(skill): 新增SKILL_02b2_赞文排版质量控制规范**

Files: 新增完整的赞文排版质量控制技能文档，包含：, 核心内容：, - 赞文排版规范："每行8字（两个四字句）"标准, - 常见格式问题：连写、半角标点、句长不符、标注符号干扰, - 检查工具：lint_zan_format.py 和 lint_zan_in_chapters.py, - 修复流程：检查→定位→修复→验证→更新韵文索引, - 修复示例：连写拆分、标点修复、散文误标处理, 质量保证：


## [afbeceec9b2e] (2026-04-14 07:27)
**docs(skill): 更新SKILL_02b以整合赞文排版质量控制流程**

Files: - 更新工作流程：新增步骤3"排版检查"（lint_zan_format.py + lint_zan_in_chapters.py）, - 新增核心脚本说明：lint_zan_format.py的功能、用法、检查项, - 更新质量保证章节：强调排版格式检查必须先执行, - 在"另见"章节添加SKILL_02b2引用, - 所有引用链接已更新为references/子目录, 关联技能：, - SKILL_02b1_韵文识别规则.md（韵文自动识别）, - SKILL_02b2_赞文排版质量控制.md（排版规范与检查）


## [43cf0c5aaf64] (2026-04-14 07:23)
**refactor(zan): 规范赞文排版格式并完善质量控制体系**

Files: 标注文件（chapter_md/）:, - 修复17个章节的赞文排版问题, - 统一为"每行8字（两个四字句）"标准格式, - 替换所有半角标点为全角标点（， 。）, - 拆分连写的四字句为独立行, - 修正009吕太后本纪：移除散文的赞标记, - 修正022汉兴以来将相名臣年表：合并重复内容, 韵文数据（data/yunwen.*）:


## [794ac3afe81b] (2026-04-06 05:38)
**feat(ontology): 完成第007、008、024、025、026章的本体知识库构建与深度迭代**


## [cca95b8ca2ae] (2026-04-06 03:51)
**a2o ontology v2的各种里临时脚本**


## [70599e0acecb] (2026-04-06 03:43)
**引入了修复半角引号的脚本，并修复024**


## [23d97ad112ed] (2026-04-06 03:17)
**add skills/SKILL_08e_表格数据反思迭代提取方法.md**


## [d863b9cf826d] (2026-04-06 02:47)
**完成韵文提取全流程工作：实现深度检测、标题保护机制与完整文档**

Files: 本次提交完成了《史记》130篇章节的韵文（赞、诗歌、赋）提取工作，实现141篇韵文的完整提取（125赞+11诗歌+5赋），覆盖率达95.4%。建立了verse_score深度检测算法、手工标题保护机制，以及完整的自动化工具链。, chapter_md（45个文件）:, - 修复 001章等45个文件的赞、诗歌、赋区块标记（添加::: 赞等fenced div）, - 统一标题格式：赞使用"章节名+赞"，诗歌/赋使用历史名称, - 修复 024章、025章、129章等文件的韵文区块分隔和标题, data/:, - 新增 yunwen_titles.json - 147条手工标题映射（防止自动覆盖）, - 新增 README_yunwen_titles.md - 标题映射机制文档


## [2ae2155ccc7f] (2026-04-06 00:13)
**统一专项索引CSS标注系统：修复实体分类错误并集成PDF生成**

Files: scripts/semantic_tags.py:, - 修复氏族标注符号&的分类错误（war→dynasty）, - 统一18类实体标注映射，对齐shiji-styles-v6.css, - 移除class名称中的"entity"前缀, - 新增get_entity_css_path()函数返回统一CSS路径, scripts/render_taishigongyue_html.py:, - 改用外部CSS链接（docs/css/shiji-styles-v6.css）, - 集成PDF生成功能（自动调用WeasyPrint）


## [5ca4a7f264c3] (2026-04-05 20:18)
**更新实体统计数据并修复编年索引事件计数错误**

Files: docs/:, - 更新 index.html：实体总数从 11,992 更新至 14,297 条目, - 更新 entities/index.html：编年索引从 735 更新至 807 条目，引用次数从 2,000 更新至 6,654 次, - 修复 entities/timeline.html：事件计数从 0 恢复至 3,082 个, kg/entities/scripts/:, - 修复 build_entity_index.py：generate_timeline() 调用缺失参数问题, - 新增加载 reign_periods.json（在位时期数据）, - 新增加载 year_state_map.json（年份-国家映射）


## [817aeae92f8b] (2026-04-05 20:11)
**增强标注符号规范：记录邦国符号历史与实体-动词符号协调设计原则**

Files: skills/:, - 新增 邦国符号变更历史（v1.0使用'，v3.0迁移至◆）, - 新增 §2.2.3 实体-动词符号协调设计原则, - 识别视觉混淆问题：〖◆周〗 vs ⟦◈攻〗, - 建立形状系列分离原则, - 提出三种改进方案（替换邦国符号/重设计动词/HTML视觉增强）, - 推荐实施路径（短中长期）, - 更新 动词标注符号表格，增加Unicode和视觉特征列


## [ece28051d176] (2026-04-05 20:02)
**完善邦国符号迁移：更新KG子系统所有相关脚本和数据**

Files: 本次提交完成邦国标注符号（〖' → 〖◆）迁移的最后收尾工作，系统性地更新了kg/目录下所有涉及邦国符号的脚本、数据索引和文档。, kg/events/scripts/:, - 更新 build_year_map.py 中所有邦国符号引用（共4处）, - 第958行：年表表头识别（〖'周〗/〖'鲁〗 → 〖◆周〗/〖◆鲁〗）, - 第972行：邦国名提取正则表达式（[\'"] → [◆"]）, - 第974行：strip字符列表（\'\" → ◆\"）, - 第1485-1487行：实体标签清理正则（两处添加◆）, kg/entities/scripts/:


## [09ae47ed1ba8] (2026-04-05 19:19)
**新增ontology-v2章节SKU知识单元：完成40个章节的Facts和Skills提取**

Files: 本次提交为ontology-v2知识本体系统新增40个章节的结构化SKU（Stock Keeping Unit）知识单元，涵盖《史记》五帝本纪、夏本纪、秦本纪、吴太伯世家、管晏列传、老庄申韩列传、商君列传、孙子吴起列传、白起王翦列传、春申君列传、李斯列传、张耳陈馀列传、卫将军骠骑列传、循吏列传、儒林列传、酷吏列传、货殖列传、太史公自序等。, 五帝夏商周本纪（001-020）:, - 新增chapter_001（五帝本纪）：8个facts（黄帝统一、尧舜禅让等）+ 3个skills（德治、选贤等）, - 新增chapter_002（夏本纪）：8个facts（禹治水、启建夏等）+ 3个skills（水利治理、权力交接等）, - 新增chapter_006（秦本纪）：6个facts（秦国崛起关键事件）+ 3个skills（变法策略等）, - 新增chapter_013-020（基础框架）：各章eureka、mapping、1-2个初始facts, 世家类章节（031-048）:, - 新增chapter_031（吴太伯世家）：8个facts + 3个skills（让国之道、世家传承等）


## [2e0a9b51ddd0] (2026-04-05 17:35)
**修复邦国标注符号：实体索引构建脚本和词表文件**

Files: kg/entities/scripts/:, - 修复 build_entity_index.py 中邦国正则模式（〖' → 〖◆）, - 更新邦国类型描述中的标记符号, kg/vocabularies/:, - 批量更新18个词表文件中的邦国标注符号（27972处）, - 更新 README.md 中的标注规则说明, scripts/:, - 新增 fix_vocabularies_feudal_symbol.py 批量修复脚本


## [525915f1d004] (2026-04-05 16:50)
**增强项目规范：添加会话启动检查清单和文档重组**

Files: CLAUDE.md:, - 新增会话启动强制检查清单（读取CLAUDE.md、settings.json、git status）, - 新增"绝对禁止的Git操作"章节，明确禁止自动commit的铁律, - 新增当用户说"commit"时的处理规则（只准备信息、明确询问、绝不自动执行）, render_shiji_html.py:, - 更新文件头部注释为v3.0标注语法（18类名词实体 + 4类动词实体）, - 更新实体类型映射注释，区分名词实体〖TYPE〗和动词实体⟦TYPE⟧格式, - 删除过时的兼容代码（5类实体的重复处理逻辑）


## [a8f117024979] (2026-04-05 13:00)
**修复HTML渲染脚本和实验文档中的邦国符号**

Files: 更新关键的HTML渲染正则表达式和实验性文档中的邦国标注符号引用，, 确保系统完整支持新符号 ◆ (U+25C6)。, render_shiji_html.py (HTML渲染核心):, - 更新邦国渲染正则：〖'→〖◆ (2处), - 影响范围：所有HTML页面生成, labs/source-inference (知识图谱实验):, - source_inference_案例11_长平之战.md: 3处, - source_inference_案例12_冯谖烧券买义.md: 2处


## [88c082b33c01] (2026-04-05 12:59)
**更新派生数据JSON文件中的邦国标注符号**

Files: 批量修复所有派生数据JSON文件中的邦国标注符号残留，, 从半角单引号 ' 统一迁移到黑菱形 ◆ (U+25C6)。, data/ (源数据):, - chengyu.json: 970处替换, - taishigongyue.json: 178处替换, - yunwen.json: 132处替换, docs/special/ (发布数据):, - data/chengyu.json: 199处替换


## [3ee3e6e9fcca] (2026-04-05 06:40)
**更新邦国标注符号：修复所有文档和脚本引用**

Files: 同步更新项目文档、脚本代码和示例文件中的邦国标注符号引用，, 从半角单引号 ' 统一迁移到黑菱形 ◆ (U+25C6)。, docs/special:, - yunwen.md: 132处替换, - taishigongyue.md: 178处替换, - data/chengyu.md: 199处替换, scripts (Python):, - apply_annotation_patches.py: 更新TYPE_TO_SYMBOL映射


## [70cc1ee4cdba] (2026-04-05 06:34)
**邦国标注符号系统级迁移：〖' → 〖◆**

Files: 将邦国标注符号从半角单引号 ' (U+0027) 替换为黑菱形 ◆ (U+25C6)，, 解决标注符号系统与标点符号集合的冲突，强化符号集合分离原则。, chapter_md:, - 替换122章共12,505处邦国标注符号, - 验证通过：所有替换均为标注符号，未改变原文字符, scripts:, - 新增 migrate_country_symbol.py 迁移脚本, - 支持章节选择、预览模式、批量处理


## [ab5be836e30b] (2026-04-05 06:24)
**完成037-039章第三轮实体标注反思与修正**

Files: 根据第三轮实体标注反思报告，完成三章共66处标注修正，并修复agent引入的标点符号问题。, chapter_md/:, - 037_卫康叔世家.tagged.md: 应用32处身份类标注修正, - 038_宋微子世家.tagged.md: 应用24处修正（18处身份类+3处时长消歧+1处文字微调+其他）, - 039_晋世家.tagged.md: 应用10处修正（8处时长消歧+1处群体术语+1处格式修复）, doc/entities/第三轮按章实体反思/:, - 新增三章第三轮反思报告, - 详细记录修正明细和规律应用情况


## [35cdc53668e8] (2026-04-05 03:59)
**重组scripts目录：归档历史脚本并创建完整文档**

Files: scripts/:, - 新增 README.md（483行）：133个活跃脚本的完整文档, - 按17类功能分类（lint/fix/generate/extract等）, - 4列表格：脚本名、引用次数、引用者SKILL、产出物, - SKILL引用使用<br>换行，提升可读性, - 产出物指向具体文件/目录路径, - 包含119个规划脚本（按优先级分类）, - 移动43个历史脚本到 scripts/historical/


## [54f28b4bdaa5] (2026-04-05 03:02)
**重构路径管理：删除根目录css/，优化路径常量，重命名CHAPTER_MD_DIR为BASE_COPY**

Files: 删除冗余目录:, - 删除根目录下的 css/ 文件夹（已在 docs/css/ 保留）, - css/kg-tech-article-styles.css, - css/shiji-styles.css, 优化发布脚本 (publish_to_docs.sh):, - 删除不必要的CSS/JS复制命令（文件已在 docs/ 目录）, - 简化步骤编号：从10步优化为7步, 重构路径常量体系:


## [37815aa1769a] (2026-04-05 02:34)
**文档更新：同步archive→corpus/archive迁移到项目文档**

Files: CHANGELOG.md:, - 新增2026-04-05条目，记录目录重组、路径常量管理、文档同步更新, doc/workflow/开发工作流程.md:, - 更新日期至2026-04-05, - 更新数据流图：archive/chapter → corpus/archive/chapter, - 新增"脚本工具速查"章节（232个Python脚本分类索引）, - 新增"项目管理"章节（7个子章节，涵盖Issue/TODO/日志/Git/CHANGELOG/文件组织/Skill工程化）, - 扩展"相关文档"章节，列出所有SKILL文档（00-10，共77个）


## [458a63238d4c] (2026-04-05 02:24)
**重组目录结构：迁移archive/到corpus/archive/并建立路径常量管理**

Files: 将archive/目录迁移到corpus/archive/，统一corpus/语料库管理体系，并创建scripts/config.py提供统一的路径常量管理。, corpus/:, - 迁移 archive/ → corpus/archive/ (390个文件：chapter/, chapter_improved/, chapter_numbered/, README.md), - 更新 corpus/README.md：添加archive/子目录说明和完整目录结构, scripts/:, - 新建 scripts/config.py：统一路径常量管理模块（293行）, - 定义所有项目路径常量（PROJECT_ROOT, CORPUS_ROOT, CHAPTER_DIR等）, - 提供辅助函数（get_chapter_file, get_chapter_md_file, ensure_dir, validate_project_structure）


## [77e0ff41dacb] (2026-04-05 01:55)
**补充更新skills/references中的旧路径引用**

Files: 在前次提交中完成了主要文档和脚本的路径更新，本次补充遗漏的references目录。, skills/references:, - 更新 SKILL_01d2_史记正义提取方法.md：grep命令示例路径, - 更新 SKILL_01d5_多音字处理分析.md：数据来源表格和工具脚本路径（3处）, 所有路径引用已完全迁移至corpus/shiji/结构。


## [0ff61ac13764] (2026-04-05 01:52)
**重组语料库目录结构：建立corpus/分类体系并更新所有路径引用**

Files: corpus/:, - 新建corpus/shiji/：存放史记各版本语料（13个文件，106MB）, - 迁移史记.简体.txt、史記正文.繁体.txt等13个文件, - 迁移wikisource_shiji/、wikisource_sanjia/目录（各130个HTML）, - 迁移史記.繁体.epub、史記三家註.繁体.epub, - 新建corpus/other/：存放其他古籍语料（17个文件）, - 迁移汉书、左传、国语、战国策等先秦两汉典籍12个, - 迁移李开元秦汉史系列研究著作5个


## [1ac3f38c6ba2] (2026-04-05 00:57)
**清理docs目录：移除docs/spec到doc/spec**

Files: 目录迁移:, - 移动 docs/spec/ (8个文件) → doc/spec/, - 删除空目录 docs/spec/, - 更新 doc/spec/README.md 完整索引, 迁移文件:, - 智能分段功能系列（5个文档）, - 目录重构和繁简映射方案.md, - 防篡改机制说明.md


## [31e34d2b0f66] (2026-04-05 00:54)
**优化docs目录结构与index.html文档**

Files: docs目录优化:, - 创建 INDEX_README.md (11KB) - 完整的index.html设计说明文档, - 重命名旧文档 README_INDEX_PROTECTION.md → INDE_README.md.20260208.old, - 删除过时备份 index.html.bak (1446行，2月版本), - 移动测试文件 test-syntax-toggle.html → docs/test/, index.html.template更新:, - 从2月8日版本（77KB, 1406行）更新到4月2日版本（278KB, 1677行）, - 同步最新的章节展开/折叠功能


## [08ecdf56b272] (2026-04-05 00:43)
**重组目录结构：迁移文档到标准化目录**

Files: 目录重组:, - 迁移 docs/pronunciation/ (176个文件) → doc/pronunciation/, - 移动 pronunciation-debates.html → docs/github-discussions/, - 删除空目录 docs/guides/, 文档迁移:, - 创建 doc/reports/ 目录, - 迁移7个ANALYSIS_*.md 到 doc/reports/, - 迁移4个RENDER_*.md 到 doc/reports/


## [b38514b8e860] (2026-04-05 00:07)
**批量迁移核心spec文档到skills/references结构**

Files: doc/spec（已删除3个文件）:, - ANALYSIS_多音字处理.md（521行）, - SPEC_拼音注释功能.md（524行）, - SPEC_动词标注.md（1358行）, skills/references（新增3个文件）:, - SKILL_01d5_多音字处理分析.md（521行）, - 63个多音字系统性调查与分级处理, - 典型案例：骑字（qí vs jì）详细分析


## [d0d70ce6d418] (2026-04-04 22:21)
**迁移标注格式规范文档到skills/references结构**

Files: doc/spec:, - 删除 SPEC_标注格式.md（815行）, skills/references:, - 新增 SKILL_01a1_标注格式规范.md（815行）, - Markdown/HTML完整格式规范, - 18类实体标注系统详细说明, - Purple Numbers规范与实现, - 小节划分规范与最佳实践


## [9c4c26838ba2] (2026-04-04 22:13)
**迁移拼音标注质量规范文档到skills/references结构**

Files: doc/spec:, - 删除 SPEC_拼音标注质量v3.0.md（996行）, skills/references:, - 新增 SKILL_01d4_拼音标注质量规范v3.0.md（996行）, - 更新内部引用路径（doc/spec → skills/references）, - 包含完整的质量评估体系、设计哲学、优化路线图, skills:, - 更新 SKILL_01d_正音与拼音标注.md


## [1c8114248118] (2026-04-04 22:02)
**优化SKILL_01d：精简主文档并创建references体系**

Files: 优化成果:, - 主文档从1607行精简到361行（-77.5%）, - 创建3个references文件存放详细内容, - 符合SKILL_10f的<500行标准, 主文档 (skills/SKILL_01d_正音与拼音标注.md):, - 新增YAML frontmatter, - 保留快速开始（3步流程）, - 保留工具与脚本列表（5个核心工具）


## [f7fbcd42956c] (2026-04-04 21:48)
**完成20个高频多音字上下文提取与发音规则模板**

Files: data/polyphone_contexts/:, - 新增 20个多音字的上下文提取结果（JSON+TXT格式）, - 涵盖"万与为从使先卒可复将少得数王相知行见道长"共20字, - 每字提取192个典型上下文用例（总计3840条语料）, data/pronunciation_templates/:, - 新增 20个多音字的发音规则模板, - 更新 王_pronunciation_annotated.md：完善标注示例, - 修复 占_pronunciation.md：移除无效内容


## [8058b57d6ad8] (2026-04-04 19:54)
**完成5个高频多音字的发音标注与词表更新**

Files: 标注完成的多音字:, - 王(8,209次): 修正"为XX王"读wáng而非wàng，添加7个固定词组, - 占(79次): 标注占卜zhān与占据zhàn的区分，添加1个词组, - 为(7,386次): 标注wéi动词与wèi介词的区分，添加5个高频词组, - 与(2,660次): 确认99%读yǔ，极少数读yù, - 将(2,417次): 标注jiàng将军与jiāng将要的区分，添加3个词组, data/pronunciation_templates/:, - 新增 王_pronunciation_annotated.md (129行): 68个固定词组+20个成语


## [893bfdb0a50d] (2026-04-04 19:43)
**生成2026-04-04工作日志并更新CHANGELOG**

Files: 新增:, - logs/daily/2026-04-04.md: 详细记录v4.0上下文分析工作流程建立过程, 更新:, - CHANGELOG.md: 添加2026-04-04条目，总结今日所有工作成果, 今日核心成果:, - 建立v4.0上下文分析工作流程, - 完成156个多音字统计索引, - 规范文档命名体系（Markdown中文，JSON英文）


## [80d2b9463c59] (2026-04-04 19:41)
**优化多音字工作流程：建立v4.0上下文分析体系并规范文档命名**

Files: 核心改进:, - 创建基于上下文分析的新工作流程（v4.0）, - 规范文档命名：Markdown用中文，JSON用英文, - 完善工作流程文档和工具链说明, docs/pronunciation/:, - 新增 上下文分析工作流程说明.md（v1.0，完整工作流程文档）, - 重命名 INDEX_POLYPHONE_CHARS.md → 多音字完整索引.md, - 重命名 ALL_STATISTICS.md → 多音字统计总览.md


## [815ef5e496fd] (2026-04-04 19:24)
**建立《史记》多音字正音系统：完成171字读音分析与工具链**

Files: 多音字正音系统（docs/pronunciation/）:, - 新增 171个多音字的读音分析文档（已完成8个定稿，163个草稿待审）, - 新增 INDEX_POLYPHONE_CHARS.md（171字索引）, - 新增 FINAL_SUMMARY_2026-04-04.md（决策规则与统计总结）, - 新增 WORK_SUMMARY_2026-04-04.md（工作流程与质量控制）, - 新增 ALL_STATISTICS.md（全局统计报表）, - 新增 特殊读音词表维护说明.md（数据维护规范）, 多音字分析工具（scripts/）:


## [8c59786dbc3f] (2026-04-04 02:53)
**重组目录结构：迁移publications/draft到resources/draft并优化每日日志**

Files: logs/:, - 增强2026-04-02工作日志微信通知内容（添加关键数字和详细说明）, - 新增"为什么做这些事"、"要解决什么问题"、"会影响什么最终交付物"三段分析, resources/:, - 重构目录：resources/publications/draft → resources/draft（符合SKILL_10e规范）, - 新增2篇待发布文章草稿（微博总结、Harness实践）, temp/:, - 清理9个不再需要的.tagged.html文件（005-040章节和130太史公自序）


## [ad22825b343c] (2026-04-03 13:45)
**强化CLAUDE.md安全规范：重组禁止行为章节并新增*.tagged.md编辑规范**

Files: CLAUDE.md:, - 重组为"绝对禁止的行为"章节（4大禁令）, 1. 严禁使用破坏性Git命令, 2. 严禁擅自执行Git Add/Commit, 3. 严禁修改原文字符（标注工作）, 4. ★ 新增 *.tagged.md 编辑规范（专门章节）, - 强化半角引号禁令：🚨🚨🚨 三级警告，标注Unicode编码, - 新增引号使用规范：明确允许/禁止的引号类型（含Unicode）


## [177c01209212] (2026-04-03 13:30)
**紧急修复：重建因git checkout误操作丢失的五帝本纪事实数据**

Files: 事故原因：, - 违反项目铁律，错误使用git checkout恢复文件, - 导致172条人工提取的事实数据完全丢失，无法恢复, 应急措施：, - 创建自动提取脚本从chapter_md/001_五帝本纪.tagged.md重建数据, - 生成基础的S-P-O结构框架（质量有限，需人工重做）, kg/facts/:, - 新增 markdown/001_五帝本纪_事实表格.md（172条，自动提取）


## [b07c7bb8a050] (2026-04-03 12:42)
**完成知识覆盖性测试第1组（人物基本信息）：120题全配套答案**

Files: 这是SKILL_08b知识覆盖度评估的第1组问题集（共10组计划中的第1组）, 问题集扩展:, - 从20题扩展至120题（100道事实题+20道问答题）, - 新增问题类型：comparative（5题）、inferential（6题）、relational（3题）, - 问答题平均字数314字，涵盖人物对比、原因分析、历史评价等, - 覆盖章节：50/130（38.5%）, 答案集完善:, - 生成全部120个答案，100%完整配对


## [1fcddf0dd40f] (2026-04-03 12:36)
**生成2026-04-02工作日志并更新CHANGELOG，新增CHANGELOG审查工具**

Files: 文档:, - 新增logs/daily/2026-04-02.md工作日志, - 包含微信群通知（8项核心工作）, - 记录24次提交、321个文件变更, - 涵盖时间消歧、评估系统、SKILL自举等核心成果, - 更新CHANGELOG.md, - 新增2026-04-03条目（SKILL_05d事实发现试点）, - 新增2026-04-02条目（时间消歧v1.0、评估系统、50章修复）


## [c01123c8a99e] (2026-04-03 10:52)
**文档化timeline.html更新机制和数据安全最佳实践**

Files: skills/:, - 新增"数据来源"章节：说明timeline.html每次完全重建的机制, - 新增"更新机制"章节：详述Phase 1-4执行流程和数据安全性, - 新增"数据安全最佳实践"章节：备份、验证、版本管理指南, - 更新执行检查清单：增加备份和baseline记录步骤, 📚 Generated with [Claude Code](https://claude.com/claude-code), Co-Authored-By: Claude <noreply@anthropic.com>


## [886e0423dede] (2026-04-02 23:50)
**完成时间实体消歧v1.0：覆盖率从22.5%提升至76.87%**

Files: 核心成果:, - 覆盖率提升54.4个百分点（1948→6655条映射）, - 新增table_row方法处理年表章节（4654条，69.9%）, - 98.4%映射包含公元年，质量优异, 技术突破:, - 开发年表章节表格解析器（014/015章）, - 实现五层消歧策略（era→nearby→sequential→section→raw）, - 扩展CHAPTER_STATE配置（+11个汉朝世家章节）


## [6fdc9065dfcf] (2026-04-02 23:38)
**实施SKILL_08b测试样本构建：创建史记知识库评估问题集**

Files: SKILL_08b_知识覆盖度评估:, - 状态从"规划阶段"升级为"部分实施", - 添加10组问题分类体系说明表格, - 记录实施成果位置和工具链接, labs/kb-evaluation:, - 创建4个核心文档（README、设计规范、快速开始、项目总结）, - 设计10组互斥问题分类（人物/事件/时空/制度/文化等维度）, - 开发2个Python验证脚本（覆盖率、互斥性）


## [32d963b2fa68] (2026-04-02 23:03)
**补充rulers.json：新增上古圣王4条、完善别名7个**

Files: kg/relations/rulers.json:, - 新增记录4条：颛顼、尧、禹、后稷（前置插入）, - 添加别名：周文王、武丁（高宗/商高宗）、陈涉（陈王）, - 更新元数据：total 656→660，天子/皇帝 77→80，先祖 2→3, doc/entities/特殊任务/:, - 新增 rulers_json更新日志_20260402.md（完整更新逻辑和验证）, skills/:, - SKILL_03b_人名消歧.md: 更新统计数据、修正文档路径、添加SKILL更新章节示例


## [8e2af7c29195] (2026-04-02 23:01)
**应用SKILL_10f自我精简：主文件减少80%，拆分为4个references**

Files: SKILL_10f成功用自己定义的方法精简了自己，完成自举实践。, 核心变更:, - 主文件: 1,581行 → 325行 (-79.5%), - 新增4个references文件（按三级命名规范）, - SKILL_10f1_模板库.md (203行), - SKILL_10f2_精简拆分案例库.md (419行), - SKILL_10f3_更新维护指南.md (476行), - SKILL_10f4_脚本分解示例.md (404行)


## [74032d686e16] (2026-04-02 22:33)
**重命名SKILL_03b并更新相关引用和统计数据**

Files: skills/:, - 重命名 SKILL_03b_实体消歧.md → SKILL_03b_人名消歧.md, - 更新标题：古籍人名消歧 → 人名消歧, - 更新统计数据：人名实体 3,797→4,418条，全部实体新增统计（17,483条）, - 更新君主数据：651→656条, - 更新别名关系描述：586组→591条（11个分类）, - 修正文档路径引用（doc/entities/子目录结构）, - 新增"Skill的更新与维护"章节（11.1-11.4，含完整更新流程和SKILL_03b更新示例）


## [7971e825df53] (2026-04-02 20:39)
**修正15章赞块韵文排版并新增智能修正脚本**

Files: scripts/:, - 新增 fix_zan_linebreaks.py（智能韵文/散文区分的排版修正工具）, - 支持韵文自动检测（基于句子平均长度<10字）, - 散文块自动跳过（如027天官书）, - 支持 --check 检查模式和 --all 批量处理, - 完整保留实体标注和Purple Number编号, chapter_md/:, - 修正15章赞块格式（每句韵文独立成行）


## [a32d259e1291] (2026-04-02 20:10)
**新增时间投入分析系统和统计报告工具**

Files: scripts/:, - 新增 analyze_time_investment.py（时间投入分析核心脚本）, - 新增 generate_time_report.py（统计报告生成工具）, - 新增 TIME_TRACKING_QUICKSTART.md（快速上手文档）, - 更新 analyze_claude_token_usage.py 和 generate_cost_report.py（添加兼容性注释）, skills/:, - 新增 SKILL_10g_时间统计.md（时间追踪与成本核算规范）, - 删除 SKILL_10g_成本统计.md（内容已整合到时间统计规范中）


## [884da0ea469a] (2026-04-02 19:53)
**改进页面布局和浮动按钮排列**

Files: docs/:, - index.html: 改进链接配色(蓝色系)、取消流式布局改为线性排列、移除按钮flex-wrap, - css/shiji-styles.css: 浮动按钮(⚠️报告问题和⚙️设置)改为水平并排，版本v5.4→v5.5, scripts/:, - update_index_sections.py: 增强小节折叠功能，前10个显示，其余可展开/收起, 🤖 Generated with [Claude Code](https://claude.com/claude-code), Co-Authored-By: Claude <noreply@anthropic.com>


## [f27c1f417013] (2026-04-02 19:02)
**修正012、058、117章引号位置和Note块结构**

Files: chapter_md:, - 012章：修正49.2段引号位置（句末引号移至句号后）, - 058章：修复褚先生曰Note块结构（添加note-褚先生曰class，补全25-27段，修正赞块位置）, - 117章：修正2.29段引号位置，调整Note块和赞块位置, docs/chapters:, - 同步更新012、058、117章HTML文件, - 058章HTML大幅重构：补全褚先生曰章节所有段落和实体标注, docs/index.html:


## [6add9e80469f] (2026-04-02 18:48)
**修正058和098-100章空Note块并更新实体索引**

Files: chapter_md/:, - 058_梁孝王世家: 移除空Note块, - 098_傅靳蒯成列传: 移除空Note块, - 099_刘敬叔孙通列传: 移除空Note块, - 100_季布栾布列传: 移除空Note块, scripts/:, - 新增 remove_empty_note_blocks.py: 移除空Note块脚本, - 更新 lint_html.py: HTML检查脚本优化


## [9f3e710f2f24] (2026-04-02 18:34)
**补充PN规范化脚本和修正部分章节标注错误**

Files: scripts/:, - 新增 renumber_chapter_126.py: 126章滑稽列传重新编号脚本, - 新增 renumber_chapter_127.py: 127章日者列传重新编号脚本, - 新增 renumber_chapter_128.py: 128章龟策列传重新编号脚本, - 新增其他PN规范化辅助脚本, chapter_md/:, - 066_伍子胥列传: 修正标注错误, - 067_仲尼弟子列传: 修正标注错误


## [105dca2ef426] (2026-04-02 17:36)
**112-120章格式优化和PN规范化**

Files: chapter_md/:, - 112_平津侯主父列传: 修复标题错误，重新编号[1]-[122]，添加段落空行, - 113_南越列传: 段落间添加空行, - 114_东越列传: 段落间添加空行, - 115_朝鲜列传: 段落间添加空行, - 116_西南夷列传: 段落间添加空行, - 117_司马相如列传: 段落间添加空行, - 118_淮南衡山列传: 段落间添加空行


## [cfb93ac6fd54] (2026-04-02 16:35)
**081-086章节标注完整性修复和PN重构**

Files: chapter_md:, - 081_廉颇蔺相如列传: 修复3处人名简称补全问题, - 082_田单列传: 修复9处人名简称 + 删除错误的[14.1]编号, - 083_鲁仲连邹阳列传: 修复4处（含校勘还原"子"）, - 084_屈原贾生列传: 修复3处人名简称, - 085_吕不韦列传: 标注完整性修复, - 086_刺客列传: 完整重新编号[1]-[57]（一级编号）, 标注铁律修复:


## [c3eb94eecabb] (2026-04-02 06:57)
**041-045世家章节Purple Numbers大规模重构**

Files: chapter_md/:, - 041_越王句践世家：PN重构（498行调整）, - 042_郑世家：大规模PN重构（778行调整）, - 043_赵世家：PN重构（275行调整）, - 044_魏世家：PN重构（182行调整）, - 045_韩世家：PN优化（95行调整）, 主要改进：, - 统一Purple Numbers编号体系


## [9d88686721ba] (2026-04-02 06:50)
**036-040世家章节PN重构和修复工具集**

Files: chapter_md/:, - 036_陈杞世家：Purple Numbers优化（100行调整）, - 037_卫康叔世家：PN重构（153行调整）, - 038_宋微子世家：PN重构（147行调整）, - 039_晋世家：大规模PN重构（407行调整）, - 040_楚世家：大规模PN重构（293行调整）, scripts/（新增5个PN修复工具）:, - fix_duplicate_pn.py：修复重复的Purple Numbers（113行）


## [452636c83c02] (2026-04-02 06:25)
**031-035世家章节PN优化和规范文档完善**

Files: chapter_md/:, - 031_吴太伯世家：Purple Numbers优化（125行调整）, - 032_齐太公世家：格式优化（68行调整）, - 033_鲁周公世家：格式优化（52行调整）, - 034_燕召公世家：格式微调（14行调整）, - 035_管蔡世家：Purple Numbers重构（151行调整）, scripts/:, - lint_purple_numbers.py：检查逻辑微调（4行修改）


## [6807cd0a5631] (2026-04-02 05:31)
**023-025章标注修正和PN检查工具增强**

Files: chapter_md/:, - 023_礼书：修正引文格式（全角引号）和个别字符, - 024_乐书：大规模格式优化（130行调整）, - 025_律书：Purple Numbers和格式调整, archive/chapter/:, - 016_秦楚之际月表.txt：原文勘误, - 023_礼书.txt：原文勘误, - 024_乐书.txt：原文勘误


## [6b20e096f580] (2026-04-02 02:27)
**新增Purple Numbers和Skill质量检查工具**

Files: scripts/:, - 新增 lint_purple_numbers.py：Purple Numbers编号完整性检查（格式、连续性、父子关系、重复等）, - 新增 lint_skills.py：Skill文件质量检查工具（符合SKILL_10f规范）, - 新增 check_missing_parent_pn.py：检查缺失的父段落编号, - 新增 fix_missing_parent_pn.py：自动修复缺失的父段落编号, - 新增 update_index_sections.py：更新docs/index.html中的小节链接, - 更新 section_extract.py：章节小节结构提取优化, 🤖 Generated with [Claude Code](https://claude.com/claude-code)


## [f1a627a402a6] (2026-04-02 02:25)
**优化OpenCC词库工具和文档引用更新**

Files: scripts/:, - 新增 OPENCC_PINYIN_SCRIPTS.md：OpenCC和拼音词库相关脚本清单, - 新增 update_docspec_references.py：批量更新doc/spec文件引用路径, - 更新 create_v3_final.py：v3.0词库生成脚本, - 更新 create_v3_variants.py：词库变体生成, - 更新 expand_single_char_rules.py：单字规则扩展, - 更新 find_actual_errors.py：OpenCC错误检测, - 更新 find_remaining_errors.py：剩余错误查找


## [923df4698916] (2026-04-02 01:41)
**记录SKILL拆分方法论**

Files: logs/:, - 新增 skill_splitting_methodology_20260402.md, - 记录SKILL_01f拆分案例（1297行→475行，减少63.4%）, - 包含8个章节：问题诊断、拆分原则、拆分步骤、质量标准、常见错误、应用指南、实际案例、总结, - 提供Python脚本用于内容分布分析, - 定义拆分文件命名规范（SKILL_{ID}_{suffix}.md）, - 明确目录结构（skills/references/扁平结构）, - 建立主文档与references文档的质量标准


## [d8265f8d2922] (2026-04-02 01:39)
**精简SKILL_01f并建立Skill拆分方法论**

Files: SKILL_01f精简：, - 主文档：1297行 → 475行（减少63.4%）, - 拆分2个references文档（code_examples.md + background.md）, - 引用链接14处，核心章节全部保留, - 删除详细代码示例、冗长输出、扩展FAQ，移至references, - 保留核心规范、工作流程、工具列表、简洁示例, SKILL_10f更新：, - 新增第六章"Skill精简与拆分"


## [ed6c72c2ada5] (2026-04-02 01:09)
**新增符号冲突修复工具集和SKILL 01f详细文档**

Files: scripts新增:, - 新增 fix_all_halfwidth_symbols.py（批量修复半角符号）, - 新增 fix_halfwidth_quotes.py（修复半角引号）, - 新增 fix_misplaced_fullwidth_quotes.py（修复错位全角引号）, - 新增 fix_nested_annotations.py（修复嵌套标注）, - 新增 fix_square_quotes.py（修复方括号引号）, - 新增 lint_symbol_conflicts.py（检测符号冲突）, SKILL更新:


## [3c22e4906825] (2026-04-02 00:49)
**新增 SKILL 10g Token 统计装饰器功能**

Files: 核心功能:, - scripts/token_tracker.py: Token 使用统计装饰器，支持函数级别的 Token 追踪, - scripts/cleanup_zero_token_logs.py: 清理 Token 为 0 的测试日志, 测试和示例:, - scripts/test_token_tracker.py: Hello World 基础测试, - scripts/example_token_tracking.py: 实际应用场景示例, - scripts/demo_real_token_tracking.py: 真实场景演示, - scripts/test_real_api_call.py: Claude API 调用示例


## [3712c7fbb387] (2026-04-02 00:33)
**同步PDF统计数据到所有文档**

Files: 全局更新:, - 统一两本PDF手册的元数据格式, - 使用发布日期而非当前日期, - 使用PDF快照中的实际SKILL数量, 元技能方法论PDF:, - 发布日期：2026-03-18, - 425页，2.35MB, - 包含14个元技能


## [2842b44b3631] (2026-04-01 23:53)
**新增 SKILL 10g：Claude Code 项目成本统计系统**

Files: skills/:, - 新增 SKILL_10g_项目成本统计.md - Token 使用量统计与成本分析方法论, - 更新 INDEX.md - 添加 SKILL 10g，总计 99 个 SKILL, scripts/:, - 新增 analyze_claude_token_usage.py - 基础统计脚本（支持多路径、从配置读取）, - 新增 generate_cost_report.py - 周报/月报生成脚本（Markdown 格式）, - 新增 weekly_cost_report.sh - 周报快捷脚本, - 新增 monthly_cost_report.sh - 月报快捷脚本


## [e0fdf94a4eca] (2026-04-01 23:18)
**完成《史记》多音字读音详尽分析和词表扩展**

Files: pronunciation:, - 新增《史记》多音字读音分布详尽分析报告（594行）, - 分析42个常见多音字的使用情况和pypinyin处理准确性, - 关键发现：史记中"读"字100%读dú，无需添加"句读"词条, - pypinyin准确率评估：单独使用54.5%，配合词表可达90%+, scripts:, - 新增 analyze_polyphone_distribution.py（多音字分布统计分析工具）, - 新增 expand_pronunciation_dict.py（词表扩展工具）


## [9cbac0f97d30] (2026-04-01 21:25)
**⚠️ 临时提交（包含bug，请勿使用）：紫色编号lint检查和HTML渲染更新**

Files: 本提交仅用于工作区清理，包含的版本有已知bug，不应用于生产或参考。, 变更内容:, - 新增 logs/curation/全局饹字校勘报告_20260401.md, - 新增 logs/pn_lint_20260401.txt（紫色编号检查结果，11575行）, - 新增 logs/pn_lint_20260401_summary.txt（检查摘要）, - 更新 kg/structure/data/sections_data.json（段落编号数据）, - 更新 docs/chapters/*.html（全部130篇章节HTML）, - 更新 docs/entities/*.html（所有实体类型页面）


## [d18ec253b440] (2026-04-01 18:47)
**新增SKILL 10f：Skill的提炼与转化规范**

Files: 项目规范:, - 新增 SKILL_10f_Skill的提炼与转化.md, - 定义Skill工程化标准（简练、工程化、可维护）, - 提供从Spec到Skill的转化流程, - 明确Skill与脚本的关联管理方式, - 新增 skills/templates/SKILL_template.md, - 标准Skill模板（YAML frontmatter + 标准章节结构）, - 更新 CLAUDE.md


## [d590daa83990] (2026-04-01 17:46)
**实现读音争议功能：创建展示页面并链接到GitHub Discussions**

Files: 功能说明:, - 创建读音争议页面展示采用的读音标准, - 在阅读控制面板的拼音注释选项添加[?]链接, - 准备身毒和月氏两个词条的完整学术考证, - 链接到GitHub Discussions #93和#94供用户查看详细讨论, 新增文件:, - docs/pronunciation-debates.html（读音争议展示页面）, - docs/github-discussions/01_身毒读音考证.md


## [c9495e701c8e] (2026-04-01 16:40)
**扩充特殊读音词表：新增徵字和身毒相关读音**

Files: docs/data:, - 更新special-pronunciation.json至v3.6, - 新增徵字相关读音12条（徵师、徵兵、徵发、徵求、徵召、宫商角徵羽、徵音、变徵、庶徵、休徵、咎徵、夏徵舒）, - 新增身毒相关读音2条（身毒、身毒国）, scripts:, - 新增extract_zheng_words.py：提取《史记》中所有含"徵"字的词汇并分类统计, 说明：, - "徵"字有两个读音：zhēng（征召义）和zhǐ（五音之一）


## [344ddaf50eaa] (2026-04-01 15:13)
**更新Agentic Ontology 101方法论文档并创建中文版**

Files: publications/:, - 英文版更新至v2.1（agentic_ontology_101.md）, - 更新核心数据：91.5%文本完整性，60+ SKILL文件，150小时人工投入, - 新增项目管理技能章节（SKILL_10系列：Git规范、CHANGELOG、日志、文件组织）, - 增强质量保证说明（文本完整性验证的量化证据）, - 回退过于具体的实现细节，保持方法论聚焦, - 新增中文版（智能体本体论101_知识图谱构建方法论.md）, - 完整翻译英文版全部内容


## [b7cbbb292b46] (2026-04-01 15:05)
**修正doc/spec文件重命名后的引用路径**

Files: 文档更新:, - 更新CHANGELOG.md中的文件路径引用, - 更新README.md中的文档链接, - 更新TODO.md中的规范文档引用, - 更新data/tables/README.md中的说明文档链接, - 更新所有实体反思报告中的规范文档路径, - 更新所有spec文档内部的交叉引用, - 更新每日工作日志中的文档链接


## [0270b17afe19] (2026-04-01 15:03)
**规范化doc/spec文件命名并更新所有引用**

Files: doc/spec/:, - 重命名38个文件添加类型前缀, - SPEC_: 规范文档（7个）- 标注格式、段落编号、紫色编号、配置面板、拼音注释、拼音标注质量、动词标注, - RENDER_: 渲染规则（4个）- 实体规划、实体规划v6、动词规则、CSS历史v5.4, - PLAN_: 规划文档（6个）- 人物生卒年、姓氏制度、谥号索引、史记辞典、官职词表、通用词表、实体标注, - ANALYSIS_: 分析报告（8个）- 多音字、繁简体词库、繁简映射统计/总结/87字词频、繁简词库对比、骑字多音、OpenCC错误率, - DATA_: 数据文件（5个）- 繁简映射、真实错误分析、新增词库规则v3.0、单字扩展词组规则、低频字符词库规则, - CHANGELOG_: 变更日志（4个）- custom-variants、v3.0.1、v3.0.2、v3.1


## [3f1a9094ebe8] (2026-04-01 14:49)
**重构草稿文件夹：按日期和主题组织文章**

Files: resources/publications/draft/:, - 采用 YYYY-MM-DD_文章标题/ 目录结构, - 每篇文章的所有相关文件集中到独立子目录, - 新增 2026-04-01_史记知识库到底有什么用/ (科普文章), - 更新 README.md 详细说明目录结构和使用方法, 目录列表:, - 2026-03-16_史记阅读器重构与语义排版/, - 2026-03-19_从历史书中探索知识图谱/


## [12abe11ebfc6] (2026-04-01 14:27)
**重构SKILL体系：新增知识库管理和应用构造相关SKILL**

Files: SKILL体系重构:, - 更新SKILL总览(SKILL_00)，明确三大阶段和四层架构, - 新增META文档，记录SKILL优化与演化过程, 本体构造(SKILL_06系列):, - 重构SKILL_06主文档，聚焦本体构造和知识库管理, - 新增SKILL_06b：属性关系约束构建(191行), - 新增SKILL_06c：规则构建(235行), - 新增SKILL_06d：推理机构建(286行)


## [0f9e94892789] (2026-04-01 12:48)
**修正工作日志时间逻辑并生成2026-03-31日志**

Files: logs/daily/:, - 修正generate_log.py时间逻辑：YYYY-MM-DD.md = YYYY-MM-DD 07:00 ~ YYYY-MM-DD+1 07:00, - 生成2026-03-31工作日志（20次提交，621个文件）, - 微信通知突出三个核心阅读功能（繁简/拼音/智能分段）, skills/:, - SKILL_10b：明确换行格式要求（问题标题后必须空行）, - SKILL_10c：重命名为"Git代码版本管理规范"（原"Git提交规范"）, CLAUDE.md:


## [b125ae365b76] (2026-04-01 03:09)
**构建完整词频词表并更新自定义繁简转换词表至v4.0**

Files: 通过词频统计+OpenCC验证方法，系统性地构建了全部130章的繁简词表，, 并将自定义词表从v3.0(45条)扩展至v4.0(224条)，新增179条精准修正规则。, 词频分析:, - 对全部130章进行分词和词频统计, - 提取65,916个唯一词，成功映射38,884个繁体形式, - 识别10,028个繁简不同的词对, OpenCC验证:, - 验证10,028个词的OpenCC转换效果


## [fe45490ef3af] (2026-04-01 02:11)
**将docs/下的规划文档整理到docs/spec/并使用中文命名**

Files: docs/spec/:, - 新增 README.md 说明文档, - 移入 智能分段功能系列文档（5个）, - 智能分段功能_说明.md, - 智能分段功能_完成总结.md, - 智能分段功能_最终总结.md, - 智能分段功能_调试指南.md, - 智能分段功能_测试指南.md


## [9a41e2ec547e] (2026-04-01 01:46)
**新增三家注展示原型及文档**

Files: 三家注HTML原型:, - 新增 labs/prototypes/001_sanjia_sidebar.html（侧边栏基础版）, - 新增 labs/prototypes/001_sanjia_sidebar_v2.html（动态连线增强版⭐）, - 新增 labs/prototypes/001_sanjia_inline.html（行下展示版）, - 更新 labs/prototypes/README.md（添加三家注实验说明）, 辅助工具:, - 新增 labs/prototypes/serve.sh（自动选择端口的HTTP服务器）, 文档说明:


## [84faaa4f4cb3] (2026-04-01 01:37)
**修正繁体转换中"后"字相关错误,完善自定义词表**

Files: archive/繁体文本文件:, - 修正 史記正文.繁体.txt "其后有劉累" 中的错误(后→後), - 修正 史記三家注.繁体.txt "其后有劉累" 中的错误(后→後), docs/data/s2t-custom-variants.json:, - 新增 9条君主/后妃相关规则(夏后、夏后氏、夏后帝启、高后、申后、翟后、惠后、正后、群后), - 修正 2条错误规则(后稷、后土应保持"后"而非转为"後"), 规则说明:, - 君主/帝号/后妃: 保持"后"(如夏后、吕后、太后)


## [196cfb307cb1] (2026-04-01 01:01)
**修复分节格式错误并完善智能分段功能**

Files: chapter_md/:, - 修复1452处分节位置错误（标题在非顶级段落之前）, - 修复1432处标题包含编号错误（如## [6] 论法家）, - 手动修复4处特殊情况（001、005、117）, scripts/:, - 新增 lint_section_position.py - 检测分节位置错误, - 新增 fix_section_position.py - 自动插入缺失的顶级段落, - 新增 lint_heading_numbers.py - 检测标题中的编号


## [3f5d9161aa20] (2026-03-31 18:57)
**新增SKILL_10e目录组织规范，重组logs/目录，统一curation术语**

Files: 项目管理规范 (skills/):, - 新增 SKILL_10e_文件组织与目录结构.md（通用古籍数字化项目目录规范）, - 更新 SKILL_00_管线总览.md：添加10e条目, - 更新 SKILL_10_项目管理.md：添加10e子技能索引, - 更新 SKILL_01_古籍校勘.md：路径更新 curation_reports→logs/curation/reports, - 更新 SKILL_01b_多版本互校底本.md：路径更新, - 更新 SKILL_01c_表格校勘规范.md：路径更新, - 更新 SKILL_01e_繁简体处理.md：路径更新


## [ee522d07ebea] (2026-03-31 18:13)
**新增浮动报错按钮功能**

Files: README.md:, - 在顶部和在线阅读器部分添加"报告问题"链接, - 提示用户推荐使用"截屏+paste"方式报告问题, docs/js/:, - 新增 report-issue-button.js，实现浮动报错按钮（⚠️图标）, - 点击按钮自动打开GitHub Issues页面，预填充问题模板, - 更新 shiji-imports.js，自动加载报错按钮脚本, docs/css/:


## [f4dd8e64170e] (2026-03-31 17:09)
**SKILL体系更新与文档优化**

Files: SKILL_01扩展:, - 将SKILL_01从"古籍校勘"扩展为"古籍小学总览", - 新增音韵、训诂、注释工序的系统性说明, - 新增完整的工序依赖关系图和数据流向图, - 新增待实现工序规划(训诂/注释扩展/音韵深化), - 新增参考文献与学习资源章节, - 文档从188行扩展至491行,覆盖传统小学四大支柱, 文档组织优化:


## [acc7925bde73] (2026-03-31 16:49)
**新增繁简体切换UI功能**

Files: 前端交互:, - 设置面板新增"繁体显示"复选框, - 用户偏好持久化存储（localStorage）, - 实时切换，无需刷新页面, - 保留HTML结构和所有标注, 统一JS导入模块:, - 创建shiji-imports.js集中管理所有JavaScript依赖, - 智能降级加载策略（本地优先，CDN后备）


## [9a3afba2f7ce] (2026-03-31 16:43)
**拼音标注系统v3.1：删除高风险姓氏单字，彻底贯彻v3.0设计原则**

Files: 核心变更:, - 删除8个高风险姓氏单字（华、解、区、仇、种、尉、盖、单）, - 保留1个低风险姓氏单字（缪，姓氏使用率68.7%）, - 新增15个姓名组合词条替代（华元、华督、解狐、解扬、盖公等）, 统计数据（基于史记全文分析）:, - 9个姓氏单字总出现：9,883次，仅444次（4.5%）作为姓氏, - 平均误标风险：95.5%（极高）, - 典型误标："解除"→xiè chú（错）应为jiě chú，"华丽"→huà lì（错）应为huá lì


## [eea3402a4448] (2026-03-31 16:27)
**SKILL_01d：补充v3.0.2拼音分析逻辑和设计决策**

Files: 更新日志:, - 新增v3.0.2和v3.0.1的详细changelog条目, - 新增"方法4: 修正默认库错误"章节，说明单字词条的例外准入条件, - 更新版本演化历史表，包含准确率数据, - 完整记录"於"字系统性误标的问题根源、解决方案和设计权衡, 设计原则演进:, - v3.0: 严格禁止单字词条, - v3.0.2: 允许修正第三方库系统性错误的例外


## [9bbe19f3df93] (2026-03-31 16:20)
**拼音标注v3.0.2：修复"於"字系统性误标问题**

Files: 问题根源:, - 默认拼音库（pinyin-pro）将"於"错误标注为wū（阴平）, - 正确读音应为yú（阳平），介词，相当于"在"、"到"、"对于", - 影响范围：史记中约1,555次"於"字被误标, 解决方案:, - 添加单字"於（yú）"词条，修正默认库错误, - 此为v3.0原则的合理例外：用于修正第三方库的系统性错误, - 优先级：固定词组"於是" > 单字"於" > 默认库（已被覆盖）


## [1ccd81103a07] (2026-03-31 16:09)
**拼音标注系统v3.0.1及规范文档完善**

Files: 特殊读音词表v3.0.1:, - 词条数：164 → 165（新增1条高频词组）, - 准确率：95.3% → 98.8%（提升3.5%）, - 误标率：1,136次 → 291次（降低74.4%）, 技术实现:, - heading-pinyin.js v2.1：增强正则模式匹配功能, - 优化匹配优先级：正则模式 > 字典精确匹配 > 默认读音, - 支持动态模式识别（数词+骑/乘等规律性用法）


## [bca60ed85552] (2026-03-31 15:30)
**更新SKILL_02h，补充通用词表和官职词表规划概要**

Files: skills/SKILL_02h_词表构建.md:, - 新增 3.0 词表体系总览, * 通用词表(General Glossary)：1-1.5万条，已规划→Issue #90, * 专项词表(Specialized Glossaries)：各子任务状态一览, * 关键依赖关系：通用词表→消歧→专项词表深化, - 更新 3.2 官职词表构建（已规划📋）, * 补充状态、文档链接、Issue链接, * 详细分类体系（三公九卿、郡县、军职等）


## [78dda9c1f29d] (2026-03-31 15:26)
**整理参考网站资源，分离在线网站与深度参考文献**

Files: resources/references:, - 新增 websites.md，集中收录在线网站（简洁格式）, - 更新 README.md，移除在线网站详细描述，保留学术研究和技术工具


## [d0b5e52e5044] (2026-03-31 15:25)
**新增词表构建规划文档，明确通用词表是消歧先决工序**

Files: doc/spec:, - 新增 通用词表构建计划.md：1万+条史记名词词典的详细规划, * 明确工序定位：通用词表 → 实体消歧 → 专项词表深化, * 两阶段目标：未消歧版本 + 消歧后更新, * 完整数据结构、构建流程（6周计划）, * 关联Issue #90, - 新增 官职词表构建计划.md：500-1000条官职词典的专项规划, * 响应Issue #89（北大考古学生反馈）


## [5189d1ed8311] (2026-03-31 13:40)
**生成2026-03-30工作日志并明确X日日志计时规则**

Files: logs/daily:, - 新增 2026-03-30.md 工作日志（完整性修复/拼音/高亮开关）, - 微信群通知：10项核心工作（130章完整性91.5%、800+处修复、拼音标注、语义高亮开关）, - 改动意义三问：180字分析为什么做、解决什么、影响什么, CHANGELOG:, - 更新 2026-03-30 条目（新增4项、更改2项、文档1项）, - 核心成绩：130章完整性修复、拼音标注、语义高亮开关、表格校勘规范, - 所有条目包含commit链接和Issue链接


## [a0fdb95ba9bf] (2026-03-31 00:46)
**README核心数据验证与内容优化**

Files: README.md:, - 验证并更新核心数据（17,571实体、84,502标注、23类型等）, - 新增详细质量里程碑：事件时间反思5轮（~2,100处修正）、实体标注反思3轮（~12,000处修正）, - 更新管线技能数量：40→53个SKILL文件, - 优化"为什么是SKILL而非代码"：突出灵活性、可读性、普适性、可演进性四大优势, - 更新案例研究字数：150,000→107,000字（实际验证）, - 添加播客案例链接：EP02 AI侦探（荆轲刺秦案）, - 删除防篡改机制条目（移至质量保障部分）


## [68e9c8cb7bfd] (2026-03-30 22:30)
**新增标注开关按钮功能，关闭 #17**

Files: 核心功能:, - 新增右上角齿轮图标按钮，可打开/关闭配置面板, - 新增语法高亮开关选项，持久化保存用户偏好, - 批量更新131个章节HTML文件，自动注入配置面板, render_shiji_html.py:, - 新增配置面板HTML结构到生成模板（浮动按钮+配置面板）, - 新增settings-panel.js脚本引用, docs/css/shiji-styles.css:


## [8f3583777c90] (2026-03-30 22:23)
**新增表格校勘规范SKILL文档**

Files: 新增文件:, - skills/SKILL_01c_表格校勘规范.md (522行), 核心内容:, - 明确维基文库为《史记》十表的唯一权威底本, - 6类表格校勘问题总结与解决方案, - 多表章节处理规范（016章两张表案例）, - 表格格式规范和校勘流程, - 与SKILL_01b、SKILL_02g的关系说明


## [b51aa0a791a6] (2026-03-30 22:13)
**表格校勘规范完善，确立维基文库为校勘底本 closes #35**

Files: 表格校勘SKILL:, - 新增 skills/SKILL_01c_表格校勘规范.md, - 明确维基文库为《史记》十表的唯一权威底本, - 总结6类表格校勘问题及解决方案, - 补充多表章节处理规范（016章案例）, 表格完整性修复:, - 013章: 恢复赞文到txt和tagged文件, - 014章: 补充"十二诸侯... :"及太史公曰


## [b60113e6c7e7] (2026-03-30 16:08)
**7章实体标注质量提升：引号规范化、国名修正、按章反思**

Files: 完成7个章节（051/063/067/068/069/070/078）的系统性质量提升工作。, ## 核心成果, - 修正401处标注错误（批量242处+Agent深度反思159处）, - 7章全部通过文本完整性验证（0处实质差异）, - 新增3条标注规律（A71/A72/B4）, - 规律库更新至72条, ## chapter_md/, ### 引号规范化（5章，480处）


## [2010a50e2ff2] (2026-03-30 14:20)
**完善SKILL_10b工作日志维护规范并生成2026-03-29日志**

Files: logs/daily/:, - 新增 2026-03-29.md: 记录44章完整性校对、SKILL_10体系建立、6个Issue整合等工作, - 归档 SKILL_daily_wechat_summary.md.backup: 标注已整合进SKILL_10b, skills/SKILL_10b_每日工作日志维护.md:, - 精简文档62%（从610行降至276行）, - 更新微信通知格式：改动意义整合到代码块内，纯文本便于复制, - 新增"统计关键数据"步骤：3个git命令直接统计章节数/文件数/新增能力, - 新增"理解工作重点"步骤：不依赖自动分类，用数据验证结论


## [649c8d3260ba] (2026-03-30 04:39)
**在SKILL和Script两层面禁止嵌套标注**

Files: skills/:, - 新增 SKILL_03a §1.3.7 嵌套标注的禁止规则（7种错误模式、修复策略）, - 更新 SKILL_03a 标注铁律章节，明确禁止嵌套标注, - 新增 SKILL_04f 规则5：禁止嵌套标注（动词标注层面）, scripts/:, - 新增 lint_text_integrity.py --check-nested 功能, - 新增 detect_nested_annotations() 函数（名词+动词嵌套检测）, - 增强报告输出（嵌套标注详细列表、汇总统计）


## [71adacfd7f6c] (2026-03-30 03:13)
**完善SKILL_01b：补充脱字与内证校勘案例**

Files: skills/SKILL_01b_多版本互校底本.md:, - 新增"实际案例：脱字与补字校勘"章节, - 补充案例5: 011_孝景本纪补"免"字（外证校勘）, - 补充案例6: 045_韩世家补"年"字（内证校勘）, - 系统总结外证校勘vs内证校勘方法论, 外证校勘 vs 内证校勘:, - 外证校勘：依据其他版本的文字差异进行修改, - 内证校勘：根据文本内部规律判断脱字（即使所有版本都缺失）


## [12835f5d7f54] (2026-03-30 02:56)
**修复年表章节标注错误并改进lint脚本**

Files: chapter_md:, - 013_三代世表: 修正5处标点错误（删除4个多余逗号，改2个逗号为句号）, - 015_六国年表: 修正5处消歧标注错误（双重标注重复显示和姓氏省略）, scripts:, - lint_text_integrity.py: 添加URN元数据过滤功能，避免CTP引用标识被误报为错误, 🤖 Generated with [Claude Code](https://claude.com/claude-code), Co-Authored-By: Claude <noreply@anthropic.com>


## [24b494ff4628] (2026-03-30 01:39)
**整合REF类Issues到参考资源库**

Files: resources/references/README.md:, - 整合6个REF类GitHub Issues (#4, #22, #24, #30, #31, #32), - 新增"历史地图可视化"章节：chinawarfare.pages.dev, - 新增"古籍数字化平台"章节：识典古籍、巴黎圣母院数字化项目(e-NDP)、17-z.com, - 新增"技术工具与框架"章节：, - NLP工具：LTP, - 大语言模型：Qwen2.5、bitsandbytes量化工具, - AI辅助开发工具：Claude Code（含本项目6个应用场景）


## [c9c235a1aed7] (2026-03-30 01:32)
**精简SKILL_10a文档，删除通用管理内容**

Files: SKILL_10a:, - 删除通用gh命令说明、Issue统计、常见问题章节（113行，约20%）, - 精简567行→454行，聚焦本项目特有的七类标签体系和REF处理流程, - 新增"本项目特定规范"章节，强调史记项目特殊要求（REF归档、标注验证）, CHANGELOG.md:, - 新增2026-03-30条目，记录SKILL_10a简化工作, TODO.md:, - 更新最后修改日期为2026-03-30


## [ccd9bc559bab] (2026-03-29 23:52)
**新增SKILL_10项目管理类技能及4个具体管理技能**

Files: SKILL_10系列:, - 新增 SKILL_10_项目管理.md（总览文档，定义三大支柱）, - 新增 SKILL_10a_TODO和Issue管理.md（7类Issue分类体系）, - 新增 SKILL_10b_每日工作日志维护.md（7:00工作日划分规则）, - 新增 SKILL_10c_Git提交规范.md（HEREDOC格式与原子提交）, - 新增 SKILL_10d_CHANGELOG编写规范.md（精简原则与引用式链接）, SKILL索引:, - 更新 SKILL_00_管线总览.md（新增"项目管理模块"章节）


## [90a8789fc71e] (2026-03-29 22:09)
**完成archive/chapter与docs/original_text目录同步并修复引号错误**

Files: archive/chapter:, - 新增 10个表章完整内容（013-022），替换"(表略)"标记，新增约13000行, - 修复 004_周本纪.txt 引号配对错误（1处：左引号" → 右引号"）, archive/chapter_numbered:, - 新增 10个表章带行号版本（013-022）, archive/chapter_improved:, - 新增 10个表章完整内容（013-022）, archive/chapter_md_legacy:


## [b537c4d6ba50] (2026-03-29 17:22)
**将校对基准从docs/original_text切换到archive/chapter并完善SKILL索引**

Files: 核心脚本:, - 更新 scripts/lint_text_integrity.py: 底本路径改为 archive/chapter/, SKILL文档:, - 更新 SKILL_00_管线总览.md: 补充遗漏的8个SKILL文件（01a, 01b, 03c, 03e, 03f, 04f, 05e, 07d, 07e, 07f），完善管线流程图, - 更新 SKILL_01a_标注完整性维护.md: 完整性定义、版本优先级、与父SKILL关系说明, - 更新 SKILL_01b_多版本互校底本.md: 目录结构说明、同步更新原则, - 更新 SKILL_02c_三家注标注.md: 校勘对照路径, 项目文档:


## [1f81904f8746] (2026-03-29 16:36)
**精简并强化00-META-13技能迁移文档的实战指导**

Files: skills/:, - 移除所有完整代码样例，改为基础逻辑描述, - 新增3.0章节"反思与迭代贯穿全程"，强调机器+人工协作模式, - 重写阶段2为"粗标试点"流程：机器粗标→人工对比观察→记录遗漏误标, - 新增阶段3"反思实体类型差异"：提供完整反思提示词模板, - 新增阶段4"第二轮标注"：应用反思结果，对比v1 vs v2, - 强调实体类型是迁移第一关，错误会传播到后续工序, - 新增"实战流程总结"：3轮迭代的完整时间线和错误率目标


## [ad898a7756db] (2026-03-29 15:28)
**新增目录重构规范和SKILL_01a标注完整性维护技能**

Files: 新增文档:, - 新增 docs/SPEC_directory_restructure.md（目录重构和繁简映射完整规范）, - 新增 skills/SKILL_01a_标注完整性维护.md（lint工具使用和白名单管理）, - 新增 logs/daily/2026-03-28.md（03-28工作日志）, 更新文档:, - 更新 TODO.md（新增"待执行重构任务"章节）, - 更新 CHANGELOG.md（记录近期工作）, - 更新 CLAUDE.md（完善commit和PR规范）


## [66d77fa78aa5] (2026-03-29 15:11)
**完成001-004章节多版本互校并同步所有派生文件**

Files: archive/chapter/ (标准底本):, - 001_五帝本纪: 筴→策, - 002_夏本纪: 暐→檋 (2处), - 003_殷本纪: 饹→奔, 彊→强, - 004_周本纪: 饹→奔 (4处), ？→历, 修复伯冏断行, 派生文件同步 (保持原有格式):, - 更新archive/chapter_improved/ (保留空行格式), - 更新archive/chapter_numbered/ (保留[N]编号)


## [0460bbdedbb0] (2026-03-28 13:16)
**新增03-25至03-27工作日志及完善SKILL规范**

Files: logs/daily/:, - 新增 2026-03-25.md: 记录10次提交（元技能草稿、知识本体v1文档、目录重构等）, - 新增 2026-03-26.md: 记录7次提交（史记常识库、溯源推理实验室、26部史料文献等）, - 新增 2026-03-27.md: 无提交日，使用太史公曰格式（32字四字句赞文）, - 更新 SKILL_daily_wechat_summary.md: 新增"无提交日的太史公曰"处理规则, SKILL规范完善:, - 明确无提交日格式: "太史公曰：是日无所书" + 32字赞文, - 赞文要求: 8个四字句，共32字（仅计汉字，不含标点）


## [54cb86bfaf99] (2026-03-28 13:05)
**更新所有相关目录的README文档**

Files: 根目录:, - 更新 README.md:新增史源推理最新成果(12个案例,150K字), - 新增防篡改机制介绍链接, labs/:, - 更新 README.md:新增source-inference模块重大更新说明, - 说明整合李开元30+方法和安史之乱8种方法, - 记录案例总数12个,总字数约150,000字, labs/source-inference/:


## [91dfd7a031d0] (2026-03-26 17:06)
**建立防篡改机制并记录P0级bug修复任务**

Files: docs/:, - 新增 ANTI_TAMPERING.md:详细记录防篡改机制和应急响应流程, - 记录事件001:lint日志被篡改(+5105/-1167行), 项目根目录:, - 新增 .claudeignore:声明只读文件(logs/lint_text_integrity.txt, data/txt/), - 更新 TODO.md:新增P0级bug修复任务, 防护措施:, - 强调不要git restore(会丢失工作)


## [318f0e6b2cb7] (2026-03-26 15:40)
**新增两个《安史之乱》方法论应用案例及配套文档**

Files: labs/source-inference/:, - 新增 案例11_长平之战(33KB):首次财政计算揭示赵王换将真因, - 新增 案例12_冯谖烧券买义(36KB):首次经济学分析战国债务免除, - 新增 知识图谱对齐说明:规范案例与知识图谱的关联方法, - 新增 详细报告_安史之乱新增方法:总结8种方法的创新应用, resources/publications/draft/:, - 新增 养虾人列传_太史公版:AI文风实验, - 新增 故事宇宙的时间开始了(两版本):创作实践


## [075cd04a577b] (2026-03-26 14:56)
**更新项目文档:记录常识库建设和反常检测成果**

Files: README.md:, - 新增 史记常识库介绍(10大类, 108+条目), - 新增 基于常识库的系统化反常检测成果展示, - 更新 矛盾分析实验室描述, CHANGELOG.md:, - 新增 2026-03-26条目,详细记录本日变更, - 史记常识库体系(综合常识库+索引+首轮提取报告), - 反常检测实验(10个案例, 3大模式)


## [d5ecfbf9c379] (2026-03-26 14:53)
**完善逻辑推理方法论体系:新增真实性推理SKILL和矛盾检测方法**

Files: skills/:, - 更新 SKILL_07_逻辑推理.md: 完善子工序索引,新增07e真实性推理, - 新增 SKILL_07e_真实性推理.md: 七大推理方法(医学/法律/科学/动机/逻辑/沉默证据/史源批判), labs/contradiction-analysis/:, - 新增 contradiction_detection_methodology.md (11KB): 跨章节矛盾检测系统方法, - 新增 contradiction_to_anomaly_mapping.md (12KB): 矛盾→反常映射规则与数据流转, 核心内容:, - 建立完整的逻辑推理子工序体系(07a-07e)


## [81c1a5f63a53] (2026-03-26 14:42)
**建立史记常识库体系并完成首轮反思迭代提取**

Files: kg/common-sense/:, - 新增 README.md (27KB, 10大类常识, 100+条目), - 新增 INDEX.md (7.2KB, 知识库索引, 规划9个专题常识库), - 新增 extracted_knowledge_2026-03-26.md (25KB, 首轮提取8个高质量常识), skills/:, - 更新 SKILL_07c_反常推理.md: 新增第七章"常识推断方法"(六轮反思迭代), - 新增 SKILL_07f_历史专著方法提炼.md, labs/contradiction-analysis/:


## [fb89865b1a06] (2026-03-26 14:16)
**完善溯源推理实验室:新增李开元方法论总结与8个深度案例**

Files: labs/source-inference/:, - 新增 README_李开元方法论总结.md (李开元四部曲完整方法论体系,30+种方法), - 新增 案例03_秦始皇身世.md (应用《秦谜》7种方法的完整分析,16K), - 新增 案例04_沙丘之谋.md (密室政变史源传播链分析,22K), - 新增 案例05_子婴诛赵高.md (动机分析+临场体验,35K), - 新增 案例06_破釜沉舟.md (反常检测+战争逻辑分析,27K), - 新增 案例07_义帝被杀.md (排除法+性格一致性检验,24K), - 新增 案例08_萧何诱杀韩信.md (家族史料批判+多源拼图,23K)


## [12583eafeeaf] (2026-03-26 01:03)
**新增四个元技能草稿文档,总结知识工程核心方法论**

Files: skills/draft/:, - 新增 META-SKILL-候选列表.md（识别15个候选元技能）, - 新增 META-SKILL-批量反思管线.md（大规模质量审查的四阶段工程化方法）, - 新增 META-SKILL-增量式数据更新.md（数据持续积累的合并策略）, - 新增 META-SKILL-建设逻辑留痕.md（AI时代的可复现性保障）, - 新增 META-SKILL-结构颗粒度光谱.md（任务驱动的知识表示选择）, 核心价值:, - 总结项目演化过程中的通用方法论


## [97f371fe9373] (2026-03-26 00:14)
**完善司马迁文风SKILL使用说明和发布材料**

Files: labs/sima-qian-style/:, - 更新 README.md：, - 新增ZIP包下载方式说明（方便非git用户安装）, - 新增示例05链接（职场会议记）, - 补充项目地址和作者信息, - 删除未实际引用的文献, - 新增 sima-qian-style.zip：打包发布材料（含完整SKILL文件和示例）


## [38e5c50607c9] (2026-03-26 00:11)
**完善知识本体v1文档体系，新增帮助文档和生成脚本**

Files: 本体文档 (kg/ontology/):, - 更新 README.md：明确SKU全称为"标准知识单元"（Standard Knowledge Unit）, - 更新 ontology-v1/README.md：重构快速导航，指向 help/ 目录核心文档, 帮助文档 (kg/ontology/ontology-v1/help/):, - 新增 README.md：帮助文档目录总览, - 新增 CONTENT_GUIDE.md：15,000+字完整内容指南, - 新增 CATALOG_CN.md：675项SKU详尽目录（表格格式）, - 新增 relationships_table.md：1,336条关系三元组表格


## [4af7c602c4ba] (2026-03-25 16:27)
**重构知识本体目录结构，为多版本管理做准备**

Files: kg/ontology/:, - 新增 ontology-v1/ 子目录（迁移原有文件）, - 新增 ontology-v1/README.md（v1 版本说明）, - 更新 README.md（改为版本索引和导航）, - 迁移所有原有文件到 ontology-v1/（6个索引文件 + 434个SKU目录，共1359个文件）, 🤖 Generated with [Claude Code](https://claude.com/claude-code), Co-Authored-By: Claude <noreply@anthropic.com>


## [ed2e731086ee] (2026-03-25 14:37)
**重构史记地铁图时间轴对齐架构（WIP：存在已知bug）**

Files: 架构设计:, - 新增完整的时间轴对齐架构规范文档, - 设计三层坐标系统（Year → SVG-X → Screen-X）, - 明确定义4个核心对齐要求（R1-R4）, 代码重构:, - 重构坐标转换函数为清晰的三层架构, - yearToSvgX(): 年份→SVG坐标（纯函数）, - svgToScreenX(): SVG坐标→屏幕坐标


## [b7d4091575bf] (2026-03-25 14:40)
**Merge pull request #28 from rohan-tessl/improve/skill-review-optimization**

Files: feat: improve skill scores for shiji-kb


## [47664cf5a7d8] (2026-03-25 13:05)
**部署史记争霸游戏到GitHub Pages并修复游戏代码**

Files: app/game:, - 修复 game.js 章节结构语法错误（完整的4章结构）, - 新增 deploy_to_docs.sh 部署脚本（一键部署到docs目录）, - 新增 DEPLOY.md 部署指南文档, - 更新 README.md 添加在线访问和部署说明, docs/app/game:, - 部署游戏到 GitHub Pages, - 复制所有核心文件（index.html, game.js, styles.css）


## [f341729f236f] (2026-03-24 18:16)
**新增寿命推理过程文档和姓氏转换脚本**

Files: kg/entities/data/:, - 新增 lifespan_reasoning_process.md (寿命推理过程记录), - 更新 person_lifespans.json (寿命数据扩充), kg/entities/scripts/:, - 新增 convert_xingshi_md_to_json.py (MD→JSON完全转换脚本，备用), - 仅转换 MD 中的详细表格记录, - 作为 update_xingshi_from_md.py 的备选方案, 🤖 Generated with [Claude Code](https://claude.com/claude-code)


## [b217ded6e90b] (2026-03-24 18:14)
**新增2026-03-24工作日志和CHANGELOG**

Files: CHANGELOG.md:, - 新增2026-03-24条目, - 记录十表交互式查看器和姓氏查询功能, - 记录数据发布和转换工具, logs/daily/2026-03-24.md:, - 详细记录十表查看器开发过程, - ag-Grid集成（v31.0.0）, - 显示优化（分页、固定表头、固定滚动条）


## [66aa397fdf0e] (2026-03-24 18:14)
**优化十表查看器的显示和交互体验**

Files: docs/special/tables.html:, - 恢复分页显示：每页100行（可选50/100/200/500）, - 表格高度：600px → 700px固定高度, - 布局模式：autoHeight → normal（支持内部滚动）, - 表头固定：position sticky, top: 0, z-index: 102, - 横向滚动条固定：.ag-body-horizontal-scroll, top: 48px, z-index: 101, - 固定在表头正下方, - 纵向滚动时始终可见在视口顶部


## [a26af34aa3cf] (2026-03-24 18:13)
**新增姓氏宗族交互式查询功能和数据转换工具**

Files: docs/special/xingshi.html:, - 新增人物姓氏查询表（ag-Grid表格组件）, - 12列详细信息：人名、姓、氏、名、字、时期、姓源、氏类型、氏来源、置信度、推理规则、章节, - 搜索、筛选、排序、CSV导出功能, - 实时统计信息（总人数、显示人数、先秦人物数）, - 分页显示100行，固定表头和第一列, 数据发布:, - 新建 docs/special/data/xingshi/ 目录


## [cc94b0de8776] (2026-03-24 16:55)
**优化十表数据查看器的显示和交互体验**

Files: docs/special/tables.html:, - 修改默认分页：100行 → 无分页（显示全部数据）, - 表格高度：固定600px → 自动高度（domLayout: 'autoHeight'）, - 第一列固定：添加 pinned: 'left' 配置, - 表头固定：position sticky，z-index 102, - 横向滚动条固定：三个CSS选择器确保固定在表头下方, - .ag-body-horizontal-scroll-viewport, - .ag-body-horizontal-scroll


## [f1fffe15557d] (2026-03-24 14:13)
**feat: improve skill scores for shiji-kb**

Files: Hey 👋 @baojie, I ran your skills through `tessl skill review` at work and found some targeted improvements. Here's the full before/after:, | Skill | Before | After | Change |, |-------|--------|-------|--------|, | military-campaign-protocol | 21% | 85% | +64% |, | music-governance-method | 21% | 80% | +59% |, | self-recommendation-strategy | 21% | 80% | +59% |, | five-zones-governance | 22% | 79% | +57% |


## [f78bfc3839be] (2026-03-24 16:36)
**新增十表交互式数据查看器**

Files: docs/special/:, - 更新 tables.html：嵌入ag-Grid交互式表格查看器，双标签页设计（查看器+索引）, - 新增 table_viewer.html：独立的表格查看器页面, - 新增 README_table_viewer.md：详细使用说明文档, - 新增 data/tables/*.json：11个十表JSON数据文件（约650KB）, scripts/:, - 新增 publish_tables_data.py：数据发布脚本，将JSON从data/复制到docs/, - 新增 verify_table_links.py：链接验证脚本，检查所有相对路径有效性


## [89e7b1c318da] (2026-03-24 15:14)
**更正2026-03-23工作日志和CHANGELOG（按正确时间范围）**

Files: 时间范围修正:, - 修正为 2026-03-23 07:00 ~ 2026-03-24 07:00（正确）, - 之前错误地使用了 2026-03-22 07:00 ~ 2026-03-23 07:00, 工作日志更新:, - 完成009-030章第三轮实体标注反思（22章大规模修正）, - 新增谥号索引系统（覆盖诸侯王/小国/大夫家族）, - 新增语义关系索引系统并重建实体页面, - 修复嵌套刑法标注错误


## [d57f1504a3d4] (2026-03-24 15:08)
**新增2026-03-23工作日志和CHANGELOG条目**

Files: 工作日志:, - 完成007-008章实体标注审核和修正, - 新增指代消解SKILL规划, - 新增混合语义分析实验框架, - 新增普通文本语义标注阅读实验, - 优化42个SKILL文件的front matter描述, - 新增HanLP和Qwen模型测试文档, - 重构目录结构创建resources目录


## [bbe1cf3349ba] (2026-03-24 14:53)
**完善五帝本纪段落语义关系可视化系统**

Files: 段落结构数据:, - 更新 paragraph_relations_001_enhanced.json (99段落, 290关系), - 更新 paragraph_relations_001.json (99段落基础结构), - 新增 8种关系类型: temporal/causal/genealogy/hierarchy/parallel/contrast/meta/elaboration, 数据提取脚本:, - 优化 extract_paragraph_structure.py: 支持列表项、对话、引文提取, - 优化 analyze_paragraph_relations.py: 多维语义关系识别, 可视化增强:


## [cbdfb68a5268] (2026-03-24 11:07)
**新增五帝本纪段落关系知识图谱及语义标签系统优化**

Files: 知识图谱系统:, - 新增 段落结构提取工具（extract_paragraph_structure.py）, - 新增 段落关系深度分析工具（analyze_paragraph_relations.py）, - 新增 知识图谱可视化生成器（render_structure_knowledge_graph.py）, - 新增 五帝本纪段落关系数据（101个关系，8种类型）, - 新增 交互式知识图谱页面（structure.html）, 语义标签统一:, - 新增 语义标签配置模块（semantic_tags.py）


## [6e387021bd62] (2026-03-23 23:43)
**新增谥号索引系统和SKILL文档更新**

Files: 谥号索引:, - 新增谥号索引需求说明（谥号识别逻辑、爵位等级、前缀验证规则）, - 新增build_shihao_index.py脚本（提取470人、68种谥号）, - 生成shihao_index.json数据文件和shihao.html可视化页面, SKILL文档:, - SKILL_03b：添加对谥号识别规则的引用链接, - SKILL_07a：更新人物生卒年推断方法, - SKILL-03c-rules：补充实体标注规则


## [c73917c4c11e] (2026-03-23 19:45)
**新增语义关系索引系统并重建实体页面**

Files: doc/predicate:, - 新增 README更新清单.md（谓词索引开发待办事项）, - 新增 语义关系索引实现说明.md（技术实现文档）, kg/entities:, - 新增 scripts/build_verb_index.py（谓词索引构建脚本）, - 新增 scripts/generate_verb_html.py（谓词分类HTML生成器）, - 新增 data/verb_index.json（2285个谓词关系索引）, - 更新 data/entity_index.json（重建实体索引）


## [30d1fadd5310] (2026-03-23 03:28)
**优化所有SKILL文件的front matter描述符合Anthropic标准**

Files: scripts/:, - 新增 update_skill_frontmatter.py (批量更新工具), - 新增 validate_skill_frontmatter.py (格式验证工具), skills/:, - 更新所有43个SKILL文件的description,增强触发条件和使用场景, - 为14个META文件添加完整的front matter, - 所有description现包含: 功能描述+使用场景+触发条件+具体示例, - 验证通过率: 57/57 (100%)


## [50ff80ae68c5] (2026-03-23 03:17)
**新增2026-03-22工作日志和CHANGELOG条目**

Files: logs/daily:, - 新增 2026-03-22.md（完整工作日志，含微信群通知）, - 更新 SKILL_daily_wechat_summary.md（添加YAML frontmatter）, CHANGELOG.md:, - 新增 2026-03-22 日期条目（按规范格式）, - 新增：普通文本语义标注阅读系统、指代消解SKILL、混合语义分析实验, - 修复：002-008章第三轮反思99处修正, - 更改：目录结构重构、SKILL文件结构化


## [2799ca57c130] (2026-03-23 01:56)
**新增指代消解SKILL规划**

Files: skills/:, - 新增 SKILL_02i_指代消解.md（人称代词、身份指代语义消解规范）, - 更新 SKILL_00_管线总览.md（新增02i指代消解条目）


## [17db94f43066] (2026-03-23 01:54)
**新增HanLP测试和Python版本兼容性文档**

Files: 混合语义分析实验:, - 新增 test_hanlp.py - HanLP实体标注测试脚本, - 新增 NLP_TOOLS_COMPARISON.md - 5种NLP工具详细对比(LTP/HanLP/Stanza/spaCy/jieba), - 新增 NLP_TOOLS_TEST_RESULTS.md - Python 3.13兼容性实测结果, - 新增 PYTHON_VERSION_GUIDE.md - Python版本选择指南(推荐3.10/3.11), - 更新 QUICKSTART.md - 添加Python版本警告, - 更新 README.md - 添加新文档链接, - 更新 TEST_STATUS.md - 记录HanLP测试状态


## [b293ab20a732] (2026-03-23 01:36)
**记录LTP工具测试失败，新增Qwen模型测试和文档**

Files: 混合语义分析实验:, - 新增 LTP兼容性问题文档（LTP_COMPATIBILITY_ISSUE.md）, - 新增 LTP状态报告（LTP_STATUS.md）, - 新增 实验总体状态文档（STATUS.md）, - 新增 测试状态跟踪（TEST_STATUS.md）, - 新增 Qwen内存问题记录（QWEN_MEMORY_ISSUE.md）, - 新增 Qwen测试总结（QWEN_TEST_SUMMARY.md）, - 新增 脚本使用说明（SCRIPTS_README.md）


## [f04b420abe39] (2026-03-22 10:56)
**整理根目录：移动脚本和报告到对应目录**

Files: 脚本移动:, - analyze_tagged.py → scripts/, - batch_reflect_liezhuan.py → scripts/, 报告移动:, - VERB_TAGGING_REPORT.md → doc/predicate/, 根目录保留:, - 核心文档：README/CHANGELOG/TODO/CLAUDE, - 核心工具：render_shiji_html.py/generate_all_chapters.py


## [02cce8dbbb7e] (2026-03-22 10:48)
**重构目录结构：创建 resources/ 统一管理静态参考资料**

Files: 目录重组:, - 新建 resources/ 目录，集中管理所有静态参考资料, - 从 doc/ 移出 publications/、references/ 到 resources/, - 从 docs/ 移出 help/CONTRIBUTING.md 到 resources/help/, - 移动 PROJECT_STRUCTURE.md 到 resources/help/, - 移动 TECH_ARTICLE_RENDERER.md 到 resources/publications/, 文档更新:, - README.md: 删除重复内容（43行），更新所有路径引用，添加参与指南链接


## [89b1c38ac0f9] (2026-03-22 02:13)
**为所有SKILL文件添加YAML frontmatter**

Files: skills/:, - 为41个SKILL_*.md文件添加frontmatter（1个已有，跳过）, - Frontmatter包含: name, title, description三个字段, - name字段采用kebab-case格式（如skill-01, skill-03a）, - title和description从原标题提取, scripts/:, - 新增 add_skill_frontmatter.py: 批量处理脚本, - 自动提取标题和描述

为所有SKILL文件添加YAML frontmatter
name: skill-01
title: 古籍校勘
description: 从底本到定本的文字审校
```


## [b52547466889] (2026-03-22 02:09)
**更新构建生成的HTML和实体索引文件**

Files: 基于004-005章标注修正，重新生成相关页面：, docs/chapters:, - 更新30个章节HTML页面（反映最新的标注修正）, docs/entities:, - 更新所有实体类型HTML页面（反映新增实体和修正）, - 更新 timeline.html, index.html 等汇总页面, kg:, - 更新 entity_index.json（实体索引）


## [970a465c17da] (2026-03-22 01:11)
**强化标注铁律：明确禁止修改原文字符和标点符号**

Files: CLAUDE.md:, - 新增"⚠️ 标注铁律（最高优先级）"章节, - 明确列出5项禁止操作（增加/删除/替换字符、修改标点、添加引号）, - 说明允许的操作（只能添加〖TYPE〗标记）, - 提供验证方法（lint_text_integrity.py）, skills/SKILL_03a_实体标注.md:, - 扩展"铁律"说明，从3行扩展到20行, - 分类说明：


## [4b75ebf2fd2a] (2026-03-22 01:06)
**003章第三轮实体反思完成 + 引号规范化 + lint工具增强**

Files: chapter_md:, - 002_夏本纪: 9处时长消歧修正（第二轮遗留）, - 003_殷本纪: 28处实体标注修正 + 34处引号格式规范化（半角→全角）, - 11处刑法动词〖[〗, - 8处群体身份〖#〗, - 4处数量〖$〗, - 2处器物〖•〗, - 2处制度〖^〗


## [ef9ab74db53e] (2026-03-21 17:50)
**太史公曰Skill重构：Claude Skill标准架构**

Files: 目录结构:, - 重命名 SKILL-太史公曰.md → SKILL.md（添加YAML frontmatter）, - 创建 references/ 子目录（三层引用：modern-terms, classical-chinese, style-features）, - 创建 evals/ 示例目录（5个完整示例）, - 更新 README.md（所有路径引用）, 示例优化:, - 新增 example-05-workplace-rant.md（阿里黑话职场吐槽）, - 修复 example-03（"民所有、民所治、民所享" → "民有、民治、民享"）


## [a4db423fb1b4] (2026-03-21 17:00)
**完成第二轮反思汇总分析与SKILL优化**

Files: doc/entities/第二轮反思汇总分析:, - 新增 Meta-01_多层次知识提炼元反思案例.md（904行）, - 新增 文档A_第二轮反思新增知识汇总.md（727行）, - 新增 文档A_第二轮反思新增知识汇总_补充版.md（1779行）, - 新增 文档B_知识分类与规律抽象.md（1773行）, - 新增 文档C_SKILL更新建议与实施方案.md（1470行）, skills:, - 更新 00-META-06_SKILL优化与演化.md（新增30行）


## [da87e56fdb74] (2026-03-21 15:15)
**文档重构：CHANGELOG按日归并+旧版详细信息归档+管理指南创建**

Files: CHANGELOG:, - 重构为按日期条目（2月5个日期，3月17个日期）, - 删除冗余章节（技术栈变更、贡献者、许可证）, - 修复141处commit链接格式, - 从1,310行精简至452行（65.5%减少）, - Commit覆盖率从24.8%提升至67.1%（74→200个）, 工作日志归档:, - 14个工作日志附加旧版CHANGELOG详细信息（ba948acc版本）


## [1faac2930de0] (2026-03-21 12:09)
**CHANGELOG修复：补全commit链接格式**

Files: CHANGELOG.md:, - 修复：81处commit引用补全为完整GitHub链接, - 格式：[hash] → [hash](https://github.com/baojie/shiji-kb/commit/hash), - 覆盖：3月8-20日所有条目及2月、1月归并条目, 🤖 Generated with [Claude Code](https://claude.com/claude-code), Co-Authored-By: Claude <noreply@anthropic.com>


## [77a679ee2c04] (2026-03-21 12:47)
**重组doc/entities目录结构：按任务类型分类**

Files: doc/entities/:, - 新增 README.md 导航文档, - 创建 7个中文子目录按任务分类, - 移动 29个报告文件到对应子目录, - 删除 1个备份文件, 子目录结构:, - 第一轮按章实体反思/ (1个文件，9456处修正), - 第二轮按章实体反思/ (14个文件，2230处修正)


## [e55c03c3e942] (2026-03-21 11:52)
**CHANGELOG重构：按日期归并，三层文档体系**

Files: CHANGELOG.md:, - 重构：由684行精简至362行（-47%）, - 新增：3月8-20日按日组织，每日附工作日志链接, - 归并：3月上旬、2月、1月、2025年2-3月各为一节, - 精简：删emoji、冗长列表、重复说明，保留commit链接, - 体系：CHANGELOG（总结）→ daily logs（详志）→ commits（代码）, CLAUDE.md:, - 新增：CHANGELOG编写规范（97行）


## [c7a0d55ccb52] (2026-03-21 01:37)
**新增葛底斯堡演讲示例及示例编号修正**

Files: sima-qian-style:, - 新增 example-03-gettysburg.md（林肯经典演讲，272字完整转换）, - 修复 example-02-shiji-kb-full.md 标题编号（03→02）, - 更新 README.md 中所有示例引用（补充示例03，修正示例02链接）, 🤖 Generated with [Claude Code](https://claude.com/claude-code), Co-Authored-By: Claude <noreply@anthropic.com>


## [0117a82581be] (2026-03-21 01:23)
**新增司马迁文风研究实验及labs目录重组**

Files: sima-qian-style/:, - 新增 SKILL-太史公曰.md（主SKILL，高级层）, - 新增 SKILL-白话转文言.md（基础层，9大类转换规则）, - 新增 SKILL-现代名词古化.md（子技能，7大类名词词典）, - 新增 SKILL-核心特征.md（太史公文笔8大维度特征）, - 新增 README.md（快速上手教程，三种使用方法）, - 新增 examples/example-01-jobs.md（乔布斯列传，人物传记体）, - 新增 examples/example-02-shiji-kb-full.md（shiji-kb记，项目介绍，333字完整版）


## [21582643b171] (2026-03-20 23:25)
**参与指南文档与CHANGELOG系统性更新**

Files: docs/help/:, - 新增 CONTRIBUTING.md 参与指南, - Pull Request 完整流程（6步）, - Issue/Discussion 反馈渠道说明, - 常见贡献类型和注意事项, CHANGELOG.md:, - 补充3月17-20日遗漏commit（约50个）, - 补充3月15-16日遗漏commit（约22个）


## [6360679d9666] (2026-03-20 13:24)
**新增技术文章《从历史书中探索知识图谱》及文档更新**

Files: 文档:, - 新增 技术文章PDF《从历史书中探索知识图谱》(14页，2026-03-19), - 更新 README.md：添加技术文章章节与核心数据表条目, - 更新 TODO.md：记录2026-03-20完成项, - 移动 render_tech_article.py 至 doc/publications/draft/, 🤖 Generated with [Claude Code](https://claude.com/claude-code), Co-Authored-By: Claude <noreply@anthropic.com>


## [036853290e0a] (2026-03-20 13:03)
**新增技术文章《从历史书中探索知识图谱》及渲染工具**

Files: archive:, - 新增 6寸版《史记》-有十表.pdf, css:, - 新增 kg-tech-article-styles.css (技术文章样式表), doc:, - 新增 TECH_ARTICLE_RENDERER.md (技术文章渲染器文档), doc/publications:, - 新增 SKILL_录音转文本校对.md (录音转文本校对技能文档)


## [c4c568cc9b93] (2026-03-20 12:02)
**归档文件整理：繁简体标识与脚本添加**

Files: archive/:, - 新增 remove_annotations.py 和 remove_annotations_v2.py 注释移除脚本, - 新增 史記正文.繁体.txt, - 重命名 史記.epub → 史記.繁体.epub, - 重命名 史記三家注.txt → 史記三家注.繁体.txt, - 重命名 史記三家註.epub → 史記三家註.繁体.epub, - 重命名 史记.txt → 史记.简体.txt, 🤖 Generated with [Claude Code](https://claude.com/claude-code)


## [926d3b30b3c8] (2026-03-20 01:20)
**审阅 skill  00-META-00_好东西都是总结出来的**


## [ca8a6f71560b] (2026-03-19 16:21)
**文档优化：修正关键术语与大幅扩展方法论文档**

Files: README.md:, - 修正：将"自下而下涌现"改为"自下而上涌现", - 修正：将"核心瓶颈"从"策展"更新为"反思/进化"，更准确体现2026年本体工程的核心挑战, doc/publications/draft/agentic_ontology_101.md:, - 新增：Part I（范式转变）章节，对比2001与2026本体工程的核心差异, - 新增：Part II（三大方法论支柱）, - OTF+JIT+Bootstrap元方法的完整阐述, - 反思循环的四阶段工作流与收敛性证明


## [4c863aca989b] (2026-03-19 20:10)
**临时文件夹整理：合并 tmp/ 到 temp/ 并完善忽略规则**

Files: 工程优化:, - 删除 tmp/ 文件夹，统一使用 temp/ 作为临时工作目录, - 迁移 tmp/ 中的3个报告文档至 temp/reports/, - 迁移 tmp/ 中的3个TSV数据文件至 temp/misc/, - 更新 .gitignore 添加 temp/ 忽略规则, 文档更新:, - 新增 SKILL_03f_实体边界错误综合反思.md, - 更新 TODO.md


## [99af56d602c7] (2026-03-19 19:36)
**实体边界错误综合反思与修复：75处边界切分错误修正**

Files: 边界错误修复:, - 修复75处真实边界错误，涉及29章, - 3批次修复（诸侯服2处 + 诸X类59处 + 群X类+入臣14处）, - 创建3份完整备份确保可恢复性, 修复详情:, - 诸侯边界错误: 28处（诸〖;侯〗 → 〖#诸侯〗）, - 诸侯王边界错误: 20处（诸〖;侯王〗 → 〖#诸侯王〗）, - 诸将边界错误: 11处（诸〖;将〗 → 〖#诸将〗）


## [cc4d3d43633e] (2026-03-19 13:32)
**文档重构：主页与出版物目录全面更新**

Files: 根目录:, - 新增 PROJECT_STRUCTURE.md：完整项目目录树文档（384行）, - 更新 README.md：叙事全面重构, - 新增"三大突破"专节（Agentic Ontology、可复用方法论、涌现洞见）, - 新增"错误与修正"专章（为什么有错误、怎么修正、如何报错）, - 优化信息架构：视觉优先、故事导向、成本透明, - 简化报错流程：截图上传即可，无需填写复杂表单, - 备份 README.md.backup-2026-03-19


## [c38912b0a062] (2026-03-19 12:09)
**文档更新：SKILL编号规范化与PDF书籍优化**

Files: skills/:, - 修复 所有管线SKILL文件标题缺失编号问题（17个文件）, - 更新 所有元技能标题格式从"META:"改为"元技能00"格式（14个文件）, doc/publications/meta-skill-book/:, - 更新 微信号从baojie_xigua改为baojiexigua, - 优化 PDF分页策略，允许代码块、表格等区块跨页显示, - 更新 README.md作者信息, - 重新生成 HTML和PDF（425页，减少84页空白）


## [557609d77c5f] (2026-03-19 03:03)
**文档更新：CSS v5.4版本说明和HTML重新生成**

Files: 文档更新:, - 更新 README.md: 添加CSS v5.4升级说明, - 更新 SKILL_09a: 更新实体速查表和设计原则(v5.4), - 更新 实体渲染规划.md: 添加版本历史v5.4条目, 新增文档:, - 新增 CSS版本历史_v5.4.md: 完整版本演进文档, - 新增 实体渲染规划_v6_增强版.md: v6.0设计提案, - 新增 更新日志_2026-03-19_CSS_v5.4.md: v5.4发布说明


## [9a21080bb9fe] (2026-03-19 02:32)
**重新生成HTML和索引：应用身份标注修复更新**

Files: docs/chapters/:, - 更新 全部130章HTML - 应用身份标注修复后的渲染, docs/entities/:, - 更新 concept.html, identity.html, index.html - 实体索引页面, docs/css/:, - 更新 shiji-styles.css - CSS样式同步（备份v4, 应用v5）, - 新增 shiji-styles-v4-backup.css - v4版本备份, - 新增 shiji-styles-v5.css - v5版本


## [a5eac08f7aa9] (2026-03-19 02:31)
**备份文件：身份标注修复与动词迁移备份**

Files: backups/:, - 新增 identity_fix_121/ - 121章《儒林列传》修复前备份, - 新增 identity_fix_global_20260319_012829/ - 全局身份标注修复前备份（130章）, - 新增 verb_migration_20260319_010720/ - 动词标注格式迁移备份（2章）


## [d86dd5c0fc95] (2026-03-19 02:31)
**新增工具脚本：身份标注修复与动词自动标注**

Files: scripts/:, - 新增 fix_identity_tagging.py - 身份标注修复基础工具, - 新增 fix_identity_tags_121.py - 121章《儒林列传》专用修复脚本, - 新增 fix_identity_tags_global.py - 全局身份标注修复脚本（处理8774处错误）, kg/entities/scripts/:, - 新增 auto_annotate_verbs.py - 动词自动标注工具


## [47bc8ad99a16] (2026-03-19 02:05)
**新增工具：动词格式混合错误批量修复脚本**

Files: 工具：, - kg/entities/scripts/fix_mixed_verb_format.py, 功能：批量清理 ⟦TYPE动词⟧[动词〗 混合格式, 正则：r'(⟦[◈◉○◇]([^⟧]+)⟧)\[([^\〗]+)〗', 用法：python fix_mixed_verb_format.py chapter_md/*.tagged.md, 文档：, - doc/predicate/动词标注格式错误修复报告_20260319.md, 完整记录问题发现、规模、修复方案和改进措施


## [31efb89f219e] (2026-03-19 01:03)
**构建更新：同步自动生成的HTML和JSON文件**

Files: 更新内容:, - docs/chapters/*.html（130个章节HTML）, - 基于更新后的tagged.md重新渲染, - 反映v3.2动词标注清理结果, - docs/entities/*.html（20个实体类型HTML）, - 实体索引页面更新, - CSS样式更新, - kg/chronology/data/year_ce_map.json


## [53667d0ac80d] (2026-03-19 01:02)
**文档完善：新增动词标注v3.2/v3.3迁移与扩展报告**

Files: 新增报告:, doc/predicate/:, - 动词标注Lint报告_v3.1.md, - v3.1质量检查报告, - 36处嵌套错误修复记录, - 动词标注清理报告_v3.2_20260319.md, - 旧格式动词清理详情, - 删除41处日常动词


## [7c5ab02be292] (2026-03-19 00:24)
**工具脚本维护与v3.1迁移报告**

Files: 迁移报告:, - 新增 doc/predicate/动词标注迁移报告_v3.1.md, - 删除 doc/entities/动词标注迁移报告_v3.0.md (已移至predicate), 脚本维护:, - 更新 build_entity_index.py 支持动词标注索引, - 更新 validate_tagging.py 验证动词标注格式, - 更新 lint_text_integrity.py 文本完整性检查, 🤖 Generated with [Claude Code](https://claude.com/claude-code)


## [5359bf7acc57] (2026-03-19 00:23)
**动词标注迁移v3.1：67章节更新**

Files: 章节更新:, - 更新 本纪章节（002-009）动词标注, - 更新 表类章节（014、019-020、028）动词标注, - 更新 世家章节（032-060）动词标注, - 更新 列传章节（062-093、112、121、130）动词标注, 备份文件:, - 新增 backups/verb_migration_20260319_001616/ 保存迁移前的67个章节备份, 迁移内容:


## [4536fd58bd58] (2026-03-19 00:07)
**动词标注体系升级：旧格式迁移至新分类标签**

Files: 脚本工具:, - 新增 migrate_verb_tags.py 动词标签迁移脚本, 备份文件:, - 新增 backups/verb_migration_* 保存迁移前的101个章节备份, 章节更新:, - 更新 本纪章节（005-009）动词标注, - 更新 表类章节（013-020）动词标注, - 更新 书类章节（023、025、028）动词标注


## [0139126978d5] (2026-03-18 21:03)
**知识图谱工具增强：动词分类体系与验证脚本**

Files: 文档:, - 新增 大规模知识库构造元技能方法论_摘要.md, - 更新 kg/README.md 添加动词分类体系说明, 动词分类体系:, - 新增 verb_taxonomy.md 动词六大类型分类体系, 脚本工具:, - 新增 query_verbs_by_type.py 按类型查询动词, - 新增 validate_verb_tagging.py 验证动词标注质量


## [8f2769ba4938] (2026-03-18 15:40)
**目录重构：元技能方法论移至 doc/publications**

Files: 出版物目录调整:, - 移动 publication/meta-skill-book/ → doc/publications/meta-skill-book/, - 移动 scripts/generate_meta_skills_pdf.py → doc/publications/meta-skill-book/, 路径更新:, - 更新 README.md 中的 PDF 下载链接, - 更新 CHANGELOG.md 中的目录路径说明, - 更新 generate_meta_skills_pdf.py 中的相对路径, - 更新 meta-skill-book/README.md 中的使用说明


## [2f9eb3aadfe7] (2026-03-18 15:24)
**元技能方法论PDF出版物发布**

Files: publication/meta-skill-book/:, - 新增 大规模知识库构造元技能方法论.pdf (2.6MB，14个元技能合集), - 新增 大规模知识库构造元技能方法论.html (HTML源文件), - 新增 大规模知识库构造元技能方法论_摘要.md (主持稿/新闻稿摘要，280/230/50字版本), - 新增 README.md (出版物目录说明文档), scripts/:, - 更新 generate_meta_skills_pdf.py 输出路径至 publication/meta-skill-book/, 项目文档:


## [ff6c7cfe47ee] (2026-03-18 15:12)
**新增：元技能PDF文档与章节目录页**

Files: doc/:, - 新增 大规模知识库构造元技能方法论.pdf (2.52MB), - 合并14个元技能文档为单一PDF, - 包含封面、目录、完整内容, - 作者：鲍捷 (baojie@gmail.com), - 副标题：以史记知识库为例, - 新增 大规模知识库构造元技能方法论.html (中间HTML文件), docs/chapters/:


## [cd87afa916f4] (2026-03-18 14:59)
**项目整理：目录重组、路径修复与文档更新**

Files: 目录结构:, - 移动 sections_data.json → kg/structure/data/sections_data.json, - 创建 kg/structure/ 目录存放文本结构元数据, - 新增 kg/structure/README.md（约1500个小节说明）, 脚本路径修复:, - 更新6个section相关脚本引用新路径, - 修正 generate_all_chapters.py 中预处理脚本路径:, - scripts/disambiguate_names.py → kg/entities/scripts/disambiguate_names.py


## [9de8f7ea82c6] (2026-03-18 14:51)
**重新生成所有章节HTML与实体索引**

Files: docs/chapters/:, - 重新生成 130个章节HTML文件, - 更新章节导航链接, - 更新实体标注渲染, docs/entities/:, - 更新 19类实体索引页面（人名/地名/官职等）, - 更新 timeline.html 编年索引, - 更新 entity_index.json 数据文件


## [31520b40db5d] (2026-03-18 14:44)
**元技能文档体系重构：审查、修复与哲学重定位**

Files: skills/:, - 新增 14个元技能文档（00-META-00 至 00-META-13）, - 重定位 META-14→META-00 为"元元技能"（所有元技能的根源）, - 统一标题格式为 "META: 标题 — 副标题", - 删除所有自动生成的目录（依赖编辑器outline功能）, - 为 01反思、02迭代工作流 添加相互引用章节, - 更新 SKILL_00_管线总览.md 增加3.0-3.2元技能索引体系, scripts/:


## [49b571579873] (2026-03-18 13:07)
**成语典故专项索引：增强HTML交互功能**

Files: scripts/成语提取与渲染:, - 新增 apply_manual_fixes.py：手动修正章节标注错误, - 更新 render_chengyu_html.py：添加索引和搜索功能, docs/special/成语HTML:, - 新增 成语索引区域（340条成语三列展示，可展开/收起）, - 新增 实时搜索功能（搜索成语/释义/章节/原文）, - 新增 平滑滚动与高亮定位, - 新增 快捷键支持（Ctrl+F聚焦搜索框）


## [42e5fab60946] (2026-03-18 12:52)
**战争事件识别系统（SKILL_05e）：完整实现**

Files: 新增Skill文档:, - SKILL_05e_战争事件识别.md: 战争事件专项提取方法论, - Event vs Fact多粒度建模, - 多源融合与矛盾记录机制, - 与SKILL_05d协作规划, 提取脚本:, - kg/events/scripts/extract_wars.py: 6阶段战争提取流程, - 识别→归并→LLM辅助→融合→补充→导出


## [6ed8460145a8] (2026-03-18 12:48)
**更新skill文档统计数据与标注格式至最新状态**

Files: SKILL文档更新:, - 更新SKILL_00管线总览：添加02g/02h/04f子工序，更新关系构建统计, - 更新SKILL_02结构分析：词表构建描述调整为19类专项词表, - 更新SKILL_02c三家注：实体标注从17类更新至18类, - 新增SKILL_02h词表构建：成语典故词表完整记录（340条）, - 更新SKILL_03实体构建：标注体系更新为v2.5（18类）, - 更新SKILL_04事件构建：CE标注覆盖率98.7%，新增战争事件736个, - 更新SKILL_05关系构建：事件关系7652条统计数据


## [eb97490ad84c] (2026-03-18 12:31)
**成语专项索引：完整提取与多格式输出**

Files: data目录:, - 新增 chengyu.json（3062行结构化成语数据）, - 新增 chengyu.md（8138行成语索引文档）, - 新增 chengyu_list.json（146个成语列表）, - 新增 chengyu_manual_fix.json（32个手动修正条目）, - 新增 taishigongyue.json/md（太史公曰数据）, - 新增 yunwen.json/md（韵文数据）, docs/special目录:


## [5ef381637376] (2026-03-18 04:09)
**韵文专项索引：96篇赞/诗歌/赋完整收录**

Files: scripts/:, - 新增extract_yunwen.py（提取赞/诗歌/赋，自动生成标题）, - 新增render_yunwen_html.py（HTML渲染，支持17种实体标注）, docs/special/:, - 新增yunwen.json (67KB) - 96篇韵文结构化数据, - 新增yunwen.md (50KB) - Markdown格式, - 新增yunwen.html (159KB) - HTML渲染，诗词排版, - 新增yunwen.pdf (2.3MB) - PDF打印版


## [054d2944a674] (2026-03-18 03:53)
**更新2026-03-17工作日志：完整记录第一轮反思与区块系统**

Files: logs/daily/:, - 更新2026-03-17.md, - 包含2026-03-17 07:00至2026-03-18 07:00的全部8次提交, - 第一轮实体反思完成（130章，修正1913处）, - 区块标签系统建立（太史公曰125篇，4种格式）, - 第二轮实体反思93章修正, - 每日工作日志系统上线, - 更新README.md


## [cf9f4f5c2a27] (2026-03-18 03:44)
**太史公曰PDF导出功能**

Files: scripts/:, - 新增generate_pdf.py（使用weasyprint从HTML生成PDF）, docs/special/:, - 新增taishigongyue.pdf（2.2MB，125篇太史公曰）, - 更新taishigongyue.html，添加PDF下载按钮, - 更新special_index.html，添加PDF下载入口, - 更新README.md，添加PDF格式说明, PDF特性：


## [849d8ac1a65a] (2026-03-18 03:30)
**区块标签系统：太史公曰专项索引与多格式输出**

Files: doc/:, - 新增BLOCK_TAG_SYSTEM.md设计文档（区块标签查询框架）, docs/special/:, - 新增专项索引体系（special_index.html主页）, - 新增太史公曰专项（125篇，96.2%覆盖率）, - 生成多格式输出：HTML/JSON/Markdown, docs/:, - 更新index.html，添加"📖 专项索引"入口


## [0cd03a76465a] (2026-03-18 03:21)
**第二轮实体反思：93章标注修正及增删字审查**

Files: chapter_md/:, - 修正93章实体标注错误（001-093）, - 更新三代世表、年表、书、世家、列传中的标注, doc/entities/:, - 新增第二轮按章实体反思总报告, - 新增增删字审查报告, - 新增037卫康叔世家和040楚世家专项反思报告, skills/:


## [9962ead7ed49] (2026-03-18 03:17)
**新增每日工作日志自动生成系统**

Files: logs/daily:, - 新增 README.md：系统说明和使用指南, - 新增 USAGE.md：详细用法和场景说明, - 新增 TIME_BOUNDARY.md：时间边界与统计规则文档, - 新增 SKILL_daily_wechat_summary.md：微信总结生成技能文档, - 新增 generate_log.py：单日日志生成脚本, - 新增 generate_all_daily_logs.py：批量生成历史日志脚本, - 新增 summarize_for_wechat.py：微信风格总结生成脚本


## [62d663e6318a] (2026-03-17 18:48)
**skill 3c 根据第一轮实体反思更新**


## [38b082c68e32] (2026-03-17 13:59)
**更新文档和HTML：第一轮实体反思完成**

Files: 文档更新:, - CHANGELOG.md: 新增"第一轮实体反思"条目（2026-03-17）, · 修正756处标注错误（013-130章）, · 全书累计1913处修正, · 新增4条反思规律, - README.md: 新增"标注质量"章节, · 第一轮实体反思：全书130章审查，修正1913处, · 原文完整性100%验证通过


## [d5d8e3eeb8d9] (2026-03-17 03:41)
**更新全部实体统计文档：15,190词条/102,851次标注**

Files: README.md:, - 实体统计 12,380→15,190词条，99,214→102,851次标注, - 类型数 11类→18类, docs/index.html:, - 首页介绍/标注类型/进度列表全部更新为18类, skills:, - SKILL_03a 统计表重建（v2.8口径）, - SKILL_02e/02f/05c 引用数据同步


## [5b7ad5a586ea] (2026-03-17 03:13)
**修复注释块渲染bug：长文本不再塞入div属性**

Files: render_shiji_html.py:, - ::: 后跟长文本（>20字或含实体标注）时，作为div内容渲染而非class/title属性, - 修复058/060两章HTML标签嵌套错误（期望</div>实际</span>/<a>）, docs/chapters:, - 重新生成 058_梁孝王世家.html、060_三王世家.html, Co-Authored-By: Claude Opus 4.6 (1M context) <noreply@anthropic.com>


## [1b35876f87ba] (2026-03-17 02:40)
**重建HTML/实体索引，更新反思文档和SKILL规则**

Files: docs/chapters:, - 重新生成39个受影响章节的HTML, docs/entities:, - 重建实体索引页（entity_index等21个HTML文件）, kg/entities/data:, - 重建 entity_index.json（12,380→更新后实体，邦国/氏族类型修正反映）, doc/entities:, - 按章实体反思报告：新增跨章人名反思章节（615处/37文件修正明细）


## [4a4255bf212b] (2026-03-17 00:37)
**012章反思：59处修正，新增3条SKILL规律**

Files: chapter_md:, - 012_孝武本纪: 帝号/王号→@人名14处、身份误标5处、人名误标官职5处、官职/制度类型修正8处、时长去标注12处、非实体/方位词去标注9处、康后→@人名2处、蝗→+生物1处、数字边界修正1处、老人天文去除2处, skills:, - SKILL_03c §三：新增职官+人名拆分规则、太牢属制度、日月器物天文、灾害生物标注、特指后妃名按人名；统计表增012章行, doc/entities:, - 按章实体反思报告：012章追加59处修正明细及章节特有发现, Co-Authored-By: Claude Opus 4.6 (1M context) <noreply@anthropic.com>


## [b468df8ca69b] (2026-03-16 21:24)
**011章第二次反思：补充汉姓规则，新增32处修正**

Files: chapter_md:, - 011_孝景本纪: 方位词去标注4处（东北/西方/西北）、类型修正4处（主父偃/@、郅将军拆分、日有食之边界、禁锢→刑法）、刘姓/他姓消歧24处（七国王/皇子/梁孝王诸子/萧系/陈蟜/周左车）, skills:, - SKILL_03c §三：新增侯号标官职规则、居官时长不标时间、嘉→申屠嘉拒绝案例、汉代姓氏约定段落；统计表011章更新至33处/合计491, doc/entities:, - 按章实体反思报告：011章追加第二次32处修正明细，进度表更新为~56处, .gitignore:, - 新增 logs/lint_text_integrity_chapter_md/ 排除规则


## [650aa7d3519b] (2026-03-16 20:30)
**v2.8格式统一：18类实体全部迁移为〖TYPE X〗格式，重新生成HTML**

Files: 标注格式:, - 新增 器物类型符号 * → •（黑点，避免Markdown加粗冲突），3,390处, - 新增 五类专用括号迁移为〖TYPE〗格式，共3,293处：, - 神话〚〛→〖?〗、典籍《》→〖{〗、礼仪〈〉→〖:〗, - 刑法【】→〖[〗、思想〔〕→〖_〗, chapter_md:, - 全部130章 tagged.md 应用格式迁移, docs/chapters:


## [9037f7cbc52b] (2026-03-16 19:07)
**单字人名消歧反思：001-010章第二轮，修正39处+文本修复**

Files: chapter_md:, - 新增 004章: 带→叔带, - 新增 005章: 申→申侯, 帝→帝舜（修正脚本错推始皇帝）, - 新增 006章: 武→周武王（修正脚本错推武公）, - 新增 007章: 成→韩王成×2, 项→〖&项氏〗（实体类型修正）, - 新增 008章: 涉→陈涉, 昌→郑昌（修正脚本错推甯昌）, 怀→〖&怀〗（实体类型修正）, - 新增 009章: 偃→张偃×5, 肥→刘肥×2, 交→刘交, 濞→刘濞, 恆→刘恆, 弘→刘弘, 嘉→吕嘉×2, 窋→曹窋, 臣→吴臣, 遂→刘遂, 绛→周勃, 驷→驷钧×2, 郦→郦寄（修正脚本错推郦商）, - 新增 010章: 嘉→申徒嘉×2, 通→纪通×2, 遂→刘遂×2, 泽→刘泽, 参→刘参, 揖→刘揖


## [d6e2b667e8f8] (2026-03-16 16:59)
**十表结构化：修复013三代世表、生成全表JSON/CSV、新增SKILL_02g、补充事件发现**

Files: tables/:, - 新增 convert_tables.py：MultiTableParser支持多段表格（013三段、016两段）, - 新增 data/ 十表 JSON+CSV（20个文件，013-022各一对）, resources/table_html/:, - 修复 013_三代世表_table.html：补充五帝夏世系(22行)和殷世系(29行)，原文件仅含周诸侯世系, kg/events/:, - 新增 export_events.py：章节事件索引MD→JSON/CSV通用脚本, - 新增 007/013 事件索引 JSON+CSV


## [0cb6fec971c6] (2026-03-16 16:44)
**内联消歧语法 v2.7：扩展到所有13种实体类型 + lint修复**

Files: render_shiji_html.py:, - 新增12条非人名消歧 pattern，13种〖TYPE〗类型均支持 〖TYPE 显示|规范名〗 语法, - 所有消歧 pattern 渲染输出 data-canonical 属性, scripts:, - 修复 lint_text_integrity.py strip_markup() 的 | 残留 bug, - 修复 validate_tagging.py remove_all_tags() 的 | 残留 bug, - 修复 lint_markdown.py 生物类型 pattern 中 + 量词 bug（〖+ → 〖\+）, - 新增 test_inline_disambig.py（15项端到端断言，全部通过）


## [b0ab24c14766] (2026-03-16 16:15)
**方法论规划：事实发现 + 姓氏推理 + 反常推理三个新SKILL**

Files: skills:, - 新增 SKILL_05c_事实发现.md — 原子事实三元组（SPO全汉字，ctx上下文，~10万规模）, - 新增 SKILL_07b_姓氏推理.md — 先秦姓/氏区分，多轮迭代推理（R1–R7规则）, - 新增 SKILL_07c_反常推理.md — 单条事实违反常识/制度的异常点检测, - 更新 SKILL_00_管线总览.md — 补入05c/07b/07c条目，四层语义模型加入"事实", - 更新 SKILL_05_关系构建.md — 子工序索引增加05c, - 更新 SKILL_07_逻辑推理.md — 子工序索引增加07b/07c, doc:


## [a788c57477f2] (2026-03-16 04:09)
**内联消歧语法支持 + 006-010章实体反思完成**

Files: chapter_md:, - 更新 003-010 共8章标注，应用内联消歧语法（〖@说|傅说〗等）, - 修正各章实体标注错误（官职/身份/刑法/时长等）, render_shiji_html.py:, - 新增 〖@X|Y〗 内联消歧语法的HTML渲染支持, - 消歧人名显示短名、tooltip显示全名、链接指向全名实体, scripts/infer_single_char_names.py:, - 重写为单字人名全名推断+批量应用内联消歧工具


## [cebce93abce8] (2026-03-15 23:55)
**纪年系统重建+timeline更新+SKILL文档更新**

Files: kg/chronology:, - build_year_map.py：重建纪年推算脚本, - reign_periods.json、year_ce_map.json、year_state_map.json：纪年数据全量更新, - README.md：文档更新, kg/events:, - 033_鲁周公世家_事件索引.md：事件索引更新, docs:, - timeline.html、timeline.css：timeline可视化大幅更新


## [ed3c45f8ded1] (2026-03-15 23:53)
**lint完整性修复：130章实质差异归零**

Files: chapter_md:, - 修复 023_礼书：补入缺失赞诗（礼因人心...罔不由者）, - 修复 025_律书：补入缺失赞诗（自昔轩后...含养生人）, - 修复 031_吴太伯世家：恢复"有过氏"三处氏字, - 修复 060_三王世家：修正"七十列传"行结构（脱离:::标记行）, - 修复 061_伯夷列传：半角逗号→全角，补"太史公曰：", scripts:, - lint_text_integrity.py：_NORM_TABLE 新增11个繁简/异体字对


## [9cc85ae7188a] (2026-03-15 23:06)
**多章标注修正 + lint系统扩展（30章批量更新）**

Files: chapter_md:, - 更新 009/028/030/031/034/035/036/037/045/046/047/048/049/050 等14章, - 更新 061/068/083/086/092/096/097/098/099/100/102/103/104/105/106/107/108/109/110/112/122/129 等22章, - 修正内容：标注边界、类型误标、遗漏补充等, logs:, - 新增 lint_text_integrity 分批次报告（4个批次文件）, - 更新 lint_text_integrity.txt 主报告, scripts:


## [fbe735a44889] (2026-03-15 22:39)
**实体索引+年表数据重建，timeline可视化大幅扩充**

Files: kg/entities:, - 更新 entity_index.json（全量重建）, - 更新 build_entity_index.py（构建脚本优化）, kg/chronology:, - 更新 reign_periods.json（帝王纪年数据重建）, - 更新 year_ce_map.json（公元年对照表重建）, kg/events:, - 更新 build_year_map.py（年份映射构建脚本重写）


## [c5386c0ea754] (2026-03-15 22:35)
**多章标注修正 + lint系统扩展（30章批量更新）**

Files: chapter_md:, - 更新 005/006/007/008/009/014/023/024/026/029 标注修正, - 更新 032/033/039/040/041/042/043/044 世家标注修正, - 更新 081/084/085/087/088/101/105/111/112/117/128/130 列传标注修正, doc/entities:, - 新增 按章实体反思报告, scripts:, - 更新 lint_text_integrity.py（功能扩展）


## [9508de3fd700] (2026-03-15 20:28)
**重构实体反思方法论：SKILL_03c拆分为按章/按类型两个skill**

Files: skills:, - 删除 SKILL_03c_实体标注反思.md（合并文件）, - 新增 SKILL_03c_按章反思.md：按章反思agent提示词（含内嵌误标速查表、边界检查、语境判断、消歧补录）, - 新增 SKILL_03e_按类型反思.md：按类型反思agent提示词（三阶段迁移法、侦察→词表分类→批量替换→TSV审查→新词扫描）, - 更新 SKILL_00/03/03a：引用链接指向新文件, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [28266b41c99f] (2026-03-15 20:06)
**实体反思SKILL补充：段落内一致性缺失模式 + 001/002章标注修正**

Files: skills:, - 新增 SKILL_03c_实体标注反思.md（从SKILL_03c_渲染与发布重命名迁移）, - 补充 §2.5.1 段落内一致性缺失：修饰语位/主语嵌入位遗漏模式，含检测规则, - 重命名 SKILL_03c_渲染与发布.md → SKILL_03d, chapter_md:, - 001 五帝本纪：标注反思修正（旧格式/类型误标/遗漏补充等63处）, - 002 夏本纪：标注反思修正, doc:


## [4dc02f54b3af] (2026-03-15 17:00)
**新增SKILL 02d/02e/02f/05b + 更新README和研究方法总则**

Files: skills:, - 新增 SKILL_02d 结构语义分析（句间/段间/章间语义关系+注释对齐+排版映射）, - 新增 SKILL_02e 词法分析（字级词性标注、遗漏实体发现）, - 新增 SKILL_02f 文本统计（字数/句长/词频/实体密度/五体对比）, - 新增 SKILL_05b 实体关系构建（替换原关系抽取，增加家族/政治/社会关系+家谱+SPO）, - 删除 SKILL_05b 关系抽取（已被实体关系构建替代）, - 更新 SKILL_00/01/02/02b/05/05a/09a（描述修正+内容补充）, README:


## [6ebca4eed127] (2026-03-15 14:31)
**文档整理：README精简+过时文档更新+目录重组**

Files: README.md:, - 精简580行→150行，合并重复内容, - 项目简介改为强调机器辅助历史考据的最终目标, - 致谢来源改为维基文库, docs/:, - index.html和entities/index.html添加GitHub角标, kg/:, - biology/迁移到entities/data/biology/（实体子类归位）


## [fdc5eaff5f67] (2026-03-15 13:50)
**SKILL体系增强：新增阅读器/游戏化SKILL，合并methodology到SKILL，三Agent并行规划**

Files: 新增SKILL:, - SKILL_09a 认知辅助阅读器（渲染器+18类实体配色+交互功能，从03c迁出）, - SKILL_09b 知识库游戏化（SKU→技能卡、事件→剧情、实体→角色映射）, methodology合并到SKILL:, - SKILL_02a ← 段落修复方法（4条合并规则+算法伪代码）, - SKILL_06a ← 人物本体10轮反思实战案例（7种错误模式+迭代轨迹+分类树）, SKILL更新:, - SKILL_00 管线总览索引（+09a/09b）


## [0b9a17eef6df] (2026-03-15 13:04)
**维基文库史记+三家注epub提取为HTML，SKILL/CLAUDE.md同步更新**

Files: archive:, - 新增 wikisource_shiji/ 史记130卷HTML（维基百科链接标注实体）, - 新增 wikisource_sanjia/ 三家注130卷HTML（实线下划线11,730/波浪1,198/删除线512/点线红底513）, - 新增 史記.epub + 史記三家註.epub（维基文库原始文件）, - 更新 archive/README.md（维基文库版本说明+4种标注统计+可利用价值）, scripts:, - 新增 extract_epub_to_html.py（epub→HTML提取，含CSS生成+目录页+导航）, doc:


## [2b947ff48815] (2026-03-15 11:50)
**v3.0 校勘修复+SKILL体系重组**

Files: 校勘修复：, - 005 秦本纪：6处段首君号删除 + 鄢邓顿号恢复 + 中行氏修正, - 006 秦始皇本纪：繁简恢复（78处後→后等）+ ；→。恢复, - 009 吕太后本纪：；→。恢复, - 003 殷本纪：涂山氏/昆吾氏去氏, - 019 惠景间侯者年表：从备份恢复表格+迁移, lint工具增强：, - 白名单机制（scripts/lint_whitelist.txt）


## [47fd925991bd] (2026-03-15 11:48)
**SKILL文档重组：扁平结构迁移到skills/分层编号体系**

Files: 删除根目录3个旧SKILL文件，重命名10个到skills/子目录并加分层编号，新增12个阶段概述和子技能文档。, Co-Authored-By: Claude Opus 4.6 (1M context) <noreply@anthropic.com>


## [298d3d1ff995] (2026-03-15 01:41)
**build_taxonomy.py: 通用TTL→分类树MD生成器，替代人物专用脚本**

Files: - 输入TTL本身作为权威数据源，不需要中间JSON, - 自动解析owl:Class/rdfs:subClassOf/rdfs:label/:count, - 支持--order/--unit/--max-show参数, - 人物(130类/1821实例)和生物(20类/70实例)均通过验证, - 更新SKILL和过程文档, Co-Authored-By: Claude Opus 4.6 (1M context) <noreply@anthropic.com>


## [798f43715b18] (2026-03-15 01:08)
**v2.9 人物本体+生物本体+Agentic Ontology 101**

Files: 人物本体 (person.ttl):, - 1,825实例, 142类, 5,826三元组, - 层级: 人物 → 王室(帝王/诸侯/后妃/汉宗室) / 臣(7时代×国×性质三级) / 策士 / 诸子百家(儒生等7类) / 社会人物(刺客等5类) / 方术 / 外邦 / 虚构人物 / 疑似误标, - 多轮反思: 帝王437→90(秦国诸侯剥离,商周帝王补入) / 诸侯重臣+将相合并为臣 / 策士清除君主 / 外邦清除汉人 / 齐国臣子清除诸侯, - 全部URI用汉字, 无拼音碰撞, - 分类树 person_taxonomy.md + 生成脚本 build_person_taxonomy.py, 生物本体 (biology.ttl):, - 388实例, 20类, 294三元组, 全部URI用汉字


## [f9db9c20a265] (2026-03-14 21:25)
**doc: 为kg/下全部9个子目录添加README**

Files: 新增7个README（biology/chronology/entities/events/genealogy/quantity/rdf），, 更新kg/README.md实体标注体系至v2.5（18类，+数量〖$〗）。, 每个README包含：数据文件说明、脚本功能、常用操作命令。, Co-Authored-By: Claude Opus 4.6 (1M context) <noreply@anthropic.com>


## [a1ea0950d1af] (2026-03-14 16:08)
**v2.6.1 脚本正则更新：旧格式@X@/$X$/%X%→〖TYPE X〗**

Files: 事件索引脚本同步新标注格式：, - build_metro_map_data.py: @X@/$X$/=X=/&X& → 〖@〗〖;〗〖=〗〖&〗, - fix_by_chronology.py: @X@/$X$ → 〖@〗〖;〗 + 文档注释更新, - lint_ce_years.py: $X$/%X% → 〖;〗〖%〗, - run_review_pipeline.py: "%" → "〖%", - analyze_word_frequency.py: 旧格式正则清理, Co-Authored-By: Claude Opus 4.6 (1M context) <noreply@anthropic.com>


## [8c43461aea94] (2026-03-14 15:57)
**v2.6 实体深度清理：身份类型+标注修复+国谥号人名重分类+旧格式消除**

Files: 新增身份实体类型 〖#〗（v2.3）：, - 从官职迁移33种身份词（天子/太后/皇帝/食客等），2,159处, - Phase 3新词扫描新增21种（寡人/宾客/子弟等），76处, - 总计54种身份词，2,235次出现, 标注完整性修复：, - 破损标注修复358处（〖*〗〖;〗〖^〗〖!〗标记吞噬句子）, - 裸星号旧格式转换129处（*器物* → 〖*器物〗）, - 033/034章残留标注错乱修复


## [f5b17c0fafeb] (2026-03-14 15:32)
**v2.5 标注完整性检查：lint脚本 + 词表 + 章节修复**

Files: 新增:, - scripts/lint_text_integrity.py：130章标注完整性 lint 工具, · 去除全部标注符号后与原文逐字比对, · 三级分类：实质差异/标点规范化/编码规范化, · 运行结果：122/130章有实质差异，共1513处, - kg/vocabularies/：17类实体词表（从全库提取，含频次）, - logs/lint_text_integrity.txt：完整检查报告（130章）, - logs/officials_*.txt：官职/身份词分析报告


## [963e49bb6ee8] (2026-03-14 14:57)
**v2.4 实体类型重命名+符号迁移：动植物〘〙→生物〖+〗（flora-fauna→biology）+ 系统性反思**

Files: Part 1 符号迁移+重命名：, - 130章 〘X〙→〖+X〗 标注符号迁移（80文件1044处）, - 类型名 动植物→生物，英文key flora-fauna→biology, - CSS class .flora-fauna→.biology（2个CSS文件）, - 31个Python脚本、21个JSON数据、94个md文档批量更新, - 文件重命名：kg/flora_fauna→kg/biology，词表，HTML页面, - 重新生成130章HTML + 实体索引, Part 2 系统性反思：


## [53d9b987500a] (2026-03-14 13:54)
**v2.2 身份类反思：恢复+扩充 〖#〗 身份实体类型（4,297次标注）**

Files: - 恢复 〖#〗 身份类型（2151处 〖;〗→〖#〗，32种基础身份词）, - 补标严重缺失的身份词（+1644处）：诸侯+944、陛下+230、太子+203、大臣+147等, - 新增亲属关系身份词（+553处）：父兄/子弟/父老/质子从官职归入身份；, 兄弟+76、子孙+73、父子+52、宗室+46、妻子+33、少子+34等, - 身份实体：32→61种，2151→4297次, - render_shiji_html.py + build_entity_index.py 补齐 〖#〗 渲染和索引支持, - scripts/restore_identity_tags.py + tag_identity_words.py + tag_kinship_words.py, - 更新 SKILL_古籍实体标注.md、README.md、kg/README.md、docs/README.md、ontology/README.md


## [1e6cf8e13d73] (2026-03-14 12:01)
**v2.2 官职反思：2290处重分类（元年→时间 + 17种人名专称归位）**

Files: - 官职→时间 1497处：〖;元年〗→〖%元年〗（元年是纪年时间词）, - 官职→人名 793处（17种称谓）：高祖/沛公/汉王/太史公/项王/, 二世/武帝/景帝/孝惠/义帝/子楚/始皇/孝文帝/孝文/侯生/尉他/灌将军, - 重建实体索引（官职 2306→2288，人名 3538→3539）, - 重新生成全部130篇HTML, - 更新修正报告（第五节）和CHANGELOG, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [7f768628537d] (2026-03-14 11:21)
**实体索引页增加类型定义说明 + 生成脚本按出现次数排序**

Files: - docs/css/entity-index.css：新增 .entity-type-desc 说明框样式, - docs/entities/*.html：16类实体页面顶部增加类型定义和标注符号说明, - kg/entities/scripts/build_entity_index.py：索引首页按出现次数降序排列 + 各页增加类型定义生成逻辑, Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [da0f125ad494] (2026-03-14 00:23)
**v2.2 实体索引重建 + 全文档统计更新**

Files: - 重建 entity_index.json（16类）, - 重建 docs/entities/*.html（16类实体索引页）, - 更新统计：11,786词条 / 94,894次标注, - SKILL_古籍实体标注.md：数据表+SYSTEM_PROMPT+版本历史, - README.md：实体统计+类别数15→16, - kg/README.md：标注符号表+16类说明, - kg/vocabularies/data/README.md：词表全量更新, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [73cfbf16f0b1] (2026-03-14 00:16)
**v2.2 实体体系重构：〖&〗=氏族，〖'〗=邦国（含统一王朝）**

Files: - 〖'X〗 升级为「邦国」：统一王朝（汉/周/夏/商/殷等）+ 诸侯封国 + 外邦政权, - 〖&X〗 收窄为「氏族」：仅含宗族/姓氏集团（刘氏/嬴氏/有扈氏等）, - 数据迁移：2,494处 〖&王朝〗 → 〖'邦国〗（涉及97个章节）, - 更新 render_shiji_html.py / build_entity_index.py 标签, - 更新 SKILL_古籍实体标注.md 实体表 + v2.1说明 + 数据统计, - 更新 README.md 实体标注表格（16类）, - 当前统计：〖'邦国〗=11,062次，〖&氏族〗=356次, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [0e1ee770307b] (2026-03-13 23:55)
**封国符号改为〖'X〗 + Phase 2 完成（context_dependent 5754条）**

Files: - 封国标记从 〖$X〗 改为 〖'X〗（避免 Markdown $ 渲染冲突）, - 更新 render_shiji_html.py / build_entity_index.py / migrate_dynasty_to_feudal.py, - 更新 SKILL_古籍实体标注.md 中封国示例, - Phase 2: 14种 context_dependent 实体 5754条全部判断完成, - 启发式规则自动处理: 4711条, - 006章行号切割（前221统一分界）: 98条, - 手动修正: 096_张丞相列传 楚围荥阳→封国 2条, - 最终: 〖'封国〗=8568次, 〖&朝代〗=2850次


## [f2e21959b819] (2026-03-13 20:35)
**语义区块全面升级：::: fenced div迁移 + 130篇太史公曰/赞标注补全**

Files: - 区块渲染从<h4>标题改为title属性(tooltip), - 赞/诗歌块保持硬换行(white-space: pre-line), - 83个章节自动补全 ::: 太史公曰 / ::: 赞 标注, - 修复区块跨节、孤立:::标记等格式问题, - 新增SKILL_区块与韵文处理.md，重构SKILL_古籍文本语义化.md, - 更新fmt_fix_verse.py/fmt_fix_zan.py适配fenced div格式, - 重新生成全部130篇HTML, Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [b76caeb02530] (2026-03-13 18:34)
**v2.0实体标注符号迁移：〖〗格式 + 官职符号$→;**

Files: - 全部130章.tagged.md：9类实体从对称符号迁移至〖TYPE内容〗格式, - 官职标记从$改为;（避免Markdown $...$数学渲染冲突），共17,520处, - 更新脚本：render_shiji_html.py / build_entity_index.py / extract_all_relations.py, / extract_imperial_genealogy.py / disambiguate_names.py / migrate_to_lenticular.py, - 更新SKILL文档：SKILL_古籍实体标注/消歧/知识图谱化/文本语义化/三家注标注, - 更新README/CHANGELOG/kg/vocabularies词表说明, - 数据统计更新：11,854词条 / 96,591次标注 / 别名595条, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [1e46cccaf710] (2026-03-13 13:40)
**实体索引页按出现次数排序 + TODO更新**

Files: - docs/entities/index.html：实体类型卡片按出现次数降序排列，说明文字补充排序说明, - kg/entities/scripts/build_entity_index.py：生成逻辑同步按次数排序，外部链接加 target="_blank", - TODO.md：整理重构（linter格式化）+ 新增封国/身份/语法高亮/换乘等条目，"诸侯国"改称"封国", Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [bbd7f234a9b9] (2026-03-13 13:18)
**整理TODO + 更新CHANGELOG及各目录README**

Files: - TODO.md：重新整理，删除实现记录和详细注释，5层优先级结构（近期/阅读/数据/工程/未来）, - CHANGELOG.md：补充2026-03-12~13三批新条目, - 实体体系扩展至15类（f5c09dc/de37940/60d6484）, - 标注符号迁移完成+十表Purple Numbers（4ff4f49/a93d04c/54eea01）, - 未标注实体分析+词性分析（d5d5946/7940a11）, - kg/README.md：实体标注表11类→15类，build_entity_index注释更新, - docs/README.md：11类→15类，索引页数量更新, - kg/vocabularies/data/README.md：重写，更新至130篇全量数据（11,606词条）


## [f5c09dcdedff] (2026-03-13 13:13)
**实体体系扩展至15类：更新SKILL+README + 重建entity_index**

Files: - SKILL_古籍实体标注.md：11类→15类（新增《典籍》〈礼仪〉【刑法】〔思想〕）, - 标记符号表扩充至15行，新增v1.1说明, - AI标注提示词更新（含新类型使用规则）, - 数据规模表更新：11,606词条，100,261次标注, - HTML渲染模式列表更新为16条, - 可复用组件清单/经验教训同步更新, - README.md：实体统计数字、词表、标注规则表、进展日志全面更新, - entity_index.json：重建反映15类实体（book/ritual/legal/concept）


## [de3794090892] (2026-03-13 12:57)
**遗留问题处理：词表扩充/体裁标注统一/索引清理**

Files: **Task A：entity_index 过宽条目清理**, - build_entity_index.py：HTML生成阶段过滤82个纯汉字数字time条目, （三/七十等不再写入 time.html，index.json本身保留）, **Task B：新4类词表扩充 + 补标**, - tag_new_entity_types.py BOOK_WORDS 新增13词：, 离骚/九歌/九章/天问/吕览/战国策/国策/鬼谷子/新书/春秋繁露/淮南/说难/孤愤/兵法, - CONCEPT_WORDS 新增8词：, 礼义廉耻/仁义礼智信/三纲/五常/大一统/天人合一/德政/义利


## [60d6484a7dd9] (2026-03-13 10:47)
**更新古籍实体标注/消歧SKILL + 补充rulers数据**

Files: 实体标注扩展（三阶段，共104,997处标注）：, - Phase 1: 单字人名省称推断 → 513处（scripts/infer_single_char_names.py）, - Phase 2: 已知实体别名归一化补标 → 22,227处（scripts/scan_untagged_aliases.py）, · SKIP_WORDS黑名单（27词）消除高频误报（天下/太子/子之/至于等）, · 纯数字正则过滤80个entity_index数字time条目, - Phase 3: 新4类实体标注 → 2,174处（scripts/tag_new_entity_types.py）, · 典籍《》/ 礼仪〈〉/ 刑法【】/ 思想〔〕, 器物→典籍修正：


## [4ff4f4942968] (2026-03-13 03:51)
**十表Purple Number系统：MD行号标记、HTML锚点、事件链接全打通**

Files: - 新增 scripts/add_table_row_pn.py：为013-022章MD表格每行插入[rN]标记（1,546行）, - 新增 scripts/update_table_event_links.py：将事件索引段落位置从「表（X）」更新为r{N}（173/187条）, - render_shiji_html.py：表头去除实体标注渲染；读取[rN]生成<td id="pn-r{N}">锚点；__main__自动检测原文链接, - docs/css/shiji-styles.css：恢复全宽表格+交替行色；添加.row-pn-col样式；td选择器改为nth-child(2), - kg/entities/scripts/build_entity_index.py：段落位置解析兼容r{N}格式（无括号），346个十表事件获得#pn-rN链接, - SKILL_古籍章节切分与编号.md §8.3：详细记录[rN]格式规范与工具链, - 重新生成013-022章HTML和实体索引event.html, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [c38d6823291f] (2026-03-13 03:11)
**更新实体索引、章节HTML及前端页面**

Files: - kg/entities/data/entity_index.json：大量新增/更新实体数据, - docs/entities/event.html：外部链接改为新标签页打开, - docs/entities/flora-fauna.html、mythical.html：更新动植物/神话实体页, - docs/entities/index.html、docs/index.html：更新统计数字和导航, - docs/chapters/084、086：章节内容修正, - generate_all_chapters.py：生成脚本调整, - README.md：更新说明, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [3acec0f354ec] (2026-03-13 02:56)
**重新生成关系数据 + README 添加数据质量声明**

Files: - 重跑 extract_all_relations.py，all_relations.csv 从 123 行扩展至 670 行, （覆盖全部 130 章，含 🌿→〘〙 / ?→〚〛 标注迁移后的最新数据）, - all_relations.json 同步更新（17 种关系类型，669 对，涉及 866 人）, - 新增各关系类型明细文件（家庭/政治/社会/对立共 17 个 .md）, - README.md 新增 ⚠️ 数据质量声明：当前关系为正则粗提取，, 正确性无保障、未经测试、覆盖率极低，提示后续应改用大模型抽取, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [a93d04cf7b2d] (2026-03-13 02:27)
**全面清理 🌿 动植物 emoji 分隔符，完成符号迁移至 〘〙**

Files: legacy 🌿X🌿 符号已于上一提交从 chapter_md/ 迁移完毕，本次清理全部衍生文件：, ## 数据文件（3200+ 处替换）, - kg/events/data/ 40个事件索引：原文引用中的 🌿X🌿 → 〘X〙, - kg/vocabularies/data/ 11个词表：条目格式 🌿X🌿 → 〘X〙，README符号表同步, - kg/relations/data/ + all_relations.json + family_relations.json：关系数据中的, 🌿X🌿 → 〘X〙，截断上下文中的孤立 🌿 清除, - kg/genealogy/data/ + imperial_genealogy.json：家谱引用文本同步, - app/metro/data/metro_map_data.json：70处替换


## [54eea0110631] (2026-03-13 02:01)
**迁移神话标注符号 ?X? → 〚X〛，修复动植物emoji标注残留及坏数据**

Files: ## 标注符号迁移, - 神话/传说标注从 ASCII ?X? 迁移至 CJK 白方括号 〚X〛（U+301A/301B）, - ?X? 与问号歧义，AI批量标注时造成问句被错误包裹为实体, - 〚〛 在 CommonMark/GFM/Obsidian 中无特殊语义，安全无冲突, - 涉及130章 tagged.md 共644处替换, - 动植物标注残留 emoji 分隔符（🐂🐔🐅🐺🐟🐷🦊🦷🦢🐍🐇🐑🐄等）, 全部迁移至 〘X〙，覆盖15个章节共约40处, ## 坏数据修复（7章）


## [a6658026d350] (2026-03-12 22:33)
**新增SKILL_三家注标注 + 历史地图集成方案 + 词云TODO**

Files: - 新增 SKILL_三家注标注.md（第10份SKILL）：三家注数据结构设计、, 标注规范（音韵注/引书注/校勘记差异处理）、渲染方案（展开/折叠）、, 所需脚本（parse_sanjia.py、annotate_sanjia.py）, - 更新 doc/analysis/史记高级分析计划.md v2.2：新增§2.3历史地图集成, （CHGIS+谭其骧地图集）、地名匹配策略、place_coordinates.json设计, - 更新 doc/analysis/史记统计分析.md v1.3：填入实体/事件/关系真实数据, - 更新 TODO.md：三家注任务升级并关联SKILL文档，新增词云生成任务, - 更新 README.md：SKILL数量 9→10，新增三家注标注条目


## [5d80ba770d84] (2026-03-12 22:08)
**文档重构：新增SKILL_古籍文本语义化 + 归档整理pipeline目录**

Files: ## 主要变更, ### 新增 SKILL 文档, - 新增 SKILL_古籍文本语义化.md：实体Token标注(11类)、对话格式化、NOTE块、大模型NER工作流, - 与 SKILL_古籍章节切分与编号.md 明确分工：章节切分负责结构，文本语义化负责内容标注, - 更新 SKILL_古籍章节切分与编号.md §8.2 对话拆分，增加对文本语义化的交叉引用, - doc/methodology/史记Markdown转化逻辑.md 重构为20行指针文档（指向两个SKILL）, ### 归档整理, - chapter_numbered/ → archive/chapter_numbered/（中间产物归档）


## [769377fa8ae6] (2026-03-12 21:38)
**文档目录重构：doc/分类整理 + 新增SKILL_年份消歧**

Files: doc/ 目录重组为6个主题子目录：, - spec/       格式规范（6个文档，英文名改中文）, - workflow/   工作流程（2个文档）, - methodology/ 研究方法（5个文档）, - analysis/   数据分析（5个文档）, - events/     事件年代（6个文档）, - entities/   实体标注（4个文档）, 文件名变更：


## [aaf9c0850ec2] (2026-03-12 10:24)
**更新古籍实体标注/消歧SKILL + 补充rulers数据**

Files: - SKILL_古籍实体标注.md：更新实体标注技能规范, - SKILL_实体消歧.md：更新实体消歧技能规范, - kg/relations/rulers.csv/.json：补充君主关系数据, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [87813239ae73] (2026-03-12 09:19)
**新增史记君主列表数据 + 整理过程文档**

Files: - kg/relations/rulers.csv/.json：添加史记君主/统治者关系数据（562条）, - doc/史记君主列表整理过程.md：记录数据整理过程文档, - CHANGELOG.md：更新变更记录, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [df69d6a024a7] (2026-03-12 02:05)
**更新CHANGELOG + 全文档统计数字同步至7,652条关系**

Files: - CHANGELOG补充3a85dbe/ba19e4d/e96d62e/45809c4/6d114e5五个commit条目, - README.md/kg/README.md/SKILL_古籍事件提取与关系发现.md统计同步：, 7,314→7,652条，LLM 2,188→2,525条，8种→9种类型, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [3a85dbe87f7d] (2026-03-12 01:48)
**跨章因果推理：新增338条cross_causal关系，总关系升至7,652条**

Files: - 新增 kg/relations/scripts/build_causal_relations.py：LLM跨章因果推理管线, - 以 cross_ref/co_person/co_location 为候选对（1,490对）, - LLM推理确认352对因果，去重后338条写入 event_relations.json, - 五种子类型：background(138) prerequisite(100) direct_cause(96) trigger(15) precedent(3), - 新增 kg/relations/causal_relations.json：完整推理记录（含no_causal）, - 更新 kg/events/data/event_relations.json：新增 cross_causal 类型，7314→7652条, - 更新 kg/events/data/event_relations_summary.md：关系类型统计, - 更新 SKILL_事件关系发现.md：


## [5971549fe42d] (2026-03-11 23:37)
**地铁图标签系统重构：防重叠、竖向标签、cluster合并、badge限制**

Files: - 竖向标签：writing-mode:vertical-rl，text-anchor:end/start锚定标签边缘, 贴近圆圈（圆圈边缘+3px），不依赖文字高度估算, - zoom in时显示完整标签名（screenGap>130px），中等zoom显示5字，, 小zoom显示3字, - 相邻站点cluster合并：DENSE_GAP=20SVG px内的站点合并显示计数, badge，zoom in后自动展开, - 地铁线badge（如"五帝"）限制物理尺寸上限20px，防止zoom in时, 无限放大


## [fe34b6546100] (2026-03-11 01:05)
**第五轮事件年代反思完成：跨章节交叉验证46处修正、SKILL文档补全、详解文档五轮更新**

Files: - 第五轮反思：130章跨章节交叉验证，46处修正（21时间+50非时间），102章无需修改, - 格式清理：概览表重复日期15处、详情叙事替代日期19处、详情重复日期15处, - SKILL文档：补全12处空缺的典型案例和识别方法，重命名3个002_pattern条目, - 事件年代反思创造过程详解.md：从两轮更新至五轮，章节重编号(十二~十五)，统计数据全面更新, - 第五轮总结文档、README更新、event.html重生成(3,093事件), - 五轮累计修正~2,119处，数据已达稳定收敛, Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [868b09ea427d] (2026-03-09 20:07)
**参考文献扩充：蒙克"公元前546年"机器学习分期研究、周江岭"图形化阅读价值系统"**

Files: Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [a757995bdb00] (2026-03-09 11:50)
**README/CHANGELOG更新：Skills汇总、年代推断changelog、扩展计划精简、参考文献目录、联系方式**

Files: - README：添加7个方法论SKILL汇总表、事件/SKU/Skills统计、联系方式（微信+GitHub Issues）, - README：扩展计划从80行精简为10行, - README：目录结构添加ref/, - CHANGELOG：补充事件年代推断体系（2026-03-09）完整记录, - CHANGELOG：Unreleased添加参考文献目录和Skills汇总, - 新增SKILL_实体消歧.md：古籍人名消歧方法论文档, - 新增ref/目录：参考文献收集（首条：高僧传智能释读系统）, Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [341e33dbfafc] (2026-03-09 10:08)
**实体链接改为新标签页打开，消歧人名显示tooltip**

Files: - 所有实体<a>链接添加target="_blank"，点击后在新tab打开, - 消歧实体tooltip显示"类型：全名"（如"人名：周武王"）, - 修复entity_aliases.json和disambiguation_map.json路径错误，消歧功能首次生效, Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [a292b33fa2e7] (2026-03-09 03:50)
**event.html增强：事件编号后置、人物地点链接、年代推断tooltip、分期修正**

Files: - 事件编号移到事件名后方显示（灰色等宽字体）, - 人物标签链接到person.html、地点标签链接到place.html, - 时间标签hover显示年代推断逻辑（3075/3092覆盖）, - 为880个精确纪年事件补充年代推断字段, - 商/西周分期边界修正：前1046年归入西周, - 修正013三代世表8个事件年代（从前1500年兜底改为正确年份）, - 修正002-045周封夏后于杞年代（前1629→前1046年）, Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [1971cf2fa851] (2026-03-09 03:26)
**event.html显示事件编号，生成流程写入README和SKILL**

Files: - build_entity_index.py: 每个事件条目前显示事件编号（如001-001）, - kg/README.md: 补充event.html生成命令和说明, - SKILL_事件年代推断.md: 新增event.html生成流程章节和参考文件, Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [318324b930db] (2026-03-09 03:22)
**完善年代推断体系：SKILL文档重写、事件时间索引重建、实体页面更新**

Files: - SKILL_事件年代推断.md 重写：12种推理逻辑模式、8种常见错误、完整基准年表, - 新增 事件时间索引.md 替代旧的前5章汇总（3092事件，3051有年代）, - 新增 batch_fix_collapsed_dates.py 批量修正年代推断位置, - 重建 docs/entities/event.html 及索引页面, Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [e55c2ac7e0eb] (2026-03-08 22:40)
**添加中国历史大事年表数据和日期交叉校验脚本**


## [99582262c4da] (2026-03-08 17:14)
**改进事件实体的索引显示**


## [6cc50aefcfd7] (2026-03-08 12:14)
**实体索引加入事件：3044个事件纳入命名实体索引**

Files: - build_entity_index.py新增事件提取（解析事件索引概览表）, - 生成event.html事件索引页（按11种事件类型分组）, - 修复别名映射和索引输出路径（kg/entities/data/）, - 索引总览页增加事件卡片, Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [967a8df48d82] (2026-03-08 12:10)
**新增三个SKILL文档：实体标注、章节切分、事件提取**

Files: - SKILL_古籍实体标注：11类Token标记体系、消歧方法、工具链, - SKILL_古籍章节切分与编号：Purple Numbers、语义分段、按体裁策略, - SKILL_古籍事件提取与关系发现：8种关系类型、公元纪年、地铁图可视化, Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [5ae41e1ea370] (2026-03-08 11:49)
**整合两个实用工具到scripts/：对话拆分与赞格式修复**

Files: - fmt_split_dialogues.py：拆分多人对话段落（"X曰"边界）, - fmt_fix_zan.py：修复"赞"段落格式（合并编号、去空行）, Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [1ffefa583c01] (2026-03-08 11:42)
**整理脚本：KG相关迁入kg/，文本处理按功能前缀重命名**

Files: - 迁移5个KG脚本到kg/entities/scripts/和kg/vocabularies/scripts/, - 重命名10个文本处理脚本：section_*/fmt_*/lint_*/analyze_*前缀, Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [e9f726aeaf57] (2026-03-08 11:18)
**KG目录重构：按知识类型组织子目录，迁移脚本与数据**

Files: - KG按类型拆分为events/entities/chronology/genealogy/relations/vocabularies/flora_fauna/rdf, - 每个子目录含data/和scripts/两级结构, - 迁移11个脚本从scripts/到对应kg子目录, - TTL文件统一移至kg/rdf/, - game/移至app/game/, - 更新README、CHANGELOG、kg/README, Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [355061ceb5a3] (2026-03-08 02:56)
**事件提取完成：130章3092个历史事件，新增成语典故330条及提取脚本**

Files: - 完成全部130章事件索引（kg/events/），共识别3092个历史事件, - 事件类型覆盖：政治活动、战争、继位、文化活动等11类, - 新增SKILL_事件识别.md方法论文档, - 新增scripts/extract_events.py批处理脚本和validate_events.py验证脚本, - 新增kg/史记成语典故.md，从130章提取约330条成语典故, - 新增scripts/extract_idioms.py成语提取批处理脚本, Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [01d2fd2fc86f] (2026-03-08 01:25)
**新增SKILL文档：古籍知识图谱化方法论，从史记项目提炼的可重用方法**

Files: 涵盖：处理管线6阶段、11类实体标注体系、批量处理脚本模式、, 消歧策略、知识工程方法、项目组织模板、扩展到其他古籍的指南, Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [223abd1cfe60] (2026-03-08 01:20)
**整理根目录：脚本移入scripts/，数据移入kg/，合并tools/deprecated/到temp/**

Files: - 5个Python脚本移至scripts/（build_entity_index, build_year_map, disambiguate_names, auto_detect_aliases, augment_sku_entities）, - 5个JSON数据文件移至kg/（entity_index, entity_aliases, disambiguation_map, reign_periods, year_ce_map）, - tools/和deprecated/内容合并到temp/, - 更新所有脚本中的路径引用（使用PROJECT_ROOT模式）, - .gitignore增加__pycache__/, - README.md目录结构更新, 根目录现在只保留：核心脚本(2)、配置文件(4)、数据目录, Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [dc8c13d1bb8b] (2026-03-05 15:52)
**整理ontology：重命名workspace为ontology，新增知识索引文档**

Files: - workspace_manifest.json → ontology_manifest.json，内部字段同步更新, - 新增 skills_index.md：241项技能按14类分类索引（中文简述）, - 新增 facts_index.md：434项知识按14类分类索引（中文简述，链接到content）, - 新增 relational_index.md：关系知识总览（标签体系、978条术语、1336条关系）, - README.md 更新：增加知识索引、关系知识、技能索引三个导航章节, Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [2425fad673f8] (2026-03-05 11:29)
**增加了用anything2ontology生产的知识标准知识单元（SKU），含facts和skills**


## [2580cfcc9e53] (2026-02-10 03:02)
**语义消歧重构：元数据驱动，不修改原文**

Files: - 重写 disambiguate_names.py：生成 disambiguation_map.json 元数据，, 不再修改 tagged.md 源文件, - 4层启发式消歧（共现全名 > 附近国名 > 前置国名 > 章节主题国），, 章节级多数投票聚合，329条映射覆盖53章, - render_shiji_html.py：渲染时查询消歧映射，原文显示不变，, tooltip 显示全名，链接指向正确实体, - generate_all_chapters.py：构建管线先运行消歧再渲染章节, - 重新生成全部章节HTML，tagged.md源文件保持不变


## [e1140f12c9d8] (2026-02-09 22:58)
**更新README免责声明、CHANGELOG实体索引条目、TODO进度，完善发布流程**

Files: - README: 添加AI辅助生成免责声明，新增实体索引相关条目和目录结构, - CHANGELOG: 新增"命名实体索引系统"完整记录（索引页面、正文链接、别名推断、统计数据）, - TODO: 标记实体交叉引用、章节间引用、JSON提取为已完成，更新实现记录, - publish_to_docs.sh: 添加entities目录创建、CSS/JS复制、实体索引lint检查, - entity_aliases.json/entity_index.json: 刘氏人名别名推断更新, Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [f586a6188bd7] (2026-02-09 19:56)
**命名实体索引系统：11类实体索引页面+正文实体链接+别名自动检测**

Files: - 新增 build_entity_index.py：扫描130章标注文件，提取实体并生成索引HTML, - 新增 auto_detect_aliases.py：保守模式自动检测人名别名（歧义短名不合并）, - 新增 entity_aliases.json：303个规范名+318个别名映射, - 新增 docs/entities/ 下11个类型索引页面（人名3279/地名1818/官职1368等）, - 新增 docs/css/entity-index.css 和 docs/js/entity-filter.js（搜索过滤）, - 修改 render_shiji_html.py：实体标签包裹<a>链接，点击跳转索引条目, - 修改 generate_all_chapters.py：集成实体索引构建到生成管线, - 重新生成所有130章HTML，实体可点击


## [e7e628771d71] (2026-02-08 23:21)
**fix:： 遗漏的临时脚本**


## [11d3340336e8] (2026-02-08 23:20)
**补充CHANGELOG条目和README模型名称更新**

Files: - CHANGELOG：修正文件结构整理条目，补充标注进度统计表, - README：技术栈和致谢中补充Opus 4.6模型引用, Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [e5d84291dfe2] (2026-02-08 21:46)
**更新README目录结构和CHANGELOG，反映最近的项目重组**

Files: - README：目录结构重写，反映scripts/和doc/组织；更新最新进展, - CHANGELOG：新增3个版本条目（文件结构整理、HTML渲染修复、小节划分）, - CHANGELOG移回根目录, Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [0de6edc56491] (2026-02-08 21:41)
**整理项目结构：工具脚本移入scripts/，文档移入doc/**

Files: - 工具脚本(lint/fix/extract/analyze等11个)移入scripts/目录, - 项目文档(CHANGELOG/WORKFLOW/FORMAT_SPECIFICATION等6个)移入doc/目录, - 根目录仅保留核心渲染和生成脚本, Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>


## [d6201aac4fac] (2026-02-08 07:33)
**添加Linter覆盖率验证文档**

Files: 创建 LINTER_COVERAGE.md：, - 详细验证lint_markdown.py覆盖所有Markdown规范（26项，100%）, - 详细验证lint_html.py覆盖所有HTML规范（30项，100%）, - 总计56条规范，全部覆盖, - 说明错误/警告/提示三级检查系统, - 提供验证方法和未来改进方向, 确保质量保障体系的完整性和可追溯性。, Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>


## [b28693a68bbf] (2026-02-08 07:31)
**合并Lint规范到FORMAT_SPECIFICATION.md**

Files: 详细说明：, 1. 将LINT_GUIDE.md的检查项目列表合并到FORMAT_SPECIFICATION.md, 2. FORMAT_SPECIFICATION.md新增"质量标准与检查"章节，详细说明：, - Markdown Linter的6大类检查项目, - HTML Linter的6大类检查项目, - 每类检查的具体内容和级别（错误/警告/提示）, - 质量标准和退出代码, - 已知限制和常见错误示例


## [cb60f92503c7] (2026-02-08 07:23)
**在生成脚本中集成质量检查并修复HTML标题**

Files: 1. generate_all_chapters.py集成linter：, - 生成HTML后自动运行lint_html.py检查, - 显示检查结果摘要, - 超时和错误处理, 2. publish_to_docs.sh集成linter：, - 步骤8: 检查所有生成的HTML文件, - 步骤9: 专门检查index.html, - 显示错误和警告摘要


## [d5c395004e84] (2026-02-08 05:14)
**重构：用commit链接替换版本号，精简README**

Files: CHANGELOG更新：, - 所有版本号标题改为commit链接格式, - 标注进度统计表的版本列改为可点击的commit链接, - 格式：[里程碑描述](GitHub commit链接) - 日期, README更新：, - 删除"研究成果（计划）"部分, - 相关内容已在TODO中体现，无需重复, Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>


## [af47a614b0ba] (2026-02-08 05:06)
**更新README：修正统计数据并更新方法论描述**

Files: 统计数据修正：, - 文本标注进度从52/130(40%)更新为130/130(100%), - 标记已完成的标注和HTML生成任务, - 更新词表来源从52章节到130章节, 方法论修正：, - 分析工具部分改为AI Agent驱动的研究范式, - 主要使用Claude Code而非传统Python库, - 引入Skills和Multi-Agent协作方法


## [2f8f0ade4742] (2026-02-08 04:58)
**重构：整理项目文档结构**

Files: 按功能分类整理根目录的Markdown文档：, ## 移动技术文档到doc/ (3个), - ENTITY_TAGGING_SCHEME.md - 实体标注规范, - PARAGRAPH_NUMBERING_SUMMARY.md - 段落编号总结, - GITHUB_PAGES_SETUP.md - GitHub Pages设置说明, ## 移动知识图谱文档到kg/ (2个), - FLORA_FAUNA_TAGGING_GUIDE.md - 动植物标注指南, - FLORA_FAUNA_PROJECT_SUMMARY.md - 动植物项目总结


## [c4ee99f16ce2] (2026-02-08 04:56)
**重构：整理项目Python脚本结构（方案B）**

Files: 按照方案B（最小改动方案）整理根目录Python文件：, ## 知识图谱脚本整理, 移动5个kg_前缀脚本到kg/目录：, - kg_build_vocabularies.py → kg/, - kg_extract_all_relations.py → kg/, - kg_extract_family_relations.py → kg/, - kg_extract_flora_fauna.py → kg/, - kg_extract_imperial_genealogy.py → kg/


## [01e95775e4e7] (2026-02-08 04:45)
**修复：知识图谱脚本路径和temp文档更新**

Files: 主要变更：, 1. 更新知识图谱脚本输出路径为相对路径, - kg_build_vocabularies.py: chapter_md -> chapter_md, - kg_extract_all_relations.py: 输出到 kg/relations/, - kg_extract_family_relations.py: 输出到 kg/relations/, - kg_extract_imperial_genealogy.py: 输出到 kg/genealogy/, - kg_extract_flora_fauna.py: 输出路径提示更新, 2. 删除旧文件


## [dc95939d674b] (2026-02-08 04:42)
**重构：整理项目脚本结构**

Files: 将脚本按用途分类整理：, scripts/ 目录（通用工具）：, - convert_quotes.py / convert_quotes_batch.py - 引号格式转换工具, - find_differences.py / report_differences.py - 文本差异检查工具, - validate_all_chapters.py / validate_tagging.py - 标注验证工具, temp/ 目录（特定章节处理）：, - 111-130章节处理相关文件（5个）, - generate_html_051_060.py - 051-060世家HTML生成


## [863b6c38b2a3] (2026-02-08 04:26)
**重构：统一知识图谱脚本命名和输出路径**

Files: 1. 脚本重命名（统一使用 kg_ 前缀）, - build_vocabularies.py → kg_build_vocabularies.py, - extract_all_relations.py → kg_extract_all_relations.py, - extract_family_relations.py → kg_extract_family_relations.py, - extract_imperial_genealogy.py → kg_extract_imperial_genealogy.py, - extract_flora_fauna.py → kg_extract_flora_fauna.py, 2. 统一输出路径到 kg/ 目录, - kg/vocabularies/  ← 11类实体词汇表（人名、地名、官职等）


## [03feca6bcf82] (2026-02-08 04:15)
**重构：整理临时批处理脚本到temp目录**

Files: 将开发过程中的临时批处理脚本和报告文档移至 temp/ 目录，保持项目根目录整洁。, 整理内容：, - 18个批处理Python脚本（batch_*.py, process_*.py）, - 23个处理报告和文档（各批次完成报告、质控文档等）, - 2个进度跟踪JSON文件, - 3个临时文本文件（差异报告、章节列表等）, - temp/README.md 说明文档, 这些文件保留作为开发历史记录，当前开发使用根目录的核心脚本。


## [8455e42f9408] (2026-01-23 14:42)
**fix 发布的页面的broken链接修复**


## [245904c4d6e7] (2026-01-23 05:03)
**段落序号渲染为小黄框，实体的类型mouseover hint**


## [9d98b0be7f10] (2026-01-22 19:29)
**引入md的语义标签扩展+渲染为html**


## [f8ab0f383790] (2026-01-22 09:56)
**重构8.1.ttl文件，增加注释属性和类定义，优化结构以提升可读性**


---
# 三体 (three-body)
---

共 95 条架构相关提交

## [edfd91c58b66] (2026-05-10 01:27)
**scripts: 新增 PN 全覆盖映射与缺口分析工具 + 质量体系升级为5级阶梯**

Files: Wiki:, - 新增 analyze_gaps.py（智能缺口分析：TF-IDF 匹配未引用段落至已有页面）, - 新增 build_pn_mapping.py（全覆盖 PN 映射表构建）, - 质量评估：5 级命名统一为 stub/basic/standard/featured/premium, - compute_quality.py：放宽 premium 条件（去掉硬性图片要求）, - build_category_pages.py：QUALITY_ORDER 加入 premium，星标展示覆盖 premium, - build_list_pages.py：精选词条描述注明含 premium


## [fed6f5a11fda] (2026-04-30 19:55)
**config: 允许 git commit -F /tmp/* 权限**

Files: - settings.json 新增 git commit -F /tmp/* 到 allow 列表


## [2f1ac4b6f31f] (2026-04-30 19:51)
**docs: 更新 README/CHANGELOG + 新建「关于」页面 + permission 调整**

Files: Docs:, - README 数据更新（1,200+ 词条、950+ featured、K=59,000+）, - CHANGELOG 新增 Phase 13（R693→R970，词条突破千页）, - 新建 About.md 词条（项目定位、技术架构、参与方式）, Config:, - CLAUDE.md 增加跨项目共享规则引用, - settings.json 修复 deny 模式（.claude/* 路径可用）


## [334db4fa9ba2] (2026-04-30 19:46)
**history: 批量记录 148 章修订历史（butler publish 触发）**

Files: History:, - 148 个 chapter 浏览记录文件追加修订条目


## [e6abe1f3ca23] (2026-04-30 19:46)
**skills: 新增 beaver/editor/serendipity 三个 skill + 更新 butler**

Files: Skills:, - 新增 beaver（文本→Wiki 结构化页面提取工具）, - 新增 editor（三体 Wiki 编委审稿）, - 新增 serendipity（随机种子页面搜索补齐）, - 更新 butler（配置/流程调整）


## [48228e110ba6] (2026-04-29 01:55)
**wiki: 复盘清理56通用概念页 + serendipity新建2页 + 修复针眼画师别名碰撞**

Files: Wiki:, - 复盘清理通用概念页56个（3页合并内容后转重定向：冰→叶文洁、铁→叶哲泰、芯片→智子；27页转为重定向；26页清空存根待删）, - 新建 featured 词条「统帅」「物理学不存在了」, - 新建词条「技术突变」「三体问题不可解」（serendipity 探索产出）, - 修复 绘画 aliases 误含「针眼画师」导致的链接碰撞, - 修改 butler SKILL.md R4 规则：新增步骤4通用概念过滤器, - 新建 beaver/editor 日志目录


## [92fcf61f4080] (2026-04-28 21:05)
**wiki: [R902-918] 新建10页 + enrich-quality批升级×101页 + wikify×27页**

Files: 新建词条:, - 新建 罗辑的「她」/知识分子/光速/蒸汽机/门槛/粮票/幽闭恐惧/虫子/罗宾逊将军/复苏（R917）, - 新建 茶道/肥皂船/三体文字（前期积压）, enrich-quality批升级（R913-916）:, - 101页 standard→featured，含新增corpus引文的页面共约14页, - 重点：茶道/三体文字/保留地声明/意义之塔/疯狂年代/去威胁化等, wikify（R916）:, - 27页 添加wikilinks：林云/刘晓明/五七干校/大串联/凡尔纳/屠格涅夫等


## [be317eebeb33] (2026-04-28 19:20)
**chore: 将 skill a2wiki 改名为 beaver**


## [26bdafaa8ca9] (2026-04-28 19:10)
**wiki: editor审稿×2轮 + 5词条加基本原理 + serendipity新建「基地与三体」**

Files: editor:, - 移除 四维空间/思想钢印 中过短别名（四维/钢印）, - 扩写 未来史学派：补充核心主张、心灵史学延伸参考（Wikipedia标注外部）, - 5个科学概念词条统一添加「基本原理」章节（来自维基百科，已注释隔离）：, 引力波、中子星、事件视界、史瓦西半径、暗物质, serendipity（基地对三体的影响）:, - 新建 基地与三体（concept）：原文中基地踪迹×4 PN + 刘慈欣对阿西莫夫评价 + 结构性平行对比表, 哥本哈根解释（editor补写）:


## [3e28927b57f1] (2026-04-28 18:10)
**wiki: Special:Recent 新增大小变化列 + butler小更新**

Files: 前端:, - renderer.js：最近修订表格新增「大小」列，显示字节增减（+绿/-红/±0灰）, - main.css：新增 .rc-size / .rc-size-plus / .rc-size-minus / .rc-size-zero 样式, butler:, - 新建 新世界（三体III星际移民目标）, - 扩写 地球、192号文明、莫尔斯电码、马钢


## [c609de9e6aff] (2026-04-28 18:08)
**wiki: 修正「三体世界的技术」误收二向箔 + butler小更新**

Files: Wiki:, - 修正 三体世界的技术：移除二向箔（属歌者文明而非三体文明），更新description, - 修正 极权只需五天：补充Ron Jones/1967年加利福尼亚背景（已上一轮合并）, - butler扩写：于维民（增量内容）、反应黑箱、齐猎头儿、太阳作为天线


## [8c3f921b0136] (2026-04-28 18:06)
**wiki: /serendipity --ext 新建达尔文/莎士比亚/荷马 + butler新建40页（含极权只需五天等）**

Files: Wiki:, - /serendipity --ext 新建词条：达尔文（宇宙社会学方法论镜像）、莎士比亚（文学创造力+程心威慑时刻）、荷马（第二文明拂晓的史诗隐喻）, - 修正 极权只需五天：实验发生地为加利福尼亚（非德国），补充Ron Jones/1967年背景, - serendipity SKILL.md 新增 --ext 参数说明, - butler新建约40页：凡尔纳岛、基地与三体、屏蔽室、意义之塔、文明免疫力、新生活五村、, 时间真空、星环科学院、智子盲区、暗林、残骸星云、漂流瓶、第二战勤部、, 第二次启蒙/文艺复兴/法国大革命、终极飞船、蒸汽机离心调速器、裸移民、面壁人等, - butler扩写多页：未来史学派、星际飞船、墓地、常伟思、爱伦·坡等


## [be3276bd6cc6] (2026-04-28 15:51)
**wiki: butler扩写10页（叙事意义+质量升级）+ pages.json更新**

Files: Wiki:, - 扩写 恒星呼吸：新增叙事意义（三颗太阳的呼吸隐喻与宿命感），质量 basic→standard, - 扩写 内蒙古建设兵团：新增叙事意义（命运驿站象征），质量 basic→standard, - 扩写 星际飞船：新增叙事意义（精神病院还是飞船的悖论），质量升级, - 扩写 染色计划、第二炮兵：新增相关词条与内容补充, - 扩写 中华二号高能加速器、二维化：内容丰富与链接补全, - 更新 亚当号、三体语言、公元世纪：链接化与小幅修订, - butler日志：actions/queue/round_counter 更新


## [0df603601075] (2026-04-28 15:46)
**wiki: 新建「人格分析系统」+ butler更新**

Files: Wiki:, - 新建 人格分析系统（三体文明评估执剑人威慑度的监控系统；揭示程心10%/罗辑90%/维德100%的操控真相）


## [cd3ae0e6fad5] (2026-04-28 15:38)
**wiki: 新建「卡夫卡」「屠格涅夫」「凡尔纳」+ 太空电梯链接化 + butler更新**

Files: Wiki:, - 新建 卡夫卡（stub，云天明引用《审判》理解赴死的孤独本质）, - 新建 屠格涅夫（stub，《门槛》被引用形容程心跨越屈辱之门的抉择）, - 新建 凡尔纳（stub，凡尔纳岛命名自《机器岛》，天梯三号海上浮岛基座）, - 更新 太空电梯：凡尔纳改为[[凡尔纳]]链接


## [3b184ec6e2ef] (2026-04-28 15:28)
**wiki: /serendipity新建「爱伦·坡」+ 默斯肯大旋涡/杰森链接化 + butler新建6页**

Files: Wiki:, - 新建 爱伦·坡（大低谷中失传的公元作家，其旋涡小说经杰森口述留存，隐喻太阳系二向化命运）, - 更新 默斯肯大旋涡：爱伦·坡文学背景两处改为[[爱伦·坡]]链接 + 相关词条补全, - 更新 杰森：爱伦·坡引用改为wikilink + 相关词条补全, Butler:, - 新建 刷子/油膜物质/275E1/哈里斯/电磁脉冲/宇航员 等6页


## [bc81fbd804e2] (2026-04-28 15:13)
**wiki: /serendipity新建「探知可逆定律」「构造长度」+ butler新建11页**

Files: /serendipity探索产出:, - 新增 探知可逆定律（歌者援引的宇宙观察法则，与黑暗森林法则互补）, - 新增 构造长度（歌者文明的宇宙距离单位，与时间颗粒构成时空度量对）, Butler积压新页:, - 新增 三体战士、恐日症、日凌干扰、欧洲联合体、神风特攻队、能量镜面、自译解系统、进化算法、雪地、井上宏一, - 小幅更新 伊文斯、军事民主、歌者、神迹计划等页


## [2057b5a492bb] (2026-04-28 13:29)
**wiki: 新增 build_list_pages.py + chapter-scan 进度 + Butler 日志更新**

Files: wiki/scripts:, - 新建 build_list_pages.py：列表页生成脚本，定义22个主题列表页（按书册/质量/主题弧线/人物中心/技术专题），使用 ::: query 块语法, wiki/logs/chapter-scan:, - 新建 progress.json：chapter-scan 进度，已扫描三体I前13章，发现15个缺失词条，11个加入队列, wiki/logs/butler:, - actions.jsonl：追加 R816（wikify×6页）、R814（create-page×6页）两条记录, - queue.md：追加 P3 stub「桃花源（电影）」, - round_counter.txt：813→817


## [7d0b26a3563e] (2026-04-28 13:26)
**a2wiki: 升级步骤2三遍扫描 + 三体II/III全量处理完成**

Files: skill/a2wiki:, - 更新 SKILL.md：步骤2新增三遍扫描结构（Narrative/Fact/Skill），Skill扫描含四类提示词，强调"必须独立完成", - 更新 CHANGELOG.md：补录 R9（三体II/III全量完成）、R10（步骤2升级）两条记录, - 更新 MEMORY.md：补录三体三部曲覆盖规律（产出递减规律、字符数注意事项）, wiki/logs:, - 新建 三体II/progress.md：9批全量处理完成，新建3页（唐号/默思室/空天飞机）, - 新建 三体II/coverage.md、insights.md：勘察表与洞察占位文件, - 新建 三体III/progress.md：10批全量处理完成，新建0页


## [0cf32ca70e19] (2026-04-28 12:57)
**feat: /chapter-scan skill + chapter_scan.py 逐章反思工具**

Files: Skills:, - 新增 .claude/skills/chapter-scan/SKILL.md：逐章反思 skill，一次只扫一章, - 7步流程：status→scan→实体反思→核查→broken links→报告→推进, - 禁止多章合并，必须按顺序，只写队列不直接建页, Scripts:, - 新增 wiki/scripts/chapter_scan.py：章节扫描辅助工具, - 命令：status / next / scan / advance / record-found / reset, - 输出 KNOWN_ENTITIES + BROKEN_WIKILINKS + CHAPTER_TEXT 供 Claude 分析


## [c86fc590805d] (2026-04-28 12:39)
**wiki: README增加参与方式说明（禁止人工编辑，Issue参与）+ butler增补词条**

Files: README:, - 新增「参与方式」章节：说明wiki不接受直接人工编辑，唯一参与途径是提交GitHub Issue（标题即可，正文RT）, Pages:, - butler增补：信息窗口/全息显示/发射部/张主任/熊文/马钢 内容丰富, - 移民期限：增补一年期限条款、保留地声明背景、历史类比（Reservation/印第安保留地）


## [295e1e8227e3] (2026-04-28 12:28)
**wiki: 新建6个skill/quote页面（黑暗森林推导/歌者决策/执剑人框架/面壁策略/消灭你与你无关/宇宙安全声明悖论）**

Files: Wiki:, - 新建 黑暗森林推导框架（type=skill：两条公理→猜疑链→技术爆炸→黑暗森林法则完整推导链）, - 新建 歌者清理决策逻辑（type=skill：歌者如何甄别坐标诚意、选择武器、执行清理）, - 新建 执剑人威慑决策框架（type=skill：威慑度理论与执剑人个人意志力的决策模型）, - 新建 面壁策略设计原则（type=skill：如何在智子监视下设计不可破解的战略欺骗体系）, - 新建 宇宙安全声明设计困境（type=skill：黑暗森林下安全声明的系统性悖论与黑域方案）, - 新建 消灭你与你无关（type=quote：黑暗森林法则核心精神的极简提炼）, - Butler 同批新建 移民期限/经典金句/航天飞机


## [4a82e271848e] (2026-04-28 12:25)
**wiki: 新建11个未来器物stub词条（个人失重推进器/超导腰带/全息显示/数据手套/智能服装/无线供电网络/冬眠舱/人形智子/掩体/合成板/生命维持系统）**

Files: Wiki:, - 新增 个人失重推进器（威慑纪元太空站个人移动设备，3条corpus引文）, - 新增 超导腰带（黑暗森林时代舰船失重移动设备，2条corpus引文）, - 新增 全息显示（危机纪元后普及三维显示技术，含数据手套联动说明）, - 新增 数据手套（舰队战舰全息界面操控设备，2条corpus引文）, - 新增 智能服装（可发光联网显示图像的未来服饰，威慑纪元街景描写）, - 新增 无线供电网络（城市电磁波供电基础设施，罗辑科普解释引文）, - 新增 冬眠舱（低温冬眠核心硬件，与冬眠技术.md互补）


## [bc0f2ff6fa2a] (2026-04-28 12:11)
**wiki: [A] Butler新建11页（信息窗口/北欧伊甸园/发射部/巨树建筑/林云/种子/红色开关/莫尔斯电码/长老/于维民/刘晓明）+ 丰富10页 + a2wiki双层隐喻type→skill**

Files: wiki/public:, - 新建 信息窗口（威慑纪元泛在界面技术）, - 新建 北欧伊甸园（罗辑隐居北欧庄园，多位面壁相关人物晚年归宿）, - 新建 发射部（红岸基地发射部门，叶文洁私自发信的起点）, - 新建 巨树建筑（威慑纪元地下城市标志性有机建筑形态）, - 新建 林云（球状闪电女主角，三体I中被提及的前驱人物）, - 新建 种子（歌者文明巨型种子飞船）, - 新建 红色开关（执剑人随身携带的黑暗森林威慑触发装置）


## [b2e88ed86e1f] (2026-04-28 11:28)
**skills: 新增 a2wiki**

Files: a2wiki skill:, - 新增 SKILL.md：任意文本→Wiki, 转化流程（三层查重/三知识类型/四分枚举策略）, - 新增 MEMORY.md：实战经验积累（pages.json结构/三体I覆盖规律/, 引文格式）, - 新增 CHANGELOG.md：R1-R8自改记录, 三体I处理进度：, - 新增

skills: 新增 a2wiki
  skill（SKILL.md/MEMORY.md/CHANGELOG.md）+
  三体I全量处理进度日志


## [cdc61e9e0aa2] (2026-04-28 11:25)
**wiki: 24个高引用词条极大扩展，全部升至15,000+字节**

Files: 词条扩写:, - 新增/扩展 24 个引用量最高的核心词条（智子/程心/罗辑/叶文洁/三体文明/黑暗森林法则等）, - 每页均达到 15,000 字节以上，新增大量 PN 引文与叙事章节, - 主要词条：智子(16.5K)、程心(15.5K)、罗辑(15.4K)、叶文洁(17.5K), - 三体文明(16.2K)、黑暗森林法则(17.1K)、水滴探测器(16.7K), - 末日战役(15.9K)、面壁计划(15.5K)、面壁者(16K)、章北海(15.7K), - 汪淼(16.5K)、史强(15.2K)、冬眠技术(15.8K)、威慑纪元(16K)、危机纪元(15.4K), - 万有引力号(16.3K)、蓝色空间号(16.4K)、丁仪(15.1K)、曲率驱动(15.1K)


## [61c0014e9342] (2026-04-28 09:50)
**wiki: 新增23个主题列表页 + CC BY-SA 4.0版权声明 + README重写**

Files: 列表页（build_list_pages.py，语义查询驱动）:, - 新增 按书册: 列表·地球往事词条 / 黑暗森林词条 / 死神永生词条（各含人物/概念/科技三个query块）, - 新增 质量: 列表·精选词条（table展示，含质量分）/ 列表·待完善词条, - 新增 主题弧: 列表·面壁计划 / 末日战役 / 黑暗森林 / 危机纪元 / 威慑纪元 / 掩体纪元, - 新增 主题弧: 列表·三体游戏 / 逃亡主义 / 云天明童话 / 宇宙社会学 / 名场面 / 四维空间, - 新增 人物中心: 列表·程心相关 / 叶文洁相关 / 章北海相关 / 罗辑相关 / 智子相关, - 新增 技术: 列表·太空战舰, - 新增 wiki/scripts/build_list_pages.py 生成脚本


## [75b87b26bf9b] (2026-04-28 09:44)
**project: CHANGELOG Phase 11b/c + gitignore private/ + 前端样式与注册表更新**

Files: 项目文档:, - 更新 CHANGELOG.md：补充 Phase 11b（双层锁架构升级）、Phase 11c（队列归档+发现力度加强）, - 更新 README.md：同步项目状态, - 更新 .gitignore：新增 private/ 目录（本地分析文件，不纳入版本控制）, 前端:, - 更新 css/main.css：新增 .footer-license 样式（页脚许可证链接布局）, - 更新 index.html：同步前端模板更新, 数据/注册表:


## [2e4b33a35643] (2026-04-28 09:38)
**skills: 新增 /msg Claude skill（生成 Git 提交消息草稿）**

Files: .claude/skills:, - 新增 msg/SKILL.md：/msg skill 正式注册为 Claude Code 用户级 skill，, 支持无参数（只看缓存区）和带参数（按主题关键词 git add 后生成消息）两种模式，, 始终不执行 git commit，强制中文消息，禁止 git add -A/./--all


## [64a5c34fc415] (2026-04-28 09:37)
**skills: Butler 多实例架构升级 + W9反思 + 探索脚本增强**

Files: skills:, - 更新 SKILL_Butler多实例设计：重构为"两层锁架构"文档（轮次锁+页面锁），, 详述 lock 文件格式、锁生命周期、claim/release/check-page 操作规范, - 更新 SKILL_W0_Butler总则：同步多实例架构调整, - 更新 SKILL_W1_Butler探索与队列：扩充探索算法与候选穷尽规则, - 更新 SKILL_W2_Butler原子行动：新增名场面专用写作规范（简版/详版模板）, - 更新 .claude/skills/butler/SKILL.md：同步 claim/release 步骤, - 新增 SKILL_W9_Butler页面图式反思：页面结构与内容图式的反思框架


## [505c48ba8181] (2026-04-28 09:34)
**skills: W10 新增四类内务专项规范 + H26 名场面发现任务**

Files: skills/W10:, - 新增 SKILL_W10c_Butler词汇链接化.md（H24 wikify 操作细则）, - 新增 SKILL_W10h_Butler精品页增补.md（精品页质量提升规范）, - 新增 SKILL_W10j_Butler列表页建设.md（type=list 汇总页建设流程）, - 新增 SKILL_W10l_Butler引文PN一致性.md（PN 引文格式审计规则）, - 更新 SKILL_W10_Butler内务整理.md：任务表新增 H26 scene-discover（150WU，每37轮），, 补充 H26 完整规范（角色弧线审计、发现信号表、执行输出格式）


## [ad42b99d0096] (2026-04-28 09:06)
**wiki: [破壁人] R736-748 theory页系统增补——科学真实性讨论+Wikipedia对比分析**

Files: **本批次工作（R736→748）**：, ## 科学真实性讨论（基于李淼《三体中的物理学》）, 为所有17个 theory 类页面添加「科学真实性讨论」节，内容全部基于李淼, 《〈三体〉中的物理学》（2019，湖南科学技术出版社），以 paraphrase 方式, 呈现，无原文直引：, - 黑暗森林法则 / 猜疑链 / 技术爆炸 / 费米悖论 / 宇宙社会学（R736）, - 三体问题 / 混沌理论 / 相对论 / 弦理论 / 弦论（R742）, - 农场主假说 / 射手假说 / 坐标暴露 / 技术封锁 / 宇宙文明公理 /


## [c4e99a7f4aa4] (2026-04-28 08:49)
**wiki: [执剑人] R726-744 名场面扩充+alias修复+skill更新（K→37848，827页）**

Files: 新建页面:, - 章北海陨石暗杀（featured，黄河站合影狙击，陨石子弹）, - 水滴消灭舰队（featured，末日之战，水滴40分钟全歼联合舰队）, - 太阳系降维（featured，歌者哼歌掷二向箔，双视角叙事）, - 黄河站（standard，同步轨道空间站，陨石暗杀现场）, Skill文档更新:, - SKILL_W10：新增H26 scene-discover（名场面发现扫描，角色弧线审计法）, - SKILL_W2：增强名场面写作模板（简版/详版两套结构+写作要点）


## [a9e02d4c9733] (2026-04-28 08:45)
**wiki: [幸存者] R741 主页词条深度强化×7页 + 新建10类分类列表页**

Files: Wiki:, - 深度强化 叶文洁（增补ETO派系分裂/寂静的春天/宇宙社会学两公理）, - 深度强化 广播纪元（增补澳大利亚占领期/智子告别/叙事意义）, - 深度强化 云天明（增补老李安乐死/姐弟疏远/童话情报详解/叙事意义）, - 深度强化 威慑（增补威慑度量化/AI执剑方案/智子嘲讽程心/叙事意义）, - 深度强化 危机纪元（增补章北海战略抉择/恒星舰队规模/叙事意义）, - 深度强化 三体文明（增补社会结构/政治体制/智子锁科学）, - 深度强化 太阳系（增补冥王星博物馆/叙事意义）


## [c76688924371] (2026-04-28 08:23)
**wiki: R717-724 系统性修复missing-canonical-alias（K→36906，806页）**

Files: Wiki:, - 批量补加 canonical alias（54页，三批）：, - R717: 大低谷/阶梯计划/雪地工程/乱纪元/恒纪元/二向箔/三体问题/宇宙社会学/低熵体/飞星/飞刃/费米悖论/杨冬/希恩斯（+97链）, - R720: 执剑人/宇宙安全声明/联合舰队/舰队国际/黑域/科学边界/地球三体组织/常伟思/云天明/维德/万有引力号/三体游戏/张援朝/沙瑞山/雷志成/雷迪亚兹/申玉菲/伊文斯（+150链）, - R723: 幽灵倒计时/宇宙文明/前进四/小国崛起/掩体计划/阳光计划/世界科学院/太阳系联邦/钢印族/宏原子/吴岳/泰勒/西子/东方延绪/山杉惠子/柯伊伯带/欧洲六号/海王星/三体探测器/强互作用力材料/深海状态/环日加速器（+122链）, - 三轮共 242章次新增 369个 wikilink, - 知识量 K→36906，806页，featured=100%


## [bb87f1c3c44c] (2026-04-28 08:10)
**skills: W5增加F2 wikify边界检查 + alias白名单机制**

Files: Skills:, - W5 新增 F2 节：wikify标注边界正确性检查（每次W5必做）, - 风险四层分级：🔴禁止（单字符）/ 🟠高危 / 🟡中危 / 🟢白名单, - 高危2字alias判断规则：常用词/可叠词末字/更长常用词前缀, - 每次W5核查步骤：corpus_search验证→通过写白名单，失败删alias, - 新建 wiki/logs/butler/alias_whitelist.json（59条已验证安全alias）, - 初始收录：人名/船名/故事特有术语（49条）, - 本次corpus_search核查追加：冬眠/威慑/水滴/知青/批斗/视界/星系/黑洞/彗星/光粒（10条）


## [26a84c8b37fd] (2026-04-28 00:39)
**wiki: R609-614 W5反思+质量修复（222页降级恢复）+compute_quality.py防降级补丁**

Files: Wiki:, - W5第13次反思（R609统帅）：Dream Round #4，提案H20(pn-audit)+A1快速切换规则, - 修复 compute_quality.py 批量降级缺陷：新增 upgrade_only 参数（默认True），防止脚本降低手动设置的更高质量, - 恢复 222 页被错误降级的质量字段（155 standard→basic、67 featured→basic 均已复原）, - housekeeping_queue 新增 量子计算/量子通信 修复项, Butler:, - 健康快照：637页/326精选/161标准/13基础/0存根, - knowledge K=26465（+92）


## [d5dc7f445680] (2026-04-28 00:34)
**butler: R612-613 执剑人 wikify+YAML修复日志补录**

Files: butler:, - R609: fix-yaml×5页（威纳尔/斯科特/李维/瓦西里/蓝西，description ASCII引号→quality:standard）, - R612: H21 wikify×79章，+133 wikilink, - 轮次计数器更新至613


## [d6543742b892] (2026-04-27 22:10)
**wiki: butler状态同步 + 注册表更新（R562-564）**

Files: Butler:, - R562 /wiki发布：commit 46b3b69，R552-562新建10页+修复alias, - R564 D1+H10扫描：476页，7条broken links写入P1/P2队列, - 修复 queue.md 标记已完成任务（绿色拯救者/三个王国/农场主假说等）


## [f35c6a6a0086] (2026-04-27 21:43)
**wiki: 注册表/recent更新 + settings.json hook 改为动态路径**

Files: - pages.json：新增60个词条注册（R544-550，含天文/三体人物/历史人物）, - recent.jsonl：同步60条最新修订记录, - .claude/settings.json：PostToolUse hook 改为自举式 Python 内联脚本，, 动态从 file_path 向上查找项目根，无绝对路径依赖


## [c5464ada6f4a] (2026-04-27 21:42)
**wiki: butler状态同步（R543→550，新建60页，K→14287）**

Files: actions.jsonl 记录 R544-551 操作（create-page、discover、reflect-w5、publish）；, housekeeping_queue.md 更新 P1/P2 队列（射手假说等 8 条新破损链接）；, round_counter.txt 更新至 550。


## [d13e9eaff586] (2026-04-27 21:39)
**frontend: 首页 SVG 印章重构——PNG 嵌入 + hover 提示 + 底部对齐**

Files: - 诗句改用 poem-seal.png 嵌入（Pillow 生成篆字图）, - 印章定位改为右下角贴边（xMidYMax slice + sX/sY 底对齐）, - 新增 .seal-group hover tooltip，显示繁简对照诗文, - 青色小行星下移至 cy=160，避免被宽屏裁切


## [6f51cfef7d99] (2026-04-27 21:38)
**scripts: hook 路径从硬编码改为从 stdin 动态推导**

Files: auto_record_revision.py 改用 _find_root() 函数，, 从 stdin file_path 向上遍历父目录来定位项目根，, 避免写死绝对路径导致其他人 clone 时 hook 失效。


## [c2c405bb7cd9] (2026-04-27 20:15)
**wiki: [A] R427-442 新建8页（地球之子、引力波发射台/广播系统、技术公有化、红色联合、绍琳、茶道谈话、赫尔辛根默斯肯）**

Files: Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [2c8842ecc81a] (2026-04-27 20:14)
**butler: 多实例并发规范更新（SKILL 锁协议 + WU 1000）**

Files: SKILL.md 全面重写启动流程：claim_round/release_round 锁协议九步闭环、, 候选准备在领锁前完成、批量 set-page + check-page 冲突检测、, 每轮 WU 目标 1000（batch_n = ceil(1000/WU)）、, R1-R7 关键规则表、混合动作轮格式；, SKILL_W2 同步 WU 500→1000、批量页面处理、候选不足三步扩展规则；, SKILL_W0 / W10 同步周期调度（H17/H18 由 round%33 → round%37）；, .gitignore 补充常见忽略规则。, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [5a7166bb8440] (2026-04-27 20:10)
**butler: 多实例并发锁系统（lock_manager + claim/release）**

Files: 新增 lock_manager.py 统一锁 API：轮次锁（round_N.lock）支持多页声明、, 页面冲突检测（assert_page_free）、超时清理（10min）；, 新增 claim_round.py / release_round.py CLI 包装；, 新增 build_backlinks.py 反向链接构建脚本。, 改造 increment_round.py（flock→O_CREAT|O_EXCL，标注已废弃供兼容）、, record_action.py（+--instance，+锁 owner 校验，+--skip-lock-check）、, complete_task.py（+锁校验）、publish.sh（小修）。, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [daf55197ff5b] (2026-04-27 18:30)
**wiki: butler状态同步 + 注册表/recent更新（R465-469）**

Files: Logs:, - actions.jsonl：记录R465-469各轮动作（enrich阳光计划/太空城/世界科学院）, - queue.md：更新任务队列状态, - round_counter.txt：计数器更新至469, - pending_revision.json：删除（已消费）, Config:, - pages.json：注册表新增太空城/钢印族/世界科学院，quality分数更新, - recent.jsonl：新增近期修订记录


## [34e160e5628b] (2026-04-27 18:26)
**wiki: [统帅] R465-469 enrich 3页（阳光计划/太空城/世界科学院）+ butler脚本升级**

Files: Wiki:, - enrich 阳光计划：补充弱/强方案原文引文 + 东郭族外号 + 公众情感转变（+3条PN）, - 新建 太空城：威慑/掩体/掩体纪元三阶段 + 亚洲一号结构参数（长45km/径8km）+ 人造太阳, - 新建 钢印族：形成规模/延续能力/对逃亡威胁/辨别特征四节，8条PN, - 世界科学院：quality更新为featured, Scripts:, - increment_round.py：fcntl.flock → O_CREAT|O_EXCL锁文件方案，修复同进程多线程隔离问题, - record_action.py：新增 --instance 参数，日志可追踪命名实例来源


## [bf9f173a2dc9] (2026-04-27 18:13)
**wiki: [统帅] R460-464 达成全库精品里程碑 + 新建10页 + enrich 3页**

Files: Wiki:, - 🎯 全库 122/122 精品（历史首次），K 7055→7814, - 新建 前进四（四级加速/深海状态/章北海逃亡）, - enrich 红岸系统（太阳增益机制+叶文洁广播全过程，6→11条PN）, - enrich 太阳系预警系统（预警时间物理原理+一号观测站，6→14条PN）, - housekeeping: build_registry.py修复章节页label不注册为alias，解决系统性alias冲突, - 收录并发实例（幸存者）新建：大低谷/雪地工程/宇宙安全声明/环日加速器/柯伊伯带/太阳系联邦/舰队国际等10页


## [1a23fb1490c2] (2026-04-27 18:02)
**wiki: [幸存者] R443-459 新建12页（亨特、雷志成、螳螂号、乱纪元、无限边疆号、红岸系统、太阳系预警系统、阳光计划、联合国、海王星等）+ enrich 5页（乱纪元、恒纪元、万有引力号、智子、罗辑）**

Files: Wiki:, - 新增 亨特（万有引力号潜伏者，50年守护引力波销毁使命，反执剑人）, - 新增 雷志成（红岸政委，发现外星信号，叶文洁杀害）, - 新增 螳螂号（无人飞船捕获水滴，丁仪西子登船）, - 新增 乱纪元（三体星系灾难期，全民脱水，三飞星同现）, - 新增 无限边疆号（末日战役水滴第一击，核聚变连环爆炸起点）, - 新增 红岸系统（25兆瓦微波武器，叶文洁秘密广播渠道）, - 新增 太阳系预警系统（35单元光粒监视网络，24小时预警）


## [5ed4507b73a8] (2026-04-27 17:30)
**butler: 多实例并发机制 + 命名实例体系（Phase 11）**

Files: skills:, - 更新 .claude/skills/butler/SKILL.md：新增固定命名实例表（统帅/幸存者/破壁人/执剑人/广播员/监听员），完善 --focus/--instance 参数说明，步骤6加入 pending_revision.json 写入要求, hooks:, - 更新 auto_record_revision.py：读取 pending_revision.json 上下文（author/round/type/desc），生成有信息量的摘要（如 "R364 create-page 庄颜"），无 pending 时降级为 "hook: <slug>", docs:, - CHANGELOG.md 新增 Phase 11：记录多实例并发、pending_revision 机制、六命名实例, - 新增 skills/SKILL_Butler多实例设计.md：并发安全分析、命名实例职责表、recent 记录格式对比、已知限制


## [81dd0280a093] (2026-04-27 17:07)
**docs: 新增 CHANGELOG，更新 README 词条数量**

Files: - CHANGELOG.md：按 10 个功能演进阶段记录项目历史，从基础骨架到 JSONL 迁移, - README.md：词条页面数量更新 33 → 64


## [e1de2f09c402] (2026-04-27 17:06)
**history: 迁移 205 个 history 文件 .json → .jsonl**

Files: 删除旧格式（倒序 JSON 对象），新增 JSONL 格式（每行一条修订记录，正序）。, 涵盖三体I/II/III 全部章节页（137 章）及 68 个词条页。


## [08b3fd825089] (2026-04-27 17:03)
**scripts: history 格式迁移 .json→.jsonl，修正脚本注释与文档**

Files: - record_revision.py：per-page history 改为 JSONL（flock + append），, 去重逻辑由 revisions[0] 改为末行（正序末尾 = 最新）, - backfill_history.py：全面适配正序 JSONL，hist_data dict → list, - rebuild_recent.py：--from-history 模式改读 *.jsonl, - delete_page.py：注释更新 history/<slug>.json → .jsonl, - migrate_history_to_jsonl.py：新增一次性迁移脚本（旧 JSON 倒序 → 新 JSONL 正序）, - skills/wiki/SKILL.md：描述中 history/<page>.json → .jsonl


## [b3941cd11bb8] (2026-04-27 15:41)
**docs: README 文件树更新为 recent.jsonl，.gitignore 补充 *.pyc**

Files: docs:, - README.md：文件树中 recent.json → recent.jsonl（append-only，前端直接读取）, config:, - .gitignore：新增 *.pyc 忽略规则


## [02b93a55db15] (2026-04-27 15:40)
**skills: 新增 /commit 分组提交 skill，更新 /wiki 说明**

Files: skills:, - 新增 .claude/skills/commit/SKILL.md：/commit skill，按内容领域分组暂存并逐组输出 git commit 命令, - 更新 .claude/skills/wiki/SKILL.md：publish.sh 描述改为追加 recent.jsonl（非 recent.json）


## [054ed249c1ed] (2026-04-27 15:40)
**scripts: recent.json→jsonl 改造 + butler 并发三脚本**

Files: scripts:, - record_revision.py：recent 改为 O_APPEND 追加 recent.jsonl，附行级 diff 字段, - rebuild_recent.py：重写为独立诊断工具（从 recent.jsonl 读），支持 --from-history，不再由 publish.sh 调用, - backfill_history.py：合并目标改为 recent.jsonl（append-only）, - publish.sh：日志注释更新为 recent.jsonl, butler:, - 新增 increment_round.py：fcntl.flock 原子递增 round_counter.txt，多实例并发安全, - 新增 claim_task.py：原子领取队列任务（[ ]→[~]），支持 --focus/--instance/--stale-minutes


## [de9599c23e7f] (2026-04-27 13:52)
**config: 新增 git add 权限白名单 + PostToolUse revision hook；更新 butler 运行日志**


## [0cfe0569cc20] (2026-04-27 13:35)
**加速页面增长：新增 discover_corpus.py，修复 W1 队列盲区**

Files: Butler:, - 新增 wiki/scripts/butler/discover_corpus.py：语料频率扫描，发现未链接的高频实体, （舰船名/后缀型概念/引号型，当前发现20+候选：星环号/自然选择号/青铜时代号等）, - discover_wanted.py：无 broken links 时自动 fallback 到语料模式（两阶段发现）, - SKILL_W1：修复队列选取算法，强制全文扫描 queue.md（不限 section）；, 更新三食物源描述，明确广度优先策略警告, - queue.md：重组结构，41条未完成任务前置到 P1/P2 顶部，已完成归档至底部


## [56aae7b99104] (2026-04-27 13:21)
**根治 quality_score 污染源文件：改为 build_registry 动态计算**

Files: Scripts:, - build_registry.py：从页面内容动态计算 quality_score，不再读 frontmatter, - compute_quality.py：update_frontmatter 只写 quality 等级，不写 quality_score, - 清除 65 个 .md 文件 frontmatter 中的 quality_score 字段, Wiki:, - pages.json quality_score 保持不变（动态计算值与存储值一致）, - knowledge_latest.json K 值更新为 4288（实时计算）


## [50e433098387] (2026-04-27 13:19)
**R358→R360：丰富5页词条，score提升至69，sync补录65页revision历史**

Files: Wiki:, - 更新 关一帆（宇宙学宏观视野叙述补充，score 67→69）, - 更新 曲率驱动飞船（黑暗森林悖论描述加强，score 67→69）, - 更新 杨冬（智子真相揭示后的回溯性解读，score 67→69）, - 更新 汪淼（score 67→69）, - 更新 红岸基地（历史起点意义段落补充，score 67→69）, - sync补录：为65页词条批量补录遗漏的revision历史条目, - 更新 recent.json、knowledge_latest.json


## [09cffed226bc] (2026-04-27 13:12)
**修复统计页：新增 compute_knowledge.py，生成 knowledge_latest.json + timeline**

Files: Wiki:, - 新增 wiki/scripts/compute_knowledge.py：计算 K 值、质量分布、链接命中率, - 生成 wiki/public/data/knowledge_latest.json（K=4404，65页，命中率100%）, - 生成 wiki/public/data/knowledge_timeline.jsonl（初始快照）, - publish.sh 集成 compute_knowledge 步骤，每次发布自动更新统计数据


## [87e33a6bbfb8] (2026-04-27 13:01)
**R340→R356：批量丰富18页词条，score提升至68+，修正stale frontmatter**

Files: Wiki:, - 丰富 叶文洁（补PN叶哲泰精神描写，pn 9→10，score 66→68）, - 丰富 云天明（补老李安乐死见证段落+PN，pn 9→10，score 66→68）, - 丰富 危机纪元（补反人类罪法律变革PN，pn 9→10，score 66→68）, - 丰富 奥尔特星云（补阶梯飞行器截获PN，pn 9→10，score 66→68）, - 丰富 执剑人（补水滴接管时机揭示三体计划PN，pn 9→10，score 66→68）, - 修正 万有引力号、史强等stale frontmatter（实际score已达68/69）, - 批量同步：叶文洁/执剑人/黑域/红岸基地/掩体纪元等数十页score修正


## [e9422d3877b4] (2026-04-27 12:45)
**R323→R339：丰富16页词条，score全部提升至65+**

Files: Wiki:, - R328 云天明三则童话：+5 PN，score 56→67, - R329 光粒：+3 PN，score 54→67, - R330 伊文斯：+5 PN，score 55→67, - R331 幽灵倒计时：+4 PN，score 55→67, - R332 掩体纪元：+2 PN，score 62→68, - R333 水滴探测器：+2 PN，score 62→66, - R334 猜疑链：+2 PN，score 62→68


## [2f09a0411738] (2026-04-27 12:13)
**R320→R322：丰富3页词条（费米悖论/宇宙闪烁/引力波广播），score全部提升至68**

Files: Wiki:, - 更新 费米悖论：补入5条PN引文（2-22-032等），score 56→68, - 更新 宇宙闪烁：补入5条PN引文（1-10-002等），score 56→68, - 更新 引力波广播：补入5条PN引文（2-51-062等），score 56→68


## [f3b4ca6dbc3e] (2026-04-27 12:09)
**R306→R320：丰富12页词条，score提升至65+，补充原文引用**

Files: Wiki:, - 更新 丁仪、三体星系、三体舰队、光速飞船、关一帆、四维碎块、宇宙社会学、审判日号、掩体计划、曲率驱动飞船、艾AA、逃亡主义 等词条, - 各页 quality_score 从57-58提升至65-67, - 补充大量原文章节引用（如 1-05-084, 1-06-001, 3-22-013 等）, - 三体舰队词条重构节标题层级, - Butler R306→R320 轮次日志


## [01347e836943] (2026-04-27 11:41)
**R290→R305：丰富16页词条，score提升至65+**

Files: Wiki:, - enrich 三体文明/汪淼/云天明/史强/古筝行动/杨冬/地球三体组织/面壁计划/黑暗森林威慑/威慑纪元/末日战役/程心/章北海/蓝色空间号/面壁者/危机纪元, - 各页新增4+内联PN引文，score从57-60提升至65-67, - 重建 pages.json（202页）


## [15676daa69d7] (2026-04-27 11:15)
**R273→R289：丰富11页词条，提升score至65+**

Files: Wiki:, - 丰富 执剑人（score 62→65，内联PN×2）, - 丰富 叶文洁（score 61→65，内联PN×2）, - 丰富 二向箔（score 60→65，blockquote×2）, - 更新 pages.json / recent.json / revision历史, - 更新 Butler actions.jsonl / round_counter


## [98ce788f685a] (2026-04-27 10:45)
**R255→R272：W5第8次反思，丰富11页词条，score提升**

Files: Wiki:, - W5 R261反思：新增QR-004回退检测规则, - 维德、智子、星环集团、归零者、阶梯计划：score 64→66, - 歌者、破壁人：score 62→66, - 宇宙时间线：score 62→66（新增内联PN大低谷、执剑人）, - 万有引力号：score 63→65（新增PN恒星际追击）, - 水滴探测器：score 61→65（新增PN外形哲学感、命名象征）, - 更新 pages.json 注册表与 recent.json


## [c869c65363be] (2026-04-27 09:36)
**R239→R254：B5批量修正16页score，丰富8页词条内容**

Files: Wiki:, - B5分数修正(frontmatter低估)：威慑纪元→61, 三体星系→60, 光粒→65, 罗辑→62, - B5分数修正：歌者→61, 破壁人→61, 黑暗森林打击→61, 幽灵倒计时→61, - B5分数修正：宇宙社会学→61, 汪淼→61, 水滴探测器→61, 猜疑链→61, 科学边界→63, - B5分数修正：归零者→63, 章北海→61, - enrich内容：低熵体H2(歌者), 罗辑破壁人案例H2(破壁人), 射手农场主H2(科学边界), - enrich内容：田园时代H2(归零者), 十二行星(三体星系), 引文补充各页, Butler:


## [1a973c00cbb1] (2026-04-27 09:27)
**重构 docs/：改用符号链接，更新 butler 日志及2页内容**

Files: docs/:, - 删除直接复制的 css/main.css、所有 js/*.js、pages/*.md、pages.json, 等文件, - 新增 css/js/pages/wiki 符号链接，指向 wiki/public/, 对应目录（避免双份文件）, wiki/logs/butler/:, - 更新 actions.jsonl（新增操作记录）, - 更新 round_counter.txt（轮次编号同步）


## [42d22cbd92c0] (2026-04-27 09:22)
**R222→R238：A6补全tags 5页，丰富9页词条，W5第7次反思**

Files: Wiki:, - A6 fix-tags: 威慑纪元、黑暗森林打击、地球三体组织、曲率驱动飞船、黑暗森林威慑, - enrich: 黑域(+人性考量H2)、面壁计划(+引文修正面壁者名单)、掩体纪元(+掩体社会H2), - enrich: 奥尔特星云、丁仪(basic→featured)、冬眠技术、程心、红岸基地(+发射系统H2)、掩体计划, Butler:, - W5 第7次反思：QR-003禁令(rebuild_recent破坏性操作)，SKILL_W8批准引入, - recent.json 从git恢复（被rebuild_recent误删249条目）


## [db3a16c17541] (2026-04-27 09:03)
**R215→R221：A6修复5页tags，伊文斯+歌者丰富，revision流程修复**

Files: Wiki:, - A6 fix-tags: 伊文斯(54→56), 歌者(52→54), 水滴探测器(53→55), 猜疑链(53→55), 艾AA(55→57), - enrich: 伊文斯新增(1-28-010)非洲隐居引文, - 修复: 补调record_revision.py(W2强制步骤)，禁止rebuild_recent破坏多版本历史, Butler:, - R215→R221，round_counter=221, - H10扫描：剩余5页tags<4（威慑纪元,黑暗森林打击,地球三体组织,曲率驱动飞船,黑暗森林威慑）, - D1：无新wanted页（所有wikilink已解析）


## [8f4769b48046] (2026-04-27 08:56)
**R205→R216：修复recent自动更新、butler队列空fallback、W5 Dream机制，新增skill规范**

Files: Wiki:, - 修复 recent.json 不自动更新（W2记账加 record_revision.py，publish.sh检测逻辑）, - 补录7个缺history记录的页面（猜疑链/面壁计划/广播纪元等）, - 修复 empty_fallback：P2空时主动discover，原文corpus扫描，按文件大小选enrich候选, - 新增 W5 Dream Round：每3次W5触发，从reflect日志归纳新原子动作候选, - W5 加入跨项目借鉴检查（E类），每轮反思比对shiji-kb skills, Skills:, - W2 记账节加 record_revision.py（页面写入后立即更新recent）


## [fed72ade07d5] (2026-04-27 08:41)
**R188→R204：丰富14页，W5第6次反思，B5批量修正47页score，所有非章节页featured≥50分**

Files: Wiki:, - 丰富 关一帆(51→60)、四维碎块(51→62)、宇宙闪烁(51→59)、技术爆炸(51→59), - 丰富 光速飞船(52→61)、史强(52→61), - W5 R203反思：0 fail，100% featured，Dream Round#2提案premium层级/B5/A6, - B5 audit-score-batch：批量修正47页frontmatter quality_score偏差, - 重建 pages.json 注册表


## [e0fe4d0b439a] (2026-04-27 05:12)
**Butler R58-R68：词条质量整轮，新增古筝行动，H-P2全清**

Files: 词条新增:, - 新增 古筝行动（飞刃截舰事件，4条PN引文，standard）, 词条补PN / 质量升级:, - 史强：补3条PN（1-05-120/049/062），standard, - 威慑纪元：内联引文→PN+补2条，standard, - 危机纪元：内联引文→PN+补大低谷章节，standard, - 光速飞船：3条内联引文→正式PN，standard, - 三体星系：删内联引文+补2条PN，basic→standard


## [98af1a93f153] (2026-04-27 04:33)
**新增项目 README**

Files: README.md（新增）:, - 项目概览：词条数、章节数、PN 系统、质量分级说明, - 功能介绍：百科词条、原文章节、PN 精确引用、修订历史, - 本地运行指南（wiki-daemon.sh，端口 1453）, - 目录结构说明


## [f937d8b3a6e8] (2026-04-27 04:33)
**更新 Butler 运行日志与 recent.json**

Files: wiki/logs/butler:, - round_counter.txt：轮次更新至 35, - actions.jsonl：追加 R35 阶梯计划创建记录, wiki/public/recent.json:, - 同步本轮修订记录（阶梯计划新增、各词条质量更新等）


## [ceb7a78eebff] (2026-04-27 04:32)
**更新修订历史：追加 Butler 本轮编辑记录**

Files: wiki/public/history（160个文件）:, - 158个章节与词条页面追加新修订条目（质量字段更新、内容丰富等操作）, - 新增 申玉菲.json、阶梯计划.json（两个新页面的首条修订记录）, - 修订内容含完整页面快照、content_hash、size_before/after


## [b2936b0f862d] (2026-04-27 04:30)
**新增页面 CRUD 脚本，完善发布与历史记录流程**

Files: wiki/scripts（新增）:, - add_page.py：新建页面并自动写入修订历史，防止 slug 重复, - edit_page.py：编辑页面并记录修订，含 frontmatter 保护铁律, - delete_page.py：软删除页面（改为 deleted stub 或 redirect，永不物理删除）, wiki/scripts（更新）:, - publish.sh：修订检测覆盖已暂存/未暂存/未跟踪三种情况, - backfill_history.py：大幅扩充回填逻辑, - butler/record_action.py：小调整


## [34c9b423467d] (2026-04-27 04:29)
**更新 Butler/Wiki skill：引入三队列、质量分重算、周期调度优化**

Files: .claude/skills/butler/SKILL.md:, - 描述更新为三队列系统（content/housekeeping）, - 启动流程扩展为十步，新增 housekeeping_queue 读取, - 周期调度细化：round%11 discover+housekeeping-scan，%17 /wiki，%29 W5 反思, .claude/skills/wiki/SKILL.md:, - Step 0 新增 compute_quality.py 重算页面质量分, - Step 1 同步时同步写入修订历史（history/ + recent.json）, skills/SKILL_W0_Butler总则.md:


## [3e5b7b6dd8d5] (2026-04-27 04:22)
**Butler R30-R34：3新页+内务修复+W5反思应用**

Files: Wiki:, - 新增 申玉菲（三体I，女海明威，停下来试试，三体游戏玩家）, - 更新 二向箔（basic→standard，补物理机制/歌者视角/6条PN）, - 更新 面壁者（修复非标准引用→4条正规PN）, - 更新 罗辑（补6条PN引用：选定/面壁/威慑/执剑）, Butler:, - R30 H3：面壁者Q4修复（非标引用→规范PN）, - R31 A3：二向箔enrich-quality basic→standard


## [1d499fd5d70e] (2026-04-27 04:15)
**Butler R18-R29：新增12页+W5反思+三队列完善**

Files: Wiki:, - 新增 宇宙闪烁（三体I，3K背景辐射莫尔斯倒计时）, - 新增 幽灵倒计时（三体I，1200小时只对汪淼有效）, - 新增 黑域（三体III，低光速宇宙安全声明，上帝工程）, - 新增 冬眠技术（三体II/III，体外生命维持系统）, - 新增 科学边界（三体I，ETO外围掩护组织）, - 新增 光粒（三体II/III，相对论质量武器，摧毁三体星系）, - 新增 掩体计划（三体III，4大巨行星50座太空城）


## [74085ee7beae] (2026-04-27 03:51)
**新增 Butler 运行日志与项目配置文件**

Files: .gitignore:, - 忽略 wiki/logs/wiki-server.log, wiki/.claude/settings.json（新增）:, - wiki 子目录的 Claude Code 本地配置, wiki/logs/butler（新增/更新）:, - housekeeping_queue.md：内务任务队列, - quality_rules.md：质量规则快照, - skill_borrow_watchlist.md：跨项目借鉴观察列表


## [9d0b89bbfe7a] (2026-04-27 03:50)
**重构前端渲染逻辑，新增质量徽章与原文跳转标签**

Files: wiki/public/css/main.css:, - 新增首页单列布局（body.is-home）, - 新增文章标题行内 src-tab / orig-tab 样式（原文/来源跳转标签）, - 新增 quality badge 样式（stub/basic/standard/featured 颜色区分）, - 新增多处布局与响应式细节, wiki/public/js/renderer.js:, - 重构首页词条卡片排序：改用 quality/quality_score 字段排序，stub 不上首页, - 重构章节目录：改用 renderBookCard 函数


## [a3533621a87c] (2026-04-27 03:49)
**为23个词条页面写入 quality 等级字段**

Files: wiki/public/pages（23个词条）:, - 新增 quality、quality_score frontmatter 字段（compute_quality.py 计算产出）, - 涉及人物：罗辑、程心、云天明、汪淼、章北海、史强、叶文洁、执剑人、面壁者, - 涉及概念：黑暗森林法则、二向箔、智子、水滴探测器、费米悖论、宇宙社会学等, - 涉及组织/地点：地球三体组织、红岸基地、三体星系、三体文明、太阳系, - 移除旧的 featured: true 标记，统一改用 quality 字段


## [d6475c4ada8b] (2026-04-27 03:49)
**新增修订历史、质量评估、语料导入等脚本工具链**

Files: wiki/scripts（新增）:, - record_revision.py：写入 history/<page>.json 和 recent.json 修订记录, - backfill_history.py：从 git log 回填历史修订记录, - compute_quality.py：计算页面质量等级（stub/basic/standard/featured）并写回 frontmatter, - import_corpus.py：从语料 UTF-8 文本导入章节页面, - rebuild_recent.py：重建 recent.json 全局修订日志, - wikify_chapters.py：为章节页面实体首次出现处添加 wikilink, wiki/scripts（更新）:


## [a5c516f08def] (2026-04-27 03:48)
**扩充 Butler skill 文档体系：新增质量标准、反思与内务 skill**

Files: .claude/skills/butler/SKILL.md:, - 更新语料路径为 corpus/utf8/（UTF-8 已标注 PN）, - 新增启动强制检查：round mod 29 触发 W5 反思, - 描述补充每29轮 W5 反思机制, skills/SKILL_W0_Butler总则.md:, - 更新总则，补充 W5/W10 轮次触发规则, skills/SKILL_W1_Butler探索与队列.md:, - 更新探索与队列逻辑


## [dba0a2f1c71f] (2026-04-27 03:29)
**Butler R1-R16：新增16个核心词条，页面总数160**

Files: Wiki:, - 新增 汪淼（三体I主角，纳米材料教授，幽灵倒计时经历）, - 新增 面壁者（四名面壁者制度，罗辑唯一成功者）, - 新增 水滴探测器（强互作用力终极武器，摧毁人类舰队）, - 新增 三体星系（半人马座α三星，乱纪元/恒纪元混沌轨道）, - 新增 地球三体组织（ETO：叶文洁创立，降临/拯救/幸存三派）, - 新增 执剑人（罗辑守剑54年，程心15分钟失守）, - 新增 宇宙社会学（两条公理+猜疑链+技术爆炸→黑暗森林）


## [1523f710de35] (2026-04-27 03:10)
**新增三体全三册原文 Wiki 页面及 PN 引用插件**

Files: wiki/public/pages:, - 新增三体I全37章节页面（疯狂年代→后记）, - 新增三体II（黑暗森林）序章及上中下部共50个章节页面, - 新增三体III（死神永生）前言、序、纪年对照表及六部共47个章节页面, - 更新 pages.json 注册表（新增约137个页面条目）, wiki/public/plugins/pn-citation:, - 新增 pn-citation 插件（段落级精确引用，支持 [^PN:I-01-p3] 格式）, - 更新 plugins.json 注册 pn-citation 插件


## [94aea36c0cdf] (2026-04-27 03:04)
**重构 butler skill：精简启动器 + 建立 skills/ 文档体系**

Files: 结构：, - .claude/skills/butler/SKILL.md 精简为启动器（60行），引用 skills/ 详细文档, - 新增 skills/SKILL_W0_Butler总则.md（角色/不变量/闭环/暂停条件）, - 新增 skills/SKILL_W1_Butler探索与队列.md（两源/三级队列/trail-explore配比）, - 新增 skills/SKILL_W2_Butler原子行动.md（8种动作：create/enrich/stub/fix等）, 安装：, - 复制启动器到 ~/.claude/skills/butler/SKILL.md，/butler 命令现可被全局识别, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [dc0aca802594] (2026-04-27 02:59)
**注册插件列表并统一服务端口为 1453**

Files: wiki/public:, - 更新 plugins.json，注册五个插件（footnote、math、semantic-block、backlinks、semantic-query）, - 更新 pages.json 生成时间戳, wiki/scripts:, - wiki.sh、wiki-daemon.sh 默认端口统一改为 1453


## [bcc6b19c805d] (2026-04-27 02:57)
**新增插件系统及服务启动脚本，默认端口改为 1453**

Files: wiki/plugins:, - 新增 backlinks 插件（反向链接，自动扫描页面引用）, - 新增 footnote 插件（脚注支持，含 markdown-it-footnote）, - 新增 math 插件（数学公式渲染）, - 新增 semantic-block 插件（语义块标注与展示）, - 新增 semantic-query 插件（语义查询 UI）, wiki/server:, - serve.js 默认端口改为 1453（君士坦丁堡陷落年，三体游戏第一关）


## [6f8451e318fd] (2026-04-27 02:46)
**新增 butler skill 及语料工具链**

Files: Butler:, - 新增 .claude/skills/butler/SKILL.md（永续 loop：选任务→读语料→写页面→记账，每17轮发布）, - 新增 wiki/logs/butler/queue.md（初始任务队列，P1/P2/P3 分级）, - 新增 wiki/logs/butler/round_counter.txt + actions.jsonl, 脚本:, - 新增 corpus_search.py（从三体三部曲 GB18030 原文检索段落）, - 新增 discover_wanted.py（扫描 wikilink 找出 wanted pages）, - 新增 record_action.py（写入 actions.jsonl 留痕）


## [34c3df6254de] (2026-04-27 02:39)
**建立三体 Wiki 发布流程与 Claude 配置**

Files: .claude/:, - 新增 settings.json（git 权限限制）, - 新增 skills/wiki/SKILL.md（/wiki 一键发布 skill）, 项目:, - 新增 CLAUDE.md（工作规范、页面格式说明）, 前端:, - 修正 renderer.js 类型标签和首页渲染（三体主题）, - 修正 special.js 标题为"三体 Wiki"


---
# 红楼梦 (honglou)
---

共 130 条架构相关提交

## [b065f7d1c882] (2026-05-12 18:40)
**docs: 补充段落拆分/破折号修复全过程总结 + 批处理脚本**

Files: Docs:, - 新增 段落拆分全过程总结.md（完整过程文档）, - 新增 破折号修复过程总结.md（五种模式分类/决策树）, - 更新 破折号段落修复记录.md（补充最新修复记录）, - 新增 scripts/fix_hkp31_batch.py（破折号批处理修复脚本）


## [382bdd152c67] (2026-05-12 18:38)
**butler: 补充 recent 日志文件(36-38轮)**


## [27e74bd06be5] (2026-05-12 18:37)
**butler: 更新 recent 跟踪日志 + 清理旧备份**

Files: Butler:, - 更新 recent.diff.jsonl（新增79条变更记录）, - 更新 recent.lite.jsonl（同步增量）, - 删除 recent.jsonl.bak（旧备份清理）


## [643246b02575] (2026-05-12 18:36)
**wiki: 全库标点规范化(——→，/：等) + registry重建**

Files: Wiki:, - 1308页标点规范化：破折号(——)统一替换为逗号/冒号等句读符号，使行文更流畅, - 63条历史记录(.jsonl)同步更新, - 重建backlinks.json + wanted_pages.json + pages.lite.json


## [63252f74d7f7] (2026-05-12 14:31)
**wiki: 新建氆氇/猞猁狲两页(服饰织物) + registry重建 + butler维护**

Files: Wiki:, - 新增 氆氇（藏地羊毛织物，第105回抄家清单）, - 新增 猞猁狲（猞猁皮裘，第53回贾珍披猞猁狲大裘）, - registry重建 + knowledge快照更新


## [b33c2e576282] (2026-05-09 18:13)
**skill: 质量体系升级为五级阶梯(stub→premium) + 类型特化标准**

Files: skills:, - enrich: 从三档(stub/basic/standard)扩展为五级(stub→premium)，新增featured/premium升级路径, - W3质量标准: 大重构——五级阶梯总表+类型特化要求(9类型)+Q-check清单+评分细则+Wikipedia对照


## [9e6776824e42] (2026-05-09 03:05)
**wiki: R1752→1768 新建4页(人物/概念) + alias-fix×5 + lint-fix×2 + H20(18条)**

Files: 新建:, - 四姐儿（人物，贾府旁支）, - 蜜青果（概念，太虚幻境仙果）, - 玫瑰清露（概念，清饮）, - 凤求鸾（概念，书中书）, 别名修复:, - 怡红夜宴→怡红院群芳开夜宴, - 湘云醉卧→湘云醉卧芍药裀


## [d1ba7518d4fa] (2026-05-09 02:43)
**wiki: R1718→1734 新建10页(故事/概念) + H20(255条) + D1+H10 + butler R1718→1734**

Files: story-pages:, - 新增 秋爽斋结海棠社（第三十七回）, - 新增 静日玉生香（第十九回）, - 新增 贾母寿终（第一百一十回）, - 新增 凤姐托村妪（第一百一十三回）, - 新增 宁府夜宴异兆（第七十五回）, - 新增 得通灵幻境悟仙缘（第一百一十六回）, concept-pages:


## [fa2c73ff28fe] (2026-05-09 02:27)
**wiki: R1701→1717 新建14个故事页 + H20 wikilink(516条) + W5反思 + butler R1701→1717**

Files: story-pages:, - 新增 制灯谜、宝玉中邪、宝玉神游太虚幻境、宝玉祭晴雯、宝玉诉肺腑, - 新增 栊翠庵品茶、汝窑、甄士隐梦幻识通灵、芦雪广联诗、葫芦案, - 新增 贾母散余资、贾瑞照风月鉴、香菱被虐、鸳鸯抗婚, H20 wikilink:, - 增量补齐516条 wikilink 至20页（林黛玉/薛宝钗/王熙凤/秦可卿等）, W5反思:, - R1711 强制反思：100% accept率，enrich-quality暂停，D1候选池枯竭


## [8a6cb4b4dc3d] (2026-05-09 01:54)
**wiki: R1698→1700 enrich-dash-fix×7页 + create×1 + butler R1698→1700**

Files: 破折号修复:, - 婚礼葬礼/饮酒/送礼与走后门/诗谶/吵架与骂人/谣言与流言/攒钱与典当, - 替换不当破折号为规范标点，拆分叙事功能巨型段落, 新建:, - 查抄宁国府（105回事件）


## [f7d94cf8cc0b] (2026-05-07 08:43)
**wiki: R1671→1681 enrich-quality×22页叙事功能 + D1+H10 + H20 wikilink(354条) + W5反思 + butler R1671→1683**

Files: 叙事功能-enrich:, - 新增 一僧一道/世袭/丫头/世交/芙蓉女儿诔/红楼梦十二支曲, - 新增 金陵十二钗判词/金玉良缘/柳絮词/芦雪广联句, - 新增 大观园题咏/凹晶馆联句/贾府的辈分/女儿悲, - 新增 亩_(概念)/打坐/桃花行/送礼与走后门, - 新增 偈语/螃蟹咏 等共22页, 周期任务:, - R1672 D1 discover + H10 scan


## [005697cc5759] (2026-05-07 08:18)
**wiki: R1658→1665 enrich-quality×10页叙事功能 + D1+H10 + H20 wikilink(674条) + H17 + butler R1658→1665**

Files: 集中 enrich-quality:, - 新增 ##叙事功能：佛道、努嘴、梧桐、卷棚、天命、时文、姑子、差役、香菱咏月诗、凤姐平儿（共10页）, 周期任务:, - D1 discover + H10 housekeeping-scan, - H20 wikilink-pass（--since HEAD，674条新增链接覆盖22页）, - H17 coverage-scan（2860页）, Butler:, - R1658→1665，round_counter更新


## [7aeb87e3cfd9] (2026-05-07 07:59)
**wiki: R1637→1649 enrich-quality×18页叙事功能 + H20 wikilink(234条) + D1+H10 + butler R1637→1649**

Files: Wiki:, - enrich-quality×16页叙事功能: 丫鬟竞争/花墙/生病与医药/装神弄鬼/书信/哽咽/长生殿/妙玉之谜/五经/司法腐败/围棋/香事/九卿/平儿地位/元春之死/贾府收入/一代不如一代/香菱薄命（R1637/R1641-R1648）, - H20 wikilink 增量补齐: 10页+234条新链接（R1638）, - D1 discover + H10 housekeeping-scan（R1639）, - /wiki publish R1649


## [9fc78187364d] (2026-05-07 07:42)
**wiki: R1626→1632 enrich-quality×10页叙事功能 + H17 coverage-scan + butler R1626→1632**

Files: 叙事功能深化（10页）:, - 概念页: 潇湘妃子/悼红轩/可卿身世/抄检动机/尤氏姐妹/珍蓉聚麀/一从二令三人木/丫鬟被撵/十二钗排序/九省统制


## [4ba23dbb17d8] (2026-05-07 07:24)
**wiki: R1600→1614 enrich-quality×18页叙事功能 + H20 wikilink(421条) + D1+H10+H18 + butler R1600→1614**

Files: 叙事功能深化:, - 新增 第二回回前诗/宝琴·西江月/端阳佳节/金蝉脱壳/秦可卿遗言/红楼预言, - 新增 梦幻/说书/小旦/理妆/回廊/夹道/宝玉·蘅芷清芬/瘦金体, - 新增 兰台寺大夫/茶具/黛玉·唐多令/秋窗风雨夕/咏白海棠/贾宝玉·怡红海棠诗, - 补充 桃叶渡怀古/贾母·荔枝灯谜/宁国府书房对联/青冢怀古, 周期任务:, - D1+H10: 池枯竭(单字噪声为主), - H18: stub-triage(6页<500B, 3个redirect+3个list)


## [f917b1a9e163] (2026-05-07 07:07)
**wiki: R1591→1598 enrich-quality×10页叙事功能 + H17 + W5反思 + D1+H10 + butler R1591→1598**

Files: 叙事功能深化:, - 晚韶华/红楼梦引子 — 判曲收束与引子定调, - 杏帘在望/娇杏赞 — 代作叙事与反讽对位, - 世难容/虞姬·五美吟 — 性格宿命与咏史自况, - 中山狼/宝玉·怡红快绿 — 典故压缩与居所预言, - 宁荣二府/还泪 — 二元空间与因果引擎, 周期任务:, - H17 coverage-scan 10章回 — 0断链


## [e6a66a3019e0] (2026-05-07 06:56)
**wiki: R1589→1590 enrich-quality×4页 叙事功能 + butler R1589→1590**

Files: 叙事功能新增:, - 富贵闲人/春恨秋悲皆自惹/戏曲/绛洞花主, 批次: R1589→1590 · butler R1589→1590


## [732107387ec2] (2026-05-07 06:54)
**wiki: R1581→1588 enrich-quality×16页 + D1+H10 + H20 wikilink + butler R1581→1588**

Files: 叙事功能新增(16页):, - 十二支曲判词(4): 喜冤家/好事终/元春判词/秦可卿判词, - 概念(4): 木石前盟/诗谶/风月/孽海情天对联, - 诗(4): 紫菱洲歌/广陵怀古/海棠诗/宝玉辞世歌, - 器物(2): 通灵宝玉/金簪, - 对联(1): 孽海情天对联, - 事件(1): 湘云入社, 周期任务:


## [dd8b5bdfe957] (2026-05-07 06:45)
**wiki: R1575→1580 enrich-quality×12页 叙事功能 + butler R1575→1580**

Files: 叙事功能:, - 十二支曲(5): 乐中悲/喜冤家/好事终/惯养娇生笑你痴/惜春判词, - 螃蟹咏(3): 黛玉/宝钗/宝玉·螃蟹咏, - 红梅花(2): 薛宝琴/李纹·赋得红梅花, - 咏白海棠(2): 探春·咏白海棠/秦可卿房内对联, - 其他(8): 紫菱洲歌/木石前盟/湘云酒令/宝钗·临江仙/淮阴怀古/梅花观怀古/紫鹃试宝玉/探春·南柯子, - 更新(3): 宝钗借扇机带双敲/宝玉访袭人家/司马相如, 批次: R1575→1580 · butler R1578→1580


## [82f4e2d3692c] (2026-05-07 06:23)
**wiki: R1548→1563 enrich-quality×28 + H17 + H20 + D1+H10 发布**

Files: A2 enrich:, - R1548 惜春·海光灯谜/飞鸟各投林, - R1549 探春·万象争辉/绿珠·五美吟, - R1550 宝玉·咏白海棠/聪明累, - R1552 黛玉·红香圃酒令/马嵬怀古, - R1553 麦_(植物)/琵琶记, - R1555 虚花悟/宝玉编香芋故事, - R1556 湘云判词/探春判词


## [7bcadbab5798] (2026-05-07 06:05)
**wiki: R1544→1547 enrich-quality×6 + 发布**

Files: 叙事功能深化:, - 十二支曲（概念·判词抒情复调）, - 薇_(植物)（植物·龄官画蔷字形叙事）, - 跛足道人（人物·入世点化三功能）, - 李纨判词（判词·以圆满写空虚）, - 姬妾（概念·结构性身份叙事）, - 满纸荒唐言（诗·作者签名与自反性）, 总计: +649/−278, 6页新增叙事功能分析


## [90beec3778d6] (2026-05-07 05:51)
**wiki: A2 enrich-quality 16页(姻缘/檀/虎/石头城/袭人判词/巧姐判词/十二花容/惜春·文章造化/探春灯谜/香菱判词/终身误/浮生着甚苦奔忙/钟山怀古/黛玉·咏白海棠/贾环灯谜/荇)+H20+H17+H10+D1 + butler R1514→1530**

Files: Enrich-quality:, - 新增 姻缘 — 语义战场分析（金玉vs木石）, - 新增 檀_(植物) — 富贵等级的物化标尺, - 新增 虎_(动物) — 道德危险程度标尺, - 新增 石头城 — 空间与叙事的双重入口, - 新增 袭人判词 — 命运预告与人物反讽, - 新增 巧姐判词 — 金陵十二钗判词体系中的异类, - 新增 佚名·十二花容色最新不知谁是惜花人 — 回目序曲与谶语前置


## [735d18c5718b] (2026-05-07 03:50)
**wiki: A2 enrich 14页(惠泉酒/自行人/经炀帝行宫/玻璃炕屏/桓温/八珍益母丸/疗妒汤/红麝串/酸笋鸡皮汤/长恨歌/烟霞闲骨格/赵亦华/张如圭/许由)+H20 + butler R1395→1411**

Files: enrich-quality:, - 惠泉酒 文化意蕴，凤姐世故与湘云天真分野, - 自行人 叙事功能，薛蟠带物见童心, - 经炀帝行宫 文学典故，诗谶手法与大观园预言, - 玻璃炕屏 叙事功能，刘姥姥一进荣国府的道具, - 桓温 历史谱系，正邪两赋大恶者名单, - 八珍益母丸 叙事功能，黛玉宝钗药方对照, - 疗妒汤 叙事功能，王一贴诨话与人性洞察


## [801e52452f58] (2026-05-07 03:42)
**wiki: A2 enrich 14页(贾芝/巡抚/梨花/散花寺/洛神/省亲别墅/茶具/宿孽/缮国公/馒头庵/王嬷嬷/梦幻/养生堂/斗草)+W5+H20 + butler R1378→1394**

Files: enrich-quality:, - 贾芝 族谱位置分析，草字头辈边缘人物深化, - 巡抚 叙事功能，吴巡抚拜会贾政的政治意涵, - 梨花 文学意象，诗境双重功能分析, - 散花寺 叙事意义，凤姐求签的转折隐喻, - 洛神 叙事功能，神话系统的多层运用, - 省亲别墅 叙事意义，牌坊的空间对仗, - 茶具 妙玉论器，成窑/瓠瓟斝等器物叙事


## [5b4f94940a82] (2026-05-07 03:32)
**wiki: A2 enrich 14页(痴情司/春感司/一从二令三人木/万艳同杯/世事洞明皆学问/丁香/上头/义忠亲王老千岁/中庸/东方朔/严老爷/九省统制/他年葬侬知是谁/五经)+W5+H20+D1 + butler R1361→1377**

Files: enrich-quality:, - 痴情司 太虚幻境司署序位深化, - 春感司 四季情感体系深化, - 一从二令三人木 判词解谜之争, - 万艳同杯 谐音对仗深化, - 世事洞明皆学问 叙事功能分析, - 丁香 诗词意象深化, - 上头 婚俗文化深化


## [bdd87670c09e] (2026-05-07 03:22)
**wiki: A2 enrich 14页(金陵/蚩尤/凤冠霞帔/灌愁海/靶镜/围棋/良儿/张若锦/赵天梁/赵天栋/共工/孽海情天/秦显家的/结怨司)+H20×2+D1 + butler R1344→1360**

Files: Wiki:, - 更新 金陵（叙事功能，+1273B）, - 更新 蚩尤（历史谱系，+1249B）, - 更新 凤冠霞帔（判词意象，+1188B）, - 更新 灌愁海（神话地理，+1133B）, - 更新 靶镜（日常之镜，+872B）, - 更新 围棋（闲笔之趣，+881B）, - 更新 良儿（叙事影射，+1012B）


## [6b281255c672] (2026-05-07 03:16)
**wiki: A2 enrich 12页(青苔赋/宿慧/爬灰/春宫/太平县/花墙/大红箭袖/离恨天/遣香洞/千红一窟/嫦娥/春恨秋悲皆自惹)+W5+H20+D1 + butler R1327→1343**

Files: Wiki:, - 更新 青苔赋（文学典故，+910B）, - 更新 宿慧（叙事功能，+985B）, - 更新 爬灰（叙事功能于焦大醉骂，+1033B）, - 更新 春宫（叙事线索至抄检大观园，+1042B）, - 更新 太平县（地名寓意反讽，+975B）, - 更新 花墙（空间叙事于荣国府，+997B）, - 更新 大红箭袖（服饰寓意，+838B）


## [2e7a97834a0f] (2026-05-07 03:09)
**wiki: A2 enrich 12页(茗碗/题邸间壁/面茶/衍圣公/偕鸾/小霞/小鹊/蝉姐儿/讪笑/贾蘅/锦乡侯/阴阳司) + butler R1309→1326**

Files: Wiki:, - 更新 茗碗（陈设美学，+1012B）, - 更新 题邸间壁（射覆手法，+1086B）, - 更新 面茶（日常叙事，+997B）, - 更新 衍圣公（叙事功能，+1082B）, - 更新 偕鸾、小霞、小鹊、蝉姐儿、讪笑、贾蘅、锦乡侯、阴阳司（A2 enrich，各+700~1000B）


## [27a10cbcb19f] (2026-05-07 02:34)
**wiki: A2 enrich 8页(三生石/凹晶溪馆/葫芦/黛玉剪香囊/大荒山/灵河/花溆/插屏)+W5反思 + butler R1245→1256**

Files: Wiki:, - enrich 三生石(+1076B)增补三生典故与木石前盟, - enrich 凹晶溪馆(+1013B)增补凸凹相形与寒塘鹤影, - enrich 葫芦(+1112B)增补葫芦提双关与庙喻, - enrich 黛玉剪香囊(+1577B)增补香囊荷包之辨与珍重之情, - enrich 大荒山(+830B)增补无稽青埂与神话框架, - enrich 灵河(+1236B)增补灵河因缘与佛家彼岸, - enrich 花溆(+1001B)增补蓼汀删改与省亲深意


## [6de90c9acc16] (2026-05-07 02:28)
**wiki: A2 enrich 14页(桂花糕/奶油卷酥/燕窝粥/活络丹/客中行/虾丸鸡皮汤/杏林春燕/风月/酱萝卜炸儿/酒酿清蒸鸭子/黍(植物)/缠丝白玛瑙碟/胭脂鹅脯/击鼓传花)+H20+H10+D1 + butler R1226→1239**

Files: Wiki:, - enrich 黍(植物)(+946B)增补螃蟹咏禾黍与黍离典, - enrich 缠丝白玛瑙碟(+968B)增补荔枝佳话与红白配色, - enrich 桂花糖蒸新栗粉糕(+958B)增补秋令风物与湘云友情, - enrich 奶油松瓤卷酥(+1062B)增补清宫名点与芳官食盒, - enrich 燕窝粥(+967B)增补金兰契互剖与燕窝之贵, - enrich 活络丹(+907B)增补刘姥姥赠药与药方体系, - enrich 客中行(+913B)增补湘云酒令与李白豪气


## [0c68ea9b9fa9] (2026-05-07 02:23)
**wiki: A2 enrich 14页(胭脂鹅脯/击鼓传花/火腿鲜笋汤/联珠帐/参汤/抹胸/盖头/梦甜香/放春山/端阳佳节/还泪/灰侍者/傅秋芳/雨村判葫芦案/风月债/花冢)+H20批量回填+H10排查 + butler R1209→1222**

Files: Wiki:, - enrich 胭脂鹅脯(+909B)增补烹饪工艺与生日筵, - enrich 击鼓传花(+1061B)增补笑话原文与中秋谶, - enrich 火腿鲜笋汤(+943B)增补病后场景与芳官吹汤, - enrich 联珠帐(+1040B)增补同昌公主典与脂批隐喻, - enrich 参汤(+792B)增补贾母临终与参之盛衰线, - enrich 抹胸(+863B)增补服饰源流与尤三姐麝月对照, - enrich 盖头(+924B)增补掉包婚俗与红盖瞒骗


## [45ac4640398a] (2026-05-07 02:17)
**wiki: A2 enrich 19页(火腿炖肘子/皮肤滥淫/还泪/灰侍者/傅秋芳/雨村判葫芦案/风月债/花冢/锦幔/桂圆汤/泥鳅/炮竹/毡条/采买女伶/拜垫/花神/绣帘/雕漆几/香盒)+D1+H10+H10排查 + butler R1197→1205**

Files: Wiki:, - enrich 火腿炖肘子(+1081B)增补烹饪背景与社交语境, - enrich 皮肤滥淫(+1249B)增补警幻训诫与淫论哲思, - enrich 还泪(+1825B)增补叙事轨迹与枉凝眉谶语, - enrich 灰侍者(+1271B)增补象征意义与迷津渡喻, - enrich 傅秋芳(+1066B)增补傅家婆子插曲与社交背景, - enrich 雨村判葫芦案(+1846B)增补门子四策与葫芦庙隐喻, - enrich 风月债(+1375B)增补红楼梦曲引子与情债体系


## [e7da9c79de1a] (2026-05-07 02:00)
**wiki: A2 enrich 11页(三十六计/叶生/吴贵媳妇/永兴节度使/木居士/定窑/雨村进京/机括/银灯/玉皇大帝/走风)+W5反思 + butler R1159→1172**

Files: Wiki:, - A2 enrich-quality 11页: 三十六计(兵法例证), 叶生(道士榜文), 吴贵媳妇(程高/脂本对照), 永兴节度使(捐官背景), 木居士(迷津渡喻), 定窑(瓷史), 雨村进京(科举行状), 机括(西洋机关), 银灯(蒋玉菡曲), 玉皇大帝(刘姥姥), 走风(PN077), - 萧统→redirect昭明太子, - R1160: W5反思(队列枯竭, featured异常), - R1173: 发布轮次, 2860页, K=107,687


## [0839bd5ff552] (2026-05-07 01:52)
**wiki: A2 enrich 12 stub页(药官/玫瑰卤子/走水/马嵬坡/昭君/抄手游廊/长生殿/郑好时/杜牧/体仁院/洪昇/赵简子)+D1+H10 + butler R1139→1155**

Files: Wiki:, - A2 enrich-quality 12页: 药官(→2073B,假凤泣虚凰), 玫瑰卤子(→1986B,饮食背景), 走水(→1529B,避讳文化), 马嵬坡(→1698B,怀古诗), 昭君(→1699B,昭君套), 抄手游廊(→1384B,建筑), 长生殿(→2077B,剧情/脂批), 郑好时(→1234B,仆妇), 杜牧(→1668B,诗句化用), 体仁院(→1071B,甄家), 洪昇(→1818B,生平), 赵简子(→1237B,中山狼), - R1141: 抓周 enrich(民俗背景), - R1155: D1+H10 housekeeping-scan(2860页, 10 stub留存)


## [aa30be67e640] (2026-05-07 01:39)
**wiki: H5新建4页(乳母/鲁智深/抓周/子系中山狼)+A2 enrich 2页+W5反思 + butler R1124→1137**

Files: H5 create-page:, - 新建 乳母（concept, 乳母制度/李嬷嬷/赵嬷嬷）, - 新建 鲁智深（person, 宝钗点戏/寄生草引出）, - 新建 抓周（ritual, 宝玉抓取脂粉钗环）, - 新建 子系中山狼，得志便猖狂（quote, 迎春判词）, A2 enrich-page:, - 痘疹娘娘：增民俗背景+多姑娘私通+脂批, - 鲁智深：增PN引文(022-005/022-006)


## [aa54d896d59f] (2026-05-07 01:32)
**wiki: H4 enrich收官+H5新建4页(贾琏偷娶尤二姐/痘疹娘娘/京营节度使/东方朔)+D1+H10+H20 + butler R1107→1122**

Files: H4 enrich:, - 收官：xxx PN参考文献替换完成（9页：一代不如一代/女儿诗/司法腐败/不裁人之谜/中庸/大学/高适/器物/钟表）, - 至此全库xxx PN清零, H5 create-page:, - 新建 贾琏偷娶尤二姐（story, 1746B）, - 新建 痘疹娘娘（concept, 1054B）, - 新建 京营节度使（organization, 1318B）, - 新建 东方朔（person, 1090B）


## [f93beede61d9] (2026-05-07 01:22)
**wiki: 8轮H4 enrich替换21页xxx PN + D1+H10 + W5反思 + butler R1088→1105**

Files: H4 enrich:, - 替换21页xxx PN占位符为已核验PN或待考证, - 性器官(12refs)/赌博(5)/薛蟠命案(4)/春药(4)/婆媳角力(4), - 民俗(3)/贾母偏心(2)/各个节日(4)/贾政贾赦(7), - 贾府收入(4)/等级歧视(4)/最老之人(3), - 50%叙述性总结标记待考证, 周期任务:, - R1100 D1 discover+H10 housekeeping-scan


## [f8257da8616b] (2026-05-07 00:55)
**wiki: 22页H4 enrich替换xxx PN + 4页新处理 + butler R1080→1088**

Files: H4 enrich:, - 替换22页xxx PN占位符为实际编号（含待考证标记）, - R1080: 贾府余财/妙玉之谜/最贵之物/丫鬟被撵, - R1082: 吵架与骂人/送礼与走后门/婚礼葬礼/贾府阴暗, - R1084: 偷盗与拐骗/茶道/书信/谣言与流言, - R1086: 贾府开销/可卿身世/偷小叔子/器物, - R1088: 宝玉归宿/丫鬟竞争/女红/贾珠之死, Butler:


## [6f9dea50df57] (2026-05-07 00:21)
**wiki: 22页批量修正 PN 占位符 + butler 日志**

Files: 批量化修复 xxx 占位 PN 编号为实际段落编号。, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [3d75922aea54] (2026-05-06 23:54)
**wiki: butler R1055→1070 idle循環 + R1056/R1067 D1+H10 + R1066 H20 + R1071发布**

Files: Butler:, - R1055-R1070: idle队列空, - R1056/R1067: D1+H10扫描(系统稳定2852页), - R1066: H20 wikilink-pass无增量, - 连续29轮idle, 队列枯竭


## [0510631967dc] (2026-05-06 23:52)
**wiki: butler R1047→1053 idle循环 + R1053 H20 + 队列清理 + R1054发布**

Files: Butler:, - R1047-R1052: idle(队列空), - R1053: H20 wikilink-pass无增量, - R1046: 队列清理, 6陈旧候选已存在, - 系统稳定: 2852页, 0 stub, 0缺desc


## [3bfc3f9b5a97] (2026-05-06 23:48)
**wiki: butler R1021→1036 idle轮 + R1023/R1034 D1+H10 + R1027 H20 + queue补4候选 + fix-description验证**

Files: Butler:, - R1021-R1036: idle轮(队列空), 含R1023/R1034 D1+H10健康扫描(系统稳定), - R1027: H20 wikilink-pass无增量, - P3队列新增4候选: 京营节度使/痘疹娘娘/仇都尉/东方朔, - H-P2 fix-description验证: 38页全部已补


## [7deb7a5dc6e7] (2026-05-06 23:43)
**wiki: 全书索引补7节 + H20 wikilink增量 + butler R1004→1019**

Files: Wiki:, - 全书索引新增章回/故事/饮食/游戏/动物/植物/列表7节，调整其他类type_any, - H20 wikilink增量：12页新增35 wikilink, - butler R1004→R1019多轮内务（D1/H10/H20/H18/W5）


## [f30793d51c38] (2026-05-06 23:20)
**wiki: 36页补quality + 4页补description + 人物索引/全书索引更新 + butler R986→1002**

Files: Wiki:, - 修复: 36页缺quality字段补standard (H10), - 修复: 4页空description (About/WantedPages/情僧录/枕霞旧友), - 更新: 人物索引查询格式修正 + 全书索引排序优化, - 更新: backlinks/pages.json/knowledge 注册表重建, - 更新: butler R986→1002 (W5反思 + H20 wikilink增量 + lint修复)


## [c155d6f5cfb0] (2026-05-06 23:13)
**fix: 提交 bulk_wikilink REG_PATH 修复 + build_registry backlinks 增强**

Files: - fix(bulk_wikilink): REG_PATH 指向 expired docs/wiki/data/pages.json → wiki/public/pages.json, - feat(build_registry): 新增 source_refs 追踪 + backlinks.json 输出, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [0dca19a6b877] (2026-05-06 23:09)
**wiki: H20 wikilink回填20252条 + 人物索引/全书索引更新 + 反向链接修复 + butler R970→985**

Files: Wiki:, - 修复 bulk_wikilink.py 的 registry 路径(过期→当前)，补齐 1890 页/20252 条失踪 wikilink, - 新建 人物索引(28分类查询/616人/8大类), - 更新 全书索引 排序方式(refs→total_refs) + 添加小节标题 + 刷新统计数据, - 修复 backlinks.json 格式以匹配现有 plugins/backlinks 插件, - 修复 偷小叔子.md YAML description 引号解析失败, - 新建 二十余个实体页(三十六计/体仁院/玫瑰卤子等), Butler:


## [744b9dfd9de8] (2026-05-06 21:24)
**wiki: W8深化10人物页(黛玉/宝钗/元春/迎春/惜春/可卿/莺儿/麝月/宝琴/岫烟/刘姥姥) + butler R901→918**

Files: W8深化:, - 新增「他人眼中的X」「作者笔法」精品节：林黛玉/薛宝钗/贾元春/贾迎春/贾惜春/秦可卿/莺儿/麝月/薛宝琴/邢岫烟/刘姥姥, Butler:, - R901→918 深化轮次，K=103,811，2830页


## [8dc235ef5b04] (2026-05-06 21:05)
**wiki: W8深化12人物页「他人眼中的X+作者笔法」+ butler R886→899**

Files: W8深化:, - 新增精品页节：史湘云/妙玉/平儿/晴雯/李纨/王夫人/紫鹃/袭人/贾探春/贾母/贾琏/香菱, Butler:, - R886→899 深化轮次，K=103,739


## [ff0e03715dca] (2026-05-06 12:50)
**wiki: 新增8词条（龙禁尉/四王/缮国公等）+ 4别名 + butler批次**


## [ab707a9184a3] (2026-05-06 05:24)
**wiki: butler R853→867 清洁轮+周期扫描**

Files: Butler:, - R853 /wiki 发布, - R854→866 清洁轮+D1+H10周期扫描, - 无页面变更, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [54c97fe39c9d] (2026-05-06 05:10)
**wiki: butler R833→852 清洁轮+周期扫描**

Files: Butler:, - R833 /wiki 发布（86页升档提交后）, - R834→847 清洁轮+D1+H10+H17周期扫描, - R848→852 清洁轮, - 无页面变更，仅butler元数据, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [4e138b9476ab] (2026-05-06 04:51)
**wiki: R818→820 批量升档86页standard→featured + R832 H20 wikilink**

Files: Butler:, - R816 /wiki 发布（butler元数据）, - R818→820 86页 standard→featured 批量升档（H2≥3, PN≥3达标）, - R821→831 清洁轮, - R832 H20 wikilink-pass 增量（3页+39链接）, 质量分布：featured 1506 / standard 1173, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [89b8cc8bfffc] (2026-05-06 04:33)
**wiki: butler R804→816 管道枯竭轮+W5+H17+H20扫描**

Files: Butler:, - R804-R811 清洁轮（所有管道枯竭）, - R806 H20 wikilink-pass（无增量）, - R812 W5 反思（管道全面枯竭，建议新方向）, - R813 清洁轮, - R814 H17 coverage-scan（120/120覆盖，12687 PN引文）, - R815 清洁轮, - R816 /wiki 发布


## [f41bfeb4aaf4] (2026-05-06 04:22)
**docs: 新增设计文档 6 篇 — butler/前端/语料结构/K-Value/PN体系/多领域适配**

Files: notes:, - butler-design.md: 通用百科自动构建系统设计, - wiki-frontend-design.md: 语义化 SPA 前端 + 自动 wikilink 算法, - corpus-structuring.md: 从语料到知识库的通用方法, - pn-system-design.md: PN 引文体系设计, - k-value-design.md: K-Value 质量评估体系设计, - multi-domain-adaptation.md: 多领域适配模式（红楼/史记/三体）


## [e19a472c5df0] (2026-05-06 04:21)
**wiki: butler R801 W7贾雨村核验 + R802 W7引文批量去噪**

Files: Butler:, - R801 W7 引文核验：贾雨村页(PN微调), - R802 W7 批量去噪：清除50条W6误判(false positive), - 轮次推进 801→803


## [9cbc8cf1bb5a] (2026-05-06 04:19)
**wiki: butler round 798→801**

Files: Butler:, - 轮次推进 798→801


## [ac4405e7b232] (2026-05-06 03:22)
**wiki: 段落拆分重构(300→200字) + 脚本工具 + 章节反思日志**

Files: 脚本重构：, - split_paragraphs.py: 重构段落拆分引擎，规则对齐 paragraph-split.md, - MAX_LEN 300→200，说话人切换强制断点, - 保留 YAML frontmatter，更清晰的错误处理, - format_long_quotes.py: 重构长引文格式化，提取 format_quote_inner(), 工具脚本：, - cleanup_indent.py — 清理缩进残留, - revert_indentation.py — 缩进逆操作


## [616bd955ed52] (2026-05-06 03:21)
**wiki: W7/fix-pn 智通 description + /why 诊断文档 + 建页建议**

Files: 页面修复：, - 智通.md: description PN (015-001)→(077-009), - 智通.jsonl: 记录 W7/fix-pn 修订历史, - recent.diff/lite.jsonl: 追加智通变更记录, 文档新增：, - wiki/doc/why.md — 系统性错误诊断指南, - 新编红楼梦词典建页建议 (.csv/.md) — 基于词典的待建页面建议


## [4f747ed9cfcb] (2026-05-06 03:20)
**wiki: butler R783→785 W5反思+W7引文核验(智通发现WRONG_PN)**

Files: 日志更新：, - actions.jsonl: R783 W5反思+R784 W7张华✅+R785 W7智通✅（发现WRONG_PN并修复）, - round_counter.txt: 782→785, - citation_issues.jsonl: 智通 WRONG_PN description已修复, - quote_cache.json: 6条规则命中, - verify_state.json: 已核验3页（傅试/张华/智通）


## [684dd029fd30] (2026-05-06 03:17)
**wiki: R779→782 butler维护+W7引文核验启动+H10扫描+K=101,316**

Files: Butler:, - R779 H17 coverage-scan：2796页无缺失实体，管道枯竭, - R780 W6 check_citations×6：0 genuine引文问题, - R781 D1+H10+W7首轮：3单字页（卦/梦/鳖）入H-P1，38空desc入H-P2, - R782 周期publish：注册表重建+知识量快照, W7:, - 引文核验流水线启动（傅试2引文L1✅）, - quote_cache(2)/verify_state(1页)初始化


## [7ac4023e46f9] (2026-05-06 03:16)
**wiki: 更新 butler 日志至 R781 + 新增 recent diff/lite 日志**

Files: butler 工作日志：, - actions.jsonl: R779 discover (H17 coverage-scan), - round_counter.txt: 778 → 781, - round_781.lock: R781 轮次锁, - schema_patterns/2026-05-06-R779.md: R779 页面图式, 引文问题：, - citation_issues.jsonl: 新增南柯子/周公/珍珠/唐多令 虚构造句, recent 日志：


## [40c6c2f771de] (2026-05-06 03:13)
**wiki: 新增 W4-W10 等 11 个技能文件 + /why 诊断技能**

Files: 技能新增：, - SKILL_W4_Butler评估与检验.md — 红旗检查、分数计算、rollback 决策, - SKILL_W6_Butler离线质检.md — 批量引文溯源验证, - SKILL_W7_引文真实性核验.md — 三层流水线增量核验, - SKILL_W8_精品页建设方法论.md — featured 精品页深化流程, - SKILL_W9_Butler页面图式反思.md — 细分类型模板积累, - SKILL_W10c_词汇链接化.md — 词汇批量链接, - SKILL_W10e_原文溯源增补.md — 补充 PN 引注


## [d233d900e2db] (2026-05-06 03:10)
**wiki: 新增 9 个脚本 + 增强构建工具（单汉字链接检测等）**

Files: 新增脚本：, - batch_split_016_120.py — 第 016-120 回批量段落拆分, - butler/build_wanted_pages.py — 待建页面列表生成, - butler/check_citations.py — 引文真实性核验, - butler/check_size_loss.py — 页面大小损失检查, - fix_orphans.py — 孤立页面修复, - knowledge_daemon.sh — 知识量守护进程, - lint_empty_wikilinks.py — 空 wikilink 检查


## [0c4da9ca5330] (2026-05-01 01:21)
**wiki: R749→764 featured-upgrade×170页+enrich-quality**

Files: Wiki:, - featured-upgrade 170页（K=100,797）, - enrich-quality 若干页


## [f389be2e2dba] (2026-05-01 00:33)
**wiki: R734→748 enrich-quality+引文截断修复+corpus_search跨段搜索**

Files: Wiki:, - fix: corpus_search.py load_chapter_paragraphs 支持续行搜索（原只搜PN前缀行漏掉跨段文本）, - fix: 鞭_(器物) 5处截断引文补全（009-007/043-010/043-011/044-004/047-014）, - fix: 批量修复289处blockquote中unclosed wikilink（缺]]导致渲染断裂）, - enrich: R734→748 多轮featured-upgrade


## [c85e4feff040] (2026-04-30 23:33)
**wiki: R720→731 enrich-quality 81页+featured-upgrade 170页 — 知识量K=100,839**

Files: R720→R722 enrich-quality:, - 81 basic→standard（所有basic耗尽）, - 上朝/下棋/湘帘/泥鳅/酒具 等81页补充原文引文blockquote, R724→R730 featured-upgrade:, - 170 standard→featured（仅frontmatter quality升级）, - featured: 160→330（翻倍）, R725 W5反思:, - 识别模式A（enrich-complete）和模式B（pivot-identified）


## [e49847d8c0c2] (2026-04-30 23:24)
**wiki: R722 enrich-quality 14页 — 知识量K=100,839**

Files: R722 enrich-quality:, - 酒器/金簪/金钗/钗环/银灯/锦幔/镇国公/靠背/香橼/香盒/马匹/驮轿/鲛绡/鳖 basic→standard, - basic池耗尽（basic仅剩目录页），pipeline转向下一阶段, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [4653d31272c8] (2026-04-30 23:21)
**wiki: R671→722 create-page 89页+enrich-quality+知识量K=100,721**

Files: 新增:, - 89个新页面（器物/植物/人物/概念等多类）, 质量:, - 标准2496页，总页2793，知识量突破10万, - basic仅15页，覆盖质量达99.4%


## [fc97773f9692] (2026-04-30 22:21)
**wiki: R660→670 create-page 15页+enrich-quality+知识量K=97,830**

Files: 新增:, - 大妆/大轿/宫灯/小轿/帐幔/毡帘/湘帘/玉尘/碧玉/竹帘/赏银/退步/靠背/香橼/驮轿 共15页, 质量:, - 标准2397页，basic 25页，总页2704, - 知识量 +1,657


## [e683a9eeae97] (2026-04-30 21:26)
**wiki: R659→662 enrich-quality 18页+知识量更新**

Files: enrich-quality:, - 高蟾 鸠_(动物) 鸥_(动物) 鹭_(动物) 贾璘 蒋子宁 谢鲸 邢忠 — R659, - 舜帝 项羽 银姐 裘良 马尚 贾敕 贾蓁 贾葛 — R660, - 贾代修 香_(香料) — R661, - 萧何 薛稷 — R662, basic只剩目录(list)1页为不可enrich类型


## [c9fbf093ee9d] (2026-04-30 21:21)
**wiki: R647→659 enrich-quality 104页+知识量K=96,173**

Files: Wiki:, - enrich-quality 104页 basic→standard, - 知识量 +898，标准质量2379页，basic仅剩13页（近枯竭）, - 总页数2674，质量覆盖率99.4%


## [694fbbb15c9c] (2026-04-30 20:23)
**wiki: R646 enrich-quality 8页+段落格式修复587页+知识量K=95,359**

Files: Wiki:, - 新增 enrich-quality 芋/芹/荇/罽/糖/绉/纸/箱笼 8页 basic→standard, - 全量修复 587个页面「在书中的体现」节段落分行, - 修复 猪/牛/狼/狐/狗/犬 动物页主体与体现节重复, - 修复 移床 段落分行, - 知识量 K=95,359（+84），basic=109, Module: enrich-quality


## [0aefc4c17c7d] (2026-04-30 20:21)
**wiki: R615→646 enrich-quality 152页+知识量K=95,275**

Files: Wiki:, - enrich-quality 152页 basic→standard（122标准页升级，30新+原有页面）, - 知识量 +2,496，标准质量2275页，basic仅剩117页, - 新增 春药 等概念页


## [93a5ab4adb43] (2026-04-30 19:21)
**wiki: R589→612 enrich-quality 81页+知识量K=93,615**

Files: Wiki:, - enrich-quality 81页（basic→standard）+ wikilink补全, - 知识量 +836，标准质量2123页


## [e8d526064848] (2026-04-30 18:47)
**wiki: R589→595 enrich-quality 24页+W5反思+D1+H10+知识量K=93,052**

Files: Enrich-quality:, - 24页 basic→standard：金锞/木鱼/袜/熊/鹰/鸭/鹅/鹘/李煜/茗玉/贺节/数珠/绒/笋/豆/柘/惯养娇生笑你痴/淮阴怀古/探春·风筝灯谜/探春·万象争辉/方椿/王成/赵子昂/珊瑚, 周期任务：, - W5-R589反思：basic从476降至350，K=92,779，推进稳定, - D1发现60条broken-link + H10队列空, - R595 publish清账, 知识量：K=93,052 (↑273)


## [f6bb8c6ba198] (2026-04-30 18:32)
**wiki: R587 butler enrich-quality 8页+知识量K=92,779**

Files: Wiki:, - enrich 李世民/罗隐/薛涛/虬髯客/麈尾/黄幡绰/惜春文章造化/惜春海光灯谜 共8页, - 知识量 +70


## [dc3abd864e19] (2026-04-30 18:20)
**wiki: R580 enrich-quality 8页+知识量K=89,961**

Files: Enrich-quality:, - 8页 basic→standard：西府海棠/柚子/腊八/霜降/心经/针黹/韩信/张敞, 知识量：K=89,961 (↑85)


## [64dc4b0bcae2] (2026-04-30 18:18)
**wiki: R562→575 enrich-quality 72页+新增10个主题概念页+知识量K=89,876**

Files: Enrich-quality:, - 32页 basic→standard：牛清/贾敷/赏灯/赏脸/逗蜂轩/酒酿/酴醾/金蝉脱壳/牛继宗/花帚/花朝/花笺/花锄/藕粉/菱花镜/说书/柳彪/红枣/绣墩/绫罗/绿萼/羽纱/羽缎/胡氏/柳芳/梅翰林之子/清蒸/瓜子/画眉/筷子/箱子/柔情缱绻/松瓤/林下/桌围/檀香/毘陵驿/洋绉/漱口/牛乳, 新增概念页：, - 偷盗与拐骗/吵架与骂人/宝玉的性关系/攒钱与典当/林黛玉的病/生病与医药/装神弄鬼/谣言与流言/赌博/送礼与走后门, 知识量：K=89,876 (↑1,355)


## [dc9c3b5fb8c0] (2026-04-30 18:11)
**wiki: 新增民俗/新年习俗/婚礼葬礼/各个节日/书信/饮酒+丰富酒令+Butler批量建页+知识量K=89,129**

Files: 民俗百科:, - 新增 民俗 新年习俗 婚礼葬礼 各个节日 书信 饮酒（深度反思）, - 丰富 酒令（女儿令/射覆/占花名/击鼓传花等全部酒令场景）, Butler:, - 批量新建 朝贺/如来/广陵怀古 等页面, - 批量新建 描金/放学/归肺固金 等器物页面


## [f2e26dea52b9] (2026-04-30 18:03)
**wiki: R545→561 enrich-quality 72页+H20 wikilink 51页+D1+H10+知识量K=88,521**

Files: Enrich-quality:, - 72页 basic→standard（R545-R561，9轮×8页）, H20 wikilink:, - 51页更新，新增716链接, D1 discover + H10 scan:, - 发现60条待建词条目标, - 质量分布：standard=1856 basic=437 stub=0, 新建页面：


## [1dcf2cf21bc7] (2026-04-30 17:46)
**wiki: R529→544 enrich-quality 64页+H20 wikilink 49页+H18 D1+H10+知识量K=87,620**

Files: enrich-quality:, - R529: 姹紫/宓妃/宗祠对联/宝琴·西江月/宝相/对对子/寿木/小吉祥儿, - R531: 百戏/薄命司对联/宝玉·天上人间灯谜/抱琴/鲍宣妻/鹌鹑/报任安书/比干, - R532: 榜眼/拜帖/白术/把总/禀报/饽饽/篦子/碧绿, - R535: 板凳/布让/茶筅/碧浪/差役/曹大姑/蝙蝠/白鹤, - R537: 霭_(气象)/艾_(植物)/蚌_(动物)/豹_(动物)/苍苔/鞭_(器物)/鳖_(动物)/匾_(建筑), - R538: 钵_(器物)/柏_(植物)/猜谜/猜拳/彩缤/白居易/柴胡/禅房, - R540: 钗_(首饰)/潺湲/缠丝白碟/蝉姐/菖蒲/常建/成服/成殓


## [dd713b1cb145] (2026-04-30 16:57)
**wiki: R502→510 create-page×30 + enrich-quality×40 + H20 wikilink + 知识量K=85,466**

Files: Wiki:, - create-page×30: 甄夫人/娇红/费大娘/王兴媳妇/枕霞阁/沁芳亭/北邙山/群芳髓/小蹄子/一从二令三人木 + 贾璎/王尔调/吴良/张三/李祥/梦甜香/联珠帐/爬灰/分例/急流津觉迷渡口 + 廊下/葫芦/来喜/郑华/郑华家的/彩儿/白玉钏/绿玉斗/土定瓶/玻璃炕屏, - enrich-quality×40: 栏杆/笤帚/狐腋/照壁/鹿肉/回避/西游记/玛瑙/镯子/后廊/过继/法鼓/壑/葛/棍/帘/寸/栗子/镜/砚台/告示/水仙/蝉/篆/居士/探花/镯/奶油/熏笼/更衣/春分/芷/隔断/兰花/褥/蒹葭/菱洲/抹牌/盏/络子/妆缎/雉/斟茶/知县/秋千/祷告/霓/席/锣/桑/香饼/白露/烧酒/灯/露/锞子 (basic→standard), - H20 wikilink-pass: 18 pages, +104 links, - K=85,466 (+749), standard=1563, basic=699, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [c0e375446773] (2026-04-30 16:50)
**wiki: R497→501 enrich-quality 32页+知识量K=84,717**

Files: Wiki:, - enrich-quality×32: 栏杆/笤帚/狐腋/照壁/鹿肉/回避/西游记/玛瑙/镯子/后廊/过继/法鼓/壑/葛/棍/帘/寸/栗子/镜/砚台/告示/水仙/蝉/篆/居士/探花/镯/奶油/熏笼/更衣/春分/芷 (basic→standard), - 因 >30 文件积压提前 commit, - K=84,717 (+747), standard=1519, basic=723, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [932698e5cdd4] (2026-04-30 16:30)
**wiki: R491→493 enrich-quality 16页+新建2页+W5反思+知识量K=83,970**

Files: Wiki:, - 新建 中山狼（概念，迎春判词典故意象）, - 新建 香草（植物，蘅芜院景物）, - enrich-quality 16页 basic→standard：针灸/戟/觚/春凳/达摩庵/枣子/金鱼/赖二/朱砂/锦囊/雪花/护身佛/雪帽/倒座/波斯国/桃叶渡, - W5 R493 反思：质量持续增长，发现池枯竭, - 知识量 K=83,260→83,970（+710）


## [716ebcd604e3] (2026-04-30 14:26)
**wiki: R466→475 修复链接+wikilink+23页enrich-quality+知识量K=83,260**

Files: 内务:, - 修复21页中文数字章回链接（R466）, - H20 wikilink-pass 198页+3225链接（R467）, - D1+H10 housekeeping-scan: 发现6条候选写入queue（R473）, 质量升级:, - enrich-quality×23 basic→standard（R470-R475）, - 覆盖诗词、概念、物品、人物、事件等类型, 知识量:


## [6fe6195fbeb4] (2026-04-30 13:23)
**wiki: R442→452 enrich-quality 64页+知识量K=82,884**

Files: Wiki:, - enrich-quality 升级64页 quality: basic→standard，新增「书中体现」节, - 知识量 K=82,537 → 82,884（+347）


## [7cf270fd4e03] (2026-04-30 12:31)
**wiki: R426→441 enrich-quality 105页+知识量K=82,537**

Files: Enrich-quality:, - 升级105页 basic→standard（诗词判词+器物+概念+建筑+人物+服饰等）, - 覆盖痰盒、静室、银锞、嫁妆、葱绿、霜、轿、裙子等器物概念, - 覆盖智通寺对联、宝钗·咏白海棠等诗词, - 覆盖典故、陈设、芙蓉、读书、造化、正室、药方、行令等概念, 周期任务:, - R429: D1 discover+H10 scan+H20 wikilink-pass, - R435: W5 反思


## [b6b1717007e5] (2026-04-30 12:02)
**wiki: R418→424 enrich-quality 55页+知识量K=81,744**

Files: Wiki:, - enrich-quality 55页 basic→standard: 判词+红楼梦曲+咏白海棠+螃蟹咏+应制诗+器物+礼节+织物等, - 标准/基础质量数持平: standard=1107/basic=1107, - 知识量 K=81,744 (+356)，2390 内容页


## [5a788ada0f71] (2026-04-30 11:55)
**wiki: R410→416 enrich-quality 56页+H20 wikilink+知识量K=81,388**

Files: Wiki:, - enrich-quality 56页 basic→standard: 器物+概念+植物+动物+建筑+色彩+中医+宗教等多类型, - H20 wikilink-pass: 45页+516新跨页链接, - 知识量 K=81,388 (+464)，standard=1060(+48), - 质量分布: featured=160/standard=1060/basic=1154/stub=16


## [0f4dae48134e] (2026-04-30 11:46)
**wiki: R398→408 enrich-quality 50页+story丰富收尾+知识量K=80,924**

Files: Wiki:, - enrich-quality 50页 basic→standard: 5技能页+6判词/典故+8概念/器物+8历史人物+8菊花诗+8器物/织物+8概念+7页R405补完, - story页面全部25/25完成白话文丰富, - W5 R406 反思: enrich-quality策略有效，发现池枯竭确认, - D1+H10+H17 R407 扫描: 2510页/f160/s1012/b1202/st16, - 知识量 K=80,924 (+692)，2390 内容页


## [719becad1f18] (2026-04-30 08:04)
**wiki: 7页质量升级+段落拆分+知识量更新K=79,055**

Files: Wiki:, -  enrich 怀古绝句→standard(补十首全文+PN+红学公案), -  enrich 石呆子→standard(补贾琏被打+查抄罪状), -  enrich 端午节→standard(补清虚观盛况小道士), -  enrich 贾代化→standard(补五世传承链), -  enrich 重阳→standard(补藕香榭赏桂吃蟹), -  enrich 钱槐→standard(补柳五儿求婚+修正性别), -  enrich 鲍二家的→standard(补凤姐撞破+续娶伏笔)


## [bff4bddc2d15] (2026-04-30 05:35)
**wiki: butler 历史追踪 + 各回 enrich + 长引文格式化工具**

Files: Wiki:, - 新增 history/ 目录（120回+故事的历史活动追踪 JSONL）, - 士隐赠银 补充原文引文, - 各回章节 enrich 更新（正文补充 + wikilink）, - 新增 format_long_quotes.py 长引文缩进格式化工具, - CSS/renderer 代码改进, - 构建产物全量同步（pages.json / kb.json / fts-index）, - 知识量更新 K=79,000（↑4）


## [5b2b53d65f7a] (2026-04-30 04:52)
**wiki: 全120回段落编号标注 + pn-citation 插件**

Files: Wiki:, - 新增 pn-citation 引用弹窗插件，悬停显示段落原文, - 全120回章节页面 PN 段落编号标注（+11K 行）, - renderer 增强：行内 wikilink 与 PN 标号渲染优化, - index.html / router / css 配套更新, - 构建产物同步更新（pages.json / kb.json / inferred.json）, - 知识量更新 K=78,996（↑6）


## [d27b2fa7b46b] (2026-04-30 02:24)
**wiki: 新增「关于」页面 + 关系推理脚本 + 索引更新**

Files: docs/wiki/pages:, - 新增 About.md — 关于本 Wiki 页面（收录范围、构建方式、方法论）, docs/wiki:, - 更新 index.html — 导航栏增加「关于」链接, - 更新 pages.json / pages.lite.json — 注册表, scripts:, - 新增 infer_relations.py — 从 frontmatter 推断缺失的双向关系, 文档与配置:


## [0f3ef1d22ae4] (2026-04-30 02:20)
**wiki: 更新构建产物 + 修订记录 + enrich 补充**

Files: 构建产物:, - 更新 kb.json — 合并推理字段后的语义知识库, - 更新 pages.json / pages.lite.json — 注册表, - 新增 inferred.json — 多轮推理输出, 修订记录:, - 更新 history/ 各页 .jsonl — butler 修订记录, - 更新 recent.diff.jsonl / recent.lite.jsonl — 近期待办, - 新增 wiki/logs/recent/recent.{diff,lite}.17.jsonl


## [32bd2762543e] (2026-04-30 02:19)
**butler: 新增 B4 poem-annotate 原子行动 + enrich-person 指南增强 + 人物页 enrich**

Files: skills:, - 新增 B4 poem-annotate（诗词注析，25 WU）— 每句分行 + 典故注析格式规范, wiki/memory:, - 增强 enrich-person.md — 年表 15-20 节点要求、PN 引注义务、H3 移动规则、, 场景类型因人物角色而异、王熙凤完整三步法示例, wiki/scripts:, - 新增 add_object_frontmatter.py — 器物页批量补充 object_type/owner/material, - 新增 add_place_frontmatter.py — 地点页批量补充 region/modern_name/place_type


## [e13884ae7536] (2026-04-30 02:14)
**wiki: 语义推理闭包——[[rel::target]] 标记 → 推理知识库**

Files: wiki/data:, - 新增 semantic-relations.json — 16 种关系本体（丫鬟→僕→主人层次 + 逆关系）, wiki/scripts:, - 新增 build_kb.py — 多轮推理引擎（parent 继承 + inverse 传播至不动点）, - 更新 publish.sh — 两阶段构建：build_kb → inferred.json → 合并 → kb.json, - 更新 wiki.sh — 开发流水线增加推理步骤, docs/wiki/js:, - 更新 wikilink.js — [[rel::target]] 语义链接解析（先于普通 [[target]] 匹配）


## [d03a4132e6eb] (2026-04-30 01:23)
**wiki: 补齐缺失韵文页面 + 韵文发现脚本 + 上下文注释补充**

Files: 韵文:, - 新增 湘云·咏白海棠、黛玉·琴曲四章、宝玉·悼晴雯词等 8 个作者归位页面, - 新增 钗黛湘云酒令 2 个 + 怡红海棠诗 3 个, - 新增 wiki/scripts/find_missing_poems.py — 韵文发现脚本, - 丰富 8 个回前诗/揭帖/僧道外貌页面，补齐背景注释赏析, - 更新 build_registry.py、publish.sh, - 同步 pages.json、pages.lite.json、kb.json、recent.*.jsonl


## [17de73384bb4] (2026-04-30 00:40)
**wiki: 全实体类型 schema 落地——object/food/concept 数据 + 3 个列表页**

Files: Schema 字段补充（第二轮）：, - object (390 页): object_type(100%), owner(11), material(32), - food (61 页): food_type(100%), occasion(100%), - concept (514 页): concept_type(513 页) 按标签自动分类, 系统层增强：, - build_registry.py: 全部 Schema 字段加入白名单, - semantic-query: LINKIFY_FIELDS 扩展 + QUERY_FIELD_LABELS, - renderer: FIELD_LABELS 扩展（事件/地点/诗词/器物/饮食/家族/概念）


## [350a9b4be2a9] (2026-04-30 00:28)
**wiki: 实体类型 schema 升级——event/place/poem 结构化数据 + 3 个列表页**

Files: Schema 设计：为每种实体类型定义专用 frontmatter 字段并注册到查询系统。, - event: date, location, participants, result, - place: region, modern_name, place_type, - poem: author, genre, context, - object: owner, material, object_type, - food: food_type, occasion, - family: house, members, - concept: concept_type


## [98bde4644540] (2026-04-30 00:01)
**wiki: 新增人物结局查询页 + fate 字段**

Files: Wiki:, - 新增「人物结局」列表页，查询 fate: NOT NULL 的 48 个角色, - 新增 frontmatter 字段 fate（build_registry + query 引擎 + renderer 侧栏）, - 补充 48 个主要人物的结局数据（金陵十二钗、贾府主子、主要丫鬟等）, Content:, - 新增 11 个柳絮词等诗词页面, - enrich 升级王夫人、薛姨妈、史湘云、贾元春、贾雨村、秦可卿等页面质量, - 林黛玉、贾宝玉、薛宝钗等页面补充亲属关系数据


## [28f8438169bf] (2026-04-29 20:36)
**wiki: 新增守护进程管理脚本 + 适配 lite 输出 + FTS 索引重建**

Files: wiki/wiki-daemon.sh:, - 新增 守护进程管理（start/stop/restart/status/log）, - 启动时自动重建 registry + FTS 全文检索索引, - 基于 nohup + PID 文件的后台运行方案, wiki/wiki.sh:, - 适配 pages.lite.json 输出, - 新增 FTS 索引重建步骤（build_fts_index.py）, wiki/scripts/publish.sh:


## [034a7a159493] (2026-04-29 20:35)
**scripts: 新增 bulk_wikilink 工具 + 注册表 lite 输出 + lint 增强**

Files: scripts/build_registry.py:, - 新增 --out-lite 参数生成 pages.lite.json（仅保留 type/label/aliases）, - 全量 registry 新增生日/亲属等展示字段, scripts/add_page.py / edit_page.py:, - 同步适配 --out-lite 输出, scripts/butler/bulk_wikilink.py:, - 新增 全量/增量 wikilink 自动添加工具, - 支持 --since COMMIT 增量模式、--dry-run 预览


## [b63a48cce930] (2026-04-29 20:32)
**skills: 新增 enrich 子技能 + W2/W3 大幅升级**

Files: CLAUDE.md:, - 新增 Append-Only 原则及血泪教训文档, - 新增跨项目共享规则引用, skills/:, - 新增 enrich 子技能（SKILL.md + section_templates.md 参考模板）, - W2 新增 Surface Form 铁律、blockquote 间距规则、H21 重组/E1 导入/D2 发现/S1 创建动作, - W3 premium 门槛提升（≥7h2/≥1500字/PN≥10/引文≥5）+ Wikipedia 质量差距分析, - editor skill 新增 Check G（blockquote 间距校验）


## [ca6dce1b5f1f] (2026-04-29 20:26)
**wiki: R290-R294 批量维护——tags格式标准化+别名消歧**

Files: Wiki:, - tags 格式标准化：约 1000 页 tags 从嵌套列表 [[A], [B]] 修复为平面列表 [A, B], - 别名冲突修复：批量处理 46 个冲突（贾宝玉笔名/胡太医/水月庵/西厢记/绛珠仙草等近百个页面）, - 别名冲突率：从 109 降至 38（含 26 个预期故事页冲突，真实冲突仅 12 个）, - 脚本增强：build_registry.py 新增 family 关系字段导出 + pages.lite.json 轻量注册表, - 修订历史：573 条 revision 记录, - Butler 日志：R290-R294 动作记录 + 轮次计数器更新


## [19ef9c8cba6e] (2026-04-29 16:10)
**wiki: R265-R272 新增4个skill页+3个stub+H20 wikilink-pass**

Files: 石头记:, - 新建 贾芸攀附术/小红上位法/凤姐驭下法/贾母无为领导法 (4 skill), - 新建 石呆子/端午节/怀古绝句 (3 stub), - 新建 玫瑰卤子 待补, - H20 wikilink-pass 5页+61链接, - P3 skills全部完成(8建1skip), - queue大多已存页待核销, - K=74,155→76,585 (+2,430)


## [0e9a27dbcb52] (2026-04-29 12:33)
**wiki: R201 enrich×16 basic→standard + R204 registry/publish**

Files: A2 enrich-page:, - 嫦娥/小童/鹦鹉/梅翰林/俞禄/娄氏/洛神/周氏/夏奶奶/女娲, - 智通/曹娥/狗儿/绣凤/绣鸾/翡翠, - 16页basic→standard，补原文引用节+PN引文, R204 periodic:, - H18 stub-triage: 23存根排序, - 重建registry（1764页），K=43,222, - standard=832, basic=789, stub=26


## [99f681c8123f] (2026-04-29 12:30)
**wiki: 新增香珠/佛手 + butler历史人物 · 1,680页 · K=41,065 · 71.7%**


## [69d192847abd] (2026-04-29 12:26)
**wiki: 新增吏部/兵部/凤藻宫 + butler新增共工/刘伶等 · 1,654页 · K=40,450 · 71.8%**


## [9aba954c5506] (2026-04-29 12:22)
**wiki: 新增满床笏/炕屏 + butler格式化 · 1,606页 · K=39,178**


## [54f0c4f5ff79] (2026-04-29 12:18)
**wiki: 新增汤婆子/鸭子肉粥 + butler历史人物格式化 · 1,542页 · K=37,843**


## [156ae9ac45d3] (2026-04-29 11:45)
**wiki: 新增历史人物/典籍/续章wikilink + butler R183-R186**

Files: Wiki:, - 新增 历史人物（太真/同昌公主/衍圣公/文王/伏羲/师旷/比干/石崇/孟光/梁鸿/曹娥等）, - 新增 典故人物（绿珠/虞姬/木兰/乐昌公主/班婕妤/蔡文姬/谢道韫/曹大姑/鲍宣妻/陶侃母）, - 新增 典籍（琵琶记/石头城/智通寺/茜香罗/牙牌令）, - 新增 器物概念（文王鼎/春睡图/福善祸淫/绿萼）, - butler R183-R186 累计新增约60页


## [c9330a864209] (2026-04-29 11:40)
**wiki: 第二轮批量建页186个 + FTS全文搜索 + K=32,311（1391页/69.4%）**

Files: 第二轮:, - 新增186页：建筑(倒座/穿山/影壁/回廊/轩/榭/舫/亭/台/楼/阁等)、食物(红稻米/枫露茶/六安茶/龙井茶等)、服饰(兜肚/凤冠/霞帔/箭袖/缎/纱/缂丝等)、家具(桌椅/床帐/帘/屏/枕/席/熏笼等)、动物(獐/兔/鸦/鹭/鹤/鹿等)、植物(茉莉/水仙/玫瑰/蘅芜/藤蔓/荆棘等)、自然(霰/露/岚/虹/泉/霁等)、官职(九卿/内阁/国子监/钦天监/巡抚等)、习俗(贺节/上元/家祭/放定/冲喜/圆房等)、文具(笔/墨/砚/纸/帖/篆/隶/楷等)、宗教(沙弥/行者/居士/功德等)、教育(八股/破题/时文等), - 原作P0/P1全补齐（相公等）, - wiki从1164页增至1391页（含警幻仙姑并发新增）, Infra:, - 新增 batch_create.py 实体批量创建脚本, - 新增 build_fts_index.py 全文搜索索引, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [6e813243557f] (2026-04-29 11:35)
**wiki: registry + knowledge update (1,190 pages, K=27,304)**

Files: Registry:, - pages.json 更新至 1,190 页（含 117 事件页 + 新增概念/人物页）, - K=27,304（1,070 页索引, 69.3% 命中率）, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [0c2c1b27b99b] (2026-04-29 11:26)
**wiki: butler R181-182 全回wikify + 六代论新页**

Files: Wiki:, - 新增 六代论 页面, - 全120回 wikify 链接追加, - 批量新增但日志记录


## [471faec4cfb1] (2026-04-29 11:22)
**Butler批量新增25事件/诗词页 + 索引大升级至1,030页**

Files: 新事件页:, - 元春薨逝、宝玉中举、宝玉失玉、宝玉入塾、宝玉赠梅、宝黛论心, - 贾母去世、探春远嫁、惜春出家、香菱受虐、香菱难产而死, - 迎春出嫁、迎春去世、袭人出嫁、晴雯被撵、晴雯之死, 新诗词页:, - 归园田居、使至塞上、书室明暖、送邢桂州, - 题破山寺后禅院、辋川闲居赠裴秀才迪、绿畦香稻粳米饭, 其他:


## [d869c0aa106f] (2026-04-29 10:37)
**wiki: H4 enrich×71 + edit_page --enrich + PN lint + diff记录**

Files: Wiki:, - H4 enrich 71页（伴鹤/俞禄/单大良/…/茫茫大士），inline PN→原文blockquote, - 编辑脚本新增 --enrich 追加模式（Append-Only 保护）, - publish.sh 新增 PN 格式校验（lint_pn.py）, - revision 记录新增 diff 字段


## [0f72837dabdb] (2026-04-29 10:34)
**wiki: 699页K=15,247 + wikify新butler实体**

Files: Wiki:, - 页面699（K=15,247，命中率66.4%）, - wikify: 链接butler新建实体（青儿/小鸠儿/喜鸾等）, - 30,099 chapter wikilinks, - 525 standard / 52 basic


## [166860fb9d25] (2026-04-29 02:08)
**wiki: R76-R84 批量新建事件/名场面/器物页 + enrich-quality升级**

Files: 新建（事件/名场面）:, - 元春省亲/黛玉葬花/宝黛共读西厢/金钏投井/凤姐弄权铁槛寺, - 尤三姐自刎/怡红院群芳开夜宴/贾宝玉大承笞挞/凤姐大闹宁国府, - 薛宝钗出闺成大礼/苦绛珠魂归离恨天/锦衣军查抄宁国府, - 香菱学诗/湘云醉卧芍药裀/刘姥姥进大观园/宝钗扑蝶, - 敏探春兴利除宿弊/林黛玉重建桃花社/宝玉出家/凹晶馆联诗, 新建（器物/诗词/人物）:, - 人参养荣丸/凫靥裘/惠泉酒/汗巾/燕窝/绣春囊/自行船


## [68ccf9b1fc00] (2026-04-29 00:42)
**wiki: 修复13页enrich内容丢失 + PN引文深链 + PN格式检查 + Append-Only铁律**

Files: Wiki:, - 修复 晴雯、鸳鸯等13页因enrich-quality替换丢失的内容，从修订历史合并恢复, - 增强 PN引文支持深链锚点（?pn=NNN-PPP），router自动滚动定位, - 新增 lint_pn.py 扫描并修复 `/`、`、`、`至` 等错误PN格式, - 新增 edit_page.py --enrich 标志，程序化保障 Append-Only 原则, - 新增 renderer h1 后备机制（frontmatter label → 页面标题）, - 同步跨项目铁则至 shared-rules.md（Append-Only、原文只读、PN引注）, - 更新 W0/W2 butler 规范，强化 Append-Only 写入铁律


## [4bd6132d7619] (2026-04-28 21:49)
**refactor: wiki/public 改为指向 docs/wiki 的软链接，消除数据重复**

Files: Docs:, - docs/wiki/ 作为唯一真实目录（GitHub Pages 直接服务）, - wiki/public → ../docs/wiki 软链接，脚本路径保持不变, - publish.sh 移除多余的 rsync 同步步骤, - 同步 wiki/public 中新增的 9 个词条页面


## [9d759c2ea3d2] (2026-04-28 21:42)
**docs: 仓库改名 honglong → honglou，更新文档与词条注册表**

Files: - CLAUDE.md / README.md：目录树与 GitHub Pages 地址改为 honglou, - README.md：现状细化各类型词条数量, - pages.json：新增史湘云、晴雯、袭人、贾元春、贾府、贾政、贾母共 7 条注册，page_count 更新至 137


## [fae7dba96e1a] (2026-04-28 21:41)
**logs: butler 第1轮记账，初始化 recent.jsonl（257条修订流水）**

Files: - actions.jsonl：第1轮 create×7页 + PN格式全库改造记录, - round_counter.txt：计数器更新至 1, - recent.jsonl：backfill_recent.py 回填的 257 条全站修订流水


## [b457ee56c422] (2026-04-28 21:40)
**skills: 新增 chapter-scan / commit / editor / msg / serendipity，更新 butler 路径**

Files: - 新增 chapter-scan：逐章扫描遗漏实体并写入队列, - 新增 commit：分组提交助手（/commit skill）, - 新增 editor：编委审稿，检查 butler 工作质量, - 新增 msg：生成中文 git 提交消息草稿, - 新增 serendipity：随缘探索，补齐 Wiki 内容缺口, - butler/SKILL.md：工作目录路径更新为 honglou


## [bd6906b0e707] (2026-04-28 21:38)
**scripts: 新增 backfill_recent.py，publish.sh / wiki_commit.sh 加可执行权限**

Files: - 新增 backfill_recent.py：从 git 历史幂等回填 recent.jsonl 与 history/<page>.jsonl, - publish.sh、wiki_commit.sh 设为可执行（chmod +x）


## [7bf7df28b3c3] (2026-04-28 20:58)
**butler: 添加红楼梦Wiki管家系统**

Files: 新增五大管家角色（空空道人/悼红轩主/补天石/警幻仙姑/茫茫大士），, 三队列系统，WU批量作业，PN引文验证，29/11/17/37轮周期任务。, - .claude/skills/butler/SKILL.md：主入口，五实例，永续循环流程, - skills/SKILL_W0~W5：总则、队列算法、原子行动、质量标准、反思规范, - wiki/scripts/butler/：claim_round/release_round/lock_manager等9个脚本, - wiki/scripts/edit_page.py：页面编辑脚本, - wiki/logs/butler/：初始队列（27条任务）、空日志、轮次计数器, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [c7e9476a81db] (2026-04-28 20:38)
**scripts: 添加wiki构建和维护脚本**

Files: - build_registry.py：重建pages.json注册表, - build_backlinks.py：构建反向引用索引, - compute_quality.py/compute_knowledge.py：质量评分, - record_revision.py/add_page.py：修订记录, - import_chapters.py：从epub导入120回并加PN标注, - epub_to_txt.py：epub→txt转换工具, - publish.sh/wiki_commit.sh：发布脚本, - hooks/auto_record_revision.py：PostToolUse自动记录


## [575d40e19806] (2026-04-28 20:38)
**wiki: 添加静态服务器和SPA前端框架**

Files: - wiki/server/serve.js：Node.js静态服务器，默认端口1763, - wiki/wiki.sh：启动脚本, - wiki/public/index.html：SPA入口（红楼梦主题）, - wiki/public/css/js/plugins/：移植自三体Wiki前端, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [b17ddc88548f] (2026-04-28 20:38)
**config: 添加Claude Code配置和wiki发布skill**

Files: - .claude/settings.json：权限白名单/黑名单，PostToolUse hook, - .claude/skills/wiki/SKILL.md：一键发布skill（授权自动commit+push）, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [b47a8766c22e] (2026-04-28 20:38)
**init: 红楼梦Wiki项目初始化**

Files: 建立项目结构，端口1763（曹雪芹逝世年份）。, 参照三体Wiki约定，包含CLAUDE.md工作规则和.gitignore。, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


---
# 资治通鉴 (tongjian)
---

共 70 条架构相关提交

## [02f68b6c2688] (2026-05-12 21:45)
**wiki: 更新注册表与站点配置**

Files: Wiki:, - 更新 pages.json / pages.lite.json 注册表, - 更新 renderer.js 渲染器, - 更新 recent 日志, - 新增 autolink 与章节拆分记录文档, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [b77a2849547e] (2026-05-12 21:44)
**wiki: 更新 Butler 脚本、日志与 skills**

Files: Wiki:, - 更新 Butler 脚本（record_revision, batch_create_official, rotate_history_migrate）, - 更新 Butler 日志（actions.jsonl, queue.md, round_counter）, - 新增 recent 日志（round 204-208）, - 更新 skills、.gitignore、scheduled_tasks, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [825367526c42] (2026-05-09 15:20)
**wiki: 更新 Butler 状态 + Recent 日志 + 五岳升级**

Files: Butler:, - 更新 actions.jsonl / queue.md / housekeeping_queue / round_counter, - 更新 .claude/scheduled_tasks.lock / SKILL.md, Logs:, - 新增 recent.diff/recent.lite 日志 (176-203 轮次), Wiki:, - 五岳 page quality → featured，追加封禅争议章节, - 更新 pages.json / pages.lite.json 注册表


## [2faef56de775] (2026-05-09 15:19)
**wiki: CLAUDE.md type 字段中文化 + 构建脚本更新**

Files: CLAUDE.md:, - type 字段从英文（person/state/event）改为中文（人物/国家/事件）, - 人物分类 cat 字段也从英文改为中文, Scripts:, - 新增 batch_fix_meta.py 批量元数据修复脚本, - 新增 h23_merge_geo_official.py 地理官职合并脚本, - 新增 h24_merge_compound_wikilinks.py 复合维基链接合并脚本, - 更新 build_fts_index.py 全文索引构建


## [f61183b671c0] (2026-05-09 13:10)
**wiki: R8737 H22 fix-emdash(许劭1处)+周期发布**

Files: butler:, - R8731-8736 稳态维护, - R8732 H17 coverage-scan(全达标), - R8733 H21 person-table-scan(干净), - R8737 H22 fix-emdash(许劭1处), - %17=0 周期commit, 全库稳态持续: 14919页, K=253,187


## [9491271b6c9f] (2026-05-09 13:09)
**wiki: 发布 R8730 — R8729 W5反思+R8730 H17+D1+H10+孔光补desc**

Files: butler:, - R8729 W5反思（库14919页，人物4805，person.cat/dynasty全覆盖）, - R8730 D1 discover+H17 coverage-scan（全元数据覆盖达标）, - 补孔光 description 字段（仅剩缺description页面）, - 全库K=253,187，hit_rate=94.5%, W5观察:, - 库14919页(+30 from R8701)，稳态增长, - 缺description仅孔光1页（已修复）


## [0ab6fe69b976] (2026-05-09 13:05)
**wiki: 发布 R8721 — R8713-8721 H21+H22+H18+稳态维护+司马光新建9页**

Files: butler:, - R8713 H20 wikilink-pass(0新链接), - R8714 H18 stub-triage(0 stub, 全达标), - R8716 稳态维护, - R8717 H21 扫描(干净), - R8721 H22 fix-emdash(解琬1处), - 累计9笔action记录, 新页面(司马光):


## [14897bd648fa] (2026-05-09 05:51)
**R8453-8457 enrich-quality×12 + H21 scan**

Files: Wiki:, - enrich: 杜景俭(平恕存心)、吕据(政争殒身)、王买德(算无遗策), - enrich: 傅介子(斩王立威)、张衮(对掌机要)、刘焉(割据滥觞), - enrich: 林士弘(楚帝兴亡)、刘贾(偏师定楚)、高德政(禅代谋主), - enrich: 冯盎(岭南长城)、裴光庭(循资格议)、诸葛绪(桥头之失), - H21: 未发现可疑人名提取错误, - K=249,176 standard=4683


## [abf6981882dc] (2026-05-09 05:45)
**R8447-8451 enrich-quality×9 + H20 wikilink-pass**

Files: Wiki:, - enrich: 陈登(湖海豪气)、上官桀(羽林起家)、王潮(治闽有方), - enrich: 李同捷(沧景擅命)、王处存(蒙羊克易)、龙且(骨鲠之殁), - enrich: 叔向(国将亡必多制)、康日知(赵州锁钥)、尚结赞(平凉劫盟), - H20: 159页1518链接增量wikilink, - K=248,567 standard=4671


## [59bf214b8afe] (2026-05-09 05:37)
**R8438-8445 enrich-quality×24 + H21 scan**

Files: Enrich:, - 樊宏增谦慎全身、施绩增江陵宿将、王鐸增宰相督师, - 辛武贤增羌策之争、崔植增庸相之弊、王宗侃增前蜀干城, - 赵凤增端明直臣、窦威增书痴佐命、徐嗣徽增梁末抉择, - 高固增忠勇宽厚、王延翰增骄荒覆国、梁琛增使秦知变, - 韩璞增凉州干城、李君羡增谶言冤死、徐圆朗增反复无定, - 廉范增火龙却敌、韦粲增青塘死节、李素立增法为天下共, H21: 8444 person-table-scan 未发现可疑错误


## [d9761f2f9bce] (2026-05-09 05:28)
**R8437 H20 wikilink-pass + enrich-quality×3**

Files: Housekeeping:, - H20 wikilink-pass 362页 2977新链接, Enrich:, - 羊琇增旧恩骄祸、夔安增两朝元老、张佶增让贤高义


## [b3caf79b3e1f] (2026-05-09 05:25)
**R8431-8435 enrich-quality×15 + H21 scan**

Files: Enrich:, - 高季式增部曲骁将、孙揆增晚唐棋局、史建瑭增潞州骁骑, - 公子章增沙丘之祸、刘巴增才智自全、李重胤增潞州之役, - 田广明增祁连出塞、李承约增危疑自处、裴虔通增弑君之咎, H21: person-table-scan 未发现可疑错误


## [8a432215807a] (2026-05-09 05:20)
**R8425-8430 enrich-quality×15 + 新建词条13页**

Files: Enrich:, - 孙程增十九侯之首、杜袭增绥怀汉中、何尚之增明识自全, - 竟陵王子良增西邸文学+辅政之憾、杨志诚增卢龙乱例、宇文士及增周旋两朝, - 顾谭增二宫之累、戴逯增彭城之节、尉迟运增忠直殒身, - 卢昶增饿虎饥鹰、张惠绍增梁初骁将、张璘增破巢先锋, 新建词条：郭马/闵勖/颜庆复/马勉/高澧/魏王珪/鲁宗之/黄元/齐克让/龚壮等13页


## [cdfcb13cd498] (2026-05-09 05:13)
**R8419-8424 enrich-quality×12 + H20 wikilink-pass + 新建词条11页**

Files: H20: 16页393链接跨增量扫描, Enrich:, - 越王贞增垂拱孤忠、周重增书生之智、刘存增淮南干城, - 董袭增忠勇虎臣、申钟增直言不阿、薛世雄增骁将独全, - 齐王冏增八王先声、李孝逸增功高见忌、张敏增守经执正, - 廉丹增孤忠殒身、郑珣瑜增停箸之节、马希声增去帝复藩, 新建: 方望/李同捷/李恽/李朝隐/李杰/杜弘/滕修/石德/祝良/萧勃/袁君正/许邵/郭晞


## [6131d2018545] (2026-05-09 05:06)
**R8411-8418 enrich-quality×15 + H22 fix-emdash + 新建词条9页**

Files: Enrich:, - 刘怀珍增宋齐之际、王頍增谋士之叹、卢程增痴相误国, - 李光进增将门兄弟、张齐增梁室干城、刘丰增蓝谷之败, - 萧斌增进退失据、胡彬增前哨之节、刘澭增忠节可嘉, - 司马模增贾戚预政、杨难敌增氐酋纵横、王要汉增汴州归命, - 吴娃增红颜祸水、徐赤特增查浦之戒、李子通增宽仁聚众, H22: 11页破折号修复, 新建: 召公/吕据/吕绍/吕超/周广/周贺/周重/孙揆/孟敏


## [b243d9bf9566] (2026-05-09 04:58)
**R8411 H20 wikilink-pass + enrich-quality×3 + 新建5页**

Files: 周期维护：, - H20 wikilink-pass: 8页更新，139链接, enrich-quality:, - 刘怀珍（宋齐之际）、王頍（谋士之叹）、卢程（痴相误国）, 新建词条：公孙戌、吴娃、宋意、眭弘、郅寿, K=244,666 standard=4596


## [85c605c818d2] (2026-05-09 04:54)
**R8401–8408 enrich-quality×21页 + 新建词条11页**

Files: enrich-quality:, - 尹礼（归曹之始）、刘炫（儒者远识）、齐抗（谨慎守位）, - 郑鲜之（直臣之节）、王行瑜（叛服无常）、和峤（有钱癖）, - 潘淑妃（宠极生祸）、杨谅（五子零落）、唐彬（平吴之翼）, - 许皇后（许氏盛衰）、田弘（北周干城）、刘昌裔（智谋守城）, - 张嘉贞（干吏之才）、郭开（亡赵之谗）、宋混（凉室忠臣）, - 任回（成汉宿将）、房知温（乱世武夫）、李建徽（忠而见夺）, 新建词条：冯良、周燮、宋康王、新垣衍、昭睢、燕王臧荼、甘龙、臧儿、许历、路温舒


## [7775e4efb330] (2026-05-09 04:46)
**R8397–8399 enrich-quality×6 + H20 wikilink-pass + H22 fix-emdash**

Files: enrich-quality:, - 儿宽（儒吏之风）、房琯（高简误国）、钟离昧（信之累）, - 孔苌（爪牙之任）、卢潜（直谏不遇）、阡能（乱世先声）, 周期维护：, - H20 wikilink-pass: 10页更新，197 wikilink, - H22 fix-emdash: 戴僧逷、江乙 2处修复, 新建词条（H20断链）：孟舒、昭奚恤、江乙、淳于意、燕仓、王蠋、秦舞阳、貂勃、路充国、鄂千秋等


## [109744bf2ccc] (2026-05-09 04:43)
**R8386–8395 enrich-quality×33页：韩歆/窦泰/徐盛/严安/罗企生等 + 新建侠累/冯亭/夏侯婴/赵主父/邹忌/郭隗，全库稳态**

Files: enrich-quality:, - 新增 韩歆（直谏之祸）、窦泰（屡胜而骄）、徐盛（忠勇之将）, - 新增 严安（时弊之论）、罗企生（死义之士）、慕容楷（复兴功臣）, - 新增 刘兰成（智勇兼备）、周迪（南川割据）、秦彦晖（水军名将）, - 新增 万俟洛（边镇宿将）、刘舆（智谋自全）、南阳王绰（禽兽宗室）, - 新增 元欣（宗室标榜）、康怀英（梁室干城）、张公鐸（藩邸亲信）, - 新增 郑羲（荥阳门阀）、杨士林（反复亡身）、姜公辅（忠直难容）, - 新增 崔仲方（平陈功臣）、燕文公（合纵始谋）、李蔡（遇合有时）


## [553a75838eb6] (2026-05-09 04:30)
**R8373–8385 mid-session: enrich-quality×39页 + H20 wikilink-pass + H22 + W5 + H21，全库稳态**

Files: Wiki:, - enrich-quality 39页：谢庄/执失思力/王玫/刘潼/周瑰/唐世旻/刘昉/垣护之/牛进达/田荣/宗越/吴少阳/张长逊/王经/崔宁/郑冲/杜僧明/何武/张允伸/李元素/李恂/由余/邹阳/樊建/张祚/王通/秦裴/戴僧逷/姜宝谊/王璠/义成公主/纪瞻/李忠臣 等, - H22 fix-emdash: 1页修改（全库破折号段落趋于收敛）, - W5反思：R8353-8381 enrich节奏稳定，standard 4530持续增长, - H21 person-table-scan: 0错误, - 知识量 K=241,889（+1,559）


## [c429a1272bc3] (2026-05-09 04:09)
**R8360–8369 mid-session: enrich 30页 quality:standard + H21 + 知识量 239k**

Files: Wiki:, - 新增曹翰/曹虎/曹节/曹全晸/曹腾/曹摅/曹无伤/曹洪/曹珍/曹确/曹仲达/岑长倩/曾元裕/岑晊/查文徽/柴再用/昌豨/常景/陈豨/裘甫/王恺/谢躬/萧承之/李景让/辛雄/袁顗/张稷 30页 quality:standard enrich, - R8366: H21 person-table-scan clean, - 知识量 238,526 → 239,885 (+1,359)


## [2bc4175d1cdb] (2026-05-09 02:51)
**R8288–8295 mid-session: enrich 24页 quality:standard + W5 + H21 + 知识量 230k**

Files: Wiki:, - R8288–R8295 enrich 24页 quality:standard（黑齿常之/王陵/何敞/佛图澄/刘审礼/郑愔/李揆/曹休/孙登/梁习/蹋顿/侯嬴/窦参/鲜于仲通/王珍国/刘玄佐/郭待封/郑众/陆凯/崔寔/傅伏）, - W5 反思（R8294）：全库稳态，2166人待enrich, - H21 person-table-scan（0错误）, - 知识量：229,539 → 230,831（+1,292）, - 全库 quality:standard：4,251 → 4,281（+30）


## [80ba338fa02c] (2026-05-09 02:42)
**R8274–8284 mid-session: enrich 27页 quality:standard + H22 + 知识量 229k**

Files: Wiki:, - R8274–R8284 enrich 27页 quality:standard（桓伊/文钦/樊子盖/刘政会/孙旂/赵季札/宇文深/裴延龄/傅喜/颜良/杨愔/李纲/王弘义/乙浑/长孙翰/仲长统/申阳/刘延/李道古/段志玄/崔珙/祁奚/崔亮/丁仪/刘坦/张延赏/崔圆）, - H22 fix-emdash（0变更）, - 知识量：228,272 → 229,539（+1,267）, - 全库 quality:standard：4,221 → 4,251（+30）


## [430e0744688e] (2026-05-09 02:05)
**R8241–8249 mid-session: enrich 27页 quality:standard + H20/H21/H22 + 知识量 225k**

Files: Wiki:, - 新增 quality:standard 27人物页：李廷珪/薛平/平秦王归彦/王盟/颜师古/李建及/王国庆/到仲举/树机能/李谠/房崇吉/段辽/琅邪王德文/王辩/陆元方/李崇/刘昌/审食其/元万顷/东海王越/永乐公主/苏良嗣/裴方明/盖吴/刘更生/法雄/毛公, - H20 wikilink-pass：0 新链接（R8242）, - H22 fix-emdash：0 处变更（R8245）, - H21 person-table-scan：0 错误（R8249）, - 知识量 K=225,507，standard=4155（+27）


## [fa757fd0d175] (2026-05-09 01:57)
**R8236–8240 mid-session: enrich 15页 quality:standard + W5 反思 + 知识量 224k**

Files: Wiki:, - 新增 quality:standard 15人物页：傅游艺/李艺/赫连定/李洧/隽不疑/韦贤/路隋/庾域/窦后/成济/韦挺/刘虞/豆卢宁/裴贽/刘邦, - W5 R8236 反思：29轮全部accept，全库稳态, - 知识量 K=224,449，standard=4128（+15）


## [ff83b784e88e] (2026-05-09 01:47)
**wiki: mid-session commit — enrich 42页 quality:standard + H21/H22/H20 + 知识量 223k**

Files: 此轮继续批量 enrich 42 个人物词条至 quality:standard，含多轮周期性维护。, Wiki:, - enrich 42页: 袁谭/吐万绪/邓训/令狐整/赵上交/窦轨/张曼成/阎鼎/孟方立/成丹/丘和/折德扆/李流/杜洛周/齐万年/周文/汜祎/封子绘/王骏/葛福顺/张济/武延秀/裴政/应奉/李寿/段龛/崔宏/杨洞潜/张伾/魏豹/袁翻/崔仁师/郑肃/李光颜/王商/周举/李茂勋/卢钧/张玄素/卫温/硃序/阎知微, - H21 person-table-scan（clean）, - H22 fix-emdash（0/50）, - H20 wikilink-pass ×3（R8216、R8223、R8230）, - 知识量 K=221,557→223,344, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [acbad24a0220] (2026-05-09 01:36)
**wiki: mid-session commit — enrich 69页 quality:standard + H20/H22/H21 + W5 反思**

Files: 此轮批量 enrich 69 个人物词条至 quality:standard，含若干轮 H20 wikilink、H21 任职者扫描、H22 破折号修复及 W5 反思。, Wiki:, - enrich 69页: 章仇兼琼/杜希全/杜岸/杜稜/杨津/李充/李纳/李正己/尹子奇/陈宫/丙吉/萧复/公孙卿/桃豹/曹嶷/王令温/薛志勤/田不礼/裴枢/王茂章/陈泰/李巽/奚牧/元岩/虞翻/董璋/贾疋/田邑/刘馥/慕容白曜/王国宝/吕母/赵彦昭/魏元忠/刘放/魏舒/王式/李宝/杨弁/元天穆/曹翔/孔巢父/寻阳王大心/韦温/高瞻/苏颋/苗晋卿/姚洎/万彧/柳惔/召平/独孤盛/杨檦/孔颖达/豫章王嶷/吕諲/宇文盛/田悦/杜弼/毛当/张缵/邓奉/许德勋/刘景先/费穆/长孙道生, - H20 wikilink-pass ×2（R8213、R8216）, - H21 person-table-scan（clean）, - H22 fix-emdash（0/50）, - W5 反思（R8207）, - 修复 build_registry.py 别名类型 bug


## [440364da02b7] (2026-05-09 01:15)
**wiki: R8197 周期发布 — enrich×87 + H22/H21/H20 + 修复 build_registry 别名 bug**

Files: Wiki:, - enrich×87 人物页（R8168-R8196），均加 quality:standard, - H22 fix-emdash×2 轮：0/50+0/50 修改, - H21 person-table-scan×2 轮：无异常, - H20 wikilink-pass×2 轮：0/102+0/72 修改, - 修复 build_registry.py aliases 字符串类型崩溃 bug, - K=219,177，standard=4002


## [e4a8d31b41ca] (2026-05-08 20:22)
**corpus: 新增资治通鉴白话译注版语料（287卷）**

Files: Corpus:, - 新增 白话译注版语料库，共287卷，覆盖周纪至后周纪, - 新增 download.py 下载脚本, - 来源：chinesebooks.github.io，逐句原文+白话译文对照, Wiki:, - 新增 中山王、代州、会稽王、僧怀义、北海王、南徐州、安东将军 等词条, - 新增 云州、南兗州、大宗伯、大长秋、安北将军、安南将军、平东将军、怀州、洺州、绛州、郑州 等词条, - 丰富 僧怀义、大司徒、大司空、梁王肜、秦王俊 等页面 wikilink


## [f0050b218841] (2026-05-07 18:28)
**wiki: 清理 tmp 草稿 + 更新 butler 状态与 recent 记录**

Files: Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [60fd9220136e] (2026-05-07 18:27)
**chore: 忽略 wiki-server.log**

Files: Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [568555a4e425] (2026-05-07 15:28)
**wiki: 发布官职历任列表修正 + 新词条**

Files: - 修正所有官职页面历任列表（build_office_pages.py H21修复）, - 手动修正：飞龙使/翰林学士承旨/兵部郎中/凉州总管/著作佐郎等页面, - 重建 pages.json、backlinks.json、全文索引, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [492de48c94c1] (2026-05-07 15:28)
**butler: 更新日志和技能配置**

Files: Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [e92ebbd0fc5d] (2026-05-07 15:27)
**scripts: H21 人名误提取系统性修复（598条→4条）**

Files: - build_office_pages.py: 大幅扩展名字过滤规则, - _BAD_START 增加廷尉/法律动词（议论逮验断诛覆禁宜问就考执懿斯等）, - _BAD_END 增加 罪狱刑议王用时, - 新增 _BAD_ANYWHERE（于至不军朝入所其还击袭发举伪从召隐等）, - _POSITION_TERMS 增加太尉/中尉/丞相/枢密使/指挥使/士曹/虎牙等, - _COUNTY_PREFIXES 扩展至35个郡望（晋阳/安阳等）, - 3字以上名字若中间含「王」或「侯」视为爵号拒绝, - 新增 _try_strip_prefix()：提取失败时剥离职衔/郡望前缀重验证


## [683e99de181a] (2026-05-07 13:43)
**wiki: R4994 批量发布 — 资治通鉴 enrich-quality×48 + create-page×8 + 多实例积累**

Files: Wiki:, - 新建 财产/棣州/安州/武力/王国/李离/冯宿/孟宗等8页, - enrich-quality 48个概念词条：法律/宗教/经济/交通/官制/礼制等, - 修复大量 concept 页面 type 字段（哲学→concept, 法律→concept等）, - 积累多实例提交, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [88c96651db8e] (2026-05-07 13:18)
**wiki: R4850 批量发布 — 范祖禹 enrich-quality×5(C3) + 多实例积累**

Files: 范祖禹:, - enrich-quality×5: 后宫/专权/吕氏/人主/舍人（补充通鉴记载章节）, 多实例积累:, - 刘恕 discover×8 轮（孝义/樊丰/萧惠开/王伯当/武士彟等）, - 刘攽 enrich-concept×3（臣服/末世/效死）, - 资治通鉴 enrich-quality×7 person + create×4, - 司马光 create×10 概念词条（铜/铁/锡/钢/寸/尺/丈等）, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [cbd35f67d7d9] (2026-05-07 13:09)
**wiki: R4811 批量发布 — 范祖禹 enrich-quality×5(C2) + 多实例积累**

Files: 范祖禹:, - enrich-quality×5: 猜忌/腹心/土地/道路/农业（补充通鉴记载章节）, 多实例积累:, - 多处官制词条 enriched（司徒/司空/太傅/太尉/大司马等）, - 多个人物词条新建（张奋/张敏/王仁恭/荀恺/贾让等）, - 多处概念词条 enriched, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [5f2feb621db7] (2026-05-07 13:01)
**wiki: R4763 批量发布 — 资治通鉴 enrich-quality×16 + 多实例积累**

Files: Wiki:, - 案验/霸业/安土重迁/按辔徐行/八佾/按劾/安北/艾_(概念) enrich-quality, - 北伐/栈_(概念)/峒/素_(概念)/散/颁赏/列栅/鹭_(概念) enrich-quality, - H10 housekeeping-scan + D1 discover-wanted, - pages.json/pages.lite.json 更新, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [ae171f4b942c] (2026-05-07 12:57)
**wiki: R4741 批量发布 — 刘攽 enrich-quality×15页 + 多实例积累**

Files: 刘攽 enrich-quality:, - 新增 历史评价+世系：段颎/高肇/祖珽/李希烈/王凤/苏峻/公孙述/陈馀/邓琬, - 新增 历史评价+世系：杨难当/王彪之/留从效/虞世基/谷永/钟繇, - 新增 历史评价+世系：张重华/封德彝/王晙, - 新增 历史评价+世系：王守澄/王庭凑/穆提婆, 知识量: K=164,402 → K=177,447


## [043636bfcca3] (2026-05-07 12:51)
**wiki: R4719 批量发布 — 司马光 enrich-quality×12 + 多实例积累**

Files: 司马光:, - enrich-quality×12: 马/尚主/阃外/任贤使能/校猎/珂/逃户/气/权相/神爵/积怨/仗下, 多实例积累: 新增一批人物/地名/概念页面，批量 enrich 提升质量


## [c2cf0993519a] (2026-05-07 12:41)
**wiki: R4708 批量发布 — 范祖禹 enrich-quality×15页 + 多实例积累**

Files: 范祖禹:, - enrich-quality×15页：谋反/归附/地理/十六国/弟子/元帝/总管/武备/贤才/京兆尹 + 前序5页, 其他:, - 多实例积累：新页面、历史记录、反链更新等, 共5095文件变更，38302新增，8175删除


## [83af270c5f6c] (2026-05-07 12:36)
**wiki: R4697 批量发布 — 刘攽 enrich-quality×21页 + H20 wikilink-pass + 多实例补充**

Files: Wiki:, - 刘攽 enrich-quality 21页 basic→standard, R4680: 景丹/毛玠/赵破奴, R4692: 王济/谢朓/陆俟, R4696: 雷满/张寔/张遇贤, 及此前: 金日磾/甘茂/盖延/耿恭/郭淮/蒋济/李宝臣/卢毓/刘元进/桓冲/贺齐/陆机/李德林/高闾/郭祚/王平/田丰/谢石, - H20 wikilink-pass增量运行, - 多实例创建新词条、补充概念


## [8df7e2b87aca] (2026-05-07 12:26)
**fix: 全库元数据补充 — 44页frontmatter+1962标签+cat/tags/dynasty修复**

Files: - 修复44页完全缺失YAML frontmatter的问题（均为概念页，含元数据）, - 补充1962页missing label字段（concept/person/place/event/battle/state）, - 修复36个person cat不规范值（官员→谋臣/权臣等）, - 修复83个person缺tags、16个缺dynasty, - 修复42个concept缺tags、48个缺concept_cat, - 修复4个event_type不规范值（坑儒/焚书/白马之盟/赤眉军）, - build_registry.py新增concept_cat字段导出, - 注册表概念数5847→allpages可正常显示concept_cat


## [0c0d4bf717a8] (2026-05-07 12:20)
**wiki: R4653 批量发布 — 刘攽 enrich-quality×12页 + 多实例维护更新**

Files: 刘攽 enrich:, - 富化12页 basic→standard：金日磾/甘茂/盖延/耿恭/郭淮/蒋济/李宝臣/卢毓/刘元进/桓冲/贺齐/陆机, - 每页新增「历史评价」「世系」两节+PN引注, 多实例维护:, - wikilink-pass批量更新, - backlinks/queue/housekeeping同步, K=158,304 pages=11,837 standard=2,647


## [7f34d133cb65] (2026-05-07 12:15)
**fix: concept_cat全量覆盖+注册表导出+YAML修复**

Files: - build_registry.py 新增 concept_cat 字段导出, - 修复4页YAML异常（北伐/币/漕/陂）导致注册遗漏, - 补齐36页concept_cat（单字概念、新创概念）, - 注册表概念数5847 → allpages概念分类可正常显示, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [1604c71adf0b] (2026-05-07 11:41)
**R4532 enrich-quality×12 + registry / knowledge / D1-discover**

Files: 概念词条:, - 升级 quality=standard（黎民/罚作/教导/强兵/元熙/披靡/引咎自责/珠玉/收捕/戎服/招降/建始）, - 标准化 `## 通鉴记载` 结构 + 块引格式 + 管道符相关词条


## [34c675b882d3] (2026-05-07 11:23)
**wiki: 更新元数据（pages.json + knowledge_latest + queue）**

Files: Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [b150cba8d10a] (2026-05-07 11:19)
**R4411 enrich-quality×12 + registry + D1-discover**

Files: Wiki:, - enrich-quality: 田宅/初平/天子/将军/蜂虿/冷/怀柔/寝庙/授节/县令/缧绁/贪鄙 升级 quality=standard, - rebuild registry + knowledge snapshot (K=139322, pages=10939, hit=93.9%), - D1 discover: 发现60条新wanted词条


## [13fc6b6f6a06] (2026-05-07 10:23)
**wiki: R4180 周期发布 — 10950页注册表重建 + K=129,958 + enrich-quality 多轮**

Files: 刘攽 enrich:, - 遣使/虎符/都督/氐(部族)/黄盖/大疫 等 basic→standard, - 张彝/警备/散关/王族/葬礼/段业/王常/黄霸/羊侃 basic→standard, - 新增汉代遣使/南北朝警备/隋唐散关/排抑武人 等章节, 其他实例: 多页创建与富化，butler 日志更新


## [04d8ce63e5a1] (2026-05-07 08:15)
**R3459 司马光 enrich-quality: 死战/规矩/帝位/谏疏/恩惠/殿下/雷电/操行 + 积压清账**

Files: 司马光 R3459:, - 富化 死战·规矩·帝位·谏疏·恩惠·殿下·雷电·操行 8个概念词条（通鉴记载+相关词条）, 积压:, - 包含各实例跨多轮未提交的130个文件更新（词条创建/富化/wikilink）, - pages.json 重建至9979页, - K=100,777（突破10万大关）


## [9c4534c28f0e] (2026-05-07 08:07)
**R3410 司马光 enrich-quality: 决胜/大雪/风角/女乐/剖符/贵幸/游骑/胥吏 + /wiki 发布**

Files: 司马光富化:, - 决胜（运筹决断）, - 大雪（暴雪天气）, - 风角（占候术数）, - 女乐（女子乐队）, - 剖符（符信分封）, - 贵幸（宠幸之臣）, - 游骑（巡逻骑兵）


## [9c2de2e8ece2] (2026-05-07 08:00)
**R3368 司马光 enrich-quality: 屏风/建中/国学/案牍/律历/豪右/敕命/锐士 + late积压**

Files: 司马光富化:, - 屏风（室内障蔽之具）, - 建中（儒家中和理念/年号）, - 国学（中央官学）, - 案牍（官府文书）, - 律历（音律与历法）, - 豪右（豪强大族）, - 敕命（皇帝诏敕命令）


## [27494660051a] (2026-05-07 05:10)
**wiki: R2529周期发布 — enrich-quality×5 + 多实例批量新建丰富**

Files: 刘攽:, - 丰富 旱灾（旱灾与荒政）鄯善（鄯善与东汉西域）, - 丰富 罗艺（罗艺与河北群雄）王延政（王延政与闽内乱）, - 丰富 中书省（中书省与南北朝政局）, 多实例:, - 新建 不孝/台/璧/茵/阁/阙/阼/陛/诬告等概念词条, - 新建 刘据/刘休范/刘怀珍/刘璠/夏侯详/崔道固/田瓚等人物, - 新建 新朝/后汉/陈朝等王朝词条


## [ce8e473d9a7a] (2026-05-07 04:03)
**wiki: 范祖禹 enrich-quality 10轮50页 + H20 wikilink + H17 coverage-scan**

Files: 范祖禹:, - enrich-quality×50: 鲍宣/班勇/曹植/安庆绪/曹洪/度尚/王彪之/卫臻/张章/, 刘封/柳仲礼/程灵洗/崔洪/王郎/崔寔/李愿/田悦/金敞/许善心/赵德钧/, 段会宗/管宁/奚斤/秃发乌孤/武臣/傅弘之/武承嗣/颜师古/郑珏/张玄靓, 及陈玄礼/桓范/廉丹/刘屈氂/沈演之/张寔/田千秋/窦泰/韩麒麟/黑齿常之, - H20 wikilink-pass: 69页491链接, - H17 coverage-scan: 全卷覆盖，零节存根2600+页, - R2072 %37 H17 | R2095 %13 H20 | R2157 %11 发布


## [7f1269f6fca7] (2026-05-07 01:50)
**wiki: 发布轮 R1254 · publish + D1-discover + H10-scan**

Files: Publish round: 自动提交未发布变更，含历史记录、backlinks 更新等。, D1 discover: 发现待建词条（宗室、苏峻之乱等）。, H10 scan: 4076页，2405人物页，501人物stub待富化。, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [0ddf8933b4ed] (2026-05-07 00:04)
**wiki: 新增词条10条（农业/社会迁移/致仕概念）**

Files: Wiki:, - 新增 田事（农业制度）, - 新增 荒田（农业制度）, - 新增 田畴（农业制度）, - 新增 耕种（农业制度）, - 新增 迁居（社会概念）, - 新增 流移（社会概念）, - 新增 迁徙（社会概念）


## [37940dff5360] (2026-05-06 23:36)
**wiki: 批量新增词条+D1发现30条+H17覆盖扫描+范祖禹enrich-quality多轮**

Files: Wiki:, - 新增：刘延孙/刘浚/刘贾/司马子如/周敷/孙腾/宁成/宋威/崔暹/徐度/李元忠/杨愔/段会宗/沈恪/濮阳兴/王根/王神念/王音/甄邯/薛世雄/薛宣/袁枢/袁淑/裴之横/郭子和/陈元康/高德政/高隆之/鱼俱罗/鲁爽/鲍泉/黄揆等, - 丰富：多轮 enrich-quality 共15页（五代十国+南朝+唐末人物）, - 发现：D1发现30条wanted（北周/汉成帝/汉惠帝/楚汉战争等）, - 扫描：H17覆盖扫描（卷141-160侯景之乱区间最低）, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [2c7b7717910a] (2026-05-06 22:50)
**wiki: Butler 批量扩充词条（368新增 + 959更新）**

Files: Wiki:, - 新增词条 368 条（制度/概念/人物/地名/事件类）, - 更新/丰富词条 959 条（补充 PN 引注、内容扩充）, - 重建 pages.json（共 2088 页）, - 更新 knowledge 快照, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [ac29bde0760c] (2026-05-06 22:49)
**chore: 清除 honglou 残留，移植 wiki_commit.sh**

Files: Scripts:, - build_fts_index.py: 硬编码 honglou 路径改为基于 __file__ 的相对路径, - discover_wanted.py: STOPWORDS 去除红楼梦专有词，改为资治通鉴条目, - check_citations.py: docstring/print 更新为资治通鉴；blockquote 过滤从「红楼梦/第X回」改为 PN 格式, - batch_create.py: 删除 books:[红楼梦] frontmatter 字段, - check_size_loss.py / build_wanted_pages.py: 注释中 honglou 引用改正, - compute_quality.py / compute_knowledge.py: docstring 改为资治通鉴, Skills:


## [5e3480529511] (2026-05-06 15:30)
**wiki: 清理过期锁文件，更新 publish.sh**

Files: Butler:, - 删除过期锁文件 round_219.lock、round_220.lock, - 简化 publish.sh（wiki/public 直接符号链接到 docs/wiki/，无需 rsync）, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [712a0d8b819d] (2026-05-06 15:29)
**docs: 迁移静态资源与配置，docs/ + wiki/public/ → docs/wiki/**

Files: Wiki:, - 删除旧路径 docs/css、docs/js、docs/data、docs/plugins（+index.html 等配置）, - 删除旧路径 wiki/public/css、wiki/public/js 等重复路径, - 添加新路径 docs/wiki/css、docs/wiki/js、docs/wiki/data、docs/wiki/plugins, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [447fdacc677e] (2026-05-06 15:28)
**docs: 迁移修订历史路径，docs/history/ → docs/wiki/history/**

Files: Wiki:, - 删除旧路径 docs/history/*.jsonl（551项）及 wiki/public/history/*.jsonl（641项）, - 添加新路径 docs/wiki/history/（合并后单一来源）, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [0984d297c363] (2026-05-06 15:28)
**docs: 迁移词条页面路径，docs/pages/ → docs/wiki/pages/**

Files: Wiki:, - 删除旧路径 docs/pages/*.md（1149页）及 wiki/public/pages/*.md（886页）, - 添加新路径 docs/wiki/pages/（1149页，内容不变）, - 同步 pages.json / pages.lite.json 至 docs/wiki/, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [5d199e5109e8] (2026-05-06 12:46)
**wiki: R201 新建5历史年份词条，更新butler commit频率为每11轮**

Files: Wiki:, - 新增 前260年（周纪五·长平之战，白起坑杀赵降卒四十万）, - 新增 前209年（秦纪二·大泽乡起义，陈胜吴广揭竿而起）, - 新增 公元184年（汉纪五十·黄巾起义，苍天已死黄天当立）, - 新增 公元316年（晋纪十一·西晋灭亡，愍帝肉袒出降）, - 新增 公元383年（晋纪二十七·淝水之战，风声鹤唳大败前秦）, 配置:, - Butler commit频率从每17轮改为每11轮（round%11==0触发publish+discover+housekeeping-scan）


## [100094ffa96d] (2026-05-06 06:20)
**wiki: R18-34 新建91词条，全量wikilink补链，地图插件配置**

Files: Wiki:, - 新建 91 个词条页（战国/汉/三国/晋/隋唐/五代全时间轴）, - 新增地名坐标库 place_coords.json（37处历史地名）, - 长平之战/赤壁之战加 geomap 地图块, - 首页精选词条扩展至 20 张, - 全量 wikilink 补链：119/134 页共 579 条新链接, - 修复 bulk_wikilink.py / check_citations.py 路径（honglou→tongjian）, - 485 页（294卷原文 + 191词条）


## [da029e2b3318] (2026-05-06 05:28)
**wiki: 修复插件系统并引入地图插件**

Files: - 修复 plugins.json 字段名 src→entry（所有插件此前无法加载）, - 注册已有但未激活的插件：footnote、semantic-block、semantic-query, - 从史记 wiki 引入地理类插件：place-map、route-map、geomap, - 补全 plugins.json 元数据（name/version/description）, - 现共 10 个插件全部正常加载, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [506508456ba5] (2026-05-06 05:22)
**wiki: 补充 plugins.json 清单**

Files: Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [1f58ad88e569] (2026-05-06 05:22)
**wiki: 项目配置与管家日志**

Files: Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [1800b04ed640] (2026-05-06 05:22)
**wiki: 构建脚本与本地服务器**

Files: Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [f47085b7636d] (2026-05-06 05:22)
**wiki: 前端核心代码（SPA 路由 / 解析器 / 插件系统）**

Files: Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


---
# AI 简史 (ai-history)
---

共 108 条架构相关提交

## [adb07803cf3c] (2026-05-12 15:52)
**docs: 更新 CHANGELOG 和 README（source-view 增强 + gitignore）**

Files: CHANGELOG.md:, - 新增 2026-05-12 条目：source-view Shiki 高亮、frontmatter 拆分、::: 容器高亮、换行修复, - 新增维护记录：.gitignore 完善 + .gitignore.example, README.md:, - 特性列表新增"源码查看"：Shiki 高亮、frontmatter/容器支持、自动换行


## [b5ff6ff6c91e] (2026-05-12 15:51)
**feat: 强化破折号禁令规则，合并 FIX6 入 HKP31**

Files: CONSTITUTION.md:, - 8.1节标题改为"禁止滥用破折号 / 禁止链式文风", - prose层明确禁止所有 ——，包括修辞性插入, - 新增链式文风（A——B——C——D串联）示例及禁令说明, skills/enrich/SKILL.md:, - 新增"写作文风禁令"节：说明链式破折号问题、修改方法, - 禁止事项补充"禁止万能破折号链式文风", skills/atomic/HKP31-fix-dash-density.md:


## [eed85fee1af4] (2026-05-12 05:43)
**docs: 迁移 affiliation_log.md 至 logs/ 并补充批次4及错误修复记录**

Files: affiliation_log.md → logs/affiliation_log.md:, - 迁移文件至 logs/ 目录, - 更新统计：已标注 414 篇（新增批次4：fix_affiliations.py 修复 71 篇）, - 新增"原子动作"定义与验证方法, - 新增反思过程（2026-05-12）：, - 第一类 Intel 误配（23篇）：根因为 ORG_ALIASES 子串误匹配，列出逐篇修复方案, - 第二类 CSV 格式问题（45篇）：修复为 YAML 数组格式, - 第三类 已知错误条目（3篇）：Cover/Smith/IEEE期刊


## [a703458341b7] (2026-05-12 05:37)
**feat: Butler 新增源G（用户want信号）+ 入队前SCN6质量门**

Files: - 新增任务来源 G：前端"想要此页面"按钮 → POST /api/want → queue.md 顶部 P1, 高于常规 discover_wanted.py 的优先级，不受 trail/explore 比例影响, - P1 优先级判断条件补充用户 want 信号, - 新增 §5.1 入队前质量门（SCN6）：过滤过短词/通用词/corpus命中0次, 人工手动条目（源C/G）豁免过滤, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [20b7957c7b6d] (2026-05-12 05:31)
**chore: 完善 .gitignore 并新增通用模板 .gitignore.example**

Files: .gitignore:, - 新增 wiki/logs/butler/*.lock 忽略规则, .gitignore.example:, - 新增：基于 5 个 wiki 项目（ai-history/three-body/tongjian/shiji-kb/honglou）提炼的通用忽略规则模板, 涵盖 Python、Node、OS/编辑器、运行时锁/日志、私有内容、Claude Code 配置, wiki/logs/butler:, - 删除 round_241.lock、round_242.lock（从 git 追踪中移除，今后由 .gitignore 忽略）


## [0fe7b7da44bc] (2026-05-12 05:26)
**chore: 更新 butler 日志及 recent 日志（R239-250）**

Files: wiki/logs/butler:, - 更新 actions.jsonl（R239-250 操作记录）, - 更新 round_counter.txt（至第 250 轮）, - 删除 round_237/238.lock，新增 round_241/242.lock, wiki/logs/recent:, - 新增 recent.diff.94.jsonl / recent.lite.94.jsonl, .gitignore:, - 新增忽略 site/wiki/wiki-server.log


## [6f4d5717dc74] (2026-05-12 04:59)
**butler: R222-238 enrich-quality批量提升+管道枯竭+发布**

Files: enrich-quality:, - 新增11个标准页面: timeline-textbooks, Actor模型, 信息研究, 噪声信道模型, 布朗, 最小描述长度, 桑代克, 能量函数, 金岳霖, 霍夫, komsomolskaya-pravda, - 新增语料库原文引用节，提升至standard质量, housekeeping:, - R231: HKP10+D1周期性扫描（管道枯竭）, - R236: 全体管道状态检查, pipeline状态:, - enrich-quality: 所有basic≥2h2候选耗尽（仅year-XXXX页面）


## [bcf6626db8a3] (2026-05-12 04:08)
**butler: R189-204 空队列轮次+wikilink-pass+HKP10扫描+发布**

Files: R189: 新增"语言的逻辑句法"(卡尔纳普), R190: 新增"编程语言"(概念页), R191: 新增"分析哲学"(概念页), R192: enrich"语言模型"(basic→standard), R193: enrich"AI控制问题"(basic→standard), R194: 新增"Python"(词条页), R195: H20 wikilink-pass(150页/405链接), R196: enrich"形式化数学"(basic→standard)


## [9d1a91ed7aaf] (2026-05-12 03:44)
**docs: semantic-query 查询语法文档、国家归一化器、页面编写规范**

Files: - 将 cleanNationality / cleanAffiliation 从插件移至 local config，通过 NORMALIZERS 注册表注入, - README 补充完整的查询参数参考（四种 display 模式、group_by、normalizer、computed 字段）, - CLAUDE.md 补充 ::: 块前必须空行的页面编写规范, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [d0f3789ca152] (2026-05-12 03:41)
**butler: R174-186 批量新建词条+全库wikilink-pass+周期维护**

Files: 新建页面:, - 新增 监督学习(concept) / AAAI(organization) / GPT-2(system) / 句法结构(reference) / logical-theorist(redirect), 品质升级:, - 美国计算机学会 basic→standard (ACM出版史/SIGART/年会象棋赛), 错误修复:, - 修复玻尔(Niels Bohr)错误重定向→玻尔兹曼(Boltzmann)，修正3处错误链接, - 补全玻尔/80年代末马萨诸塞大学联合课程 description, 内务维护:


## [8a61f6893955] (2026-05-12 01:16)
**lint: 修复全局单词内链接与重复PN引用**

Files: - HT[[机器学习|ML]] → HTML / SG[[机器学习|ML]] → SGML（4页）, - [[图灵]]奖 → 图灵奖（251处，100+页）, - 重复PN（NNN-PPP）。（NNN-PPP）→ 去重（14处，6页）, - math 插件启用 $...$ LaTeX 定界符支持, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [831bb3f1bd83] (2026-05-12 00:41)
**feat: math 插件支持 $...$ LaTeX 定界符 + 启用 KaTeX 渲染**

Files: parser.js 新增 $..$ / $$..$$ 定界符识别，LocalSettings.js 启用 math 插件，, 贝叶斯推理页公式恢复 $...$ 语法并补充通俗解释章节。, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [bc3ed742f125] (2026-05-12 00:03)
**feat: 补充93篇参考文献affiliation标注 + 更新推断脚本**

Files: - 基于已知知识补充93篇参考文献的 affiliation 归属, - 为期刊、经典著作、科普读物等非机构产出文献跳过标注, - 更新 affiliation_infer.py 推断逻辑（时间感知、机构别名等）, - 重建 pages.json / pages.lite.json 注册表, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [9d21ef0a933f] (2026-05-11 22:07)
**feat: 新增 QUO7-pn-format-lint PN 引注格式全库巡检 + 修复**

Files: 新增脚本检测 9 种 PN 违规模式：, A: 逗号分隔多 PN 在同一括号内（211 处修复）, E: 半角括号（15 处修复）, H: 表格中裸 PN（4 处修复）, 以及 C/B/D/F/I/J 模式检测, 自动修复 330+ 页面，25 处残留需手工处理, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [2b6d6f8562bb] (2026-05-11 21:30)
**chore: 更新 butler 日志及服务器日志**

Files: Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [796a03fd8a64] (2026-05-11 21:29)
**feat: 更新 pn-citation 和 recent 插件**

Files: Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [e1968db6bd89] (2026-05-11 21:28)
**chore: 新增图片资源（人物/系统/概念配图）及来源记录**

Files: Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [c4c02353be1d] (2026-05-11 21:24)
**docs: 更新 /why skill 诊断规则**

Files: Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [00024cbe3149] (2026-05-11 21:22)
**feat: 新增 diff 插件**

Files: Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [ba9ea15e0a5c] (2026-05-11 21:06)
**feat: 新增 semantic-history 插件**

Files: 基于论文 Bao, Ding, McGuinness (ISWC 2009) 实现语义修订历史查询。, - Special:SemanticHistory：按页面类型/作者/变更类型/规模/日期过滤修订记录, - enrich.js：从 summary 前缀推断 changeType，计算 magnitude/sizeDelta, - 注册到 Special 列表；CSS 徽章样式随主题, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [c60648e63c14] (2026-05-11 21:03)
**fix: 修复 AI 系统（type: system）页面中的单词内部 wikilink**

Files: Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [1b18676fe45e] (2026-05-11 20:38)
**feat: 新增 variable 插件，支持页面内 {{varName}} 模板变量**

Files: - plugins/variable/defaults.js：通用系统变量（统计/站点/日期/页面级）, - plugins/variable/index.js：挂 onBeforeRender hook 替换占位符；注册 Special:Variables, - plugins/variable/README.md：变量文档, - local/config/variables.js：本书专属变量（bookTitle/bookAuthor 等）, - special.js：Special:Variables 加入特殊页面索引, - renderer.js：移除临时 hardcode 替换逻辑, - About.md：词条数改用 {{pageCount}}，补充 DeepSeek, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [e81f26b06a29] (2026-05-11 20:30)
**feat: 新增 HKP28 单词内部 wikilink 检测原子动作**

Files: - 新增 lint_partial_wikilinks.py 扫描+修复脚本, - 集成到 build_registry.py 作为自动 lint 步骤, - 新增 HKP28-wikilink-integrity 原子任务定义, - W10 内务整理按功能分类 HKP 任务（格式/内容/链接/扫描/发布）, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [d2068d4ba1b6] (2026-05-11 17:35)
**refactor: 将首页渲染插件从 js/ 迁移至 plugins/ 目录**

Files: 将 home 插件从 site/wiki/js/plugins/home/ 迁移到 site/wiki/plugins/home/，, 与核心 JS 代码解耦。更新 renderer.js 导入路径及 plugins registry。, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [b37fb48acb96] (2026-05-11 17:16)
**docs: 新增build-log构建日志（100+页面）及词条建设工作流**

Files: - docs/build-log/*.md: 为各词条页面生成构建日志，记录质量评估与改进建议, - docs/技术概念词条建设工作流.md: 技术概念词条标准化建设流程, - docs/组织词条建设工作流.md: 组织/机构词条标准化建设流程


## [120fa0cb4d79] (2026-05-11 17:14)
**chore: 配置与工具脚本更新（ESM迁移、wiki-daemon、backlinks自动重建）**

Files: - serve.js: CommonJS → ES Modules，提取 os 模块导入, - wiki.sh: 新增 backlinks.json 自动重建步骤 [2/3], - wiki-daemon.sh: 新增守护进程管理脚本（start/stop/restart/status/log）, - CLAUDE.md: 末尾换行修正


## [567bb6026234] (2026-05-11 17:13)
**chore: 更新butler运行日志（actions/housekeeping/citation/issues/recent）**

Files: - butler 操作日志、维护队列、巡检报告, - 第12轮 recent diff 记录, - wiki-server 运行日志


## [b9866da90d84] (2026-05-11 17:12)
**enrich: 批量维基链接补全 + 质量评级校准**

Files: - bulk_wikilink: 对页面中未链接的概念添加 [[]] 维基链接（如人工智能、神经科学等）, - 清除错误的书名号内链接和无效跨页引用, - 配合 build_registry 重算 quality_score，部分页面质量评级调整


## [fc6bde6a2114] (2026-05-11 17:12)
**chore: 更新站点注册表及索引（新增prose分析字段、质量分重算、新词条记录）**

Files: - pages.json/pages.lite.json: 每页面新增 prose_len/prose_chars/h2_count/pn_count/wikilink_count/blockquote_count 字段，重新计算 quality_score, - backlinks.json/fts-index.json/recent.*: 同步更新, - knowledge_latest/timeline/wanted_pages: 新增知识图谱数据


## [758d5e9116f2] (2026-05-11 17:10)
**refactor: 首页渲染拆分至 plugins/home 插件系统**

Files: - 从 renderer.js 移除 renderHome/buildHomeSections 等首页逻辑, - 新增 plugins/home/index.js 独立插件，初始化时挂载到 core, - 新增 plugins.json 插件清单声明


## [55dc16fe31c4] (2026-05-11 17:09)
**feat: 新增butler skill入口和长段落拆分本地规则**

Files: - .claude/skills/butler/SKILL.md: butler skill 入口定义, - skills/atomic/local/PRE2-split-long-paragraph.md: 本地拆分阈值及例外规则


## [a1a1c3557d72] (2026-05-11 17:08)
**feat: 新增图片管理脚本（add_image.py/batch_fetch_portraits.py），改进build_registry及butler脚本**

Files: - add_image.py: 从 Wikimedia Commons 搜索下载页面主图，注入 frontmatter, - batch_fetch_portraits.py: 批量为人像页面获取肖像图片, - build_registry.py: 增强注册表构建逻辑, - find_unlinked_entities.py: 改进未链接实体发现, - bulk_wikilink.py: 批量维基链接逻辑调整, - build_fts_index.py: 索引构建微调


## [aff9864ae767] (2026-05-11 12:08)
**feat: year页面新增前后年份导航栏（renderer.js + main.css）**

Files: 为 type=year 的词条页面底部添加年份导航：, - renderer.js：新增 mountYearNav()，检测 registry 中前后年份是否存在，, 动态渲染"‹ 年份" / "年份 ›"链接, - main.css：新增 .year-nav / .year-nav-link / .year-nav-sep 样式, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [18bf1ac58ced] (2026-05-11 12:06)
**butler: 新增 year_enricher.py 脚本 + 修正SKILL.md路径 + 更新pages.json**

Files: - 新增 wiki/scripts/butler/year_enricher.py：批量为缺少年份信息的reference, 页面从引用节提取年份并更新 frontmatter year 字段, - skills/butler/SKILL.md：修正 git add 路径（wiki/public/pages → site/wiki/pages）, - pages.json / pages.lite.json：同步多批次 enrich 后的元数据更新, - 2个reference页面小幅更新, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [2c63a48469c2] (2026-05-11 11:52)
**lint: 移除参考文献页面标题重复的blockquote（19页）**

Files: 扫描所有 reference 类页面，修复 H2 标题与紧随其后的 > blockquote, 内容相同的情况（英文标题重复一遍，无意义）。, 规则：标题后 blockquote 应为中英互补（中文标题配英文原题，或反之）；, 若 H2 与 blockquote 文字相同，删除 blockquote。, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [09411fecc1a0] (2026-05-11 11:51)
**enrich: 为所有reference页面补BibTeX块，按参考文献工作流重构**

Files: 批量处理 book/article/chapter/arxiv 类参考文献词条：, - 新增BibTeX代码块（12页通过批量脚本）, - 重构6个butler通用格式页面为工作流标准结构（含完整引用/内容提要/涉及概念/本书引用/关联页面节）, - 同步补全 computability-and-lambda-definability（basic→standard）, 处理后 book/article/chapter/arxiv 类 reference 页面 BibTeX 覆盖率 100%, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [ebdb374c6163] (2026-05-11 11:06)
**enrich: 7个butler新增basic参考文献→standard**

Files: Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [0a2b28926cb0] (2026-05-11 11:02)
**skills: butler迁移到项目skills/目录，新增PRE2原子步骤**

Files: - 删除.claude/skills/butler/（旧入口）, - skills/butler/SKILL.md：精简为通用模板，实例配置移入local/config.md, - skills/butler/local/config.md：补充五位命名管家配置与PN无引注说明, - skills/atomic/PRE2-split-long-paragraph.md：新增长段落拆分原子步骤, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [4795b0b511ac] (2026-05-11 10:09)
**butler: 完成stub人物词条建设 + 引文质检修复**

Files: 人物词条建设：, - 完成所有stub人物词条的标准化建设（9批共约80个词条）, - 斯图尔特·罗素、乔治·罗宾逊等词条重写，清除混入的伯特兰·罗素引用, 格式批量修复：, - 16个词条：修复逗号式PN（014-010,015-039→独立括号）, - 16个词条：修复破折号（——→：，正文非引用行）, - 乔治·罗宾逊：quality改为standard（非重要人物）, 引文质检修复：


## [f8c312d03f95] (2026-05-11 09:21)
**fix: rebuild registry after batch 27 enrichment**

Files: Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [942cf4c92f1d] (2026-05-11 03:59)
**enrich: 新增2个standard参考文献词条+建设工作流+样板build-log**

Files: - 新增 attention-is-all-you-need-c（stub→standard，内容提要+涉及概念+本书引用2条+BibTeX）, - 新增 deep-residual-learning-for-image-recognition（basic→standard，内容提要+涉及概念+本书引用1条+BibTeX）, - 更新 docs/参考文献词条建设工作流.md：纳入BibTeX/涉及概念/build-log/段落长度等规范, - 新增2份对应build-log，含候选概念发现记录, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [ad5de83da10c] (2026-05-11 03:41)
**新增5个standard词条+10份build-log+工作流更新**

Files: wiki词条（第二批5个）：, - 寇扎：遗传编程发明者，霍兰德学生，4节学术思想, - 魏森鲍姆：ELIZA创造者，"创造者的反悔"叙事，4节学术思想, - 本吉奥：深度学习三巨头，词嵌入/注意力机制，4节学术思想, - 鲁梅尔哈特：反向传播/PDP，认知科学桥梁，4节学术思想, - 杨立昆：CNN发明者，命名者与创造者之间的距离，4节学术思想, build-log（共10份，补第一批5份+本批5份）：, - 第一批：萨顿/罗森布拉特/卡尔纳普/塞弗里奇/佩珀特


## [b58041691ce9] (2026-05-11 03:19)
**新增 renderer.js 测试套件（51个用例）**

Files: 测试:, - 新增 site/wiki/js/test/renderer.test.js, - renderNotFound：9个用例，覆盖 DOM 结构、面包屑、标题、hideSidebar、injectWantButton, - renderPage：26个用例，覆盖 parseMarkdown 调用参数、article 挂载、, 面包屑/标题/质量徽章、h1 自动注入、src-tab 链接注入、断链去重、, infobox 显隐、wiki:pageRendered 事件、滚动副作用, - renderHome：16个用例，覆盖路径A（局部更新）/路径B（全量重建）分支、, fullRegistryReady 等待、entityCount 与 SKIP_TYPES 过滤


## [49ac7c53f083] (2026-05-11 03:11)
**补写 build-log：麦卡洛克/皮茨/巴托**

Files: 三个词条于 2026-05-11 升级为 standard，现补充建设日志。, - 麦卡洛克：记录神经元建模/控制论/维纳决裂三条叙事主线，, 及 PN 格式修复和7处段落拆分的处置记录, - 皮茨：记录天才-悲剧叙事框架，卡尔纳普影响线，, 及悲剧型人物叙事策略的改进建议, - 巴托：记录学术转型路径/奖励假设/图灵奖迟来认可三条主线，, 师生对词条写法的改进建议, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [f352c9ddf43b] (2026-05-11 03:03)
**段落拆分+规范文档：麦卡洛克/皮茨/巴托/司马贺/费根鲍姆**

Files: wiki/pages:, - 麦卡洛克：7处段落拆分（传记段412字→3段，§一~§四各1处）, - 皮茨：2处段落拆分（传记段L21/L27）, - 巴托：3处段落拆分（传记段L18/L20，§四L81）, - 司马贺/费根鲍姆：本次无新改动（已在上次提交）, docs/人物词条建设工作流.md:, - 新增第五步（附加）：PN引用格式规范（三种违规格式及检测脚本）, - 新增第五步（附加）：段落长度规范（≤250字硬限/≤150字理想）


## [f548bd2f2269] (2026-05-11 02:08)
**修复5个词条prose层破折号违规，新增FIX6原子动作**

Files: wiki（破折号修复）:, - 辛顿、霍普菲尔德、塞尔、冯诺伊曼、霍兰德：, · 清除prose层所有违规破折号（——），共36处, · 按语义分类修复：句连→句号，引导解释→冒号，, 插入语→逗号，括注定义→"，即...，", · blockquote原文引用层保持不变, skills:, - 新增 skills/atomic/FIX6-fix-emdash.md：破折号修复原子动作


## [e86a4ca1711a] (2026-05-11 01:51)
**原子脚本: 新增人物词条检查清单，更新新建词条指南**

Files: - CHK1: 人物词条第六步普查的完整检查清单, - NEW1: 补充 build-log 记录与结果输出说明, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [d5d63a66730f] (2026-05-11 01:50)
**重构: 插件加载系统与渲染器**

Files: core.js:, - 从 LocalSettings.js 导入 wgSiteName / wgEnabledPlugins / wgDisabledPlugins, - 插件按白名单/黑名单机制加载，核心插件可服务器端禁用, - core.siteName 从配置读取，支持站点名自定义, renderer.js:, - 提取 mountInfobox() / mountPageMeta() 子函数, - document.title 使用 core.siteName 替代硬编码, hero/index.js:


## [575230509c74] (2026-05-11 01:11)
**升级5个人物词条：辛顿、霍普菲尔德、塞尔、冯诺伊曼、霍兰德**

Files: wiki:, - 更新 site/wiki/pages/辛顿.md（stub→standard，24条blockquote，叙事核心"神经网络漫长冬天的守望者"）, - 更新 site/wiki/pages/霍普菲尔德.md（stub→standard，14条blockquote，叙事核心"物理学家的礼物"）, - 更新 site/wiki/pages/塞尔.md（stub→standard，19条blockquote，叙事核心"中文屋的守门人"）, - 更新 site/wiki/pages/冯诺伊曼.md（stub→standard，27条blockquote，叙事核心"AI史的隐形支柱"）, - 更新 site/wiki/pages/霍兰德.md（stub→standard，15条blockquote，叙事核心"进化计算的播种者"）, - 更新 site/wiki/history/辛顿.jsonl、霍普菲尔德.jsonl、塞尔.jsonl、冯诺伊曼.jsonl、霍兰德.jsonl, - 更新 site/wiki/pages.json、pages.lite.json、recent 系列（自动同步）


## [50726124a9b2] (2026-05-11 00:47)
**升级所罗门诺夫词条，香农词条完成 standard 标注**

Files: wiki:, - 更新 site/wiki/pages/所罗门诺夫.md（stub→standard，保留47条blockquote，新增传记/年表/贡献/思想/关系/影响节）, - 更新 site/wiki/pages/香农.md（stub→standard，添加 quality: standard 字段）, - 更新 site/wiki/pages.json、pages.lite.json、recent 系列（自动同步）, - 更新 site/wiki/history/所罗门诺夫.jsonl、香农.jsonl, docs:, - 新增 docs/build-log/所罗门诺夫.md（叙事核心：先知的寂寞与迟到的承认；SKC三角独立发明）, - 更新 docs/build-log/香农.md（追加 SCN5 核查记录，7条未收录均合理放弃）


## [37e9103bea4c] (2026-05-11 00:45)
**升级所罗门诺夫词条，香农词条完成 standard 标注**

Files: wiki:, - 更新 site/wiki/pages/所罗门诺夫.md（stub→standard，保留47条blockquote，新增传记/年表/贡献/思想/关系/影响节）, - 更新 site/wiki/pages/香农.md（stub→standard，添加 quality: standard 字段）, - 更新 site/wiki/pages.json、pages.lite.json、recent 系列（自动同步）, - 更新 site/wiki/history/所罗门诺夫.jsonl、香农.jsonl, docs:, - 新增 docs/build-log/所罗门诺夫.md（叙事核心：先知的寂寞与迟到的承认；SKC三角独立发明）, - 更新 docs/build-log/香农.md（追加 SCN5 核查记录，7条未收录均合理放弃）


## [33c65b77b539] (2026-05-11 00:33)
**新建王浩词条，升级维纳词条至 standard**

Files: wiki:, - 新建 site/wiki/pages/王浩.md（standard，14条blockquote，从零构建）, - 更新 site/wiki/pages/维纳.md（stub→standard，新增传记/贡献/思想/关系节，删除004-038假阳性）, - 更新 site/wiki/pages.json、pages.lite.json、recent 系列（自动同步）, - 新增 site/wiki/history/王浩.jsonl、更新 site/wiki/history/维纳.jsonl, docs:, - 新增 docs/build-log/王浩.md（叙事核心：哲学家的计算机插曲）, - 新增 docs/build-log/维纳.md（发现004-038假阳性，叙事核心：先驱者的边缘化悖论）


## [a7dc783dcedf] (2026-05-11 00:32)
**docs: 为全部 25 个插件补充 README 文档**

Files: 每个插件的 README 包含三节：, - 脚本依赖：构建期所需 Python 脚本（命令、输入、输出、重跑时机）, - 数据依赖：运行时所需静态文件及缺失时的影响, - local config 必须项：导出名、类型、是否必须、示例, 有脚本/数据依赖的插件：, - search：build_fts_index.py → data/fts-index.json, - backlinks：build_backlinks.py → backlinks.json, - pn-citation：build_chapter_map.py → data/chapter_map.json


## [a612d3a252e1] (2026-05-11 00:32)
**wiki: 插件系统拆分 — 从 renderer.js 提取 7 个新插件**

Files: plugins.json:, - 新增 bold-terms、event-linkify、category、page-footer、chapter、source-view、want-button 共 7 个插件注册项, 新插件（plugins/）:, - bold-terms/index.js：页名/别名 DOM 级加粗, - event-linkify/index.js：事件页指定字段自动 wikilink, - category/index.js：分类页与 Special:AllPages 简单列表，拼音首字母由 local config 配置, - page-footer/index.js：onAfterRender 注入类型/标签 footer, - chapter/index.js：章节阅读增强（对话高亮、诗词检测、前后章导航、进度条）


## [74237fe46622] (2026-05-11 00:06)
**新建王浩词条，升级维纳词条至 standard**

Files: wiki:, - 新建 site/wiki/pages/王浩.md（standard，14条blockquote，从零构建）, - 更新 site/wiki/pages/维纳.md（stub→standard，新增传记/贡献/思想/关系节，删除004-038假阳性）, - 更新 site/wiki/pages.json、pages.lite.json、recent 系列（自动同步）, - 新增 site/wiki/history/王浩.jsonl、更新 site/wiki/history/维纳.jsonl, docs:, - 新增 docs/build-log/王浩.md（叙事核心：哲学家的计算机插曲）, - 新增 docs/build-log/维纳.md（发现004-038假阳性，叙事核心：先驱者的边缘化悖论）


## [d81a36e1be18] (2026-05-10 23:52)
**docs: 更新纽厄尔/麦卡锡 build-log，补充工作流规则**

Files: docs/build-log/纽厄尔.md:, - 更新普查数据（18条→26条，句子库命中37个PN）, - 重写叙事核心：编史者悖论（达特茅斯"没什么影响"vs给所有人留下最深印象）, - 记录 SCN5 普查结果：补录5条，放弃11条, docs/build-log/麦卡锡.md:, - 更新普查数据（21条→32条，句子库命中65个PN）, - 重写叙事核心：命名者的悖论（命名划界/形式化执念/历史讽刺）, - 新增关键发现：001-034刺猬与狐狸、006-011神经网络节


## [c7b567ad0971] (2026-05-10 23:48)
**refactor: hero 插件与动画实现分离，动画逻辑移入 local/config**

Files: plugins/hero/index.js:, - 插件改为通用框架，init 接收 localConfig 参数, - 通过 localConfig.buildHeroBackground() 获取背景区 HTML（默认空串）, - 通过 localConfig.startHeroAnimation(setStop) 启动动画（默认无操作）, - 删除插件内的 buildCanvasHtml() 和 startMatrixRain(), local/config/hero.js:, - 新增 buildHeroBackground()：返回矩阵雨 canvas HTML, - 新增 startHeroAnimation(setStop)：矩阵字符雨完整 canvas 动画实现


## [eb96756b9a35] (2026-05-10 23:46)
**refactor: renderer.js 拆分为 6 个插件 + 3 个本地配置**

Files: js/:, - 删除 js/autolink.js（逻辑已并入 plugins/autolink/index.js）, - core.js：插件加载完成后再调用 renderHeroShell，解决 hero 插件时序问题, - renderer.js：移除 ~1000 行已拆出的逻辑，保留通用 DOM 挂载骨架, 新增插件（plugins/）：, - toc/index.js：页面目录，监听 wiki:pageRendered 事件自动构建, - infobox/index.js：信息框，字段配置来自 local/config/infobox.js, - hero/index.js：矩阵字符雨动画 + 首页 Hero 外壳


## [b0d0a58af0cc] (2026-05-10 23:08)
**refactor: recent 修订历史拆为独立核心插件**

Files: plugins/recent/index.js（新增）:, - 新增 recent 插件：renderRecent / renderHistory / renderRevision / renderDiff, - 私有辅助：fmtTimestamp / buildPager / sizeCell / computeLineDiff / renderDiffChunks, - init() 注册 Special:Recent 特殊页 + 挂载 core.renderHistory/renderRevision/renderDiff, js/renderer.js:, - 删除 renderRecent / renderHistory / renderRevision / renderDiff（共 ~357 行）, - 删除辅助函数 buildPager / fmtTimestamp / computeLineDiff / renderDiffChunks, js/router.js:


## [734e65836b4e] (2026-05-10 22:23)
**feat: 分面浏览器拆为独立插件，支持本地配置**

Files: plugins/browse:, - 新增 index.js：分面浏览器插件，注册 Special:AllPages 特殊页, - 分面组由 FACETS 配置驱动（类型/标签/质量/书册均可增删调序）, - 启用时 #?type=X / #?tag=X 自动重定向到分面浏览器预激活对应分面, - 禁用时回退为简单 A-Z 列表（renderAllPagesList）, plugins.json:, - 注册 browse 插件, js/renderer.js:


## [def556c2d604] (2026-05-10 22:19)
**refactor: 类型显示名统一到 local/config/types.js 单一来源**

Files: local/config:, - 新增 types.js：TYPE_LABELS 的唯一权威定义，含内容/结构/系统三类, - 新增 browse.js：分面浏览器插件本地配置（FACETS/PAGE_SIZE/QUALITY_LEVELS）, - 更新 backlinks.js：删除本地 TYPE_LABELS，改为从 types.js re-export, - 更新 semantic-query.js：删除本地 QUERY_TYPE_LABELS，改为从 types.js 别名导出, js:, - 更新 util.js：删除内联 TYPE_LABELS 定义，改为从 local/config/types.js re-export


## [3a122b8250d5] (2026-05-10 22:07)
**新增句子库：build_sentence_index.py + 16章 JSONL 索引（4679条）**

Files: wiki/scripts:, - 新增 build_sentence_index.py：按自然句子边界将章节原文切分为句子单元, 支持普通段落（NNN-PPP-sN）、table 块（rN，r0为表头）、image 块（caption→s1）, wiki/data/sentence_index:, - 新增 001–016.jsonl：16章共约4432个句子单元，作为内容分析的预处理基础数据


## [47b8ced598a8] (2026-05-10 06:48)
**wiki: 构建反向引用索引（3015 条）**

Files: Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [adbd7fda6045] (2026-05-10 04:58)
**fix: 修复麦卡锡 infobox 不显示（description YAML引号冲突）+ 宪法补充规则**

Files: - 麦卡锡.md：description 改用单引号包裹，修复 YAML 解析失败, - CONSTITUTION.md：第五节补充 description 引号规则及血泪教训, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [035608deab26] (2026-05-10 04:56)
**fix: 修正麦卡锡词条多PN格式错误 + 宪法补充案例 + 工作流加宪法前言**

Files: - 麦卡锡.md：将 (001-038，003-001) 格式拆分为独立括号, - CONSTITUTION.md：新增"多PN并列独立括号"规范及血泪教训, - 人物词条建设工作流.md：开头加宪法优先声明, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [3703f37c2c0b] (2026-05-10 03:55)
**config: 同步页面注册表与最近修订日志**

Files: config:, - 更新 pages.json / pages.lite.json：反映各章书名链接编辑后的页面元数据, - 更新 recent.diff.jsonl / recent.lite.jsonl：记录本轮修订操作


## [7ad96e154180] (2026-05-10 03:54)
**docs+scripts: 新增章节书名链接约定文档及脚本扩展**

Files: docs:, - 新增 docs/章节书名链接约定.md：规定章节页《》书名均须 wikilink，无词条显示红色断链，书名内不嵌套人名链接, scripts:, - wiki/scripts/butler/link_refs_page.py：扩展支持章节正文英文书名扫描（--scan-chapters），新增断链页面自动创建功能（--create-dangling）


## [0dd638c110a1] (2026-05-10 02:47)
**新增: Butler 参考文献 wikilink 链接脚本**

Files: - link_refs_page.py: 为参考文献页英文标题自动添加 wikilink, - wikilink_refs.py: 为各章参考文献指南中的人名/概念名添加 wikilink


## [ad5475945a75] (2026-05-10 01:51)
**项目宪法：提炼5个wiki项目共性约定，更新CLAUDE.md引用**

Files: CONSTITUTION.md 涵盖：Append-Only铁律、Git安全操作、PN引注, 系统、Wikilink规范、Frontmatter、Commit规范、JS安全检查等，, 提炼自ai-history/honglou/tongjian/three-body/shiji-kb五个项目, 的血泪教训，供后续项目复用。, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [c5c22c87a443] (2026-05-10 01:50)
**新增: 脚本工具链与技能文档**

Files: 脚本:, - wiki/scripts/batch_person_rebuild.py: 批量重建人名页面, - wiki/scripts/create_person_pages.py: 创建人名页面, - wiki/scripts/link_chapters.py: 章节链接化, - wiki/scripts/link_name_list.py: 人名列表链接, - wiki/scripts/refman.py: 参考文献管理, - wiki/scripts/butler/pn_verify.py: PN 引用核验, - wiki/scripts/publish.sh: 发布脚本更新


## [2ad98495b077] (2026-05-10 01:48)
**重构: Butler 定义拆分至 skills/butler/，精简内联 skill 文件**

Files: - skills/butler/: 新增 SKILL.md + local/config.md, - .claude/skills/butler/SKILL.md: 精简为引用层，减 194 行, - skills/SKILL_W*.md: 去重公共逻辑，总计减 398 行


## [3784c47a1fd1] (2026-05-10 01:47)
**重构: 原子动作定义拆分为独立文件**

Files: - skills/atomic/: 新增 67 个原子动作定义文件（BLK/FIX/HKP/IMG/LNK/MTD/NEW/QUO/SCN 系列）, - skills/SKILL_W2_Butler原子行动.md: 重构为引用 atomic/ 目录，删除 427 行内联定义


## [ce42d83d5b7f] (2026-05-10 01:46)
**记录: 更新 recent 变动日志与 butler 行动历史**

Files: 日志:, - wiki/logs/recent/: 新增 recent.diff/lite 各 3 个日志分段, - wiki/logs/butler/: 更新 actions.jsonl 和 queue.md 行动记录


## [9529b7657f17] (2026-05-10 01:43)
**fix: 清除 [[name]] 重复页面，修复根因防止复发**

Files: 根因:, - discover_wanted.py 的 load_page_ids() 未规范化 [[name]] PID，, 导致断链检测无限误报，Butler 重复创建干净版页面, - add_page.py/edit_page.py 未清洗 slug 中的 [[ ]], - YAML 将 label: [[name]] 解析为嵌套列表，污染注册表, 修复:, - discover_wanted.py: PID 去括号，label 展平嵌套列表, - add_page.py: 新增 _sanitize_slug() 自动去除 [[ ]]


## [dc08f1ea3cfe] (2026-05-09 21:22)
**CHANGELOG: 补充 05-09 插件系统集成与配置本地化记录**

Files: Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [24b0d74b27a6] (2026-05-09 21:09)
**更新 README 项目结构说明，新增 CHANGELOG**

Files: README 补充技能列表、核心功能说明、完整目录结构；, CHANGELOG 追溯记录主要里程碑变更。, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [f347287639bd] (2026-05-09 21:04)
**前端：插件支持本地配置注入（localConfig 机制）**

Files: core.js 插件加载器新增 local config 注入——从 local/config/{pluginId}.js 加载, 项目专属配置，透传给各插件的 init(core, config) 第二参数。, 各插件将硬编码常量改为可覆写的参数默认值，支持按项目定制类型标签、API 路径等。, 新增 site/wiki/local/config/ 下 6 个插件的本地配置入口文件。, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [6728350cfce9] (2026-05-09 20:59)
**从红楼 wiki 移植 msg skill（git 提交消息草稿生成工具）**

Files: msg skill 根据 staged 内容生成中文提交消息草稿，支持无参数（仅分析缓存区）和, 带参数 /msg X（按主题 add 后生成）两种模式。本项目已有的 commit skill 依赖此工具。, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [16b2cbe36b18] (2026-05-09 20:48)
**Skills 路径抽象化：硬编码项目路径移入 local/config.md**

Files: .claude/skills:, - 新建 beaver/local/config.md：含工作目录路径配置, - 新建 butler/local/config.md：含工作目录和 W0-W9 规范位置, - 新建 chapter-scan/local/config.md：含工作目录路径配置, - 新建 editor/local/config.md：含工作目录路径配置, - 新建 serendipity/local/config.md：含工作目录路径配置, - 更新各 SKILL.md：移除硬编码路径，description 去掉项目名，引用 local/config.md, site/wiki:


## [a9adc4564eb0] (2026-05-09 20:16)
**从通鉴 wiki 移植前端分节与四项批量脚本工具**

Files: frontend:, - 更新 renderer.js：renderHome 改为 async，等待 fullRegistryReady，精选词条按人物/系统/概念分节展示, - 更新 renderer.js：buildHomeBodyHtml 接受 sections 数组，生成带标题的分节布局, - 更新 main.css：新增 .home-section-header / .home-section-title / .home-section-sub 分节标题样式, scripts:, - 新增 fix_bad_pn.py：修复多 PN 合并引注格式（顿号/斜线→拆分独立引注）, - 新增 scan_missing_type.py：扫描缺失 type 字段的页面，按 frontmatter 推断类型, - 新增 batch_fix_meta.py：批量填充缺失的 era/field frontmatter 字段（tags 推断）


## [be4a57354d06] (2026-05-09 19:49)
**从红楼 wiki 迁移质检工具链、W3/W4 升级与 W10 子技能拆分**

Files: skills:, - 更新 SKILL_W3：新增"四、类型特化要求"（person/concept/event/system/theory/organization 六类型各级升档标准）, - 更新 SKILL_W4：新增"零、前置门槛"（Step0 溯源验证 + Step0.5 字数损失审查）, - 新增 SKILL_W10c_词汇链接化：H2 任务规范（bulk_wikilink + find_unlinked_entities）, - 新增 SKILL_W10e_原文溯源增补：H4 任务规范（补充PN引注）, - 新增 SKILL_W10f_断链新建条目：H5 任务规范（高频红链建 stub）, - 新增 SKILL_W10l_引文PN一致性：H11 任务规范（发现引文不符，转 W7 修复）, wiki/scripts:


## [3598438720d5] (2026-05-09 19:39)
**从三体 wiki 移植四项工具（beaver skill / 脚本 / 权限配置）**

Files: scripts:, - 新增 compute_knowledge.py：计算非章节页 quality_score 之和（K值），写入 knowledge_latest.json / knowledge_timeline.jsonl, - 新增 build_list_pages.py：按 AI 史时代（1950s-2020s）和类型生成 15 个主题列表页, skills:, - 新增 beaver skill：将任意外部文本转化为结构化 wiki 页面，支持 narrative/fact/skill 三种知识类型，支持永续迭代模式, config:, - 新增 .claude/settings.json：建立 git 操作白名单/黑名单（含 git commit -F /tmp/*），防止误操作


## [63c72bd319b7] (2026-05-09 19:22)
**从史记 wiki 迁移三项技术工具（butler 安全守护 + 链接扫描 + W5 反思框架）**

Files: wiki/scripts/butler:, - 新增 check_size_loss.py：编辑后安全审查，检测关键节丢失和字数骤降（适配 JSONL 历史格式）, - 新增 find_unlinked_entities.py：扫描正文中出现实体名但未加 [[]] 的位置，支持写入 housekeeping 队列, skills:, - 更新 SKILL_W5_Butler反思与自改.md：新增"四、模式识别框架（A-D）"（失败聚集/成功规则化/阈值失调/规模失调），原四五六节顺延为五六七


## [2bb7cab92576] (2026-05-09 02:54)
**math 插件改用 katex.renderToString 替代 DOM renderMathInElement**

Files: onAfterRender hook 直接在 HTML 字符串上渲染 \(...\) 和 \[...\]，, 消除 setTimeout 时序不确定性；移除已不再需要的 auto-render.min.js CDN 引入。, Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [d0f9ecc2f3a3] (2026-05-09 00:23)
**新增 FTS 全文搜索页面、autolink 插件及搜索索引**

Files: Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [fc88a9f1dc7b] (2026-05-09 00:20)
**更新第1章内容、pages.json 注册表及 plugins 配置**

Files: Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [c3365d3eabae] (2026-05-09 00:19)
**更新 local 定制样式和脚本**

Files: Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [a5519f74b9be] (2026-05-09 00:18)
**更新前端核心模块：core、parser、renderer、router 及首页布局**

Files: Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [63b8d0c91c5c] (2026-05-09 00:18)
**新增 FTS 全文搜索索引构建脚本**

Files: Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [6040e89f3beb] (2026-05-08 23:22)
**添加修订历史记录、recent 日志和插件更新**

Files: Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [9de442e299d3] (2026-05-08 23:20)
**更新 local 定制样式和脚本**

Files: Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [8ac3e4467412] (2026-05-08 23:18)
**更新 Butler 技能规范：H0 移植清单、W2 原子行动、W6 标注规范、why skill**

Files: Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [029de521161b] (2026-05-08 23:18)
**新增修订记录脚本：record_revision, backfill_recent, auto_record_revision hook**

Files: Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [35b9f06ecba1] (2026-05-08 22:46)
**将 PN 样式从 main.css 迁移到 local.css，新增 local/local.js，更新前言和 semantic-block**

Files: - PN 标签样式从核心 CSS 移至项目专属 local.css, - 新增 local.js 监听 wiki:pageRendered 事件执行 PN 标注等章节增强, - 修正前言页面格式，semantic-block 插件增加 PN 锚点, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [3a2d4cebdb6a] (2026-05-08 22:42)
**将 PN 标注移至 local 插件，增加 wiki:pageRendered 事件派发**

Files: injectChapterPNLabels 从核心渲染器移到 local.js；renderPage 末尾派发自定义事件供 local.js 监听。, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [ee264fedc21a] (2026-05-08 22:05)
**添加 Wiki 插件系统（10 个独立插件）与图片符号链接**

Files: 新增 backlinks、footnote、geomap、math、place-map、pn-citation、route-map、sealso、semantic-block、semantic-query 等前端插件，以及 site/wiki/images 指向语料插图的符号链接。, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [6d4dd6573b11] (2026-05-08 22:03)
**清理 renderer.js：移除已迁移至插件的 KaTeX 和图片语义块功能**

Files: KaTeX 数学渲染和 wrapFigures 图片语义块已抽出为独立插件，从核心渲染流程中移除。, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [8557d9673fae] (2026-05-08 21:57)
**更新 Butler 技能规范和 PN 标签样式**

Files: - W0 总则微调、W6 标注规范更新, - 新增 H0 移植清单, - 完善 PN 段落号标签样式, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [dc113f89b484] (2026-05-08 20:45)
**重构 Butler 管家系统：引入 PN 引注体系并新增 8 个技能文件**

Files: - 重写 W0 总则，引入 PN（段落号）引用定位系统替代章节引用, - 新增 W2~W7、W9、W10 等技能规范文件, - 更新但管脚本：corpus_search 适配 PN 格式、新增 ln2pn.py 行号-PN 换算工具、compute_quality.py 质量评级, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [7bd3c3467d80] (2026-05-08 19:26)
**扩展章节构建脚本，支持提取非章节页面（前言、参考文献、人名对照）**

Files: 支持从语料自动提取第1~3版前言、参考文献和人名对照等附加章节，并同步更新 pages.json 注册表。, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [839fb631e518] (2026-05-08 19:16)
**添加矩阵雨动画背景并优化首页渲染**

Files: - renderer.js: SVG 神经网络背景替换为 Canvas 矩阵雨动画，支持多语言字符；首页书籍卡片重构；章节列表取消20章上限, - build_chapter_pages.py: 修复含中文弯引号的 description 导致 YAML 解析失败的问题, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [9980edded214] (2026-05-08 19:13)
**从语料自动生成 16 章 wiki 页面及导航目录**

Files: 包含 About.md（关于页面）、目录.md（全书目录页）及第1~16章完整内容页面，由 build_chapter_pages.py 从语料自动提取生成。, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [1200e1d1b609] (2026-05-08 18:50)
**添加章节页面构建脚本：从语料自动提取各章内容并生成 wiki 页面**

Files: 添加 build_chapter_pages.py，支持从语料 MD 提取各章正文、生成 frontmatter 并更新 pages.json / pages.lite.json 注册表。, Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>


## [8738fd56c14d] (2026-05-08 18:05)
**添加 PDF 校勘 skill 并更新语料和文档**

Files: - 新增 skills/SKILL_PDF校勘流程.md — PDF 转 Markdown 完整流程规范, - 更新 docs/PDF转MD工作链条总结.md, - 继续校对语料文本


## [7580b4d2978f] (2026-05-08 12:33)
**用 pdf2txt 结果校对 OCR 并添加 CLAUDE.md**

Files: - 用 pdf2txt 输出校对 corpus/ 语料文本，修复断行和错字, - 添加 CLAUDE.md 项目工作规则


## [26c2a3ceafe6] (2026-05-08 03:36)
**添加 Butler Wiki 管家 skills 定义**

Files: 添加 W0 总则和 W1 探索与队列管理两篇 skill 文档，定义三队列架构、永续进化闭环和周期调度策略。


## [8b5805ddff28] (2026-05-06 21:26)
**添加 wiki 脚本和基础设施**

Files: Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


## [ddda0dd189ed] (2026-05-06 21:25)
**添加 .claude 项目配置**

Files: Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>


