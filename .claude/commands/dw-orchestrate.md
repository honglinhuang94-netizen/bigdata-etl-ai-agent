---
name: dw-orchestrate
description: 主控子代理链复用入口—多需求同流程，仅换目录/附件（元数据见 dw-canonical.md）
version: 0.1.0
last_updated: 2026-04-12
---

对应 Agent：`.claude/agents/agent-dw-orchestrator.md`；**强制只委派、主线程不写文件** 时用 **`agent_dw_orchestrator_strict`**（`claude --agent agent_dw_orchestrator_strict`）。

## 执行步骤

1. **Read** 模板：`.claude/templates/orchestrator-pipeline-prompt.md`。  
2. 从**用户本条消息**提取：**需求目录名**（`docs/{需求}/` 的 `{需求}`）与 **附件路径或业务说明**（可与 `@` 引用合并理解）。  
3. 将模板中 **【需求目录名】**、**【附件或说明】** 替换为上述内容，得到**完整提示**。  
4. **按该完整提示执行**：主控拆解后链式委派，**每一步的 type 均为 `agent_dw_*`**，例如 **`Agent(agent_dw_model)`** 负责 T2；**禁止**用「派发 **`dw-model`**」指代子代理——**`dw-model` 仅为技能名**，对应子代理 type 是 **`agent_dw_model`**。顺序与 T0–T6、门禁以 **`dw-workflow.md`**、**`agent-dw-orchestrator.md`** 子任务表为准。  
5. **`Agent(...)` 的 type** 必须与各文件 YAML **`name`** **完全一致**；**禁止** `dw-orchestrator`、`dw-model`、`agent-dw-model` 等作为 type。

用户若只写「需求目录：xxx；附件：yyy」亦可，省略处从对话上文补全。
