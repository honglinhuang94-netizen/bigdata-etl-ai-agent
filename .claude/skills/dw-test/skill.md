---
name: dw-test
description: |
  数仓测试与验证技能。触发词示例：测试、回归、验证 SQL、对账、主键唯一、指标口径校验、测试文档。
  产出 docs/{需求}/测试文档.md（验证 SQL、用例、结果占位）；须基于已定稿或用户指定范围的设计与 SQL。
version: "0.1.2"
last_updated: 2026-04-22
---

> 多角色：默认由 **[agent-dw-test.md](../../agents/agent-dw-test.md)** 执行；Claude Code **`name`：`agent_dw_test`**。

# 数仓测试与验证

## 输入（主控/子 Agent 提供）
- `docs/{需求}/需求分析报告.md`
- `docs/{需求}/数仓设计.md`
- `docs/{需求}/src/*_DDL.sql`
- `docs/{需求}/src/*_etl.sql`（若存在）
- `docs/{需求}/src/查询.sql`（若存在）

## 输出

技能执行时**自动落地**以下产物：

| 产物 | 路径 |
|------|------|
| 测试文档 | `docs/{需求}/测试文档.md` |

**自动落地规则**：前提满足后立即写入，不询问"是否输出"。

## 约束

- **禁止**：在 ETL 中修改表结构；应回到 **dw-model**
- **禁止**：臆造验证逻辑；须基于需求口径或设计文档
- **禁止**：违反 [dw-workflow.md §5.2](../../rules/dw-workflow.md) 前置审查门禁落盘正式 `测试文档.md`（带风险测试授权除外）

---

## 前置审查门禁（见 [dw-workflow.md](../../rules/dw-workflow.md)）

| 场景 | 准入条件 |
|------|---------|
| 含 ETL/查询（存在任一 `*_etl.sql` 或 `查询.sql`） | 最近一次 **`dw-review` ETL查询审查** 且 **Blocker = 0** |
| 纯 DDL（无 `*_etl.sql` 与 `查询.sql`） | 最近一次 **`dw-review` DDL设计审查** 且 **Blocker = 0** |
| 无 ETL 无 DDL（仅有 DDL 文件） | 最近一次 **`dw-review` DDL设计审查** 且 **Blocker = 0** |
| 带风险测试 | 用户在**当前对话**明确授权；`测试文档.md` 文首须写 **带风险测试声明** |

## 职责边界

| 技能 | 产出 |
|------|------|
| **dw-review** | 规范审查 `审查报告.md`（非跑数） |
| **本技能** | `测试文档.md`：最小回归 SQL、主键唯一、指标对账、行数校验等 |

## 核心准则：产物先行

直接落地 `docs/{需求}/测试文档.md`，按 [test-report.md](../../templates/test-report.md) 结构编写；包含可执行的验证 SQL（含分区过滤），失败时指明应回到 **dw-dev**（ETL/逻辑）或 **dw-model**（结构/口径文档）。

## 验证要点

1. 主键 / Grain 唯一性。
2. 关键指标与源逻辑或需求口径对账思路。
3. 分区过滤，避免全表扫描（与项目 ODPS 约束一致）。

