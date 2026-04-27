# 数仓协作单一入口（Canonical Reference）

## 本文定位（必读）

**本文档为元数据索引层**，负责管理路径、命令映射、产物目录、模板路径、依赖与确认节点等元数据的**唯一数据源表**。

**流程政策（准入条件、审查闭环、门禁规则等）由 [dw-workflow.md](./dw-workflow.md) 自行管理**，不受本文档管辖。

**技能版本不在此集中维护**：各技能/命令的 `version` 与 `last_updated` 以对应 `skill.md` / `commands/*.md` 文件头为准；以 git log 追溯变更历史。

- `CLAUDE.md`、各 `skill.md` **禁止**重复维护与本文件同构的表格；应改为引用：`.claude/rules/dw-canonical.md`。
- 修改审查规则 ID 与分阶段范围 → 只改 [dw-review-rules.md](./dw-review-rules.md)。
- 修改分层/命名/SQL 口径 → 只改 [dw-common.md](./dw-common.md)。
- 修改路径、命令映射 → **只改本文件**。

---

## 长文规范导航（条文不在此重复）

| 主题 | 文件 |
|------|------|
| 流程政策（建模准入、草案、产物先行、审查闭环、技能触发优先级） | [dw-workflow.md](./dw-workflow.md) →「流程政策」 |
| 需求分析：新表第十章、待确认清单与格式 | [dw-requirement-supplement.md](./dw-requirement-supplement.md) |
| 审查规则 ID（Blocker / Warning）与**分阶段审查** | [dw-review-rules.md](./dw-review-rules.md)（第一节） |
| 分层架构、命名、SQL、DQC、存量 ALTER 等 | [dw-common.md](./dw-common.md) |

---

## 命名约定速查（三分法）

> 三套命名体系各司其职，禁止混用。

| 场景 | 格式 | 示例 | 用途 |
|------|------|------|------|
| **Agent type**（`Agent(...)` / `claude --agent` 参数） | `agent_dw_*`（下划线） | `Agent(agent_dw_model)` | 委派任务时使用 |
| **Agent 说明文件** | `agent-dw-*.md`（连字符） | `agent-dw-model.md` | 给人读的文档，**不是** type |
| **Skill / Slash 命令** | `dw-*` / `/dw-*` | `/dw-model`、`dw-review` | 子代理内部调用，**禁止**当作 Agent type |

**正确用法示例**：
```text
# 委派任务 → 用 Agent type（agent_dw_*）
Agent(agent_dw_model)

# 在对话中执行 → 用 Slash 命令（/dw-*）
/dw-model

# 查看文档 → 读 agent-dw-*.md
```

**常见错误**：
- ❌ `Agent(agent-dw-model)` — 文件名不是 type
- ❌ `/agent_dw_model` — Slash 不支持 agent_ 前缀
- ✅ `/dw-review`（技能）或 `Agent(agent_dw_review)`（委派）

---

## Slash 命令与技能映射（唯一表）

| 命令（Claude Code） | 技能 `name` | 说明 |
|---------------------|-------------|------|
| `/data-asset-search` | data-asset-search | 数据资产搜索（Hive/ODPS） |
| `/image-extract` | image-extract | 图片文字提取 |
| `/sql-lookup` | sql-lookup | SQL Lookup |
| `/dw-requirement-analysis` | dw-requirement-analysis | 需求分析 |
| `/dw-requirement-review` | dw-requirement-review | 需求分析审查（完整性/口径/DDL/计算层级） |
| `/dw-model` | dw-model | 数仓建模（设计与 `src/*_DDL.sql`） |
| `/dw-dev` | dw-dev | 数仓开发（ETL、`查询.sql`、加速层 SQL） |
| `/dw-test` | dw-test | 数仓测试（`测试文档.md`、回归/对账） |
| `/dw-review` | dw-review | 规范审查（**DDL设计审查**/ **ETL查询审查**；模式 **full** / **verify-fix**，见 `dw-workflow` 审查与修正闭环） |
| `/dw-intro` | dw-intro | 数仓智能建设系统介绍 |
| `/dw-orc` | — | **非技能**：主控子代理链**可复用编排**（Read 模板 `.claude/templates/orchestrator-pipeline-prompt.md`，按用户填入需求目录与附件） |

### Slash 命令文件（`.claude/commands/*.md`）

各命令/技能文件的 `version` 与 `last_updated` 以对应文件头自行维护；不在本文件集中登记。命令层 `description` 可注明"以 skill.md 为准"。

---

## 产物目录（唯一表）

所有交付物落在项目内 **`docs/{需求名称}/`**（`{需求名称}` 与需求文件夹一致）。

| 类型 | 路径 | 说明 |
|------|------|------|
| 需求原始内容 | `docs/{需求}/需求原始内容.md` | 从 Word/PDF 等提取的原文，供后续技能复用 |
| 需求分析报告 | `docs/{需求}/需求分析报告.md` | 分析阶段产出（含待确认项、新表第十章等） |
| 需求分析审查报告 | `docs/{需求}/需求分析审查.md` | 审查结论与未关闭项（技能 **dw-requirement-review**） |
| 数仓设计 | `docs/{需求}/数仓设计.md` | STTM、同步方案、调度、DQC 建议（技能 **dw-model** 主责） |
| 审查报告 | `docs/{需求}/审查报告.md` | Blocker / Warning |
| 测试文档 | `docs/{需求}/测试文档.md` | 验证 SQL、用例与结果（技能 **dw-test**） |
| HIVE_DDL | `docs/{需求}/src/HIVE_DDL.sql` | Hive/Lakehouse 建表/变更语句（技能 **dw-model**）；**仅非营销/售后业务域生成** |
| MC_DDL | `docs/{需求}/src/MC_DDL.sql` | MaxCompute/ODPS 建表/变更语句（技能 **dw-model**）；**仅营销/售后业务域生成** |
| STARROCKS_DDL | `docs/{需求}/src/STARROCKS_DDL.sql` | StarRocks 物理表建表语句（技能 **dw-model**）；**仅非营销/售后业务域生成** |
| HOLO_DDL | `docs/{需求}/src/HOLO_DDL.sql` | Hologres 内部物理表 + Foreign Table 建表语句（技能 **dw-model**）；**仅营销/售后业务域生成** |
| ETL | `docs/{需求}/src/{表名}_etl.sql` | 加工作业 SQL（技能 **dw-dev**） |
| 查询 | `docs/{需求}/src/查询.sql` | 加速层/BI 查询 SQL（技能 **dw-dev**） |
| 修正建议（可选） | `docs/{需求}/修正建议.md` | 审查后的补充说明，非必须 |

> 原始需求文件可从**项目外**读取；**落地产物**必须写入**本仓库**上述路径。
>
> **DDL 文件命名约定**：文中凡出现 `src/*_DDL.sql` 即通配以上四个分环境 DDL 文件；**禁止**使用 `src/ddl.sql` 单文件形式（已废弃）。按业务域条件化生成——营销/售后 → `MC_DDL.sql` + `HOLO_DDL.sql`（2 个文件）；其它域 → `HIVE_DDL.sql` + `STARROCKS_DDL.sql`（2 个文件）。

---

## 业务域与默认数据源（唯一速查）

| 业务领域 | 数据源 | 加速层 |
|----------|--------|--------|
| 营销 | ODPS（MaxCompute） | Hologres |
| 售后 | ODPS（MaxCompute） | Hologres |
| 其它（财务、供应链等） | Hive | StarRocks |

> 明细步骤与缩写约束见 `dw-requirement-analysis` 技能及 `dw-common.md`。

---

## 模板与规则文件路径（唯一表）

以下路径相对于**仓库根目录**；技能内引用常用 `{skill_dir}/../../templates/...`。版本号见各文件头部元数据，不在此重复维护。

| 用途 | 路径 |
|------|------|
| 需求分析报告模板 | `.claude/templates/requirement-report.md` |
| 需求分析审查报告模板 | `.claude/templates/requirement-review-report.md` |
| 数仓设计模板 | `.claude/templates/modeling-report.md` |
| DDL 文件头模板（Hive） | `.claude/templates/hive-ddl-header.md` |
| DDL 文件头模板（MaxCompute） | `.claude/templates/mc-ddl-header.md` |
| StarRocks DDL 头模板 | `.claude/templates/sr-ddl-header.md` |
| Hologres DDL 头模板（含内部表+外表） | `.claude/templates/holo-ddl-header.md` |
| 测试文档模板 | `.claude/templates/test-report.md` |
| 审查报告模板 | `.claude/templates/modeling-review-report.md` |
| 建模/审查检查清单 | `.claude/templates/checklist-modeling.md` |
| 主控子代理链复用提示 | `.claude/templates/orchestrator-pipeline-prompt.md` |
| 流程政策 | `.claude/rules/dw-workflow.md` |
| 审查规则 ID | `.claude/rules/dw-review-rules.md` |
| 公共技术规范 | `.claude/rules/dw-common.md` |
| 需求分析补充规范 | `.claude/rules/dw-requirement-supplement.md` |
| 需求待确认闭环规范 | `.claude/rules/dw-requirement-confirmation.md` |
| 需求审查规则 | `.claude/rules/dw-requirement-review-rules.md` |
| **本单一入口** | `.claude/rules/dw-canonical.md` |
| **多角色 Agent（`agent-dw-*`）** | `.claude/agents/agent-dw-*.md` |

---

## 前置产物校验（建议）

| 技能 | 前置产物 | 说明 |
|------|----------|------|
| dw-model | `docs/{需求}/需求分析报告.md` **且** `docs/{需求}/需求分析审查.md`（Blocker=0 或 草案授权） | 须按 [dw-workflow.md §1 准入条件](./dw-workflow.md) 判定准入 |
| dw-dev | `数仓设计.md`、任意 `*_DDL.sql` | 缺失则提示先执行 **dw-model** |
| dw-test | `数仓设计.md`、`*_DDL.sql`；**审查门禁**见 [dw-workflow.md](./dw-workflow.md)**§5 开发与测试门禁** | 未满足门禁则**拒绝**正式落盘 `测试文档.md`（除非流程政策「带风险测试」授权） |
| dw-review | 视阶段而定：DDL设计审查至少 `数仓设计.md` + `*_DDL.sql`；ETL查询审查含 ETL/查询脚本；**verify-fix** 须本阶段曾 **full** 且当前报告含待验 **Blocker** | 缺失则提示补全或降级阶段 / 先跑 **full** |

---

## 确认节点类型（唯一表）

| 确认类型 | 通过标准 | 适用阶段 |
|----------|----------|----------|
| 数据资产确认 | 用户审阅缺口/补充材料；**非**建模首次写入前停顿 | 需求分析 Step 6/7、**dw-model** Step 0 |
| ODS DDL 审阅 | 用户审阅已落地 `src/*_DDL.sql` ODS 段 | dw-model Step 1b |
| 设计文档审阅 | 用户审阅已落地 `数仓设计.md` | dw-model Step 3 |
| 需求分析确认 | 默认待确认项均 `[已确认]`；**草案**见流程政策 **准入条件** | 进入 **dw-model** 前 |
| 审查后修正 | AI 带 Blocker 上下文改 SQL 或用户改文件；**非**「确认后才能改」 | 审查后 |

### 标准确认节点 Markdown 模板（文档内使用）

```markdown
## ⚠️ 确认节点：{确认事项}

**当前状态**：
{已完成的工作}

**请确认**：
{待确认项列表}

**通过标准**：{通过条件}

**停顿点话术**：
> "{话术内容}"
```

---

## 建模—审查循环（唯一表）

| 场景 | 处理 |
|------|------|
| **DDL设计审查** 通过 | 可进入 **dw-dev**；须后续执行 **ETL查询审查** |
| **ETL查询审查** 通过（0 Blocker） | **门禁满足**，可进入 **dw-test**（有 ETL/查询场景；见 **§5.2 进入 dw-test 的前置审查**） |
| 纯 DDL（无 ETL/查询）且 **DDL设计审查** 通过（0 Blocker） | **门禁满足**，可进入 **dw-test**（见 **§5.2 进入 dw-test 的前置审查**） |
| 审查不通过（第 1–2 轮） | 依审查报告修正 SQL/设计后重审 |
| 第 2 轮后仍有关键 Blocker | **风险暴露**：向用户说明原因，请求人工或是否忽略 |
| ≥3 轮仍不通过 | 输出最终审查报告，由人工决策是否继续 |

---

## 技能内引用路径约定

技能目录下引用规则/模板：

```text
{skill_dir}/../../rules/dw-common.md
{skill_dir}/../../rules/dw-workflow.md
{skill_dir}/../../rules/dw-canonical.md
{skill_dir}/../../rules/dw-requirement-supplement.md
{skill_dir}/../../rules/dw-review-rules.md
{skill_dir}/../../templates/requirement-report.md
```

---

## 版本号规范（唯一说明）

- 格式：`主.次.修订`（与 `skill.md` 中 `version` 字符串一致，如 `0.1.4`）。
- **修订**：文案小改、错字、确认项措辞。  
- **次版本**：流程、规则、技能步骤变更。  
- **主版本**：架构级重定义。

---

## 技能文件依赖声明（补充）

技能执行所需的前置文件须在以下维度声明：

### 按技能维（技能 → 依赖文件）

| 技能 | 依赖文件 | 说明 |
|------|----------|------|
| `/dw-review` DDL设计审查 | `数仓设计.md` + `src/*_DDL.sql` | 两者须同时存在 |
| `/dw-review` ETL查询审查 | `数仓设计.md` + `src/*_DDL.sql` + `src/*_etl.sql`（或`查询.sql`）| 三者须同时存在 |
| `/dw-test` | `数仓设计.md` + `src/*_DDL.sql` + `审查报告.md` | 三者须同时存在 |

### 校验规则

子 Agent 调用技能前：
1. 检查所有依赖文件是否存在
2. 若缺失任一 → 输出：`前置产物缺失：{文件路径}，请补充后重试`
3. 若存在 → 执行技能

> 注：产物目录规范以「产物目录」章节为准。

---

> **变更历史**：见 `git log --oneline .claude/rules/dw-canonical.md`
