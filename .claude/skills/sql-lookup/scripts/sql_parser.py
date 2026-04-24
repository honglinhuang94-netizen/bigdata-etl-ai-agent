# -*- coding: utf-8 -*-
"""
SQL 文件解析器
从 SQL 内容中提取：来源表、分区字段、调度信息、核心片段
"""

import re
from dataclasses import dataclass
from typing import Optional


@dataclass
class SqlSummary:
    source_tables: list[str]       # 来源表清单
    partition_field: Optional[str]   # 分区字段
    schedule: Optional[str]         # 调度周期
    priority: Optional[str]         # 优先级
    last_updated: Optional[str]     # Git 最后更新时间
    core_snippet: str               # 核心片段（前 20 行有效 SQL）
    cte_count: int = 0              # CTE 数量
    field_mappings: dict = None      # 关键字段映射 {目标字段: 来源表}

    def __post_init__(self):
        if self.field_mappings is None:
            self.field_mappings = {}


# 预编译正则，避免重复编译
# 支持 db.table 或直接 table_name 两种写法
_RE_FROM = re.compile(r'\bFROM\s+(?:[\w_]+\.)?([\w_]+)', re.IGNORECASE)
_RE_JOIN = re.compile(r'\bJOIN\s+(?:[\w_]+\.)?([\w_]+)', re.IGNORECASE)
_RE_LEFT_JOIN = re.compile(r'\bLEFT\s+JOIN\s+(?:[\w_]+\.)?([\w_]+)', re.IGNORECASE)
_RE_RIGHT_JOIN = re.compile(r'\bRIGHT\s+JOIN\s+(?:[\w_]+\.)?([\w_]+)', re.IGNORECASE)
_RE_PARTITION = re.compile(r'\b(part_ymd|part_ym|part_yw)\s*(?:=|_|\))', re.IGNORECASE)
_RE_SCHEDULE = re.compile(r'--\s*Schedule:\s*(.+)', re.IGNORECASE)
_RE_PRIORITY = re.compile(r'--\s*Priority:\s*(.+)', re.IGNORECASE)


def parse_sql(content: str) -> SqlSummary:
    lines = content.splitlines()
    # 核心片段：跳过纯注释行，取前 20 行有效 SQL
    core_lines = []
    for l in lines:
        stripped = l.strip()
        if stripped and not stripped.startswith("--"):
            core_lines.append(l.rstrip())
            if len(core_lines) >= 20:
                break
    core_snippet = "\n".join(core_lines) if core_lines else "\n".join([l.rstrip() for l in lines[:8] if l.strip()])

    source_tables = []
    seen_tables = set()

    for line in content.splitlines():
        for m in _RE_FROM.finditer(line):
            t = m.group(1)
            if t not in seen_tables and not t.upper().startswith('SELECT'):
                seen_tables.add(t)
                source_tables.append(t)
        for m in _RE_JOIN.finditer(line):
            t = m.group(1)
            if t not in seen_tables:
                seen_tables.add(t)
                source_tables.append(t)
        for m in _RE_LEFT_JOIN.finditer(line):
            t = m.group(1)
            if t not in seen_tables:
                seen_tables.add(t)
                source_tables.append(t)
        for m in _RE_RIGHT_JOIN.finditer(line):
            t = m.group(1)
            if t not in seen_tables:
                seen_tables.add(t)
                source_tables.append(t)

    partition_field = None
    for line in content.splitlines():
        m = _RE_PARTITION.search(line)
        if m:
            partition_field = m.group(1)
            break

    schedule = None
    priority = None
    cte_count = 0
    field_mappings = {}

    # 统计 CTE 数量
    _RE_CTE = re.compile(r'\bWITH\s+(\w+)\s+AS\s*\(', re.IGNORECASE)
    cte_count = len(_RE_CTE.findall(content))

    # 解析字段映射（从 SELECT 子句中提取有意义的字段映射）
    field_mappings = {}

    # 1. 解析 JOIN ON 条件中的字段映射 (a.field = b.field)
    _RE_JOIN_ON_FIELD = re.compile(r'(\w+)\.(\w+)\s*=\s*(\w+)\.(\w+)', re.IGNORECASE)
    for m in _RE_JOIN_ON_FIELD.finditer(content):
        left_table, left_field = m.group(1), m.group(2)
        right_table, right_field = m.group(3), m.group(4)
        # 只记录来源表→目标表的映射
        if left_table.lower() not in ('select', 'from', 'where', 'group', 'order', 'having'):
            field_mappings[left_field] = f"{right_table}.{right_field}"

    # 2. 从 SELECT 列表中提取字段别名映射 (字段 AS alias 或 alias = 表达式)
    _RE_SELECT_FIELD = re.compile(r'(?:(\w+)\s*\.\s*(\w+)|(\w+)\s+AS\s+(\w+))\s*,?', re.IGNORECASE)

    # 3. 解析 LEFT JOIN 的 ON 条件（来源表字段 → 目标表字段）
    _RE_LEFT_JOIN_ON = re.compile(r'LEFT\s+JOIN\s+(?:[\w_]+\.)?([\w_]+)[^;]*?ON\s+([\w_]+\.[\w_]+)\s*=\s*([\w_]+\.[\w_]+)', re.IGNORECASE | re.DOTALL)
    for m in _RE_LEFT_JOIN_ON.finditer(content):
        src_table = m.group(1)
        src_field = m.group(2).split('.')[-1]
        tgt_field = m.group(3).split('.')[-1]
        field_mappings[tgt_field] = f"{src_table}.{src_field}"

    for line in content.splitlines():
        m_s = _RE_SCHEDULE.search(line)
        if m_s:
            schedule = m_s.group(1).strip()
        m_p = _RE_PRIORITY.search(line)
        if m_p:
            priority = m_p.group(1).strip()

    return SqlSummary(
        source_tables=source_tables,
        partition_field=partition_field,
        schedule=schedule,
        priority=priority,
        last_updated=None,  # 由调用方填充
        core_snippet=core_snippet,
        cte_count=cte_count,
        field_mappings=field_mappings,
    )
