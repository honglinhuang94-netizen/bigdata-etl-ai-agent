# CLAUDE.md

> version: 0.2.1
> last_updated: 2026-04-12

数仓智能建设系统，支持中文自然语言交互。

## 协作规范索引（只引用，不重复维护表）

| 主题 | 唯一数据源 |
|------|------------|
| **元数据总入口**（产物路径、Slash 命令、技能版本、模板路径、依赖、确认节点、业务域数据源） | `.claude/rules/dw-canonical.md` |
| **给人看的流程与操作**（端到端导读、技能说明、FAQ） | `USAGE.md` |
| **流程政策**（建模准入、草案、产物先行、审查闭环、**§5 开发与测试强制门禁**、触发优先级） | `.claude/rules/dw-workflow.md` →「流程政策」 |
| **需求分析补充**（新表第十章、待确认闭环细则） | `.claude/rules/dw-requirement-supplement.md` |
| **审查规则 ID** | `.claude/rules/dw-review-rules.md`（含分阶段 §四） |
| **分层/命名/SQL/DQC 等工程技术** | `.claude/rules/dw-common.md` |
| **多角色 Agent（按工种收窄技能；文件命名 `agent-dw-*`）** | `.claude/agents-README.md`（索引）；定义在 `.claude/agents/agent-dw-*.md` |

**Claude Code 子代理**：`Agent(...)` / `claude --agent` 的 **type 必须与**各文件 YAML **`name`** 一致（如 **`agent_dw_orchestrator`**），**禁止**使用 `dw-orchestrator` 等从文件名误推的缩写（会报 *Agent type not found*）。详见 **`agents-README.md`** 故障说明。

## 交互准则 (Interaction Guidelines)

**核心原则：产物先行，先做后问。**

1.  **主动输出**：在需求分析、建模设计等阶段，完成逻辑梳理后必须**立即执行**文件写入动作（如输出报告、生成 SQL）。禁止询问“是否需要输出？”或“是否可以建表？”。
2.  **引导确认**：将确认动作放在产物落地之后。例如：“需求分析报告已生成至 `docs/{需求}/`，请查阅并确认待确认项”。
3.  **流程驱动**：默认用户希望尽快得到结果；**是否允许进入建模**以 `dw-workflow.md` 流程政策 §1 为准。

> **Slash 命令、产物路径、技能版本**：见 `dw-canonical.md`，本文件不列重复表格。

## 文件处理规则

**遇到PDF/Word/Excel等文件时，必须先检查并调用对应的document-skills技能。**

| 文件类型 | 必须调用的技能 |
|---------|--------------|
| PDF | document-skills:pdf |
| Word (.docx) | document-skills:docx |
| Excel (.xlsx) | document-skills:xlsx |
| PPT (.pptx) | document-skills:pptx |

**错误做法**：直接用Read工具读取二进制文件
**正确做法**：先调用对应的document-skills技能，用技能中的工具（如pdfplumber）提取内容

**需求文档复用规则**：
1. 需求分析开始时，提取原始文档内容存入 `docs/{需求}/需求原始内容.md`
2. 后续所有技能直接读取 `需求原始内容.md`，不再重复调用文档技能读取原始文件
