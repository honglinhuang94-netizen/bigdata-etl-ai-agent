# 主控子代理链 — 可复用提示模板

> version: 0.1.1  
> last_updated: 2026-04-12  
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

1. 输出简短需求摘要 + 确认 `docs/【需求目录名】/` + **子任务表（含 T0…T6）**。
2. **T0/T1**：`Agent(agent_dw_requirement)` — document-skills → `需求原始内容.md`；再 `/dw-requirement-analysis`（必要时 `/data-asset-search`）。
3. **T2（建模）**：准入满足后 **`Agent(agent_dw_model)`** — **禁止**说「派发 `dw-model`」；子代理**内部**再执行 **`/dw-model`**（技能 `dw-model`）→ `数仓设计.md`、`src/ddl.sql`。
4. **T3**：`Agent(agent_dw_review)` — `/dw-review` **阶段一**。
5. **T4**：`Agent(agent_dw_dev)` — `/dw-dev`。
6. **T5**：`Agent(agent_dw_review)` — `/dw-review` **阶段二**（与 T4 同窗闭环，见 workflow §5）。
7. **T6**：`Agent(agent_dw_test)` — `/dw-test`（满足 §5.2 准入）。

**禁止**：使用 `dw-orchestrator`、`dw-model`、`agent-dw-model` 等作为 `Agent(...)` 的 type（应分别为 `agent_dw_orchestrator`、`agent_dw_model`）。

每步子代理结束后，你根据 `docs/【需求目录名】/` 下已落盘文件决定下一委派；遇 `[未确认]` 与准入冲突时按 **workflow §1** 处理。
```

---

## 占位符说明

| 占位符 | 填什么 |
|--------|--------|
| **【需求目录名】** | `docs/` 下文件夹名，**不含** `docs/` 前缀；建议英文或下划线，与团队约定一致。 |
| **【附件或说明】** | 本需求与其他的**唯一差异**：附件路径、或业务一句话、或「沿用对话上文 PDF」。 |

---

## 与 Slash `/dw-orchestrate` 的关系

在 Claude Code 中执行 **`/dw-orchestrate`** 时，模型应 **Read** 本文件并按用户当句补充的「目录名 + 材料」代入后执行；无需每次手写整段流程条文。
