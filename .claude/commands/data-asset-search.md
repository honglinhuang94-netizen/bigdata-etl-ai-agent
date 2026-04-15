---
name: data-asset-search
description: 数据资产搜索（表名找表；技能版本以 .claude/rules/dw-canonical.md 为准）
version: 0.1.2
last_updated: 2026-04-12
---
对应 Agent：`.claude/agents/agent-dw-requirement.md`（需求角常用）。

使用 Skill 工具调用 data-asset-search 技能进行数据资产搜索。

**功能**：通过表名精确或模糊搜索HIVE/ODPS表资产，获取完整表结构

**常用场景**：
- "帮我找xxx表"
- "查看表结构"
- "在hive里搜索表"
