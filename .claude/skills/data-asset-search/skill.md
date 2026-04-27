---
name: data-asset-search
description: |
  数据资产搜索技能。在数据治理库中搜索 HIVE/ODPS 表资产。
  触发词：找表/搜索表/查看表结构/表xxx的结构。
  营销/售后默认查ODPS，其它领域默认查HIVE。加速层（HOLO/SR）不在搜索范围。
version: "0.1.2"
last_updated: 2026-04-10
---

# 数据资产搜索（步骤索引）

## 核心规则
1. 营销/售后领域 → ODPS；其它领域 → HIVE
2. 仅支持精确匹配（须指定完整表名）
3. 加速层（HOLO/SR）不纳入搜索

## 使用方式

```bash
# 单表/批量查询
python ../data-asset-search/scripts/query_asset.py --table-name "表名" --source [hive|odps]
python ../data-asset-search/scripts/query_asset.py --table-name "表1,表2,表3" --source [hive|odps]
```

## CLI 参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `-t`, `--table-name` | 精确表名（支持批量逗号分隔） | 必填 |
| `-s`, `--source` | 数据源类型（按业务领域自动选择） | 营销/售后→odps，其它→hive |
| `-l`, `--limit` | 返回结果数量 | 10 |
| `-f`, `--format` | 输出格式（json/table） | json |
