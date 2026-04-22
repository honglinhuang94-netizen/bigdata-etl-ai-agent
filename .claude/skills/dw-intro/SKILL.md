---
name: dw-intro
description: 数仓智能建设系统介绍。当用户询问"这个项目能做什么"、"有哪些命令"、"怎么用"、"流程是什么"、"帮我介绍这个系统"、"你能做什么"、"使用说明"、"help"等时，必须触发本技能。
version: 0.2.0
last_updated: 2026-04-22
---

# 数仓智能建设系统 介绍

> 本技能仅作入口导读；**所有命令、产物、业务域、规则索引以 [dw-canonical.md](../../rules/dw-canonical.md) 为唯一数据源**，本文档通过引用避免重复维护。

## 一、系统定位

本系统是**数仓智能建设助手**，支持中文自然语言交互，帮助你完成数仓建设的全流程：

```
需求分析 → 需求审查 → 建模设计 → DDL设计审查审查 → ETL开发 → ETL查询审查审查 → 测试验证
```

---

## 二、命令列表（Slash Commands）

命令与对应技能、版本的**唯一映射表**见 **[dw-canonical.md §Slash 命令与技能映射](../../rules/dw-canonical.md)**。

| 命令 | 功能简述 |
|------|----------|
| `/dw-requirement-analysis` | 将 PDF/Word/Excel 等需求文档转为结构化需求分析报告 |
| `/dw-requirement-review` | 审查需求报告的完整性、口径歧义、DDL 提取 |
| `/dw-model` | 基于需求报告进行分层设计，输出数仓设计.md 和条件化 DDL |
| `/dw-dev` | 编写 ETL 加工 SQL、加速层查询 SQL |
| `/dw-review` | DDL设计审查（DDL）、ETL查询审查（ETL）规范审查，输出审查报告 |
| `/dw-test` | 生成测试文档、回归测试、对账 SQL |
| `/data-asset-search` | 在 Hive/ODPS 中搜索表资产，按表名找表 |
| `/dw-orc` | 多需求同流程时的主控调度 |

---

## 三、典型工作流程

### 流程 A：完整数仓建设

```
1. 放置需求文档（PDF/Word/Excel）到 docs/{需求名}/ 目录
2. /dw-requirement-analysis    ← 需求分析
3. /dw-requirement-review      ← 需求审查（0 Blocker 后方可进入建模）
4. /dw-model                   ← 建模设计 + 分环境 DDL（按业务域条件化）
5. /dw-review（DDL设计审查）        ← DDL 规范审查
6. /dw-dev                     ← ETL 开发
7. /dw-review（ETL查询审查）        ← ETL 规范审查（强制同窗）
8. /dw-test                    ← 测试验证
```

### 流程 B：快速查询已有表

```
/data-asset-search
```

### 流程 C：仅建模（已有清晰需求）

```
/dw-model  ← 需求报告已落地 + 需求审查 Blocker=0
```

---

## 四、数据分层架构

分层边界、合法输入源、红线见 **[dw-common.md §一 分层架构强制规范](../../rules/dw-common.md)**（ODS / DIM / DWD / DWS / DM / 加速层 StarRocks / Hologres）。

---

## 五、产物清单

所有交付物落在 `docs/{需求名}/` 目录下；**完整产物目录与路径**见 **[dw-canonical.md §产物目录](../../rules/dw-canonical.md)**。

简表：

| 产物 | 文件 |
|------|------|
| 需求原始内容 | `需求原始内容.md` |
| 需求分析报告 | `需求分析报告.md` |
| 需求分析审查报告 | `需求分析审查.md` |
| 数仓设计 | `数仓设计.md` |
| DDL（按业务域 2 个文件） | `src/MC_DDL.sql` + `src/HOLO_DDL.sql`（营销/售后）<br>`src/HIVE_DDL.sql` + `src/STARROCKS_DDL.sql`（其它） |
| ETL 脚本 | `src/{表名}_etl.sql` |
| 查询脚本 | `src/查询.sql` |
| 审查报告 | `审查报告.md` |
| 测试文档 | `测试文档.md` |

---

## 六、业务域与数据源

详见 **[dw-canonical.md §业务域与默认数据源](../../rules/dw-canonical.md)**（营销/售后 → ODPS + Hologres；其它域 → Hive + StarRocks）。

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

> 完整清单见 **[dw-canonical.md §模板与规则文件路径](../../rules/dw-canonical.md)**。

| 规范 | 文件 |
|------|------|
| 协作入口（命令映射、版本、产物目录） | `.claude/rules/dw-canonical.md` |
| 流程政策（准入 / 审查闭环 / 门禁 / 模式定义） | `.claude/rules/dw-workflow.md` |
| 通用技术规范（分层 / 命名 / SQL / ALTER） | `.claude/rules/dw-common.md` |
| 规范审查规则 ID（DDL设计审查/二） | `.claude/rules/dw-review-rules.md` |
| 需求审查规则 ID | `.claude/rules/dw-requirement-review-rules.md` |
| 需求分析补充（新表第十章） | `.claude/rules/dw-requirement-supplement.md` |
| 需求待确认闭环 | `.claude/rules/dw-requirement-confirmation.md` |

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
| 多需求并行开发 | `/dw-orc` |

---

> 本介绍由 `dw-intro` 技能生成。如需了解某个具体命令的详细用法，请说"帮我介绍 /dw-model" 或查看对应技能。
