# 数仓设计

> 协作索引：`.claude/rules/dw-canonical.md`（下文「版本」为模板修订号，与技能 `version` 无关）

> version: 0.1.3
> last_updated: 2026-04-12

## 一、分层架构

| 层次 | 表名 | 说明 |
|------|------|------|
| ODS | ods_[系统]_[表名] | 贴源层 |
| DIM | dim_[域]_[维度] | 维度层 |
| DWD | dwd_[域]_[主题]_[过程] | 明细层 |
| DWS | dws_[域]_[主题]_[周期] | 汇总层（可选） |
| DM | dm_[域]_[主题]_[指标]_[周期] | 应用层 |
| HOLOGRES/StarRocks | 直接使用DM/DWS表 | 加速层，用于BI和报表查询 |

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
| MC -> HOLO | 外表映射 | 创建 Foreign Table `ods_xxx_foreign` |
| Hive -> SR | 数据抽数 | 使用 DataWorks/SeaTunnel 同步任务 |

## 五、调度配置

| 表名 | 更新频率 | 分区字段 | 依赖表 |
|------|---------|---------|--------|
| dm_xxx | 日更 | part_ymd | dwd_xxx |

## 六、⚠️ 建模阶段确认事项

| 确认项 | 状态 |
|-------|------|
| （无） | 已确认 |
