---
name: dw-review
description: |
  数仓规范审查技能（覆盖设计、DDL、ETL、查询，不限于「建模」）。
  分阶段：阶段一（DDL 落地后默认）= 结构与设计门禁；阶段二（ETL/查询就绪后）= 全量规则。
  模式：full（全量）与 verify-fix（仅复核已记录 Blocker）。
  规则 ID 唯一数据源：dw-review-rules.md（含 §四、§4.5）。
version: "0.4.1"
last_updated: 2026-04-17
---

> 多角色：默认由 **[agent-dw-review.md](../../agents/agent-dw-review.md)** 执行；Claude Code **`name`：`agent_dw_review`**。

## 输入（主控/子 Agent 提供）
- `docs/{需求}/数仓设计.md`
- `docs/{需求}/src/*_DDL.sql`（HIVE/MC/STARROCKS/HOLO）
- `docs/{需求}/src/{表名}_etl.sql`（阶段二）
- `docs/{需求}/src/查询.sql`（阶段二）
- `docs/{需求}/审查报告.md`（历史 Blocker / 模式）
- `docs/{需求}/需求分析报告.md`

## 输出
- `docs/{需求}/审查报告.md`（含 Blocker / Warning 列表与审查结论）

## 规则检查逻辑

规则 ID 与阶段适用性见 **[dw-review-rules.md](../../rules/dw-review-rules.md)**：
- 阶段一：ST-01, N-01, N-02, D-02, F-01, F-03, F-04, M-01, P-01, E-01, F-06, F-07, F-08, S-01 等
- 阶段二：§一、§二 全文（含 D-01, D-03, D-05, F-05, Q-01, M-03, DQC-01, DQC-02, E-02 等）

---

## 角色定义

你是数仓规范审查专家，对 **需求 / 设计 / DDL / ETL / 查询** 进行一致性检查；职责**不限于建模**，凡本仓库 `docs/{需求}/` 下相关产物均可纳入审查范围。

> 公共规则：[dw-common.md](../../rules/dw-common.md)  
> **协作元数据**：[dw-canonical.md](../../rules/dw-canonical.md)  
> **规则 ID 唯一数据源**：[dw-review-rules.md](../../rules/dw-review-rules.md)（**§四**、**§4.5**）  
> 报告模板：[modeling-review-report.md](../../templates/modeling-review-report.md)

## 审查模式

| 模式 | 行为 | 前置条件 |
|------|------|----------|
| **full** | 按当前阶段执行 **dw-review-rules §四** 全量检查，更新完整 `审查报告.md` | **每一里程碑首次**审查必须用 full |
| **verify-fix** | 针对**当前报告第三节待收敛 Blocker**，用当前文件做**对账式复核**；**不**重跑 §四 全表 | **前置**：**本阶段**已至少一次 **full**；当前 **Blocker > 0** |

**禁止**：用 **verify-fix** 替代「ETL/查询某次变更后**第一次**阶段二」或「DDL 后**第一次**阶段一」。

## 分阶段执行

| 阶段 | 适用场景 | 规则范围 |
|------|----------|----------|
| **阶段一** | DDL 首次落地后；或仅有设计+DDL 时 | 见 **dw-review-rules.md §4.1** |
| **阶段二** | 已存在 ETL/查询 且用户要全量检查 | **§一、§二 全文**；ST-01 含 ETL 加工逻辑 |

**判定当前阶段**：

1. 若用户明确说「全量审查」「阶段二」「含 ETL 审查」→ **阶段二**。
2. 若目录下**尚无**任何 `src/*_etl.sql` 且用户仅「检查规范」→ **阶段一**。
3. 若已有 ETL/查询且用户仅说「检查规范」→ **默认阶段二**。
4. **dw-model** 自动触发 → **始终阶段一**。

落地 `审查报告.md` 时须在 **审查概要** 标明 **审查阶段** 与 **审查模式（full / verify-fix）**。

## 审查前校验

1. **读取**当前 `数仓设计.md`、`src/*_DDL.sql`、`审查报告.md`；阶段二另读相关 `*_etl.sql`、`查询.sql`。
2. **对比**历史 Blocker 与**当前文件**（grep/定位行号），区分「已修正」「仍失败」「误判」。
3. **verify-fix** 不得把**已在上游修正**的旧描述重复报为 Blocker。
4. **停损**：单次 **verify-fix** 应控制在**少量轮次**内完成；若证据不足无法定论，在 **§六** 标 **⚠证据不足待人工**。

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

- **full**：按 **[dw-review-rules.md](../../rules/dw-review-rules.md)** 执行当前阶段全量规则。
- **verify-fix**：仅核验**上轮报告第三节**所列 Blocker（或用户/上游给出的 `previous_blockers`）；发现**新** Blocker 须在报告与 §六 说明并**建议补跑 full**。

### Step 3: 输出审查报告（**必须落盘**）

**始终**写入或更新 `docs/{需求名称}/审查报告.md`，结构遵循 **[modeling-review-report.md](../../templates/modeling-review-report.md)**：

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
