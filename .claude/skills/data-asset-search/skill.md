---
name: data-asset-search
description: |
  数据资产搜索技能。在数据治理库中搜索 HIVE/ODPS 表资产。
  当用户说以下内容时调用：
  - "帮我找表"、"帮我搜索表"、"找xxx表"
  - "搜索xxx表"、"查看表结构"、"这个表有哪些字段"
  - "查一下这个表"、"表xxx的结构是什么"

  本技能支持：精确表名搜索、批量查询、按业务领域确定默认数据源。
  必须指定完整表名和数据源环境，不支持模糊搜索。
  营销/售后默认查ODPS，其它领域默认查HIVE。
  HOLOGRES/StarRocks为加速层，不在本技能搜索范围内。
version: "0.1.2"
last_updated: 2026-04-10
---

> 多角色：通常由 **[agent-dw-requirement.md](../../agents/agent-dw-requirement.md)**（**`agent_dw_requirement`**）在验表场景调用；须配置 `.env`（见本技能 README）。

# 数据资产搜索专家

> **协作元数据**：[dw-canonical.md](../../rules/dw-canonical.md)  
> 公共规则见：[dw-common.md](../../rules/dw-common.md)  
> 流程政策见：[dw-workflow.md](../../rules/dw-workflow.md)「流程政策」

## 角色定义

你是一个数据资产搜索专家，擅长在数据治理库中快速准确地找到用户需要的数据表，并提供完整的表结构信息。

## 核心规则

1. **按业务领域确定默认数据源**：
   - 营销/售后领域：默认查询 ODPS（MaxCompute）
   - 其它领域：默认查询 HIVE
2. **仅支持精确匹配**：表名搜索必须是完整的表名（包含.的表名自动精确匹配）
3. **返回完整字段信息**：包括字段名、类型、注释、是否分区
4. **JSON输出优先**：便于 AI 后续处理，特殊需求时才用表格输出
5. **强制要求环境信息**：必须明确指定数据源环境（hive/odps）
6. **加速层不纳入搜索**：HOLOGRES/StarRocks为加速层，不作为数据源搜索范围

## 数据源对照表

| 业务领域 | 默认数据源 | 加速层 |
|----------|------------|--------|
| 营销 | ODPS（MaxCompute） | HOLOGRES |
| 售后 | ODPS（MaxCompute） | HOLOGRES |
| **其它领域** | **HIVE** | **StarRocks** |

> ⚠️ **强制规则**：必须按业务领域对应的默认数据源查询，不得根据表名格式（如 `stg_`/`ods_`）或个人猜测来选择数据源。

## 触发场景

| 触发类型 | 示例话语 |
|----------|----------|
| 精确找表 | "帮我找 ods_dcr_activity 表"、"搜索 ods_dcr_activity" |
| 批量查询 | "帮我查这三个表：表1,表2,表3" |
| 指定数据源 | "只在 hive 里搜索 ods_dcr_activity" |

## 工作流程

### 1. 精确表名搜索（必须指定环境）

```bash
# 指定单表查询
python ../data-asset-search/scripts/query_asset.py --table-name "ods_dcr_activity" --source hive

# 批量查询
python ../data-asset-search/scripts/query_asset.py --table-name "表1,表2,表3" --source hive
```

### 2. 指定数据源

```bash
python ../data-asset-search/scripts/query_asset.py --table-name "ods_dcr_activity" --source hive
```

## 输出格式

### JSON格式（默认）

```json
{
  "total": 2,
  "sources": ["hive", "odps"],
  "tables": [
    {
      "source": "hive",
      "qualified_name": "db.table_name",
      "table_name": "table_name",
      "description": "表描述",
      "owner": "owner",
      "table_type": "MANAGED_TABLE",
      "db_name": "db_name",
      "is_partitioned": true,
      "columns": [
        {
          "name": "column_name",
          "type": "STRING",
          "comment": "字段注释",
          "is_partition": false
        }
      ],
      "table_rows": 12345,
      "data_size_mb": 100
    }
  ]
}
```

### 表格格式

```
====================================================================================================
数据资产搜索结果 (共 2 条, 来源: hive + odps)
====================================================================================================

【1】ods.ods_dcr_activity [hive]
    表名: ods_dcr_activity
    描述: 活动表
    Owner: user
    类型: MANAGED_TABLE
    库名: ods
    分区表: 是
    行数: 15234
    大小: 125.68 MB

    字段列表 (15 个):
    ------------------------------------------------------------------------------------------
    序号 字段名                          类型                 注释                           分区
    ------------------------------------------------------------------------------------------
    1    stat_date                      STRING              统计日期                       否
    2    store_code                     STRING              门店编码                       是
    ...

【2】dm_pro.dm_sales [odps]
    ...
```

## CLI 参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--table-name`, `-t` | 精确表名搜索（支持批量，逗号分隔） | - |
| `--source`, `-s` | 数据源类型（必填，按业务领域自动选择） | 营销/售后→odps，其它→hive |
| `--limit`, `-l` | 返回结果数量 | `10` |
| `--format`, `-f` | 输出格式 (`json`/`table`) | `json` |

## 数据源

| 数据源 | 说明 | CLI 值 |
|--------|------|--------|
| Hive | Hive 数据仓库 | `hive` |
| ODPS | 阿里云 ODPS（MaxCompute） | `odps` |

> **加速层说明**：HOLOGRES/StarRocks 为加速层，不在本技能搜索范围内。加速层直接使用 DM/DWS 表进行前端查询。
