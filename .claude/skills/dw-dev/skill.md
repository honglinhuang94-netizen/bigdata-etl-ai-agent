---
name: dw-dev
description: |
  数仓开发技能（ETL 与加速层查询）。触发词示例：写 ETL、加工 SQL、INSERT OVERWRITE、调度脚本、加速层、Hologres/StarRocks、查询.sql、同步抽数。
  产出 docs/{需求}/src/{表名}_etl.sql 与 src/查询.sql；依据数仓设计与已落地 DDL 实现加工与加速层访问 SQL。
version: "0.1.3"
last_updated: 2026-04-22
---

> 多角色：默认由 **[agent-dw-dev.md](../../agents/agent-dw-dev.md)** 执行；Claude Code **`name`：`agent_dw_dev`**。

# 数仓开发（ETL / 加速层查询）

## 输入（主控/子 Agent 提供）
- `docs/{需求}/数仓设计.md`
- `docs/{需求}/src/*_DDL.sql`（按业务域条件化生成，见 [dw-canonical.md](../../rules/dw-canonical.md)）
- `docs/{需求}/需求分析报告.md`

## 输出

技能执行时**自动落地**以下产物：

| 产物 | 路径 | 说明 |
|------|------|------|
| ETL | `docs/{需求}/src/{表名}_etl.sql` | 必须包含 INSERT_OVERWRITE/INSERT_INTO/MERGE INTO 等写入语句 |
| 查询 | `docs/{需求}/src/查询.sql` | 加速层查询 |

**自动落地规则**：前提满足后立即写入，不询问"是否输出"。

## 约束

- **禁止**：擅自改写 `src/*_DDL.sql` 所表达的结构与口径；若须改表结构，应回到 **dw-model** 并同步 `数仓设计.md`
- **禁止**：写入 DDL（CREATE TABLE / ALTER TABLE），DDL 归 **dw-model**
- **禁止**：在 ETL 中实现计算层级为「前端计算」的派生指标
- **禁止**：生成只有 SELECT 查询而没有数据写入语句的 ETL（SELECT-only 仅用于逻辑验证，不算完整产出）

---

## 核心准则：产物先行

1. 在前提满足时直接写入/更新 ETL 与 `查询.sql`，不以「是否开始写脚本」为空等。
2. 与 `数仓设计.md` 中 STTM、加工规则、调度/DQC 建议一致；头部注释须含 `Upstream` / `Schedule` / `Priority`（见 [dw-common.md](../../rules/dw-common.md)）。
3. 分区：`part_ymd = '${bizdate}'`（或项目约定变量）；禁止硬编码物理库名。

## 前置校验

- **必须**：`docs/{需求}/需求分析报告.md`、`数仓设计.md`、`src/*_DDL.sql`（至少 1 个）已存在。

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
| **十二、关联条件传递** | **必读**：完整实现所有 JOIN，不得遗漏或擅自修改关联条件 |

按 STTM 与分层红线编写 `src/{表名}_etl.sql`；存量表遵循 `ALTER` 与兼容约定（见 [dw-common.md](../../rules/dw-common.md)）。

**重要**：STTM 矩阵中**计算层级 = 前端计算**的指标（如转化率、环比增长率、占比等派生指标），**不写入 ETL**，仅在 STTM 中标注「前端计算」，由前端/报表层自行计算。

## Step 2: 加速层与查询

**前提**：设计文档已约定同步方案。MC→HOLO 外表；Hive→SR 抽数。落地 `docs/{需求}/src/查询.sql`，维表关联 + `WITH`（与 ODPS 强约束一致）。

## 落地后提示

列出已写脚本路径。

## SQL 纪律（摘要）

完整约定见 [dw-common.md](../../rules/dw-common.md)；与 **dw-model** 共用同一套命名与分层规范。
