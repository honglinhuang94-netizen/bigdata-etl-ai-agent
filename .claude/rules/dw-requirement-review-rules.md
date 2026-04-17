# 需求分析审查规则（引用式，规则正文以 dw-requirement-supplement.md 为单一数据源）

> **version**: 0.1.0
> **last_updated**: 2026-04-17
> **协作索引**：[dw-canonical.md](./dw-canonical.md)。**规则正文唯一数据源**：[dw-requirement-supplement.md](./dw-requirement-supplement.md)。
> 适用范围：`dw-requirement-review` 技能、`requirement-review-report.md` 报告填写。
> 说明：**严重项 = Blocker**；**警告项 = Warning**。本文件仅含规则 ID、条款引用、检查逻辑；**禁止**在本文重复定义规则正文（应始终引用 `dw-requirement-supplement.md` 对应条款）。

---

## 一、规则ID与条款映射

### Blocker（严重项，触发即审查不通过）

| 规则ID | 条款来源 | 规则摘要 | 适用 |
|--------|---------|---------|------|
| **RA-01** | dw-requirement-supplement.md §2.3 | 完整性检查清单逐项核验：数据源核验/字段完整性/维度一致性/口径歧义/历史数据/手工表接入/多方案/新建表用途/DDL写入第十章 | 必须 |
| **RA-02** | dw-requirement-supplement.md §2.2 | 口径歧义项不得遗漏（最高优先级阻断） | 必须 |
| **RA-03** | dw-requirement-analysis skill.md Step 6.6 | 建表语句（CREATE TABLE）须完整提取字段名、类型、长度、可空、默认值、主键、注释 | 必须 |
| **RA-04** | dw-requirement-supplement.md §1.2 | 新表场景下第十章须有 DDL/字典；为【待补充】时仅草案准入 | 必须 |
| **RA-05** | dw-requirement-analysis skill.md Step 2 | 指标须区分原子/派生；派生指标须标注计算层级（ETL落地/前端计算） | 必须 |
| **RA-06** | dw-requirement-supplement.md §2.5 | 待确认项表格须含「缺失影响 + 当前状态」；禁止仅写「未找到」 | 必须 |

### Warning（警告项，不阻断但须记录）

| 规则ID | 条款来源 | 规则摘要 |
|--------|---------|---------|
| **RA-W01** | dw-requirement-supplement.md §2.3 | 完整性检查清单中任意项未完全满足但未触发 Blocker |
| **RA-W02** | dw-requirement-analysis skill.md Step 2 | 指标定义表格式不规范（如缺少计算层级列） |
| **RA-W03** | dw-requirement-supplement.md §2.4 | 确认流程未逐项记录确认结论 |

---

## 二、审查执行逻辑

| 规则ID | 校验逻辑 |
|--------|---------|
| RA-01 | 读取 `需求分析报告.md` 第九章，逐项对照 §2.3 检查清单，任意一项不满足则触发 |
| RA-02 | 扫描第九章待确认项表格，类型列含「口径歧义」且状态为 `[未确认]` 即触发 |
| RA-03 | 扫描文档中是否有 `CREATE TABLE` 或 `ALTER TABLE` 语句；若存在但第十章为空或不完整则触发 |
| RA-04 | 检查第十章是否存在【待补充】；若为【待补充】且无草案授权则触发 |
| RA-05 | 检查指标定义表是否有「计算层级」列；派生指标（比率/占比/环比）未标注「前端计算」则触发 |
| RA-06 | 检查第九章待确认项表格格式；缺少「缺失影响」或「当前状态」列仅写「未找到」则触发 |
| RA-W01 | 完整性检查清单逐项检查，有项未完全满足但不触发 Blocker 时触发 |
| RA-W02 | 指标定义表缺少计算层级列或格式不规范 |
| RA-W03 | 确认流程缺少逐项确认结论记录 |

---

## 三、版本记录

| 版本 | 日期 | 内容 |
|------|------|------|
| 0.1.0 | 2026-04-17 | 初版：需求分析审查规则，引用 dw-requirement-supplement.md |
