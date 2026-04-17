# 数仓设计

> 协作索引：`.claude/rules/dw-canonical.md`（下文「版本」为模板修订号，与技能 `version` 无关）

> version: 0.2.0
> last_updated: 2026-04-17

## 一、分层架构

| 层次 | 表名 | 说明 |
|------|------|------|
| ODS | ods_[系统]_[表名] | 贴源层 |
| DIM | dim_[域]_[维度] | 维度层 |
| DWD | dwd_[域]_[主题]_[过程] | 明细层 |
| DWS | dws_[域]_[主题]_[周期] | 汇总层（可选） |
| DM | dm_[域]_[主题]_[指标]_[周期] | 应用层 |
| STARROCKS | dws_/dm_xxx | StarRocks 物理表，用于BI和报表查询 |
| HOLOGRES | dws_/dm_xxx（含 _outer 外表） | Hologres 内部物理表 + Foreign Table，用于BI和报表查询 |

> **加速层说明**：StarRocks 建物理表（无外表后缀）；Hologres 建内部物理表 + Foreign Table（须加 `_outer` 后缀）。两者均只同步 DWS/DM 层数据，禁止建设原始表。

## 二、STTM 矩阵 (Source-to-Target Mapping)

| 目标表 | 目标字段 | 类型 | 主键 | 来源表 | 来源字段 | 计算逻辑/加工规则 |
|-------|---------|-----|-----|-------|---------|------------------|
| dwd_xxx | user_id | STRING | 是 | ods_xxx | user_id | 直接映射 |
| dm_xxx | sales_amt | DECIMAL | 否 | dwd_xxx | pay_amt | SUM(pay_amt) |

## 三、表结构说明

### 3.1 目标表概览

| 表名 | 层级 | 业务主键 (PK) | 说明 |
|------|-----|--------------|------|
| dwd_xxx | DWD | user_id | 描述 |

### 3.2 详细字段说明 (示例)

#### dm_xxx（指标表）

| 字段序号 | 字段名称 | 字段类型 | 主键 | 字段说明 |
|---------|---------|---------|-----|----------|
| 1 | stat_dt | STRING | 是 | 统计日期 |
| 2 | user_id | STRING | 是 | 用户ID |
| 3 | sales_amt | DECIMAL(19,4) | 否 | 销售金额 |
| 4 | etl_update_time | DATETIME | 否 | ETL更新时间 |

## 四、物理同步方案

| 链路类型 | 方案 | 具体实现说明 |
|---------|------|-------------|
| MC -> HOLOGRES | 外表映射 | 创建 Foreign Table（命名加 `_outer` 后缀）；内部物理表同步数据 |
| Hive -> STARROCKS | 数据抽数 | 使用 DataWorks/SeaTunnel 同步任务，创建物理表 |
| MC/Hive -> HIVE | 建表 | 使用 HIVE_DDL.sql 建表 |
| MC/Hive -> MaxCompute | 建表 | 使用 MC_DDL.sql 建表 |

## 五、DDL 产出文件

| 文件 | 目标环境 | 说明 |
|------|---------|------|
| HIVE_DDL.sql | Hive/Lakehouse | ODS/DWD/DWS/DM 建表语句 |
| MC_DDL.sql | MaxCompute/ODPS | ODS/DWD/DWS/DM 建表语句 |
| STARROCKS_DDL.sql | StarRocks | 加速层物理表建表语句 |
| HOLO_DDL.sql | Hologres | 加速层内部物理表 + Foreign Table 建表语句 |

## 六、调度配置

| 表名 | 更新频率 | 分区字段 | 依赖表 |
|------|---------|---------|--------|
| dm_xxx | 日更 | part_ymd | dwd_xxx |

## 七、⚠️ 建模阶段确认事项

| 确认项 | 状态 |
|-------|------|
| （无） | 已确认 |
