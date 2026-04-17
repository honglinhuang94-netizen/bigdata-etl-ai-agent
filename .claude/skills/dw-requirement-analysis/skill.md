---
name: dw-requirement-analysis
description: |
  数仓需求分析技能。当用户提到以下内容时必须先调用本技能：
  - "需求分析"、"做下需求分析"、"分析需求"
  - "建模"、"开始建模"、"建表"
  - 提供业务需求、需求文档、报表需求、原型图等

  本技能负责：Step 0–7（业务域、维度、粒度、指标、调度、业务过程、历史、来源、资产核验、Mapping）；
  新表第十章与待确认闭环细则见 dw-requirement-supplement.md。
  落地需求分析报告；进入建模（**dw-model**）须符合 dw-workflow「流程政策 §1」。
version: "0.2.3"
last_updated: 2026-04-17
---

> 多角色：默认由 **[agent-dw-requirement.md](../../agents/agent-dw-requirement.md)** 执行（找表另见同文件内 `data-asset-search`）；Claude Code **`name`：`agent_dw_requirement`**。

# 数仓需求分析技能

> [dw-common.md](../../rules/dw-common.md) · [dw-canonical.md](../../rules/dw-canonical.md) · [dw-workflow.md](../../rules/dw-workflow.md)「流程政策」  
> **细则（新表第十章、待确认清单/格式/停顿）**：[dw-requirement-supplement.md](../../rules/dw-requirement-supplement.md)  
> 报告模板：[requirement-report.md](../../templates/requirement-report.md)

## 核心原则

需求文档中文字、表格、截图、**建表语句 (CREATE TABLE / DDL)**、筛选项、指标规则等均须纳入分析并映射到报告。**建表语句是建模的核心物理依据**，必须完整提取：表名、字段名、字段类型、长度、是否可空、默认值、主键、索引、注释等全部细节。

## 分析框架（Step 0–7）

### Step 0: 业务领域与主题域

识别业务域、主题域、数据源与技术栈。**业务域与默认数据源**见 [dw-canonical.md](../../rules/dw-canonical.md)；**域缩写与禁止自定义**见 [dw-common.md](../../rules/dw-common.md)。记录选用缩写；主题不明列入待确认项。

### Step 1: 维度与展现属性

区分**筛选维度**（Where）与**展现属性**（Select/维表）。标出核心维度（粒度依赖、指标必需、高频不可替代）。

### Step 1.5: 业务粒度 (Grain)

明确目标表一行代表什么（实体 / 时间+实体 / 业务动作等）；含糊则列待确认项。

### Step 2: 指标口径与全局过滤

**指标分类处理**：

- **原子指标**（SUM/COUNT/DISTINCT等聚合）：名称、含义、聚合方式、单位、排除逻辑。如：销售额（SUM小计金额）、订单数（COUNT DISTINCT订单号）。
- **派生指标**（比率/占比/环比/同比）：名称、含义、分子（原子指标）、分母（原子指标）、单位、排除逻辑。
- **前端计算指标判定**：若派生指标可由报表/BI层基于原子指标计算（如转化率=支付UV/曝光UV、环比增长率、占比），须标注「前端计算」，不进ETL；仅存储分子/分母等原子指标供前端调用。

**全局 Where**：写入报告（如 `status='PAID'`、`is_test=0`），ETL 与前端计算均须遵守。

字符串 `COALESCE`、比率 `NULLIF` 在 ETL 加工逻辑中体现。

### Step 3: 调度周期

日 `part_ymd` / 周 `part_yw` / 月 `part_ym` / 准实时 `part_ymd_h`；明确产出窗口与是否补历史。

### Step 4: 业务过程

按动作与状态流转识别 DWD 过程（交易/行为/运营等）。

### Step 5: 历史数据

全量快照 vs 增量覆盖；是否保留历史、覆盖哪些分区。

### Step 6: 数据来源

区分行为、业务系统、已有数仓资产、加速层；记特征与 Step 6.5 核验需求。

### Step 6.5: 存量资产核验

已提供或提及表名时：用 `data-asset-search`（中英文批量）核对结构 vs 需求；缺口记「存量变更」或「直接引用」。

```bash
python ../data-asset-search/scripts/query_asset.py --table-name "ods_xxx,业务表名" --source [hive|odps]
```

### Step 6.6: 建表语句 (DDL) 识别与提取（强制）

**触发条件**：需求文档中出现 `CREATE TABLE`、`ALTER TABLE`、或任何包含 `(` `)` 的 SQL 建表语句片段时，**必须**完整提取。

**提取内容**：
- 完整 `CREATE TABLE` 语句（含字段名、类型、长度、可空、默认值、主键、索引、注释）
- 表名、库名（若有）
- 若文档仅提供 DDL 片段（无完整表名），须自行命名（如 `dwd_xxx`）并在报告中注明

**输出要求**：
1. 将完整 DDL 原文**一字不差**写入 `需求分析报告.md` 第十章「源系统物理依据（新表专用）」
2. 在「数据项映射」（Step 7）中引用 DDL 字段，标注 `[用户提供 DDL]`
3. 若 DDL 字段与需求文档其他部分描述矛盾，列**待确认项**（口径歧义），不得擅自修正

**禁止**：
- 不得仅提取表名而遗漏字段定义
- 不得用推测/假设的字段替换 DDL 未给出的字段
- 不得将 DDL 中的 `INT` 直接映射为 `BIGINT`，须保持原文

### Step 7: 数据项 Mapping

有表名或明确来源时：用 `data-asset-search` 验字段；不可用则请用户提供 DDL/字段列表，报告中标 `[用户提供]` / `[元数据查询]`。映射表须**标注数据项类型**（金额 amt、数量 qty、编码 code、名称 name、日期 dt、时间 time）以指导建模。

```bash
python ../data-asset-search/scripts/query_asset.py --table-name "表名" --source [Step0 数据源]
```

### Step 7.5: 关联条件 (JOIN) 提取（强制）

**触发条件**：需求文档中出现多表关联、报表 SQL 片段、或任何涉及两张及以上表关联的描述时，**必须提取**。

**提取内容**：
- 关联的左右表（源表 → 目标表）
- 关联类型（INNER / LEFT / RIGHT / FULL）
- ON 条件（等值条件字段）
- 关联势（1:1 / 1:N / N:N），影响下游汇总层粒度设计

**输出**：将完整关联条件表写入需求分析报告「五、关联条件」章节。
**禁止**：不得遗漏任一 JOIN；不得自行简化关联条件（如把 LEFT JOIN 改为 INNER JOIN）。

---

## 新表物理依据与待确认闭环

执行 **第十章、第九章待确认项、检查清单、表格格式、停顿与报告条件**：一律按 **[dw-requirement-supplement.md](../../rules/dw-requirement-supplement.md)**。建模准入仍仅以 **流程政策 §1** 为准。

---

## 原始文档处理流程（强制）

### 1. 触发条件

用户提供 **PDF / Word (.docx) / Excel (.xlsx) / PPT (.pptx)** 等二进制文件时，必须按以下流程处理，**禁止**直接用 Read 读取二进制文件。

### 2. 处理步骤

| 步骤 | 操作 | 产物 |
|------|------|------|
| **T0-a** | 调用对应 `document-skills`（pdf/docx/xlsx/pptx）提取文本内容 | 存入 `docs/{需求}/AI_{原始文件名}.md`（如 `AI_需求文档.docx.md`） |
| **T0-b** | 图片素材（PNG/JPG/Screenshot 等）用 `understand_image` 提取描述 | 存入 `docs/{需求}/AI_{原始文件名}_images.md` |
| **T0-c** | 将 T0-a + T0-b 内容合并 | 合并为 `docs/{需求}/需求原始内容.md` |
| **T0-d** | 原始文件移动/复制到 | `docs/{需求}/原始文件/{原始文件名}`（保留原文件） |

### 3. 命名规则

```
AI_{原始文件名}.md          # AI 提取内容（单文件）
AI_{原始文件名}_images.md   # 图片描述（单文件）
需求原始内容.md              # 合并后统一入口（后续技能复用此文件）
```

### 4. 示例

```
docs/营销报表/
├── 原始文件/
│   └── 需求文档.docx        # 原始文件保留
├── AI_需求文档.docx.md      # AI 提取内容
├── AI_需求文档.docx_images.md  # 图片描述
└── 需求原始内容.md          # 合并后统一入口
```

### 5. 注意事项

- **原始文档必须保留**，不得覆盖或删除
- **图片须同步处理**，用 `understand_image` 提取视觉信息并写入 `_images.md`
- 多文件场景：每份原始文档均执行 T0-a/b，最终统一合并入 `需求原始内容.md`
- 用户已提供可编辑 `.md` 并同意作为唯一需求来源时，可移动/复制到 `需求原始内容.md`，T0 视为完成

---

## 产物先行（摘要）

分析完成后**立即写入** `docs/{需求}/需求分析报告.md`，再问用户查阅待确认项；禁止先问「是否输出报告」。

---

## 报告模板

章节结构与示例表头见 [requirement-report.md](../../templates/requirement-report.md)。
