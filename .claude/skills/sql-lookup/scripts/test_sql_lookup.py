# -*- coding: utf-8 -*-
"""SQL Lookup 单元测试"""

import sys
from pathlib import Path

# 将 sql-lookup 目录加入路径
_SCRIPT_DIR = Path(__file__).parent.parent.resolve()
sys.path.insert(0, str(_SCRIPT_DIR))

import pytest
from scripts.sql_parser import parse_sql, SqlSummary
from sql_lookup import guess_layer


def test_parse_sql_extracts_source_tables():
    sql = """
-- Schedule: Daily
-- Priority: P1
SELECT order_id, customer_id, sales_amt
FROM ods_ass_saleorder a
JOIN dim_product b ON a.product_id = b.product_id
LEFT JOIN dim_store c ON a.store_id = c.store_id
"""
    result = parse_sql(sql)
    assert result.source_tables == ["ods_ass_saleorder", "dim_product", "dim_store"]
    assert result.schedule == "Daily"
    assert result.priority == "P1"


def test_parse_sql_extracts_partition_field():
    sql = "SELECT * FROM ods_xxx WHERE part_ymd = '${bizdate}'"
    result = parse_sql(sql)
    assert result.partition_field == "part_ymd"


def test_parse_sql_core_snippet():
    sql = "SELECT a FROM t1\nJOIN t2 ON x\nWHERE cond\nAND more"
    result = parse_sql(sql)
    assert "SELECT a FROM t1" in result.core_snippet
    assert len(result.core_snippet.splitlines()) <= 8


def test_guess_layer():
    assert guess_layer("dwd_xxx") == "dwd"
    assert guess_layer("dm_xxx") == "dm"
    assert guess_layer("dws_sales") == "dws"
    assert guess_layer("dim_product") == "dim"
    assert guess_layer("ods_order") == "ods"
    assert guess_layer("unknown_xxx") == "dm"  # 默认
