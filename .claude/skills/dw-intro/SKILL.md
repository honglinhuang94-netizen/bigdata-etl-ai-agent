---
name: dw-intro
description: 数仓智能建设系统介绍。当用户询问"这个项目能做什么"、"有哪些命令"、"怎么用"、"流程是什么"、"帮我介绍这个系统"、"你能做什么"、"使用说明"、"help"等时，必须触发本技能。
version: 0.1.0
last_updated: 2026-04-21
---

# 数仓智能建设系统 介绍

## 一、系统定位

本系统是**数仓智能建设助手**，支持中文自然语言交互，帮助你完成数仓建设的全流程：

```
需求分析 → 建模设计 → ETL开发 → 规范审查 → 测试验证
```

---

## 二、命令列表（Slash Commands）

| 命令 | 技能名称 | 功能说明 |
|------|----------|----------|
| `/dw-requirement-analysis` | 需求分析 | 将 PDF/Word/Excel 等需求文档转为结构化需求分析报告 |
| `/dw-requirement-review` | 需求分析审查 | 审查需求报告的完整性、口径歧义、DDL 提取 |
| `/dw-model` | 数仓建模 | 基于需求报告进行分层设计，输出数仓设计.md 和 DDL |
| `/dw-dev` | 数仓开发 | 编写 ETL 加工 SQL、加速层查询 SQL |
| `/dw-review` | 规范审查 | 阶段一（DDL）、阶段二（ETL）规范审查，输出审查报告 |
| `/dw-test` | 数仓测试 | 生成测试文档、回归测试、对账 SQL |
| `/data-asset-search` | 数据资产搜索 | 在 Hive/ODPS 中搜索表资产，按表名找表 |
| `/dw-orchestrate` | 主控编排 | 多需求同流程时的主控调度 |

---

## 三、典型工作流程

### 流程 A：完整数仓建设

```
1. 放置需求文档（PDF/Word/Excel）到 docs/{需求名}/ 目录
2. /dw-requirement-analysis    ← 需求分析
3. /dw-requirement-review      ← 需求审查（确认 0 Blocker）
4. /dw-model                   ← 建模设计 + DDL
5. /dw-review（阶段一）        ← DDL 规范审查
6. /dw-dev                     ← ETL 开发
7. /dw-review（阶段二）        ← ETL 规范审查（强制）
8. /dw-test                    ← 测试验证
```

### 流程 B：快速查询已有表

```
/data-asset-search  ← 直接搜索表资产
```

### 流程 C：仅建模（已有清晰需求）

```
/dw-model           ← 直接建模（需需求报告已落地）
```

---

## 四、数据分层架构

| 分层 | 说明 |
|------|------|
| **ODS** | 贴源层，源系统数据镜像 |
| **DIM** | 维度层，企业级一致性维度 |
| **DWD** | 明细层，业务过程明细事实表 |
| **DWS** | 汇总层，公共预聚合层 |
| **DM** | 应用层，面向报表的定制聚合 |
| **加速层** | StarRocks / Hologres 高并发查询 |

---

## 五、产物清单

所有产物落在 `docs/{需求名}/` 目录下：

| 产物 | 文件 |
|------|------|
| 需求分析报告 | `需求分析报告.md` |
| 需求审查报告 | `需求分析审查.md` |
| 数仓设计 | `数仓设计.md` |
| Hive DDL | `src/HIVE_DDL.sql` |
| MaxCompute DDL | `src/MC_DDL.sql` |
| StarRocks DDL | `src/STARROCKS_DDL.sql` |
| Hologres DDL | `src/HOLO_DDL.sql` |
| ETL 脚本 | `src/{表名}_etl.sql` |
| 查询脚本 | `src/查询.sql` |
| 审查报告 | `审查报告.md` |
| 测试文档 | `测试文档.md` |

---

## 六、业务域与数据源

| 业务域 | 数据源 | 加速层 |
|--------|--------|--------|
| 营销 | ODPS（MaxCompute） | Hologres |
| 售后 | ODPS（MaxCompute） | Hologres |
| 财务、供应链等 | Hive | StarRocks |

---

## 七、快速开始

**方式一：发送需求文档**
```
把你的需求文档（PDF/Word/Excel）放到 docs/{需求名}/ 目录下，
然后说"帮我分析这个需求"
```

**方式二：直接说需求**
```
帮我做一个销售主题的数仓设计，需要包含订单、客户、商品维度
```

**方式三：搜索已有表**
```
帮我搜索 ods_ass 开头的表
```

---

## 八、规则索引

如需了解具体规范，可查阅：

| 规范 | 文件 |
|------|------|
| 协作入口（命令映射、版本） | `.claude/rules/dw-canonical.md` |
| 流程政策 | `.claude/rules/dw-workflow.md` |
| 通用技术规范 | `.claude/rules/dw-common.md` |
| 审查规则 | `.claude/rules/dw-review-rules.md` |
| 需求分析补充 | `.claude/rules/dw-requirement-supplement.md` |

---

## 九、常见场景

| 场景 | 推荐命令 |
|------|----------|
| 新需求接入 | `/dw-requirement-analysis` |
| 检查已有需求报告 | `/dw-requirement-review` |
| 设计数仓分层 | `/dw-model` |
| 写 ETL 脚本 | `/dw-dev` |
| 检查代码规范 | `/dw-review` |
| 生成测试用例 | `/dw-test` |
| 找表 | `/data-asset-search` |
| 多需求并行开发 | `/dw-orchestrate` |

---

> 本介绍由 `dw-intro` 技能生成。如需了解某个具体命令的详细用法，请说"帮我介绍 /dw-model" 或查看对应技能。
