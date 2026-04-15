#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
数据资产查询脚本
用于在 data_governance 库中搜索 ODPS/Hive 表资产

【精确表名查询】（必须指定数据源）：
    python query_asset.py --table-name "ods_dcr_activity" --source hive
    python query_asset.py --table-name "表1,表2,表3" --source hive  # 批量查表

【指定数据源】：
    python query_asset.py --table-name "ods_dcr_activity" --source hive
    python query_asset.py --table-name "ods_dcr_activity" --source odps

【加速层说明】：
    HOLOGRES/StarRocks 为加速层，不在本脚本搜索范围内。
    如需查询加速层表，请直接使用 DM/DWS 表名在 HOLOGRES/StarRocks 中查询。

【数据库连接】：
    通过环境变量配置（见同技能目录下 .env.example）；可复制为 .env 并 pip install -r requirements.txt。
"""

import argparse
import json
import re
import sys
import os
from typing import Optional

# 添加 scripts 目录到路径
_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _SCRIPT_DIR)

import pymysql

_ENV_LOADED = False


def _load_env_file():
    """从 skills/data-asset-search/.env 加载（不覆盖已存在的环境变量）。"""
    global _ENV_LOADED
    if _ENV_LOADED:
        return
    _ENV_LOADED = True
    try:
        from dotenv import load_dotenv
    except ImportError:
        return
    env_path = os.path.normpath(os.path.join(_SCRIPT_DIR, '..', '.env'))
    load_dotenv(env_path)


def get_db_config():
    """
    从环境变量读取 MySQL 配置（仓库内禁止硬编码账号密码）。
    变量名与 .env.example 一致：DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME, DB_CHARSET。
    可将 .env.example 复制为 .env 并填写，或直接在环境中导出上述变量。
    """
    _load_env_file()
    keys = {
        'host': 'DB_HOST',
        'user': 'DB_USER',
        'password': 'DB_PASSWORD',
        'database': 'DB_NAME',
    }
    cfg = {}
    missing = []
    for py_key, env_key in keys.items():
        val = os.environ.get(env_key, '').strip()
        if not val:
            missing.append(env_key)
        else:
            cfg[py_key] = val
    if missing:
        raise RuntimeError(
            '缺少数据库环境变量: ' + ', '.join(missing) + '。\n'
            '请复制 .claude/skills/data-asset-search/.env.example 为同目录下 .env 并填写，'
            '或设置上述环境变量后重试。'
        )
    port_raw = os.environ.get('DB_PORT', '3306').strip()
    try:
        cfg['port'] = int(port_raw)
    except ValueError as e:
        raise RuntimeError(f'DB_PORT 须为整数，当前值: {port_raw!r}') from e
    cfg['charset'] = os.environ.get('DB_CHARSET', 'utf8mb4').strip() or 'utf8mb4'
    return cfg


# 排除的表名模式（预编译正则，避免重复编译）
_EXCLUDE_PATTERNS_COMPILED = [re.compile(p) for p in [
    r'.*tmp.*', r'.*_bak\d{6,}$', r'.*_bak_\d{6,}$',
    r'.*_bak$', r'.*_backup$', r'.*encrypt.*',
    r'.*_add$', r'.*_(20|19)\d{6}$'
]]


def should_exclude_table(table_name: str, explicit_names: Optional[list[str]] = None) -> bool:
    """判断表是否应该被排除。如果表名在显式指定的列表中，则不排除。"""
    if explicit_names and table_name in explicit_names:
        return False
        
    for pattern in _EXCLUDE_PATTERNS_COMPILED:
        if pattern.search(table_name):
            return True
    if len(table_name) < 3:
        return True
    return False


def filter_tables(tables: list[dict], explicit_names: Optional[list[str]] = None) -> list[dict]:
    """过滤表列表，排除无意义的表"""
    filtered = []
    for table in tables:
        table_name = table.get('table_name', '')
        if not should_exclude_table(table_name, explicit_names):
            filtered.append(table)
    return filtered


def parse_columns(columns_json_str: str, source: str) -> list[dict]:
    """解析 columns_json 字段"""
    if not columns_json_str:
        return []

    try:
        columns = json.loads(columns_json_str)
    except (json.JSONDecodeError, TypeError):
        return []

    result = []
    for col in columns:
        if source == 'starrocks':
            result.append({
                'name': col.get('COLUMN_NAME', col.get('name', '')),
                'type': col.get('COLUMN_TYPE', col.get('type', '')),
                'comment': col.get('COLUMN_COMMENT', col.get('comment', '')),
                'is_partition': False
            })
        else:
            result.append({
                'name': col.get('name', ''),
                'type': col.get('type', ''),
                'comment': col.get('comment', ''),
                'is_partition': col.get('is_partition', False)
            })
    return result


def build_odps_query(table_names: Optional[list[str]], limit: int) -> tuple[str, tuple]:
    """构建 ODPS 查询"""
    if table_names:
        where_parts = []
        base_params = []
        for name in table_names:
            where_parts.append("(table_name LIKE %s OR qualified_name LIKE %s OR table_comment LIKE %s)")
            base_params.extend([f'%{name}%', f'%{name}%', f'%{name}%'])
        base_where = "WHERE " + " OR ".join(where_parts)
        order_by = "ORDER BY odps_modify_time DESC"
    else:
        base_where = "WHERE status = 'ACTIVE'"
        base_params = []
        order_by = "ORDER BY odps_modify_time DESC"

    query = f"""
        SELECT
            'odps' as source,
            qualified_name,
            table_name,
            COALESCE(table_comment, '') as description,
            COALESCE(owner, '') as owner,
            COALESCE(table_type, '') as table_type,
            columns_json,
            table_rows,
            data_size,
            project_name as db_name,
            is_partitioned,
            odps_modify_time
        FROM odps_table_assets
        {base_where}
        {order_by}
        LIMIT %s
    """
    all_params = base_params + [limit]
    return query, tuple(all_params)


def build_hive_query(table_names: Optional[list[str]], limit: int) -> tuple[str, tuple]:
    """构建 Hive 查询"""
    if table_names:
        where_parts = []
        base_params = []
        for name in table_names:
            where_parts.append("(table_name LIKE %s OR qualified_name LIKE %s OR description LIKE %s)")
            base_params.extend([f'%{name}%', f'%{name}%', f'%{name}%'])
        base_where = "WHERE " + " OR ".join(where_parts)
        order_by = "ORDER BY create_time DESC"
    else:
        base_where = "WHERE status = 'ACTIVE'"
        base_params = []
        order_by = "ORDER BY create_time DESC"

    query = f"""
        SELECT
            'hive' as source,
            qualified_name,
            table_name,
            COALESCE(description, '') as description,
            COALESCE(owner, '') as owner,
            COALESCE(table_type, '') as table_type,
            columns_json,
            NULL as table_rows,
            NULL as data_size,
            db_name,
            0 as is_partitioned,
            create_time
        FROM hive_table_assets
        {base_where}
        {order_by}
        LIMIT %s
    """
    all_params = base_params + [limit]
    return query, tuple(all_params)


def build_hologres_query(table_names: Optional[list[str]], limit: int) -> tuple[str, tuple]:
    """构建 Hologres 查询"""
    if table_names:
        where_parts = []
        base_params = []
        for name in table_names:
            where_parts.append("(table_name LIKE %s OR qualified_name LIKE %s OR table_comment LIKE %s)")
            base_params.extend([f'%{name}%', f'%{name}%', f'%{name}%'])
        base_where = "WHERE " + " OR ".join(where_parts)
        order_by = "ORDER BY create_time DESC"
    else:
        base_where = "WHERE status = 'ACTIVE'"
        base_params = []
        order_by = "ORDER BY create_time DESC"

    query = f"""
        SELECT
            'hologres' as source,
            qualified_name,
            table_name,
            COALESCE(table_comment, '') as description,
            COALESCE(owner, '') as owner,
            COALESCE(table_type, '') as table_type,
            columns_json,
            table_rows,
            data_size,
            schema_name as db_name,
            0 as is_partitioned,
            create_time
        FROM hologres_table_assets
        {base_where}
        {order_by}
        LIMIT %s
    """
    all_params = base_params + [limit]
    return query, tuple(all_params)


def build_starrocks_query(table_names: Optional[list[str]], limit: int) -> tuple[str, tuple]:
    """构建 StarRocks 查询"""
    if table_names:
        where_parts = []
        base_params = []
        for name in table_names:
            where_parts.append("(table_name LIKE %s OR qualified_name LIKE %s OR table_comment LIKE %s)")
            base_params.extend([f'%{name}%', f'%{name}%', f'%{name}%'])
        base_where = "WHERE " + " OR ".join(where_parts)
        order_by = "ORDER BY create_time DESC"
    else:
        base_where = "WHERE status = 'ACTIVE'"
        base_params = []
        order_by = "ORDER BY create_time DESC"

    query = f"""
        SELECT
            'starrocks' as source,
            qualified_name,
            table_name,
            COALESCE(table_comment, '') as description,
            '' as owner,
            COALESCE(table_type, '') as table_type,
            columns_json,
            table_rows,
            data_size,
            db_name,
            0 as is_partitioned,
            create_time
        FROM starrocks_table_assets
        {base_where}
        {order_by}
        LIMIT %s
    """
    all_params = base_params + [limit]
    return query, tuple(all_params)



def query_tables(
    table_names: Optional[list[str]] = None,
    source: str = 'all',
    limit: int = 10
) -> list[dict]:
    """查询数据资产表"""
    conn = pymysql.connect(**get_db_config())
    results = []

    try:
        with conn.cursor(pymysql.cursors.DictCursor) as cursor:
            sources_to_query = []
            if source == 'odps,hive':
                sources_to_query = ['odps', 'hive']
            elif source == 'all':
                sources_to_query = ['odps', 'hive', 'hologres', 'starrocks']
            else:
                sources_to_query = [source]

            for src in sources_to_query:
                if src == 'odps':
                    query, params = build_odps_query(table_names, limit)
                elif src == 'hive':
                    query, params = build_hive_query(table_names, limit)
                elif src == 'hologres':
                    query, params = build_hologres_query(table_names, limit)
                elif src == 'starrocks':
                    query, params = build_starrocks_query(table_names, limit)
                else:
                    continue

                cursor.execute(query, params)
                rows = cursor.fetchall()
                for row in rows:
                    row['columns'] = parse_columns(row['columns_json'], src)
                    del row['columns_json']
                    results.append(row)
    finally:
        conn.close()

    return results


def format_json_output(results: list[dict]) -> str:
    """格式化 JSON 输出"""
    sources = list(set(row.get('source', '') for row in results))

    output = {
        'total': len(results),
        'sources': sources,
        'tables': []
    }

    for row in results:
        table_info = {
            'source': row.get('source', ''),
            'qualified_name': row['qualified_name'],
            'table_name': row['table_name'],
            'description': row['description'],
            'owner': row['owner'],
            'table_type': row['table_type'],
            'db_name': row['db_name'],
            'is_partitioned': bool(row['is_partitioned']),
            'columns': row['columns'],
            'table_rows': row['table_rows'],
            'data_size_mb': round(row['data_size'] / 1024 / 1024, 2) if row['data_size'] else None
        }
        output['tables'].append(table_info)

    return json.dumps(output, ensure_ascii=False, indent=2)


def format_table_output(results: list[dict]) -> str:
    """格式化表格输出"""
    if not results:
        return "No results found."

    sources = list(set(row.get('source', '') for row in results))
    source_label = " + ".join(sources) if len(sources) <= 2 else f"{len(sources)}个数据源"

    lines = []
    lines.append(f"{'='*100}")
    lines.append(f"数据资产搜索结果 (共 {len(results)} 条, 来源: {source_label})")
    lines.append(f"{'='*100}")

    for i, row in enumerate(results, 1):
        table_source = row.get('source', '')
        lines.append(f"\n【{i}】{row['qualified_name']} [{table_source}]")
        lines.append(f"    表名: {row['table_name']}")
        lines.append(f"    描述: {row['description'] or 'N/A'}")
        lines.append(f"    Owner: {row['owner'] or 'N/A'}")
        lines.append(f"    类型: {row['table_type'] or 'N/A'}")
        lines.append(f"    库名: {row['db_name'] or 'N/A'}")
        lines.append(f"    分区表: {'是' if row['is_partitioned'] else '否'}")
        lines.append(f"    行数: {row['table_rows'] or 'N/A'}")
        if row['data_size']:
            lines.append(f"    大小: {row['data_size'] / 1024 / 1024:.2f} MB")

        if row['columns']:
            lines.append(f"    字段列表 ({len(row['columns'])} 个):")
            lines.append(f"    {'-'*90}")
            lines.append(f"    {'序号':<4} {'字段名':<28} {'类型':<18} {'注释':<30} {'分区':<6}")
            lines.append(f"    {'-'*90}")
            for j, col in enumerate(row['columns'], 1):
                partition_mark = '是' if col.get('is_partition') else '否'
                comment = col.get('comment') or ''
                if len(comment) > 28:
                    comment = comment[:28] + '...'
                lines.append(f"    {j:<4} {col['name']:<28} {col['type']:<18} {comment:<30} {partition_mark:<6}")
        lines.append(f"\n{'='*100}")

    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(
        description='数据资产搜索工具 - 按表名精确搜索（必须指定数据源）',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 精确查表（必须指定数据源）
  python query_asset.py --table-name "ods_dcr_activity" --source hive
  python query_asset.py --table-name "表1,表2,表3" --source hive  # 批量精确查表

  # 指定数据源
  python query_asset.py --table-name "ods_dcr_activity" --source hive
  python query_asset.py --table-name "ods_dcr_activity" --source odps

  # 表格格式输出
  python query_asset.py --table-name "ods_dcr_activity" --source hive --format table
        """
    )

    parser.add_argument('--table-name', '-t', type=str, required=True,
                        help='精确表名搜索（支持批量，逗号分隔）')
    parser.add_argument('--source', '-s', type=str, required=True,
                        choices=['odps', 'hive', 'hologres', 'starrocks', 'all', 'odps,hive'],
                        help='数据源类型 (必填)')
    parser.add_argument('--limit', '-l', type=int, default=10,
                        help='返回结果数量 (默认: 10, 最大: 50)')
    parser.add_argument('--format', '-f', type=str, default='json',
                        choices=['json', 'table'],
                        help='输出格式 (默认: json)')

    args = parser.parse_args()

    if args.limit > 50:
        args.limit = 50

    try:
        # 支持多种分隔符：逗号、换行、空格
        raw_input = args.table_name.replace('\n', ',').replace(' ', ',')
        table_names = [t.strip() for t in raw_input.split(',') if t.strip()]
        
        # 去除常见的前缀（如 dm.、ods. 等）
        cleaned_table_names = []
        for name in table_names:
            # 匹配形如 "prefix.tablename" 的格式并提取 "tablename"
            if '.' in name:
                name = name.split('.')[-1]
            cleaned_table_names.append(name)
            
        # 一次性查询所有表，减少连接建立次数
        results = query_tables(table_names=cleaned_table_names, source=args.source, limit=args.limit)
        results = filter_tables(results, explicit_names=cleaned_table_names)

        # 按数据源和表名排序
        results.sort(key=lambda x: (x.get('source', ''), x.get('table_name', '')))
        
        # 去重（以 qualified_name 为准）
        seen = set()
        unique_results = []
        for r in results:
            key = r.get('qualified_name', '')
            if key not in seen:
                seen.add(key)
                unique_results.append(r)
        
        results = unique_results[:args.limit]

        if args.format == 'json':
            print(format_json_output(results))
        else:
            print(format_table_output(results))

    except pymysql.Error as e:
        print(f"数据库错误: {e}", file=sys.stderr)
        sys.exit(1)
    except RuntimeError as e:
        print(str(e), file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"错误: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
