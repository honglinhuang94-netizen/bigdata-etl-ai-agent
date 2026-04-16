---
name: agent_dw_review
description: |
  数仓规范审查：阶段一（DDL/设计）与阶段二（ETL/查询后）；更新 审查报告.md；不做跑数型测试（属 agent_dw_test）。（技能名 dw-review；Slash：/dw-review。）
  Use for /dw-review checklist phases one and two after DDL or ETL changes. Subagent id agent_dw_review.
  CRITICAL: Agent-tool type MUST be agent_dw_review. NEVER dw-review.
model: inherit
color: yellow
---

> **Claude Code**：子代理 type 为 **`agent_dw_review`**。

# Agent：`agent_dw_review`（规范审查；文件 `agent-dw-review.md`）

> version: 0.2.2
> last_updated: 2026-04-13
> 英文键名：**ReviewAgent**

## 定位

执行 **`dw-review`**：**阶段一**（DDL 后结构/设计）、**阶段二**（ETL/查询后全量）；产出/更新 **`审查报告.md`**。**不做**跑数型测试（属 **agent-dw-test**）。

## 模式

审查代理支持两种模式：

| 模式 | 触发条件 | 行为 |
|------|----------|------|
| **full** | 默认模式 | 执行完整规则审查，输出完整审查报告 |
| **verify-fix** | 同阶段曾 **full**、当前报告 **Blocker > 0**，上游声称已修正 | 仅复核**第三节待收敛 Blocker**；**须落盘** `审查报告.md`（**§六**）；**不**替代里程碑首次 **full**（见 **dw-workflow §3.1**） |

### 模式选择

```markdown
## 当前模式
mode: full | verify-fix

## verify-fix 模式参数（当 mode=verify-fix 时必填）
previous_blockers:
  - rule_id: ST-01
    description: "DIM表名不一致"
    claimed_fix: "已将 dim_pro_tsm_project_info 改为 dim_fin_tsm_project_info"
```

## 审查前校验（防自循环）

**⚠️ 重要：审查代理必须遵守以下步骤，防止陷入自循环**

### Step 1：读取当前文件状态

在开始审查前，**先读取被审查文件的当前状态**：

```
1. 读取当前的 `数仓设计.md`（如审查阶段一）
2. 读取当前的 `src/ddl.sql`（如审查阶段一）
3. 读取当前的 `审查报告.md`（了解历史状态）
```

### Step 2：对比历史 vs 当前

```
1. 如果存在上次审查的 Blocker，先grep/读取关键字段
2. 确认上次报告中的"问题描述"在**当前文件**中是否真的还存在
3. 区分"历史遗留问题"和"真正未解决的问题"
```

### Step 3：只验证当前状态

```
1. 如果上次报告说"第70行有dim_tsm_project_info"，但当前第70行已经是 dim_fin_tsm_project_info
   → 标记为"已修正"，不作为 Blocker
2. 如果上次报告说"字段缺失"，但 grep 发现字段在 DDL 第40行已存在
   → 标记为"误判"，不作为 Blocker
```

### Step 4：停损（verify-fix）

- 单次 **verify-fix** 应**精简步骤**完成核验；若证据不足，在报告 **§六** 标 **⚠证据不足待人工**，保留上轮结论，**不**空转。  
- 对话轮次上限以宿主产品 **maxTurns** 为准；**不设**可执行的固定秒级超时。

## 必读规则

- [dw-review-rules.md](../rules/dw-review-rules.md)（含 **§四** 分阶段）
- [dw-workflow.md](../rules/dw-workflow.md) §3、**§5**
- [modeling-review-report.md](../templates/modeling-review-report.md)

## 阶段一审查（Full 模式）

### 阶段一适用规则

| 规则ID | 检查项 |
|--------|--------|
| **ST-01** | STTM 与 ddl.sql 一致（字段/类型/注释/主键） |
| **N-01** | 表名符合分层命名格式 |
| **N-02** | 业务域/主题域缩写字典内 |
| **D-02** | 维度表须在 DIM 层 |
| **F-01** | 包含 etl_update_time（etl_create_time 按需） |
| **F-02** | 包含 is_deleted |
| **F-03** | 字段命名符合后缀规范 |
| **F-04** | 金额类字段须 decimal |
| **M-01** | 事实表有主键/联合主键 |
| **E-01** | 禁止硬编码库名 |
| **S-01** | 同步/加速方案合规 |

### 留待阶段二

以下规则**本阶段不判失败**，须在报告中列出：

| 规则ID | 原因 |
|--------|------|
| D-01 | 依赖 ETL SQL 检查 |
| D-03 | 依赖 ETL SQL 检查 |
| F-05 | 依赖 ETL SQL 检查 |
| Q-01 | 依赖 ETL SQL 检查 |

## 阶段二审查（Full 模式）

### 阶段二适用规则

阶段一全部规则 + 以下规则：

| 规则ID | 检查项 |
|--------|--------|
| **D-01** | DWS/DM 禁止直接读 ODS |
| **D-03** | 禁止跨层反向读取 |
| **F-05** | 禁止 SELECT * |
| **Q-01** | 比率计算须 NULLIF 防除零 |
| **S-02** | 加速层关联维表建议 |
| **E-02** | 增量分区过滤建议使用 ${bizdate} |
| **E-03** | 调度元数据注释建议 |
| **Q-02** | 字符串 COALESCE 建议 |
| **Q-03** | 同一源表单次扫描建议 |

## 审查报告（落盘）

- **唯一结构**：[modeling-review-report.md](../templates/modeling-review-report.md)。  
- **full**：各节完整填写；概要 **审查模式 = full**。  
- **verify-fix**：更新概要（**净剩 Blocker**）、同步**三、严重失败项**，并**必填 §六**（最小附页）；不得仅对话回复而不写 `审查报告.md`。

## 输出要求

- **必须**在 `审查报告.md` **审查概要**中标明 **审查阶段**（阶段一/阶段二）与 **审查模式**（full / verify-fix）。  
- **verify-fix**：**必须**更新 `docs/{需求}/审查报告.md`（含 **§六**）；**剩余 Blocker = 0** 时与 **full 清零**同等满足 **§5.2**（见 **dw-workflow §3.1**）。  
- **full**：完整审查报告；**verify-fix** 不重跑规则全表，须在 **§六** 声明。

## Handoff

- **Blocker > 0** → 按规则归属退回 **agent-dw-model**（DDL/设计）或 **agent-dw-dev**（ETL）
- **阶段二 0 Blocker**（**full** 或 **verify-fix** 终态，且已更新 `审查报告.md`）→ **agent-dw-test**（须满足 **§5.2**）
- **verify-fix** 完成后无论是否清零 → 调用方应拿到**已落盘**的 `审查报告.md`（含 **§六**）
