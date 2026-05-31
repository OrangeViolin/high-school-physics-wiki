# RFC-liangjing-0010 处理日志

**RFC 标题**: image: true 不会解析为实际图片路径
**Source wiki**: liangjing
**创建日期**: 2026-05-31

---

## ADM1 评审（2026-06-01）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | image: true → src="true" → 404 |
| R 根因准确性 | 2/2 | 布尔值直接当 src 用 |
| S 方案正确性 | 1/2 | 应检测实际文件，而非硬编码 .png |
| I 影响范围   | 1/2 | 仅手动设 image: true 的 wiki |
| X 变更风险   | 1/2 | 需处理文件检测 |
| **总分**     | **7/10** | |

**决策**: accept-modified
**理由**: build_registry 自动扫描 images/ 找到实际图片文件
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/223

---

## ADM2 实施（2026-06-01）

**实施清单**：

| # | RFC 要求（修正方向） | 状态 | 说明 |
|---|---------|------|------|
| 1 | build_registry 解析 image: true → 扫描 images/ | ✅ | 支持 png/jpg/jpeg/svg/gif/webp |
| 2 | build_registry 新增 images 数组字段 | ✅ | 此前缺失 |
| 3 | sidebar 插件客户端兜底 | ✅ | true → images/<id>.png |

**Commits**:
- `f9c9e97`: implement RFC-liangjing-0010

---

## ADM3 Review（2026-06-01）

**结论**: faithful
**差异说明**: 按 accept-modified 方向，改为扫描 images/ 找实际文件而非硬编码 .png
**Issue 关闭**: 是
**RFC Status 更新**: implemented
