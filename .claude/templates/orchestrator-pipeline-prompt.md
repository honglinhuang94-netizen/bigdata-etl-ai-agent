# 主控子代理链 — 可复用提示模板

> version: 0.1.2
> last_updated: 2026-04-17
> **用途**：多份需求仅文档不同、**流程相同**时，每次只改 **【需求目录名】** 与 **【附件或说明】**，其余整段复制到 Claude Code 即可。

---

## 一行快捷（可选）

```text
按 .claude/templates/orchestrator-pipeline-prompt.md 全量流程执行：需求目录=【需求目录名】；材料=【附件或说明】。主控 agent_dw_orchestrator_strict；委派 type 须为 agent_dw_*。
```

---

## 全量提示（复制后替换两处占位符）

```text
你当前角色：主控 **agent_dw_orchestrator**（若本会话主代理已是 **agent_dw_orchestrator_strict**，则禁止在本线程 Write/Edit，全程用 Agent 工具委派）。

**固定流程**（与 `dw-workflow.md`、`.claude/agents/agent-dw-orchestrator.md`「需求接入与分派」一致；技能 Slash 仍为 `/dw-*`，**Agent 的 type 必须与 YAML name 一致，一律 `agent_dw_*`**）：

- **需求目录**：`docs/【需求目录名】/`
- **本次材料**：【附件或说明】（PDF/Word/Excel 路径可 @；或纯业务描述；或已有 md 路径）

请执行：

1. **T0**：确认 `docs/【需求目录名】/` 存在；输出需求摘要 + **子任务表（含 T0…T7）**；创建 `task_plan.md`。
2. **T0**：附件提取 → `【需求名】_T0.dm`（`agent_dw_requirement` 执行 T0）。
3. **T1**：`Agent(agent_dw_requirement)` — `/dw-requirement-analysis`（必要时 `/data-asset-search`）→ `需求分析报告.md`。
4. **T2**：`/dw-requirement-review` → `需求分析审查.md`（Blocker=0 才能进建模；草案授权按 workflow §1）。
5. **T3（建模）**：准入满足后 **`Agent(agent_dw_model)`** — **禁止**说「派发 `dw-model`」；子代理**内部**再执行 **`/dw-model`**（技能 `dw-model`）→ `数仓设计.md`、`src/*_DDL.sql`。
6. **T4**：`Agent(agent_dw_review)` — `/dw-review` **阶段一**。
7. **T5**：`Agent(agent_dw_dev)` — `/dw-dev`（须同轮执行阶段二）。
8. **T6**：`Agent(agent_dw_review)` — `/dw-review` **阶段二**（与 T5 同轮闭环，见 workflow §5）。
9. **T7**：`Agent(agent_dw_test)` — `/dw-test`（满足 §5.2 准入）。

**禁止**：使用 `dw-orchestrator`、`dw-model`、`agent-dw-model` 等作为 `Agent(...)` 的 type（应分别为 `agent_dw_orchestrator`、`agent_dw_model`）。

每步子代理结束后：
- 更新 `docs/【需求目录名】/task_plan.md`（标记当前阶段为 `[x]` 或 `[ ]`）
- **将 task_plan.md 全文作为本轮回复内容输出**，供前端/用户感知进度
- 根据已落盘文件决定下一委派；遇 `[未确认]` 与准入冲突时按 **workflow §1** 处理。
```

---

## 占位符说明

| 占位符 | 填什么 |
|--------|--------|
| **【需求目录名】** | `docs/` 下文件夹名，**不含** `docs/` 前缀；建议英文或下划线，与团队约定一致。 |
| **【附件或说明】** | 本需求与其他的**唯一差异**：附件路径、或业务一句话、或「沿用对话上文 PDF」。 |

---

## task_plan.md 维护约定

- **创建时机**：T0 开始时，在 `docs/{需求}/` 下创建 `task_plan.md`（模板：`.claude/templates/task_plan.md`）。
- **更新时机**：每个子阶段（T0…T7）完成后，**主控**更新对应行的状态为 `[x]`（已完成）或 `[ ]`（待执行），并补充更新时间与操作说明。
- **输出要求**：每次状态更新后，**主控须将 task_plan.md 全文作为对话消息输出**，用户/前端即可看到最新进度。
- **禁止**：不允许跳过 task_plan.md 直接跳阶段。

---

## 与 Slash `/dw-orchestrate` 的关系

在 Claude Code 中执行 **`/dw-orchestrate`** 时，模型应 **Read** 本文件并按用户当句补充的「目录名 + 材料」代入后执行；无需每次手写整段流程条文。
