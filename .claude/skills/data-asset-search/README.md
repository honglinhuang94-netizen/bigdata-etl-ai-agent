# 数据资产搜索技能

精确表名查找工具，支持在 HIVE、ODPS 数据源中搜索表资产。

> **注意**：Hologres/StarRocks 为加速层，不作为数据源搜索范围。加速层直接使用 DM/DWS 表进行查询。

## 功能特性

- **精确查表**：通过完整表名精确查找（必须指定数据源）
- **多数据源**：支持 Hive、ODPS
- **批量查询**：支持逗号分隔批量查表
- **完整字段**：返回字段名、类型、注释、是否分区

## 快速开始

### 配置数据库

1. 安装依赖：`pip install -r requirements.txt`（含 `python-dotenv`，用于读取本目录 `.env`）。
2. 复制 `.env.example` 为同目录下 `.env`，填写 `DB_HOST`、`DB_PORT`、`DB_USER`、`DB_PASSWORD`、`DB_NAME`、`DB_CHARSET`。
3. 若未安装 `python-dotenv`，可在 shell 中直接导出上述同名环境变量。

**不要将 `.env` 提交到版本库。**

### 执行搜索

```bash
# 精确查表（必须指定数据源）
python .claude/skills/data-asset-search/scripts/query_asset.py --table-name "ods_dcr_activity" --source hive

# 批量查表（必须指定数据源）
python .claude/skills/data-asset-search/scripts/query_asset.py --table-name "表1,表2,表3" --source hive

# 指定数据源
python .claude/skills/data-asset-search/scripts/query_asset.py --table-name "ods_dcr_activity" --source hive
python .claude/skills/data-asset-search/scripts/query_asset.py --table-name "ods_dcr_activity" --source odps

# 表格格式输出
python .claude/skills/data-asset-search/scripts/query_asset.py --table-name "ods_dcr_activity" --source hive --format table
```

## CLI 参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--table-name`, `-t` | 精确表名搜索（支持批量，逗号分隔） | 必填 |
| `--source`, `-s` | 数据源类型（按业务领域自动选择：营销/售后→odps，其它→hive） | 按业务领域自动选择 |
| `--limit`, `-l` | 返回结果数量 | `10` |
| `--format`, `-f` | 输出格式 (`json`/`table`) | `json` |

## 数据源

| 数据源 | 说明 | CLI 值 |
|--------|------|--------|
| Hive | Hive 数据仓库 | `hive` |
| ODPS | 阿里云 ODPS（MaxCompute） | `odps` |

> **加速层**：Hologres/StarRocks 为加速层，不在本技能搜索范围内。加速层直接使用 DM/DWS 表进行前端查询。

## 输出示例

### JSON格式（默认）

```json
{
  "total": 1,
  "sources": ["hive"],
  "tables": [
    {
      "source": "hive",
      "qualified_name": "ods.ods_dcr_activity",
      "table_name": "ods_dcr_activity",
      "description": "活动表",
      "owner": "user",
      "table_type": "MANAGED_TABLE",
      "db_name": "ods",
      "is_partitioned": true,
      "columns": [
        {"name": "stat_date", "type": "STRING", "comment": "统计日期", "is_partition": false},
        {"name": "store_code", "type": "STRING", "comment": "门店编码", "is_partition": true}
      ],
      "table_rows": 15234,
      "data_size_mb": 125.68
    }
  ]
}
```

### 表格格式

```
====================================================================================================
数据资产搜索结果 (共 1 条, 来源: hive)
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

    字段列表 (2 个):
    ------------------------------------------------------------------------------------------
    序号 字段名                        类型                 注释                           分区
    ------------------------------------------------------------------------------------------
    1    stat_date                   STRING              统计日期                       否
    2    store_code                  STRING              门店编码                       是

====================================================================================================
```

