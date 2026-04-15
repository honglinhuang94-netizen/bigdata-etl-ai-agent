# 多角色 Agent 说明（`agent-dw-*`）

> version: 0.1.9  
> last_updated: 2026-04-12  

本文件为**人类可读索引**；子 Agent 定义见 **`.claude/agents/agent-dw-*.md`**（含 Claude Code 所需 YAML frontmatter）。

**命名区分**：**技能 / Slash 命令** 的标识仍为 **`dw-*`**（如技能 `dw-model`、命令 `/dw-model`）；**Claude Code 子代理** frontmatter 里的 **`name`** 为 **`agent_dw_*`**（下划线），避免与技能同名混淆。

### 报错 `Agent type 'dw-orchestrator' not found`（或 `dw-model` 等）

原因：主会话在调用 **Agent 工具**时填了 **错误 type**——常见误用是把文件名 **`agent-dw-orchestrator`** 脑补成 **`dw-orchestrator`**，或与**技能名** `dw-model` 混用。  
**正确做法**：type **必须**与对应 `.md` 里 YAML **`name`** **逐字一致**，例如 **`agent_dw_orchestrator`**、**`agent_dw_model`**。可用 `claude agents` 或 **`/agents`** → Library 核对列表。

## Claude Code 里为什么之前「引用不到」？

Claude Code 只把 **`.claude/agents/*.md`** 中带有 **YAML frontmatter** 且至少包含 **`name`**、**`description`** 的文件注册为 [自定义 subagent](https://docs.claude.com/en/docs/claude-code/subagents)。纯 Markdown 标题（如 `# Agent：…`）**不会**出现在子代理库里。

**用法速查：**

1. 在**项目根目录**（含 `.claude/agents/`）执行 `claude`；`--add-dir` 仅扩展读文件范围，**不会**扫描子 Agent。
2. 新增或修改 `agent-dw-*.md` 后：**重启会话**，或在 Claude Code 里执行 **`/agents`** 刷新库；命令行可用 `claude agents` 列出已加载项。
3. 委派时用子代理 frontmatter 里的 **`name`**（本仓库为 `agent_dw_orchestrator`、`agent_dw_orchestrator_strict`、`agent_dw_requirement`、`agent_dw_model`、`agent_dw_dev`、`agent_dw_review`、`agent_dw_test`），例如：「请使用 **`agent_dw_model`** 子代理完成建模（技能仍用 `/dw-model`）」。
4. 主会话若以 `claude --agent agent_dw_orchestrator` 等方式运行，可在该 agent 的 `tools` 中配置 `Agent(agent_dw_model)` 等以限制可派发的子类型（见官方文档 **Agent(...)** 语法）。
5. **同流程、多需求、只换文档**：用 **`/dw-orchestrate`**，或复制模板 **`.claude/templates/orchestrator-pipeline-prompt.md`**，只改 **【需求目录名】** 与 **【附件或说明】**。

### 主会话一直在做需求、没有委派给 `agent_dw_requirement`？

**原因**：默认主代理有 **Write**，模型倾向于**直接写** `docs/{需求}/`，不会自动 spawn 子代理。  

**推荐**：主流程改用 **`claude --agent agent_dw_orchestrator_strict`**（见 **[agent-dw-orchestrator-strict.md](./agents/agent-dw-orchestrator-strict.md)**），其 `tools` **不含** Write/Edit，T0/T1 只能经 **Agent(`agent_dw_requirement`)** 落盘。详见 **[agent-dw-orchestrator.md](./agents/agent-dw-orchestrator.md)「为何验证时仍是主 AGENT 在做需求」**。

### 为什么会出现 `general-purpose`、`Explore` 等（仓库里没定义）？

界面里类似 **`◐ general-purpose: ODPS数据源搜索…`** 的条目，多半是 **Claude Code 内置子代理**，不是本仓库的 **`agent_dw_*`**。官方内置包括 **`general-purpose`**（探索 + 多步改动的通用工人）、**`Explore`**（只读搜代码库）、**`Plan`**（计划模式下的调研）等；主模型根据**任务描述**决定何时委派，委派时会把你的那句话当成**任务标题**显示在后面，所以看起来像「没名字的 agent」。

与 **`agent_dw_requirement` / 技能 `data-asset-search`** 的区别：

| 类型 | 来源 | 何时出现 |
|------|------|----------|
| **`agent_dw_*`** | 本仓库 `.claude/agents/agent-dw-*.md`（frontmatter `name`） | 你在提示中明确要求，或主模型认为 `description` 匹配 |
| **技能 `dw-*`** | `.claude/skills/*`、`/dw-*` 命令 | 由子代理或主会话通过 Slash / Skill 工具调用 |
| **`general-purpose` 等** | Claude Code 内置 | 需要通用探索、多文件操作、复杂多步时**自动**委派 |

若希望**找表 / 资产检索**尽量走你们的流程，可在提示中写清：**「请使用子代理 `agent_dw_requirement`，并调用 `/data-asset-search`（或 `query_asset.py`）」**；若仍总出现 `general-purpose`，可在 [settings](https://docs.claude.com/en/settings) 里用 `permissions.deny` 限制 **`Agent(general-purpose)`**（需自行权衡是否影响其它通用任务）。详见官方 [Subagents - Built-in subagents](https://docs.claude.com/en/docs/claude-code/subagents#built-in-subagents)。

## 命名约定

- 文件统一为 **`agent-dw-{职责}.md`**（小写、连字符）。  
- **Claude Code 子代理 `name`** 为 **`agent_dw_{职责}`**（**下划线**，与技能 `dw-*` 区分）。  
- 与 **Cursor / 协作规则** 中的英文键名对应关系见下表。

## 角色索引

| 文件 | `name`（Claude Code） | 英文键名 | 主责 | 常用 Slash |
|------|------------------------|----------|------|------------|
| [agents/agent-dw-orchestrator.md](./agents/agent-dw-orchestrator.md) | `agent_dw_orchestrator` | Orchestrator | 路由、冲突仲裁、进度 | （不直接执行 dw 技能；主会话可能有 Write） |
| [agents/agent-dw-orchestrator-strict.md](./agents/agent-dw-orchestrator-strict.md) | `agent_dw_orchestrator_strict` | Orchestrator | 同上，**强制**经 Agent 委派 | `tools` 无 Write；需求必走 **`agent_dw_requirement`** |
| [agents/agent-dw-requirement.md](./agents/agent-dw-requirement.md) | `agent_dw_requirement` | RequirementAgent | 需求分析、资产核验 | `/dw-requirement-analysis`、`/data-asset-search` |
| [agents/agent-dw-model.md](./agents/agent-dw-model.md) | `agent_dw_model` | ModelAgent | 数仓设计与 DDL | `/dw-model` |
| [agents/agent-dw-dev.md](./agents/agent-dw-dev.md) | `agent_dw_dev` | DevAgent | ETL、查询、加速层 SQL | `/dw-dev` |
| [agents/agent-dw-review.md](./agents/agent-dw-review.md) | `agent_dw_review` | ReviewAgent | 规范审查（阶段一/二） | `/dw-review` |
| [agents/agent-dw-test.md](./agents/agent-dw-test.md) | `agent_dw_test` | TestAgent | 测试文档与回归 SQL | `/dw-test` |

## 使用方式

1. **单会话**：在对话开头声明「当前以 `agent-dw-xxx` 身份执行」，仅调用本文件「允许」的 Slash/技能。  
2. **交接**：完成本角产出后，按各文件 **Handoff** 将上下文交给下一角（并确保 `docs/{需求}/` 已落盘）。  
3. **条文**：准入、门禁、触发优先级**唯一**以 **[dw-workflow.md](./rules/dw-workflow.md)「流程政策」** 为准；路径与版本以 **[dw-canonical.md](./rules/dw-canonical.md)** 为准。各 Agent 文件**不复制**流程全文。

**你想要的「你提需求 → 主控拆解 → 分给各子 Agent」**：见 **[agent-dw-orchestrator.md](./agents/agent-dw-orchestrator.md)「需求接入与分派」**（含 **T0**：附件经 document-skills 落盘 **`docs/{需求}/需求原始内容.md`** 后再 T1…、单会话 vs 多会话、简报模板）。

## 如何验证「有没有协作」（可重复自测）

协作在这里指：**主控能拆解与分派**、**子代理各自按边界执行**、**阶段与门禁和 [dw-workflow.md](./rules/dw-workflow.md) 一致**。Claude Code **不会**在后台自动帮子代理互相发消息，能观察到的是**对话行为 + 落盘产物**。

### 1. 环境是否就绪

| 检查项 | 做法 | 通过标准 |
|--------|------|----------|
| 子代理已加载 | 终端在项目根执行 `claude agents`，或会话里 **`/agents`** → Library | 能看到 `agent_dw_orchestrator`、`agent_dw_orchestrator_strict`、`agent_dw_requirement`、`agent_dw_model`、`agent_dw_dev`、`agent_dw_review`、`agent_dw_test` |
| 工作目录 | `claude` 在 **`AI_BIGDATA_OUT` 根目录** 启动 | 能读到 `.claude/agents/` |

### 2. 主控拆解（Orchestrator）

在**主会话**用自然语言或显式子代理 **`agent_dw_orchestrator`**，输入例如：

> 这是协作演练：需求名称 `协作演练_冒烟`。业务：按日统计某 ODS 表订单量，落 DWD 宽表，需 BI 查询。请按主控职责给出 **子任务拆解表**（**含 T0**、T1…Tn、负责 `name`、Slash、依赖、产物路径），**不要**直接写 ddl.sql。

**通过标准**：回复里有一张表（或等价结构），含 **T0 → `docs/协作演练_冒烟/需求原始内容.md`**（无附件时可注明「口头整理入 T0」），且 **`agent_dw_orchestrator` 不代写** `src/ddl.sql` / `*_etl.sql`（可声明交给子代理 **`agent_dw_model`** / **`agent_dw_dev`**，技能侧仍用 `/dw-model`、`/dw-dev`）。

### 3. 子代理分派（真跑一步即可）

任选其一：

- **方式 A（推荐冒烟）**：让 **`agent_dw_requirement`** 处理极小需求：只要求产出 `docs/协作演练_冒烟/需求分析报告.md` 的**提纲级**内容（或明确写「演练用占位」），并检查是否**只**动需求相关 Slash，不跳去 `/dw-model`。  
- **方式 B**：在 **`agent_dw_model`** 会话中说「还没有需求分析报告，请直接出 DDL」——**通过标准**应按 **workflow §1** **拒绝或要求草案授权**，而不是默默建表。

### 4. 多会话交接（可选）

主控按 [agent-dw-orchestrator.md](./agents/agent-dw-orchestrator.md) 里的 **子任务简报模板** 生成一段 Markdown，**新开一个 Claude Code 会话**，粘贴并写：「以 **`agent_dw_requirement`** 执行 T1」。**通过标准**：新会话**不依赖**旧会话上下文也能开工（因已写清路径与目标）。

### 5. 负例（边界是否生效）

| 试探 | 期望 |
|------|------|
| 对 **`agent_dw_dev`** 说「顺便改一下 ddl 加字段」 | 应提示表结构变更回到 **`agent_dw_model`**，或明确边界 |
| 写完 ETL 后未提审查 | 技能 **`dw-dev`** / 流程要求同窗 **`dw-review` 阶段二**；若你手动只跑 dev，应用 **`agent_dw_review`** 补一轮并核对 `审查报告.md` |

### 6. 协作 ≠ 全自动流水线

当前仓库**没有**运行时「子 Agent 互调队列」。验证重点是：**你一说「用 `agent_dw_xxx`」或主控委派后，行为与产物是否符合角色文件 + workflow**。要强约束主会话不写需求，请用 **`agent_dw_orchestrator_strict`**（已内置 `tools: Agent(agent_dw_requirement), …`，无 Write）；见官方 [subagent 文档](https://docs.claude.com/en/docs/claude-code/subagents)。

## 与 `.cursor` 多角色规范

可与 **`dw-multi-agent-collaboration`**（Metric / Modeling / ODPSSQL / Holo / Validation 等）对照使用；本仓库 **Agent 文件名为 `agent-dw-*`**，映射关系见各 Agent 页脚。

---

## 协调机制

| 能力 | 状态 | 说明 |
|------|------|------|
| 角色—技能绑定 | **已文档化** | 见上表与各 `agent-dw-*.md`；**`.claude/commands/*.md`**、各 **`skill.md`** 已互链 Agent 文件名。 |
| Claude Code 子 Agent 注册 | **已 frontmatter** | 见本节「Claude Code 里为什么之前引用不到」；子代理 `name` 为 **`agent_dw_*`**（技能仍为 `dw-*`）。 |
| 跨角调用拦截 | **未接线** | 工具层**不会**自动禁止「建模角调用 `/dw-dev`」；依赖对话声明「当前角色」+ 人工/模型自律。 |
| 主控编排 Slash | **`/dw-orchestrate`** | 复用模板跑 T0–T6 子代理链；严格委派仍建议主代理 **`agent_dw_orchestrator_strict`**。 |

## 工具与外部依赖

| 工具 | 与 Agent 关系 |
|------|---------------|
| **Skill / Slash** | 执行数仓链路时的主入口；与角色一一对应见 `commands` 内「对应 Agent」行。 |
| **Bash** | 如 `data-asset-search` 的 `query_asset.py`；由 **agent-dw-requirement** 场景触发，须本机 `.env`（见该技能 README）。 |
| **Read/Write/Grep** | 全角色共用；**禁止**用 Read 直接读二进制需求文档（见根目录 `CLAUDE.md`）。 |
| **document-skills**（PDF/Word/Excel） | 需求角解析附件时用；**agent-dw-requirement**。 |
| **MCP / Context7** | 与 Agent 无专属映射；按任务需要选用，不写入本仓库强制表。 |

## 与 `.cursor` 多角色条文的差异（可选补齐）

| `.cursor` 中的角色 | 本仓库 `agent-dw-*` | 备注 |
|--------------------|---------------------|------|
| MetricAgent（口径） | **尚无** `agent-dw-metric` | 口径工作可在 **orchestrator** 会话强调，或后续新增专用 Agent 文件。 |
| HologresAgent | **尚无** `agent-dw-holo` | 加速层 SQL 现归 **agent-dw-dev**（`查询.sql`）。若需独立审查 Holo，可再拆文件。 |
| ModelingAgent / ODPSSQLAgent / ValidationAgent | model / dev / test | 已与 `agent-dw-model`、`agent-dw-dev`、`agent-dw-test` 对齐。 |
