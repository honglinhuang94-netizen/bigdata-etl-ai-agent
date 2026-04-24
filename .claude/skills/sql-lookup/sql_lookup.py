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


def build_summary(file_path: str, content: str, last_updated: str, layer: str) -> str:
    """构建结构化摘要输出"""
    summary = sql_parser.parse_sql(content)
    summary.last_updated = last_updated

    lines = []
    lines.append(f"表名：{Path(file_path).stem}（来自 {Path(file_path).parent.parent.parent.name}）")
    lines.append(f"层级：{layer.upper()}")
    lines.append(f"路径：{file_path}")
    lines.append("")

    if summary.source_tables:
        lines.append(f"📌 来源表：{', '.join(summary.source_tables)}")
    if summary.partition_field:
        lines.append(f"📌 分区字段：{summary.partition_field}")
    if summary.schedule:
        lines.append(f"📌 调度周期：{summary.schedule}")
    if summary.priority:
        lines.append(f"📌 优先级：{summary.priority}")
    if summary.last_updated:
        lines.append(f"📌 最后更新：{summary.last_updated[:10]}")
    lines.append("")
    lines.append("核心逻辑：")
    lines.append(summary.core_snippet)
    lines.append("（完整逻辑见附件）")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="SQL Lookup - 从 GitLab 仓库查询 SQL 文件摘要")
    parser.add_argument("table_name", help="表名（不含 task_id 后缀）")
    parser.add_argument("--json", action="store_true", help="JSON 格式输出")
    args = parser.parse_args()

    # 初始化 GitLab 客户端
    if load_dotenv:
        load_dotenv(_SCRIPT_DIR / ".env")
    gitlab_client.init(
        token=os.environ.get("GITLAB_TOKEN", ""),
        project=os.environ.get("GITLAB_PROJECT", "gaoyuan/dataworks-archive-repo"),
        branch=os.environ.get("GITLAB_BRANCH", "master"),
    )

    table_name = args.table_name.strip()
    matches = find_sql_files(table_name)

    if not matches:
        print(f"未找到表名以 {table_name}_ 开头的 SQL 文件")
        sys.exit(1)

    if len(matches) == 1:
        m = matches[0]
        content = gitlab_client.get_file(m["path"])
        last_commit = gitlab_client.get_file_last_commit(m["path"])
        print(build_summary(m["path"], content, last_commit, m["layer"]))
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
        print(build_summary(m["path"], content, last_commit, m["layer"]))


if __name__ == "__main__":
    main()
