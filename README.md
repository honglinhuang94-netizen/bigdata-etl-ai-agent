# 数仓智能建设系统

> 支持中文自然语言交互的数仓建设助手，覆盖需求分析 → 建模 → 开发 → 审查 → 测试全流程。

## 系统架构

```
T0 需求提取  →  T1 需求分析  →  T2 需求审查
                                        ↓
T3 建模设计  →  T4 DDL设计审查  →  T5 ETL开发  →  T6 ETL查询审查  →  T7 测试验证
```

| 阶段 | 产物 | 技能 |
|------|------|------|
| T0 | `需求原始内容.md` | document-skills |
| T1 | `需求分析报告.md` | `/dw-requirement-analysis` |
| T2 | `需求分析审查.md` | `/dw-requirement-review` |
| T3 | `数仓设计.md` + `src/*_DDL.sql` | `/dw-model` |
| T4 | `审查报告.md`（DDL设计审查） | `/dw-review` |
| T5 | `src/*_etl.sql` + `src/查询.sql` | `/dw-dev` |
| T6 | `审查报告.md`（ETL查询审查） | `/dw-review` |
| T7 | `测试文档.md` | `/dw-test` |

## 快速开始

### 方式一：发送需求文档

```
1. 将需求文档（PDF/Word/Excel）放入 docs/{需求名}/ 目录
2. 执行 /dw-requirement-analysis
3. 执行 /dw-requirement-review（Blocker=0 后进入建模）
4. 执行 /dw-model
   ...
```

### 方式二：直接描述需求

```
帮我做一个销售主题的数仓设计，需要包含订单、客户、商品维度
```

### 方式三：搜索已有表

```
帮我搜索 ods_ass 开头的表
```

## 核心命令

| 命令 | 说明 |
|------|------|
| `/dw-requirement-analysis` | 需求分析（PDF/Word/Excel → 结构化报告） |
| `/dw-requirement-review` | 需求审查（完整性、口径、DDL 提取） |
| `/dw-model` | 建模设计（输出数仓设计.md + 分环境 DDL） |
| `/dw-dev` | ETL 开发（加工 SQL、加速层查询） |
| `/dw-review` | 规范审查（DDL设计审查 / ETL查询审查） |
| `/dw-test` | 测试验证（测试文档、回归、对账） |
| `/data-asset-search` | 数据资产搜索（Hive/ODPS 表查找） |
| `/dw-orc` | 多需求主控调度 |

## 业务域与数据源

| 业务域 | 数据源 | 加速层 |
|--------|--------|--------|
| 营销、售后 | MaxCompute（ODPS） | Hologres |
| 其它（财务、供应链等） | Hive | StarRocks |

## 关键文件索引

| 文件 | 说明 |
|------|------|
| `.claude/rules/dw-canonical.md` | 元数据入口（命令映射、产物目录、模板路径） |
| `.claude/rules/dw-workflow.md` | 流程政策（准入、审查闭环、门禁） |
| `.claude/rules/dw-common.md` | 通用规范（分层、命名、SQL、DQC） |
| `.claude/rules/dw-review-rules.md` | 规范审查规则（Blocker/Warning ID） |
| `.claude/agents/agent-dw-orchestrator.md` | 主控 Agent（任务路由、阶段推进） |
| `docs/superpowers/specs/` | 设计规格文档 |

## 产物规范

所有交付物落在 `docs/{需求名}/` 目录下，详见 [dw-canonical.md](./.claude/rules/dw-canonical.md) §产物目录。

## 规范体系

- **分层规范**：ODS → DIM → DWD → DWS → DM → 加速层，禁止跨层反向读取
- **命名规范**：小写英文字母+下划线，禁用拼音/大写/SQL关键字
- **审查模式**：`full`（全量首次审查） / `verify-fix`（Blocker 收敛验证）
- **门禁规则**：Blocker=0 才可进入下一阶段

## 更多信息

- 系统介绍：`/dw-intro`
- 详细流程政策：[.claude/rules/dw-workflow.md](./.claude/rules/dw-workflow.md)
- 通用技术规范：[.claude/rules/dw-common.md](./.claude/rules/dw-common.md)
