---
name: dw-review
description: |
  数仓规范审查技能（覆盖设计/DDL/ETL/查询）。分阶段：DDL设计审查（结构与设计门禁）/ ETL查询审查（全量规则）。
  模式：full（全量）/ verify-fix（仅复核已记录 Blocker）。
  产物：docs/{需求}/审查报告.md。
version: "0.4.2"
last_updated: 2026-04-22
---

# 数仓规范审查（步骤索引）

## 审查阶段判定
1. 用户说「全量审查」「ETL查询审查」→ **ETL查询审查**
2. 尚无 `*_etl.sql` 且用户仅「检查规范」→ **DDL设计审查**
3. 已有 ETL/查询且用户仅说「检查规范」→ **ETL查询审查**
4. 仅有 DDL 且无 ETL/查询 → **DDL设计审查**

## 审查步骤

### Step 1: 收集文件
- 需求分析报告.md
- 数仓设计.md
- src/*_DDL.sql
- src/{表名}_etl.sql（ETL查询审查）
- src/查询.sql（ETL查询审查）
- 审查报告.md

### Step 2: 选择模式
- **full**：按 [dw-review-rules.md §3.1/§3.2](../../rules/dw-review-rules.md) 执行全量规则
- **verify-fix**：仅核验上轮第三节 Blocker；发现新 Blocker 须建议补跑 full

### Step 3: 输出报告（必须落盘）
写入 `docs/{需求}/审查报告.md`，结构遵循 [modeling-review-report.md](../../templates/modeling-review-report.md)：
- full：完整各节 + 审查模式
- verify-fix：更新概要/第三节 + §六最小附页 + 审查模式

### Step 4: AI 自查闭环
Blocker > 0 时，须将失败项转化为对数仓设计/DDL/ETL 的可执行修改指令；修正责任：dw-model（结构）/ dw-dev（ETL）。

## 约束
- 禁止用 verify-fix 替代首次 full
- 审查报告须标明审查阶段与模式
