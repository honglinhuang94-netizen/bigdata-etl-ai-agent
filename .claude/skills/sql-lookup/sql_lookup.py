# -*- coding: utf-8 -*-
"""
SQL Lookup 主脚本
按表名从 GitLab 仓库搜索 SQL 文件并返回结构化摘要

用法：
    python sql_lookup.py dwd_scm_promkt_drp_sales
"""

import os
import sys
import argparse
from pathlib import Path

# 添加 skills/sql-lookup 目录到路径
_SCRIPT_DIR = Path(__file__).parent.resolve()
sys.path.insert(0, str(_SCRIPT_DIR))

try:
    from dotenv import load_dotenv
except ImportError:
    load_dotenv = None

from scripts import gitlab_client
from scripts import sql_parser


# 层级 → 搜索路径列表
LAYER_PATHS = {
    "ods": ["ods_pro/code/sql/"],
    "dim": ["dim_pro/code/sql/"],
    "dwd": ["dwd_pro/code/sql/", "dwd_pro/code/hologres_sql/"],
    "dws": ["dws_pro/code/sql/", "dws_pro/code/hologres_sql/"],
    "dm":  ["dm_pro/code/sql/",  "dm_pro/code/hologres_sql/"],
}


def guess_layer(table_name: str) -> str:
    """从表名提取层级前缀"""
    prefix = table_name.split("_")[0].lower()
    return prefix if prefix in LAYER_PATHS else "dm"


def find_sql_files(table_name: str) -> list[dict]:
    """
    在 GitLab 仓库中搜索匹配的文件。
    返回 [{path, file_name, layer}, ...]
    """
    layer = guess_layer(table_name)
    paths = LAYER_PATHS.get(layer, LAYER_PATHS["dm"])

    matches = []
    for path in paths:
        try:
            entries = gitlab_client.list_directory(path)
        except Exception:
            continue
        for entry in entries:
            if entry.get("type") != "blob":
                continue
            fname = entry.get("name", "")
            if fname.startswith(f"{table_name}_") and fname.endswith(".sql"):
                matches.append({
                    "path": f"{path}{fname}",
                    "file_name": fname,
                    "layer": layer,
                })
    return matches


def _summarize_logic(content: str, cte_count: int, source_tables: list) -> list[str]:
    """从 SQL 内容提取核心加工逻辑要点"""
    lines_out = []
    import re

    # 1. 目标表
    insert_match = re.search(r'INSERT\s+OVERWRITE\s+TABLE\s+(\S+)', content, re.IGNORECASE)
    if insert_match:
        lines_out.append(f"①目标表写入：{insert_match.group(1)}")

    # 2. 加工逻辑按层级提取
    # 提取 JOIN 关系
    join_pattern = re.compile(
        r'(LEFT|RIGHT|INNER)?\s*JOIN\s+(?:[\w_]+\.)?([\w_]+)\s+(\w+)\s+ON\s+([\w_.\s=]+?)(?=JOIN|$)',
        re.IGNORECASE | re.DOTALL
    )
    joins = []
    for m in join_pattern.finditer(content):
        join_type = (m.group(1) or 'INNER').upper()
        src_table = m.group(2)
        alias = m.group(3)
        on_cond = re.sub(r'\s+', ' ', m.group(4).strip())[:80]
        joins.append(f"   - {join_type} JOIN {src_table} {alias}: ON {on_cond}")

    if joins:
        lines_out.append("②关联逻辑：")
        lines_out.extend(joins[:6])  # 限制最多6个JOIN

    # 3. 字段加工逻辑
    case_when_count = len(re.findall(r'\bCASE\s+WHEN\b', content, re.IGNORECASE))
    coalesce_count = len(re.findall(r'\bCOALESCE\b', content, re.IGNORECASE))
    agg_funcs = re.findall(r'\b(SUM|MAX|MIN|COUNT|AVG)\s*\(', content, re.IGNORECASE)

    if case_when_count > 0 or coalesce_count > 0:
        lines_out.append("③字段加工：")
        if case_when_count > 0:
            lines_out.append(f"   - CASE WHEN 条件表达式：{case_when_count}处")
        if coalesce_count > 0:
            lines_out.append(f"   - COALESCE 空值处理：{coalesce_count}处")
        if agg_funcs:
            agg_unique = list(dict.fromkeys(agg_funcs))
            lines_out.append(f"   - 聚合函数：{', '.join(agg_unique)}")

    # 4. GROUP BY 说明
    group_by_count = len(re.findall(r'\bGROUP\s+BY\b', content, re.IGNORECASE))
    if group_by_count > 0:
        gb_match = re.search(r'GROUP\s+BY\s+([^;]+?)(?:\s+HAVING|\s+ORDER|\s+;|$)', content, re.IGNORECASE)
        if gb_match:
            gb_fields = [f.strip() for f in gb_match.group(1).split(',')]
            gb_fields_clean = [f for f in gb_fields if f and not f.startswith('t.')]
            if gb_fields_clean:
                lines_out.append(f"④分组粒度：{', '.join(gb_fields_clean[:5])}")
            else:
                lines_out.append("④分组粒度：GROUP BY 适用全记录聚合")

    # 5. 时间过滤条件
    where_match = re.search(r'WHERE\s+([^;]+?)(?:\s+GROUP|\s+ORDER|\s+;|$)', content, re.IGNORECASE)
    if where_match:
        where_cond = re.sub(r'\s+', ' ', where_match.group(1).strip())[:100]
        if 'part_ymd' in where_cond.lower():
            lines_out.append(f"⑤分区过滤：{where_cond}")

    # 6. CTE 说明
    if cte_count > 0:
        lines_out.append(f"⑥CTE 数量：{cte_count}")

    return lines_out


def build_summary(file_path: str, content: str, last_updated: str, layer: str, project: str = "", branch: str = "", local_path: str = "") -> str:
    """构建结构化摘要输出"""
    summary = sql_parser.parse_sql(content)
    summary.last_updated = last_updated

    stem = Path(file_path).stem
    table_name_only = stem.rsplit('_', 1)[0] if stem[-10:].isdigit() else stem

    lines = []

    # 完整 SQL 路径提示（醒目位置）
    sql_doc_path = str((Path(__file__).parent.parent.parent / "sql_doc").resolve())
    lines.append(f"[完整 SQL 已缓存至：{sql_doc_path}/]")
    lines.append("")

    # 【1】表名信息
    lines.append(f"【1】表名：{table_name_only}（来自 {Path(file_path).parent.parent.parent.name}）")
    lines.append(f"     层级：{layer.upper()}")
    lines.append(f"     路径：{file_path}")
    lines.append("")

    # 【2】来源表
    if summary.source_tables:
        lines.append("【2】来源表：")
        for tbl in summary.source_tables:
            lines.append(f"     {tbl}")
    lines.append("")

    # 【3】分区字段
    if summary.partition_field:
        lines.append(f"【3】 分区字段：{summary.partition_field}")
    lines.append("")

    # 【4】最后更新
    if summary.last_updated:
        lines.append(f"【4】 最后更新：{summary.last_updated[:10]}")
    lines.append("")

    # 【5】加工逻辑
    lines.append("【5】 加工逻辑")
    logic_points = _summarize_logic(content, summary.cte_count, summary.source_tables)
    for pt in logic_points:
        lines.append(f"     {pt}")
    lines.append("")

    # 【6】关键字段映射
    if summary.field_mappings:
        lines.append("【6】 关键字段映射：")
        lines.append("     目标字段    来源")
        for tgt, src in summary.field_mappings.items():
            lines.append(f"     {tgt}    {src}")
    lines.append("")

    # 【7】核心逻辑摘要
    lines.append("【7】 核心逻辑摘要：")
    snippet_lines = []
    for l in content.splitlines():
        stripped = l.strip()
        if stripped and not stripped.startswith("--"):
            snippet_lines.append(stripped)
            if len(snippet_lines) >= 15:
                break
    for i, sl in enumerate(snippet_lines[:8]):
        lines.append(f"     {sl}")
    if len(snippet_lines) > 8:
        lines.append(f"     ...（共{len(snippet_lines)}行，完整逻辑见上方路径）")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="SQL Lookup - 从 GitLab 仓库查询 SQL 文件摘要")
    parser.add_argument("table_name", help="表名（不含 task_id 后缀）")
    parser.add_argument("--json", action="store_true", help="JSON 格式输出")
    args = parser.parse_args()

    # 初始化 GitLab 客户端
    if load_dotenv:
        load_dotenv(_SCRIPT_DIR / ".env")
    project = os.environ.get("GITLAB_PROJECT", "gaoyuan/dataworks-archive-repo")
    branch = os.environ.get("GITLAB_BRANCH", "master")
    gitlab_client.init(
        token=os.environ.get("GITLAB_TOKEN", ""),
        project=project,
        branch=branch,
    )

    table_name = args.table_name.strip()
    matches = find_sql_files(table_name)

    if not matches:
        print(f"未找到表名以 {table_name}_ 开头的 SQL 文件")
        sys.exit(1)

    if len(matches) == 1:
        m = matches[0]
    else:
        print(f"找到 {len(matches)} 个同名表，请选择：")
        for i, m in enumerate(matches, 1):
            print(f"【{i}】{m['path']}")
        print()
        idx = input("请输入序号：").strip()
        try:
            idx = int(idx) - 1
            m = matches[idx]
        except (ValueError, IndexError):
            print("无效序号")
            sys.exit(1)

    content = gitlab_client.get_file(m["path"])
    last_commit = gitlab_client.get_file_last_commit(m["path"])

    # 自动保存到 sql_doc 目录
    save_dir = _SCRIPT_DIR.parent.parent.parent / "sql_doc"
    save_dir.mkdir(parents=True, exist_ok=True)
    for f in save_dir.glob("*.sql"):
        f.unlink()
    local_path = save_dir / f"{Path(m['path']).stem}.sql"
    with open(local_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"已保存: {local_path}")

    print(build_summary(m["path"], content, last_commit, m["layer"], project, branch, str(local_path)))


if __name__ == "__main__":
    main()
