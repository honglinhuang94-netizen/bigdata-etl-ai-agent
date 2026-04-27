# 数仓智能建设系统 快速开始

> 3 步完成首个需求分析，快速上手本系统。

---

## 快速开始（3 步）

### Step 1：准备需求文档

将需求文档放入项目目录：

```bash
# 创建需求目录
mkdir docs/我的需求名称/

# 放入需求文档（PDF/Word/Excel/图片等）
cp /path/to/需求文档.pdf docs/我的需求名称/
```

### Step 2：执行需求分析

在 Claude Code 中执行：

```
/dw-requirement-analysis
```

系统会：
1. 提取文档内容 → `需求原始内容.md`
2. 分析需求 → `需求分析报告.md`

### Step 3：查看产物

产物目录结构：

```
docs/我的需求名称/
├── 需求原始内容.md      # 原始文档内容
├── 需求分析报告.md      # 结构化分析结果
├── 需求分析审查.md      # 审查结论（后续步骤）
├── 数仓设计.md          # 建模设计（后续步骤）
├── src/
│   ├── MC_DDL.sql       # MaxCompute DDL（营销/售后业务域）
│   ├── HOLO_DDL.sql     # Hologres DDL（营销/售后业务域）
│   ├── HIVE_DDL.sql     # Hive DDL（其它业务域）
│   ├── STARROCKS_DDL.sql # StarRocks DDL（其它业务域）
│   └── *_etl.sql        # ETL 脚本（后续步骤）
└── 测试文档.md          # 测试用例（后续步骤）
```

---

## 常用命令速查

| 场景 | 命令 |
|------|------|
| 需求分析 | `/dw-requirement-analysis` |
| 需求审查 | `/dw-requirement-review` |
| 建模设计 | `/dw-model` |
| ETL 开发 | `/dw-dev` |
| 规范审查 | `/dw-review` |
| 测试验证 | `/dw-test` |
| 搜索表资产 | `/data-asset-search` |
| 系统介绍 | `/dw-intro` |

---

## 业务域判断

| 你的业务 | 数据源 | 加速层 | 生成文件 |
|----------|--------|--------|----------|
| 营销、售后 | MaxCompute | Hologres | `MC_DDL.sql` + `HOLO_DDL.sql` |
| 财务、供应链等 | Hive | StarRocks | `HIVE_DDL.sql` + `STARROCKS_DDL.sql` |

---

## 完整流程

```
需求文档 → T0/T1 → T2审查 → T3建模 → T4审查 → T5开发 → T6审查 → T7测试
   ↓          ↓        ↓         ↓         ↓         ↓        ↓
 原始内容   分析报告  Blocker=0  DDL设计  0 Blocker  ETL脚本  0 Blocker  测试文档
```

每个阶段完成后，系统会提示确认节点，告诉你下一步可以做什么。

---

## 更多信息

- 详细流程政策：[.claude/rules/dw-workflow.md](../.claude/rules/dw-workflow.md)
- 通用规范：[.claude/rules/dw-common.md](../.claude/rules/dw-common.md)
- 命令映射：[.claude/rules/dw-canonical.md](../.claude/rules/dw-canonical.md)
