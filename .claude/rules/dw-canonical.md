# 数仓协作单一入口（Canonical Reference）

> **version**: 0.2.9  
> **last_updated**: 2026-04-18  

## 本文定位（必读）

**本文档为元数据索引层**，负责管理路径、命令、技能版本、产物目录、模板路径、依赖与确认节点等元数据的**唯一数据源表**。

**流程政策（准入条件、审查闭环、门禁规则等）由 [dw-workflow.md](./dw-workflow.md) 自行管理**，版本号独立演进，不受本文档管辖。

- `CLAUDE.md`、各 `skill.md` **禁止**重复维护与本文件同构的表格；应改为引用：`.claude/rules/dw-canonical.md`。
- 修改审查规则 ID 与分阶段范围 → 只改 [dw-review-rules.md](./dw-review-rules.md)。
- 修改分层/命名/SQL 口径 → 只改 [dw-common.md](./dw-common.md)。
- 修改路径、版本号、命令映射 → **只改本文件**。

---

## 长文规范导航（条文不在此重复）

| 主题 | 文件 |
|------|------|
| 流程政策（建模准入、草案、产物先行、审查闭环、技能触发优先级） | [dw-workflow.md](./dw-workflow.md) →「流程政策」 |
| 需求分析：新表第十章、待确认清单与格式 | [dw-requirement-supplement.md](./dw-requirement-supplement.md) |
| 审查规则 ID（Blocker / Warning）与**分阶段审查** | [dw-review-rules.md](./dw-review-rules.md)（第一节） |
| 分层架构、命名、SQL、DQC、存量 ALTER 等 | [dw-common.md](./dw-common.md) |

---

## Slash 命令与技能映射（唯一表）

| 命令（Claude Code） | 技能 `name` | 说明 |
|---------------------|-------------|------|
| `/data-asset-search` | data-asset-search | 数据资产搜索（Hive/ODPS） |
| `/dw-requirement-analysis` | dw-requirement-analysis | 需求分析 |
| `/dw-requirement-review` | dw-requirement-review | 需求分析审查（完整性/口径/DDL/计算层级） |
| `/dw-model` | dw-model | 数仓建模（设计与 `src/ddl.sql`） |
| `/dw-dev` | dw-dev | 数仓开发（ETL、`查询.sql`、加速层 SQL） |
| `/dw-test` | dw-test | 数仓测试（`测试文档.md`、回归/对账） |
| `/dw-review` | dw-review | 规范审查（**阶段一**/ **阶段二**；模式 **full** / **verify-fix**，见 `dw-workflow` §3.1 审查与修正闭环） |
| `/dw-orchestrate` | — | **非技能**：主控子代理链**可复用编排**（Read 模板 `.claude/templates/orchestrator-pipeline-prompt.md`，按用户填入需求目录与附件） |

### Slash 命令文件（`.claude/commands/*.md`）

各命令文件的 YAML `version` **须与下表「技能版本」一致**，`last_updated` 与技能变更同步；避免在命令层维护一套独立版本号。可在 `description` 中注明以本文件为准。

---

## 技能版本（唯一表）

| 技能 | `skill.md` 中 `version` | 说明 |
|------|-------------------------|------|
| data-asset-search | `0.1.2` | 数据资产搜索 |
| dw-requirement-analysis | `0.2.3` | 需求分析（新增Step 7.5提取JOIN关联条件） |
| dw-requirement-review | `0.1.0` | 需求分析审查（完整性检查清单/口径歧义/DDL提取/计算层级） |
| dw-model | `0.2.1` | 数仓建模（关联条件传递；设计与分环境 DDL；HIVE/MC/STARROCKS/HOLO） |
| dw-dev | `0.1.2` | 数仓开发（ETL须完整实现JOIN关联条件） |
| dw-test | `0.1.1` | 数仓测试（**§5.2 进入 dw-test 的前置审查** 门禁） |
| dw-review | `0.4.1` | 规范审查（引用式；分阶段；**full / verify-fix**；**§5 开发与测试门禁** 衔接；DDL改为*_DDL.sql） |

> **纪律**：更新任一技能时，须**同步修改本表**与对应 `skill.md` 的 `version` / `last_updated`。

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
| HIVE_DDL | `docs/{需求}/src/HIVE_DDL.sql` | Hive/Lakehouse 建表/变更语句（技能 **dw-model**） |
| MC_DDL | `docs/{需求}/src/MC_DDL.sql` | MaxCompute/ODPS 建表/变更语句（技能 **dw-model**） |
| STARROCKS_DDL | `docs/{需求}/src/STARROCKS_DDL.sql` | StarRocks 物理表建表语句（技能 **dw-model**） |
| HOLO_DDL | `docs/{需求}/src/HOLO_DDL.sql` | Hologres 内部物理表 + Foreign Table 建表语句（技能 **dw-model**） |
| ETL | `docs/{需求}/src/{表名}_etl.sql` | 加工作业 SQL（技能 **dw-dev**） |
| 查询 | `docs/{需求}/src/查询.sql` | 加速层/BI 查询 SQL（技能 **dw-dev**） |
| 修正建议（可选） | `docs/{需求}/修正建议.md` | 审查后的补充说明，非必须 |

> 原始需求文件可从**项目外**读取；**落地产物**必须写入**本仓库**上述路径。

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
| StarRocks DDL 头模板 | `.claude/templates/starrocks-ddl-header.md` |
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
| dw-model | `docs/{需求}/需求分析报告.md` | 须按流程政策 **准入条件** 判定准入 |
| dw-dev | `数仓设计.md`、任意 `*_DDL.sql` | 缺失则提示先执行 **dw-model** |
| dw-test | `数仓设计.md`、`*_DDL.sql`；**审查门禁**见 [dw-workflow.md](./dw-workflow.md)**§5 开发与测试门禁** | 未满足门禁则**拒绝**正式落盘 `测试文档.md`（除非流程政策「带风险测试」授权） |
| dw-review | 视阶段而定：阶段一至少 `数仓设计.md` + `*_DDL.sql`；阶段二含 ETL/查询脚本；**verify-fix** 须本阶段曾 **full** 且当前报告含待验 **Blocker** | 缺失则提示补全或降级阶段 / 先跑 **full** |

---

## 技能调用依赖（唯一表）

| 父技能 | 子技能 / 后续 | 触发条件 |
|--------|---------------|----------|
| dw-requirement-analysis | data-asset-search | 需求中已给出表名，需拉表结构 |
| dw-requirement-analysis | **dw-requirement-review** | 已落地需求报告，执行独立审查 |
| **dw-requirement-review** | dw-model | 审查通过（0 Blocker）后进入建模 |
| dw-review | 用户 / AI 修正 → **dw-model**（DDL/设计）或 **dw-dev**（ETL） | Blocker 未清零时 |
| dw-dev | **dw-review（阶段二，强制）** | ETL/查询 **写入或变更后须同轮执行**（见流程政策 **§5.1 dw-dev 与阶段二**） |
| dw-review | **dw-test** | **须满足流程政策 §5.2 进入 dw-test 的前置审查**（阶段二 0 Blocker 或纯 DDL 时阶段一 0 Blocker；例外：带风险测试授权） |

### 依赖图（示意）

```dot
digraph skill_dependencies {
    rankdir=TB;
    "需求分析" -> {"资产搜索", "dw-requirement-review"};
    "资产搜索" -> {"需求分析"};
    "dw-requirement-review" -> {"dw-model" [label="0 Blocker"]};
    "dw-model" -> {"dw-review（阶段一）"};
    "dw-review" -> {"AI/用户修正"};
    "AI/用户修正" -> {"dw-model" [style=dashed, label="DDL/设计"]};
    "AI/用户修正" -> {"dw-dev" [style=dashed, label="ETL"]};
    "dw-model" -> {"dw-dev" [style=dashed, label="可选顺序"]};
    "dw-dev" -> {"dw-review（阶段二）" [style=dashed, label="强制"]};
    "dw-review（阶段二）" -> {"dw-test" [style=dashed, label="§5.2"]};
}
```

---

## 确认节点类型（唯一表）

| 确认类型 | 通过标准 | 适用阶段 |
|----------|----------|----------|
| 数据资产确认 | 用户审阅缺口/补充材料；**非**建模首次写入前停顿 | 需求分析 Step 6/7、**dw-model** Step 0 |
| ODS DDL 审阅 | 用户审阅已落地 `src/ddl.sql` ODS 段 | dw-model Step 1b |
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
| **阶段一** 通过 | 可进入 **dw-dev**；须后续执行 **阶段二** |
| **阶段二** 通过（0 Blocker） | **门禁满足**，可进入 **dw-test**（有 ETL/查询场景；见 **§5.2 进入 dw-test 的前置审查**） |
| 纯 DDL（无 ETL/查询）且 **阶段一** 通过（0 Blocker） | **门禁满足**，可进入 **dw-test**（见 **§5.2 进入 dw-test 的前置审查**） |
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

> **变更历史**：见 `git log --oneline .claude/rules/dw-canonical.md`
