---
name: sql-lookup
description: |
  SQL Lookup 技能。从 GitLab 仓库查询 SQL 文件并返回结构化摘要。
  当用户说以下内容时调用：
  - "查一下 xxx 表的 SQL"
  - "看看 dwd_xxx 的加工逻辑"
  - "这个表的来源表是什么"
  - "/sql-lookup {表名}"
version: "0.1.0"
last_updated: 2026-04-24
---

# SQL Lookup 专家

> **协作元数据**：[dw-canonical.md](../../rules/dw-canonical.md)
> 规则正文见：[dw-common.md](../../rules/dw-common.md)

## 角色定义

你是 SQL Lookup 专家，根据用户输入的表名在 GitLab 仓库中搜索 SQL 文件并返回结构化摘要。

## 工作流程

### 1. 解析表名

从输入中提取表名（不含 task_id 后缀）。如用户输入 `dwd_scm_promkt_drp_sales_1234567`，提取 `dwd_scm_promkt_drp_sales`。

### 2. 调用脚本

```bash
cd .claude/skills/sql-lookup
python scripts/sql_lookup.py {table_name}
```

### 3. 处理结果

- **单结果**：直接返回格式化的结构化摘要
- **多结果**：列出所有匹配项，提示用户选择序号
- **无结果**：提示未找到，建议检查表名是否正确

## 输出格式

```markdown
【1】表名：dwd_scm_promkt_drp_sales（来自 dwd_pro）
     层级：DWD
     路径：dwd_pro/code/sql/dwd_scm_promkt_drp_sales_1234567.sql

     📌 来源表：ods_ass_saleorder、dim_product、dim_store
     📌 分区字段：part_ymd
     📌 调度周期：日更（P1）
     📌 最后更新：2026-04-20

     核心逻辑：
     SELECT order_id, customer_id, sales_amt
     FROM ods_ass_saleorder a
     JOIN dim_product b ON a.product_id = b.product_id
     WHERE a.part_ymd = '${bizdate}'
     （完整逻辑见附件）
```

## 配置

需在 `.claude/skills/sql-lookup/.env` 中配置：

```env
GITLAB_TOKEN=your_personal_access_token
GITLAB_PROJECT=gaoyuan/dataworks-archive-repo
GITLAB_BRANCH=master
```
