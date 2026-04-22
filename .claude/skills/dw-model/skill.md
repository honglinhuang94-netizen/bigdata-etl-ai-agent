---
name: dw-model
description: |
  数仓建模技能（设计与 DDL）。触发词示例：建表、建模、设计 DWD/DWS/DIM/DM、输出 DDL、分层与 STTM、物理主键、血缘/表结构。
  负责 Step 0–4：准入与资产、验表/ODS、分层与 PK、数仓设计与 STTM、落地分环境 DDL（不含 ETL）。
  产出：按业务域条件化生成 `src/*_DDL.sql`（营销/售后 → MC_DDL + HOLO_DDL；其它 → HIVE_DDL + STARROCKS_DDL，见 dw-canonical.md）。
version: "0.2.2"
last_updated: 2026-04-22
---

> 多角色：默认由 **[agent-dw-model.md](../../agents/agent-dw-model.md)** 执行；Claude Code 子代理 **`name`：`agent_dw_model`**（`Agent(...)` 须与此一致，勿用 `dw-model`）。

# 数据仓库建模（设计与 DDL）

## 输入（主控/子 Agent 提供）
- `docs/{需求}/需求分析报告.md`
- `docs/{需求}/需求分析审查.md`（最近一次审查须 Blocker=0 或用户草案授权，详见 [dw-workflow.md §1](../../rules/dw-workflow.md)）
- `docs/{需求}/src/*_DDL.sql`（若为存量变更）
- 用户提供的业务库 DDL 或数据字典（新表场景）

## 输出

技能执行时**自动落地**以下产物（路径约定见 [dw-canonical.md](../../rules/dw-canonical.md)「产物目录」）：

| 产物 | 路径 | 条件 |
|------|------|------|
| 数仓设计 | `docs/{需求}/数仓设计.md` | 必生成 |
| MC_DDL | `docs/{需求}/src/MC_DDL.sql` | 营销（mkt）/ 售后（cc）业务域 |
| HOLO_DDL | `docs/{需求}/src/HOLO_DDL.sql` | 营销（mkt）/ 售后（cc）业务域（含 Hologres 内部表 + Foreign Table `_outer`） |
| HIVE_DDL | `docs/{需求}/src/HIVE_DDL.sql` | 其它业务域（财务、供应链等） |
| STARROCKS_DDL | `docs/{需求}/src/STARROCKS_DDL.sql` | 其它业务域 |

**自动落地规则**：准入满足后立即写入，不询问"是否输出"。每个需求按业务域**只生成 2 个 DDL 文件**。

## 约束

- **禁止**：写入 `src/{表名}_etl.sql` 或 `src/查询.sql`（归 **dw-dev**）
- **禁止**：未经用户授权臆造字段类型与主键
- **禁止**：跳过 ODS 层直接建设下层表
- **禁止**：无条件同时生成 4 个 DDL 文件（按业务域条件化）

---

## 核心准则：产物先行

1. 不问「是否生成设计/DDL」；准入满足后先写入 `数仓设计.md` 与条件对应的 DDL 文件。
2. 资产缺口、冲突用文档与 SQL 注释/`TODO` 标明，**不得**空等口头确认。
3. 落地后请用户**审阅**。

### Step 0: 准入与数据资产

读 `需求分析报告.md` 与 `需求分析审查.md`，按 **[dw-workflow.md §1 准入条件](../../rules/dw-workflow.md)** 判定 **完整准入 / 草案准入 / 拒绝**；**拒绝**则不落建模产物。

已准入：按 Grain、Mapping、**第十章**校验资产；缺口写入 `数仓设计.md`，仍同步产出设计与 DDL。存量目标表 → **ALTER**；重名冲突 → 文档标注 + 仍可草案 DDL；新建 → **CREATE**。无数仓表时优先第十章 DDL，否则列缺口并请用户补充。

### Step 1: 验表

有 ODS/业务表结构则校验；**不等待确认**即进入 2→3→4；不满足处记入设计文档缺口。

### Step 1b: ODS DDL

无数仓表时按第十章或用户 DDL 写 ODS，**直接写入**对应 DDL 文件（按业务域选 MC_DDL.sql 或 HIVE_DDL.sql），禁止写入前等待确认。

### Step 2: 分层与物理键

ODS/DIM/DWD/DWS/DM/加速层；加速层归属按 [dw-canonical.md](../../rules/dw-canonical.md)「业务域与默认数据源」决定：
- StarRocks → 物理表（加速层，无外表后缀）
- Hologres → 内部物理表 + Foreign Table `_outer`（均需生成）

DWD/DWS/DM 须显式 **PK** 且与 Grain 一致（见需求报告）。

#### 维度合并原则（强制）

多个 DWS/DM 表满足以下**全部条件**时，**必须合并为一个表**：
1. 粒度(Grain)相同
2. 维度外键集合相同
3. 仅指标列不同

合并规则：表名按主题域取综合命名；指标列全部合并；禁止为每个业务过程单独拆分维度相同的表。仅当维度集合不同时才拆分独立表。

### Step 3: 数仓设计与 STTM

产物路径见 **[dw-canonical.md](../../rules/dw-canonical.md)「产物目录」**。`数仓设计.md` 须含 STTM、同步方案、**Schedule**（Upstream/Frequency/Priority）、DQC 建议（见 [dw-common.md](../../rules/dw-common.md)）。

**关联条件传递**：`需求分析报告.md` 第五章「关联条件」须原样写入 `数仓设计.md` 第十二章「关联条件传递」，**不得遗漏或擅自修改**任一 JOIN。

### Step 4: DDL（仅建表/变更）

**业务域 → 数据源/加速层映射**：详见 [dw-canonical.md](../../rules/dw-canonical.md)「业务域与默认数据源」。

**分环境维护 DDL 文件**（按业务域条件化）：
- 营销（mkt）/售后（cc） → 生成 `src/MC_DDL.sql` + `src/HOLO_DDL.sql`
- 其它业务域（财务、供应链等） → 生成 `src/HIVE_DDL.sql` + `src/STARROCKS_DDL.sql`

`CREATE` / `ALTER ... ADD COLUMNS`、分区与注释；库名 `${db_*}`，与 STTM/Grain 一致。

## 需求变更

口径/维度/数据源变更须先更新 `需求分析报告.md` 再评估重跑 **dw-model**（及联动 **dw-dev**）。

## SQL 纪律（摘要）

完整约定见 [dw-common.md](../../rules/dw-common.md)；关键词：`part_ymd`；比率 `NULLIF`；关键字风格一致、四空格缩进。
