---
name: dw-dev
description: |
  数仓开发技能（ETL 与加速层查询）。触发词：写 ETL/加工 SQL/INSERT OVERWRITE/调度脚本/加速层/Hologres/SR/查询.sql。
  产物：docs/{需求}/src/{表名}_etl.sql + src/查询.sql。
  须基于数仓设计与已落地 DDL。
version: "0.1.3"
last_updated: 2026-04-22
---

# 数仓开发（步骤索引）

## 前置校验
必须存在：`需求分析报告.md`、`数仓设计.md`、`src/*_DDL.sql`（至少1个）。

## Step 1: ETL 脚本

编写前须通读 `数仓设计.md` 以下章节：
- 业务背景（三）、分析维度与展现属性（三）
- 业务粒度 Grain（四）：主键须严格遵循 Grain
- 指标口径与全局过滤（五）：全局过滤条件、指标计算公式、落标表字段
- 业务过程（六）、历史数据（七）、STTM 矩阵（八）、存量资产核验（九）、关联条件传递（十二）

按 STTM 与分层红线编写 `src/{表名}_etl.sql`；存量表遵循 ALTER 兼容约定。
**前端计算指标**（转化率/环比等）：不写入 ETL，仅标注「前端计算」。

## Step 2: 加速层与查询

设计文档已约定同步方案时落地 `src/查询.sql`；MC→HOLO 外表；Hive→SR 抽数。

## 约束
- 禁止擅自改写 DDL 所表达的结构与口径（须回 dw-model）
- 禁止写入 DDL（CREATE/ALTER），DDL 归 dw-model
- 禁止在 ETL 中实现前端计算派生指标
- 禁止生成 SELECT-only ETL（须有数据写入语句）
