---
name: dw-requirement-review
description: |
  需求分析审查技能。审查内容：完整性检查清单、口径歧义、DDL提取完整性、计算层级判定、待确认项格式。
  模式：full（全量）与 verify-fix（仅复核已记录 Blocker）。模式定义见 dw-workflow.md §3.1。
  规则 ID 唯一数据源：dw-requirement-review-rules.md。
  产物文件名统一：docs/{需求}/需求分析审查.md（展示名：需求分析审查报告）。
version: "0.1.1"
last_updated: 2026-04-22
---

> 多角色：默认由 **[agent-dw-requirement.md](../../agents/agent-dw-requirement.md)** 执行；Claude Code **`name`：`agent_dw_requirement`**。

# 需求分析审查

## 输入（主控/子 Agent 提供）
- `docs/{需求}/需求分析报告.md`（主审对象）
- `docs/{需求}/需求原始内容.md`（参考）
- `docs/{需求}/需求分析审查.md`（历史 Blocker / 模式，如存在）

## 输出

技能执行时**自动落地**以下产物：

| 产物（展示名） | 路径（文件名） |
|----------------|----------------|
| 需求分析审查报告 | `docs/{需求}/需求分析审查.md` |

**自动落地规则**：审查完成后立即写入，不询问"是否输出"。

## 约束
- **禁止**：仅对话输出审查结论而不更新 `需求分析审查.md`
- **禁止**：用 verify-fix 替代首次 full 审查（见 [dw-workflow.md §3.1](../../rules/dw-workflow.md)）

## 规则检查逻辑

| 检查项 | 引用规则 | 说明 |
|--------|---------|------|
| 完整性检查清单 | RA-01 | 数据源核验/字段完整性/维度一致性/口径歧义/历史数据/手工表/多方案/新建表/DDL第十章 |
| 口径歧义 | RA-02 | 最高优先级阻断 |
| DDL 提取完整性 | RA-03 | CREATE TABLE 须完整提取字段定义 |
| 源物理依据 | RA-04 | 第十章为【待补充】时为草案 |
| 计算层级判定 | RA-05 | 派生指标须标注 ETL落地/前端计算 |
| 待确认项格式 | RA-06 | 须含「缺失影响+当前状态」，禁止仅写「未找到」 |

> 规则正文见 [dw-requirement-review-rules.md](../../rules/dw-requirement-review-rules.md)。

---

## 审查模式

模式定义、前置条件与"首次必须用 full 的时点"以 **[dw-workflow.md §3.1](../../rules/dw-workflow.md)** 为唯一数据源。本技能只遵守，不另行定义。

## 审查执行

### Step 1: 收集文件

扫描 `docs/{需求名称}/`：
- `需求分析报告.md`（主审对象）
- `需求原始内容.md`（参考）
- `需求分析审查.md`（历史 Blocker / 模式，如存在）

### Step 2: 选择模式并检查

- **full**：按 [dw-requirement-review-rules.md](../../rules/dw-requirement-review-rules.md) 全文执行。
- **verify-fix**：仅核验**上轮报告第三节**所列 Blocker；发现**新** Blocker 须在报告说明并**建议补跑 full**。

### Step 3: 输出审查报告（**必须落盘**）

**始终**写入或更新 `docs/{需求名称}/需求分析审查.md`，结构遵循 [requirement-review-report.md](../../templates/requirement-review-report.md)：

- **full**：完整各节 + **审查模式 = full**。
- **verify-fix**：更新概要、第三节与 **§九 最小附页**（必填）+ **审查模式 = verify-fix**。

### Step 4: AI 自查闭环

若 **Blocker > 0**：须将失败项**逐条**转化为对 `需求分析报告.md` 的可执行修改指令；修正后按**同一阶段**重审（verify-fix 收敛）。

## 落地后提示

- 列出已写审查报告路径
- 说明通过 / 不通过结论
- 不通过时列出待修正项
