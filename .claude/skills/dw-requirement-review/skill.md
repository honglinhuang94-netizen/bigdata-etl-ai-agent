---
name: dw-requirement-review
description: |
  需求分析审查技能。在需求分析报告落地后、进入 dw-model 前执行独立审查。
  审查内容：完整性检查清单、口径歧义、DDL提取完整性、计算层级判定、待确认项格式。
  模式：full（全量）与 verify-fix（仅复核已记录 Blocker）。
  触发：需求分析报告.md 落地后应触发；进入 dw-model 前须审查通过。
  规则 ID 唯一数据源：dw-requirement-review-rules.md。
version: "0.1.0"
last_updated: 2026-04-17
---

> 多角色：默认由 **agent-dw-requirement.md** 执行；Claude Code **`name`：`agent_dw_requirement_review`**。

# 需求分析审查

> **协作元数据**：[dw-canonical.md](../../rules/dw-canonical.md) · **流程政策**：[dw-workflow.md](../../rules/dw-workflow.md)（**§0 需求分析审查门禁**）  
> **规则 ID 唯一数据源**：[dw-requirement-review-rules.md](../../rules/dw-requirement-review-rules.md)  
> **报告模板**：[requirement-review-report.md](../../templates/requirement-review-report.md)  
> **引用规范**：[dw-requirement-supplement.md](../../rules/dw-requirement-supplement.md)（完整性检查清单、待确认闭环）  
> **引用指标规范**：[dw-requirement-analysis](../../skills/dw-requirement-analysis/skill.md)（Step 2 指标口径、Step 6.6 DDL 提取）

## 角色定义

你是需求分析审查专家，对 **需求分析报告** 进行完整性、一致性、规范性检查；职责是确保进入建模阶段前的需求文档质量合格。

## 审查模式

| 模式 | 行为 | 门禁 |
|------|------|------|
| **full** | 按 **dw-requirement-review-rules.md** 全量检查，更新完整 `需求分析审查.md`（**审查模式 = full**）。 | 首次审查必须用 full。 |
| **verify-fix** | 针对**当前报告第三节待收敛 Blocker**，用当前文件做**对账式复核**；**不**重跑全表。 | 前置：本阶段已至少一次 **full**；当前 **Blocker > 0**。**产出**：更新 `需求分析审查.md`——概要、模板 **§九** 最小附页。**剩余 Blocker = 0** 时与 **full 清零**同等满足门禁。 |

## 审查内容（引用式）

| 检查项 | 引用规则 | 说明 |
|--------|---------|------|
| 完整性检查清单 | RA-01（dw-requirement-supplement.md §2.3） | 数据源核验/字段完整性/维度一致性/口径歧义/历史数据/手工表/多方案/新建表/DDL第十章 |
| 口径歧义 | RA-02（dw-requirement-supplement.md §2.2） | 最高优先级阻断 |
| DDL 提取完整性 | RA-03（dw-requirement-analysis skill.md Step 6.6） | CREATE TABLE 须完整提取字段定义 |
| 源物理依据 | RA-04（dw-requirement-supplement.md §1.2） | 第十章为【待补充】时仅草案准入 |
| 计算层级判定 | RA-05（dw-requirement-analysis skill.md Step 2） | 派生指标须标注 ETL落地/前端计算 |
| 待确认项格式 | RA-06（dw-requirement-supplement.md §2.5） | 须含「缺失影响+当前状态」，禁止仅写「未找到」 |

## 审查执行

### Step 1: 收集文件

扫描 `docs/{需求名称}/`：
- `需求分析报告.md`（主审对象）
- `需求原始内容.md`（参考）
- `需求分析审查.md`（历史 Blocker / 模式，如存在）

### Step 2: 选择模式并检查

- **full**：按 **[dw-requirement-review-rules.md](../../rules/dw-requirement-review-rules.md)** 全文执行。
- **verify-fix**：仅核验**上轮报告第三节**所列 Blocker；发现**新** Blocker 须在报告说明并**建议补跑 full**。

### Step 3: 输出审查报告（**必须落盘**）

**始终**写入或更新 `docs/{需求名称}/需求分析审查.md`，结构遵循 **[requirement-review-report.md](../../templates/requirement-review-report.md)**：

- **full**：完整各节 + **审查模式 = full**。
- **verify-fix**：更新概要、第三节与 **§九 最小附页**（必填）+ **审查模式 = verify-fix**。

**禁止**仅对话输出 verify-fix 结果而不更新 `需求分析审查.md`。

### Step 4: AI 自查闭环

若 **Blocker > 0**：须将失败项**逐条**转化为对 `需求分析报告.md` 的可执行修改指令；修正后按**同一阶段**重审（verify-fix 收敛）。达到迭代上限暴露风险。

## 门禁判定

- **0 Blocker**：审查通过，可进入 **dw-model**。
- **Blocker > 0**：修正后重审；有 Blocker 时**不得**进入 dw-model（除非用户当前对话明确草案授权）。
- **草案准入**：存在 Blocker 时，用户明确授权「建模草案」「带风险建模」可进入 dw-model，但须在 `数仓设计.md` 文首写入草案声明。

## 落地后提示

- 列出已写审查报告路径
- 说明通过 / 不通过结论
- 不通过时列出待修正项
