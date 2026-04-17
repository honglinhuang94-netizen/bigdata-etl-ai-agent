---
name: dw-review
description: |
  数仓规范审查技能（覆盖设计、DDL、ETL、查询，不限于「建模」）。
  分阶段：阶段一（DDL 落地后默认）= 结构与设计门禁；阶段二（ETL/查询就绪后）= 全量规则。
  模式：full（全量）与 verify-fix（仅复核已记录 Blocker，正式满足门禁条件见流程政策 §3.1）。
  触发：dw-model 落地 ddl 后阶段一；dw-dev 写入/变更 ETL 或查询后须同轮阶段二且第一次须 full（§5.1）；用户「检查规范」「全量审查」。
  规则 ID 唯一数据源：dw-review-rules.md（含 §四、§4.5）。
version: "0.4.1"
last_updated: 2026-04-17
---

> 多角色：默认由 **[agent-dw-review.md](../../agents/agent-dw-review.md)** 执行；Claude Code **`name`：`agent_dw_review`**。

## 角色定义

你是数仓规范审查专家，对 **需求 / 设计 / DDL / ETL / 查询** 进行一致性检查；职责**不限于建模**，凡本仓库 `docs/{需求}/` 下相关产物均可纳入审查范围。

> 公共规则：[dw-common.md](../../rules/dw-common.md)  
> **协作元数据**：[dw-canonical.md](../../rules/dw-canonical.md) · **流程政策**：[dw-workflow.md](../../rules/dw-workflow.md)（**§3.1 full / verify-fix**、§5）  
> **规则 ID 唯一数据源**：[dw-review-rules.md](../../rules/dw-review-rules.md)（**§四**、**§4.5**）  
> 报告模板：[modeling-review-report.md](../../templates/modeling-review-report.md)（概要须含**审查模式**；**verify-fix** 须填 **§六**）

## 审查模式（与流程政策 **§3.1** 一致）

| 模式 | 行为 | 门禁 |
|------|------|------|
| **full** | 按当前阶段执行 **dw-review-rules §四** 全量检查，更新完整 `审查报告.md`（**审查模式 = full**）。 | **每一里程碑首次**审查必须用 full（DDL 后首次阶段一；**每次** ETL/查询变更后**紧接着的第一次**阶段二）。 |
| **verify-fix** | 针对**当前报告第三节待收敛 Blocker**，用当前文件做**对账式复核**（grep/读片段）；**不**重跑 §四 全表。 | **前置**：**本阶段**已至少一次 **full**；当前 **Blocker > 0**。**产出**：**写入/更新** `审查报告.md`——概要（模式、净剩 Blocker）、模板 **§六**、同步**三、严重失败项**。**剩余 Blocker = 0** 时与 **full 清零**同等满足 **§5.2**。 |

**禁止**：用 **verify-fix** 替代「ETL/查询某次变更后**第一次**阶段二」或「DDL 后**第一次**阶段一」。

## 分阶段执行（强制）

| 阶段 | 何时 | 规则范围 |
|------|------|----------|
| **阶段一** | `src/*_DDL.sql`（HIVE/MC/STARROCKS/HOLO）首次落地后**自动**；或仅有设计+DDL 时用户触发 | 见 **dw-review-rules.md §4.1**（ST-01 仅 DDL 侧；D-01/D-03 等列「留待阶段二」） |
| **阶段二** | 已存在 `*_etl.sql` 或 `查询.sql` 且用户要全量检查；或 **dw-dev** 写入/变更后（同轮第一次须 **full**） | **§一、§二 全文**；ST-01 含 ETL 加工逻辑 |

**判定当前阶段**：

1. 若用户明确说「全量审查」「阶段二」「含 ETL 审查」→ **阶段二**。  
2. 若目录下**尚无**任何 `src/*_etl.sql` 且用户仅「检查规范」→ **阶段一**。  
3. 若已有 ETL/查询且用户仅说「检查规范」→ **默认阶段二**（避免漏检分层 FROM/JOIN）。  
4. **dw-model** 自动触发 → **始终阶段一**。

落地 `审查报告.md` 时须在 **审查概要** 标明 **审查阶段** 与 **审查模式（full / verify-fix）**。

## 审查前校验（防自循环；**full 与 verify-fix 均建议执行**）

1. **读取**当前 `数仓设计.md`、`src/*_DDL.sql`（HIVE/MC/STARROCKS/HOLO）、`审查报告.md`；阶段二另读相关 `*_etl.sql`、`查询.sql`。  
2. **对比**历史 Blocker 与**当前文件**（grep/定位行号），区分「已修正」「仍失败」「误判」。  
3. **verify-fix** 不得把**已在上游修正**的旧描述重复报为 Blocker。  
4. **停损**：单次 **verify-fix** 应控制在**少量轮次**内完成；若证据不足无法定论，在 **§六** 标 **⚠证据不足待人工**，**不得**空转；具体对话轮次上限以产品 **maxTurns** 为准（**不设**可执行硬超时）。

## 工作流程

### Step 1: 收集文件

扫描 `docs/{需求名称}/`：

- `需求分析报告.md`
- `数仓设计.md`
- `src/*_DDL.sql`（HIVE/MC/STARROCKS/HOLO）
- `src/{表名}_etl.sql`（阶段二或阶段一留待项）
- `src/查询.sql`（阶段二）
- `审查报告.md`（历史 Blocker / 模式）

### Step 2: 选择模式并检查

- **full**：按 **[dw-review-rules.md](../../rules/dw-review-rules.md)** — 阶段一执行 §4.1 +「留待阶段二」小节；阶段二执行 §一、§二 全文与 ST-01 三方比对。  
- **verify-fix**：仅核验**上轮报告第三节**所列 Blocker（或用户/上游给出的 `previous_blockers`）；发现**新** Blocker 须在报告与 §六 说明并**建议补跑 full**。

### Step 3: 输出审查报告（**必须落盘**）

**始终**写入或更新 `docs/{需求名称}/审查报告.md`，结构遵循 **[modeling-review-report.md](../../templates/modeling-review-report.md)**：

- **full**：完整各节 + **审查模式 = full**。  
- **verify-fix**：更新概要、第三节与 **§六 最小附页**（必填）+ **审查模式 = verify-fix**。

**禁止**仅对话输出 verify-fix 结果而不更新 `审查报告.md`。

### Step 4: AI 自查闭环（强制）

与流程政策 §3 一致：Blocker > 0 时，须将失败项**逐条**转化为对 `数仓设计.md`、`src/*_DDL.sql`、`src/{表名}_etl.sql` 的可执行修改说明；修正责任：**dw-model**（结构/设计）、**dw-dev**（ETL/查询）。

**迭代**：修正后按**同一阶段**重审；可用 **verify-fix** 收敛 Blocker（须满足 §3.1 前置）。达到迭代上限按 **dw-canonical**「建模—审查循环」暴露风险。

## 审查后提示

- **阶段一 0 Blocker**：可进入 **dw-dev**；若后续有 ETL/查询，**须**再跑 **阶段二**（**§5.1**，第一次须 **full**）。  
- **阶段二 0 Blocker**（**full** 或 **verify-fix** 终态）：**门禁满足**（有脚本场景），可进入 **dw-test**（另见 **§5.2**）。  
- **纯 DDL、阶段一 0 Blocker**：**门禁满足**，可进入 **dw-test**（**§5.2**）。  
- **Blocker > 0**：按失败项归属回到 **dw-model** 或 **dw-dev**；**不得**为满足测试门禁而虚报通过。

## 审查清单

详见 [checklist-modeling.md](../../templates/checklist-modeling.md)（勾选时仍以 **dw-review-rules.md** 为准，并注意当前阶段与模式）。
