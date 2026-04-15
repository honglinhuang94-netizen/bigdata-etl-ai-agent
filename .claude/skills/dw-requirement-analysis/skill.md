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
version: "0.2.1"
last_updated: 2026-04-14
---

> 多角色：默认由 **[agent-dw-requirement.md](../../agents/agent-dw-requirement.md)** 执行（找表另见同文件内 `data-asset-search`）；Claude Code **`name`：`agent_dw_requirement`**。

# 数仓需求分析技能

> [dw-common.md](../../rules/dw-common.md) · [dw-canonical.md](../../rules/dw-canonical.md) · [dw-workflow.md](../../rules/dw-workflow.md)「流程政策」  
> **细则（新表第十章、待确认清单/格式/停顿）**：[dw-requirement-supplement.md](../../rules/dw-requirement-supplement.md)  
> 报告模板：[requirement-report.md](../../templates/requirement-report.md)

## 核心原则

需求文档中文字、表格、截图、筛选项、指标规则等均须纳入分析并映射到报告。

## 分析框架（Step 0–7）

### Step 0: 业务领域与主题域

识别业务域、主题域、数据源与技术栈。**业务域与默认数据源**见 [dw-canonical.md](../../rules/dw-canonical.md)；**域缩写与禁止自定义**见 [dw-common.md](../../rules/dw-common.md)。记录选用缩写；主题不明列入待确认项。

### Step 1: 维度与展现属性

区分**筛选维度**（Where）与**展现属性**（Select/维表）。标出核心维度（粒度依赖、指标必需、高频不可替代）。

### Step 1.5: 业务粒度 (Grain)

明确目标表一行代表什么（实体 / 时间+实体 / 业务动作等）；含糊则列待确认项。

### Step 2: 指标口径与全局过滤

每指标：名称、含义、原子/派生、分子分母、单位、排除逻辑。**禁止**模糊转化率、UV/PV。全局 Where 写入报告。字符串 `COALESCE`、比率 `NULLIF`。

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

### Step 7: 数据项 Mapping

有表名或明确来源时：用 `data-asset-search` 验字段；不可用则请用户提供 DDL/字段列表，报告中标 `[用户提供]` / `[元数据查询]`。映射表须**标注数据项类型**（金额 amt、数量 qty、编码 code、名称 name、日期 dt、时间 time）以指导建模。

```bash
python ../data-asset-search/scripts/query_asset.py --table-name "表名" --source [Step0 数据源]
```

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
