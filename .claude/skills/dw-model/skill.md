---
name: dw-model
description: |
  数仓建模技能（设计与 DDL）。触发词示例：建表、建模、设计 DWD/DWS/DIM/DM、输出 DDL、分层与 STTM、物理主键、血缘/表结构。
  负责 Step 0–4：准入与资产、验表/ODS、分层与 PK、数仓设计与 STTM、落地分环境 DDL（不含 ETL）。
  产出：HIVE_DDL.sql / MC_DDL.sql / STARROCKS_DDL.sql / HOLO_DDL.sql（含 Hologres 内部表+外表）。
  审查：DDL 首次落地后触发 dw-review（阶段一，见 dw-review-rules §四）。
  前置：已落地 docs/{需求}/需求分析报告.md；准入见 dw-workflow「流程政策 §1」。
  后续：ETL/加速层/查询 → dw-dev；测试报告 → dw-test。
version: "0.2.1"
last_updated: 2026-04-17
---

> 多角色：默认由 **[agent-dw-model.md](../../agents/agent-dw-model.md)** 执行；Claude Code 子代理 **`name`：`agent_dw_model`**（`Agent(...)` 须与此一致，勿用 `dw-model`）。

# 数据仓库建模（设计与 DDL）

> [dw-common.md](../../rules/dw-common.md) · [dw-canonical.md](../../rules/dw-canonical.md)（产物路径、**建模—审查循环**）  
> [dw-workflow.md](../../rules/dw-workflow.md)「流程政策」 · [dw-review-rules.md](../../rules/dw-review-rules.md)  
> 设计模板：[modeling-report.md](../../templates/modeling-report.md) · DDL 头（按环境选用）：Hive=[hive-ddl-header.md](../../templates/hive-ddl-header.md) · MC=[mc-ddl-header.md](../../templates/mc-ddl-header.md) · StarRocks=[starrocks-ddl-header.md](../../templates/starrocks-ddl-header.md) · Hologres=[holo-ddl-header.md](../../templates/holo-ddl-header.md)

## 核心准则：产物先行（禁止确认后再首次写入）

1. 不问「是否生成设计/DDL」；准入满足后先写入 `数仓设计.md` 与四个 DDL 文件。**不写** `*_etl.sql`（归 **dw-dev**）。  
2. 资产缺口、冲突用文档与 SQL 注释/`TODO` 标明，**不得**空等口头确认（流程政策 §2）。  
3. 落地后请用户**审阅**；DDL 文件首次落地后**立即**触发 **`dw-review`（阶段一）**。

### Step 0: 准入与数据资产

读 `需求分析报告.md`，按**流程政策 §1** 判定完整/草案/拒绝；**拒绝**则不落建模产物。

已准入：按 Grain、Mapping、**第十章**校验资产；缺口写入 `数仓设计.md`，仍同步产出设计与 DDL。存量目标表 → **ALTER**；重名冲突 → 文档标注 + 仍可草案 DDL；新建 → **CREATE**。无数仓表时优先第十章 DDL，否则列缺口并请用户补充。

### Step 1: 验表

有 ODS/业务表结构则校验；**不等待确认**即进入 2→3→4；不满足处记入设计文档缺口。

### Step 1b: ODS DDL

无数仓表时按第十章或用户 DDL 写 ODS，**直接写入**对应 DDL 文件（HIVE_DDL.sql / MC_DDL.sql），禁止写入前等待确认。

### Step 2: 分层与物理键

ODS/DIM/DWD/DWS/DM/加速层（StarRocks/Hologres）；
- StarRocks → 物理表（加速层，无外表后缀）
- Hologres → 内部物理表 + Foreign Table `_outer`（均需生成）
DWD/DWS/DM 须显式 **PK** 且与 Grain 一致（见需求报告）。

#### 维度合并原则（强制）

**触发条件**：多个 DWS/DM 表满足以下**全部条件**时，**必须合并为一个表**：
1. 粒度(Grain)相同（如都是"用户+日期"）
2. 维度外键集合相同（相同的外键组合）
3. 仅指标列不同

**合并规则**：
- 表名：按主题域取综合命名（如 `dws_mkt_trade_d`）
- 指标列：将所有指标合并到同一张表
- 禁止：为每个业务过程单独拆分维度相同的表

**例外**：仅当维度集合不同时，才拆分独立表。

### Step 3: 数仓设计与 STTM

产物路径见 **[dw-canonical.md](../../rules/dw-canonical.md)「产物目录」**。`数仓设计.md` 须含 STTM、同步方案、**Schedule**（Upstream/Frequency/Priority）、DQC 建议（见 dw-common）。

**关联条件传递**：`需求分析报告.md` 第五章「关联条件」须原样写入 `数仓设计.md` 第十二章「关联条件传递」，**不得遗漏或擅自修改**任一 JOIN。

### Step 4: DDL（仅建表/变更）

- **分环境维护 DDL 文件**：
  - `src/HIVE_DDL.sql` → ODS/DWD/DWS/DM（Hive/Lakehouse）
  - `src/MC_DDL.sql` → ODS/DWD/DWS/DM（MaxCompute/ODPS）
  - `src/STARROCKS_DDL.sql` → StarRocks 物理表（加速层）
  - `src/HOLO_DDL.sql` → Hologres 内部物理表 + Foreign Table `_outer`（加速层）
- `CREATE` / `ALTER ... ADD COLUMNS`、分区与注释；库名 `${db_*}`，与 STTM/Grain 一致。  
- **不**在本技能写入 `src/{表名}_etl.sql` 或 `src/查询.sql`（归 **dw-dev**）。  
- 落地后自动 **`dw-review`（阶段一）**。

## 落地后提示（摘要）

提示用户审阅 `数仓设计.md` 及四个 DDL 文件（`HIVE_DDL.sql`/`MC_DDL.sql`/`STARROCKS_DDL.sql`/`HOLO_DDL.sql`）；列出缺口/TODO；说明 **阶段一** 审查闭环；**下一步**可调用 **dw-dev** 写 ETL/查询，完成后执行 **`dw-review`（阶段二）**，再 **dw-test**。

## 需求变更

口径/维度/数据源变更须先更新 `需求分析报告.md` 再评估重跑 **dw-model**（及联动 **dw-dev**）。

## 审查与清单

自动触发 **`dw-review`（阶段一）**。Blocker 涉及 DDL/设计/STTM → 由 **dw-model** 修正；ETL 相关项多在**阶段二**判定。细则：[dw-common.md](../../rules/dw-common.md)、[checklist-modeling.md](../../templates/checklist-modeling.md)。

## SQL 纪律（摘要）

`part_ymd`；比率 `NULLIF`；关键字风格一致、四空格缩进。完整约定见 dw-common。
