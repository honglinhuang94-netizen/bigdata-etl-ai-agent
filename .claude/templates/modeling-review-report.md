# 数仓设计规范审查报告

> version: 0.3.0
> last_updated: 2026-04-14

> **协作索引**：[dw-canonical.md](../rules/dw-canonical.md)。**规则 ID 唯一数据源**：[dw-review-rules.md](../rules/dw-review-rules.md)（**§四 分阶段**）。下列表格填写时须使用该文件中的规则 ID，勿自造编号。

## 一、审查概要
- **审查阶段**: [DDL设计审查（结构与设计） / ETL查询审查（实现全量）]
- **审查模式**: [**full**（全量规则审查） / **verify-fix**（仅复核已记录 Blocker，见 **§六**）]
- **审查结果**: [✅通过 / ❌不通过 / ⚠️有警告]
- **严重失败项 (Blocker)**: [N] 项（verify-fix 轮次填**本轮净剩**）
- **建议优化项 (Warning)**: [M] 项
- **通过项**: [K] 项

### AI 自查闭环（审查技能强制）

流程政策见 [dw-workflow.md](../rules/dw-workflow.md)「流程政策 §3」；规范索引见 [dw-canonical.md](../rules/dw-canonical.md)。若本审查处于 **AI 驱动的「建模 → 审查 → 修正」闭环** 且 **Blocker > 0**：须将下方 **「三、严重失败项」** 全表作为下游上下文，在对话中**逐条**给出对 `src/*_DDL.sql`、`src/{表名}_etl.sql`、`数仓设计.md` 的可执行修改指令；禁止仅以本报告终结算。

---

## 二、留待ETL查询审查（仅DDL设计审查报告必填）

> 若本次为**DDL设计审查**：须列出 **dw-review-rules §4.1** 要求留待ETL查询审查的规则 ID（如 D-01、D-03、F-05、Q-01 等），不得留空不写。  
> 若本次为**ETL查询审查**：可写「不适用」或删除本节。

| 规则ID | 说明 |
|--------|------|
| | |

---

## 三、严重失败项 (Blocker)
> 对应 `dw-review-rules.md` **第一节**各规则 ID（**DDL设计审查** 按 §4.1 子集执行并列出「留待ETL查询审查」项）。**DDL设计审查** 通过后进入 **dw-dev**；**ETL查询审查** 通过后进入 **dw-test**。

| 规则ID | 检查项 | 发现问题 | 修正建议 |
|-------|-------|---------|---------|
| （自规则文件摘抄） | （与规则文件一致） | （实例） | （可执行改法） |

---

## 四、建议优化项 (Warning)
> 对应 `dw-review-rules.md` **第二节**各规则 ID。

| 规则ID | 检查项 | 优化建议 |
|-------|-------|---------|
| （自规则文件摘抄） | （与规则文件一致） | （实例） |

---

## 五、规则检查明细（对照清单）

> **规则正文唯一数据源**：[dw-review-rules.md](../rules/dw-review-rules.md) §一（Blocker）/ §二（Warning）。**规则ID 完整列表**见该文件第一节/第二节，勾选时以该文件为准。
>
> DDL设计审查仅执行 `dw-review-rules.md §4.1` 规定的子集；ETL查询审查执行全量。不得在本文重写规则正文。

本节勾选参考 `dw-review-rules.md` §三「审查执行逻辑」，按以下维度分组快速定位：

| 分组 | 涉及规则ID | 条款来源 |
|------|-----------|---------|
| 分层与血缘 | D-01 / D-02 / D-03 / D-05 | dw-common.md §一.1 |
| STTM 与实现 | ST-01 | dw-common.md §四 |
| 命名规范 | N-01 / N-02 / N-03 | dw-common.md §二 |
| 字段与审计 | F-01~F-08 | dw-common.md §三 |
| 模型与主键 | M-01 / M-02 / M-03 | dw-common.md §四 |
| SQL 质量 | Q-01 / Q-02 / Q-03 | dw-common.md §四 |
| 同步与查询 | S-01 / S-02 | dw-common.md §一.1 |
| 环境与参数化 | E-01 / E-02 / E-03 | dw-common.md §七 |
| 分区命名 | P-01 | dw-common.md §五 |
| 数据质量 | DQC-01 / DQC-02 | dw-common.md §八 |
| 变更规范 | C-01 / C-02 / C-03 | dw-common.md §九 |

详细规则内容与校验逻辑见 [dw-review-rules.md](../rules/dw-review-rules.md)。

---

## 六、verify-fix 最小附页（**仅审查模式 = verify-fix 时必填**）

> 流程政策见 [dw-workflow.md](../rules/dw-workflow.md) **§3.1**；规则见 [dw-review-rules.md](../rules/dw-review-rules.md) **§4.5**。本节为**正式门禁**组成部分，须写入 `docs/{需求}/审查报告.md`。

- **关联全量基线**：本阶段**首次 full** 的日期/对话标识（可选）+ **同阶段** 已确认。
- **未做事项声明（一行）**：本轮**未**重跑 `dw-review-rules` §四 全表，仅核验下列 Blocker。

| 规则ID | 上轮问题摘要 | 核验结论 | 证据（路径 + 片段或行号） |
|--------|--------------|----------|---------------------------|
| （自上轮报告摘） | （一句话） | ✅已修正 / ❌仍失败 / ⚠证据不足待人工 | （例：`src/MC_DDL.sql` L12） |

- **本轮新增 Blocker**（无则写「无」）：  
- **是否建议补跑 full**（因新发现问题或范围扩大）： [是 / 否]  
- **verify-fix 总结论**：剩余 Blocker = [N]；若 N=0，本阶段与 **full 清零**同等满足 **dw-workflow §5.2**。
