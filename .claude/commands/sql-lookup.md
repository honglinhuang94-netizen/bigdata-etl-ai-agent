---
name: sql-lookup
description: 从 GitLab 仓库查询 SQL 文件并返回结构化摘要（来源表、分区字段、调度周期、核心片段）
version: 0.1.0
last_updated: 2026-04-24
---

使用 Skill 工具调用 sql-lookup 技能。

**功能**：通过表名（前缀匹配）在 GitLab 仓库中搜索 SQL 文件，获取结构化摘要。

**常用场景**：
- "查一下 xxx 表的 SQL"
- "看看 dwd_xxx 的加工逻辑"
- "/sql-lookup dwd_xxx"

**注意**：
- 输入表名（不含 task_id 后缀），自动前缀匹配 `{table_name}_*.sql`
- 同名表冲突时列出所有匹配项供选择
- 需要配置 `.env`（见 `.claude/skills/sql-lookup/.env.example`）
