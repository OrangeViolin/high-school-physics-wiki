# Wiki 架构相关提交时间线

## 史记 (shiji-kb)

| 日期 | 提交 | 主题 | 变更文件 |
|------|------|------|----------|
| 2026-05-09 | a2bf8d19 | 新增审计与修复脚本：内容不匹配检测、frontmatter ID 修复、backfill | scripts:, - 新增 audit_content_mismatch.py / v2：检测页面内容与历史记录不匹配 |
| 2026-05-09 | 05c15cca | 更新 Butler 运行日志：行动记录、引用问题、队列与反思 | logs:, - 更新 actions.jsonl（新增 8 条行动记录）, - 新增 citation_issues. |
| 2026-05-09 | a2ce0f74 | 新增 wikilink 修复与页面维护脚本 | scripts:, - 新增 fix_wikilink_backslash.py：修复 wikilink 中多余反斜杠, |
| 2026-05-09 | 8d73fe67 | 更新运行日志：Butler 行动记录、每日日志、反思与最近更新 | logs:, - 新增 467 条 Butler 行动记录（actions.jsonl）, - 更新 housekeep |
| 2026-05-09 | 62e0a448 | 更新 Butler 原子行动目录：新增 audit-completeness 与 refactor 动作 | skills:, - 新增 `audit-completeness` 动作（2 WU）：扫描页面信息完整性, - 新增  |
| 2026-05-09 | a06996c6 | 新增实体索引构建脚本 | scripts:, - 新增 build_entity_concordance.py：构建实体同现索引, - 新增 bu |
| 2026-05-06 | 151a6a1d | 断链修复×65页+30处文内修复 · R12040→12089 | docs/wiki/pages（新建重定向页 ×20）：, - 章节号修正：036→035蔡世家、孙武吴起列传→065、 |
| 2026-05-06 | 130b5cf7 | 断链修复×50页+40处文内修复 · R11988→12038 | docs/wiki/pages（新建重定向页 ×20）：, - 时间线子项：彭越×3/灌婴×2/韩信井陉之战→各自征战时 |
| 2026-05-06 | 36c43a5f | 断链修复×67页+26处文内修复 · R11911→11986 | docs/wiki/pages（新建重定向页 ×25）：, - 章节号修正：058→060三王世家、046→049外戚世 |
| 2026-05-06 | ada2dd48 | 断链修复×27页 · R11884→11910 | docs/wiki/pages（重定向页）：, - 韩王信列传 → 093_韩信卢绾列传, - 淳于髡列传/优旃列传 → |
| 2026-05-06 | b05b6ee5 | 断链修复×40+页 · 实体存根×30 · 章节重定向×10 · R11843→11882 | docs/wiki/pages（章节重定向）：, - 036_郑世家 → 042_郑世家（章号错误）, - 058_五宗 |
| 2026-05-06 | c7de3ec0 | 断链修复×80+页 · 实体存根×50 · 章节重定向×15 · R11736→11841 | docs/wiki/pages（章节重定向 redirect 页）：, - 036_陈涉世家 → 048_陈涉世家（章号 |
| 2026-05-06 | 9419ad42 | 断链修复×30+页 · 实体存根×25 · 章节重定向×6 · R11686→11734 | docs/wiki/pages（章节重定向 redirect 页）：, - 076_廉颇蔺相如列传 → 081_廉颇蔺相 |
| 2026-05-06 | de5ca30d | 语义列表页×7 + 断链修复redirect×9 + 实体页×5 · R11662→11685 | docs/wiki/pages（新建语义查询列表页）：, - 史记工程列表：水利/防御/道路/宫殿，:::query多块 |
| 2026-05-06 | f5edac24 | 高引用页面深度优化：齐/楚/秦/赵/汉/天下/淮 + 七国之乱配图 | docs/wiki/pages:, - 齐：standard → featured（新增姜齐/田齐叙事、马陵之战、稷下学 |
| 2026-05-06 | eab84963 | docs: 新增别名冲突分析文件 + pages.json 同步更新 | docs/data:, - 新增 alias_conflicts.json（别名冲突分析，13677 条记录）, doc |
| 2026-05-06 | 036f507a | 补齐8天工作日志 + 七国之乱页面大幅深化 | logs/daily:, - 新增 2026-04-24 至 2026-05-04 共8天缺失日志（含微信群通知）, d |
| 2026-05-05 | b1554a96 | 知识量快照更新 + W5反思归档 + build_recent.py 写入 db-config | wiki/data:, - knowledge_latest.json: 知识量 809174→808924（生成时间  |
| 2026-05-05 | 3eec9efe | R11630→11641 butler 日志更新（standard→featured ×10页） | wiki/logs/butler:, - round_counter: 11630→11641, - queue.md: |
| 2026-05-05 | c0e11b80 | CLAUDE.md 补共享规则引用 + TODO.md 标记地图功能已完成 | CLAUDE.md:, - 文件头新增跨项目共享铁则引用（shared-rules.md）说明, TODO.md: |
| 2026-05-05 | 6457b4e2 | butler skill 更新多实例支持 + pre-commit hook 路径修复 | .claude/skills/butler/SKILL.md:, - 新增 --instance/--focus 启动参 |
| 2026-05-05 | 6e2955d6 | docs/wiki 符号链接→实体目录首次发布（20001页，featured=1556，知识量=808924） | docs/wiki:, - 删除旧符号链接（原指向 ../wiki/public）, - 新增实体目录，含全部 2000 |
| 2026-04-30 | 8dd51366 | wiki: R10814-10830 premium-upgrade × 13页（子之·荀卿·朱家·王夫人·审食其·吴王刘濞·义帝·穨当·州 | wiki/public/pages:, - premium-upgrade × 13: 子之·荀卿·朱家·王夫人·审食其 |
| 2026-04-28 | ca85d5c0 | wiki: 223 basic/standard别名页→REDIRECT（跨质量层别名清理） |  |
| 2026-04-28 | 76021d62 | wiki: 115 basic/standard别名页→REDIRECT（→standard规范页） |  |
| 2026-04-28 | 7280b977 | wiki: 91 basic别名页→REDIRECT（basic→basic规范页） |  |
| 2026-04-28 | 1f7a1b8f | wiki: 452 basic别名页→REDIRECT（→premium/featured/standard规范页） |  |
| 2026-04-28 | df3dd37e | wiki: 6个quality为空的页面修正（redirect/disambiguation字段规范化） |  |
| 2026-04-28 | 3cf9b095 | wiki: 37 stub别名页改为REDIRECT（→featured/standard规范页） |  |
| 2026-04-28 | 5df55e17 | wiki: 79 stub别名页改为REDIRECT（→premium规范页） |  |
| 2026-04-28 | eb0b23ec | premium-upgrade: 8页 featured→premium（batch 83，R10475-10482） | wiki/public/pages:, - 新增历代评价 南宫括、刘贾、刘良、刘爽、刘孝、刘嫖、公孙遂、公子纠, - q |
| 2026-04-28 | cbb09e61 | premium-upgrade: 8页 featured→premium（batch 82，R10467-10474） | wiki/public/pages:, - 新增历代评价 蔡哀侯、董翳、直不疑、涉何、柴武、杨何、唐姬、司马安, - q |
| 2026-04-28 | e378f593 | premium-upgrade: 8页 featured→premium（batch 81，R10459-10466） | wiki/public/pages:, - 新增历代评价 公子光、兒宽、鲍叔牙、颛顼、韩婴、陈轸、郑缪公、邹忌, - q |
| 2026-04-28 | 6f5d6a87 | premium-upgrade: 8页 featured→premium（batch 80，R10451-10458） | wiki/public/pages:, - 新增历代评价 盗跖、申包胥、王翦、孟贲、孙林父、墨子、商瞿、卫成公, - q |
| 2026-04-28 | 94136614 | premium-upgrade: 8页 featured→premium（batch 79，R10443-10450） | wiki/public/pages:, - 新增历代评价 傅说、韩广、陈皇后、辕固生、赵武、赵始成、苏秦、窦广国, -  |
| 2026-04-28 | d3a75f62 | premium-upgrade: 8页 featured→premium（batch 78，R10435-10442） | wiki/public/pages:, - 新增历代评价 田甲、王朔、张唐、庄助、商纣王、共叔段、公孙诡、公子成, -  |
| 2026-04-28 | d687f0b6 | premium-upgrade: 8页 featured→premium（batch 77，R10427-10434） | wiki/public/pages:, - 新增历代评价 韩嫣、韩宣惠王、陈成公、闽越王郢、郑武公、羊胜、程婴、秦舞阳, |
| 2026-04-28 | e87e5e1b | premium-upgrade: 8页 featured→premium（batch 76，R10419-10426） | wiki/public/pages:, - 新增历代评价 陈胜、刘迁、葛婴、蔡昭侯、薄姬、邓通、邹阳、陈武, - qua |
| 2026-04-28 | e7f4b691 | wiki: standard品质人物页补生平节 R9317-9416 ×100页 | pages:, - 批量补充 standard 品质人物页 ## 生平节（100页）, - 刘氏宗室系列：刘不疑/刘义/ |
| 2026-04-28 | dec2b85b | wiki: standard品质人物页补生平节 R9292-9316 ×30页 | pages:, - 批量补充 standard 品质人物页 ## 生平节（30页）, - 涵盖不害、不识、东郭先生、代王 |
| 2026-04-28 | 97a29a0a | skills: 更新 Butler commit 频率及 WU 目标 | skills:, - W0: 批量 commit 频率 % 17 → % 23，上下文窗口注释同步, - W2: 每轮  |
| 2026-04-27 | 15168c7b | wiki: R8561-8580 expand-content ×20页，K=843149.96 | wiki/pages:, - 新增 ## 生平节：郑吉、郑哀公、郑姬、郑子良、郑季、郑布、郑幽王、郑忠、郑昭君、郑硃,  |
| 2026-04-27 | 5fb2796a | wiki: R8541-8560 expand-content ×20页，K=843067.16 | wiki/pages:, - 新增 ## 生平节：邓都尉、邢夫人、邢山、邢说、邦巽、邯郸午、邳郑、邴显、邴歜、邵信臣,  |
| 2026-04-27 | f7aa1a68 | wiki: R8521-8540 expand-content ×20页，K=842959.57 | wiki/pages:, - 新增 ## 生平节：辛甲、辛胜、辟光、辟兵、辰嬴、边伯、边通、连称、逄丑父、逢丑父, -  |
| 2026-04-27 | 35086a9f | wiki: R8501-8520 expand-content ×20页，K=842862.70 | wiki/pages:, - 新增 ## 生平节：赵贤、赵造、赵郝、赵雍、越人勇、越人蒙、越常寿过、越繇王、路中大夫、路 |
| 2026-04-27 | 82c5fed9 | wiki: R8491-8500 expand-content ×10页，K=842747.22（里程碑：第8500轮） | wiki/pages:, - 新增 ## 生平节：赵王孙、赵王遂、赵疵、赵种、赵稷、赵籍、赵茄、赵衍、赵袑、赵调, bu |
| 2026-04-27 | 4d602fe5 | wiki: R8471-8490 expand-content ×20页，K=842695.74 | wiki/pages:, - 新增 ## 生平节：赵幽缪王、赵广汉、赵弟、赵怱、赵惠王、赵成、赵成公、赵成子、赵成季、赵 |
| 2026-04-27 | 3e37c195 | wiki: R8451-8470 expand-content ×20页，K=842607.37 | wiki/pages:, - 新增 ## 生平节：赵主父、赵亥、赵仓唐、赵他、赵伯鲁、赵何、赵俊、赵偃、赵充、赵光, - |
| 2026-04-27 | a6084d8d | wiki: R8431-8450 expand-content ×20页，K=842533.95 | wiki/pages:, - 新增 ## 生平节：购由、贲生、贲育、贲郝、费中、费仲、费昌、费王、贾举、贾佗, - 新增 |
| 2026-04-27 | 2413cda8 | wiki: R8411-8430 expand-content ×20页，K=842436.94 | wiki/pages:, - 新增 ## 生平节：讙兜、许中翁、许倩、许君、许嘉、许国许君、许延寿、许瘛、许章、许翁孙, |
| 2026-04-27 | 6ddb4ed6 | wiki: R8391-8410 expand-content ×20页，K=842349.82 | wiki/pages:, - 新增 ## 生平节：蟜牛、衡父、衡胡、袁哙、袁生、袁种、裨灶、裨王长、褚大、褚广, - 新 |
| 2026-04-27 | 1ba83397 | wiki: R8371-8390 expand-content ×20页，K=842268.70 | wiki/pages:, - 新增 ## 生平节：薛广德、薛文、蘧瑗、虙戏、虙羲、虞公、虞初、虞君、虞帝、虞帝舜, -  |
| 2026-04-27 | b219364c | wiki: R8351-8370 expand-content ×20页，K=842188.39 | wiki/pages:, - 新增 ## 生平节：蔡宣侯、蔡寅、蔡平侯庐、蔡悼侯东国、蔡成侯朔、蔡文侯、蔡昭公、蔡桓侯、 |
| 2026-04-27 | 83d58bcd | wiki: R8331-8350 expand-content ×20页，K=842080.60 | wiki/pages:, - 新增 ## 生平节：荣如、荣旂、莫如、莫摇、莱侯、菑川孝王、菑川王刘贤、菑川靖王、萧丞相、 |
| 2026-04-27 | 8398ab12 | wiki: R8301-8330 expand-content ×20页，K=841972.46 | wiki/pages:, - 新增 ## 生平节：胡陽、胶东王刘雄渠、胶西缪王刘端、脩己、脩成君、脩成子仲、臣扈、臣胜、 |
| 2026-04-27 | 6098a13c | wiki: R8291-8300 expand-content ×10页，K=841805.29 | wiki/pages:, - 新增 ## 生平节：终古、缪靖侯、罢军、翁孟、翟婢、考公、肥诛、胜客、胜屠公、胡阳, bu |
| 2026-04-27 | 3b3d6fde | wiki: R7025-7039 expand-content×13 晋卿楚汉多类人物生平节补充 | wiki/pages:, - 新增生平节：范皋绎、范蜎、荀寅、荀栎、荀欣、荣伯、荷丈人, - 新增生平节：莒子、莽通、萧 |
| 2026-04-27 | 68368c6d | wiki: R7005-7024 expand-content×18 春秋战国秦汉多类人物生平节补充 | wiki/pages:, - 新增生平节：绮里季、羲和、聂翁壹、考叔、肃灵公, - 新增生平节：胡武、胡毋生、胡衍、胥童 |
| 2026-04-27 | 50971d28 | wiki: R6992-7004 expand-content×13 商周秦汉人物生平节补充 | wiki/pages:, - 新增生平节：申功、疵、盛桥、直相如、石申、硃房、硃虎, - 新增生平节：秦武王后、穆叔、穆 |
| 2026-04-27 | 04b1ce34 | wiki: R6973-6991 expand-content×17 楚熊氏+王氏+西周春秋人物生平节补充 | wiki/pages:, - 新增生平节：熊渠、熊绎、熊延、熊徇（楚国早期君主）, - 新增生平节：燕太子、狐毛、狐突、 |
| 2026-04-27 | f5964b38 | wiki: R6956-6972 expand-content×15 楚汉战国人物生平节补充 | wiki/pages:, - 新增生平节：梁婴父、梁鱣、楚屈匄、楚成王江羋、楚熊严、楚申无宇、樊迟, - 新增生平节：武 |
| 2026-04-27 | 90a80a79 | wiki: R6941-6955 expand-content×15 春秋战国至汉代人物生平节补充 | wiki/pages:, - 新增生平节：景叔、景座、景王太子、景翠、暴胜之, - 新增生平节：曹声公野、曹子、曹戴伯苏 |
| 2026-04-27 | 2b7a4ddc | wiki: R6920-6940 expand-content×18 多字段人物生平节补充 | wiki/pages:, - 新增生平节：彊瞻、当时、当阳君、彭离、御寇、徵舒, - 新增生平节：惠文后、惠公元、戚姬 |
| 2026-04-27 | 6160ab28 | wiki: R6902-6919 expand-content×16 张氏人物系列生平节补充 | wiki/pages:, - 新增生平节：张卬、张丑、张孟同、张寿、张当居、张德, - 新增生平节：张忠、张王、张生、张 |
| 2026-04-27 | ba634898 | wiki: R6869-6901 expand-content×30 人物生平节批量补充 | wiki/pages (共30页新增生平节):, - 功臣列侯: 庄不识/丁义/丁疾, - 春秋战国: 不礼(田不礼)/ |
| 2026-04-27 | 8d418a18 | wiki: R6851-6867 expand-content×5 + premium-upgrade×1 + W5反思 + houseke | wiki/pages:, - 新增生平节: 菑川懿王/陈申公/公孙敢/傅则/蔡景侯, - premium-upgrade |
| 2026-04-27 | 61b595c0 | config: wiki-server.log 移出版本库 + pages.json 更新 | .gitignore:, - 新增 wiki/logs/wiki-server.log 排除规则, wiki/logs: |
| 2026-04-27 | fdded1a0 | history: 全量迁移 history/*.json → history/*.jsonl（20226 页） | wiki/public/history:, - 删除 20226 个 .json 文件（revisions 倒序 JSO |
| 2026-04-27 | 202f44f8 | scripts: build_plugins.py 去除逐插件打印输出 |  |
| 2026-04-27 | aaf96ce5 | scripts: history 迁移为 JSONL 格式（后端全面升级） | wiki/scripts/butler:, - 新增 migrate_history_to_jsonl.py：一次性迁移 |
| 2026-04-27 | 97297f11 | docs: recent.json→recent.jsonl 文档全面更新 + 117注疏补充 section | wiki/doc:, - README.md、frontend.md、recent-log.md 全面更新：recent |
| 2026-04-27 | b0e28b19 | skills: W8 更新 recent.json→recent.jsonl 引用 | skills:, - SKILL_W8_精品页建设方法论.md 更新 git add 示例中的 recent.json  |
| 2026-04-27 | 4faf1956 | scripts: rebuild_recent.py 适配 recent.jsonl + 补入4页最新修订 | scripts:, - rebuild_recent.py 重构：切换为 JSONL 格式读写，排除 content 字 |
| 2026-04-27 | f6bfe93d | butler日志 · R6820-6822 + W5反思×2 + 归档批次×2 | wiki/logs/butler/actions.jsonl：, - R6820 expand-content 殷契（f |
| 2026-04-27 | 874ff72b | skills: 新增 /commit 分组提交助手 + msg/W0/W10v 更新 | .claude/skills/commit/SKILL.md（新增）：, - /commit 技能：按内容领域分组处理变 |
| 2026-04-27 | a547f145 | scripts: recent.json→recent.jsonl 迁移 + 117三家注 anchor 匹配脚本 | wiki/scripts/butler/record_revision.py：, - recent.json 改为 re |
| 2026-04-27 | 08950ddb | 修复 Windows checkout 非法路径（issue #97） | wiki/public/pages + history（82个 git mv）：, - 去除 Fact/Skill 前缀 |
| 2026-04-27 | f87d7daf | expand×17（R6410-6425）+ 2×消歧义 + 周元王/周匡王/孟懿子/解扬/宋桓公等人物页 | wiki/public/pages:, - 新增/扩写 周元王·周匡王·孟懿子·宋哀公·宋桓公 等东周春秋人物, - 新 |
| 2026-04-27 | 3741db15 | expand×16（R6359-6374）卫皇后/田成子/太戊午/徐尚/吕须/齐晏孺子/王廖/子纠/临江哀王/卫太子/赵隐王/周灵王/卫女/ | wiki/public/pages:, - 新增生平节×16，person质量页全量扩写（quality:standar |
| 2026-04-27 | 19556661 | 新增expand×17（姬辄/吴臣/三父/鞠/田会/冥/句望等）+REDIRECT×1（诡诸→晋献公）· R6299-6306 Butler | wiki/pages:, - expand 姬辄：卫出公辄·父子争位·孔子正名论背景, - expand 吴臣：长沙成王 |
| 2026-04-26 | 3c6bc7ae | 插件加载顺序重构：semantic-block 提前（load_order 55→40）；scan_plugins.py 按 load_or | wiki/public/:, - 更新 plugins.json：semantic-block 移至 math 之后、b |
| 2026-04-26 | b0469c77 | 调整插件注册顺序，保证route能渲染 | wiki/public/plugins/:, - 更新 footnote/index.js：移除 isEnabled() |
| 2026-04-26 | d20ee304 | 新增 geomap 图钉地图插件；项羽分封地图页；地名坐标修正×6 | wiki/public/plugins/:, - 新增 geomap/index.js：::: geomap 块渲染，多 |
| 2026-04-26 | 8d98e091 | 新增 wiki-daemon.sh 守护进程管理脚本；.gitignore 排除 subprocess 目录 | wiki/:, - 新增 wiki-daemon.sh：Wiki 服务守护进程管理（start/stop/restart |
| 2026-04-26 | be412a64 | 新增 /enrich 和 /quote 插件 Skill（页面质量升级与引文补全） | .claude/skills/enrich/:, - 新增 SKILL.md：/enrich PAGE [目标档] 触发 |
| 2026-04-26 | 5f044d2b | 纠错-实体分类×2 + 伍子胥成语标注（040/066/096/101） | chapter_md/:, - 修复 040_楚世家：〖@蔡哀侯|蔡国蔡哀侯〗→ 〖@蔡哀侯〗（消歧义页已合并，改为规范 |
| 2026-04-26 | 73afcbbe | Butler 调度升级：WU 上限、新动作、delete_page 改造、registry 增强 | skills/:, - 更新 SKILL_W0_Butler总则.md：, · 新增 invocation 启动强制检查 |
| 2026-04-26 | 1912870e | 新增时间线页建设规范与"详细参见"配套 skill（H25/W10x-y） | skills/:, - 新增 SKILL_W10y_时间线页建设.md（H10y）：, · type=timeline  |
| 2026-04-26 | 5500592e | 精品页标准调整：featured 去掉配图门槛；曹参页散文丰富 | skills/:, - 更新 SKILL_W3_Butler质量标准.md（v0.5）：, · featured 不再要 |
| 2026-04-26 | 8303da31 | 谭图地名索引补充 crop 坐标；修复逢泽错误配图；夏全图限制说明 | corpus/谭图/:, - 更新 place_index.json：为三山、中人、刚平等地名条目补充 crop 坐标和 |
| 2026-04-26 | d22e0395 | 新增名物实体与姓氏数据导入脚本；修复材官蹶张重复条目 | wiki/scripts/:, - 新增 import_mingwu.py：名物实体 append-only 导入, · |
| 2026-04-26 | 82cf7966 | 反思目录迁移至 wiki/memory/，新增 W5 反思文件×13 + 编辑报告×8 | wiki/memory/reflections/:, - 新建目录（迁移自 wiki/logs/butler/refle |
| 2026-04-26 | 484cad47 | 三家注分发脚本与分发记录（14042条注释 → 74%到实体页） | scripts/:, - 新增 import_sanjia_to_entities.py：按锚点实体分发三家注到 wik |
| 2026-04-26 | 9c17018e | 新增战争索引 append-only 导入脚本 | scripts/:, - 新增 import_war_index.py：将 wars.json 中的 war_id /  |
| 2026-04-26 | e84f1bb7 | 新增 /map 技能与 route-map 坐标脚本（H24 地图工作基础设施） | .claude/skills/map/:, - 新增 /map 技能（SKILL.md + map_page.py +  |
| 2026-04-26 | edd44da7 | H23 综合批量发布：征战时间线×13 / 地名页×170+ / 谭图配图×52 / 插件 README×7 | wiki/pages:, - 新增 征战时间线页×13（韩信/项羽/卫青/霍去病/李广/灌婴/英布/周勃/曹参/彭越/樊 |
| 2026-04-26 | dd076adb | H23 地图批量 R6035-6051：新增谭图配图×49页 | wiki/images:, - 新增 49 幅历史地图截图（谭其骧《中国历史地图集》）, - 覆盖地名：新秦中/浙江/济 |
| 2026-04-26 | d42c7474 | 新增REDIRECT×3（项王/相如/顷襄王）+扩展×3（太子建/阳虎/冒顿）+W14洞察队列 · R5851-5857 内务整理 | wiki/public:, - 新增 REDIRECT：项王→项羽（17处断链）、相如→蔺相如（17处）、顷襄王→楚顷襄 |
| 2026-04-26 | 5e32f3f4 | 新增REDIRECT×3（吕后/周公旦/刘盈）+链接化×4（二世皇帝/分封制/北地/三家分晋）· R5841-5847 H2/H5 内务整理 | wiki/pages:, - 新增 吕后.md → [[吕雉]] REDIRECT（修复77处断链）, - 新增 周公旦 |
| 2026-04-26 | 9ffdbe80 | 新增 7 个内务整理脚本并同步更新 W6/W10/W11-W14 系列 skill | wiki/scripts/butler（新增）:, - build_sentence_index.py：W13 句子索引 |
| 2026-04-26 | 1ba75d7b | 新增 fetch_image.py：为精品页从 Wikimedia Commons 搜索并下载配图 | wiki/scripts/butler:, - 新增 fetch_image.py：按页面类型（person/story |
| 2026-04-26 | 21a9dc07 | 新增 wiki/doc/idea.md：用户灵感记录文件，Butler 每轮自动读取并执行待处理想法 | wiki/doc:, - 新增 idea.md：Butler 可执行的灵感队列，支持 [ ] 待处理 / [x] 已完成 |
| 2026-04-26 | 0b49414b | 重构 Butler 反思循环：W5 触发改为 round mod 29 强制机制，新增字数损失审查 | wiki/scripts/butler:, - 更新 PROMPT.md（v2.1→v2.2）：W5 触发从"≥20条未 |
| 2026-04-26 | c27d9e49 | featured-upgrade×9页（卫灵公/孙叔敖/宋义/文种/智伯/燕太子丹/秦献公/秦穆公/穰侯）+ 精品页 skill 更新 | wiki/public:, - 升级 9 页 quality: standard → featured（卫灵公/孙叔敖/ |
| 2026-04-26 | 40100d94 | 新增五级质量评估体系（stub/basic/standard/featured/premium）及自动化计算脚本 | wiki/scripts:, - 新增 compute_quality.py：自动计算并写入每个 wiki 页面的 qu |
| 2026-04-26 | 7910bd62 | recent 日志扩容并补齐 size_before 字段，新增 build_recent.py 构建 SQLite 数据库 | wiki/logs/recent:, - 更新 recent.1–47.jsonl：全部历史记录补齐 size_befo |
| 2026-04-26 | 49b27617 | 升级两个实体导入脚本：引文格式改为 pn-citation 格式，新增 --force 覆盖参数 | kg/entities/scripts:, - 更新 import_person_wiki_batch.py：新增 ch |
| 2026-04-26 | 2a0f5245 | R5798→5813：premium-upgrade ×16页 + commit R5814 | wiki/public/pages:, - 新增跨章节互见节：季康子/韩嫣/邹阳/石奋/李蔡/赵括/卫康叔/赵武灵王,  |
| 2026-04-26 | 2a68df88 | R5764→5779：premium-upgrade ×16页 + 跨章节互见×16组 | wiki/public/pages:, - 新增 跨章节互见 节：孙膑、刘赐、秦孝文王、晋厉公、老子、栾布, - 新增  |
| 2026-04-26 | 358ee9d3 | R5644→5661：premium-upgrade ×17页 + skill更新（多章节互见） | wiki/public/pages:, - 升级 featured: 田蚡、梁孝王、田荣、楚平王、仲由、齐景公、樊哙、子 |
| 2026-04-26 | 3a11e4d4 | R5322→5338：expand×26页 + redirect×16页 + registry重建 | wiki/public/pages:, - expand-content: 颛顼/侯生/陈留/泗/齐孝公/郑襄公/殽/卫 |
| 2026-04-25 | c242048b | R5254→5270：全库元数据批量完善×万页+孤立overview全覆盖×113页+year相关章节×622+expand×2 | wiki/public:, - 新增/更新 description：taishigongyue×126页、sanwen× |
| 2026-04-25 | a70fee32 | R5215→5240：君号全库标注×79条+AllPages君号过滤修复+pn补全×5400页+history重算×3578页 | wiki/public/pages:, - 新增 君号条目页×6（type=jun）, - 更新 person/offi |
| 2026-04-25 | a1aa2e8b | 新增 H21首页精品页升级 Skill + W2原子行动目录重构（WU批量模式） | skills:, - 新增 SKILL_W10u_首页精品页升级.md（H21任务：扫描首页页面、逐页质量核查、补图/补 |
| 2026-04-25 | 1797c423 | R5042→5049：housekeeping×7轮 + 假阳性标记×11组 + REDIRECT冯唐论将——识将知人之道 | butler:, - R5042-5048 actions.jsonl 追加7条记录, - round_counter. |
| 2026-04-25 | 3ea8851f | R5016→5041：add-pn-sourcing ×26页，find_unsourced队列清零 | wiki/logs/butler:, - queue.md 简化重置（用户操作）, - R5016-5041：为以下26 |
| 2026-04-25 | 51e6913f | R4999→5015：add-pn-sourcing ×13页 + 新增 recent.html/sqlite | wiki/logs/butler:, - R4999-5015：为曹丘生/曹伯阳/曹共公/曹叔振铎/李太后/梁共王/梁平 |
| 2026-04-25 | 17d72b5c | R4995→R4998：add-pn-sourcing ×3 + queue清理 | wiki/logs/butler:, - 标记5条cite-doc-report假阳性（秦始皇/韩信/张良/司马迁/孔子 |
| 2026-04-25 | ce28f542 | 新增 wiki_size_drops 分析 + fix_citation_blocks 脚本 + 前端文档更新 | labs:, - 新增 wiki_size_drops.tsv：451条页面体积骤降记录（REDIRECT合并导致），含 |
| 2026-04-25 | 3bc24baa | R4950后续：add-event-timeline补录修订 + 76个wiki页面内容更新 | wiki/public/pages（76页）:, - 更新 三晋/上官大夫/上官桀/东周/东囿公/东海王摇等人物页（生平 |
| 2026-04-25 | 27017de4 | Butler 改为永续 loop agent：新增 /butler skill，W0 明确循环语义与暂停条件 | .claude/skills:, - 新增 .claude/skills/butler/SKILL.md：项目级 /bu |
| 2026-04-25 | a28c4d47 | 重构 labs/map：拆分 CHGIS 与地图集预处理为独立子目录 | labs/map:, - 新增 README.md：说明 chgis/ 和 atlas_preprocess/ 两个子项 |
| 2026-04-25 | e77e41cf | 新增 footnote 插件 + 重构 Special 页路由系统 | wiki/public/plugins/footnote:, - 新增 index.js：脚注插件，受 Settings |
| 2026-04-25 | 8a222258 | 新增W10子SKILL体系：H2-H20各任务类型独立规范文件（17个），重写W10为质量迭代主循环 | skills:, - 重写 SKILL_W10_Butler内务整理：从执行文档改为总调度循环，含6项健康度指标、H1- |
| 2026-04-25 | 6dad6be6 | 重构Butler自学习体系：新增W13/W14，扩展W10内务类型至H20，重写W0永续进化闭环 | skills/W0:, - 重写进化闭环图（单线→多路反馈，含三队列输入、W5/W9/W11/W13/W14反馈路径）, |
| 2026-04-25 | aa18c45a | R2500→2533 add-event-timeline × 34轮（卫青/梁孝王/陈馀/窦婴/李广等29页添加生平大事） | wiki/public:, - 29 个人物页添加生平大事区（卫青21条/陈馀12条/梁孝王15条/李广13条/窦婴13 |
| 2026-04-25 | 8f043d75 | R2466→2499 add-event-timeline × 34轮（尧/商鞅/袁盎/姬旦/公孙弘/黄歇等28页成功添加生平大事） | wiki/public:, - 28 个人物页添加生平大事区（含尧19条/商鞅15条/袁盎15条/公孙弘13条/黄歇14 |
| 2026-04-25 | 16ce6d6a | R2436→2465 add-event-timeline × 30轮（英布/曹参/周勃/白起/周亚夫等15页成功添加生平大事） | wiki/public:, - 15 个人物页添加生平大事区：英布/曹参/周勃/周亚夫/白起/蒙恬/章邯/灌婴/夏侯婴/ |
| 2026-04-25 | c89d701e | R2419→2435 add-event-timeline × 17轮（管叔/田儋/王翳/李少君/齐顷公等5页成功添加生平大事） | wiki/public:, - 5 个人物页添加生平大事区：管叔/田儋/王翳/李少君/齐顷公, - 更新 pages.j |
| 2026-04-25 | 3e587249 | R1942→2418 person/event页批量丰富476轮×17轮清账（K: 279,029→279,400，+371） | wiki/public:, - 丰富 526 个页面（person/event/place/concept 等类型）,  |
| 2026-04-24 | d6b17310 | 写入append-only原则至CLAUDE.md/W0/W2 | CLAUDE.md:, - 新增 §3「严禁替换已有内容（Append-Only原则）」, - 明确规则：节/字段不存在 |
| 2026-04-24 | 51df695b | 新建20国诸侯世系表，K=266946，links=98.6% | wiki/pages:, - 新建 晋成侯/晋孝侯/晋穆侯等 21 个晋国早期君主页（butler R1768积压）,  |
| 2026-04-24 | eb0bc2d3 | R1702-R1717 butler：新建13页（人物）+ 别名补全 + K=261854 links=98.5% | wiki/public/pages:, - 新增 孔氏（西汉南阳大铁商，129章）, - 新增 常頞（秦将，开辟五尺道， |
| 2026-04-24 | d98e02c0 | R1684-R1701 butler：新建20页（人物）+ K=261229 links=98.5%↑ | wiki/public/pages:, - 新增 文君（卓文君，司马相如之妻，117章）, - 新增 开章（淮南王谋反关 |
| 2026-04-24 | d07c4487 | R1667-R1683 butler：新建14页（人物）+ K=260193 links=98.4% | wiki/public/pages:, - 新增 嬓（战国田单列传背景人物，082章）, - 新增 张尚（西汉楚相，七国 |
| 2026-04-24 | 640fb7ee | R1650-R1666 butler：新建9页（人物）+ W11类型审计 + K=259464 links=98.4% | wiki/public/pages:, - 新增 常山宪王（汉景帝子刘舜，059章）, - 新增 少姬（管仲之爱妾，06 |
| 2026-04-24 | c1acf7a4 | R1633-R1649 butler：新建16页（人物）+ K=258998 links=98.4% | wiki/pages:, - 新建 张子卿（吕后宠信大谒者，田生游说对象）, - 新建 定国（燕王，乱伦被诛，燕国除为郡 |
| 2026-04-24 | 38e637b7 | R1616-R1632 butler：新建14页（人物）+ 别名补全 + K=258417 links=98.4% | wiki/pages:, - 新建 齐中御府长信（仓公医案患者，热病气）, - 新建 邢说（楚汉战争楚将，靳歙击破） |
| 2026-04-24 | 63c115b2 | R1599-R1615 butler：新建17页（人物）+ 别名补全 + K=257800 links=98.3% | wiki/pages:, - 新建 虮虱（战国韩太子之争失败者，在楚为质）, - 新建 韩景侯（战国韩君，名虔，伐郑取雍 |
| 2026-04-24 | 11542928 | R1582-R1598 butler：新建11页（人物）+ K=257126 links=98.3% | wiki/pages:, - 新建 硃英（春申君食客，预警李园之祸）, - 新建 王齮（战国秦将，围邯郸使子楚逃归） |
| 2026-04-24 | 359ff7fc | R1565-R1581 butler：新建9页（人物）+ W11审计通过 + K=256526 links=98.3% | wiki/pages:, - 新建 霍嬗（冠军侯，霍去病之子）, - 新建 籍福（武安侯田蚡亲信，调停人） |
| 2026-04-24 | 9f03d306 | R1548-R1564 butler：新建17页 + 多处别名补全 + K=256036 links=98.3% | wiki/pages:, - 新建 燕文侯（苏秦在此获资助出使六国）, - 新建 靳尚（楚怀王佞臣，受贿释放张仪） |
| 2026-04-24 | d3ebc534 | R1531-R1547 butler：新建17页 + 多处别名补全 + K=255401 links=98.3% | wiki/pages:, - 新建 卫平（宋元王时卜者）、宋元王（龟策列传）, - 新建 季平子（鲁国三桓，驱逐鲁昭公） |
| 2026-04-24 | c7b299db | R1514-R1530 butler：新建13页 + W11修复127事件页frontmatter + K=254805 | wiki/pages:, - 新建 韩辽、乌骓（匈奴使节；项羽爱马）, - 新建 韩公叔（战国韩大臣）、丁义（宣曲侯功臣 |
| 2026-04-24 | 06043bfa | R1497-R1513 butler：新建17页（人物/概念）+ K=254104 links=98.2% | wiki/pages:, - 新建 赵歇（秦末赵王，张耳陈馀拥立，被韩信所俘）, - 新建 江充（汉武帝时酷吏，以巫蛊之 |
| 2026-04-24 | 02e1b11f | 新增 section_pn_index：各章节小节首段 PN 索引，并更新 sections_data | data:, - 新增 section_pn_index.json：各章节各小节标题 → 首段 PN 的映射（2778行 |
| 2026-04-24 | 57b03998 | 001五帝本纪：删除2处多余的 ::: 分隔符 | chapter_md:, - 删除 [19] 段后的 ::: 分节符, - 删除 [20.3] 段后的 ::: 分节符 |
| 2026-04-24 | 991b20a0 | 删除 wiki revisions 数据及相关脚本（迁移/废弃） | data/wiki/revisions:, - 删除 25个页面的编辑历史 .jsonl 文件（黄帝、孔子、刘邦、周文王 |
| 2026-04-24 | 04abf916 | 新增 labs/db-in-browser：浏览器端 SQLite 数据查询实验原型 | labs/db-in-browser:, - 新增 README.md：实验说明文档, - 新增 db/build.py |
| 2026-04-24 | 53046e3d | R1140-R1156 butler：新建16页（地理/人物/邦国/redirect）+ K=128132 | wiki/pages 新增地理(place):, - 方与（楚汉沛地，曹参/周勃征战）, - 柯（管仲柯地守信典故） |
| 2026-04-24 | c5e4b5d0 | 新增韵文导入脚本，build_registry 支持 essay_type 字段 | wiki/scripts:, - 新增 import_yunwen.py：从 data/yunwen.json 批量导入 |
| 2026-04-24 | 8d2bbfc5 | R1135-R1139 butler：新建5页（地理/概念）+ K=127517 | wiki/pages 新增:, - 明堂（concept，天子礼制建筑，汉武帝封禅）, - 河西（concept，吴起守 |
| 2026-04-24 | a86403fb | R1118-R1134 butler：新建18页（地理/邦国/人物）+ K=127388 | wiki/pages 新增地理(place):, - 婴→夏侯婴（redirect）, - 上党（长平之战导火索，天下之 |
| 2026-04-24 | 8ca2e387 | R1089-R1117 butler：新建27页（地理/人物/概念/消歧）+ K=126792 | wiki/pages 新增地理(place):, - 陶（定陶，范蠡陶朱公/穰侯封陶）, - 陇西（李广故乡，秦汉西北边 |
| 2026-04-24 | 5e182643 | 调整 wiki 导航栏与首页搜索框布局 | wiki/public/css:, - 新增 .topnav-inner（max-width:960px 居中容器），t |
| 2026-04-24 | 7cf5fd2f | R1072-R1088 butler：新建12页（地理/州郡/封国）+ K=122992 | wiki/pages:, - 新增 曲沃（place，曲沃之乱，晋国旁支代翼）, - 新增 栎阳（place，秦献公迁都 |
| 2026-04-24 | 4d4245c9 | 将 recent 归档路径从 wiki/public/log/ 迁移至 wiki/logs/recent/ | wiki/scripts/butler/:, - 更新 record_revision.py：LOG_DIR 改为 RO |
| 2026-04-24 | c1cebfba | R998-R1071 butler：新建45页（地理/人物/概念）+ K=122344 | wiki/public/pages:, - 新增地理页：河/江/淮/海/山川/东海/东国/山东/河南/雍/沛/丰/砀/晋 |
| 2026-04-24 | e60a3c9e | 优化 wiki 首页加载速度：gzip 传输 + 去除冗余字段 + 插件并行加载 | wiki/server:, - 新增 serve.py gzip 动态压缩（对所有 .json 请求，按 Accept- |
| 2026-04-24 | ab4f40d2 | 重构 recent.json 为滚动窗口设计，确保前端始终可显示 500 条修订记录 | wiki/scripts/butler/:, - 更新 record_revision.py：WINDOW_SIZE=6 |
| 2026-04-24 | d6ec6478 | 修复AllPages翻页404 + H4溯源增补49页 + 知识量K=120915 | wiki/public/js:, - 修复 router.js：Special:AllPages?page=N 翻页链接 |
| 2026-04-24 | c2faf224 | 迁移 wiki Butler 日志路径：logs/wiki_butler → wiki/logs/butler，新增 memory 系统和  | 日志迁移:, - 删除旧目录 logs/wiki_butler/（含 actions/failures/queue/re |
| 2026-04-24 | 428538ea | R951 H4溯源增补×8（最终批次，H4池清零）+ 提交 | wiki/public/pages:, - 溯源增补 伯夷叔齐→[周本纪,孔子世家,伯夷列传], - 溯源增补 司马迁→ |
| 2026-04-24 | 6e8bfbb0 | R950 H4溯源增补×3 + 定期提交（R950=950%5==0） | wiki/public/pages:, - 溯源增补 齐襄王→[孟子荀卿列传,孟尝君列传,穰侯列传,范睢蔡泽列传], - |
| 2026-04-24 | c28fa55a | R948-949 H4溯源增补×14 + 早期提交（39文件变更） | wiki/public/pages:, - 溯源增补 鲁桓公→[鲁周公世家,齐太公世家]、鲁申公→[儒林列传,魏其武安侯 |
| 2026-04-24 | 55c271d4 | R946-947 H4溯源增补×14 + 早期提交（38文件变更） | wiki/public/pages:, - 溯源增补 魏其侯→[外戚世家,孝景本纪,梁孝王世家,魏其武安侯列传], -  |
| 2026-04-24 | 161f61f3 | R944-945 H4溯源增补×16 + 定期提交（R945=945%5==0） | wiki/public/pages:, - 溯源增补 陈厉公→[田敬仲完世家,陈杞世家,齐太公世家]、陈灵公→[陈杞世家 |
| 2026-04-24 | 1019b0aa | R942-943 H4溯源增补×16 + 早期提交（41文件变更） | wiki/public/pages:, - 溯源增补 赵简子→[卫康叔世家,秦本纪,赵世家,鲁周公世家], - 溯源增补 |
| 2026-04-24 | 09195f2d | R941 H4溯源增补×8 + 早期提交（35文件变更） | wiki/public/pages:, - 溯源增补 赵惠文王→[乐毅列传,平原君虞卿列传,廉颇蔺相如列传,魏公子列传] |
| 2026-04-24 | c3f2ec33 | R939-940 H4溯源增补×16 + 定期提交（R940=940%5==0） | wiki/public/pages:, - 溯源增补 老莱子→[仲尼弟子列传,老子韩非列传], - 溯源增补 芮良夫→[ |
| 2026-04-24 | 6c0b7105 | R937-938 H4溯源增补×16 + 早期提交（41文件变更） | wiki/public/pages:, - 溯源增补 秦孝公/庄襄王/惠王/文公/武王/献公/穆公/缪公（秦系8人）,  |
| 2026-04-24 | 78f055d6 | R936 H4溯源增补×11 + 早期提交（31文件变更） | wiki/public/pages:, - 溯源增补 申不害→[老子韩非列传,韩世家]、申不害相韩→[韩世家], - 溯 |
| 2026-04-24 | 0f498f3e | R935 H4溯源增补×11 + 定期提交（R935=935%5==0） | wiki/public/pages:, - 溯源增补 燕太子丹→[楚世家,樗里子甘茂列传,燕召公世家,秦始皇本纪,魏世家 |
| 2026-04-24 | 9610f7a7 | R934 H4溯源增补×11 + 早期提交（31文件变更） | wiki/public/pages:, - 溯源增补 楚顷襄王→[春申君列传,楚世家], - 溯源增补 樊於期→[刺客列 |
| 2026-04-24 | 06cd4272 | R933 H4溯源增补×11 + 早期提交（31文件变更） | wiki/public/pages:, - 溯源增补 楚平王→[吴太伯世家,宋微子世家,秦本纪,管蔡世家], - 溯源增 |
| 2026-04-24 | 52478477 | R932 H4溯源增补×11 + 早期提交（31文件变更） | wiki/public/pages:, - 溯源增补 李左车→[淮阴侯列传], - 溯源增补 李广利→[大宛列传,李将军 |
| 2026-04-24 | ae57e64c | R931 H4溯源增补×11 + 早期提交（32文件变更） | wiki/public/pages:, - 溯源增补 晋文公→[周本纪,秦本纪], - 溯源增补 晋景公→[晋世家,赵世 |
| 2026-04-24 | bc4881cb | R930 H4溯源增补×11 + 定期提交（R930=930%5==0） | wiki/public/pages:, - 溯源增补 慎夫人→[外戚世家,孝文本纪,袁盎晁错列传], - 溯源增补 戚夫 |
| 2026-04-24 | d78bc7aa | R929 H4溯源增补×12 + 早期提交（32文件变更） | wiki/public/pages:, - 溯源增补 宾须无→[楚世家]、屈侯鲋→[魏世家]、屠岸贾→[赵世家,韩世家] |
| 2026-04-24 | 61bf1eb6 | 新增 SKILL_W10a 去重合并规范，更新 W10/W2/W3/W8 | skills:, - 新增 SKILL_W10a_Butler去重合并.md：H1 融合操作8步规范（Union→反思→ |
| 2026-04-24 | c40a6f9e | 新增 SKILL_W12 语义查询与列表页规范 | skills:, - 新增 SKILL_W12_语义查询与列表页.md：::: query 块语法、, 过滤参数（相等/ |
| 2026-04-24 | 236510a4 | R910 P1 H1剩余冗余页×4合并完成 K=117582 | wiki/pages:, - 汉初经济政策 → REDIRECT（文帝七步法/币制演变/历史意义并入规范页）, - 功臣 |
| 2026-04-24 | a12294e2 | R909早提交：P1 H1冗余页×12合并+假阳性×6标记+P0×3标记完成 | wiki/pages:, - 赵高说李斯识别抵御 → REDIRECT（jaccard=0.62）, - 汉代削藩三路径 |
| 2026-04-24 | 8c6dc4db | R320 build_registry再修：slug(文件名)入alias_index，links率84.1%；新增泰山stub | wiki/scripts:, - build_registry.py: 同时索引 slug（文件名去.md）和 pid（ |
| 2026-04-24 | c84b1989 | R300 build_registry修复：slug入alias_index，links率79.8%→82.8%，K=99019 | wiki/scripts:, - build_registry.py: alias_index 新增 pid（页面slu |
| 2026-04-23 | 31bd2ddc | R196-200 stub×5（芒卯/燕后/刘太公/荣夷公/韩冯）K=76078 | wiki/pages:, - 新增 芒卯.md（stub，R196，魏将，穰侯攻魏走芒卯）, - 新增 燕后.md（st |
| 2026-04-23 | 268542ba | R191-195 fix-broken-link×7 + stub×5（四贵消歧+高陵/弥子瑕/楼缓/吕礼）K=75677 | wiki/pages:, - 修复 范睢说秦昭王三事 [[华阳]]×5→[[华阳君|华阳]]；[[泾阳]]×2→[[泾阳 |
| 2026-04-23 | afea80c1 | R186-190 fix-broken-link×25 + stub×3（单字消歧+庄青翟/公子比）K=75490 | wiki/pages:, - 修复 皋陶谟.md [[禹]]×15 → [[大禹|禹]]（单字别名不注册）（R186）, |
| 2026-04-23 | 5f672298 | R181-185 fix-broken-link×23 + stub×4（简称消歧+长安君/商汤/大禹/皋陶）K=75388 | wiki/pages:, - 修复 韩安国谏梁王.md [[安国]]×9/[[诡]]×7/[[胜]]×7 简称消歧（R1 |
| 2026-04-23 | 4c11d8e6 | R176-180 fix-broken-link×18 + stub×1（单字简称消歧+商纣王）K=75199 | wiki/pages:, - 新增 商纣王.md（stub，R179，殷末帝辛，aliases含纣/帝辛/纣王）, -  |
| 2026-04-23 | d499d163 | R171-175 fix-broken-link×12 + stub×1（[[孝公]][[简公]][[庄王]][[武公]]消歧+晋武公）K= | wiki/pages:, - 新增 晋武公.md（stub，R174，曲沃代翼后第一代晋侯）, - 修复 商鞅变法三辩/ |
| 2026-04-23 | 2db04edf | R166-170 fix-broken-link×8 + stub×1（[[宣王]][[成王]][[威王]]消歧+韩宣王）K=66714 | wiki/pages:, - 新增 韩宣王.md（stub，R167，苏秦合纵游说对象）, - 修复 伯阳甫论三川地震. |
| 2026-04-23 | 27ae5567 | R161-165 fix-broken-link×4 + stub×1（[[威王]][[襄王]]消歧+楚顷襄王）K=66424 | wiki/pages:, - 新增 楚顷襄王.md（stub，R161，楚怀王之子熊横）, - 修复 楚臣以弋喻霸业.m |
| 2026-04-23 | b4722123 | R131-135 新增邦国页×2 + stub×3（楚/齐/雍王/刘舜/张楚楚隐王）K=63158 | wiki/public/pages/:, - 新增 楚.md（type=state，邦国，P0用户请求）, - 新增 齐 |
| 2026-04-23 | 4267fca5 | 建立 Butler KB 目录规范：logs/wiki_butler/kb/ + W5/W7/W9/W11 写入规则 | logs/wiki_butler/kb/:, - 新建 README.md：目录规范（位置/命名/写入规则/读取规范）, |
| 2026-04-23 | 7cea37e0 | 删除操作留日志：record_revision --action delete + W2 delete-page 动作 | wiki/scripts/butler/record_revision.py:, - 新增 --action 参数（ed |
| 2026-04-23 | e9c0b06f | W2+PROMPT 更新：accept 后只暂存，每5轮批量 commit | skills/SKILL_W2_Butler原子行动目录.md:, - 删除 每动作↔1个commit 规则, - 新增 |
| 2026-04-23 | 9abc3fd5 | 新增综述(overview)类型 + W11概念分类元反思Skill + 152页分类修正 | wiki/public/js/util.js:, - 新增 overview='综述' 类型标签, wiki/publi |
| 2026-04-23 | 9753ddd0 | 散文全文分段修复 + 想要按钮仅限404页 + stub×37 + 深化×17 K=62705（散文回车→段落，〖{标记清除，已有页面不显示 | wiki/public/pages:, - 修复 129篇散文页全文分段（单换行→空行分段，撤销错误合并）, - 修复  |
| 2026-04-23 | 8fd0b800 | R110-R114 精品页×9 + stub×9 + 深化×3 K=59692（李陵/李广利/郭解/冯唐/羊胜/邹阳/韩嫣/严助/王恢） | wiki/public/pages:, - 新增精品页 羊胜、邹阳、韩嫣（R112：梁孝王周边 + 武帝幸臣）, - 新 |
| 2026-04-23 | 8535871a | 修订历史改为 h1 标签页 + 分类页拼音过滤 + Python 静态服务器 | wiki/public/js/renderer.js:, - 修改 修订历史链接从页面底部移至 h1 标签（src-ta |
| 2026-04-23 | 08be4f8d | 新增37页history快照 + 更新recent.json + 新增rebuild_recent.py脚本 | wiki/public/history:, - 新增 37 个页面的 history JSON（新页：乐乘/司马欣/司马 |
| 2026-04-23 | e7e546e1 | 修复插件 hook API（.tap→.add）+ 更新 SKILL_W2 rebuild-registry 说明 | wiki/plugins:, - 修复 backlinks/index.js：onBoot、onAfterRender  |
| 2026-04-23 | ce72faa1 | 将 #?all 路由改名为 Special:AllPages |  |
| 2026-04-23 | 5829c0d2 | 新增 W7 引文核验（三层流水线）+ wiki 反向引用功能 | scripts:, - 新增 build_backlinks.py：扫描 pages/*.md 的 [[wikilink |
| 2026-04-23 | c49cb918 | 新增 Butler 引文核验运行时状态文件 | logs/wiki_butler:, - 新增 quote_cache.json：引文真实性核验缓存（4条记录，含 ok |
| 2026-04-23 | 498856be | 新增 wiki 历史记录批量生成脚本，补录近期修订归档 | scripts:, - 新增 generate_wiki_history.py：为缺失 history 文件的 wiki |
| 2026-04-23 | 3ae656d7 | wiki 全部页面加首字过滤栏与类型折叠（可扩展性改进 T1） | wiki/js/renderer.js:, - 新增 buildFirstCharBarHtml()：从 label 列 |
| 2026-04-23 | 0bc67cb2 | 新增 W6b 增量引文真实性核验 agent | scripts:, - 新增 verify_quotes_agent.py：三层流水线（L0缓存→L1规则→L2 LLM |
| 2026-04-23 | 25a603ea | 新增 pn-citation 引文链接插件：（NNN-MMM）→章节段落锚 | wiki/plugins/pn-citation:, - 新增 index.js：JS 插件，onAfterRender |
| 2026-04-23 | e9f6a894 | 基于第五轮实体反思重建全站 HTML 输出：章节页、实体页、知识图谱索引全量更新 | docs/chapters:, - 更新 001–130 章全部 129 个章节 HTML（实体链接/标注重新渲染）,  |
| 2026-04-23 | e9ca3a74 | 语义块插件：去除 settings_key，增加核心插件状态显示 | wiki/public/plugins/:, - 更新 semantic-block/plugin.json：移除 se |
| 2026-04-23 | 613d7edd | wiki 章节页：引文摘要延长至约20字、以标点为界 + 添加实体/事件连接 | wiki/scripts/butler/add_chapter_summary.py:, - 新增 _best_snip |
| 2026-04-23 | 1ce8e386 | 为 130 章 wiki 页添加主要实体与事件连接 | 新增脚本 scripts/build_chapter_wiki_links.py：, - 从 chapter_md/NN |
| 2026-04-23 | 8cfecb3a | btw: topnav 加搜索框，支持 datalist 补全 |  |
| 2026-04-23 | 37832b05 | 修复主页页面数不更新：/wiki skill 加入自动重建注册表步骤 | wiki skill:, - Step 0 新增：每次发布前自动跑 build_registry.py + comput |
| 2026-04-23 | ce5a1610 | W6质检编辑接口规范化：页面修改必须写修订记录 | skills:, - 更新 W0 不变量§3：写入wiki页面后必须调用record_revision.py，人工和脚本 |
| 2026-04-23 | 1d5c0614 | 韩王信 W6质检修复编造引文 + Butler 精品页扩写×30+（魏文侯/里克/赵孟成王等） | wiki/public/pages:, - 修复 韩王信：删除编造引文生为汉臣死为汉鬼，替换为093原文今仆亡匿山谷间… |
| 2026-04-23 | dc920354 | Butler 精品页扩写×3 + 深化×1（赵简子/周厉王/陈豨/伊尹）K=16741 | wiki/public/pages:, - 新增 赵简子（神游医案、范中行之乱、选毋恤为嗣）, - 新增 周厉王（道路以 |
| 2026-04-23 | f90019f0 | Butler 精品页扩写×12 + 修复featured计数 + 章节查看原文链接 | wiki/public/pages:, - 新增 楚平王（弑君夺位、费无忌谗言、逼走伍子胥）, - 新增 楚灵王（楚王好 |
| 2026-04-23 | 34dc7628 | Butler 精品人物页扩写 ×8（张苍/梁孝王/淳于意/韩安国/秦献公/吕禄/楚昭王/秦庄襄王） | wiki/public/pages:, - 新增 张苍（计相丞相、绪正律历、九章算术）, - 新增 梁孝王（七国之乱守睢 |
| 2026-04-23 | cc35e478 | Butler 精品人物页扩写 ×23 + Special:知识量动态页 + 源码查看路由 | wiki/public/js:, - 新增 renderSpecialKnowledge（Special:知识量 动态渲 |
| 2026-04-23 | 36c74f3b | Butler 插件系统 + Special页路由 + 19个精品人物页扩写 | logs/wiki_butler:, - 更新 butler_actions.log、queue.md, wiki/sc |
| 2026-04-23 | b539dedd | Butler v8 知识量度量 + 130章节页批量生成 + 随机页路由 | logs/wiki_butler:, - 新增 reflections/2026-04-23-v8-knowledge- |
| 2026-04-22 | 24a8c087 | Butler 精品页样本 × 5 + SKILL_W0 移除"消化不生产"约束 (user-req-10/11) | wiki/public/pages (5 个精品页多源综合):, - 更新 刘邦.md: 原文引用 + 他人评价 + 典 |
| 2026-04-22 | 3c06cb23 | SKILL 09e 新增「叙事化讲故事（林汉达风格）」章节 | skills/SKILL_09e_故事创作.md:, - 新增 §9 叙事化讲故事：与 SKILL 01h 白话翻译的分 |
| 2026-04-22 | f55b6617 | 故事专题白话文全面润色为林汉达《上下五千年》讲故事风格 | data/stories + docs 镜像:, - 更新 120 章共 513 个故事的白话译文, - 从直译文言转为 |
| 2026-04-22 | 3f4f1955 | Butler 精品页样本 × 5 + SKILL_W0 移除"消化不生产"约束 (user-req-10/11) | wiki/public/pages (5 个精品页多源综合):, - 更新 刘邦.md: 原文引用 + 他人评价 + 典 |
| 2026-04-22 | 8efef4af | Butler user-req-7/8 归档翻页+Diff视图 · 第6轮反思 + bug-fix-v7 时间线严格匹配 | wiki/public/pages:, - 新增 35 个人物 stub 页 (任安/刘兴居/刘敬/卜商/太子丹/季札/ |
| 2026-04-22 | 530c5c55 | Butler 归档翻页 + diff 视图 + 25 stub (user-req-7/8) | wiki/public/pages:, - 新增 25 个人物 stub 页 (2 批: 15+10): 刘武·卫灵公· |
| 2026-04-22 | d63284a8 | history 存储升级：1159 小文件 → 166，content 内联到 per-page JSON (user-req-6) | wiki/public/history:, - 删除 993 个 per-rev md 副本 (history/<slu |
| 2026-04-22 | ca1bdb52 | Butler 第5轮反思 · 新增 15 stub + 时间线全量 enrich + 标注清理 + 外链批量 | wiki/public/pages:, - 新增 15 个人物 stub 页 (公孙贺/刘长/叔孙通/嫪毐/秦襄公/蒙骜 |
| 2026-04-22 | 34087875 | Butler 应用 w5-v4 + user-req-4 深度优先 · 新增 28 stub + 生平大事批量填充 | wiki/public/pages:, - 新增 28 个人物 stub 页 (乐毅/伊尹/伯嚭/公孙敖/刘如意/卫康叔 |
| 2026-04-22 | 46288a9a | Butler 第3-4轮反思 · 新增 79 个 stub + quality_score 叙述加成 · 分页 + All 页 UI | wiki/public/pages:, - 新增 79 个人物 stub 页 (中山靖王/主父偃/仲由/公孙卿/刘濞/卢 |
| 2026-04-22 | f437b251 | 故事页目录精简+锚点跳转修复 | docs/special:, - 修复 querySelector 对数字开头 ID（如 #007-08）报错，改用 g |
| 2026-04-22 | 66238c9d | 散文专题：新增 010 文帝 18 条诏 + 012 武帝 5 条诏议（107→130） | data/sanwen_manifest.json:, - 新增 010 孝文本纪 18 条诏令（含三家类别）, · 诏 |
| 2026-04-22 | 1a802275 | Butler 应用 proposal-6/7 · 新增 8 个 stub + 33 页补 tag + quality_score | wiki/public/pages:, - 新增 8 个 stub 人物页: 卫青·赵胜·吕尚·灌婴·周勃·晁错·子贡· |
| 2026-04-22 | e17903f1 | 史记故事专题收尾：新增 29 章故事正文 + catalog 补全 source_pns + 全部标 done | data/stories:, - 新增 29 个章节故事正文: 076-085 (10 章 · 世家中段)、096-11 |
| 2026-04-22 | 3e22bf57 | Butler 第二轮反思 + wiki 新增 11 个人物页 + 修订系统落地 | wiki/public/pages:, - 新增 11 个人物页: 公孙弘·周成王·姬旦·张良·秦始皇·萧何·蔺相如·赵 |
| 2026-04-22 | 122f90e9 | 第五轮按章实体反思：001-015 本纪/年表 + 027 天官书深度，约 1200+ 处修正 | doc/entities/第五轮按章实体反思:, - 新增 16 篇反思报告（001-015 + 027）, · 001 |
| 2026-04-22 | 91416380 | Butler 进化框架 SKILL_W0-W5 + W5 反思驱动首轮自改：stub 模板 59→20 行 | skills:, - 新增 SKILL_W0_Butler总则：进化闭环 + 六不变量 (小步/可逆/留痕/自改/禁编造 |
| 2026-04-22 | 34ea38f4 | wiki 修订历史 + Butler 自动化：新增 50 个人物 history 页 · 18 个新页面 · 修订追踪 | wiki/public:, - 新增 history/ 目录：50 个人物历史页面（前端渲染修订时间线）, - 新增 p |
| 2026-04-22 | 09a5f051 | 史记中的故事：新增专题 14 · 513 个故事目录 + 51 个已撰写 | data/stories:, - 新增 catalog.json：130 章 · 513 个独立故事目录（按 PN 定位 |
| 2026-04-22 | 34c15f50 | ontology v2 第4轮：完成 033-046 世家段骨架 + 报告迁移（62 SKU） | 计划:, - 更新 TODO.md + labs/planning/ontology_v2_完成计划.md 进度, kg |
| 2026-04-22 | 32115f02 | wiki 加 API + 分类页 + 语义 tag + GitHub Pages 发布路径 | 新增:, - 首页大搜索框 + 代表人物卡片 + 折叠全部列表, - 分类页 (MediaWiki Category 风 |
| 2026-04-22 | c6f20c5d | wiki 加 API + 分类页 + 语义 tag + GitHub Pages 发布路径 | 新增:, - 首页大搜索框 + 代表人物卡片 + 折叠全部列表, - 分类页 (MediaWiki Category 风 |
| 2026-04-22 | 220136de | 生卒年 v4：原文 ground truth + 君主/非君主约束分治 + WIP 横幅 | kg/entities/scripts/infer_lifespans.py:, - 新增 load_event_det |
| 2026-04-22 | 3d35e82e | 生卒年推理 v3：事件时间线+常识约束 + 1800 人推理档案 | kg/entities/scripts/infer_lifespans.py:, - 新增 load_person_ev |
| 2026-04-22 | 5f1d8088 | wiki 目录重组：所有 wiki 代码收拢到 wiki/ 下, public/ 与 server/ 分离 | 结构:, - 新增 wiki/public/    HTTP 根 (原 wiki/ 顶层内容全部迁入), - 新增 wi |
| 2026-04-22 | 333d6268 | 史记 wiki 重构：迁移到顶层 wiki/，拆 JS 模块 + 插件系统 + 启动脚本 | 迁移:, - wiki_v0 从 labs/prototypes/ 提到顶层 wiki/, - 旧 app.js 拆成  |
| 2026-04-22 | 2750f0b3 | 生卒年 v2 消歧重构：union-find 聚合别名，修复 547 → 571 人的误合并与漏合并 | kg/entities/scripts/infer_lifespans.py:, - 重构 build_alias_ma |
| 2026-04-22 | 05ebc4dd | 新增 /daily skill + 可浏览成果 URL 规则 + 补齐 2 天日志 | .claude/skills:, - 新增 daily skill：扫描 logs/daily/ 与 git 提交日期（ |
| 2026-04-22 | f5a192ba | 人物生卒年推理 v2：525 人区间估算 + build_year_map parser 修复 | kg/entities/scripts:, - 新增 infer_lifespans.py：按 SKILL 07a 合并 |
| 2026-04-22 | 08ca926d | 史记 wiki 最初版：设计 spec + 浏览器端渲染原型 + 单页 demo | labs/planning:, - 新增 史记wiki设计v1.md：minimal 设计规格（页面模型/模板/链接/L |
| 2026-04-22 | f528542b | 编年索引注入人物生卒：77人124事件 + 编年表附录自动同步 | kg/chronology/scripts:, - 新增 build_lifespan_events.py：从 pers |
| 2026-04-22 | 6775a6a8 | 身份分类系统建立 + 027天官书第五轮反思 + 纪年数据修正 | kg/entities (身份分类):, - 新增 classify_identities.py：14 大类 L1-L3 |
| 2026-04-22 | 168b9f41 | 人物分类体系审计 + 误标大清理：person.html 误标 365→45（-88%） | kg/entities/scripts:, - 更新 classify_persons.py 规则护栏：, · TTL_ |
| 2026-04-22 | 17689698 | 重建实体索引页面：同步 rN 锚点与 identity/person 分类更新 | docs/entities:, - person.html：按类别筛选器与置信度徽章更新，表格行锚点（#pn-rN）生效 |
| 2026-04-22 | 8fb21047 | 索引溯源对齐十表行锚点：表格内实体引用由段落号改为 rN | kg/entities/scripts:, - 新增 build_entity_index.py 的 _build_ta |
| 2026-04-22 | e1b4d819 | 管线总览文档同步更新：新增 pipeline.svg 大图 + 补齐 01i/03k + 纳入 28 个 references 三级 SKI | skills:, - 新增 pipeline.svg 全局管线调用大图（14 元技能 + 89 管线技能 + 跨阶段依赖 |
| 2026-04-22 | 7efb612b | OCR 整理 Skill 重构 + fix_quotes_scoped 脚本落地 + 01f/01i/10f 边界澄清 | Skill 重构:, - 删除 SKILL_10i：其与 10f（Skill 撰写元规范）分工不清，且本质是项目复盘而非 |
| 2026-04-22 | a57f9b30 | 修复 PN 锚点跳转偏移：多次对齐 + 视口呼吸空间 | docs/js/heading-pinyin.js:, - 新增 hash-scroll-fix 逻辑：用 Mutati |
| 2026-04-22 | 506760dd | 白话翻译 v2 提示词迭代落地 + 外部语料双参考诊断管线 | doc/spec:, - 新增 SPEC_白话翻译质量提升.md：以"迭代反思出更好的翻译 Agent 提示词"为北极星 |
| 2026-04-22 | 765ec854 | 三家注数据统计报告 + 抽取分析脚本归档 | reports:, - 新增 三家注数据统计.md：130 章总览（14042 锚点 / 17825 条目）、按体裁,  |
| 2026-04-22 | 451d1b3f | 三家注全量落地：v4 抽取修复漏条 + 100% 匹配算法 + 前端开关 | scripts:, - 新增 parse_sanjia_notes_v4.py：三种标签对称宽松 regex，修复 v3 |
| 2026-04-22 | 4db9a2d0 | 文档刷新：CHANGELOG 补 4/20-4/22、TODO 系统重构、README 核心成果对齐 v4.1 | CHANGELOG.md:, - 新增 2026-04-22 条目：SKILL_01i OCR 影印古籍句读排版方法论  |
| 2026-04-22 | 1c05e2f1 | 别名模糊搜索落地 + 搜索系统 SPEC 化 + 发布脚本挂入索引构建 | doc/spec:, - 新增 SPEC_搜索系统.md：索引结构、strip_markup 规则、客户端 API、UI |
| 2026-04-22 | 93cd6337 | 白话翻译全库精修：surface 翻译 + 成语渲染 + 消歧显示 + JSON 解析容错 | scripts:, - 新增 translate_surface.py：批量把文言 surface 改写为白话, · 时 |
| 2026-04-22 | 1bbe93ad | 史记 130 章白话翻译全库落地 + 消歧继承与演化机制 | doc/translation:, - 新增 003-130 共 128 章白话文译文（PN 逐一对齐，空父级 PN 补 |
| 2026-04-22 | bf9a1fdf | 三家注阅读选项落地：集解索隐正义行下展示 + 段落锚定 | scripts:, - 新增 build_sanjia_cache.py：opencc t2s 把 data/notes |
| 2026-04-22 | b77dbce5 | 邦国分类首轮落地：11 类体系 + 侯国并入邦国 + 204 条 100% 分类 | skills:, - 新增 SKILL_03k_邦国分类.md：11 类分类体系（上古方国/朝代/周代诸侯/秦末列国/汉 |
| 2026-04-22 | 6bfcc671 | 人名分类反思清零 + person.html 4 列退化三重守卫 | kg/entities/scripts:, - classify_persons.py: 新增 L4 姓氏前缀规则（姬/ |
| 2026-04-21 | d2e9dd70 | 谥号公消歧下游重建：年表 ruler 改消歧格式 + HTML/索引全库刷新 | kg/chronology:, - 更新 year_ce_map.json：鲁定公等条目的 ruler 改为消歧格式（" |
| 2026-04-21 | 349d970a | SKILL_03e 按类型反思重构为父子结构 + 沉淀细分分类方法论 | skills:, - 重写 SKILL_03e 为薄路由/总入口，区分两种场景（03e1 跨类型迁移 / 03e2 按类 |
| 2026-04-21 | 2a3f4580 | 官职分类反思：新增级别分类 + 取消古爵 + 谥号公转人名消歧 | kg/entities/scripts:, - classify_officials.py 新增 CAT_JIBIE 级 |
| 2026-04-21 | 15acfccf | 实体标注统计目录规整：新增 README + v4.1 报告 + 统计脚本 | doc/entities/实体标注统计:, - 新增 README，说明两条口径（tagged.md 原始扫描 vs i |
| 2026-04-21 | f6da11a8 | 全库知识索引重建：官职误标全清零 + HTML/索引全量刷新 | kg/entities/data:, - 修复 official_confidence.json 8 条 float 格 |
| 2026-04-21 | 7c3578b3 | 015 六国年表深度反思补标 + 秦始皇段 12 处年份补句号 | chapter_md:, - 015 六国年表：人名补标（屈饨、桑君、𪸩|煇、晁/改/操/章 等庶长、英/错/腾/景伯/ |
| 2026-04-21 | 8d6f96d8 | 修复 10 章年表 CSS 路径错误 + 渲染器加硬约束 | docs/chapters/:, - 修复 013-022 年表 HTML 的 ../../css/ → ../css/ |
| 2026-04-21 | 42f55918 | 成语 HTML 渲染优化 + 055 留侯世家点校 | scripts/:, - render_chengyu_html.py：索引标签与位置链接添加章节号前缀（"001 五帝 |
| 2026-04-21 | c637dcd0 | 成语识别工作流：第二轮反思 + 词典扩充 + 双轨数据架构 | chapter_md/:, - 更新 36 章标注：实体/动词→成语整体重写（完璧归赵/四面楚歌/鸿鹄之志等 54 处） |
| 2026-04-20 | 21abcf33 | 修复 person.html 3 列退化：build_entity_index 补齐 4 列生成路径 | kg/entities/scripts:, - build_entity_index.py: 新增 build_pers |
| 2026-04-20 | b6d15698 | 补齐 04-15 ~ 04-19 工作日志 + CHANGELOG + 清理 0 提交空日志 | logs/daily:, - 新增 2026-04-15.md（第三轮079-130收尾+第四轮001-020启动+散文 |
| 2026-04-20 | a1b42e38 | 成语〘※〙标注全量处理：新增批量脚本 + 更新50章标注 + 重建HTML | scripts:, - 新增 annotate_chengyu.py：批量为001-129章添加成语标注, - 新增 e |
| 2026-04-20 | 552f6c05 | 新增本地 skill：/msg 生成 git 缓存区中文提交消息草稿 | .claude/skills:, - 新增 msg/SKILL.md：定义 /msg 指令，只分析缓存区、不执行 git |
| 2026-04-20 | d6782142 | 修复标注错误 + 重建实体索引 | chapter_md:, - 修复 004 周本纪：〖=泽〗 → 泽（泛指，非专名）, - 修复 015 六国年表：〖= |
| 2026-04-20 | 367443d6 | 地名索引多轮反思：修复误标、分类清理、脚本兼容新别名格式 | kg/entities/data:, - place_categories.json：修正误标7处（县/城/川/泽/津/ |
| 2026-04-20 | 7f2364ce | 修复修辞标注渲染问题 | render_shiji_html.py:, - 修复单引号替换 raw string 中 \' 输出字面反斜杠的 bu |
| 2026-04-20 | 5e2f528c | 新增修辞标注层〘※〙：成语实验标注 + HTML 朱批圈点渲染 | 标注层设计:, - 新增 SKILL_02j_修辞标注.md：三层框架（实体/修辞/事件），〘〙括号，※=成语, - 更 |
| 2026-04-20 | 65d2ee59 | 人物分类树扩充：1832 → 3682 人 + 时序排序 + 4 新概念 | kg/taxonomy/person.ttl:, - 新增 1850 人实例（insert_missing_person |
| 2026-04-20 | 600e6aae | person.html 重建为四列：surface / canonical / 标签 / 出处 | docs/css/entity-index.css:, - 新增 .entry-canonical 列（140px，规范 |
| 2026-04-19 | dc6a5557 | 人名分类第三轮反思：L2/L3 扩展 + 白名单批量，未分类 1461 → 1319 | classify_persons.py:, - L2 新增 067_仲尼弟子列传 → 学者文士（+21）, - L3 新 |
| 2026-04-19 | 4e9fe1b3 | 人物分类树：补全夏朝帝王 + 重命名 SKILL_06e | kg/taxonomy/person.ttl:, - 夏类补入 9 位缺失帝王：少康、后帝相、帝槐、帝芒、帝泄、帝扃、帝 |
| 2026-04-19 | 93a1a1be | 人物分类树：从 person.ttl 自动生成可交互树（130 类 / 1824 人） | docs/kg/:, - person_tree.html: 完整重写，由 build_person_tree_html |
| 2026-04-19 | 2eb14ebd | 人物分类体系：SKILL_03j 人名分类 + 概念分类树 + 别名 4 列结构 | skills:, - 新增 SKILL_03j_人名分类（16 类身份分类 + L1-L5 决策链，仿 03h/03i  |
| 2026-04-18 | d6781d49 | 官职分类第二/三轮反思：全量覆盖 + 细分误标（18→21 类） | skills:, - SKILL_03i 分类体系扩至 21 类：新增 家臣/人名误标/身份误标/谥号误标/待拆分, - |
| 2026-04-18 | f23377bd | 官职实体分类体系：仿 SKILL_03h 地名分类工作流（18 类 + 多标签） | skills:, - 新增 SKILL_03i_官职分类：18 类 + L1-L5 流水线 + 迭代日志, 脚本: |
| 2026-04-18 | 7df4ada9 | 新增 SKILL_08f 置信度函数设计 + 按章反思规律库 v2 升级 | 新增 Skill:, - skills/SKILL_08f_置信度函数设计.md: 通用置信度函数设计方法论, (反思归 |
| 2026-04-18 | d43be851 | 地名分类反思第四-七轮：梯度策略 + 置信度 UI + 白名单审计 | 反思档案 (doc/entities/地名反思/):, - 新增 第四轮_策略.md：梯度资源策略（置信度越低投入越多， |
| 2026-04-18 | c9156fe2 | 地名分类第三轮反思：证据富化 + 规则微调 | 证据基础设施 (kg/entities/scripts/):, - 新增 build_evidence_bundles. |
| 2026-04-18 | 215fa7c5 | 地名分类第二轮反思：源头修正 + 虚构分类 + 置信度函数 | 源头修正 (chapter_md/):, - 新增 fix_source_mislabeled.py：dry-run + |
| 2026-04-18 | 6da9b48b | 地名分类体系：新增 place 地段二级分类（14 类 + 多标签） | 分类器 (kg/entities/scripts/):, - 新增 classify_places.py：10 层级分类 |
| 2026-04-18 | 438acefe | 散文集 HTML 按句切分长段 + 专项索引分项数量 | scripts/render_sanwen_html.py:, - 新增 _split_long_para：显示文本超  |
| 2026-04-18 | 0ba24376 | 第四轮反思汇总分析 + 全库实体/动词数量统计更新 v4.0 | doc/entities/第四轮反思汇总分析/ (新增):, - 新增 第四轮按章实体反思总结报告（130章，~8,68 |
| 2026-04-18 | 26388a20 | 第四轮实体反思全部完成：实体索引 + HTML 全书重建 | kg (核心数据重建):, - entities/data/entity_index.json:, 实体条目 17,98 |
| 2026-04-18 | 973dcc28 | 字级词性分析 v2：去重 + 补高频字 + 新增歧义字 Lint | scripts/pos_analysis.py:, - 修路径：ROOT 常量替换老硬编码 /home/baojie/w |
| 2026-04-18 | e9feb787 | 字级词性分析 v2：去重 + 补高频字 + 新增歧义字 Lint | scripts/pos_analysis.py:, - 修路径：ROOT 常量替换老硬编码 /home/baojie/w |
| 2026-04-18 | ab37c14e | 新增引文索引专项：199种典籍 · 三级分类 · 覆盖84章 | data (新增):, - citations.json/md：以〖{典籍〗实体标签为主线的全书引用清单, 199 种典 |
| 2026-04-18 | 21270f44 | 新增事故复盘文档 + rescue 脚本归档为通用 git 恢复工具链 | doc/incidents (新增):, - 2026-04-17 事故复盘：50 章 tagged.md 丢失与恢复, |
| 2026-04-18 | 6c7944e0 | 新增标注覆盖率量化体系：字级统计 + 候选实体发现 + 配套 skill | ## 统计分析工具（scripts/）, 新建:, - compute_annotation_coverage.py ( |
| 2026-04-18 | f846295a | 新增史记避讳改字专题：8 条规则 + 379 处实例全书扫描 | data:, - taboo_characters.rules.json：8 条避讳规则（7 帝讳 + 1 家讳 + 2 |
| 2026-04-18 | c9616bdf | 建立 04f1 动词规律库 + 03c1 扩展 6 条新规律（A111-A116） | skills/references/SKILL_04f1-rules.md (新建, 648 行):, - SKILL- |
| 2026-04-18 | f1a8a668 | 君号索引补全 7 条封号人名 + 修复 JSON 语法 | data/jun_titles.json:, - 补全 7 条 name="不详"的封号人名, - JUN-020 代成 |
| 2026-04-18 | 4204a10e | 散文集 092 段 6 条目改名"韩信汉中对"并重建 | data:, - 更新 sanwen_manifest.json: 092 淮阴侯列传段 6 title, 由"韩信论项 |
| 2026-04-17 | 0d03260d | 第四轮实体反思HTML重建 + 新增君号索引专项 | docs/chapters:, - 130篇章节HTML重建（反映081-130标注更新）, docs/entities |
| 2026-04-17 | f54d09e9 | 散文集扩容至92篇 + 排列重构 + 字数标注 | 散文集（56→92篇 · 覆盖40章 · 44,983字）:, - 新增"谏言"类型（15篇）：皋陶谟/祭公谋父/召公止 |
| 2026-04-17 | 1a9feaad | 散文集扩容重建（56→76篇）+ 谥号消歧规则 | 散文集:, - 新增"谏言"类型（15篇）：皋陶谟/祭公谋父/召公止谤/触龙说赵太后/冯唐论将等, - 策论新增：胡服骑 |
| 2026-04-16 | 073a1577 | 全书段落格式规范化 + 回车规则脚本与Skill | scripts:, - 新增 split_lineage_paragraphs.py：四路径自动检测平行结构段落并按句号 |
| 2026-04-16 | fdfa0070 | 加入全文检索 + 重排首页头部 + 更新项目简介数据 | docs:, - 新增 index.html 搜索框（h1 下方，带放大镜图标，680px）, - 新增 "项目简介 ▼ |
| 2026-04-16 | a61f96c9 | 第四轮按章反思 021-030 + 八书深度系统反思 | chapter_md (021-030):, - 021 王子侯表（8 年号消歧）, - 022 将相名臣表（~180： |
| 2026-04-16 | 838cb974 | 第四轮按章反思 011-020 + 全书批量清理 + 规律库扩充 | chapter_md (011-020):, - 011 孝景/012 孝武（171）/013 三代世表/014 十二诸 |
| 2026-04-16 | 3bb9ed3b | 第四轮按章反思 001-010 章 + 规律库重构 | chapter_md (001-010):, - 完成第四轮按章实体反思, - 累计修正 ~180 处（时长/纪年消歧、 |
| 2026-04-16 | 930267e1 | 重建实体索引与章节HTML，应用「制度→名物」类型重命名 | docs/chapters（130章 HTML 重新渲染）:, - 全部章节 HTML 同步更新：实体类型 ^ 标签 t |
| 2026-04-15 | ae0df0ab | 散文集扩充至56篇：新增名篇书信/策论，优化Scanner与标题 | scripts:, - scan_sanwen_candidates.py: 触发器兼容 〖•书〗/〖•诏〗/〖•疏〗  |
| 2026-04-15 | 0d2720b2 | docs(logs): 补齐04-08至04-14工作日志并同步CHANGELOG/INDEX | logs/daily:, - 新增 04-08 ~ 04-12 五日太史公曰无提交日志, - 新增 04-13 实体CS |
| 2026-04-15 | c50b7b35 | 新增散文集专项索引：43篇独立文章（诏令/奏疏/书信/檄文/策论/议论） | scripts:, - 新增 scan_sanwen_candidates.py 扫描 130 章的触发短语与 H2 标 |
| 2026-04-15 | e28c320f | docs(entities): 重建实体索引并更新章节实体标注 | docs/chapters:, - 更新 058/071-077/084/090/096/103/108/114-116 |
| 2026-04-15 | eec77d58 | docs(entities): 重建实体索引，新增动词类实体页面 |  |
| 2026-04-14 | 1a199438 | docs(entities): 重建实体索引，更新040-060章实体标注 | docs/entities:, - 重构全部18类实体页面（官职1980→1936条，精简重复条目）, - 更新 per |
| 2026-04-14 | c1c6e424 | feat(translation): 优化白话翻译视觉设计，实现Python端语义标注预渲染 | 样式优化:, - 采用黑体字体（无衬线）与原文宋体形成对比, - 使用淡蓝色背景（#f0f8ff）和钢青色边框（#468 |
| 2026-04-14 | 89f1012f | feat(translation): 完善白话翻译显示机制，实现与智能分段联动 | 核心改进:, - 重新设计翻译数据格式为JSON，支持前端动态加载, - 实现在每个PN段落后动态插入白话文内容 |
| 2026-04-14 | f2301e92 | feat(translation): 启动白话文翻译系统实验 | 新增白话翻译功能:, - 添加"白话翻译"显示控制选项到docs设置面板, - 实现001_五帝本纪前5个PN段落的实验 |
| 2026-04-14 | ac747825 | docs(skill): 新增SKILL_02b2_赞文排版质量控制规范 | 新增完整的赞文排版质量控制技能文档，包含：, 核心内容：, - 赞文排版规范："每行8字（两个四字句）"标准 |
| 2026-04-14 | afbeceec | docs(skill): 更新SKILL_02b以整合赞文排版质量控制流程 | - 更新工作流程：新增步骤3"排版检查"（lint_zan_format.py + lint_zan_in_chapte |
| 2026-04-14 | 43cf0c5a | refactor(zan): 规范赞文排版格式并完善质量控制体系 | 标注文件（chapter_md/）:, - 修复17个章节的赞文排版问题, - 统一为"每行8字（两个四字句）"标准格式 |
| 2026-04-06 | 794ac3af | feat(ontology): 完成第007、008、024、025、026章的本体知识库构建与深度迭代 |  |
| 2026-04-06 | cca95b8c | a2o ontology v2的各种里临时脚本 |  |
| 2026-04-06 | 70599e0a | 引入了修复半角引号的脚本，并修复024 |  |
| 2026-04-06 | 23d97ad1 | add skills/SKILL_08e_表格数据反思迭代提取方法.md |  |
| 2026-04-06 | d863b9cf | 完成韵文提取全流程工作：实现深度检测、标题保护机制与完整文档 | 本次提交完成了《史记》130篇章节的韵文（赞、诗歌、赋）提取工作，实现141篇韵文的完整提取（125赞+11诗歌+5赋） |
| 2026-04-06 | 2ae2155c | 统一专项索引CSS标注系统：修复实体分类错误并集成PDF生成 | scripts/semantic_tags.py:, - 修复氏族标注符号&的分类错误（war→dynasty）, -  |
| 2026-04-05 | 5ca4a7f2 | 更新实体统计数据并修复编年索引事件计数错误 | docs/:, - 更新 index.html：实体总数从 11,992 更新至 14,297 条目, - 更新 ent |
| 2026-04-05 | 817aeae9 | 增强标注符号规范：记录邦国符号历史与实体-动词符号协调设计原则 | skills/:, - 新增 邦国符号变更历史（v1.0使用'，v3.0迁移至◆）, - 新增 §2.2.3 实体-动词 |
| 2026-04-05 | ece28051 | 完善邦国符号迁移：更新KG子系统所有相关脚本和数据 | 本次提交完成邦国标注符号（〖' → 〖◆）迁移的最后收尾工作，系统性地更新了kg/目录下所有涉及邦国符号的脚本、数据索引 |
| 2026-04-05 | 09ae47ed | 新增ontology-v2章节SKU知识单元：完成40个章节的Facts和Skills提取 | 本次提交为ontology-v2知识本体系统新增40个章节的结构化SKU（Stock Keeping Unit）知识单元 |
| 2026-04-05 | 2e0a9b51 | 修复邦国标注符号：实体索引构建脚本和词表文件 | kg/entities/scripts/:, - 修复 build_entity_index.py 中邦国正则模式（〖' |
| 2026-04-05 | 525915f1 | 增强项目规范：添加会话启动检查清单和文档重组 | CLAUDE.md:, - 新增会话启动强制检查清单（读取CLAUDE.md、settings.json、git sta |
| 2026-04-05 | a8f11702 | 修复HTML渲染脚本和实验文档中的邦国符号 | 更新关键的HTML渲染正则表达式和实验性文档中的邦国标注符号引用，, 确保系统完整支持新符号 ◆ (U+25C6)。,  |
| 2026-04-05 | 88c082b3 | 更新派生数据JSON文件中的邦国标注符号 | 批量修复所有派生数据JSON文件中的邦国标注符号残留，, 从半角单引号 ' 统一迁移到黑菱形 ◆ (U+25C6)。,  |
| 2026-04-05 | 3ee3e6e9 | 更新邦国标注符号：修复所有文档和脚本引用 | 同步更新项目文档、脚本代码和示例文件中的邦国标注符号引用，, 从半角单引号 ' 统一迁移到黑菱形 ◆ (U+25C6)。 |
| 2026-04-05 | 70cc1ee4 | 邦国标注符号系统级迁移：〖' → 〖◆ | 将邦国标注符号从半角单引号 ' (U+0027) 替换为黑菱形 ◆ (U+25C6)，, 解决标注符号系统与标点符号集合 |
| 2026-04-05 | ab5be836 | 完成037-039章第三轮实体标注反思与修正 | 根据第三轮实体标注反思报告，完成三章共66处标注修正，并修复agent引入的标点符号问题。, chapter_md/:, |
| 2026-04-05 | 35cdc536 | 重组scripts目录：归档历史脚本并创建完整文档 | scripts/:, - 新增 README.md（483行）：133个活跃脚本的完整文档, - 按17类功能分类（li |
| 2026-04-05 | 54f28b4b | 重构路径管理：删除根目录css/，优化路径常量，重命名CHAPTER_MD_DIR为BASE_COPY | 删除冗余目录:, - 删除根目录下的 css/ 文件夹（已在 docs/css/ 保留）, - css/kg-tech- |
| 2026-04-05 | 37815aa1 | 文档更新：同步archive→corpus/archive迁移到项目文档 | CHANGELOG.md:, - 新增2026-04-05条目，记录目录重组、路径常量管理、文档同步更新, doc/wo |
| 2026-04-05 | 458a6323 | 重组目录结构：迁移archive/到corpus/archive/并建立路径常量管理 | 将archive/目录迁移到corpus/archive/，统一corpus/语料库管理体系，并创建scripts/co |
| 2026-04-05 | 77e0ff41 | 补充更新skills/references中的旧路径引用 | 在前次提交中完成了主要文档和脚本的路径更新，本次补充遗漏的references目录。, skills/reference |
| 2026-04-05 | 0ff61ac1 | 重组语料库目录结构：建立corpus/分类体系并更新所有路径引用 | corpus/:, - 新建corpus/shiji/：存放史记各版本语料（13个文件，106MB）, - 迁移史记.简 |
| 2026-04-05 | 1ac3f38c | 清理docs目录：移除docs/spec到doc/spec | 目录迁移:, - 移动 docs/spec/ (8个文件) → doc/spec/, - 删除空目录 docs/spec |
| 2026-04-05 | 31e34d2b | 优化docs目录结构与index.html文档 | docs目录优化:, - 创建 INDEX_README.md (11KB) - 完整的index.html设计说明文档 |
| 2026-04-05 | 08ecdf56 | 重组目录结构：迁移文档到标准化目录 | 目录重组:, - 迁移 docs/pronunciation/ (176个文件) → doc/pronunciation |
| 2026-04-05 | b38514b8 | 批量迁移核心spec文档到skills/references结构 | doc/spec（已删除3个文件）:, - ANALYSIS_多音字处理.md（521行）, - SPEC_拼音注释功能 |
| 2026-04-04 | d0d70ce6 | 迁移标注格式规范文档到skills/references结构 | doc/spec:, - 删除 SPEC_标注格式.md（815行）, skills/references: |
| 2026-04-04 | 9c4c2683 | 迁移拼音标注质量规范文档到skills/references结构 | doc/spec:, - 删除 SPEC_拼音标注质量v3.0.md（996行）, skills/references: |
| 2026-04-04 | 1c811424 | 优化SKILL_01d：精简主文档并创建references体系 | 优化成果:, - 主文档从1607行精简到361行（-77.5%）, - 创建3个references文件存放详细内容 |
| 2026-04-04 | f7fbcd42 | 完成20个高频多音字上下文提取与发音规则模板 | data/polyphone_contexts/:, - 新增 20个多音字的上下文提取结果（JSON+TXT格式）,  |
| 2026-04-04 | 8058b57d | 完成5个高频多音字的发音标注与词表更新 | 标注完成的多音字:, - 王(8,209次): 修正"为XX王"读wáng而非wàng，添加7个固定词组, - 占(79 |
| 2026-04-04 | 893bfdb0 | 生成2026-04-04工作日志并更新CHANGELOG | 新增:, - logs/daily/2026-04-04.md: 详细记录v4.0上下文分析工作流程建立过程, 更新: |
| 2026-04-04 | 80d2b946 | 优化多音字工作流程：建立v4.0上下文分析体系并规范文档命名 | 核心改进:, - 创建基于上下文分析的新工作流程（v4.0）, - 规范文档命名：Markdown用中文，JSON用英文 |
| 2026-04-04 | 815ef5e4 | 建立《史记》多音字正音系统：完成171字读音分析与工具链 | 多音字正音系统（docs/pronunciation/）:, - 新增 171个多音字的读音分析文档（已完成8个定稿，1 |
| 2026-04-04 | 8c59786d | 重组目录结构：迁移publications/draft到resources/draft并优化每日日志 | logs/:, - 增强2026-04-02工作日志微信通知内容（添加关键数字和详细说明）, - 新增"为什么做这些事" |
| 2026-04-03 | ad22825b | 强化CLAUDE.md安全规范：重组禁止行为章节并新增*.tagged.md编辑规范 | CLAUDE.md:, - 重组为"绝对禁止的行为"章节（4大禁令）, 1. 严禁使用破坏性Git命令 |
| 2026-04-03 | 177c0120 | 紧急修复：重建因git checkout误操作丢失的五帝本纪事实数据 | 事故原因：, - 违反项目铁律，错误使用git checkout恢复文件, - 导致172条人工提取的事实数据完全丢失， |
| 2026-04-03 | b07c7bb8 | 完成知识覆盖性测试第1组（人物基本信息）：120题全配套答案 | 这是SKILL_08b知识覆盖度评估的第1组问题集（共10组计划中的第1组）, 问题集扩展:, - 从20题扩展至120 |
| 2026-04-03 | 1fcddf0d | 生成2026-04-02工作日志并更新CHANGELOG，新增CHANGELOG审查工具 | 文档:, - 新增logs/daily/2026-04-02.md工作日志, - 包含微信群通知（8项核心工作） |
| 2026-04-03 | c01123c8 | 文档化timeline.html更新机制和数据安全最佳实践 | skills/:, - 新增"数据来源"章节：说明timeline.html每次完全重建的机制, - 新增"更新机制"章 |
| 2026-04-02 | 886e0423 | 完成时间实体消歧v1.0：覆盖率从22.5%提升至76.87% | 核心成果:, - 覆盖率提升54.4个百分点（1948→6655条映射）, - 新增table_row方法处理年表章节（ |
| 2026-04-02 | 6fdc9065 | 实施SKILL_08b测试样本构建：创建史记知识库评估问题集 | SKILL_08b_知识覆盖度评估:, - 状态从"规划阶段"升级为"部分实施", - 添加10组问题分类体系说明表格 |
| 2026-04-02 | 32d963b2 | 补充rulers.json：新增上古圣王4条、完善别名7个 | kg/relations/rulers.json:, - 新增记录4条：颛顼、尧、禹、后稷（前置插入）, - 添加别名： |
| 2026-04-02 | 8e2af7c2 | 应用SKILL_10f自我精简：主文件减少80%，拆分为4个references | SKILL_10f成功用自己定义的方法精简了自己，完成自举实践。, 核心变更:, - 主文件: 1,581行 → 325 |
| 2026-04-02 | 74032d68 | 重命名SKILL_03b并更新相关引用和统计数据 | skills/:, - 重命名 SKILL_03b_实体消歧.md → SKILL_03b_人名消歧.md, - 更新标 |
| 2026-04-02 | 7971e825 | 修正15章赞块韵文排版并新增智能修正脚本 | scripts/:, - 新增 fix_zan_linebreaks.py（智能韵文/散文区分的排版修正工具）, - 支 |
| 2026-04-02 | a32d259e | 新增时间投入分析系统和统计报告工具 | scripts/:, - 新增 analyze_time_investment.py（时间投入分析核心脚本）, - 新增 |
| 2026-04-02 | 884da0ea | 改进页面布局和浮动按钮排列 | docs/:, - index.html: 改进链接配色(蓝色系)、取消流式布局改为线性排列、移除按钮flex-wrap |
| 2026-04-02 | f27c1f41 | 修正012、058、117章引号位置和Note块结构 | chapter_md:, - 012章：修正49.2段引号位置（句末引号移至句号后）, - 058章：修复褚先生曰Not |
| 2026-04-02 | 6add9e80 | 修正058和098-100章空Note块并更新实体索引 | chapter_md/:, - 058_梁孝王世家: 移除空Note块, - 098_傅靳蒯成列传: 移除空Note块 |
| 2026-04-02 | 9f3e710f | 补充PN规范化脚本和修正部分章节标注错误 | scripts/:, - 新增 renumber_chapter_126.py: 126章滑稽列传重新编号脚本, - 新 |
| 2026-04-02 | 105dca2e | 112-120章格式优化和PN规范化 | chapter_md/:, - 112_平津侯主父列传: 修复标题错误，重新编号[1]-[122]，添加段落空行, -  |
| 2026-04-02 | cfb93ac6 | 081-086章节标注完整性修复和PN重构 | chapter_md:, - 081_廉颇蔺相如列传: 修复3处人名简称补全问题, - 082_田单列传: 修复9处人名 |
| 2026-04-02 | c3eb94ee | 041-045世家章节Purple Numbers大规模重构 | chapter_md/:, - 041_越王句践世家：PN重构（498行调整）, - 042_郑世家：大规模PN重构（7 |
| 2026-04-02 | 9d886867 | 036-040世家章节PN重构和修复工具集 | chapter_md/:, - 036_陈杞世家：Purple Numbers优化（100行调整）, - 037_卫康叔 |
| 2026-04-02 | 452636c8 | 031-035世家章节PN优化和规范文档完善 | chapter_md/:, - 031_吴太伯世家：Purple Numbers优化（125行调整）, - 032_齐太 |
| 2026-04-02 | 6807cd0a | 023-025章标注修正和PN检查工具增强 | chapter_md/:, - 023_礼书：修正引文格式（全角引号）和个别字符, - 024_乐书：大规模格式优化（1 |
| 2026-04-02 | 6b20e096 | 新增Purple Numbers和Skill质量检查工具 | scripts/:, - 新增 lint_purple_numbers.py：Purple Numbers编号完整性检查 |
| 2026-04-02 | f1a627a4 | 优化OpenCC词库工具和文档引用更新 | scripts/:, - 新增 OPENCC_PINYIN_SCRIPTS.md：OpenCC和拼音词库相关脚本清单,  |
| 2026-04-02 | 923df469 | 记录SKILL拆分方法论 | logs/:, - 新增 skill_splitting_methodology_20260402.md, - 记录SK |
| 2026-04-02 | d8265f8d | 精简SKILL_01f并建立Skill拆分方法论 | SKILL_01f精简：, - 主文档：1297行 → 475行（减少63.4%）, - 拆分2个references文 |
| 2026-04-02 | ed6c72c2 | 新增符号冲突修复工具集和SKILL 01f详细文档 | scripts新增:, - 新增 fix_all_halfwidth_symbols.py（批量修复半角符号）, - 新 |
| 2026-04-02 | 3c22e490 | 新增 SKILL 10g Token 统计装饰器功能 | 核心功能:, - scripts/token_tracker.py: Token 使用统计装饰器，支持函数级别的 Tok |
| 2026-04-02 | 3712c7fb | 同步PDF统计数据到所有文档 | 全局更新:, - 统一两本PDF手册的元数据格式, - 使用发布日期而非当前日期 |
| 2026-04-01 | 2842b44b | 新增 SKILL 10g：Claude Code 项目成本统计系统 | skills/:, - 新增 SKILL_10g_项目成本统计.md - Token 使用量统计与成本分析方法论, -  |
| 2026-04-01 | e0fdf94a | 完成《史记》多音字读音详尽分析和词表扩展 | pronunciation:, - 新增《史记》多音字读音分布详尽分析报告（594行）, - 分析42个常见多音字的使用 |
| 2026-04-01 | 9cbac0f9 | ⚠️ 临时提交（包含bug，请勿使用）：紫色编号lint检查和HTML渲染更新 | 本提交仅用于工作区清理，包含的版本有已知bug，不应用于生产或参考。, 变更内容:, - 新增 logs/curatio |
| 2026-04-01 | d18ec253 | 新增SKILL 10f：Skill的提炼与转化规范 | 项目规范:, - 新增 SKILL_10f_Skill的提炼与转化.md, - 定义Skill工程化标准（简练、工程化、 |
| 2026-04-01 | d590daa8 | 实现读音争议功能：创建展示页面并链接到GitHub Discussions | 功能说明:, - 创建读音争议页面展示采用的读音标准, - 在阅读控制面板的拼音注释选项添加[?]链接 |
| 2026-04-01 | c9495e70 | 扩充特殊读音词表：新增徵字和身毒相关读音 | docs/data:, - 更新special-pronunciation.json至v3.6, - 新增徵字相关读音1 |
| 2026-04-01 | 344ddaf5 | 更新Agentic Ontology 101方法论文档并创建中文版 | publications/:, - 英文版更新至v2.1（agentic_ontology_101.md）, - 更新核 |
| 2026-04-01 | b7cbbb29 | 修正doc/spec文件重命名后的引用路径 | 文档更新:, - 更新CHANGELOG.md中的文件路径引用, - 更新README.md中的文档链接 |
| 2026-04-01 | 0270b17a | 规范化doc/spec文件命名并更新所有引用 | doc/spec/:, - 重命名38个文件添加类型前缀, - SPEC_: 规范文档（7个）- 标注格式、段落编号、紫 |
| 2026-04-01 | 3f1a9094 | 重构草稿文件夹：按日期和主题组织文章 | resources/publications/draft/:, - 采用 YYYY-MM-DD_文章标题/ 目录结构,  |
| 2026-04-01 | 12abe11e | 重构SKILL体系：新增知识库管理和应用构造相关SKILL | SKILL体系重构:, - 更新SKILL总览(SKILL_00)，明确三大阶段和四层架构, - 新增META文档，记录 |
| 2026-04-01 | 0f9e9489 | 修正工作日志时间逻辑并生成2026-03-31日志 | logs/daily/:, - 修正generate_log.py时间逻辑：YYYY-MM-DD.md = YYYY-M |
| 2026-04-01 | b125ae36 | 构建完整词频词表并更新自定义繁简转换词表至v4.0 | 通过词频统计+OpenCC验证方法，系统性地构建了全部130章的繁简词表，, 并将自定义词表从v3.0(45条)扩展至v |
| 2026-04-01 | fe45490e | 将docs/下的规划文档整理到docs/spec/并使用中文命名 | docs/spec/:, - 新增 README.md 说明文档, - 移入 智能分段功能系列文档（5个） |
| 2026-04-01 | 9a41e2ec | 新增三家注展示原型及文档 | 三家注HTML原型:, - 新增 labs/prototypes/001_sanjia_sidebar.html（侧边栏 |
| 2026-04-01 | 84faaa4f | 修正繁体转换中"后"字相关错误,完善自定义词表 | archive/繁体文本文件:, - 修正 史記正文.繁体.txt "其后有劉累" 中的错误(后→後), - 修正 史記 |
| 2026-04-01 | 196cfb30 | 修复分节格式错误并完善智能分段功能 | chapter_md/:, - 修复1452处分节位置错误（标题在非顶级段落之前）, - 修复1432处标题包含编号错误 |
| 2026-03-31 | 3f5d9161 | 新增SKILL_10e目录组织规范，重组logs/目录，统一curation术语 | 项目管理规范 (skills/):, - 新增 SKILL_10e_文件组织与目录结构.md（通用古籍数字化项目目录规范 |
| 2026-03-31 | ee522d07 | 新增浮动报错按钮功能 | README.md:, - 在顶部和在线阅读器部分添加"报告问题"链接, - 提示用户推荐使用"截屏+paste"方式报 |
| 2026-03-31 | f4dd8e64 | SKILL体系更新与文档优化 | SKILL_01扩展:, - 将SKILL_01从"古籍校勘"扩展为"古籍小学总览", - 新增音韵、训诂、注释工序的系 |
| 2026-03-31 | acc7925b | 新增繁简体切换UI功能 | 前端交互:, - 设置面板新增"繁体显示"复选框, - 用户偏好持久化存储（localStorage） |
| 2026-03-31 | 9a3afba2 | 拼音标注系统v3.1：删除高风险姓氏单字，彻底贯彻v3.0设计原则 | 核心变更:, - 删除8个高风险姓氏单字（华、解、区、仇、种、尉、盖、单）, - 保留1个低风险姓氏单字（缪，姓氏使用率 |
| 2026-03-31 | eea3402a | SKILL_01d：补充v3.0.2拼音分析逻辑和设计决策 | 更新日志:, - 新增v3.0.2和v3.0.1的详细changelog条目, - 新增"方法4: 修正默认库错误"章节 |
| 2026-03-31 | 9bbe19f3 | 拼音标注v3.0.2：修复"於"字系统性误标问题 | 问题根源:, - 默认拼音库（pinyin-pro）将"於"错误标注为wū（阴平）, - 正确读音应为yú（阳平），介词 |
| 2026-03-31 | 1ccd8110 | 拼音标注系统v3.0.1及规范文档完善 | 特殊读音词表v3.0.1:, - 词条数：164 → 165（新增1条高频词组）, - 准确率：95.3% → 98.8 |
| 2026-03-31 | bca60ed8 | 更新SKILL_02h，补充通用词表和官职词表规划概要 | skills/SKILL_02h_词表构建.md:, - 新增 3.0 词表体系总览, * 通用词表(General G |
| 2026-03-31 | 78dda9c1 | 整理参考网站资源，分离在线网站与深度参考文献 | resources/references:, - 新增 websites.md，集中收录在线网站（简洁格式）, - 更新 |
| 2026-03-31 | d0b5e52e | 新增词表构建规划文档，明确通用词表是消歧先决工序 | doc/spec:, - 新增 通用词表构建计划.md：1万+条史记名词词典的详细规划, * 明确工序定位：通用词表 → |
| 2026-03-31 | 5189d1ed | 生成2026-03-30工作日志并明确X日日志计时规则 | logs/daily:, - 新增 2026-03-30.md 工作日志（完整性修复/拼音/高亮开关）, - 微信群通知 |
| 2026-03-31 | a0fdb95b | README核心数据验证与内容优化 | README.md:, - 验证并更新核心数据（17,571实体、84,502标注、23类型等）, - 新增详细质量里程 |
| 2026-03-30 | 68e9c8cb | 新增标注开关按钮功能，关闭 #17 | 核心功能:, - 新增右上角齿轮图标按钮，可打开/关闭配置面板, - 新增语法高亮开关选项，持久化保存用户偏好 |
| 2026-03-30 | 8f358377 | 新增表格校勘规范SKILL文档 | 新增文件:, - skills/SKILL_01c_表格校勘规范.md (522行), 核心内容: |
| 2026-03-30 | b51aa0a7 | 表格校勘规范完善，确立维基文库为校勘底本 closes #35 | 表格校勘SKILL:, - 新增 skills/SKILL_01c_表格校勘规范.md, - 明确维基文库为《史记》十表 |
| 2026-03-30 | b60113e6 | 7章实体标注质量提升：引号规范化、国名修正、按章反思 | 完成7个章节（051/063/067/068/069/070/078）的系统性质量提升工作。, ## 核心成果, - 修 |
| 2026-03-30 | 2010a50e | 完善SKILL_10b工作日志维护规范并生成2026-03-29日志 | logs/daily/:, - 新增 2026-03-29.md: 记录44章完整性校对、SKILL_10体系建立、6个 |
| 2026-03-30 | 649c8d32 | 在SKILL和Script两层面禁止嵌套标注 | skills/:, - 新增 SKILL_03a §1.3.7 嵌套标注的禁止规则（7种错误模式、修复策略）, - 更新 |
| 2026-03-30 | 71adacfd | 完善SKILL_01b：补充脱字与内证校勘案例 | skills/SKILL_01b_多版本互校底本.md:, - 新增"实际案例：脱字与补字校勘"章节, - 补充案例5: |
| 2026-03-30 | 12835f5d | 修复年表章节标注错误并改进lint脚本 | chapter_md:, - 013_三代世表: 修正5处标点错误（删除4个多余逗号，改2个逗号为句号）, - 015_ |
| 2026-03-30 | 24b494ff | 整合REF类Issues到参考资源库 | resources/references/README.md:, - 整合6个REF类GitHub Issues (#4 |
| 2026-03-30 | c9c235a1 | 精简SKILL_10a文档，删除通用管理内容 | SKILL_10a:, - 删除通用gh命令说明、Issue统计、常见问题章节（113行，约20%）, - 精简567行 |
| 2026-03-29 | ccd9bc55 | 新增SKILL_10项目管理类技能及4个具体管理技能 | SKILL_10系列:, - 新增 SKILL_10_项目管理.md（总览文档，定义三大支柱）, - 新增 SKILL_ |
| 2026-03-29 | 90a8789f | 完成archive/chapter与docs/original_text目录同步并修复引号错误 | archive/chapter:, - 新增 10个表章完整内容（013-022），替换"(表略)"标记，新增约1300 |
| 2026-03-29 | b537c4d6 | 将校对基准从docs/original_text切换到archive/chapter并完善SKILL索引 | 核心脚本:, - 更新 scripts/lint_text_integrity.py: 底本路径改为 archive/c |
| 2026-03-29 | 1f81904f | 精简并强化00-META-13技能迁移文档的实战指导 | skills/:, - 移除所有完整代码样例，改为基础逻辑描述, - 新增3.0章节"反思与迭代贯穿全程"，强调机器+人 |
| 2026-03-29 | ad898a77 | 新增目录重构规范和SKILL_01a标注完整性维护技能 | 新增文档:, - 新增 docs/SPEC_directory_restructure.md（目录重构和繁简映射完整规范 |
| 2026-03-29 | 66d77fa7 | 完成001-004章节多版本互校并同步所有派生文件 | archive/chapter/ (标准底本):, - 001_五帝本纪: 筴→策, - 002_夏本纪: 暐→檋 (2 |
| 2026-03-28 | 0460bbde | 新增03-25至03-27工作日志及完善SKILL规范 | logs/daily/:, - 新增 2026-03-25.md: 记录10次提交（元技能草稿、知识本体v1文档、目录重 |
| 2026-03-28 | 54cb86bf | 更新所有相关目录的README文档 | 根目录:, - 更新 README.md:新增史源推理最新成果(12个案例,150K字), - 新增防篡改机制介绍链接 |
| 2026-03-26 | 91dfd7a0 | 建立防篡改机制并记录P0级bug修复任务 | docs/:, - 新增 ANTI_TAMPERING.md:详细记录防篡改机制和应急响应流程, - 记录事件001:l |
| 2026-03-26 | 318f0e6b | 新增两个《安史之乱》方法论应用案例及配套文档 | labs/source-inference/:, - 新增 案例11_长平之战(33KB):首次财政计算揭示赵王换将真因 |
| 2026-03-26 | 075cd04a | 更新项目文档:记录常识库建设和反常检测成果 | README.md:, - 新增 史记常识库介绍(10大类, 108+条目), - 新增 基于常识库的系统化反常检测成果 |
| 2026-03-26 | d5ecfbf9 | 完善逻辑推理方法论体系:新增真实性推理SKILL和矛盾检测方法 | skills/:, - 更新 SKILL_07_逻辑推理.md: 完善子工序索引,新增07e真实性推理, - 新增 SK |
| 2026-03-26 | 81c1a5f6 | 建立史记常识库体系并完成首轮反思迭代提取 | kg/common-sense/:, - 新增 README.md (27KB, 10大类常识, 100+条目), -  |
| 2026-03-26 | fb89865b | 完善溯源推理实验室:新增李开元方法论总结与8个深度案例 | labs/source-inference/:, - 新增 README_李开元方法论总结.md (李开元四部曲完整方法 |
| 2026-03-26 | 12583eaf | 新增四个元技能草稿文档,总结知识工程核心方法论 | skills/draft/:, - 新增 META-SKILL-候选列表.md（识别15个候选元技能）, - 新增 ME |
| 2026-03-26 | 97f371fe | 完善司马迁文风SKILL使用说明和发布材料 | labs/sima-qian-style/:, - 更新 README.md：, - 新增ZIP包下载方式说明（方便非g |
| 2026-03-26 | 38e5c506 | 完善知识本体v1文档体系，新增帮助文档和生成脚本 | 本体文档 (kg/ontology/):, - 更新 README.md：明确SKU全称为"标准知识单元"（Standa |
| 2026-03-25 | 4af7c602 | 重构知识本体目录结构，为多版本管理做准备 | kg/ontology/:, - 新增 ontology-v1/ 子目录（迁移原有文件）, - 新增 ontology- |
| 2026-03-25 | ed2e7310 | 重构史记地铁图时间轴对齐架构（WIP：存在已知bug） | 架构设计:, - 新增完整的时间轴对齐架构规范文档, - 设计三层坐标系统（Year → SVG-X → Screen- |
| 2026-03-25 | b7d40915 | Merge pull request #28 from rohan-tessl/improve/skill-review-optimizat | feat: improve skill scores for shiji-kb |
| 2026-03-25 | 47664cf5 | 部署史记争霸游戏到GitHub Pages并修复游戏代码 | app/game:, - 修复 game.js 章节结构语法错误（完整的4章结构）, - 新增 deploy_to_do |
| 2026-03-24 | f341729f | 新增寿命推理过程文档和姓氏转换脚本 | kg/entities/data/:, - 新增 lifespan_reasoning_process.md (寿命推理 |
| 2026-03-24 | b217ded6 | 新增2026-03-24工作日志和CHANGELOG | CHANGELOG.md:, - 新增2026-03-24条目, - 记录十表交互式查看器和姓氏查询功能 |
| 2026-03-24 | 66aa397f | 优化十表查看器的显示和交互体验 | docs/special/tables.html:, - 恢复分页显示：每页100行（可选50/100/200/500） |
| 2026-03-24 | a26af34a | 新增姓氏宗族交互式查询功能和数据转换工具 | docs/special/xingshi.html:, - 新增人物姓氏查询表（ag-Grid表格组件）, - 12列详 |
| 2026-03-24 | cc94b0de | 优化十表数据查看器的显示和交互体验 | docs/special/tables.html:, - 修改默认分页：100行 → 无分页（显示全部数据）, - 表格 |
| 2026-03-24 | f1fffe15 | feat: improve skill scores for shiji-kb | Hey 👋 @baojie, I ran your skills through `tessl skill review |
| 2026-03-24 | f78bfc38 | 新增十表交互式数据查看器 | docs/special/:, - 更新 tables.html：嵌入ag-Grid交互式表格查看器，双标签页设计（查看 |
| 2026-03-24 | 89e7b1c3 | 更正2026-03-23工作日志和CHANGELOG（按正确时间范围） | 时间范围修正:, - 修正为 2026-03-23 07:00 ~ 2026-03-24 07:00（正确）, - 之前 |
| 2026-03-24 | d57f1504 | 新增2026-03-23工作日志和CHANGELOG条目 | 工作日志:, - 完成007-008章实体标注审核和修正, - 新增指代消解SKILL规划 |
| 2026-03-24 | bbe1cf33 | 完善五帝本纪段落语义关系可视化系统 | 段落结构数据:, - 更新 paragraph_relations_001_enhanced.json (99段落, 2 |
| 2026-03-24 | cbdfb68a | 新增五帝本纪段落关系知识图谱及语义标签系统优化 | 知识图谱系统:, - 新增 段落结构提取工具（extract_paragraph_structure.py）, - 新增 |
| 2026-03-23 | 6e387021 | 新增谥号索引系统和SKILL文档更新 | 谥号索引:, - 新增谥号索引需求说明（谥号识别逻辑、爵位等级、前缀验证规则）, - 新增build_shihao_in |
| 2026-03-23 | c73917c4 | 新增语义关系索引系统并重建实体页面 | doc/predicate:, - 新增 README更新清单.md（谓词索引开发待办事项）, - 新增 语义关系索引实 |
| 2026-03-23 | 30d1fadd | 优化所有SKILL文件的front matter描述符合Anthropic标准 | scripts/:, - 新增 update_skill_frontmatter.py (批量更新工具), - 新增 v |
| 2026-03-23 | 50ff80ae | 新增2026-03-22工作日志和CHANGELOG条目 | logs/daily:, - 新增 2026-03-22.md（完整工作日志，含微信群通知）, - 更新 SKILL_d |
| 2026-03-23 | 2799ca57 | 新增指代消解SKILL规划 | skills/:, - 新增 SKILL_02i_指代消解.md（人称代词、身份指代语义消解规范）, - 更新 SKIL |
| 2026-03-23 | 17db94f4 | 新增HanLP测试和Python版本兼容性文档 | 混合语义分析实验:, - 新增 test_hanlp.py - HanLP实体标注测试脚本, - 新增 NLP_TOOL |
| 2026-03-23 | b293ab20 | 记录LTP工具测试失败，新增Qwen模型测试和文档 | 混合语义分析实验:, - 新增 LTP兼容性问题文档（LTP_COMPATIBILITY_ISSUE.md）, - 新增 |
| 2026-03-22 | f04b420a | 整理根目录：移动脚本和报告到对应目录 | 脚本移动:, - analyze_tagged.py → scripts/, - batch_reflect_liezh |
| 2026-03-22 | 02cce8db | 重构目录结构：创建 resources/ 统一管理静态参考资料 | 目录重组:, - 新建 resources/ 目录，集中管理所有静态参考资料, - 从 doc/ 移出 publicat |
| 2026-03-22 | 89b1c38a | 为所有SKILL文件添加YAML frontmatter | skills/:, - 为41个SKILL_*.md文件添加frontmatter（1个已有，跳过）, - Frontm |
| 2026-03-22 | b5254746 | 更新构建生成的HTML和实体索引文件 | 基于004-005章标注修正，重新生成相关页面：, docs/chapters:, - 更新30个章节HTML页面（反映 |
| 2026-03-22 | 970a465c | 强化标注铁律：明确禁止修改原文字符和标点符号 | CLAUDE.md:, - 新增"⚠️ 标注铁律（最高优先级）"章节, - 明确列出5项禁止操作（增加/删除/替换字符、 |
| 2026-03-22 | 4b75ebf2 | 003章第三轮实体反思完成 + 引号规范化 + lint工具增强 | chapter_md:, - 002_夏本纪: 9处时长消歧修正（第二轮遗留）, - 003_殷本纪: 28处实体标注修 |
| 2026-03-21 | ef9ab74d | 太史公曰Skill重构：Claude Skill标准架构 | 目录结构:, - 重命名 SKILL-太史公曰.md → SKILL.md（添加YAML frontmatter）, - |
| 2026-03-21 | a4db423f | 完成第二轮反思汇总分析与SKILL优化 | doc/entities/第二轮反思汇总分析:, - 新增 Meta-01_多层次知识提炼元反思案例.md（904行）, |
| 2026-03-21 | da87e56f | 文档重构：CHANGELOG按日归并+旧版详细信息归档+管理指南创建 | CHANGELOG:, - 重构为按日期条目（2月5个日期，3月17个日期）, - 删除冗余章节（技术栈变更、贡献者、许 |
| 2026-03-21 | 1faac293 | CHANGELOG修复：补全commit链接格式 | CHANGELOG.md:, - 修复：81处commit引用补全为完整GitHub链接, - 格式：[hash] →  |
| 2026-03-21 | 77a679ee | 重组doc/entities目录结构：按任务类型分类 | doc/entities/:, - 新增 README.md 导航文档, - 创建 7个中文子目录按任务分类 |
| 2026-03-21 | e55c03c3 | CHANGELOG重构：按日期归并，三层文档体系 | CHANGELOG.md:, - 重构：由684行精简至362行（-47%）, - 新增：3月8-20日按日组织，每日附 |
| 2026-03-21 | c7a0d55c | 新增葛底斯堡演讲示例及示例编号修正 | sima-qian-style:, - 新增 example-03-gettysburg.md（林肯经典演讲，272字完 |
| 2026-03-21 | 0117a825 | 新增司马迁文风研究实验及labs目录重组 | sima-qian-style/:, - 新增 SKILL-太史公曰.md（主SKILL，高级层）, - 新增 SKIL |
| 2026-03-20 | 21582643 | 参与指南文档与CHANGELOG系统性更新 | docs/help/:, - 新增 CONTRIBUTING.md 参与指南, - Pull Request 完整流程（ |
| 2026-03-20 | 6360679d | 新增技术文章《从历史书中探索知识图谱》及文档更新 | 文档:, - 新增 技术文章PDF《从历史书中探索知识图谱》(14页，2026-03-19), - 更新 README. |
| 2026-03-20 | 03685329 | 新增技术文章《从历史书中探索知识图谱》及渲染工具 | archive:, - 新增 6寸版《史记》-有十表.pdf, css: |
| 2026-03-20 | c4c568cc | 归档文件整理：繁简体标识与脚本添加 | archive/:, - 新增 remove_annotations.py 和 remove_annotations_v |
| 2026-03-20 | 926d3b30 | 审阅 skill  00-META-00_好东西都是总结出来的 |  |
| 2026-03-19 | ca8a6f71 | 文档优化：修正关键术语与大幅扩展方法论文档 | README.md:, - 修正：将"自下而下涌现"改为"自下而上涌现", - 修正：将"核心瓶颈"从"策展"更新为"反 |
| 2026-03-19 | 4c863aca | 临时文件夹整理：合并 tmp/ 到 temp/ 并完善忽略规则 | 工程优化:, - 删除 tmp/ 文件夹，统一使用 temp/ 作为临时工作目录, - 迁移 tmp/ 中的3个报告文档 |
| 2026-03-19 | 99af56d6 | 实体边界错误综合反思与修复：75处边界切分错误修正 | 边界错误修复:, - 修复75处真实边界错误，涉及29章, - 3批次修复（诸侯服2处 + 诸X类59处 + 群X类+入 |
| 2026-03-19 | cc4d3d43 | 文档重构：主页与出版物目录全面更新 | 根目录:, - 新增 PROJECT_STRUCTURE.md：完整项目目录树文档（384行）, - 更新 README |
| 2026-03-19 | c38912b0 | 文档更新：SKILL编号规范化与PDF书籍优化 | skills/:, - 修复 所有管线SKILL文件标题缺失编号问题（17个文件）, - 更新 所有元技能标题格式从"M |
| 2026-03-19 | 557609d7 | 文档更新：CSS v5.4版本说明和HTML重新生成 | 文档更新:, - 更新 README.md: 添加CSS v5.4升级说明, - 更新 SKILL_09a: 更新实体速 |
| 2026-03-19 | 9a21080b | 重新生成HTML和索引：应用身份标注修复更新 | docs/chapters/:, - 更新 全部130章HTML - 应用身份标注修复后的渲染, docs/entiti |
| 2026-03-19 | a5eac08f | 备份文件：身份标注修复与动词迁移备份 | backups/:, - 新增 identity_fix_121/ - 121章《儒林列传》修复前备份, - 新增 id |
| 2026-03-19 | d86dd5c0 | 新增工具脚本：身份标注修复与动词自动标注 | scripts/:, - 新增 fix_identity_tagging.py - 身份标注修复基础工具, - 新增 f |
| 2026-03-19 | 47bc8ad9 | 新增工具：动词格式混合错误批量修复脚本 | 工具：, - kg/entities/scripts/fix_mixed_verb_format.py, 功能：批量清理 |
| 2026-03-19 | 31efb89f | 构建更新：同步自动生成的HTML和JSON文件 | 更新内容:, - docs/chapters/*.html（130个章节HTML）, - 基于更新后的tagged.md |
| 2026-03-19 | 53667d0a | 文档完善：新增动词标注v3.2/v3.3迁移与扩展报告 | 新增报告:, doc/predicate/:, - 动词标注Lint报告_v3.1.md |
| 2026-03-19 | 7c5ab02b | 工具脚本维护与v3.1迁移报告 | 迁移报告:, - 新增 doc/predicate/动词标注迁移报告_v3.1.md, - 删除 doc/entitie |
| 2026-03-19 | 5359bf7a | 动词标注迁移v3.1：67章节更新 | 章节更新:, - 更新 本纪章节（002-009）动词标注, - 更新 表类章节（014、019-020、028）动词标 |
| 2026-03-19 | 4536fd58 | 动词标注体系升级：旧格式迁移至新分类标签 | 脚本工具:, - 新增 migrate_verb_tags.py 动词标签迁移脚本, 备份文件: |
| 2026-03-18 | 01391269 | 知识图谱工具增强：动词分类体系与验证脚本 | 文档:, - 新增 大规模知识库构造元技能方法论_摘要.md, - 更新 kg/README.md 添加动词分类体系说明 |
| 2026-03-18 | 8f2769ba | 目录重构：元技能方法论移至 doc/publications | 出版物目录调整:, - 移动 publication/meta-skill-book/ → doc/publicatio |
| 2026-03-18 | 2f9eb3aa | 元技能方法论PDF出版物发布 | publication/meta-skill-book/:, - 新增 大规模知识库构造元技能方法论.pdf (2.6M |
| 2026-03-18 | ff6c7cfe | 新增：元技能PDF文档与章节目录页 | doc/:, - 新增 大规模知识库构造元技能方法论.pdf (2.52MB), - 合并14个元技能文档为单一PDF |
| 2026-03-18 | cd87afa9 | 项目整理：目录重组、路径修复与文档更新 | 目录结构:, - 移动 sections_data.json → kg/structure/data/sections_ |
| 2026-03-18 | 9de8f7ea | 重新生成所有章节HTML与实体索引 | docs/chapters/:, - 重新生成 130个章节HTML文件, - 更新章节导航链接 |
| 2026-03-18 | 31520b40 | 元技能文档体系重构：审查、修复与哲学重定位 | skills/:, - 新增 14个元技能文档（00-META-00 至 00-META-13）, - 重定位 META |
| 2026-03-18 | 49b57157 | 成语典故专项索引：增强HTML交互功能 | scripts/成语提取与渲染:, - 新增 apply_manual_fixes.py：手动修正章节标注错误, - 更 |
| 2026-03-18 | 42e5fab6 | 战争事件识别系统（SKILL_05e）：完整实现 | 新增Skill文档:, - SKILL_05e_战争事件识别.md: 战争事件专项提取方法论, - Event vs F |
| 2026-03-18 | 6ed84601 | 更新skill文档统计数据与标注格式至最新状态 | SKILL文档更新:, - 更新SKILL_00管线总览：添加02g/02h/04f子工序，更新关系构建统计, - 更新 |
| 2026-03-18 | eb97490a | 成语专项索引：完整提取与多格式输出 | data目录:, - 新增 chengyu.json（3062行结构化成语数据）, - 新增 chengyu.md（81 |
| 2026-03-18 | 5ef38163 | 韵文专项索引：96篇赞/诗歌/赋完整收录 | scripts/:, - 新增extract_yunwen.py（提取赞/诗歌/赋，自动生成标题）, - 新增rende |
| 2026-03-18 | 054d2944 | 更新2026-03-17工作日志：完整记录第一轮反思与区块系统 | logs/daily/:, - 更新2026-03-17.md, - 包含2026-03-17 07:00至2026-0 |
| 2026-03-18 | cf9f4f5c | 太史公曰PDF导出功能 | scripts/:, - 新增generate_pdf.py（使用weasyprint从HTML生成PDF）, docs |
| 2026-03-18 | 849d8ac1 | 区块标签系统：太史公曰专项索引与多格式输出 | doc/:, - 新增BLOCK_TAG_SYSTEM.md设计文档（区块标签查询框架）, docs/special/: |
| 2026-03-18 | 0cd03a76 | 第二轮实体反思：93章标注修正及增删字审查 | chapter_md/:, - 修正93章实体标注错误（001-093）, - 更新三代世表、年表、书、世家、列传中的标 |
| 2026-03-18 | 9962ead7 | 新增每日工作日志自动生成系统 | logs/daily:, - 新增 README.md：系统说明和使用指南, - 新增 USAGE.md：详细用法和场景 |
| 2026-03-17 | 62d663e6 | skill 3c 根据第一轮实体反思更新 |  |
| 2026-03-17 | 38b082c6 | 更新文档和HTML：第一轮实体反思完成 | 文档更新:, - CHANGELOG.md: 新增"第一轮实体反思"条目（2026-03-17）, · 修正756处标注 |
| 2026-03-17 | d5d8e3ee | 更新全部实体统计文档：15,190词条/102,851次标注 | README.md:, - 实体统计 12,380→15,190词条，99,214→102,851次标注, - 类型数  |
| 2026-03-17 | 5b7ad5a5 | 修复注释块渲染bug：长文本不再塞入div属性 | render_shiji_html.py:, - ::: 后跟长文本（>20字或含实体标注）时，作为div内容渲染而非c |
| 2026-03-17 | 1b35876f | 重建HTML/实体索引，更新反思文档和SKILL规则 | docs/chapters:, - 重新生成39个受影响章节的HTML, docs/entities: |
| 2026-03-17 | 4a4255bf | 012章反思：59处修正，新增3条SKILL规律 | chapter_md:, - 012_孝武本纪: 帝号/王号→@人名14处、身份误标5处、人名误标官职5处、官职/制度类 |
| 2026-03-16 | b468df8c | 011章第二次反思：补充汉姓规则，新增32处修正 | chapter_md:, - 011_孝景本纪: 方位词去标注4处（东北/西方/西北）、类型修正4处（主父偃/@、郅将军 |
| 2026-03-16 | 650aa7d3 | v2.8格式统一：18类实体全部迁移为〖TYPE X〗格式，重新生成HTML | 标注格式:, - 新增 器物类型符号 * → •（黑点，避免Markdown加粗冲突），3,390处, - 新增 五类专 |
| 2026-03-16 | 9037f7cb | 单字人名消歧反思：001-010章第二轮，修正39处+文本修复 | chapter_md:, - 新增 004章: 带→叔带, - 新增 005章: 申→申侯, 帝→帝舜（修正脚本错推始皇 |
| 2026-03-16 | d6e2b667 | 十表结构化：修复013三代世表、生成全表JSON/CSV、新增SKILL_02g、补充事件发现 | tables/:, - 新增 convert_tables.py：MultiTableParser支持多段表格（013三 |
| 2026-03-16 | 0cb6fec9 | 内联消歧语法 v2.7：扩展到所有13种实体类型 + lint修复 | render_shiji_html.py:, - 新增12条非人名消歧 pattern，13种〖TYPE〗类型均支持 〖 |
| 2026-03-16 | b0ab24c1 | 方法论规划：事实发现 + 姓氏推理 + 反常推理三个新SKILL | skills:, - 新增 SKILL_05c_事实发现.md — 原子事实三元组（SPO全汉字，ctx上下文，~10万 |
| 2026-03-16 | a788c574 | 内联消歧语法支持 + 006-010章实体反思完成 | chapter_md:, - 更新 003-010 共8章标注，应用内联消歧语法（〖@说|傅说〗等）, - 修正各章实体 |
| 2026-03-15 | cebce93a | 纪年系统重建+timeline更新+SKILL文档更新 | kg/chronology:, - build_year_map.py：重建纪年推算脚本, - reign_period |
| 2026-03-15 | ed3c45f8 | lint完整性修复：130章实质差异归零 | chapter_md:, - 修复 023_礼书：补入缺失赞诗（礼因人心...罔不由者）, - 修复 025_律书：补入 |
| 2026-03-15 | 9cc85ae7 | 多章标注修正 + lint系统扩展（30章批量更新） | chapter_md:, - 更新 009/028/030/031/034/035/036/037/045/046/04 |
| 2026-03-15 | fbe735a4 | 实体索引+年表数据重建，timeline可视化大幅扩充 | kg/entities:, - 更新 entity_index.json（全量重建）, - 更新 build_entit |
| 2026-03-15 | c5386c0e | 多章标注修正 + lint系统扩展（30章批量更新） | chapter_md:, - 更新 005/006/007/008/009/014/023/024/026/029 标注 |
| 2026-03-15 | 9508de3f | 重构实体反思方法论：SKILL_03c拆分为按章/按类型两个skill | skills:, - 删除 SKILL_03c_实体标注反思.md（合并文件）, - 新增 SKILL_03c_按章反思 |
| 2026-03-15 | 28266b41 | 实体反思SKILL补充：段落内一致性缺失模式 + 001/002章标注修正 | skills:, - 新增 SKILL_03c_实体标注反思.md（从SKILL_03c_渲染与发布重命名迁移）, -  |
| 2026-03-15 | 4dc02f54 | 新增SKILL 02d/02e/02f/05b + 更新README和研究方法总则 | skills:, - 新增 SKILL_02d 结构语义分析（句间/段间/章间语义关系+注释对齐+排版映射）, - 新增 |
| 2026-03-15 | 6ebca4ee | 文档整理：README精简+过时文档更新+目录重组 | README.md:, - 精简580行→150行，合并重复内容, - 项目简介改为强调机器辅助历史考据的最终目标 |
| 2026-03-15 | fdc5eaff | SKILL体系增强：新增阅读器/游戏化SKILL，合并methodology到SKILL，三Agent并行规划 | 新增SKILL:, - SKILL_09a 认知辅助阅读器（渲染器+18类实体配色+交互功能，从03c迁出）, - SK |
| 2026-03-15 | 0b9a17ee | 维基文库史记+三家注epub提取为HTML，SKILL/CLAUDE.md同步更新 | archive:, - 新增 wikisource_shiji/ 史记130卷HTML（维基百科链接标注实体）, - 新 |
| 2026-03-15 | 2b947ff4 | v3.0 校勘修复+SKILL体系重组 | 校勘修复：, - 005 秦本纪：6处段首君号删除 + 鄢邓顿号恢复 + 中行氏修正, - 006 秦始皇本纪：繁简恢复 |
| 2026-03-15 | 47fd9259 | SKILL文档重组：扁平结构迁移到skills/分层编号体系 | 删除根目录3个旧SKILL文件，重命名10个到skills/子目录并加分层编号，新增12个阶段概述和子技能文档。, Co |
| 2026-03-15 | 298d3d1f | build_taxonomy.py: 通用TTL→分类树MD生成器，替代人物专用脚本 | - 输入TTL本身作为权威数据源，不需要中间JSON, - 自动解析owl:Class/rdfs:subClassOf/ |
| 2026-03-15 | 798f4371 | v2.9 人物本体+生物本体+Agentic Ontology 101 | 人物本体 (person.ttl):, - 1,825实例, 142类, 5,826三元组, - 层级: 人物 → 王室 |
| 2026-03-14 | f9db9c20 | doc: 为kg/下全部9个子目录添加README | 新增7个README（biology/chronology/entities/events/genealogy/quan |
| 2026-03-14 | a1ea0950 | v2.6.1 脚本正则更新：旧格式@X@/$X$/%X%→〖TYPE X〗 | 事件索引脚本同步新标注格式：, - build_metro_map_data.py: @X@/$X$/=X=/&X& → |
| 2026-03-14 | 8c43461a | v2.6 实体深度清理：身份类型+标注修复+国谥号人名重分类+旧格式消除 | 新增身份实体类型 〖#〗（v2.3）：, - 从官职迁移33种身份词（天子/太后/皇帝/食客等），2,159处, - P |
| 2026-03-14 | f5b17c0f | v2.5 标注完整性检查：lint脚本 + 词表 + 章节修复 | 新增:, - scripts/lint_text_integrity.py：130章标注完整性 lint 工具, · 去 |
| 2026-03-14 | 963e49bb | v2.4 实体类型重命名+符号迁移：动植物〘〙→生物〖+〗（flora-fauna→biology）+ 系统性反思 | Part 1 符号迁移+重命名：, - 130章 〘X〙→〖+X〗 标注符号迁移（80文件1044处）, - 类型名 动 |
| 2026-03-14 | 53d9b987 | v2.2 身份类反思：恢复+扩充 〖#〗 身份实体类型（4,297次标注） | - 恢复 〖#〗 身份类型（2151处 〖;〗→〖#〗，32种基础身份词）, - 补标严重缺失的身份词（+1644处）： |
| 2026-03-14 | 1e6cf8e1 | v2.2 官职反思：2290处重分类（元年→时间 + 17种人名专称归位） | - 官职→时间 1497处：〖;元年〗→〖%元年〗（元年是纪年时间词）, - 官职→人名 793处（17种称谓）：高祖/ |
| 2026-03-14 | 7f768628 | 实体索引页增加类型定义说明 + 生成脚本按出现次数排序 | - docs/css/entity-index.css：新增 .entity-type-desc 说明框样式, - do |
| 2026-03-14 | da0f125a | v2.2 实体索引重建 + 全文档统计更新 | - 重建 entity_index.json（16类）, - 重建 docs/entities/*.html（16类实体 |
| 2026-03-14 | 73cfbf16 | v2.2 实体体系重构：〖&〗=氏族，〖'〗=邦国（含统一王朝） | - 〖'X〗 升级为「邦国」：统一王朝（汉/周/夏/商/殷等）+ 诸侯封国 + 外邦政权, - 〖&X〗 收窄为「氏族」 |
| 2026-03-13 | 0e1ee770 | 封国符号改为〖'X〗 + Phase 2 完成（context_dependent 5754条） | - 封国标记从 〖$X〗 改为 〖'X〗（避免 Markdown $ 渲染冲突）, - 更新 render_shiji_ |
| 2026-03-13 | f2e21959 | 语义区块全面升级：::: fenced div迁移 + 130篇太史公曰/赞标注补全 | - 区块渲染从<h4>标题改为title属性(tooltip), - 赞/诗歌块保持硬换行(white-space: p |
| 2026-03-13 | b76caeb0 | v2.0实体标注符号迁移：〖〗格式 + 官职符号$→; | - 全部130章.tagged.md：9类实体从对称符号迁移至〖TYPE内容〗格式, - 官职标记从$改为;（避免Mar |
| 2026-03-13 | 1e46ccca | 实体索引页按出现次数排序 + TODO更新 | - docs/entities/index.html：实体类型卡片按出现次数降序排列，说明文字补充排序说明, - kg/ |
| 2026-03-13 | bbd7f234 | 整理TODO + 更新CHANGELOG及各目录README | - TODO.md：重新整理，删除实现记录和详细注释，5层优先级结构（近期/阅读/数据/工程/未来）, - CHANGE |
| 2026-03-13 | f5c09dcd | 实体体系扩展至15类：更新SKILL+README + 重建entity_index | - SKILL_古籍实体标注.md：11类→15类（新增《典籍》〈礼仪〉【刑法】〔思想〕）, - 标记符号表扩充至15行 |
| 2026-03-13 | de379409 | 遗留问题处理：词表扩充/体裁标注统一/索引清理 | **Task A：entity_index 过宽条目清理**, - build_entity_index.py：HTML |
| 2026-03-13 | 60d6484a | 更新古籍实体标注/消歧SKILL + 补充rulers数据 | 实体标注扩展（三阶段，共104,997处标注）：, - Phase 1: 单字人名省称推断 → 513处（scripts |
| 2026-03-13 | 4ff4f494 | 十表Purple Number系统：MD行号标记、HTML锚点、事件链接全打通 | - 新增 scripts/add_table_row_pn.py：为013-022章MD表格每行插入[rN]标记（1,5 |
| 2026-03-13 | c38d6823 | 更新实体索引、章节HTML及前端页面 | - kg/entities/data/entity_index.json：大量新增/更新实体数据, - docs/ent |
| 2026-03-13 | 3acec0f3 | 重新生成关系数据 + README 添加数据质量声明 | - 重跑 extract_all_relations.py，all_relations.csv 从 123 行扩展至 6 |
| 2026-03-13 | a93d04cf | 全面清理 🌿 动植物 emoji 分隔符，完成符号迁移至 〘〙 | legacy 🌿X🌿 符号已于上一提交从 chapter_md/ 迁移完毕，本次清理全部衍生文件：, ## 数据文件（3 |
| 2026-03-13 | 54eea011 | 迁移神话标注符号 ?X? → 〚X〛，修复动植物emoji标注残留及坏数据 | ## 标注符号迁移, - 神话/传说标注从 ASCII ?X? 迁移至 CJK 白方括号 〚X〛（U+301A/301B |
| 2026-03-12 | a6658026 | 新增SKILL_三家注标注 + 历史地图集成方案 + 词云TODO | - 新增 SKILL_三家注标注.md（第10份SKILL）：三家注数据结构设计、, 标注规范（音韵注/引书注/校勘记差 |
| 2026-03-12 | 5d80ba77 | 文档重构：新增SKILL_古籍文本语义化 + 归档整理pipeline目录 | ## 主要变更, ### 新增 SKILL 文档, - 新增 SKILL_古籍文本语义化.md：实体Token标注(11 |
| 2026-03-12 | 769377fa | 文档目录重构：doc/分类整理 + 新增SKILL_年份消歧 | doc/ 目录重组为6个主题子目录：, - spec/       格式规范（6个文档，英文名改中文）, - workf |
| 2026-03-12 | aaf9c085 | 更新古籍实体标注/消歧SKILL + 补充rulers数据 | - SKILL_古籍实体标注.md：更新实体标注技能规范, - SKILL_实体消歧.md：更新实体消歧技能规范, -  |
| 2026-03-12 | 87813239 | 新增史记君主列表数据 + 整理过程文档 | - kg/relations/rulers.csv/.json：添加史记君主/统治者关系数据（562条）, - doc/ |
| 2026-03-12 | df69d6a0 | 更新CHANGELOG + 全文档统计数字同步至7,652条关系 | - CHANGELOG补充3a85dbe/ba19e4d/e96d62e/45809c4/6d114e5五个commit |
| 2026-03-12 | 3a85dbe8 | 跨章因果推理：新增338条cross_causal关系，总关系升至7,652条 | - 新增 kg/relations/scripts/build_causal_relations.py：LLM跨章因果推 |
| 2026-03-11 | 5971549f | 地铁图标签系统重构：防重叠、竖向标签、cluster合并、badge限制 | - 竖向标签：writing-mode:vertical-rl，text-anchor:end/start锚定标签边缘, |
| 2026-03-11 | fe34b654 | 第五轮事件年代反思完成：跨章节交叉验证46处修正、SKILL文档补全、详解文档五轮更新 | - 第五轮反思：130章跨章节交叉验证，46处修正（21时间+50非时间），102章无需修改, - 格式清理：概览表重复 |
| 2026-03-09 | 868b09ea | 参考文献扩充：蒙克"公元前546年"机器学习分期研究、周江岭"图形化阅读价值系统" | Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com> |
| 2026-03-09 | a757995b | README/CHANGELOG更新：Skills汇总、年代推断changelog、扩展计划精简、参考文献目录、联系方式 | - README：添加7个方法论SKILL汇总表、事件/SKU/Skills统计、联系方式（微信+GitHub Issu |
| 2026-03-09 | 341e33db | 实体链接改为新标签页打开，消歧人名显示tooltip | - 所有实体<a>链接添加target="_blank"，点击后在新tab打开, - 消歧实体tooltip显示"类型： |
| 2026-03-09 | a292b33f | event.html增强：事件编号后置、人物地点链接、年代推断tooltip、分期修正 | - 事件编号移到事件名后方显示（灰色等宽字体）, - 人物标签链接到person.html、地点标签链接到place.h |
| 2026-03-09 | 1971cf2f | event.html显示事件编号，生成流程写入README和SKILL | - build_entity_index.py: 每个事件条目前显示事件编号（如001-001）, - kg/READM |
| 2026-03-09 | 318324b9 | 完善年代推断体系：SKILL文档重写、事件时间索引重建、实体页面更新 | - SKILL_事件年代推断.md 重写：12种推理逻辑模式、8种常见错误、完整基准年表, - 新增 事件时间索引.md |
| 2026-03-08 | e55c2ac7 | 添加中国历史大事年表数据和日期交叉校验脚本 |  |
| 2026-03-08 | 99582262 | 改进事件实体的索引显示 |  |
| 2026-03-08 | 6cc50aef | 实体索引加入事件：3044个事件纳入命名实体索引 | - build_entity_index.py新增事件提取（解析事件索引概览表）, - 生成event.html事件索引 |
| 2026-03-08 | 967a8df4 | 新增三个SKILL文档：实体标注、章节切分、事件提取 | - SKILL_古籍实体标注：11类Token标记体系、消歧方法、工具链, - SKILL_古籍章节切分与编号：Purp |
| 2026-03-08 | 5ae41e1e | 整合两个实用工具到scripts/：对话拆分与赞格式修复 | - fmt_split_dialogues.py：拆分多人对话段落（"X曰"边界）, - fmt_fix_zan.py： |
| 2026-03-08 | 1ffefa58 | 整理脚本：KG相关迁入kg/，文本处理按功能前缀重命名 | - 迁移5个KG脚本到kg/entities/scripts/和kg/vocabularies/scripts/, -  |
| 2026-03-08 | e9f726ae | KG目录重构：按知识类型组织子目录，迁移脚本与数据 | - KG按类型拆分为events/entities/chronology/genealogy/relations/voc |
| 2026-03-08 | 355061ce | 事件提取完成：130章3092个历史事件，新增成语典故330条及提取脚本 | - 完成全部130章事件索引（kg/events/），共识别3092个历史事件, - 事件类型覆盖：政治活动、战争、继位 |
| 2026-03-08 | 01d2fd2f | 新增SKILL文档：古籍知识图谱化方法论，从史记项目提炼的可重用方法 | 涵盖：处理管线6阶段、11类实体标注体系、批量处理脚本模式、, 消歧策略、知识工程方法、项目组织模板、扩展到其他古籍的指 |
| 2026-03-08 | 223abd1c | 整理根目录：脚本移入scripts/，数据移入kg/，合并tools/deprecated/到temp/ | - 5个Python脚本移至scripts/（build_entity_index, build_year_map, d |
| 2026-03-05 | dc8c13d1 | 整理ontology：重命名workspace为ontology，新增知识索引文档 | - workspace_manifest.json → ontology_manifest.json，内部字段同步更新, |
| 2026-03-05 | 2425fad6 | 增加了用anything2ontology生产的知识标准知识单元（SKU），含facts和skills |  |
| 2026-02-10 | 2580cfcc | 语义消歧重构：元数据驱动，不修改原文 | - 重写 disambiguate_names.py：生成 disambiguation_map.json 元数据，,  |
| 2026-02-09 | e1140f12 | 更新README免责声明、CHANGELOG实体索引条目、TODO进度，完善发布流程 | - README: 添加AI辅助生成免责声明，新增实体索引相关条目和目录结构, - CHANGELOG: 新增"命名实体 |
| 2026-02-09 | f586a618 | 命名实体索引系统：11类实体索引页面+正文实体链接+别名自动检测 | - 新增 build_entity_index.py：扫描130章标注文件，提取实体并生成索引HTML, - 新增 au |
| 2026-02-08 | e7e62877 | fix:： 遗漏的临时脚本 |  |
| 2026-02-08 | 11d33403 | 补充CHANGELOG条目和README模型名称更新 | - CHANGELOG：修正文件结构整理条目，补充标注进度统计表, - README：技术栈和致谢中补充Opus 4.6 |
| 2026-02-08 | e5d84291 | 更新README目录结构和CHANGELOG，反映最近的项目重组 | - README：目录结构重写，反映scripts/和doc/组织；更新最新进展, - CHANGELOG：新增3个版本 |
| 2026-02-08 | 0de6edc5 | 整理项目结构：工具脚本移入scripts/，文档移入doc/ | - 工具脚本(lint/fix/extract/analyze等11个)移入scripts/目录, - 项目文档(CHA |
| 2026-02-08 | d6201aac | 添加Linter覆盖率验证文档 | 创建 LINTER_COVERAGE.md：, - 详细验证lint_markdown.py覆盖所有Markdown规范 |
| 2026-02-08 | b28693a6 | 合并Lint规范到FORMAT_SPECIFICATION.md | 详细说明：, 1. 将LINT_GUIDE.md的检查项目列表合并到FORMAT_SPECIFICATION.md, 2 |
| 2026-02-08 | cb60f925 | 在生成脚本中集成质量检查并修复HTML标题 | 1. generate_all_chapters.py集成linter：, - 生成HTML后自动运行lint_html |
| 2026-02-08 | d5c39500 | 重构：用commit链接替换版本号，精简README | CHANGELOG更新：, - 所有版本号标题改为commit链接格式, - 标注进度统计表的版本列改为可点击的comm |
| 2026-02-08 | af47a614 | 更新README：修正统计数据并更新方法论描述 | 统计数据修正：, - 文本标注进度从52/130(40%)更新为130/130(100%), - 标记已完成的标注和HT |
| 2026-02-08 | 2f8f0ade | 重构：整理项目文档结构 | 按功能分类整理根目录的Markdown文档：, ## 移动技术文档到doc/ (3个), - ENTITY_TAGGIN |
| 2026-02-08 | c4ee99f1 | 重构：整理项目Python脚本结构（方案B） | 按照方案B（最小改动方案）整理根目录Python文件：, ## 知识图谱脚本整理, 移动5个kg_前缀脚本到kg/目录： |
| 2026-02-08 | 01e95775 | 修复：知识图谱脚本路径和temp文档更新 | 主要变更：, 1. 更新知识图谱脚本输出路径为相对路径, - kg_build_vocabularies.py: cha |
| 2026-02-08 | dc95939d | 重构：整理项目脚本结构 | 将脚本按用途分类整理：, scripts/ 目录（通用工具）：, - convert_quotes.py / conve |
| 2026-02-08 | 863b6c38 | 重构：统一知识图谱脚本命名和输出路径 | 1. 脚本重命名（统一使用 kg_ 前缀）, - build_vocabularies.py → kg_build_vo |
| 2026-02-08 | 03feca6b | 重构：整理临时批处理脚本到temp目录 | 将开发过程中的临时批处理脚本和报告文档移至 temp/ 目录，保持项目根目录整洁。, 整理内容：, - 18个批处理Py |
| 2026-01-23 | 8455e42f | fix 发布的页面的broken链接修复 |  |
| 2026-01-23 | 245904c4 | 段落序号渲染为小黄框，实体的类型mouseover hint |  |
| 2026-01-22 | 9d98b0be | 引入md的语义标签扩展+渲染为html |  |
| 2026-01-22 | f8ab0f38 | 重构8.1.ttl文件，增加注释属性和类定义，优化结构以提升可读性 |  |

## 三体 (three-body)

| 日期 | 提交 | 主题 | 变更文件 |
|------|------|------|----------|
| 2026-05-10 | edfd91c5 | scripts: 新增 PN 全覆盖映射与缺口分析工具 + 质量体系升级为5级阶梯 | Wiki:, - 新增 analyze_gaps.py（智能缺口分析：TF-IDF 匹配未引用段落至已有页面）, - 新 |
| 2026-04-30 | fed6f5a1 | config: 允许 git commit -F /tmp/* 权限 | - settings.json 新增 git commit -F /tmp/* 到 allow 列表 |
| 2026-04-30 | 2f1ac4b6 | docs: 更新 README/CHANGELOG + 新建「关于」页面 + permission 调整 | Docs:, - README 数据更新（1,200+ 词条、950+ featured、K=59,000+）, - C |
| 2026-04-30 | 334db4fa | history: 批量记录 148 章修订历史（butler publish 触发） | History:, - 148 个 chapter 浏览记录文件追加修订条目 |
| 2026-04-30 | e6abe1f3 | skills: 新增 beaver/editor/serendipity 三个 skill + 更新 butler | Skills:, - 新增 beaver（文本→Wiki 结构化页面提取工具）, - 新增 editor（三体 Wiki |
| 2026-04-29 | 48228e11 | wiki: 复盘清理56通用概念页 + serendipity新建2页 + 修复针眼画师别名碰撞 | Wiki:, - 复盘清理通用概念页56个（3页合并内容后转重定向：冰→叶文洁、铁→叶哲泰、芯片→智子；27页转为重定向 |
| 2026-04-28 | 92fcf61f | wiki: [R902-918] 新建10页 + enrich-quality批升级×101页 + wikify×27页 | 新建词条:, - 新建 罗辑的「她」/知识分子/光速/蒸汽机/门槛/粮票/幽闭恐惧/虫子/罗宾逊将军/复苏（R917）, |
| 2026-04-28 | be317eeb | chore: 将 skill a2wiki 改名为 beaver |  |
| 2026-04-28 | 26bdafaa | wiki: editor审稿×2轮 + 5词条加基本原理 + serendipity新建「基地与三体」 | editor:, - 移除 四维空间/思想钢印 中过短别名（四维/钢印）, - 扩写 未来史学派：补充核心主张、心灵史学 |
| 2026-04-28 | 3e28927b | wiki: Special:Recent 新增大小变化列 + butler小更新 | 前端:, - renderer.js：最近修订表格新增「大小」列，显示字节增减（+绿/-红/±0灰）, - main.c |
| 2026-04-28 | c609de9e | wiki: 修正「三体世界的技术」误收二向箔 + butler小更新 | Wiki:, - 修正 三体世界的技术：移除二向箔（属歌者文明而非三体文明），更新description, - 修正 极 |
| 2026-04-28 | 8c3f921b | wiki: /serendipity --ext 新建达尔文/莎士比亚/荷马 + butler新建40页（含极权只需五天等） | Wiki:, - /serendipity --ext 新建词条：达尔文（宇宙社会学方法论镜像）、莎士比亚（文学创造力+ |
| 2026-04-28 | be3276bd | wiki: butler扩写10页（叙事意义+质量升级）+ pages.json更新 | Wiki:, - 扩写 恒星呼吸：新增叙事意义（三颗太阳的呼吸隐喻与宿命感），质量 basic→standard, -  |
| 2026-04-28 | 0df60360 | wiki: 新建「人格分析系统」+ butler更新 | Wiki:, - 新建 人格分析系统（三体文明评估执剑人威慑度的监控系统；揭示程心10%/罗辑90%/维德100%的操控 |
| 2026-04-28 | cd3ae0e6 | wiki: 新建「卡夫卡」「屠格涅夫」「凡尔纳」+ 太空电梯链接化 + butler更新 | Wiki:, - 新建 卡夫卡（stub，云天明引用《审判》理解赴死的孤独本质）, - 新建 屠格涅夫（stub，《门槛 |
| 2026-04-28 | 3b184ec6 | wiki: /serendipity新建「爱伦·坡」+ 默斯肯大旋涡/杰森链接化 + butler新建6页 | Wiki:, - 新建 爱伦·坡（大低谷中失传的公元作家，其旋涡小说经杰森口述留存，隐喻太阳系二向化命运）, - 更新  |
| 2026-04-28 | bc81fbd8 | wiki: /serendipity新建「探知可逆定律」「构造长度」+ butler新建11页 | /serendipity探索产出:, - 新增 探知可逆定律（歌者援引的宇宙观察法则，与黑暗森林法则互补）, - 新增  |
| 2026-04-28 | 2057b5a4 | wiki: 新增 build_list_pages.py + chapter-scan 进度 + Butler 日志更新 | wiki/scripts:, - 新建 build_list_pages.py：列表页生成脚本，定义22个主题列表页（按 |
| 2026-04-28 | 7d0b26a3 | a2wiki: 升级步骤2三遍扫描 + 三体II/III全量处理完成 | skill/a2wiki:, - 更新 SKILL.md：步骤2新增三遍扫描结构（Narrative/Fact/Skil |
| 2026-04-28 | 0cf32ca7 | feat: /chapter-scan skill + chapter_scan.py 逐章反思工具 | Skills:, - 新增 .claude/skills/chapter-scan/SKILL.md：逐章反思 skil |
| 2026-04-28 | c86fc590 | wiki: README增加参与方式说明（禁止人工编辑，Issue参与）+ butler增补词条 | README:, - 新增「参与方式」章节：说明wiki不接受直接人工编辑，唯一参与途径是提交GitHub Issue（ |
| 2026-04-28 | 295e1e82 | wiki: 新建6个skill/quote页面（黑暗森林推导/歌者决策/执剑人框架/面壁策略/消灭你与你无关/宇宙安全声明悖论） | Wiki:, - 新建 黑暗森林推导框架（type=skill：两条公理→猜疑链→技术爆炸→黑暗森林法则完整推导链）,  |
| 2026-04-28 | 4a82e271 | wiki: 新建11个未来器物stub词条（个人失重推进器/超导腰带/全息显示/数据手套/智能服装/无线供电网络/冬眠舱/人形智子/掩体/合 | Wiki:, - 新增 个人失重推进器（威慑纪元太空站个人移动设备，3条corpus引文）, - 新增 超导腰带（黑暗森 |
| 2026-04-28 | bc0f2ff6 | wiki: [A] Butler新建11页（信息窗口/北欧伊甸园/发射部/巨树建筑/林云/种子/红色开关/莫尔斯电码/长老/于维民/刘晓明） | wiki/public:, - 新建 信息窗口（威慑纪元泛在界面技术）, - 新建 北欧伊甸园（罗辑隐居北欧庄园，多位面 |
| 2026-04-28 | b2e88ed8 | skills: 新增 a2wiki | a2wiki skill:, - 新增 SKILL.md：任意文本→Wiki, 转化流程（三层查重/三知识类型/四分枚举 |
| 2026-04-28 | cdc61e9e | wiki: 24个高引用词条极大扩展，全部升至15,000+字节 | 词条扩写:, - 新增/扩展 24 个引用量最高的核心词条（智子/程心/罗辑/叶文洁/三体文明/黑暗森林法则等）, -  |
| 2026-04-28 | 61c0014e | wiki: 新增23个主题列表页 + CC BY-SA 4.0版权声明 + README重写 | 列表页（build_list_pages.py，语义查询驱动）:, - 新增 按书册: 列表·地球往事词条 / 黑暗森林 |
| 2026-04-28 | 75b87b26 | project: CHANGELOG Phase 11b/c + gitignore private/ + 前端样式与注册表更新 | 项目文档:, - 更新 CHANGELOG.md：补充 Phase 11b（双层锁架构升级）、Phase 11c（队列归 |
| 2026-04-28 | 2e4b33a3 | skills: 新增 /msg Claude skill（生成 Git 提交消息草稿） | .claude/skills:, - 新增 msg/SKILL.md：/msg skill 正式注册为 Claude C |
| 2026-04-28 | 64a5c34f | skills: Butler 多实例架构升级 + W9反思 + 探索脚本增强 | skills:, - 更新 SKILL_Butler多实例设计：重构为"两层锁架构"文档（轮次锁+页面锁），, 详述 l |
| 2026-04-28 | 505c48ba | skills: W10 新增四类内务专项规范 + H26 名场面发现任务 | skills/W10:, - 新增 SKILL_W10c_Butler词汇链接化.md（H24 wikify 操作细则） |
| 2026-04-28 | ad42b99d | wiki: [破壁人] R736-748 theory页系统增补——科学真实性讨论+Wikipedia对比分析 | **本批次工作（R736→748）**：, ## 科学真实性讨论（基于李淼《三体中的物理学》）, 为所有17个 theo |
| 2026-04-28 | c4e99a7f | wiki: [执剑人] R726-744 名场面扩充+alias修复+skill更新（K→37848，827页） | 新建页面:, - 章北海陨石暗杀（featured，黄河站合影狙击，陨石子弹）, - 水滴消灭舰队（featured，末 |
| 2026-04-28 | a9e02d4c | wiki: [幸存者] R741 主页词条深度强化×7页 + 新建10类分类列表页 | Wiki:, - 深度强化 叶文洁（增补ETO派系分裂/寂静的春天/宇宙社会学两公理）, - 深度强化 广播纪元（增补澳 |
| 2026-04-28 | c7668892 | wiki: R717-724 系统性修复missing-canonical-alias（K→36906，806页） | Wiki:, - 批量补加 canonical alias（54页，三批）：, - R717: 大低谷/阶梯计划/雪地工 |
| 2026-04-28 | bb87f1c3 | skills: W5增加F2 wikify边界检查 + alias白名单机制 | Skills:, - W5 新增 F2 节：wikify标注边界正确性检查（每次W5必做）, - 风险四层分级：🔴禁止（ |
| 2026-04-28 | 26a84c8b | wiki: R609-614 W5反思+质量修复（222页降级恢复）+compute_quality.py防降级补丁 | Wiki:, - W5第13次反思（R609统帅）：Dream Round #4，提案H20(pn-audit)+A1快 |
| 2026-04-28 | d5dc7f44 | butler: R612-613 执剑人 wikify+YAML修复日志补录 | butler:, - R609: fix-yaml×5页（威纳尔/斯科特/李维/瓦西里/蓝西，description A |
| 2026-04-27 | d6543742 | wiki: butler状态同步 + 注册表更新（R562-564） | Butler:, - R562 /wiki发布：commit 46b3b69，R552-562新建10页+修复alias |
| 2026-04-27 | f35c6a6a | wiki: 注册表/recent更新 + settings.json hook 改为动态路径 | - pages.json：新增60个词条注册（R544-550，含天文/三体人物/历史人物）, - recent.jso |
| 2026-04-27 | c5464ada | wiki: butler状态同步（R543→550，新建60页，K→14287） | actions.jsonl 记录 R544-551 操作（create-page、discover、reflect-w5 |
| 2026-04-27 | d13e9eaf | frontend: 首页 SVG 印章重构——PNG 嵌入 + hover 提示 + 底部对齐 | - 诗句改用 poem-seal.png 嵌入（Pillow 生成篆字图）, - 印章定位改为右下角贴边（xMidYMa |
| 2026-04-27 | 6f51cfef | scripts: hook 路径从硬编码改为从 stdin 动态推导 | auto_record_revision.py 改用 _find_root() 函数，, 从 stdin file_pa |
| 2026-04-27 | c2c405bb | wiki: [A] R427-442 新建8页（地球之子、引力波发射台/广播系统、技术公有化、红色联合、绍琳、茶道谈话、赫尔辛根默斯肯） | Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com> |
| 2026-04-27 | 2c8842ec | butler: 多实例并发规范更新（SKILL 锁协议 + WU 1000） | SKILL.md 全面重写启动流程：claim_round/release_round 锁协议九步闭环、, 候选准备在领 |
| 2026-04-27 | 5a7166bb | butler: 多实例并发锁系统（lock_manager + claim/release） | 新增 lock_manager.py 统一锁 API：轮次锁（round_N.lock）支持多页声明、, 页面冲突检测（ |
| 2026-04-27 | daf55197 | wiki: butler状态同步 + 注册表/recent更新（R465-469） | Logs:, - actions.jsonl：记录R465-469各轮动作（enrich阳光计划/太空城/世界科学院）, |
| 2026-04-27 | 34e160e5 | wiki: [统帅] R465-469 enrich 3页（阳光计划/太空城/世界科学院）+ butler脚本升级 | Wiki:, - enrich 阳光计划：补充弱/强方案原文引文 + 东郭族外号 + 公众情感转变（+3条PN）, -  |
| 2026-04-27 | bf9f173a | wiki: [统帅] R460-464 达成全库精品里程碑 + 新建10页 + enrich 3页 | Wiki:, - 🎯 全库 122/122 精品（历史首次），K 7055→7814, - 新建 前进四（四级加速/深海 |
| 2026-04-27 | 1a23fb14 | wiki: [幸存者] R443-459 新建12页（亨特、雷志成、螳螂号、乱纪元、无限边疆号、红岸系统、太阳系预警系统、阳光计划、联合国、 | Wiki:, - 新增 亨特（万有引力号潜伏者，50年守护引力波销毁使命，反执剑人）, - 新增 雷志成（红岸政委，发现 |
| 2026-04-27 | 5ed4507b | butler: 多实例并发机制 + 命名实例体系（Phase 11） | skills:, - 更新 .claude/skills/butler/SKILL.md：新增固定命名实例表（统帅/幸存 |
| 2026-04-27 | 81dd0280 | docs: 新增 CHANGELOG，更新 README 词条数量 | - CHANGELOG.md：按 10 个功能演进阶段记录项目历史，从基础骨架到 JSONL 迁移, - README. |
| 2026-04-27 | e1de2f09 | history: 迁移 205 个 history 文件 .json → .jsonl | 删除旧格式（倒序 JSON 对象），新增 JSONL 格式（每行一条修订记录，正序）。, 涵盖三体I/II/III 全部 |
| 2026-04-27 | 08b3fd82 | scripts: history 格式迁移 .json→.jsonl，修正脚本注释与文档 | - record_revision.py：per-page history 改为 JSONL（flock + appen |
| 2026-04-27 | b3941cd1 | docs: README 文件树更新为 recent.jsonl，.gitignore 补充 *.pyc | docs:, - README.md：文件树中 recent.json → recent.jsonl（append-on |
| 2026-04-27 | 02b93a55 | skills: 新增 /commit 分组提交 skill，更新 /wiki 说明 | skills:, - 新增 .claude/skills/commit/SKILL.md：/commit skill，按 |
| 2026-04-27 | 054ed249 | scripts: recent.json→jsonl 改造 + butler 并发三脚本 | scripts:, - record_revision.py：recent 改为 O_APPEND 追加 recent. |
| 2026-04-27 | de9599c2 | config: 新增 git add 权限白名单 + PostToolUse revision hook；更新 butler 运行日志 |  |
| 2026-04-27 | 0cfe0569 | 加速页面增长：新增 discover_corpus.py，修复 W1 队列盲区 | Butler:, - 新增 wiki/scripts/butler/discover_corpus.py：语料频率扫描， |
| 2026-04-27 | 56aae7b9 | 根治 quality_score 污染源文件：改为 build_registry 动态计算 | Scripts:, - build_registry.py：从页面内容动态计算 quality_score，不再读 fr |
| 2026-04-27 | 50e43309 | R358→R360：丰富5页词条，score提升至69，sync补录65页revision历史 | Wiki:, - 更新 关一帆（宇宙学宏观视野叙述补充，score 67→69）, - 更新 曲率驱动飞船（黑暗森林悖论 |
| 2026-04-27 | 09cffed2 | 修复统计页：新增 compute_knowledge.py，生成 knowledge_latest.json + timeline | Wiki:, - 新增 wiki/scripts/compute_knowledge.py：计算 K 值、质量分布、链接 |
| 2026-04-27 | 87e33a6b | R340→R356：批量丰富18页词条，score提升至68+，修正stale frontmatter | Wiki:, - 丰富 叶文洁（补PN叶哲泰精神描写，pn 9→10，score 66→68）, - 丰富 云天明（补老 |
| 2026-04-27 | e9422d38 | R323→R339：丰富16页词条，score全部提升至65+ | Wiki:, - R328 云天明三则童话：+5 PN，score 56→67, - R329 光粒：+3 PN，sco |
| 2026-04-27 | 2f09a041 | R320→R322：丰富3页词条（费米悖论/宇宙闪烁/引力波广播），score全部提升至68 | Wiki:, - 更新 费米悖论：补入5条PN引文（2-22-032等），score 56→68, - 更新 宇宙闪烁： |
| 2026-04-27 | f3b4ca6d | R306→R320：丰富12页词条，score提升至65+，补充原文引用 | Wiki:, - 更新 丁仪、三体星系、三体舰队、光速飞船、关一帆、四维碎块、宇宙社会学、审判日号、掩体计划、曲率驱动飞 |
| 2026-04-27 | 01347e83 | R290→R305：丰富16页词条，score提升至65+ | Wiki:, - enrich 三体文明/汪淼/云天明/史强/古筝行动/杨冬/地球三体组织/面壁计划/黑暗森林威慑/威慑 |
| 2026-04-27 | 15676daa | R273→R289：丰富11页词条，提升score至65+ | Wiki:, - 丰富 执剑人（score 62→65，内联PN×2）, - 丰富 叶文洁（score 61→65，内联 |
| 2026-04-27 | 98ce788f | R255→R272：W5第8次反思，丰富11页词条，score提升 | Wiki:, - W5 R261反思：新增QR-004回退检测规则, - 维德、智子、星环集团、归零者、阶梯计划：sco |
| 2026-04-27 | c869c653 | R239→R254：B5批量修正16页score，丰富8页词条内容 | Wiki:, - B5分数修正(frontmatter低估)：威慑纪元→61, 三体星系→60, 光粒→65, 罗辑→6 |
| 2026-04-27 | 1a973c00 | 重构 docs/：改用符号链接，更新 butler 日志及2页内容 | docs/:, - 删除直接复制的 css/main.css、所有 js/*.js、pages/*.md、pages.j |
| 2026-04-27 | 42d22cbd | R222→R238：A6补全tags 5页，丰富9页词条，W5第7次反思 | Wiki:, - A6 fix-tags: 威慑纪元、黑暗森林打击、地球三体组织、曲率驱动飞船、黑暗森林威慑, - en |
| 2026-04-27 | db3a16c1 | R215→R221：A6修复5页tags，伊文斯+歌者丰富，revision流程修复 | Wiki:, - A6 fix-tags: 伊文斯(54→56), 歌者(52→54), 水滴探测器(53→55), 猜 |
| 2026-04-27 | 8f4769b4 | R205→R216：修复recent自动更新、butler队列空fallback、W5 Dream机制，新增skill规范 | Wiki:, - 修复 recent.json 不自动更新（W2记账加 record_revision.py，publi |
| 2026-04-27 | fed72ade | R188→R204：丰富14页，W5第6次反思，B5批量修正47页score，所有非章节页featured≥50分 | Wiki:, - 丰富 关一帆(51→60)、四维碎块(51→62)、宇宙闪烁(51→59)、技术爆炸(51→59),  |
| 2026-04-27 | e0fe4d0b | Butler R58-R68：词条质量整轮，新增古筝行动，H-P2全清 | 词条新增:, - 新增 古筝行动（飞刃截舰事件，4条PN引文，standard）, 词条补PN / 质量升级: |
| 2026-04-27 | 98af1a93 | 新增项目 README | README.md（新增）:, - 项目概览：词条数、章节数、PN 系统、质量分级说明, - 功能介绍：百科词条、原文章 |
| 2026-04-27 | f937d8b3 | 更新 Butler 运行日志与 recent.json | wiki/logs/butler:, - round_counter.txt：轮次更新至 35, - actions.j |
| 2026-04-27 | ceb7a78e | 更新修订历史：追加 Butler 本轮编辑记录 | wiki/public/history（160个文件）:, - 158个章节与词条页面追加新修订条目（质量字段更新、内容 |
| 2026-04-27 | b2936b0f | 新增页面 CRUD 脚本，完善发布与历史记录流程 | wiki/scripts（新增）:, - add_page.py：新建页面并自动写入修订历史，防止 slug 重复, - |
| 2026-04-27 | 34c9b423 | 更新 Butler/Wiki skill：引入三队列、质量分重算、周期调度优化 | .claude/skills/butler/SKILL.md:, - 描述更新为三队列系统（content/housek |
| 2026-04-27 | 3e5b7b6d | Butler R30-R34：3新页+内务修复+W5反思应用 | Wiki:, - 新增 申玉菲（三体I，女海明威，停下来试试，三体游戏玩家）, - 更新 二向箔（basic→stand |
| 2026-04-27 | 1d499fd5 | Butler R18-R29：新增12页+W5反思+三队列完善 | Wiki:, - 新增 宇宙闪烁（三体I，3K背景辐射莫尔斯倒计时）, - 新增 幽灵倒计时（三体I，1200小时只对汪 |
| 2026-04-27 | 74085ee7 | 新增 Butler 运行日志与项目配置文件 | .gitignore:, - 忽略 wiki/logs/wiki-server.log, wiki/.claude/se |
| 2026-04-27 | 9d0b89bb | 重构前端渲染逻辑，新增质量徽章与原文跳转标签 | wiki/public/css/main.css:, - 新增首页单列布局（body.is-home）, - 新增文章标 |
| 2026-04-27 | a3533621 | 为23个词条页面写入 quality 等级字段 | wiki/public/pages（23个词条）:, - 新增 quality、quality_score frontm |
| 2026-04-27 | d6475c4a | 新增修订历史、质量评估、语料导入等脚本工具链 | wiki/scripts（新增）:, - record_revision.py：写入 history/<page>.js |
| 2026-04-27 | a5c516f0 | 扩充 Butler skill 文档体系：新增质量标准、反思与内务 skill | .claude/skills/butler/SKILL.md:, - 更新语料路径为 corpus/utf8/（UTF- |
| 2026-04-27 | dba0a2f1 | Butler R1-R16：新增16个核心词条，页面总数160 | Wiki:, - 新增 汪淼（三体I主角，纳米材料教授，幽灵倒计时经历）, - 新增 面壁者（四名面壁者制度，罗辑唯一成 |
| 2026-04-27 | 1523f710 | 新增三体全三册原文 Wiki 页面及 PN 引用插件 | wiki/public/pages:, - 新增三体I全37章节页面（疯狂年代→后记）, - 新增三体II（黑暗森林）序 |
| 2026-04-27 | 94aea36c | 重构 butler skill：精简启动器 + 建立 skills/ 文档体系 | 结构：, - .claude/skills/butler/SKILL.md 精简为启动器（60行），引用 skills/ |
| 2026-04-27 | dc0aca80 | 注册插件列表并统一服务端口为 1453 | wiki/public:, - 更新 plugins.json，注册五个插件（footnote、math、semanti |
| 2026-04-27 | bcc6b19c | 新增插件系统及服务启动脚本，默认端口改为 1453 | wiki/plugins:, - 新增 backlinks 插件（反向链接，自动扫描页面引用）, - 新增 footno |
| 2026-04-27 | 6f8451e3 | 新增 butler skill 及语料工具链 | Butler:, - 新增 .claude/skills/butler/SKILL.md（永续 loop：选任务→读语料 |
| 2026-04-27 | 34c3df62 | 建立三体 Wiki 发布流程与 Claude 配置 | .claude/:, - 新增 settings.json（git 权限限制）, - 新增 skills/wiki/SK |

## 红楼梦 (honglou)

| 日期 | 提交 | 主题 | 变更文件 |
|------|------|------|----------|
| 2026-05-12 | b065f7d1 | docs: 补充段落拆分/破折号修复全过程总结 + 批处理脚本 | Docs:, - 新增 段落拆分全过程总结.md（完整过程文档）, - 新增 破折号修复过程总结.md（五种模式分类/决 |
| 2026-05-12 | 382bdd15 | butler: 补充 recent 日志文件(36-38轮) |  |
| 2026-05-12 | 27e74bd0 | butler: 更新 recent 跟踪日志 + 清理旧备份 | Butler:, - 更新 recent.diff.jsonl（新增79条变更记录）, - 更新 recent.lite |
| 2026-05-12 | 643246b0 | wiki: 全库标点规范化(——→，/：等) + registry重建 | Wiki:, - 1308页标点规范化：破折号(——)统一替换为逗号/冒号等句读符号，使行文更流畅, - 63条历史记录 |
| 2026-05-12 | 63252f74 | wiki: 新建氆氇/猞猁狲两页(服饰织物) + registry重建 + butler维护 | Wiki:, - 新增 氆氇（藏地羊毛织物，第105回抄家清单）, - 新增 猞猁狲（猞猁皮裘，第53回贾珍披猞猁狲大裘 |
| 2026-05-09 | b33c2e57 | skill: 质量体系升级为五级阶梯(stub→premium) + 类型特化标准 | skills:, - enrich: 从三档(stub/basic/standard)扩展为五级(stub→premiu |
| 2026-05-09 | 9e677682 | wiki: R1752→1768 新建4页(人物/概念) + alias-fix×5 + lint-fix×2 + H20(18条) | 新建:, - 四姐儿（人物，贾府旁支）, - 蜜青果（概念，太虚幻境仙果） |
| 2026-05-09 | d1ba7518 | wiki: R1718→1734 新建10页(故事/概念) + H20(255条) + D1+H10 + butler R1718→1734 | story-pages:, - 新增 秋爽斋结海棠社（第三十七回）, - 新增 静日玉生香（第十九回） |
| 2026-05-09 | fa2c73ff | wiki: R1701→1717 新建14个故事页 + H20 wikilink(516条) + W5反思 + butler R1701→1 | story-pages:, - 新增 制灯谜、宝玉中邪、宝玉神游太虚幻境、宝玉祭晴雯、宝玉诉肺腑, - 新增 栊翠庵品茶 |
| 2026-05-09 | 8a6cb4b4 | wiki: R1698→1700 enrich-dash-fix×7页 + create×1 + butler R1698→1700 | 破折号修复:, - 婚礼葬礼/饮酒/送礼与走后门/诗谶/吵架与骂人/谣言与流言/攒钱与典当, - 替换不当破折号为规范标 |
| 2026-05-07 | f7d94cf8 | wiki: R1671→1681 enrich-quality×22页叙事功能 + D1+H10 + H20 wikilink(354条)  | 叙事功能-enrich:, - 新增 一僧一道/世袭/丫头/世交/芙蓉女儿诔/红楼梦十二支曲, - 新增 金陵十二钗判词 |
| 2026-05-07 | 005697cc | wiki: R1658→1665 enrich-quality×10页叙事功能 + D1+H10 + H20 wikilink(674条)  | 集中 enrich-quality:, - 新增 ##叙事功能：佛道、努嘴、梧桐、卷棚、天命、时文、姑子、差役、香菱咏月 |
| 2026-05-07 | 7aeb87e3 | wiki: R1637→1649 enrich-quality×18页叙事功能 + H20 wikilink(234条) + D1+H10  | Wiki:, - enrich-quality×16页叙事功能: 丫鬟竞争/花墙/生病与医药/装神弄鬼/书信/哽咽/长生 |
| 2026-05-07 | 9fc78187 | wiki: R1626→1632 enrich-quality×10页叙事功能 + H17 coverage-scan + butler R | 叙事功能深化（10页）:, - 概念页: 潇湘妃子/悼红轩/可卿身世/抄检动机/尤氏姐妹/珍蓉聚麀/一从二令三人木/丫鬟 |
| 2026-05-07 | 4ba23dbb | wiki: R1600→1614 enrich-quality×18页叙事功能 + H20 wikilink(421条) + D1+H10+ | 叙事功能深化:, - 新增 第二回回前诗/宝琴·西江月/端阳佳节/金蝉脱壳/秦可卿遗言/红楼预言, - 新增 梦幻/说书 |
| 2026-05-07 | f917b1a9 | wiki: R1591→1598 enrich-quality×10页叙事功能 + H17 + W5反思 + D1+H10 + butler | 叙事功能深化:, - 晚韶华/红楼梦引子 — 判曲收束与引子定调, - 杏帘在望/娇杏赞 — 代作叙事与反讽对位 |
| 2026-05-07 | e6a66a30 | wiki: R1589→1590 enrich-quality×4页 叙事功能 + butler R1589→1590 | 叙事功能新增:, - 富贵闲人/春恨秋悲皆自惹/戏曲/绛洞花主, 批次: R1589→1590 · butler R15 |
| 2026-05-07 | 73210738 | wiki: R1581→1588 enrich-quality×16页 + D1+H10 + H20 wikilink + butler R | 叙事功能新增(16页):, - 十二支曲判词(4): 喜冤家/好事终/元春判词/秦可卿判词, - 概念(4): 木石前盟 |
| 2026-05-07 | dd8b5bdf | wiki: R1575→1580 enrich-quality×12页 叙事功能 + butler R1575→1580 | 叙事功能:, - 十二支曲(5): 乐中悲/喜冤家/好事终/惯养娇生笑你痴/惜春判词, - 螃蟹咏(3): 黛玉/宝钗/ |
| 2026-05-07 | 82f4e2d3 | wiki: R1548→1563 enrich-quality×28 + H17 + H20 + D1+H10 发布 | A2 enrich:, - R1548 惜春·海光灯谜/飞鸟各投林, - R1549 探春·万象争辉/绿珠·五美吟 |
| 2026-05-07 | 7bcadbab | wiki: R1544→1547 enrich-quality×6 + 发布 | 叙事功能深化:, - 十二支曲（概念·判词抒情复调）, - 薇_(植物)（植物·龄官画蔷字形叙事） |
| 2026-05-07 | 90beec37 | wiki: A2 enrich-quality 16页(姻缘/檀/虎/石头城/袭人判词/巧姐判词/十二花容/惜春·文章造化/探春灯谜/香菱判 | Enrich-quality:, - 新增 姻缘 — 语义战场分析（金玉vs木石）, - 新增 檀_(植物) — 富贵等 |
| 2026-05-07 | 735d18c5 | wiki: A2 enrich 14页(惠泉酒/自行人/经炀帝行宫/玻璃炕屏/桓温/八珍益母丸/疗妒汤/红麝串/酸笋鸡皮汤/长恨歌/烟霞闲骨 | enrich-quality:, - 惠泉酒 文化意蕴，凤姐世故与湘云天真分野, - 自行人 叙事功能，薛蟠带物见童心 |
| 2026-05-07 | 801e5245 | wiki: A2 enrich 14页(贾芝/巡抚/梨花/散花寺/洛神/省亲别墅/茶具/宿孽/缮国公/馒头庵/王嬷嬷/梦幻/养生堂/斗草)+ | enrich-quality:, - 贾芝 族谱位置分析，草字头辈边缘人物深化, - 巡抚 叙事功能，吴巡抚拜会贾政的政 |
| 2026-05-07 | 5b4f9494 | wiki: A2 enrich 14页(痴情司/春感司/一从二令三人木/万艳同杯/世事洞明皆学问/丁香/上头/义忠亲王老千岁/中庸/东方朔/ | enrich-quality:, - 痴情司 太虚幻境司署序位深化, - 春感司 四季情感体系深化 |
| 2026-05-07 | bdd87670 | wiki: A2 enrich 14页(金陵/蚩尤/凤冠霞帔/灌愁海/靶镜/围棋/良儿/张若锦/赵天梁/赵天栋/共工/孽海情天/秦显家的/结 | Wiki:, - 更新 金陵（叙事功能，+1273B）, - 更新 蚩尤（历史谱系，+1249B） |
| 2026-05-07 | 6b281255 | wiki: A2 enrich 12页(青苔赋/宿慧/爬灰/春宫/太平县/花墙/大红箭袖/离恨天/遣香洞/千红一窟/嫦娥/春恨秋悲皆自惹)+ | Wiki:, - 更新 青苔赋（文学典故，+910B）, - 更新 宿慧（叙事功能，+985B） |
| 2026-05-07 | 2e7a9783 | wiki: A2 enrich 12页(茗碗/题邸间壁/面茶/衍圣公/偕鸾/小霞/小鹊/蝉姐儿/讪笑/贾蘅/锦乡侯/阴阳司) + butle | Wiki:, - 更新 茗碗（陈设美学，+1012B）, - 更新 题邸间壁（射覆手法，+1086B） |
| 2026-05-07 | 27a10cbc | wiki: A2 enrich 8页(三生石/凹晶溪馆/葫芦/黛玉剪香囊/大荒山/灵河/花溆/插屏)+W5反思 + butler R1245 | Wiki:, - enrich 三生石(+1076B)增补三生典故与木石前盟, - enrich 凹晶溪馆(+1013B |
| 2026-05-07 | 6de90c9a | wiki: A2 enrich 14页(桂花糕/奶油卷酥/燕窝粥/活络丹/客中行/虾丸鸡皮汤/杏林春燕/风月/酱萝卜炸儿/酒酿清蒸鸭子/黍( | Wiki:, - enrich 黍(植物)(+946B)增补螃蟹咏禾黍与黍离典, - enrich 缠丝白玛瑙碟(+96 |
| 2026-05-07 | 0c68ea9b | wiki: A2 enrich 14页(胭脂鹅脯/击鼓传花/火腿鲜笋汤/联珠帐/参汤/抹胸/盖头/梦甜香/放春山/端阳佳节/还泪/灰侍者/傅 | Wiki:, - enrich 胭脂鹅脯(+909B)增补烹饪工艺与生日筵, - enrich 击鼓传花(+1061B) |
| 2026-05-07 | 45ac4640 | wiki: A2 enrich 19页(火腿炖肘子/皮肤滥淫/还泪/灰侍者/傅秋芳/雨村判葫芦案/风月债/花冢/锦幔/桂圆汤/泥鳅/炮竹/毡 | Wiki:, - enrich 火腿炖肘子(+1081B)增补烹饪背景与社交语境, - enrich 皮肤滥淫(+124 |
| 2026-05-07 | e7da9c79 | wiki: A2 enrich 11页(三十六计/叶生/吴贵媳妇/永兴节度使/木居士/定窑/雨村进京/机括/银灯/玉皇大帝/走风)+W5反思 | Wiki:, - A2 enrich-quality 11页: 三十六计(兵法例证), 叶生(道士榜文), 吴贵媳妇(程 |
| 2026-05-07 | 0839bd5f | wiki: A2 enrich 12 stub页(药官/玫瑰卤子/走水/马嵬坡/昭君/抄手游廊/长生殿/郑好时/杜牧/体仁院/洪昇/赵简子) | Wiki:, - A2 enrich-quality 12页: 药官(→2073B,假凤泣虚凰), 玫瑰卤子(→1986 |
| 2026-05-07 | aa30be67 | wiki: H5新建4页(乳母/鲁智深/抓周/子系中山狼)+A2 enrich 2页+W5反思 + butler R1124→1137 | H5 create-page:, - 新建 乳母（concept, 乳母制度/李嬷嬷/赵嬷嬷）, - 新建 鲁智深（pe |
| 2026-05-07 | aa54d896 | wiki: H4 enrich收官+H5新建4页(贾琏偷娶尤二姐/痘疹娘娘/京营节度使/东方朔)+D1+H10+H20 + butler R | H4 enrich:, - 收官：xxx PN参考文献替换完成（9页：一代不如一代/女儿诗/司法腐败/不裁人之谜/中庸/ |
| 2026-05-07 | f93beede | wiki: 8轮H4 enrich替换21页xxx PN + D1+H10 + W5反思 + butler R1088→1105 | H4 enrich:, - 替换21页xxx PN占位符为已核验PN或待考证, - 性器官(12refs)/赌博(5)/ |
| 2026-05-07 | f8257da8 | wiki: 22页H4 enrich替换xxx PN + 4页新处理 + butler R1080→1088 | H4 enrich:, - 替换22页xxx PN占位符为实际编号（含待考证标记）, - R1080: 贾府余财/妙玉之 |
| 2026-05-07 | 6f9dea50 | wiki: 22页批量修正 PN 占位符 + butler 日志 | 批量化修复 xxx 占位 PN 编号为实际段落编号。, Co-Authored-By: Claude Opus 4.7  |
| 2026-05-06 | 3d75922a | wiki: butler R1055→1070 idle循環 + R1056/R1067 D1+H10 + R1066 H20 + R107 | Butler:, - R1055-R1070: idle队列空, - R1056/R1067: D1+H10扫描(系统稳 |
| 2026-05-06 | 05106319 | wiki: butler R1047→1053 idle循环 + R1053 H20 + 队列清理 + R1054发布 | Butler:, - R1047-R1052: idle(队列空), - R1053: H20 wikilink-pas |
| 2026-05-06 | 3bfc3f9b | wiki: butler R1021→1036 idle轮 + R1023/R1034 D1+H10 + R1027 H20 + queue | Butler:, - R1021-R1036: idle轮(队列空), 含R1023/R1034 D1+H10健康扫描( |
| 2026-05-06 | 7deb7a5d | wiki: 全书索引补7节 + H20 wikilink增量 + butler R1004→1019 | Wiki:, - 全书索引新增章回/故事/饮食/游戏/动物/植物/列表7节，调整其他类type_any, - H20 w |
| 2026-05-06 | f30793d5 | wiki: 36页补quality + 4页补description + 人物索引/全书索引更新 + butler R986→1002 | Wiki:, - 修复: 36页缺quality字段补standard (H10), - 修复: 4页空descript |
| 2026-05-06 | c155d6f5 | fix: 提交 bulk_wikilink REG_PATH 修复 + build_registry backlinks 增强 | - fix(bulk_wikilink): REG_PATH 指向 expired docs/wiki/data/pag |
| 2026-05-06 | 0dca19a6 | wiki: H20 wikilink回填20252条 + 人物索引/全书索引更新 + 反向链接修复 + butler R970→985 | Wiki:, - 修复 bulk_wikilink.py 的 registry 路径(过期→当前)，补齐 1890 页/ |
| 2026-05-06 | 744b9dfd | wiki: W8深化10人物页(黛玉/宝钗/元春/迎春/惜春/可卿/莺儿/麝月/宝琴/岫烟/刘姥姥) + butler R901→918 | W8深化:, - 新增「他人眼中的X」「作者笔法」精品节：林黛玉/薛宝钗/贾元春/贾迎春/贾惜春/秦可卿/莺儿/麝月/薛 |
| 2026-05-06 | 8dc235ef | wiki: W8深化12人物页「他人眼中的X+作者笔法」+ butler R886→899 | W8深化:, - 新增精品页节：史湘云/妙玉/平儿/晴雯/李纨/王夫人/紫鹃/袭人/贾探春/贾母/贾琏/香菱, Butl |
| 2026-05-06 | ff0e0371 | wiki: 新增8词条（龙禁尉/四王/缮国公等）+ 4别名 + butler批次 |  |
| 2026-05-06 | ab707a91 | wiki: butler R853→867 清洁轮+周期扫描 | Butler:, - R853 /wiki 发布, - R854→866 清洁轮+D1+H10周期扫描 |
| 2026-05-06 | 54c97fe3 | wiki: butler R833→852 清洁轮+周期扫描 | Butler:, - R833 /wiki 发布（86页升档提交后）, - R834→847 清洁轮+D1+H10+H1 |
| 2026-05-06 | 4e138b94 | wiki: R818→820 批量升档86页standard→featured + R832 H20 wikilink | Butler:, - R816 /wiki 发布（butler元数据）, - R818→820 86页 standard |
| 2026-05-06 | 89b8cc8b | wiki: butler R804→816 管道枯竭轮+W5+H17+H20扫描 | Butler:, - R804-R811 清洁轮（所有管道枯竭）, - R806 H20 wikilink-pass（无 |
| 2026-05-06 | f41bfeb4 | docs: 新增设计文档 6 篇 — butler/前端/语料结构/K-Value/PN体系/多领域适配 | notes:, - butler-design.md: 通用百科自动构建系统设计, - wiki-frontend-de |
| 2026-05-06 | e19a472c | wiki: butler R801 W7贾雨村核验 + R802 W7引文批量去噪 | Butler:, - R801 W7 引文核验：贾雨村页(PN微调), - R802 W7 批量去噪：清除50条W6误判 |
| 2026-05-06 | 9cbc8cf1 | wiki: butler round 798→801 | Butler:, - 轮次推进 798→801 |
| 2026-05-06 | ac4405e7 | wiki: 段落拆分重构(300→200字) + 脚本工具 + 章节反思日志 | 脚本重构：, - split_paragraphs.py: 重构段落拆分引擎，规则对齐 paragraph-split. |
| 2026-05-06 | 616bd955 | wiki: W7/fix-pn 智通 description + /why 诊断文档 + 建页建议 | 页面修复：, - 智通.md: description PN (015-001)→(077-009), - 智通.jso |
| 2026-05-06 | 4f747ed9 | wiki: butler R783→785 W5反思+W7引文核验(智通发现WRONG_PN) | 日志更新：, - actions.jsonl: R783 W5反思+R784 W7张华✅+R785 W7智通✅（发现WR |
| 2026-05-06 | 684dd029 | wiki: R779→782 butler维护+W7引文核验启动+H10扫描+K=101,316 | Butler:, - R779 H17 coverage-scan：2796页无缺失实体，管道枯竭, - R780 W6 |
| 2026-05-06 | 7ac4023e | wiki: 更新 butler 日志至 R781 + 新增 recent diff/lite 日志 | butler 工作日志：, - actions.jsonl: R779 discover (H17 coverage-s |
| 2026-05-06 | 40c6c2f7 | wiki: 新增 W4-W10 等 11 个技能文件 + /why 诊断技能 | 技能新增：, - SKILL_W4_Butler评估与检验.md — 红旗检查、分数计算、rollback 决策, -  |
| 2026-05-06 | d233d900 | wiki: 新增 9 个脚本 + 增强构建工具（单汉字链接检测等） | 新增脚本：, - batch_split_016_120.py — 第 016-120 回批量段落拆分, - butle |
| 2026-05-01 | 0c4da9ca | wiki: R749→764 featured-upgrade×170页+enrich-quality | Wiki:, - featured-upgrade 170页（K=100,797）, - enrich-quality  |
| 2026-05-01 | f389be2e | wiki: R734→748 enrich-quality+引文截断修复+corpus_search跨段搜索 | Wiki:, - fix: corpus_search.py load_chapter_paragraphs 支持续行搜 |
| 2026-04-30 | c85e4fef | wiki: R720→731 enrich-quality 81页+featured-upgrade 170页 — 知识量K=100,839 | R720→R722 enrich-quality:, - 81 basic→standard（所有basic耗尽）, - |
| 2026-04-30 | e49847d8 | wiki: R722 enrich-quality 14页 — 知识量K=100,839 | R722 enrich-quality:, - 酒器/金簪/金钗/钗环/银灯/锦幔/镇国公/靠背/香橼/香盒/马匹/驮轿 |
| 2026-04-30 | 4653d312 | wiki: R671→722 create-page 89页+enrich-quality+知识量K=100,721 | 新增:, - 89个新页面（器物/植物/人物/概念等多类）, 质量: |
| 2026-04-30 | fc97773f | wiki: R660→670 create-page 15页+enrich-quality+知识量K=97,830 | 新增:, - 大妆/大轿/宫灯/小轿/帐幔/毡帘/湘帘/玉尘/碧玉/竹帘/赏银/退步/靠背/香橼/驮轿 共15页, 质量 |
| 2026-04-30 | e683a9ee | wiki: R659→662 enrich-quality 18页+知识量更新 | enrich-quality:, - 高蟾 鸠_(动物) 鸥_(动物) 鹭_(动物) 贾璘 蒋子宁 谢鲸 邢忠 — R6 |
| 2026-04-30 | c9fbf093 | wiki: R647→659 enrich-quality 104页+知识量K=96,173 | Wiki:, - enrich-quality 104页 basic→standard, - 知识量 +898，标准质量 |
| 2026-04-30 | 694fbbb1 | wiki: R646 enrich-quality 8页+段落格式修复587页+知识量K=95,359 | Wiki:, - 新增 enrich-quality 芋/芹/荇/罽/糖/绉/纸/箱笼 8页 basic→standar |
| 2026-04-30 | 0aefc4c1 | wiki: R615→646 enrich-quality 152页+知识量K=95,275 | Wiki:, - enrich-quality 152页 basic→standard（122标准页升级，30新+原有页 |
| 2026-04-30 | 93a5ab4a | wiki: R589→612 enrich-quality 81页+知识量K=93,615 | Wiki:, - enrich-quality 81页（basic→standard）+ wikilink补全, - 知 |
| 2026-04-30 | e8d52606 | wiki: R589→595 enrich-quality 24页+W5反思+D1+H10+知识量K=93,052 | Enrich-quality:, - 24页 basic→standard：金锞/木鱼/袜/熊/鹰/鸭/鹅/鹘/李煜/茗 |
| 2026-04-30 | f6bb8c6b | wiki: R587 butler enrich-quality 8页+知识量K=92,779 | Wiki:, - enrich 李世民/罗隐/薛涛/虬髯客/麈尾/黄幡绰/惜春文章造化/惜春海光灯谜 共8页, - 知识 |
| 2026-04-30 | dc3abd86 | wiki: R580 enrich-quality 8页+知识量K=89,961 | Enrich-quality:, - 8页 basic→standard：西府海棠/柚子/腊八/霜降/心经/针黹/韩信/ |
| 2026-04-30 | 64dc4b0b | wiki: R562→575 enrich-quality 72页+新增10个主题概念页+知识量K=89,876 | Enrich-quality:, - 32页 basic→standard：牛清/贾敷/赏灯/赏脸/逗蜂轩/酒酿/酴醾/ |
| 2026-04-30 | dc9c3b5f | wiki: 新增民俗/新年习俗/婚礼葬礼/各个节日/书信/饮酒+丰富酒令+Butler批量建页+知识量K=89,129 | 民俗百科:, - 新增 民俗 新年习俗 婚礼葬礼 各个节日 书信 饮酒（深度反思）, - 丰富 酒令（女儿令/射覆/占花 |
| 2026-04-30 | f2e26dea | wiki: R545→561 enrich-quality 72页+H20 wikilink 51页+D1+H10+知识量K=88,521 | Enrich-quality:, - 72页 basic→standard（R545-R561，9轮×8页）, H20  |
| 2026-04-30 | 1dcf2cf2 | wiki: R529→544 enrich-quality 64页+H20 wikilink 49页+H18 D1+H10+知识量K=87, | enrich-quality:, - R529: 姹紫/宓妃/宗祠对联/宝琴·西江月/宝相/对对子/寿木/小吉祥儿, - |
| 2026-04-30 | dd713b1c | wiki: R502→510 create-page×30 + enrich-quality×40 + H20 wikilink + 知识量 | Wiki:, - create-page×30: 甄夫人/娇红/费大娘/王兴媳妇/枕霞阁/沁芳亭/北邙山/群芳髓/小蹄子 |
| 2026-04-30 | c0e37544 | wiki: R497→501 enrich-quality 32页+知识量K=84,717 | Wiki:, - enrich-quality×32: 栏杆/笤帚/狐腋/照壁/鹿肉/回避/西游记/玛瑙/镯子/后廊/过 |
| 2026-04-30 | 932698e5 | wiki: R491→493 enrich-quality 16页+新建2页+W5反思+知识量K=83,970 | Wiki:, - 新建 中山狼（概念，迎春判词典故意象）, - 新建 香草（植物，蘅芜院景物） |
| 2026-04-30 | 716ebcd6 | wiki: R466→475 修复链接+wikilink+23页enrich-quality+知识量K=83,260 | 内务:, - 修复21页中文数字章回链接（R466）, - H20 wikilink-pass 198页+3225链接（ |
| 2026-04-30 | 6fe6195f | wiki: R442→452 enrich-quality 64页+知识量K=82,884 | Wiki:, - enrich-quality 升级64页 quality: basic→standard，新增「书中体 |
| 2026-04-30 | 7cf270fd | wiki: R426→441 enrich-quality 105页+知识量K=82,537 | Enrich-quality:, - 升级105页 basic→standard（诗词判词+器物+概念+建筑+人物+服饰 |
| 2026-04-30 | b6b17170 | wiki: R418→424 enrich-quality 55页+知识量K=81,744 | Wiki:, - enrich-quality 55页 basic→standard: 判词+红楼梦曲+咏白海棠+螃蟹咏 |
| 2026-04-30 | 5a788ada | wiki: R410→416 enrich-quality 56页+H20 wikilink+知识量K=81,388 | Wiki:, - enrich-quality 56页 basic→standard: 器物+概念+植物+动物+建筑+色 |
| 2026-04-30 | 0f4dae48 | wiki: R398→408 enrich-quality 50页+story丰富收尾+知识量K=80,924 | Wiki:, - enrich-quality 50页 basic→standard: 5技能页+6判词/典故+8概念/ |
| 2026-04-30 | 719becad | wiki: 7页质量升级+段落拆分+知识量更新K=79,055 | Wiki:, -  enrich 怀古绝句→standard(补十首全文+PN+红学公案), -  enrich 石呆子 |
| 2026-04-30 | bff4bddc | wiki: butler 历史追踪 + 各回 enrich + 长引文格式化工具 | Wiki:, - 新增 history/ 目录（120回+故事的历史活动追踪 JSONL）, - 士隐赠银 补充原文引文 |
| 2026-04-30 | 5b2b53d6 | wiki: 全120回段落编号标注 + pn-citation 插件 | Wiki:, - 新增 pn-citation 引用弹窗插件，悬停显示段落原文, - 全120回章节页面 PN 段落编号 |
| 2026-04-30 | d27b2fa7 | wiki: 新增「关于」页面 + 关系推理脚本 + 索引更新 | docs/wiki/pages:, - 新增 About.md — 关于本 Wiki 页面（收录范围、构建方式、方法论） |
| 2026-04-30 | 0f3ef1d2 | wiki: 更新构建产物 + 修订记录 + enrich 补充 | 构建产物:, - 更新 kb.json — 合并推理字段后的语义知识库, - 更新 pages.json / pages |
| 2026-04-30 | 32bd2762 | butler: 新增 B4 poem-annotate 原子行动 + enrich-person 指南增强 + 人物页 enrich | skills:, - 新增 B4 poem-annotate（诗词注析，25 WU）— 每句分行 + 典故注析格式规范, |
| 2026-04-30 | e13884ae | wiki: 语义推理闭包——[[rel::target]] 标记 → 推理知识库 | wiki/data:, - 新增 semantic-relations.json — 16 种关系本体（丫鬟→僕→主人层 |
| 2026-04-30 | d03a4132 | wiki: 补齐缺失韵文页面 + 韵文发现脚本 + 上下文注释补充 | 韵文:, - 新增 湘云·咏白海棠、黛玉·琴曲四章、宝玉·悼晴雯词等 8 个作者归位页面, - 新增 钗黛湘云酒令 2  |
| 2026-04-30 | 17de7338 | wiki: 全实体类型 schema 落地——object/food/concept 数据 + 3 个列表页 | Schema 字段补充（第二轮）：, - object (390 页): object_type(100%), owne |
| 2026-04-30 | 350a9b4b | wiki: 实体类型 schema 升级——event/place/poem 结构化数据 + 3 个列表页 | Schema 设计：为每种实体类型定义专用 frontmatter 字段并注册到查询系统。, - event: date |
| 2026-04-30 | 98bde464 | wiki: 新增人物结局查询页 + fate 字段 | Wiki:, - 新增「人物结局」列表页，查询 fate: NOT NULL 的 48 个角色, - 新增 frontm |
| 2026-04-29 | 28f84381 | wiki: 新增守护进程管理脚本 + 适配 lite 输出 + FTS 索引重建 | wiki/wiki-daemon.sh:, - 新增 守护进程管理（start/stop/restart/status/ |
| 2026-04-29 | 034a7a15 | scripts: 新增 bulk_wikilink 工具 + 注册表 lite 输出 + lint 增强 | scripts/build_registry.py:, - 新增 --out-lite 参数生成 pages.lite. |
| 2026-04-29 | b63a48cc | skills: 新增 enrich 子技能 + W2/W3 大幅升级 | CLAUDE.md:, - 新增 Append-Only 原则及血泪教训文档, - 新增跨项目共享规则引用 |
| 2026-04-29 | ca6dce1b | wiki: R290-R294 批量维护——tags格式标准化+别名消歧 | Wiki:, - tags 格式标准化：约 1000 页 tags 从嵌套列表 [[A], [B]] 修复为平面列表 [ |
| 2026-04-29 | 19ef9c8c | wiki: R265-R272 新增4个skill页+3个stub+H20 wikilink-pass | 石头记:, - 新建 贾芸攀附术/小红上位法/凤姐驭下法/贾母无为领导法 (4 skill), - 新建 石呆子/端午节 |
| 2026-04-29 | 0e9a27db | wiki: R201 enrich×16 basic→standard + R204 registry/publish | A2 enrich-page:, - 嫦娥/小童/鹦鹉/梅翰林/俞禄/娄氏/洛神/周氏/夏奶奶/女娲, - 智通/曹娥/ |
| 2026-04-29 | 99f681c8 | wiki: 新增香珠/佛手 + butler历史人物 · 1,680页 · K=41,065 · 71.7% |  |
| 2026-04-29 | 69d19284 | wiki: 新增吏部/兵部/凤藻宫 + butler新增共工/刘伶等 · 1,654页 · K=40,450 · 71.8% |  |
| 2026-04-29 | 9aba954c | wiki: 新增满床笏/炕屏 + butler格式化 · 1,606页 · K=39,178 |  |
| 2026-04-29 | 54f0c4f5 | wiki: 新增汤婆子/鸭子肉粥 + butler历史人物格式化 · 1,542页 · K=37,843 |  |
| 2026-04-29 | 156ae9ac | wiki: 新增历史人物/典籍/续章wikilink + butler R183-R186 | Wiki:, - 新增 历史人物（太真/同昌公主/衍圣公/文王/伏羲/师旷/比干/石崇/孟光/梁鸿/曹娥等）, - 新增 |
| 2026-04-29 | c9330a86 | wiki: 第二轮批量建页186个 + FTS全文搜索 + K=32,311（1391页/69.4%） | 第二轮:, - 新增186页：建筑(倒座/穿山/影壁/回廊/轩/榭/舫/亭/台/楼/阁等)、食物(红稻米/枫露茶/六安茶 |
| 2026-04-29 | 6e813243 | wiki: registry + knowledge update (1,190 pages, K=27,304) | Registry:, - pages.json 更新至 1,190 页（含 117 事件页 + 新增概念/人物页）, - |
| 2026-04-29 | 0c2c1b27 | wiki: butler R181-182 全回wikify + 六代论新页 | Wiki:, - 新增 六代论 页面, - 全120回 wikify 链接追加 |
| 2026-04-29 | 471faec4 | Butler批量新增25事件/诗词页 + 索引大升级至1,030页 | 新事件页:, - 元春薨逝、宝玉中举、宝玉失玉、宝玉入塾、宝玉赠梅、宝黛论心, - 贾母去世、探春远嫁、惜春出家、香菱受 |
| 2026-04-29 | d869c0aa | wiki: H4 enrich×71 + edit_page --enrich + PN lint + diff记录 | Wiki:, - H4 enrich 71页（伴鹤/俞禄/单大良/…/茫茫大士），inline PN→原文blockqu |
| 2026-04-29 | 0f72837d | wiki: 699页K=15,247 + wikify新butler实体 | Wiki:, - 页面699（K=15,247，命中率66.4%）, - wikify: 链接butler新建实体（青儿 |
| 2026-04-29 | 166860fb | wiki: R76-R84 批量新建事件/名场面/器物页 + enrich-quality升级 | 新建（事件/名场面）:, - 元春省亲/黛玉葬花/宝黛共读西厢/金钏投井/凤姐弄权铁槛寺, - 尤三姐自刎/怡红院群芳开 |
| 2026-04-29 | 68ccf9b1 | wiki: 修复13页enrich内容丢失 + PN引文深链 + PN格式检查 + Append-Only铁律 | Wiki:, - 修复 晴雯、鸳鸯等13页因enrich-quality替换丢失的内容，从修订历史合并恢复, - 增强  |
| 2026-04-28 | 4bd6132d | refactor: wiki/public 改为指向 docs/wiki 的软链接，消除数据重复 | Docs:, - docs/wiki/ 作为唯一真实目录（GitHub Pages 直接服务）, - wiki/publ |
| 2026-04-28 | 9d759c2e | docs: 仓库改名 honglong → honglou，更新文档与词条注册表 | - CLAUDE.md / README.md：目录树与 GitHub Pages 地址改为 honglou, - RE |
| 2026-04-28 | fae7dba9 | logs: butler 第1轮记账，初始化 recent.jsonl（257条修订流水） | - actions.jsonl：第1轮 create×7页 + PN格式全库改造记录, - round_counter. |
| 2026-04-28 | b457ee56 | skills: 新增 chapter-scan / commit / editor / msg / serendipity，更新 butle | - 新增 chapter-scan：逐章扫描遗漏实体并写入队列, - 新增 commit：分组提交助手（/commit  |
| 2026-04-28 | bd6906b0 | scripts: 新增 backfill_recent.py，publish.sh / wiki_commit.sh 加可执行权限 | - 新增 backfill_recent.py：从 git 历史幂等回填 recent.jsonl 与 history/ |
| 2026-04-28 | 7bf7df28 | butler: 添加红楼梦Wiki管家系统 | 新增五大管家角色（空空道人/悼红轩主/补天石/警幻仙姑/茫茫大士），, 三队列系统，WU批量作业，PN引文验证，29/1 |
| 2026-04-28 | c7e9476a | scripts: 添加wiki构建和维护脚本 | - build_registry.py：重建pages.json注册表, - build_backlinks.py：构建 |
| 2026-04-28 | 575d40e1 | wiki: 添加静态服务器和SPA前端框架 | - wiki/server/serve.js：Node.js静态服务器，默认端口1763, - wiki/wiki.sh |
| 2026-04-28 | b17ddc88 | config: 添加Claude Code配置和wiki发布skill | - .claude/settings.json：权限白名单/黑名单，PostToolUse hook, - .claud |
| 2026-04-28 | b47a8766 | init: 红楼梦Wiki项目初始化 | 建立项目结构，端口1763（曹雪芹逝世年份）。, 参照三体Wiki约定，包含CLAUDE.md工作规则和.gitigno |

## 资治通鉴 (tongjian)

| 日期 | 提交 | 主题 | 变更文件 |
|------|------|------|----------|
| 2026-05-12 | 02f68b6c | wiki: 更新注册表与站点配置 | Wiki:, - 更新 pages.json / pages.lite.json 注册表, - 更新 renderer. |
| 2026-05-12 | b77a2849 | wiki: 更新 Butler 脚本、日志与 skills | Wiki:, - 更新 Butler 脚本（record_revision, batch_create_official |
| 2026-05-09 | 82536752 | wiki: 更新 Butler 状态 + Recent 日志 + 五岳升级 | Butler:, - 更新 actions.jsonl / queue.md / housekeeping_queue  |
| 2026-05-09 | 2faef56d | wiki: CLAUDE.md type 字段中文化 + 构建脚本更新 | CLAUDE.md:, - type 字段从英文（person/state/event）改为中文（人物/国家/事件）,  |
| 2026-05-09 | f61183b6 | wiki: R8737 H22 fix-emdash(许劭1处)+周期发布 | butler:, - R8731-8736 稳态维护, - R8732 H17 coverage-scan(全达标) |
| 2026-05-09 | 9491271b | wiki: 发布 R8730 — R8729 W5反思+R8730 H17+D1+H10+孔光补desc | butler:, - R8729 W5反思（库14919页，人物4805，person.cat/dynasty全覆盖）, |
| 2026-05-09 | 0ab6fe69 | wiki: 发布 R8721 — R8713-8721 H21+H22+H18+稳态维护+司马光新建9页 | butler:, - R8713 H20 wikilink-pass(0新链接), - R8714 H18 stub-t |
| 2026-05-09 | 14897bd6 | R8453-8457 enrich-quality×12 + H21 scan | Wiki:, - enrich: 杜景俭(平恕存心)、吕据(政争殒身)、王买德(算无遗策), - enrich: 傅介子 |
| 2026-05-09 | abf69818 | R8447-8451 enrich-quality×9 + H20 wikilink-pass | Wiki:, - enrich: 陈登(湖海豪气)、上官桀(羽林起家)、王潮(治闽有方), - enrich: 李同捷( |
| 2026-05-09 | 59bf214b | R8438-8445 enrich-quality×24 + H21 scan | Enrich:, - 樊宏增谦慎全身、施绩增江陵宿将、王鐸增宰相督师, - 辛武贤增羌策之争、崔植增庸相之弊、王宗侃增前 |
| 2026-05-09 | d9761f2f | R8437 H20 wikilink-pass + enrich-quality×3 | Housekeeping:, - H20 wikilink-pass 362页 2977新链接, Enrich: |
| 2026-05-09 | b3caf79b | R8431-8435 enrich-quality×15 + H21 scan | Enrich:, - 高季式增部曲骁将、孙揆增晚唐棋局、史建瑭增潞州骁骑, - 公子章增沙丘之祸、刘巴增才智自全、李重胤 |
| 2026-05-09 | 8a432215 | R8425-8430 enrich-quality×15 + 新建词条13页 | Enrich:, - 孙程增十九侯之首、杜袭增绥怀汉中、何尚之增明识自全, - 竟陵王子良增西邸文学+辅政之憾、杨志诚增 |
| 2026-05-09 | cdfcb13c | R8419-8424 enrich-quality×12 + H20 wikilink-pass + 新建词条11页 | H20: 16页393链接跨增量扫描, Enrich:, - 越王贞增垂拱孤忠、周重增书生之智、刘存增淮南干城 |
| 2026-05-09 | 6131d201 | R8411-8418 enrich-quality×15 + H22 fix-emdash + 新建词条9页 | Enrich:, - 刘怀珍增宋齐之际、王頍增谋士之叹、卢程增痴相误国, - 李光进增将门兄弟、张齐增梁室干城、刘丰增蓝 |
| 2026-05-09 | b243d9bf | R8411 H20 wikilink-pass + enrich-quality×3 + 新建5页 | 周期维护：, - H20 wikilink-pass: 8页更新，139链接, enrich-quality: |
| 2026-05-09 | 85c605c8 | R8401–8408 enrich-quality×21页 + 新建词条11页 | enrich-quality:, - 尹礼（归曹之始）、刘炫（儒者远识）、齐抗（谨慎守位）, - 郑鲜之（直臣之节）、王 |
| 2026-05-09 | 7775e4ef | R8397–8399 enrich-quality×6 + H20 wikilink-pass + H22 fix-emdash | enrich-quality:, - 儿宽（儒吏之风）、房琯（高简误国）、钟离昧（信之累）, - 孔苌（爪牙之任）、卢潜 |
| 2026-05-09 | 109744bf | R8386–8395 enrich-quality×33页：韩歆/窦泰/徐盛/严安/罗企生等 + 新建侠累/冯亭/夏侯婴/赵主父/邹忌/郭隗 | enrich-quality:, - 新增 韩歆（直谏之祸）、窦泰（屡胜而骄）、徐盛（忠勇之将）, - 新增 严安（时弊 |
| 2026-05-09 | 553a7583 | R8373–8385 mid-session: enrich-quality×39页 + H20 wikilink-pass + H22 + | Wiki:, - enrich-quality 39页：谢庄/执失思力/王玫/刘潼/周瑰/唐世旻/刘昉/垣护之/牛进达/ |
| 2026-05-09 | c429a127 | R8360–8369 mid-session: enrich 30页 quality:standard + H21 + 知识量 239k | Wiki:, - 新增曹翰/曹虎/曹节/曹全晸/曹腾/曹摅/曹无伤/曹洪/曹珍/曹确/曹仲达/岑长倩/曾元裕/岑晊/查文 |
| 2026-05-09 | 2bc4175d | R8288–8295 mid-session: enrich 24页 quality:standard + W5 + H21 + 知识量 2 | Wiki:, - R8288–R8295 enrich 24页 quality:standard（黑齿常之/王陵/何敞/ |
| 2026-05-09 | 80ba338f | R8274–8284 mid-session: enrich 27页 quality:standard + H22 + 知识量 229k | Wiki:, - R8274–R8284 enrich 27页 quality:standard（桓伊/文钦/樊子盖/刘 |
| 2026-05-09 | 430e0744 | R8241–8249 mid-session: enrich 27页 quality:standard + H20/H21/H22 + 知识 | Wiki:, - 新增 quality:standard 27人物页：李廷珪/薛平/平秦王归彦/王盟/颜师古/李建及/王 |
| 2026-05-09 | fa757fd0 | R8236–8240 mid-session: enrich 15页 quality:standard + W5 反思 + 知识量 224k | Wiki:, - 新增 quality:standard 15人物页：傅游艺/李艺/赫连定/李洧/隽不疑/韦贤/路隋/庾 |
| 2026-05-09 | ff83b784 | wiki: mid-session commit — enrich 42页 quality:standard + H21/H22/H20 + | 此轮继续批量 enrich 42 个人物词条至 quality:standard，含多轮周期性维护。, Wiki:, - |
| 2026-05-09 | acbad24a | wiki: mid-session commit — enrich 69页 quality:standard + H20/H22/H21 + | 此轮批量 enrich 69 个人物词条至 quality:standard，含若干轮 H20 wikilink、H21 |
| 2026-05-09 | 440364da | wiki: R8197 周期发布 — enrich×87 + H22/H21/H20 + 修复 build_registry 别名 bug | Wiki:, - enrich×87 人物页（R8168-R8196），均加 quality:standard, - H |
| 2026-05-08 | e4a8d31b | corpus: 新增资治通鉴白话译注版语料（287卷） | Corpus:, - 新增 白话译注版语料库，共287卷，覆盖周纪至后周纪, - 新增 download.py 下载脚本 |
| 2026-05-07 | f0050b21 | wiki: 清理 tmp 草稿 + 更新 butler 状态与 recent 记录 | Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com> |
| 2026-05-07 | 60fd9220 | chore: 忽略 wiki-server.log | Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com> |
| 2026-05-07 | 568555a4 | wiki: 发布官职历任列表修正 + 新词条 | - 修正所有官职页面历任列表（build_office_pages.py H21修复）, - 手动修正：飞龙使/翰林学士 |
| 2026-05-07 | 492de48c | butler: 更新日志和技能配置 | Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com> |
| 2026-05-07 | e92ebbd0 | scripts: H21 人名误提取系统性修复（598条→4条） | - build_office_pages.py: 大幅扩展名字过滤规则, - _BAD_START 增加廷尉/法律动词（ |
| 2026-05-07 | 683e99de | wiki: R4994 批量发布 — 资治通鉴 enrich-quality×48 + create-page×8 + 多实例积累 | Wiki:, - 新建 财产/棣州/安州/武力/王国/李离/冯宿/孟宗等8页, - enrich-quality 48个 |
| 2026-05-07 | 88c96651 | wiki: R4850 批量发布 — 范祖禹 enrich-quality×5(C3) + 多实例积累 | 范祖禹:, - enrich-quality×5: 后宫/专权/吕氏/人主/舍人（补充通鉴记载章节）, 多实例积累: |
| 2026-05-07 | cbd35f67 | wiki: R4811 批量发布 — 范祖禹 enrich-quality×5(C2) + 多实例积累 | 范祖禹:, - enrich-quality×5: 猜忌/腹心/土地/道路/农业（补充通鉴记载章节）, 多实例积累: |
| 2026-05-07 | 5f2feb62 | wiki: R4763 批量发布 — 资治通鉴 enrich-quality×16 + 多实例积累 | Wiki:, - 案验/霸业/安土重迁/按辔徐行/八佾/按劾/安北/艾_(概念) enrich-quality, - 北 |
| 2026-05-07 | ae171f4b | wiki: R4741 批量发布 — 刘攽 enrich-quality×15页 + 多实例积累 | 刘攽 enrich-quality:, - 新增 历史评价+世系：段颎/高肇/祖珽/李希烈/王凤/苏峻/公孙述/陈馀/邓 |
| 2026-05-07 | 043636bf | wiki: R4719 批量发布 — 司马光 enrich-quality×12 + 多实例积累 | 司马光:, - enrich-quality×12: 马/尚主/阃外/任贤使能/校猎/珂/逃户/气/权相/神爵/积怨/仗 |
| 2026-05-07 | c2cf0993 | wiki: R4708 批量发布 — 范祖禹 enrich-quality×15页 + 多实例积累 | 范祖禹:, - enrich-quality×15页：谋反/归附/地理/十六国/弟子/元帝/总管/武备/贤才/京兆尹 + |
| 2026-05-07 | 83af270c | wiki: R4697 批量发布 — 刘攽 enrich-quality×21页 + H20 wikilink-pass + 多实例补充 | Wiki:, - 刘攽 enrich-quality 21页 basic→standard, R4680: 景丹/毛玠/ |
| 2026-05-07 | 8df7e2b8 | fix: 全库元数据补充 — 44页frontmatter+1962标签+cat/tags/dynasty修复 | - 修复44页完全缺失YAML frontmatter的问题（均为概念页，含元数据）, - 补充1962页missing |
| 2026-05-07 | 0c0d4bf7 | wiki: R4653 批量发布 — 刘攽 enrich-quality×12页 + 多实例维护更新 | 刘攽 enrich:, - 富化12页 basic→standard：金日磾/甘茂/盖延/耿恭/郭淮/蒋济/李宝臣/卢毓 |
| 2026-05-07 | 7f34d133 | fix: concept_cat全量覆盖+注册表导出+YAML修复 | - build_registry.py 新增 concept_cat 字段导出, - 修复4页YAML异常（北伐/币/漕 |
| 2026-05-07 | 1604c71a | R4532 enrich-quality×12 + registry / knowledge / D1-discover | 概念词条:, - 升级 quality=standard（黎民/罚作/教导/强兵/元熙/披靡/引咎自责/珠玉/收捕/戎服 |
| 2026-05-07 | 34c675b8 | wiki: 更新元数据（pages.json + knowledge_latest + queue） | Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com> |
| 2026-05-07 | b150cba8 | R4411 enrich-quality×12 + registry + D1-discover | Wiki:, - enrich-quality: 田宅/初平/天子/将军/蜂虿/冷/怀柔/寝庙/授节/县令/缧绁/贪鄙  |
| 2026-05-07 | 13fc6b6f | wiki: R4180 周期发布 — 10950页注册表重建 + K=129,958 + enrich-quality 多轮 | 刘攽 enrich:, - 遣使/虎符/都督/氐(部族)/黄盖/大疫 等 basic→standard, - 张彝/警备 |
| 2026-05-07 | 04d8ce63 | R3459 司马光 enrich-quality: 死战/规矩/帝位/谏疏/恩惠/殿下/雷电/操行 + 积压清账 | 司马光 R3459:, - 富化 死战·规矩·帝位·谏疏·恩惠·殿下·雷电·操行 8个概念词条（通鉴记载+相关词条）,  |
| 2026-05-07 | 9c4534c2 | R3410 司马光 enrich-quality: 决胜/大雪/风角/女乐/剖符/贵幸/游骑/胥吏 + /wiki 发布 | 司马光富化:, - 决胜（运筹决断）, - 大雪（暴雪天气） |
| 2026-05-07 | 9c2de2e8 | R3368 司马光 enrich-quality: 屏风/建中/国学/案牍/律历/豪右/敕命/锐士 + late积压 | 司马光富化:, - 屏风（室内障蔽之具）, - 建中（儒家中和理念/年号） |
| 2026-05-07 | 27494660 | wiki: R2529周期发布 — enrich-quality×5 + 多实例批量新建丰富 | 刘攽:, - 丰富 旱灾（旱灾与荒政）鄯善（鄯善与东汉西域）, - 丰富 罗艺（罗艺与河北群雄）王延政（王延政与闽内乱） |
| 2026-05-07 | ce8e473d | wiki: 范祖禹 enrich-quality 10轮50页 + H20 wikilink + H17 coverage-scan | 范祖禹:, - enrich-quality×50: 鲍宣/班勇/曹植/安庆绪/曹洪/度尚/王彪之/卫臻/张章/, 刘封 |
| 2026-05-07 | 7f1269f6 | wiki: 发布轮 R1254 · publish + D1-discover + H10-scan | Publish round: 自动提交未发布变更，含历史记录、backlinks 更新等。, D1 discover:  |
| 2026-05-07 | 0ddf8933 | wiki: 新增词条10条（农业/社会迁移/致仕概念） | Wiki:, - 新增 田事（农业制度）, - 新增 荒田（农业制度） |
| 2026-05-06 | 37940dff | wiki: 批量新增词条+D1发现30条+H17覆盖扫描+范祖禹enrich-quality多轮 | Wiki:, - 新增：刘延孙/刘浚/刘贾/司马子如/周敷/孙腾/宁成/宋威/崔暹/徐度/李元忠/杨愔/段会宗/沈恪/濮 |
| 2026-05-06 | 2c7b7717 | wiki: Butler 批量扩充词条（368新增 + 959更新） | Wiki:, - 新增词条 368 条（制度/概念/人物/地名/事件类）, - 更新/丰富词条 959 条（补充 PN  |
| 2026-05-06 | ac29bde0 | chore: 清除 honglou 残留，移植 wiki_commit.sh | Scripts:, - build_fts_index.py: 硬编码 honglou 路径改为基于 __file__  |
| 2026-05-06 | 5e348052 | wiki: 清理过期锁文件，更新 publish.sh | Butler:, - 删除过期锁文件 round_219.lock、round_220.lock, - 简化 publi |
| 2026-05-06 | 712a0d8b | docs: 迁移静态资源与配置，docs/ + wiki/public/ → docs/wiki/ | Wiki:, - 删除旧路径 docs/css、docs/js、docs/data、docs/plugins（+inde |
| 2026-05-06 | 447fdacc | docs: 迁移修订历史路径，docs/history/ → docs/wiki/history/ | Wiki:, - 删除旧路径 docs/history/*.jsonl（551项）及 wiki/public/histo |
| 2026-05-06 | 0984d297 | docs: 迁移词条页面路径，docs/pages/ → docs/wiki/pages/ | Wiki:, - 删除旧路径 docs/pages/*.md（1149页）及 wiki/public/pages/*.m |
| 2026-05-06 | 5d199e51 | wiki: R201 新建5历史年份词条，更新butler commit频率为每11轮 | Wiki:, - 新增 前260年（周纪五·长平之战，白起坑杀赵降卒四十万）, - 新增 前209年（秦纪二·大泽乡起义 |
| 2026-05-06 | 100094ff | wiki: R18-34 新建91词条，全量wikilink补链，地图插件配置 | Wiki:, - 新建 91 个词条页（战国/汉/三国/晋/隋唐/五代全时间轴）, - 新增地名坐标库 place_co |
| 2026-05-06 | da029e2b | wiki: 修复插件系统并引入地图插件 | - 修复 plugins.json 字段名 src→entry（所有插件此前无法加载）, - 注册已有但未激活的插件：f |
| 2026-05-06 | 50650845 | wiki: 补充 plugins.json 清单 | Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com> |
| 2026-05-06 | 1f58ad88 | wiki: 项目配置与管家日志 | Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com> |
| 2026-05-06 | 1800b04e | wiki: 构建脚本与本地服务器 | Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com> |
| 2026-05-06 | f47085b7 | wiki: 前端核心代码（SPA 路由 / 解析器 / 插件系统） | Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com> |

## AI 简史 (ai-history)

| 日期 | 提交 | 主题 | 变更文件 |
|------|------|------|----------|
| 2026-05-12 | adb07803 | docs: 更新 CHANGELOG 和 README（source-view 增强 + gitignore） | CHANGELOG.md:, - 新增 2026-05-12 条目：source-view Shiki 高亮、front |
| 2026-05-12 | b5ff6ff6 | feat: 强化破折号禁令规则，合并 FIX6 入 HKP31 | CONSTITUTION.md:, - 8.1节标题改为"禁止滥用破折号 / 禁止链式文风", - prose层明确禁止 |
| 2026-05-12 | eed85fee | docs: 迁移 affiliation_log.md 至 logs/ 并补充批次4及错误修复记录 | affiliation_log.md → logs/affiliation_log.md:, - 迁移文件至 logs/ |
| 2026-05-12 | a7034583 | feat: Butler 新增源G（用户want信号）+ 入队前SCN6质量门 | - 新增任务来源 G：前端"想要此页面"按钮 → POST /api/want → queue.md 顶部 P1, 高于 |
| 2026-05-12 | 20b7957c | chore: 完善 .gitignore 并新增通用模板 .gitignore.example | .gitignore:, - 新增 wiki/logs/butler/*.lock 忽略规则, .gitignore.e |
| 2026-05-12 | 0fe7b7da | chore: 更新 butler 日志及 recent 日志（R239-250） | wiki/logs/butler:, - 更新 actions.jsonl（R239-250 操作记录）, - 更新 r |
| 2026-05-12 | 6f4d5717 | butler: R222-238 enrich-quality批量提升+管道枯竭+发布 | enrich-quality:, - 新增11个标准页面: timeline-textbooks, Actor模型, 信 |
| 2026-05-12 | bcf6626d | butler: R189-204 空队列轮次+wikilink-pass+HKP10扫描+发布 | R189: 新增"语言的逻辑句法"(卡尔纳普), R190: 新增"编程语言"(概念页), R191: 新增"分析哲学" |
| 2026-05-12 | 9d1a91ed | docs: semantic-query 查询语法文档、国家归一化器、页面编写规范 | - 将 cleanNationality / cleanAffiliation 从插件移至 local config，通 |
| 2026-05-12 | d0f3789c | butler: R174-186 批量新建词条+全库wikilink-pass+周期维护 | 新建页面:, - 新增 监督学习(concept) / AAAI(organization) / GPT-2(syste |
| 2026-05-12 | 8a61f689 | lint: 修复全局单词内链接与重复PN引用 | - HT[[机器学习|ML]] → HTML / SG[[机器学习|ML]] → SGML（4页）, - [[图灵]]奖 |
| 2026-05-12 | 831bb3f1 | feat: math 插件支持 $...$ LaTeX 定界符 + 启用 KaTeX 渲染 | parser.js 新增 $..$ / $$..$$ 定界符识别，LocalSettings.js 启用 math 插件 |
| 2026-05-12 | bc3ed742 | feat: 补充93篇参考文献affiliation标注 + 更新推断脚本 | - 基于已知知识补充93篇参考文献的 affiliation 归属, - 为期刊、经典著作、科普读物等非机构产出文献跳过 |
| 2026-05-11 | 9d21ef0a | feat: 新增 QUO7-pn-format-lint PN 引注格式全库巡检 + 修复 | 新增脚本检测 9 种 PN 违规模式：, A: 逗号分隔多 PN 在同一括号内（211 处修复）, E: 半角括号（15 |
| 2026-05-11 | 2b6d6f85 | chore: 更新 butler 日志及服务器日志 | Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com> |
| 2026-05-11 | 796a03fd | feat: 更新 pn-citation 和 recent 插件 | Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com> |
| 2026-05-11 | e1968db6 | chore: 新增图片资源（人物/系统/概念配图）及来源记录 | Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com> |
| 2026-05-11 | c4c02353 | docs: 更新 /why skill 诊断规则 | Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com> |
| 2026-05-11 | 00024cbe | feat: 新增 diff 插件 | Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com> |
| 2026-05-11 | ba9ea15e | feat: 新增 semantic-history 插件 | 基于论文 Bao, Ding, McGuinness (ISWC 2009) 实现语义修订历史查询。, - Specia |
| 2026-05-11 | c60648e6 | fix: 修复 AI 系统（type: system）页面中的单词内部 wikilink | Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com> |
| 2026-05-11 | 1b18676f | feat: 新增 variable 插件，支持页面内 {{varName}} 模板变量 | - plugins/variable/defaults.js：通用系统变量（统计/站点/日期/页面级）, - plugi |
| 2026-05-11 | e81f26b0 | feat: 新增 HKP28 单词内部 wikilink 检测原子动作 | - 新增 lint_partial_wikilinks.py 扫描+修复脚本, - 集成到 build_registry |
| 2026-05-11 | d2068d4b | refactor: 将首页渲染插件从 js/ 迁移至 plugins/ 目录 | 将 home 插件从 site/wiki/js/plugins/home/ 迁移到 site/wiki/plugins/ |
| 2026-05-11 | b37fb48a | docs: 新增build-log构建日志（100+页面）及词条建设工作流 | - docs/build-log/*.md: 为各词条页面生成构建日志，记录质量评估与改进建议, - docs/技术概念 |
| 2026-05-11 | 120fa0cb | chore: 配置与工具脚本更新（ESM迁移、wiki-daemon、backlinks自动重建） | - serve.js: CommonJS → ES Modules，提取 os 模块导入, - wiki.sh: 新增  |
| 2026-05-11 | 567bb602 | chore: 更新butler运行日志（actions/housekeeping/citation/issues/recent） | - butler 操作日志、维护队列、巡检报告, - 第12轮 recent diff 记录, - wiki-serve |
| 2026-05-11 | b9866da9 | enrich: 批量维基链接补全 + 质量评级校准 | - bulk_wikilink: 对页面中未链接的概念添加 [[]] 维基链接（如人工智能、神经科学等）, - 清除错误 |
| 2026-05-11 | fc6bde6a | chore: 更新站点注册表及索引（新增prose分析字段、质量分重算、新词条记录） | - pages.json/pages.lite.json: 每页面新增 prose_len/prose_chars/h2 |
| 2026-05-11 | 758d5e91 | refactor: 首页渲染拆分至 plugins/home 插件系统 | - 从 renderer.js 移除 renderHome/buildHomeSections 等首页逻辑, - 新增  |
| 2026-05-11 | 55dc16fe | feat: 新增butler skill入口和长段落拆分本地规则 | - .claude/skills/butler/SKILL.md: butler skill 入口定义, - skill |
| 2026-05-11 | a1a1c355 | feat: 新增图片管理脚本（add_image.py/batch_fetch_portraits.py），改进build_registry | - add_image.py: 从 Wikimedia Commons 搜索下载页面主图，注入 frontmatter, |
| 2026-05-11 | aff9864a | feat: year页面新增前后年份导航栏（renderer.js + main.css） | 为 type=year 的词条页面底部添加年份导航：, - renderer.js：新增 mountYearNav()， |
| 2026-05-11 | 18bf1ac5 | butler: 新增 year_enricher.py 脚本 + 修正SKILL.md路径 + 更新pages.json | - 新增 wiki/scripts/butler/year_enricher.py：批量为缺少年份信息的referenc |
| 2026-05-11 | 2c63a484 | lint: 移除参考文献页面标题重复的blockquote（19页） | 扫描所有 reference 类页面，修复 H2 标题与紧随其后的 > blockquote, 内容相同的情况（英文标题 |
| 2026-05-11 | 09411fec | enrich: 为所有reference页面补BibTeX块，按参考文献工作流重构 | 批量处理 book/article/chapter/arxiv 类参考文献词条：, - 新增BibTeX代码块（12页通 |
| 2026-05-11 | ebdb374c | enrich: 7个butler新增basic参考文献→standard | Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com> |
| 2026-05-11 | 0a2b2892 | skills: butler迁移到项目skills/目录，新增PRE2原子步骤 | - 删除.claude/skills/butler/（旧入口）, - skills/butler/SKILL.md：精简 |
| 2026-05-11 | 4795b0b5 | butler: 完成stub人物词条建设 + 引文质检修复 | 人物词条建设：, - 完成所有stub人物词条的标准化建设（9批共约80个词条）, - 斯图尔特·罗素、乔治·罗宾逊等词 |
| 2026-05-11 | f8c312d0 | fix: rebuild registry after batch 27 enrichment | Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com> |
| 2026-05-11 | 942cf4c9 | enrich: 新增2个standard参考文献词条+建设工作流+样板build-log | - 新增 attention-is-all-you-need-c（stub→standard，内容提要+涉及概念+本书引 |
| 2026-05-11 | ad5de83d | 新增5个standard词条+10份build-log+工作流更新 | wiki词条（第二批5个）：, - 寇扎：遗传编程发明者，霍兰德学生，4节学术思想, - 魏森鲍姆：ELIZA创造者，" |
| 2026-05-11 | b5804169 | 新增 renderer.js 测试套件（51个用例） | 测试:, - 新增 site/wiki/js/test/renderer.test.js, - renderNotFou |
| 2026-05-11 | 49ac7c53 | 补写 build-log：麦卡洛克/皮茨/巴托 | 三个词条于 2026-05-11 升级为 standard，现补充建设日志。, - 麦卡洛克：记录神经元建模/控制论/维 |
| 2026-05-11 | f352c9dd | 段落拆分+规范文档：麦卡洛克/皮茨/巴托/司马贺/费根鲍姆 | wiki/pages:, - 麦卡洛克：7处段落拆分（传记段412字→3段，§一~§四各1处）, - 皮茨：2处段落拆分 |
| 2026-05-11 | f548bd2f | 修复5个词条prose层破折号违规，新增FIX6原子动作 | wiki（破折号修复）:, - 辛顿、霍普菲尔德、塞尔、冯诺伊曼、霍兰德：, · 清除prose层所有违规破折号（——） |
| 2026-05-11 | e86a4ca1 | 原子脚本: 新增人物词条检查清单，更新新建词条指南 | - CHK1: 人物词条第六步普查的完整检查清单, - NEW1: 补充 build-log 记录与结果输出说明, Co |
| 2026-05-11 | d5d63a66 | 重构: 插件加载系统与渲染器 | core.js:, - 从 LocalSettings.js 导入 wgSiteName / wgEnabledPlug |
| 2026-05-11 | 57523050 | 升级5个人物词条：辛顿、霍普菲尔德、塞尔、冯诺伊曼、霍兰德 | wiki:, - 更新 site/wiki/pages/辛顿.md（stub→standard，24条blockquot |
| 2026-05-11 | 50726124 | 升级所罗门诺夫词条，香农词条完成 standard 标注 | wiki:, - 更新 site/wiki/pages/所罗门诺夫.md（stub→standard，保留47条bloc |
| 2026-05-11 | 37e9103b | 升级所罗门诺夫词条，香农词条完成 standard 标注 | wiki:, - 更新 site/wiki/pages/所罗门诺夫.md（stub→standard，保留47条bloc |
| 2026-05-11 | 33c65b77 | 新建王浩词条，升级维纳词条至 standard | wiki:, - 新建 site/wiki/pages/王浩.md（standard，14条blockquote，从零构 |
| 2026-05-11 | a7dc783d | docs: 为全部 25 个插件补充 README 文档 | 每个插件的 README 包含三节：, - 脚本依赖：构建期所需 Python 脚本（命令、输入、输出、重跑时机）, - |
| 2026-05-11 | a612d3a2 | wiki: 插件系统拆分 — 从 renderer.js 提取 7 个新插件 | plugins.json:, - 新增 bold-terms、event-linkify、category、page-f |
| 2026-05-11 | 74237fe4 | 新建王浩词条，升级维纳词条至 standard | wiki:, - 新建 site/wiki/pages/王浩.md（standard，14条blockquote，从零构 |
| 2026-05-10 | d81a36e1 | docs: 更新纽厄尔/麦卡锡 build-log，补充工作流规则 | docs/build-log/纽厄尔.md:, - 更新普查数据（18条→26条，句子库命中37个PN）, - 重写叙事 |
| 2026-05-10 | c7b567ad | refactor: hero 插件与动画实现分离，动画逻辑移入 local/config | plugins/hero/index.js:, - 插件改为通用框架，init 接收 localConfig 参数, - |
| 2026-05-10 | eb96756b | refactor: renderer.js 拆分为 6 个插件 + 3 个本地配置 | js/:, - 删除 js/autolink.js（逻辑已并入 plugins/autolink/index.js）,  |
| 2026-05-10 | b0d0a58a | refactor: recent 修订历史拆为独立核心插件 | plugins/recent/index.js（新增）:, - 新增 recent 插件：renderRecent /  |
| 2026-05-10 | 734e6583 | feat: 分面浏览器拆为独立插件，支持本地配置 | plugins/browse:, - 新增 index.js：分面浏览器插件，注册 Special:AllPages 特 |
| 2026-05-10 | def556c2 | refactor: 类型显示名统一到 local/config/types.js 单一来源 | local/config:, - 新增 types.js：TYPE_LABELS 的唯一权威定义，含内容/结构/系统三类 |
| 2026-05-10 | 3a122b82 | 新增句子库：build_sentence_index.py + 16章 JSONL 索引（4679条） | wiki/scripts:, - 新增 build_sentence_index.py：按自然句子边界将章节原文切分为句 |
| 2026-05-10 | 47b8ced5 | wiki: 构建反向引用索引（3015 条） | Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com> |
| 2026-05-10 | adbd7fda | fix: 修复麦卡锡 infobox 不显示（description YAML引号冲突）+ 宪法补充规则 | - 麦卡锡.md：description 改用单引号包裹，修复 YAML 解析失败, - CONSTITUTION.md |
| 2026-05-10 | 035608de | fix: 修正麦卡锡词条多PN格式错误 + 宪法补充案例 + 工作流加宪法前言 | - 麦卡锡.md：将 (001-038，003-001) 格式拆分为独立括号, - CONSTITUTION.md：新增 |
| 2026-05-10 | 3703f37c | config: 同步页面注册表与最近修订日志 | config:, - 更新 pages.json / pages.lite.json：反映各章书名链接编辑后的页面元数据 |
| 2026-05-10 | 7ad96e15 | docs+scripts: 新增章节书名链接约定文档及脚本扩展 | docs:, - 新增 docs/章节书名链接约定.md：规定章节页《》书名均须 wikilink，无词条显示红色断链， |
| 2026-05-10 | 0dd638c1 | 新增: Butler 参考文献 wikilink 链接脚本 | - link_refs_page.py: 为参考文献页英文标题自动添加 wikilink, - wikilink_ref |
| 2026-05-10 | ad547594 | 项目宪法：提炼5个wiki项目共性约定，更新CLAUDE.md引用 | CONSTITUTION.md 涵盖：Append-Only铁律、Git安全操作、PN引注, 系统、Wikilink规范 |
| 2026-05-10 | c5c22c87 | 新增: 脚本工具链与技能文档 | 脚本:, - wiki/scripts/batch_person_rebuild.py: 批量重建人名页面, - wik |
| 2026-05-10 | 2ad98495 | 重构: Butler 定义拆分至 skills/butler/，精简内联 skill 文件 | - skills/butler/: 新增 SKILL.md + local/config.md, - .claude/s |
| 2026-05-10 | 3784c47a | 重构: 原子动作定义拆分为独立文件 | - skills/atomic/: 新增 67 个原子动作定义文件（BLK/FIX/HKP/IMG/LNK/MTD/NE |
| 2026-05-10 | ce42d83d | 记录: 更新 recent 变动日志与 butler 行动历史 | 日志:, - wiki/logs/recent/: 新增 recent.diff/lite 各 3 个日志分段, - w |
| 2026-05-10 | 9529b765 | fix: 清除 [[name]] 重复页面，修复根因防止复发 | 根因:, - discover_wanted.py 的 load_page_ids() 未规范化 [[name]] PI |
| 2026-05-09 | dc08f1ea | CHANGELOG: 补充 05-09 插件系统集成与配置本地化记录 | Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com> |
| 2026-05-09 | 24b0d74b | 更新 README 项目结构说明，新增 CHANGELOG | README 补充技能列表、核心功能说明、完整目录结构；, CHANGELOG 追溯记录主要里程碑变更。, Co-Aut |
| 2026-05-09 | f3472876 | 前端：插件支持本地配置注入（localConfig 机制） | core.js 插件加载器新增 local config 注入——从 local/config/{pluginId}.j |
| 2026-05-09 | 6728350c | 从红楼 wiki 移植 msg skill（git 提交消息草稿生成工具） | msg skill 根据 staged 内容生成中文提交消息草稿，支持无参数（仅分析缓存区）和, 带参数 /msg X（ |
| 2026-05-09 | 16b2cbe3 | Skills 路径抽象化：硬编码项目路径移入 local/config.md | .claude/skills:, - 新建 beaver/local/config.md：含工作目录路径配置, - 新建 |
| 2026-05-09 | a9adc456 | 从通鉴 wiki 移植前端分节与四项批量脚本工具 | frontend:, - 更新 renderer.js：renderHome 改为 async，等待 fullRegis |
| 2026-05-09 | be4a5735 | 从红楼 wiki 迁移质检工具链、W3/W4 升级与 W10 子技能拆分 | skills:, - 更新 SKILL_W3：新增"四、类型特化要求"（person/concept/event/sys |
| 2026-05-09 | 35984387 | 从三体 wiki 移植四项工具（beaver skill / 脚本 / 权限配置） | scripts:, - 新增 compute_knowledge.py：计算非章节页 quality_score 之和（ |
| 2026-05-09 | 63c72bd3 | 从史记 wiki 迁移三项技术工具（butler 安全守护 + 链接扫描 + W5 反思框架） | wiki/scripts/butler:, - 新增 check_size_loss.py：编辑后安全审查，检测关键节丢 |
| 2026-05-09 | 2bb7cab9 | math 插件改用 katex.renderToString 替代 DOM renderMathInElement | onAfterRender hook 直接在 HTML 字符串上渲染 \(...\) 和 \[...\]，, 消除 se |
| 2026-05-09 | d0f9ecc2 | 新增 FTS 全文搜索页面、autolink 插件及搜索索引 | Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com> |
| 2026-05-09 | fc88a9f1 | 更新第1章内容、pages.json 注册表及 plugins 配置 | Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com> |
| 2026-05-09 | c3365d3e | 更新 local 定制样式和脚本 | Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com> |
| 2026-05-09 | a5519f74 | 更新前端核心模块：core、parser、renderer、router 及首页布局 | Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com> |
| 2026-05-09 | 63b8d0c9 | 新增 FTS 全文搜索索引构建脚本 | Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com> |
| 2026-05-08 | 6040e89f | 添加修订历史记录、recent 日志和插件更新 | Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com> |
| 2026-05-08 | 9de442e2 | 更新 local 定制样式和脚本 | Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com> |
| 2026-05-08 | 8ac3e446 | 更新 Butler 技能规范：H0 移植清单、W2 原子行动、W6 标注规范、why skill | Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com> |
| 2026-05-08 | 029de521 | 新增修订记录脚本：record_revision, backfill_recent, auto_record_revision hook | Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com> |
| 2026-05-08 | 35b9f06e | 将 PN 样式从 main.css 迁移到 local.css，新增 local/local.js，更新前言和 semantic-block | - PN 标签样式从核心 CSS 移至项目专属 local.css, - 新增 local.js 监听 wiki:pag |
| 2026-05-08 | 3a2d4ceb | 将 PN 标注移至 local 插件，增加 wiki:pageRendered 事件派发 | injectChapterPNLabels 从核心渲染器移到 local.js；renderPage 末尾派发自定义事件 |
| 2026-05-08 | ee264fed | 添加 Wiki 插件系统（10 个独立插件）与图片符号链接 | 新增 backlinks、footnote、geomap、math、place-map、pn-citation、rout |
| 2026-05-08 | 6d4dd657 | 清理 renderer.js：移除已迁移至插件的 KaTeX 和图片语义块功能 | KaTeX 数学渲染和 wrapFigures 图片语义块已抽出为独立插件，从核心渲染流程中移除。, Co-Author |
| 2026-05-08 | 8557d967 | 更新 Butler 技能规范和 PN 标签样式 | - W0 总则微调、W6 标注规范更新, - 新增 H0 移植清单, - 完善 PN 段落号标签样式 |
| 2026-05-08 | dc113f89 | 重构 Butler 管家系统：引入 PN 引注体系并新增 8 个技能文件 | - 重写 W0 总则，引入 PN（段落号）引用定位系统替代章节引用, - 新增 W2~W7、W9、W10 等技能规范文件 |
| 2026-05-08 | 7bd3c346 | 扩展章节构建脚本，支持提取非章节页面（前言、参考文献、人名对照） | 支持从语料自动提取第1~3版前言、参考文献和人名对照等附加章节，并同步更新 pages.json 注册表。, Co-Au |
| 2026-05-08 | 839fb631 | 添加矩阵雨动画背景并优化首页渲染 | - renderer.js: SVG 神经网络背景替换为 Canvas 矩阵雨动画，支持多语言字符；首页书籍卡片重构；章 |
| 2026-05-08 | 9980edde | 从语料自动生成 16 章 wiki 页面及导航目录 | 包含 About.md（关于页面）、目录.md（全书目录页）及第1~16章完整内容页面，由 build_chapter_ |
| 2026-05-08 | 1200e1d1 | 添加章节页面构建脚本：从语料自动提取各章内容并生成 wiki 页面 | 添加 build_chapter_pages.py，支持从语料 MD 提取各章正文、生成 frontmatter 并更新 |
| 2026-05-08 | 8738fd56 | 添加 PDF 校勘 skill 并更新语料和文档 | - 新增 skills/SKILL_PDF校勘流程.md — PDF 转 Markdown 完整流程规范, - 更新 d |
| 2026-05-08 | 7580b4d2 | 用 pdf2txt 结果校对 OCR 并添加 CLAUDE.md | - 用 pdf2txt 输出校对 corpus/ 语料文本，修复断行和错字, - 添加 CLAUDE.md 项目工作规则 |
| 2026-05-08 | 26c2a3ce | 添加 Butler Wiki 管家 skills 定义 | 添加 W0 总则和 W1 探索与队列管理两篇 skill 文档，定义三队列架构、永续进化闭环和周期调度策略。 |
| 2026-05-06 | 8b5805dd | 添加 wiki 脚本和基础设施 | Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com> |
| 2026-05-06 | ddda0dd1 | 添加 .claude 项目配置 | Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com> |

