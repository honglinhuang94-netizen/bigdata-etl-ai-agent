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
    partition_field: Optional[str] # 分区字段
    schedule: Optional[str]        # 调度周期
    priority: Optional[str]        # 优先级
    last_updated: Optional[str]     # Git 最后更新时间
    core_snippet: str              # 核心片段（前 8 行）


# 预编译正则，避免重复编译
_RE_FROM = re.compile(r'\bFROM\s+([\w_]+)', re.IGNORECASE)
_RE_JOIN = re.compile(r'\bJOIN\s+([\w_]+)', re.IGNORECASE)
_RE_LEFT_JOIN = re.compile(r'\bLEFT\s+JOIN\s+([\w_]+)', re.IGNORECASE)
_RE_RIGHT_JOIN = re.compile(r'\bRIGHT\s+JOIN\s+([\w_]+)', re.IGNORECASE)
_RE_PARTITION = re.compile(r'\b(part_ymd|part_ym|part_yw)\s*=', re.IGNORECASE)
_RE_SCHEDULE = re.compile(r'--\s*Schedule:\s*(.+)', re.IGNORECASE)
_RE_PRIORITY = re.compile(r'--\s*Priority:\s*(.+)', re.IGNORECASE)


def parse_sql(content: str) -> SqlSummary:
    lines = content.splitlines()
    # 核心片段：前 8 行
    core_lines = [l.rstrip() for l in lines[:8] if l.strip()]
    core_snippet = "\n".join(core_lines)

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
    )
