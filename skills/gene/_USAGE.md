---
id: _USAGE
description: Gene 引用次数索引，按全项目引用文件数降序排列
---

# Gene Usage Index

按基因在本项目中（`.md` / `.py`，排除自身及元文件）被引用的文件数量降序排列。

引用数 = 项目内直接引用该基因 ID 的文件个数。
仅统计完整 ID 匹配（如 `CHK5-genome-compliance`），避免三字母前缀误报。

共 348 个基因（统计日期：2026-05-24）

自动生成脚本：`wiki/scripts/gen_gene_usage.py`
需更新时执行 `python3 wiki/scripts/gen_gene_usage.py` 即可。

| # | 引用文件数 | 分组 | 基因 ID |
|---|-----------|------|---------|
| 1 | 20 | NEW | NEW1-create-page |
| 2 | 15 | SCN | SCN1-discover |
| 3 | 12 | ADM | ADM4-commit |
| 4 | 12 | HKP | HKP31-fix-dash-density |
| 5 | 11 |  | RCH1-enrich-page |
| 6 | 10 | QUO | QUO7-pn-format-lint |
| 7 | 9 | FIX | FIX10-pn-format-repair |
| 8 | 9 | PRE | PRE2-split-long-paragraph |
| 9 | 9 | PRE | PRE6-corpus-linebreak-repair |
| 10 | 9 | QUO | QUO10-cross-chapter-pn-verify |
| 11 | 8 | SRH | SRH1-build-fts-index |
| 12 | 7 |  | CHK1-person-page-checklist |
| 13 | 7 |  | FLD1-update-description |
| 14 | 7 |  | HKP62-housekeeping-scan |
| 15 | 7 | PRE | PRE7-chapter-pn-assign |
| 16 | 7 | QUO | QUO22-assertion-pn-density-fix |
| 17 | 6 | FIX | FIX12-backfill-revision-history |
| 18 | 6 | FIX | FIX6-cot-text-repair |
| 19 | 6 | FIX | FIX8-type-field-audit |
| 20 | 6 | PRE | PRE1-build-sentence-index |
| 21 | 6 | PRE | PRE9-corpus-ocr-qa |
| 22 | 6 | QUO | QUO21-pn-sentence-alignment-check |
| 23 | 6 | QUO | QUO6-pn-verify |
| 24 | 6 | SCN | SCN2-chapter-scan |
| 25 | 6 | SCN | SCN28-wanted-discover |
| 26 | 5 | CHK | CHK6-wiki-page-compliance |
| 27 | 5 | CHK | CHK7-new-page-system-check |
| 28 | 5 | COR | COR10-ocr-character-repair |
| 29 | 5 |  | CRR5-entity-taxonomy-audit |
| 30 | 5 | FIX | FIX19-type-evolution |
| 31 | 5 |  | FIX6-fix-emdash |
| 32 | 5 | LNT | LNT11-footnote-completeness |
| 33 | 5 |  | QLT1-quality-audit |
| 34 | 5 | QLT | QLT6-size-loss-detection |
| 35 | 5 | QUO | QUO8-citation-relevance-audit |
| 36 | 5 | RUL | RUL1-annotation-error-to-rule |
| 37 | 5 | SCN | SCN29-pn-reflect-discover |
| 38 | 4 |  | ADM1-rfc-evaluate |
| 39 | 4 |  | CHK11-homepage-deploy-check |
| 40 | 4 | CHK | CHK4-exhaustive-coverage-verify |
| 41 | 4 | CHK | CHK5-genome-compliance |
| 42 | 4 | CHK | CHK8-citation-validity |
| 43 | 4 | COR | COR9-offline-citation-integrity |
| 44 | 4 |  | CRR1-chapter-entity-reflection |
| 45 | 4 | EVV | EVV1-page-schema-reflection |
| 46 | 4 | EVV | EVV5-type-pilot-reflect |
| 47 | 4 | FIX | FIX24-pn-structure-verify |
| 48 | 4 | FIX | FIX5-audit-repair-queue |
| 49 | 4 | FIX | FIX9-quote-attribution-audit |
| 50 | 4 | HKP | HKP13-format-check |
| 51 | 4 | HKP | HKP22-page-format-check |
| 52 | 4 | IMG | IMG1-fetch-image |
| 53 | 4 |  | KLG4-accuracy-evaluate |
| 54 | 4 | LNK | LNK1-stub |
| 55 | 4 | LNK | LNK2-fix-links |
| 56 | 4 | LNT | LNT12-non-latin-ocr |
| 57 | 4 | LNT | LNT2-punctuation-format-lint |
| 58 | 4 | MEA | MEA2-pn-coverage-mapping |
| 59 | 4 | MEA | MEA3-pn-gap-priority |
| 60 | 4 | NEW | NEW19-homonym-disambig |
| 61 | 4 | PRE | PRE16-image-table-transcription |
| 62 | 4 | PRE | PRE20-build-pn-source |
| 63 | 4 | PRE | PRE22-corpus-pre-lint |
| 64 | 4 |  | QLT7-list-page-gap |
| 65 | 4 | QUO | QUO1-add-quote |
| 66 | 4 | QUO | QUO2-add-pn-citations |
| 67 | 4 | QUO | QUO24-pn-accuracy-audit |
| 68 | 4 |  | RFT5-type-system-reclassify |
| 69 | 4 | SCN | SCN14-premium-quality-matrix |
| 70 | 4 | SCN | SCN16-cross-project-diff |
| 71 | 4 | SCN | SCN19-zero-revision-discovery |
| 72 | 3 | BLK | BLK2-wikify-chapters |
| 73 | 3 | BLK | BLK3-wikilink-pass |
| 74 | 3 | CHK | CHK3-content-boundary-audit |
| 75 | 3 |  | CRR3-entity-boundary-repair |
| 76 | 3 |  | CRR4-type-internal-multround-reflection |
| 77 | 3 | EVV | EVV3-schema-field-evolve |
| 78 | 3 | FIX | FIX11-compound-wikilink-merge |
| 79 | 3 | FIX | FIX13-office-table-duplicate-scan |
| 80 | 3 | FIX | FIX15-frontmatter-wikilink-repair |
| 81 | 3 | FIX | FIX16-wikilink-false-positive-purge |
| 82 | 3 | FIX | FIX20-systematic-fix-loop |
| 83 | 3 | FIX | FIX26-pn-index-repair |
| 84 | 3 | HKP | HKP20-list-update |
| 85 | 3 | HKP | HKP47-frontmatter-validation |
| 86 | 3 |  | LNK11-see-also |
| 87 | 3 |  | LNK14-union-audit |
| 88 | 3 |  | LNK15-alias-namespace-dedup |
| 89 | 3 |  | LNK16-cross-project-skill-port |
| 90 | 3 | LNK | LNK3-add-alias |
| 91 | 3 | LNT | LNT1-paragraph-format-lint |
| 92 | 3 | LNT | LNT3-frontmatter-integrity |
| 93 | 3 | MTD | MTD3-page-schema-template |
| 94 | 3 | MTD | MTD4-practice-distill |
| 95 | 3 | NEW | NEW14-category-index-build |
| 96 | 3 |  | ONT1-entity-to-class |
| 97 | 3 | PRE | PRE13-normalize-fig-blocks |
| 98 | 3 | PRE | PRE14-normalize-table-blocks |
| 99 | 3 | PRE | PRE15-image-qa |
| 100 | 3 | PRE | PRE3-entity-count-aggregate |
| 101 | 3 |  | PRJ7-build-dist |
| 102 | 3 | QLT | QLT12-random-sample-diagnosis |
| 103 | 3 |  | QLT9-editorial-quality-gate |
| 104 | 3 | QUO | QUO23-inline-pn-assertion-verify |
| 105 | 3 |  | RCH2-enrich-quality |
| 106 | 3 |  | RCH8-chapter-overview |
| 107 | 3 | RCH | RCH9-historical-evaluation-section |
| 108 | 3 |  | RFT1-deduplicate |
| 109 | 3 |  | RFT2-restructure-sections |
| 110 | 3 |  | RFT3-segment-paragraphs |
| 111 | 3 |  | RSN3-contradiction-detect |
| 112 | 3 |  | RSN5-fact-credibility |
| 113 | 3 | SCN | SCN11-corpus-coverage-quantify |
| 114 | 3 | SCN | SCN12-volume-scan-discover |
| 115 | 3 | SCN | SCN13-theme-batch-discover |
| 116 | 3 | SCN | SCN18-hidden-gem-discovery |
| 117 | 3 | SCN | SCN27-type-pilot-build |
| 118 | 3 | SCN | SCN5-person-coverage-scan |
| 119 | 3 | SCN | SCN6-source-quality-gate |
| 120 | 3 | SCN | SCN7-wanted-pages-scan |
| 121 | 2 |  | ADM2-rfc-implement |
| 122 | 2 |  | ADM3-rfc-review |
| 123 | 2 | ADM | ADM5-serial-exec |
| 124 | 2 | AFF | AFF1-person-affiliation-backfill |
| 125 | 2 | AFF | AFF4-org-semantic-query-inject |
| 126 | 2 | BLK | BLK10-bulk-person-init |
| 127 | 2 | BLK | BLK4-semantic-wikilink-pass |
| 128 | 2 | BLK | BLK5-batch-from-datasource |
| 129 | 2 | BLK | BLK6-external-link-migrate |
| 130 | 2 | CHK | CHK2-reference-page-checklist |
| 131 | 2 |  | COR1-text-integrity-lint |
| 132 | 2 |  | COR8-annotation-symbol-lint |
| 133 | 2 |  | CRR2-cross-type-entity-migration |
| 134 | 2 |  | EVT1-event-extract |
| 135 | 2 | EVV | EVV4-taxonomy-decompose |
| 136 | 2 | EVV | EVV6-type-template-meta-reflect |
| 137 | 2 | FIX | FIX1-restore-lost-section |
| 138 | 2 | FIX | FIX14-bibtex-wikilink-repair |
| 139 | 2 | FIX | FIX17-citation-type-audit |
| 140 | 2 | FIX | FIX18-citation-content-audit |
| 141 | 2 | FIX | FIX2-restore-citation-body |
| 142 | 2 | FIX | FIX21-formula-qa |
| 143 | 2 | FIX | FIX3-revert-expand-loss |
| 144 | 2 | FIX | FIX4-fix-timeline-entry |
| 145 | 2 |  | FLD7-domain-field-backfill |
| 146 | 2 | HKP | HKP14-pn-placement-fix |
| 147 | 2 | HKP | HKP2-enrich-stub |
| 148 | 2 | HKP | HKP27-publish |
| 149 | 2 | HKP | HKP33-queue-cleanup |
| 150 | 2 | HKP | HKP34-high-citation-enrich |
| 151 | 2 | HKP | HKP35-orphan-pn-merge |
| 152 | 2 | HKP | HKP39-butler-task-diversity |
| 153 | 2 | HKP | HKP40-batch-fix-3phase |
| 154 | 2 | HKP | HKP41-deferred-items-tracking |
| 155 | 2 | HKP | HKP44-multi-instance-lock |
| 156 | 2 | HKP | HKP45-stale-lock-cleanup |
| 157 | 2 | HKP | HKP7-add-section |
| 158 | 2 | IMG | IMG10-find-fig-by-context |
| 159 | 2 | IMG | IMG2-fetch-book-cover |
| 160 | 2 | IMG | IMG4-design-svg |
| 161 | 2 | IMG | IMG8-batch-image-quality |
| 162 | 2 |  | KLG2-coverage-gap-analysis |
| 163 | 2 |  | KLG6-confidence-calibrate |
| 164 | 2 | KLG | KLG7-content-gap-analysis |
| 165 | 2 |  | LNK12-wikilink-integrity |
| 166 | 2 |  | LNK13-wikilink-bonding |
| 167 | 2 | LNK | LNK8-add-related |
| 168 | 2 | LNK | LNK9-cross-link |
| 169 | 2 | LNT | LNT10-footnote-position-lint |
| 170 | 2 | LNT | LNT13-annotation-symbol-cleanup |
| 171 | 2 | LNT | LNT5-table-format-lint |
| 172 | 2 | LNT | LNT6-lint-list-spacing |
| 173 | 2 | LNT | LNT7-quote-break-repair |
| 174 | 2 | LNT | LNT9-partial-wikilink-lint |
| 175 | 2 | MTD | MTD1-create-skill |
| 176 | 2 |  | NER1-person-disambig |
| 177 | 2 | NEW | NEW10-entity-ontology-build |
| 178 | 2 | NEW | NEW17-ruler-list-page |
| 179 | 2 | NEW | NEW27-timeline-page-build |
| 180 | 2 | NEW | NEW8-quote-page |
| 181 | 2 |  | ONT2-bottom-up-taxonomy |
| 182 | 2 | PRE | PRE10-dialogue-visual-format |
| 183 | 2 | PRE | PRE12-normalize-pandoc-spans |
| 184 | 2 | PRE | PRE17-pdf-dual-extract |
| 185 | 2 | PRE | PRE18-heading-structure-rebuild |
| 186 | 2 |  | PRE21-corpus-final-format-qa |
| 187 | 2 | PRE | PRE5-schema-migrate |
| 188 | 2 | PRE | PRE8-chapter-semantic-sectioning |
| 189 | 2 | QLT | QLT11-editorial-fluff-detection |
| 190 | 2 |  | QLT4-stub-triage |
| 191 | 2 | QUO | QUO11-poem-prophecy |
| 192 | 2 | QUO | QUO14-textual-criticism |
| 193 | 2 | QUO | QUO18-foreshadowing-track |
| 194 | 2 | QUO | QUO20-entity-citation-search |
| 195 | 2 | QUO | QUO4-enrich-original-quote |
| 196 | 2 | QUO | QUO5-poem-annotate |
| 197 | 2 | QUO | QUO9-empty-bracket-repair |
| 198 | 2 |  | RCH7-reading-guide-build |
| 199 | 2 |  | RFT4-chapter-cross-link |
| 200 | 2 |  | RFT6-concept-taxonomy-decompose |
| 201 | 2 |  | RFT7-year-page-dedup |
| 202 | 2 |  | RFT8-group-by-query-refactor |
| 203 | 2 | RHT | RHT1-idiom-annotation |
| 204 | 2 | SCN | SCN10-category-exhaustive-discover |
| 205 | 2 | SCN | SCN17-broken-link-domain-filter |
| 206 | 2 | SCN | SCN22-entity-scan-pipeline |
| 207 | 2 | SCN | SCN23-entity-type-survey |
| 208 | 2 |  | SCN24-coverage-scan |
| 209 | 2 | SCN | SCN26-entity-insight-generate |
| 210 | 2 | SCN | SCN3-scene-scan |
| 211 | 2 | SCN | SCN4-skill-discover |
| 212 | 2 | SCN | SCN8-thematic-catalog |
| 213 | 1 | AFF | AFF2-reference-affiliation-infer |
| 214 | 1 | AFF | AFF3-affiliation-error-repair |
| 215 | 1 | APP | APP5-homepage-featured-curation |
| 216 | 1 | BLK | BLK1-wiki-import |
| 217 | 1 | BLK | BLK8-reference-batch-create |
| 218 | 1 | BLK | BLK9-book-paper-tag-classify |
| 219 | 1 | CHK | CHK10-content-truthfulness-sampling |
| 220 | 1 |  | CHK12-chapter-integrity-check |
| 221 | 1 |  | CHK13-deploy-verify |
| 222 | 1 | CHK | CHK9-edit-trail-verify |
| 223 | 1 |  | COR2-multi-version-collation |
| 224 | 1 |  | COR3-table-collation |
| 225 | 1 |  | COR4-phonetic-annotate |
| 226 | 1 |  | COR5-orthography-convert |
| 227 | 1 |  | COR6-punctuation-collation |
| 228 | 1 |  | COR7-classical-translate |
| 229 | 1 | EVV | EVV2-skeleton-synthesize |
| 230 | 1 | FIX | FIX22-git-lost-found-extract |
| 231 | 1 | FIX | FIX23-bracket-removal-repair |
| 232 | 1 | FIX | FIX25-section-position-repair |
| 233 | 1 |  | FLD2-reclassify |
| 234 | 1 |  | FLD3-add-tags |
| 235 | 1 |  | FLD5-single-char-disambig |
| 236 | 1 |  | FLD6-character-relation-standardize |
| 237 | 1 |  | FLD8-office-table-name-audit |
| 238 | 1 | HKP | HKP23-place-map |
| 239 | 1 | HKP | HKP24-war-map |
| 240 | 1 | HKP | HKP3-add-quote |
| 241 | 1 | HKP | HKP38-soft-delete |
| 242 | 1 | HKP | HKP48-evaluation-dedup-cache |
| 243 | 1 |  | IMG11-image-caption-qa |
| 244 | 1 | IMG | IMG2-gen-image-prompt |
| 245 | 1 | IMG | IMG3-add-war-map |
| 246 | 1 | IMG | IMG6-extract-corpus-portrait |
| 247 | 1 |  | KLG1-granularity-standardize |
| 248 | 1 |  | KLG5-table-reflective-extract |
| 249 | 1 |  | LNK10-add-redirect |
| 250 | 1 |  | LNK17-inline-disambig-note |
| 251 | 1 |  | LNK19-backlinks-rebuild |
| 252 | 1 | LNK | LNK5-high-freq-redirect |
| 253 | 1 | LNK | LNK6-corpus-volume-wikify |
| 254 | 1 | LNK | LNK7-book-title-wikilink |
| 255 | 1 | LNT | LNT14-empty-wikilink-lint |
| 256 | 1 | LNT | LNT4-html-quality-lint |
| 257 | 1 | LNT | LNT8-classical-format-lint |
| 258 | 1 | MEA | MEA1-coverage-statistics |
| 259 | 1 | NEW | NEW11-person-group-overview |
| 260 | 1 | NEW | NEW12-character-taxonomy |
| 261 | 1 | NEW | NEW13-fictional-tech-page |
| 262 | 1 | NEW | NEW15-dream-round-proposal |
| 263 | 1 | NEW | NEW16-office-page-build |
| 264 | 1 | NEW | NEW18-year-page |
| 265 | 1 | NEW | NEW20-idiom-page |
| 266 | 1 | NEW | NEW21-reign-era-page |
| 267 | 1 | NEW | NEW22-historical-quote-page |
| 268 | 1 | NEW | NEW24-organization-page-build |
| 269 | 1 | NEW | NEW25-concept-page-build |
| 270 | 1 | NEW | NEW26-year-page-build |
| 271 | 1 | NEW | NEW28-country-page-build |
| 272 | 1 | NEW | NEW30-field-batch-populate |
| 273 | 1 | NEW | NEW31-science-reality-bridge |
| 274 | 1 | NEW | NEW32-social-fabric-synthesis |
| 275 | 1 | NEW | NEW33-regime-page-build |
| 276 | 1 | NEW | NEW34-static-category-build |
| 277 | 1 | NEW | NEW9-era-page |
| 278 | 1 | PRE | PRE19-epub-to-txt |
| 279 | 1 | PRE | PRE4-temporal-anchor |
| 280 | 1 |  | PRJ1-issue-track |
| 281 | 1 |  | PRJ2-git-version-control |
| 282 | 1 |  | PRJ5-skill-engineering |
| 283 | 1 |  | PRJ8-law-update |
| 284 | 1 | QLT | QLT10-quality-assessment-7d |
| 285 | 1 | QUO | QUO12-poly-genres-annotate |
| 286 | 1 | QUO | QUO13-gloss-citation |
| 287 | 1 | QUO | QUO15-poet-signature |
| 288 | 1 | QUO | QUO16-cross-volume-pn-arc |
| 289 | 1 | QUO | QUO17-full-prose-citation |
| 290 | 1 | QUO | QUO19-genre-deep-annotation |
| 291 | 1 | QUO | QUO3-add-section |
| 292 | 1 |  | RCH4-multi-perspective |
| 293 | 1 |  | RCH5-thematic-synthesis |
| 294 | 1 |  | RCH6-reference-page-enrich |
| 295 | 1 |  | REL1-event-relation-discover |
| 296 | 1 |  | REL4-spo-triple-extract |
| 297 | 1 | RFT | RFT10-dedup-wiki-pages |
| 298 | 1 |  | RFT9-narrative-restructure |
| 299 | 1 |  | RSN1-birth-death-infer |
| 300 | 1 |  | RSN4-source-trace |
| 301 | 1 | SCN | SCN20-chapter-scan-progress |
| 302 | 1 | SCN | SCN21-idiom-discover |
| 303 | 1 |  | SCN25-scene-discover |
| 304 | 1 | SCN | SCN9-external-wiki-gap |
| 305 | 1 |  | STC1-verse-block-detect |
| 306 | 0 |  | APP1-syntax-highlight-render |
| 307 | 0 |  | APP2-kb-gamify |
| 308 | 0 |  | APP3-personalized-reader |
| 309 | 0 |  | APP4-semantic-explorer |
| 310 | 0 | BLK | BLK7-ext-person-import |
| 311 | 0 |  | CMT1-commit |
| 312 | 0 |  | EVT2-table-event-process |
| 313 | 0 |  | EVT3-event-date-review |
| 314 | 0 |  | EVT4-verb-predicate-extract |
| 315 | 0 |  | FLD4-books-field |
| 316 | 0 | HKP | HKP49-cleanup-orphan-files |
| 317 | 0 | IMG | IMG5-fetch-book-cover |
| 318 | 0 | IMG | IMG7-batch-fetch-portrait |
| 319 | 0 | IMG | IMG9-historical-map |
| 320 | 0 |  | KLG3-token-cost-optimize |
| 321 | 0 | LNK | LNK18-create-missing-redirects |
| 322 | 0 | LNK | LNK4-disambig-link-fix |
| 323 | 0 |  | MEA4-knowledge-k-metric |
| 324 | 0 |  | NER2-render-publish |
| 325 | 0 |  | NER3-time-entity-disambig |
| 326 | 0 |  | NER4-place-classify |
| 327 | 0 |  | NER5-official-classify |
| 328 | 0 |  | NER6-person-classify |
| 329 | 0 |  | NER7-state-classify |
| 330 | 0 | NEW | NEW35-fictional-chronology-build |
| 331 | 0 | NEW | NEW5-poem-batch-create |
| 332 | 0 |  | PRE11-entity-annotation-pipeline |
| 333 | 0 |  | PRJ3-changelog-maintain |
| 334 | 0 |  | PRJ4-file-org-standardize |
| 335 | 0 |  | PRJ6-cost-time-track |
| 336 | 0 |  | RCH3-add-explanation |
| 337 | 0 |  | REL2-entity-relation-build |
| 338 | 0 |  | REL3-person-relation-build |
| 339 | 0 |  | REL5-war-event-identify |
| 340 | 0 |  | RSN2-surname-reason |
| 341 | 0 | SAF | SAF1-project-safety-settings |
| 342 | 0 |  | STC2-commentary-align |
| 343 | 0 |  | STC3-discourse-relation |
| 344 | 0 |  | STC4-pos-tag |
| 345 | 0 |  | STC5-text-metrics |
| 346 | 0 |  | STC6-table-semantic-analyze |
| 347 | 0 |  | STC7-domain-glossary |
| 348 | 0 |  | STC8-anaphora-resolve |

