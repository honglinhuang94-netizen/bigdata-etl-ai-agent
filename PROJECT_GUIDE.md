# 数仓智能建设系统 项目指南

> version: 1.0.0
> last_updated: 2026-04-15

本文档详细说明项目中每个文件的主要内容和用途，以及如何进行更改。

---

## 一、项目概述

本项目（`DW_AGENT_DEV`）为数仓智能建设系统，支持中文自然语言交互，自动化完成从需求分析到数仓建模、ETL 开发、规范审查和测试验证的全流程。

### 核心工作流

```
需求文档 → 需求分析报告 → 数仓设计 + DDL → ETL/查询脚本 → 规范审查 → 测试验证
```

---

## 二、根目录文件

### 2.1 `CLAUDE.md`

**用途**：Claude Code 主会话的入口配置文件，定义项目级协作规范。

**主要内容**：
- 项目简介（数仓智能建设系统）
- 协作规范索引（指向 `.claude/rules/` 下的各类规则文件）
- 交互准则（产物先行、先做后问）
- 文件处理规则（PDF/Word/Excel/PPT 必须用 document-skills 提取）

**如何更改**：
- 一般不需修改
- 如需新增规范索引，添加到「协作规范索引」表格中，并确保引用的规则文件已存在
- 版本号变更时更新 `version` 和 `last_updated`

### 2.2 `README.md`

**用途**：GitLab 默认的说明文档。

**如何更改**：
- 可替换为项目介绍、使用说明等
- 本系统实际使用文档为 `CLAUDE.md` 和 `USAGE.md`

---

## 三、`.claude/` 目录结构

```
.claude/
├── agents/              # 多角色 Agent 定义
├── commands/            # Slash 命令定义
├── rules/               # 核心规则文件（强制规范）
├── skills/              # 技能定义
└── templates/            # 文档模板
```

---

## 四、`.claude/rules/` — 核心规则文件

> **修改优先级**：高，这些是项目的强制规范，修改需谨慎。

### 4.1 `dw-canonical.md` — 元数据单一入口

**用途**：所有路径、命令、技能版本、产物目录、依赖节点的**唯一数据源**。

**主要章节**：
- Slash 命令与技能映射表
- 技能版本表
- 产物目录表
- 业务域与默认数据源
- 模板与规则文件路径
- 技能调用依赖图
- 确认节点类型

**如何更改**：
| 变更内容 | 修改位置 |
|---------|---------|
| 新增 Slash 命令 | 插入「Slash 命令与技能映射表」 |
| 技能版本升级 | 同步修改「技能版本表」与对应 `skill.md` 的 `version` |
| 新增产物类型 | 插入「产物目录表」 |
| 路径/模板变更 | 修改「模板与规则文件路径表」 |
| 依赖关系变化 | 更新「技能调用依赖表」 |

> **注意**：`CLAUDE.md`、`USAGE.md`、各 `skill.md` **禁止**重复维护本文件中的同类表格，须引用本文件。

### 4.2 `dw-workflow.md` — 流程政策

**用途**：定义需求→建模→开发→审查→测试的全流程政策，是跨技能流程的**唯一事实来源**。

**主要章节**：
- §1 需求分析→建模准入（完整准入/草案准入/拒绝准入）
- §2 建模阶段产物先行规则
- §3 审查与修正闭环（分阶段 full/verify-fix）
- §4 技能触发优先级
- §5 开发与测试强制门禁

**如何更改**：
- 流程准入条件变更 → 修改 §1 表格
- 审查模式调整 → 修改 §3.1
- 门禁规则变更 → 修改 §5
- 版本更新后同步 `version` 和 `last_updated`

### 4.3 `dw-common.md` — 公共技术规范

**用途**：分层架构、表命名、字段命名、数据类型、调度依赖、数据质量的**强制规范**。

**主要章节**：
- §一 分层架构强制规范（ODS/DIM/DWD/DWS/DM/加速层）
- §二 表命名强制规范
- §三 字段强制规范
- §四 维度建模强制规范
- §五 分区与生命周期
- §六 环境与参数化
- §七 调度依赖与DQC
- §八 存量表变更

**如何更改**：
- 新增/修改分层规则 → §一
- 新增/修改命名规范 → §二/§三
- 新增/修改技术规范 → 对应章节
- 本文件是 `dw-review-rules.md` 的规则正文，修改后需同步通知

### 4.4 `dw-review-rules.md` — 审查规则

**用途**：定义规范审查的规则 ID、分级（Blocker/Warning）、分阶段审查范围。

**主要章节**：
- §一 规则ID与条款映射（Blocker/Warning列表）
- §二 审查执行逻辑（校验方法）
- §三 分阶段审查（阶段一/阶段二的具体规则）
- §四 verify-fix 模式定义

**如何更改**：
- 新增 Blocker → 在 §一对应位置插入规则ID，并更新 §三
- 规则正文变更 → 修改 `dw-common.md`（规则唯一数据源），本文只更新映射
- 阶段适用性变更 → 修改 §三对应章节

### 4.5 `dw-requirement-supplement.md` — 需求分析补充规范

**用途**：新表源系统物理依据判定、待确认项闭环细则。

**主要章节**：
- §一 新表源系统物理依据（强制动作、触发条件）
- §二 待确认项闭环（检查清单、确认流程）

**如何更改**：
- 新表判定逻辑变更 → 修改 §一
- 待确认项格式调整 → 修改 §二表格格式
- 注意：不重复定义流程政策（以 `dw-workflow.md` 为准）

---

## 五、`.claude/templates/` — 文档模板

### 5.1 `requirement-report.md` — 需求分析报告模板

**用途**：生成 `docs/{需求}/需求分析报告.md` 的标准格式。

**主要章节**：
- 业务背景、业务域与主题域
- 分析维度与展现属性
- 业务粒度(Grain)
- 指标口径与全局过滤
- 调度周期
- 数据项映射
- 涉及表结构（存量资产核验）
- ⚠️ 待确认项
- 源系统物理依据（新表专用第十章）

**如何更改**：
- 模板格式调整 → 直接编辑模板文件
- 需同步更新 `dw-canonical.md` 中的模板版本

### 5.2 `modeling-report.md` — 数仓设计模板

**用途**：生成 `docs/{需求}/数仓设计.md` 的标准格式。

**主要章节**：
- 分层架构
- STTM矩阵（Source-to-Target Mapping）
- 表结构说明
- 物理同步方案
- 调度配置
- ⚠️ 建模阶段确认事项

**如何更改**：
- 模板格式调整 → 直接编辑模板文件
- 需同步更新 `dw-canonical.md` 中的模板版本

### 5.3 `modeling-review-report.md` — 审查报告模板

**用途**：生成 `docs/{需求}/审查报告.md` 的标准格式。

**主要章节**：
- 审查概要（阶段、模式、结果、Blocker数）
- 留待阶段二清单
- 严重失败项(Blocker)表
- 建议优化项(Warning)表
- 规则检查明细
- verify-fix最小附页

**如何更改**：
- 模板格式调整 → 直接编辑模板文件
- 需同步更新 `dw-canonical.md` 中的模板版本

### 5.4 `test-report.md` — 测试文档模板

**用途**：生成 `docs/{需求}/测试文档.md` 的标准格式。

**如何更改**：
- 模板格式调整 → 直接编辑模板文件
- 需同步更新 `dw-canonical.md` 中的模板版本

### 5.5 `ddl-header.md` — DDL文件头模板

**用途**：所有 `src/*.sql` 文件头部的标准注释格式。

**如何更改**：
- 模板格式调整 → 直接编辑模板文件
- 需同步更新 `dw-canonical.md` 中的模板版本

### 5.6 `checklist-modeling.md` — 建模检查清单

**用途**：建模过程中的自检清单。

**如何更改**：
- 清单项调整 → 直接编辑模板文件

### 5.7 `orchestrator-pipeline-prompt.md` — 主控链复用提示

**用途**：`/dw-orchestrate` 命令的模板，用于多需求编排。

**如何更改**：
- 模板格式调整 → 直接编辑模板文件

---

## 六、`.claude/skills/` — 技能定义

每个技能目录下包含 `skill.md`，定义该技能的版本、步骤、产出。

### 6.1 技能列表

| 技能目录 | 技能名 | 主要职责 |
|---------|--------|---------|
| `dw-requirement-analysis/` | 需求分析 | 需求文档提取、T0处理、待确认项梳理 |
| `dw-model/` | 数仓建模 | 数仓设计、DDL编写 |
| `dw-dev/` | 数仓开发 | ETL、查询脚本、加速层SQL |
| `dw-review/` | 规范审查 | 阶段一/阶段二审查、Blocker清单 |
| `dw-test/` | 测试验证 | 测试文档、回归SQL |
| `data-asset-search/` | 数据资产搜索 | Hive/ODPS表检索 |

### 6.2 技能文件结构

```
skills/
└── {技能名}/
    ├── skill.md          # 技能主定义
    ├── README.md        # 技能说明（如有）
    └── scripts/          # 脚本目录（如有）
```

### 6.3 如何更改技能

1. 打开对应 `skill.md`
2. 更新 `version`（格式：`主.次.修订`）
3. 更新 `last_updated`（格式：`YYYY-MM-DD`）
4. 修改技能步骤或说明
5. **同步**：`dw-canonical.md` 中的「技能版本表」必须同步更新

---

## 七、`.claude/commands/` — Slash 命令

| 命令文件 | 对应技能 | 用途 |
|---------|---------|------|
| `dw-requirement-analysis.md` | dw-requirement-analysis | `/dw-requirement-analysis` |
| `dw-model.md` | dw-model | `/dw-model` |
| `dw-dev.md` | dw-dev | `/dw-dev` |
| `dw-review.md` | dw-review | `/dw-review` |
| `dw-test.md` | dw-test | `/dw-test` |
| `data-asset-search.md` | data-asset-search | `/data-asset-search` |
| `dw-orchestrate.md` | — | `/dw-orchestrate`（编排） |
| `bai-du-search.md` | bai-du-search | 百度搜索 |

### 如何更改命令

1. 打开对应命令文件
2. 更新 `version`（须与技能 `skill.md` 中的 `version` 一致）
3. 更新 `last_updated`
4. 修改 `description` 或 prompt 内容

> **注意**：命令文件的 `version` 须与技能版本保持同步。

---

## 八、`.claude/agents/` — 子代理定义

> 注意：Agent type 必须与文件 YAML frontmatter 中的 `name` 一致。

| Agent文件 | name | 主责 |
|-----------|------|------|
| `agent-dw-orchestrator.md` | `agent_dw_orchestrator` | 主控路由、冲突仲裁 |
| `agent-dw-orchestrator-strict.md` | `agent_dw_orchestrator_strict` | 强制委派模式（T0/T1必须经Agent） |
| `agent-dw-requirement.md` | `agent_dw_requirement` | 需求分析 |
| `agent-dw-model.md` | `agent_dw_model` | 数仓建模 |
| `agent-dw-dev.md` | `agent_dw_dev` | ETL开发 |
| `agent-dw-review.md` | `agent_dw_review` | 规范审查 |
| `agent-dw-test.md` | `agent_dw_test` | 测试验证 |

### 如何更改 Agent

1. 打开对应 Agent 文件
2. 确认 YAML frontmatter 中的 `name` 与调用时使用的 type 一致
3. 修改 `description`、工具列表等
4. 重启 Claude Code 会话使更改生效

> **常见错误**：`Agent type 'dw-orchestrator' not found` — 原因：type 应该是 `agent_dw_orchestrator`（下划线），而不是文件名中的连字符。

---

## 九、`docs/{需求}/` — 需求交付物目录

每个需求目录下的标准产物结构：

```
docs/{需求名称}/
├── 需求原始内容.md      # T0：从附件提取的原文
├── 需求分析报告.md      # 需求分析产出
├── 数仓设计.md          # 数仓设计产出
├── 审查报告.md          # 规范审查报告
├── 测试文档.md          # 测试验证文档
├── 修正建议.md          # 审查后修正说明（可选）
└── src/
    ├── ddl.sql          # 建表语句
    ├── {表名}_etl.sql   # ETL加工脚本
    └── 查询.sql          # 加速层查询脚本
```

### 如何更改

- **需求分析报告** → 重新执行 `/dw-requirement-analysis`
- **数仓设计/DDL** → 重新执行 `/dw-model`
- **ETL/查询** → 重新执行 `/dw-dev`
- **审查报告** → 重新执行 `/dw-review`
- **测试文档** → 重新执行 `/dw-test`

---

## 十、修改版本规范

| 变更类型 | 版本号变更 | 同步要求 |
|---------|-----------|---------|
| 文案小改、错字 | 修订（第三位+1） | `last_updated` 同步 |
| 流程、规则、技能步骤变更 | 次版本（第二位+1） | `last_updated` + 同步相关文件 |
| 架构级重定义 | 主版本（第一位+1） | 全面评估影响 |

---

## 十一、快速索引

| 需要修改... | 查看文件 |
|------------|---------|
| 项目介绍/入口 | `CLAUDE.md` |
| 流程政策/门禁 | `.claude/rules/dw-workflow.md` |
| 技术规范/命名 | `.claude/rules/dw-common.md` |
| 审查规则 | `.claude/rules/dw-review-rules.md` |
| 产物路径/版本 | `.claude/rules/dw-canonical.md` |
| 需求分析报告格式 | `.claude/templates/requirement-report.md` |
| 数仓设计格式 | `.claude/templates/modeling-report.md` |
| 审查报告格式 | `.claude/templates/modeling-review-report.md` |
| 技能定义 | `.claude/skills/{技能名}/skill.md` |
| Slash命令 | `.claude/commands/{命令名}.md` |
| 子代理定义 | `.claude/agents/agent-dw-*.md` |

---

## 十二、常见修改场景

### 场景1：新增一个业务域缩写

**修改文件**：
1. `dw-common.md` §二.2 — 添加缩写字典
2. `dw-canonical.md` — 确认无新增路径需求

### 场景2：新增一条审查规则

**修改文件**：
1. `dw-common.md` — 添加规则正文
2. `dw-review-rules.md` §一/§二 — 添加规则ID和映射
3. `dw-review-rules.md` §三 — 更新分阶段范围
4. `modeling-review-report.md` §五 — 确认检查分组覆盖

### 场景3：新增一个交付产物类型

**修改文件**：
1. `dw-canonical.md`「产物目录表」— 添加路径
2. 如需模板，新增 `.claude/templates/` 文件

### 场景4：调整流程准入条件

**修改文件**：
1. `dw-workflow.md` §1 — 修改准入表格
2. `dw-canonical.md` — 确认无路径变更
