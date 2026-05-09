# 数仓智能建设系统

> 支持中文自然语言交互的数仓建设助手，覆盖需求分析 → 建模 → 开发 → 审查 → 测试全流程。

## 系统架构

```
需求文档 → 需求分析 → 需求审查 → 建模设计 → DDL审查 → ETL开发 → ETL审查 → 测试验证
```

| 阶段 | 产物 | 命令 |
|------|------|------|
| 需求提取 | `需求原始内容.md` | 发送附件自动触发 |
| 需求分析 | `需求分析报告.md` | `/dw-requirement-analysis` |
| 需求审查 | `需求分析审查.md` | `/dw-requirement-review` |
| 建模设计 | `数仓设计.md` + `src/*_DDL.sql` | `/dw-model` |
| DDL审查 | `审查报告.md` | `/dw-review` |
| ETL开发 | `src/*_etl.sql` + `src/查询.sql` | `/dw-dev` |
| ETL审查 | `审查报告.md` | `/dw-review` |
| 测试验证 | `测试文档.md` | `/dw-test` |

## 核心命令

| 命令 | 说明 |
|------|------|
| `/dw-requirement-analysis` | 需求分析（附件 → 结构化报告） |
| `/dw-requirement-review` | 需求审查（完整性、口径、DDL 提取） |
| `/dw-model` | 建模设计（数仓设计 + 分环境 DDL） |
| `/dw-dev` | ETL 开发（加工 SQL、加速层查询） |
| `/dw-review` | 规范审查（DDL设计审查 / ETL查询审查） |
| `/dw-test` | 测试验证（测试文档、回归、对账） |
| `/data-asset-search` | 数据资产搜索（Hive/ODPS 表查找） |
| `/sql-lookup` | SQL 文件查找（GitLab 仓库） |
| `/image-extract` | 图片文字提取 |
| `/dw-orc` | 多需求主控调度 |

## 产物规范

所有交付物落在 `docs/{需求名}/` 目录下：

```
docs/{需求名}/
├── 需求原始内容.md
├── 需求分析报告.md
├── 需求分析审查.md
├── 数仓设计.md
├── 审查报告.md
├── 测试文档.md
└── src/
    ├── HIVE_DDL.sql / MC_DDL.sql
    ├── STARROCKS_DDL.sql / HOLO_DDL.sql
    ├── {表名}_etl.sql
    └── 查询.sql
```

## 业务域与数据源

| 业务域 | 数据源 | 加速层 |
|--------|--------|--------|
| 营销、售后 | MaxCompute（ODPS） | Hologres |
| 其它（财务、供应链等） | Hive | StarRocks |

## 规范体系

- **分层规范**：ODS → DIM → DWD → DWS → DM → 加速层，禁止跨层反向读取
- **命名规范**：小写英文字母+下划线，禁用拼音/大写/SQL关键字
- **审查模式**：`full`（全量首次审查） / `verify-fix`（Blocker 收敛验证）
- **门禁规则**：Blocker=0 才可进入下一阶段

## 关键文件索引

| 文件 | 说明 |
|------|------|
| `.claude/rules/dw-canonical.md` | 元数据入口（命令映射、产物目录、模板路径） |
| `.claude/rules/dw-workflow.md` | 流程政策（准入、审查闭环、门禁） |
| `.claude/rules/dw-common.md` | 通用规范（分层、命名、SQL、DQC） |
| `.claude/rules/dw-review-rules.md` | 规范审查规则（Blocker/Warning ID） |
| `.claude/agents/agent-dw-orchestrator.md` | 主控 Agent（任务路由、阶段推进） |

## 更多信息

- 系统介绍：`/dw-intro`
- 详细流程政策：[.claude/rules/dw-workflow.md](./.claude/rules/dw-workflow.md)
- 通用技术规范：[.claude/rules/dw-common.md](./.claude/rules/dw-common.md)
