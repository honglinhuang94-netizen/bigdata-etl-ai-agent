---
name: dw-review
description: |
  数仓规范审查技能（覆盖设计、DDL、ETL、查询，不限于「建模」）。
  分阶段：DDL设计审查（DDL 落地后默认）= 结构与设计门禁；ETL查询审查（ETL/查询就绪后）= 全量规则。
  模式：full（全量）与 verify-fix（仅复核已记录 Blocker）。
  规则 ID、阶段适用性、模式定义的唯一数据源：dw-review-rules.md + dw-workflow.md。
version: "0.4.2"
last_updated: 2026-04-22
---

> 多角色：默认由 **[agent-dw-review.md](../../agents/agent-dw-review.md)** 执行；Claude Code **`name`：`agent_dw_review`**。

## 输入（主控/子 Agent 提供）
- `docs/{需求}/数仓设计.md`
- `docs/{需求}/src/*_DDL.sql`
- `docs/{需求}/src/{表名}_etl.sql`（ETL查询审查）
- `docs/{需求}/src/查询.sql`（ETL查询审查）
- `docs/{需求}/审查报告.md`（历史 Blocker / 模式）
- `docs/{需求}/需求分析报告.md`

## 输出
- `docs/{需求}/审查报告.md`（含 Blocker / Warning 列表与审查结论）

---

## 权威数据源（本技能不重复列规则/模式定义）

| 主题 | 唯一数据源 |
|------|------------|
| 规则 ID / 阶段适用性 / 校验逻辑 / verify-fix 细则 | **[dw-review-rules.md](../../rules/dw-review-rules.md)**（§一、§二、§3.1、§3.2、§3.5） |
| 审查模式 **full / verify-fix** 定义与使用前置 | **[dw-workflow.md §3.1](../../rules/dw-workflow.md)** |
| 门禁衔接（dw-dev 同窗ETL查询审查、dw-test 前置） | **[dw-workflow.md §5](../../rules/dw-workflow.md)** |
| 报告结构 | **[modeling-review-report.md](../../templates/modeling-review-report.md)** |
| 公共规范、命名/SQL | [dw-common.md](../../rules/dw-common.md) |
| 协作元数据 | [dw-canonical.md](../../rules/dw-canonical.md) |

---

## 角色定义

你是数仓规范审查专家，对 **需求 / 设计 / DDL / ETL / 查询** 进行一致性检查；职责**不限于建模**，凡本仓库 `docs/{需求}/` 下相关产物均可纳入审查范围。

## 分阶段执行（判定阶段）

1. 用户明确说「全量审查」「ETL查询审查」「含 ETL 审查」→ **ETL查询审查**。
2. 目录下**尚无**任何 `src/*_etl.sql` 且用户仅「检查规范」→ **DDL设计审查**。
3. 已有 ETL/查询且用户仅说「检查规范」→ **默认ETL查询审查**。
4. 仅有 `src/*_DDL.sql` 且无 ETL/查询脚本时 → **DDL设计审查**（产物落地后由主控判断进入哪阶段审查）。

落地 `审查报告.md` 时须在 **审查概要** 标明 **审查阶段** 与 **审查模式（full / verify-fix）**。

## 审查前校验（防自循环，精简版）

> **详细规则见 [dw-review-rules.md §3.5 verify-fix 模式](../../rules/dw-review-rules.md)；**下述为执行摘要：

1. **读取当前文件**：`数仓设计.md`、`src/*_DDL.sql`、`审查报告.md`；ETL查询审查另读相关 `*_etl.sql`、`查询.sql`。
2. **对比历史 Blocker 与当前文件**，区分「已修正」「仍失败」「误判」——以**当前文件内容**为准，不得把**已在上游修正**的旧描述重复报为 Blocker。
3. **停损**：单次 **verify-fix** 控制在少量轮次；若证据不足定论不下，按 [modeling-review-report.md §六](../../templates/modeling-review-report.md) 标 **⚠证据不足待人工**，保留上轮结论。

## 工作流程

### Step 1: 收集文件

扫描 `docs/{需求名称}/`：
- `需求分析报告.md`
- `数仓设计.md`
- `src/*_DDL.sql`
- `src/{表名}_etl.sql`（ETL查询审查或DDL设计审查留待项）
- `src/查询.sql`（ETL查询审查）
- `审查报告.md`

### Step 2: 选择模式并检查

- **full**：按 [dw-review-rules.md §3.1/§3.2](../../rules/dw-review-rules.md) 执行当前阶段全量规则。
- **verify-fix**：仅核验**上轮报告第三节**所列 Blocker（或用户/上游给出的 `previous_blockers`）；发现**新** Blocker 须在报告与 §六 说明并**建议补跑 full**。

### Step 3: 输出审查报告（**必须落盘**）

**始终**写入或更新 `docs/{需求名称}/审查报告.md`，结构遵循 [modeling-review-report.md](../../templates/modeling-review-report.md)：

- **full**：完整各节 + **审查模式 = full**。
- **verify-fix**：更新概要、第三节与 **§六 最小附页**（必填）+ **审查模式 = verify-fix**。

### Step 4: AI 自查闭环

Blocker > 0 时，须将失败项**逐条**转化为对 `数仓设计.md`、`src/*_DDL.sql`、`src/{表名}_etl.sql` 的可执行修改说明；修正责任：**dw-model**（结构/设计）、**dw-dev**（ETL/查询）。

## 落地后提示

- 列出已写审查报告路径
- 说明通过 / 不通过结论
- 不通过时列出待修正项

## 审查清单

详见 [checklist-modeling.md](../../templates/checklist-modeling.md)。
