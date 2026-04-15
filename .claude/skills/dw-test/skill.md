---
name: dw-test
description: |
  数仓测试与验证技能。触发词示例：测试、回归、验证 SQL、对账、主键唯一、指标口径校验、测试文档。
  产出 docs/{需求}/测试文档.md（验证 SQL、用例、结果占位）；须基于已定稿或用户指定范围的设计与 SQL。
  准入：须满足流程政策 §5.2（阶段二 0 Blocker 或纯 DDL 时阶段一 0 Blocker）；否则拒绝正式落盘，除非用户「带风险测试」授权。
version: "0.1.1"
last_updated: 2026-04-12
---

> 多角色：默认由 **[agent-dw-test.md](../../agents/agent-dw-test.md)** 执行；Claude Code **`name`：`agent_dw_test`**。

# 数仓测试与验证

> [dw-common.md](../../rules/dw-common.md) · [dw-canonical.md](../../rules/dw-canonical.md) · [dw-workflow.md](../../rules/dw-workflow.md)「流程政策」  
> 模板：[test-report.md](../../templates/test-report.md)

## 职责边界

| 技能 | 产出 |
|------|------|
| **dw-review** | 规范审查 `审查报告.md`（非跑数；**阶段二** 与测试衔接） |
| **本技能** | `测试文档.md`：最小回归 SQL、主键唯一、指标对账、行数校验等 |

## 前置校验（**强制门禁**，见 **dw-workflow §5.2**）

- **必须**：`需求分析报告.md`、`数仓设计.md`、`src/ddl.sql`；验证范围含已存在的 ETL/查询。  
- **门禁**：`src/` 下**有** `*_etl.sql` 或 `查询.sql` → `审查报告.md` 须为**最近一次阶段二**且 **Blocker=0**。**无**上述脚本（纯 DDL）→ 须**最近一次阶段一**且 **Blocker=0**。  
- **不满足**：**不得**写入正式 `测试文档.md`；仅可提示缺口。例外：用户**当前对话**明确 **「带风险测试」**，且文首 **带风险测试声明**（与 §1 草案授权同级）。

## 核心准则：产物先行

直接落地 `docs/{需求}/测试文档.md`，按 [test-report.md](../../templates/test-report.md) 结构编写；包含可执行的验证 SQL（含分区过滤），失败时指明应回到 **dw-dev**（ETL/逻辑）或 **dw-model**（结构/口径文档）。

## 验证要点（摘要）

1. 主键 / Grain 唯一性。  
2. 关键指标与源逻辑或需求口径对账思路。  
3. 分区过滤，避免全表扫描（与项目 ODPS 约束一致）。

## 落地后提示

请用户在实际环境执行验证 SQL 并回填结果；未清零 Blocker 时提醒勿当作上线终验。
