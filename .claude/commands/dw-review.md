---
name: dw-review
description: 数仓规范审查—分阶段；模式 full / verify-fix（§3.1）；dw-dev 后同轮阶段二第一次须 full（§5.1）。版本以 dw-canonical 为准。
version: 0.2.2
last_updated: 2026-04-13
---
对应 Agent：`.claude/agents/agent-dw-review.md`。

使用 Skill 工具调用 **dw-review**：默认按产物自动选阶段一或阶段二；用户可说「全量审查」强制阶段二。**verify-fix**：在同阶段曾执行 **full**、当前 `审查报告.md` 仍有 Blocker、上游已修正时，仅复核第三节待收敛项，并**落盘**更新模板 **§六**（见 `dw-workflow.md` §3.1、`dw-review-rules.md` §4.5）。
