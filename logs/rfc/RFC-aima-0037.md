# RFC-aima-0037: memex 共享脚本 glob → rglob 适配分桶结构

- **Source wiki**: aima
- **Created**: 2026-05-17
- **GitHub issue**: https://github.com/baojie/memex/issues/48

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 3 处明确指定，全面扫描发现 20+ 处同类问题，分桶后确实返回空集 |
| R 根因准确性 | 2/2 | glob("*.md") 不递归，分桶后失效，根因精准 |
| S 方案正确性 | 2/2 | rglob 在平铺目录下与 glob 完全等价，零副作用 |
| I 影响范围   | 2/2 | 所有将来做分桶改造的 wiki 均受益，覆盖 memex 共享脚本库 |
| X 变更风险   | 2/2 | 平铺目录下行为无变化，纯机械替换无逻辑改动 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 问题具体可复现，修复方式安全无副作用，影响所有分桶 wiki，零回滚风险。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/48

---

## ADM2 实施（2026-05-17）

实施清单：
- ✅ `build_page_map.py:64` — glob→rglob
- ✅ `normalize_page_links.py:136` — glob→rglob
- ✅ `normalize_xhtml_links.py:111` — glob→rglob
- ✅ 全面审查：另发现 25 个脚本 35 处同类问题，全部修复
- （跳过：lint_gene_frontmatter.py 扫描 skills/gene/，fix_quote_breaks.py/lint_footnote_position.py 已递归）

总计：28 个文件，38 处替换，全部语法验证通过

**Commit**: baojie/memex@90ff468

---

## ADM3 Review（2026-05-17）

| # | RFC 要求 | 实施结果 |
|---|---------|---------|
| ✅ 1-3 | RFC 明点 3 处 glob→rglob | 已改 |
| ✅ 4 | 全面审查要求 | 完成，额外修复 35 处 |

**结论**: faithful
**RFC Status**: implemented
**Issue**: closed
