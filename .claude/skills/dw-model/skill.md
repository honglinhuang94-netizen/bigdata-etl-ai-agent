---
name: dw-model
description: |
  数仓建模技能（设计与 DDL）。触发词：建表/建模/设计 DWD/DWS/DIM/DM/输出 DDL/分层与 STTM。
  负责 Step 0–4：准入/验表/分层与 PK/数仓设计与 STTM/落地分环境 DDL。
  产物（按业务域条件化）：营销/售后 → MC_DDL+HOLO_DDL；其它 → HIVE_DDL+STARROCKS_DDL。
version: "0.2.2"
last_updated: 2026-04-22
---

# 数仓建模（步骤索引）

## 建模步骤

### Step 0: 准入与数据资产
按 [dw-workflow.md §1](../../rules/dw-workflow.md) 判定：完整准入/草案准入/拒绝。
- 存量目标表 → ALTER；重名冲突 → 文档标注+草案DDL；新建 → CREATE
- 无数仓表时优先第十章 DDL，否则列缺口

### Step 1: 验表
有 ODS/业务表结构则校验；不等待确认即进入 2→3→4。

### Step 1b: ODS DDL
无数仓表时按第十章写 ODS，直接写入对应 DDL 文件，禁止写入前等待确认。

### Step 2: 分层与物理键
- ODS/DIM/DWD/DWS/DM/加速层
- 加速层归属：StarRocks → 物理表（无后缀）；Hologres → 内部表+Foreign Table `_outer`
- DWD/DWS/DM 须显式 PK 且与 Grain 一致

**维度合并原则**：多 DWS/DM 表粒度相同、维度外键相同、仅指标不同 → 必须合并为一个表。

### Step 3: 数仓设计与 STTM
产物路径见 [dw-canonical.md](../../rules/dw-canonical.md)「产物目录」。
须含：STTM、同步方案、Schedule（Upstream/Frequency/Priority）、DQC 建议。
**关联条件传递**：`需求分析报告.md` 第五章须原样写入第十二章，不得遗漏或修改。

### Step 4: DDL（仅建表/变更）
- 营销/售后 → `src/MC_DDL.sql` + `src/HOLO_DDL.sql`
- 其它业务域 → `src/HIVE_DDL.sql` + `src/STARROCKS_DDL.sql`
- `CREATE`/`ALTER ... ADD COLUMNS`、分区与注释；库名 `${db_*}`，与 STTM/Grain 一致

## 约束
- 禁止写入 ETL/查询.sql（归 dw-dev）
- 禁止未经用户授权臆造字段类型与主键
- 禁止跳过 ODS 层直接建设下层表
- 禁止无条件同时生成 4 个 DDL 文件
