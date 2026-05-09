# 数仓智能建设系统

> 中文自然语言交互，覆盖需求分析 → 建模 → 开发 → 审查 → 测试全流程。

## 快速开始

```
发送需求文档（PDF/Word/图片）→ 自动生成需求分析报告 → 执行建模 → 输出 DDL
```

**示例**：

| 你说 | 系统做 |
|------|--------|
| `帮我分析这份需求.pdf` | 提取需求原始内容 |
| `/dw-requirement-analysis` | 生成需求分析报告 |
| `/dw-model` | 输出数仓设计与 DDL |
| `/dw-review` | 规范审查 |
| `/sql-lookup dwd_xxx` | 查找已有表 SQL |

## 核心命令

| 命令 | 说明 |
|------|------|
| `/dw-requirement-analysis` | 需求分析（附件 → 结构化报告） |
| `/dw-requirement-review` | 需求审查（完整性、口径、DDL） |
| `/dw-model` | 建模设计（数仓设计 + DDL） |
| `/dw-dev` | ETL 开发（加工 SQL、加速层） |
| `/dw-review` | 规范审查（DDL / ETL） |
| `/dw-test` | 测试验证 |
| `/data-asset-search` | 数据资产搜索（Hive/ODPS） |
| `/sql-lookup` | SQL 文件查找（GitLab） |
| `/image-extract` | 图片文字提取 |
| `/dw-orc` | 多需求主控调度 |

## 产物结构

```
docs/{需求名}/
├── 需求原始内容.md      # T0：原始附件
├── 需求分析报告.md      # T1：需求分析
├── 需求分析审查.md      # T2：审查结论
├── 数仓设计.md         # T3：STTM + 同步方案
├── 审查报告.md         # T4/T6：规范审查
├── 测试文档.md         # T7：测试验证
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

## 规范要点

- **分层**：ODS → DIM → DWD → DWS → DM → 加速层，禁止跨层读取
- **命名**：小写英文字母 + 下划线，禁用拼音/大写/SQL关键字
- **审查**：Blocker=0 才可进入下一阶段

## 关键文件

| 文件 | 说明 |
|------|------|
| `.claude/rules/dw-canonical.md` | 元数据入口 |
| `.claude/rules/dw-workflow.md` | 流程政策与门禁 |
| `.claude/rules/dw-common.md` | 分层、命名、SQL 规范 |
| `.claude/rules/dw-review-rules.md` | 审查规则（Blocker/Warning） |

---

更多介绍：`/dw-intro`
