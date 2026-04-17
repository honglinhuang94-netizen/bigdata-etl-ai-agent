---
name: dw-dev
description: |
  数仓开发技能（ETL 与加速层查询）。触发词示例：写 ETL、加工 SQL、INSERT OVERWRITE、调度脚本、加速层、Hologres/StarRocks、查询.sql、同步抽数。
  产出 docs/{需求}/src/{表名}_etl.sql 与 src/查询.sql；依据数仓设计与已落地 DDL 实现加工与加速层访问 SQL。
  前置：须已有 数仓设计.md 与 src/ddl.sql；推荐 dw-review 阶段一 0 Blocker 后再定稿 ETL。
  门禁：脚本写入或变更后须同轮执行 dw-review（阶段二）— 流程政策 §5.1。
version: "0.1.1"
last_updated: 2026-04-12
---

> 多角色：默认由 **[agent-dw-dev.md](../../agents/agent-dw-dev.md)** 执行；Claude Code **`name`：`agent_dw_dev`**。

# 数仓开发（ETL / 加速层查询）

> [dw-common.md](../../rules/dw-common.md) · [dw-canonical.md](../../rules/dw-canonical.md) · [dw-workflow.md](../../rules/dw-workflow.md)「流程政策」

## 职责边界

| 归属 | 产物 |
|------|------|
| **dw-model** | `数仓设计.md`、`src/ddl.sql` |
| **本技能** | `src/{表名}_etl.sql`、`src/查询.sql`（及在设计文档中补充同步实现说明时与 STTM 对齐） |
| **dw-test** | `测试文档.md` |

**禁止**在本技能中擅自改写 `src/ddl.sql` 所表达的结构与口径；若须改表结构，应回到 **dw-model** 并同步 `数仓设计.md`。

## 核心准则：产物先行

1. 在前提满足时直接写入/更新 ETL 与 `查询.sql`，不以「是否开始写脚本」为空等。  
2. 与 `数仓设计.md` 中 STTM、加工规则、调度/DQC 建议一致；头部注释须含 `Upstream` / `Schedule` / `Priority`（见 dw-common）。  
3. 分区：`part_ymd = '${bizdate}'`（或项目约定变量）；禁止硬编码物理库名。  
4. **强制**：新增或变更任意 `*_etl.sql` / `查询.sql` 后，**须在本轮对话内**触发 **`dw-review`（阶段二）** 并更新 `审查报告.md`（流程政策 **§5.1**）。

## 前置校验

- **必须**：`docs/{需求}/需求分析报告.md`、`数仓设计.md`、`src/ddl.sql` 已存在。  
- **推荐**：**`dw-review` 阶段一** 在 `审查报告.md` 中无 Blocker 后再将 ETL/查询视为可联调终稿；脚本定稿后执行 **阶段二**。草案准入下可先出 ETL 草案并标注风险。

## Step 1: ETL 脚本

编写 ETL 前，**必须先通读数仓设计以下章节**，确保不遗漏逻辑：

| 章节 | 开发关注点 |
|------|-----------|
| **一、业务背景** | 理解业务场景，避免方向性偏差 |
| **三、分析维度与展现属性** | 明确核心维度，ETL 中须保留维度外键 |
| **四、业务粒度 (Grain)** | 主键设计须严格遵循 Grain，不得随意增减粒度 |
| **五、指标口径与全局过滤** | **必读**：全局过滤条件（如 `status='PAID'`、排除测试账号）、指标计算公式、落标表字段 |
| **六、业务过程** | 理解业务过程划分，事实表与业务过程一一对应 |
| **七、历史数据需求** | 拉链/快照等历史数据处理方式，ETL 中须正确实现 |
| **八、STTM 矩阵** | 每个目标字段的来源、计算逻辑、分区策略 |
| **九、存量资产核验结论** | 明确哪些是存量复用表，避免重复开发 |

按 STTM 与分层红线编写 `src/{表名}_etl.sql`；存量表遵循 `ALTER` 与兼容约定（dw-common）。

**重要**：STTM 矩阵中**计算层级 = 前端计算**的指标（如转化率、环比增长率、占比等派生指标），**不写入 ETL**，仅在 STTM 中标注「前端计算」，由前端/报表层自行计算。

## Step 2: 加速层与查询

**前提**：设计文档已约定同步方案。MC→HOLO 外表；Hive→SR 抽数。落地 `docs/{需求}/src/查询.sql`，维表关联 + `WITH`（与 ODPS 强约束一致）。

## 落地后提示

列出已写脚本路径；**须立即触发 `dw-review`（阶段二）**（§5.1）；阶段二 **0 Blocker** 后（§5.2）方可进入 **dw-test**。

## SQL 纪律（摘要）

完整约定见 dw-common；与 **dw-model** 共用同一套命名与分层规范。
