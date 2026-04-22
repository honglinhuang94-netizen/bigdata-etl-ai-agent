# 数仓规范审查规则

> **version**: 0.4.4
> **last_updated**: 2026-04-22
> **协作索引**：[dw-canonical.md](./dw-canonical.md)。**规则正文数据源**：[dw-common.md](./dw-common.md)。
> 适用范围：**`dw-review`** 技能、`modeling-review-report.md` 报告填写、`checklist-modeling.md` 自检。
> 说明：**严重项 = Blocker**；**警告项 = Warning**。本文件仅含规则 ID、条款映射、检查逻辑、阶段适用性。Blocker 定义来源见 [dw-workflow.md](./dw-workflow.md) **§7.3 Blocker 定义来源**。

---

## 一、规则ID与条款映射

> **规则正文**以 `dw-common.md` 各条款为唯一数据源，本表仅做映射与分级。

### Blocker（严重项，触发即审查不通过）

| 规则ID | 条款来源 | 规则摘要 | 适用阶段 |
|--------|---------|---------|---------|
| **ST-01** | 维度建模强制规范 | STTM 矩阵与 ddl.sql、etl.sql 字段及加工逻辑一致 | DDL设计审查/二 |
| **D-01** | 分层边界与合法输入 | 禁止 DWS/DM 直接读取 ODS | ETL查询审查 |
| **D-02** | 分层边界与合法输入 | 维度表须在 DIM 层，禁止其它层单独建维表 | DDL设计审查 |
| **D-03** | 全局分层红线 | 禁止跨层反向读取（如 DWD 读 DWS/DM、DIM 读下层事实） | ETL查询审查 |
| **D-05** | 全局分层红线 | 禁止跳过 ODS 层直接建设下层表 | ETL查询审查 |
| **N-01** | 表命名总规则 / 代码格式 | 表名符合分层命名格式（小写英文字母+下划线，禁止拼音/大写混乱/非法字符） | DDL设计审查 |
| **N-02** | 表命名总规则 / 全局固定缩写字典 | 业务域/主题域缩写在全局缩写字典内 | DDL设计审查 |
| **F-01** | 全表强制必填字段 | 所有表须包含 etl_update_time（etl_create_time 按需使用） | DDL设计审查 |
| **F-03** | 字段命名总规则 / 字段后缀标准 | 字段命名符合后缀规范，禁止 SQL 保留字/纯拼音 | DDL设计审查 |
| **F-04** | 数据类型标准 | 金额类字段须 decimal(19,4)，禁止 float/double | DDL设计审查 |
| **F-05** | SQL编写规范 | 禁止 SELECT *；分区字段须显式列出 | ETL查询审查 |
| **F-06** | 数据类型标准 | 日期类字段（_dt）须 string 类型格式 yyyyMMdd，禁止 date/int | DDL设计审查 |
| **F-07** | 数据类型标准 | 时间戳类字段（_tm）须 datetime/timestamp，禁止 varchar/string | DDL设计审查 |
| **F-08** | 数据类型标准 | 枚举值/编码类字段须 string，禁止 int/tinyint | DDL设计审查 |
| **M-01** | 维度建模强制规范 | 事实表（DWD/DWS/DM）须有主键/联合主键，与需求 Grain 一致 | DDL设计审查 |
| **M-03** | 维度建模强制规范 | 事实表度量空值用 0 填充；维度外键空值须用默认值关联，禁止 NULL 关联 | ETL查询审查 |
| **Q-01** | 维度建模强制规范 | 比率计算须 NULLIF 防除零 | ETL查询审查 |
| **S-01** | 分层边界与合法输入 | MC→Hologres 须用外表等合规同步方案（若有同步设计） | DDL设计审查/二 |
| **E-01** | 环境与参数化强制规范 | 禁止硬编码库名，须使用 ${db_ods} 等变量 | DDL设计审查/二 |
| **E-02** | 环境与参数化强制规范 | 增量分区过滤强制使用 ${bizdate} 等业务日期参数 | ETL查询审查 |
| **P-01** | 分区与生命周期强制规范 | 分区表主分区字段须使用 part_ymd/part_ym/part_yw，格式 yyyy-MM-dd/yyyy-MM/yyyy-w | DDL设计审查 |
| **DQC-01** | 数据质量监控标准 | 主键唯一性：事实表/维度表主键禁止重复 | ETL查询审查 |
| **DQC-02** | 数据质量监控标准 | 字段非空性：主键、审计字段（etl_update_time）、核心维度外键禁止为 NULL | ETL查询审查 |

### Warning（警告项，不阻断但须记录）

| 规则ID | 条款来源 | 规则摘要 | 适用阶段 |
|--------|---------|---------|---------|
| **C-01** | 数据质量监控标准 | 建议在数仓设计.md 给出 DQC 规则要点（主键唯一性/非空性/枚举/波动监控） | DDL设计审查 |
| **C-02** | 存量表变更强制规范 | 存量变更优先 ALTER，避免删表重建 | DDL设计审查/二 |
| **C-03** | 存量表变更强制规范 | 新增字段建议可 NULL 或提供默认值以兼容存量 | DDL设计审查 |
| **D-04** | 分层边界与合法输入 | DWS 须有 2+ DM 下游复用；须包含实质性聚合计算，禁止字段与DWD高度雷同（>80%字段直透）且无聚合的"伪DWS" | DDL设计审查 |
| **E-03** | 调度元数据规范 | 建议含调度元数据注释（Upstream/Schedule/Priority） | ETL查询审查 |
| **L-01** | 分区与生命周期强制规范 | 生命周期与保留策略建议合规 | DDL设计审查 |
| **M-02** | 维度建模强制规范 | 事实表避免冗余维度属性（应下沉维表） | ETL查询审查 |
| **N-03** | 全局固定缩写字典 | 临时表/备份表须规范后缀（_tmp / _bak_yyyyMMdd） | DDL设计审查 |
| **Q-02** | SQL编写规范 | 字符串展示建议 COALESCE 兜底 | ETL查询审查 |
| **Q-03** | 维度建模强制规范 | 同一源表建议单次扫描，复用 CTE | ETL查询审查 |
| **S-02** | 分层边界与合法输入 | 前端/加速层查询建议关联维表下拉，优先 WITH | ETL查询审查 |

---

## 二、审查执行逻辑

> 本表定义各规则的**校验方法与自动化方向**，供审查时使用。

### DDL设计审查适用（DDL 层面可直接检查）

| 规则ID | 校验逻辑（可自动化方向） |
|--------|--------------------------|
| ST-01 | 比对 `数仓设计.md` STTM 矩阵与 `src/*_DDL.sql`（字段名、类型、注释、主键），是否一致 |
| N-01 | 正则校验 `src/*_DDL.sql` 中所有表名是否符合分层命名格式 |
| N-02 | 对照 `dw-common.md` 全局固定缩写字典，校验业务域/主题域缩写合法性 |
| D-02 | 表名与分层前缀判断（dim_ 开头且含维度属性 → 判定为DIM）；扫描 `src/*_DDL.sql` |
| F-01 | 扫描 DDL 是否含 etl_update_time |
| F-03 | 正则 + SQL 保留字表扫描 DDL 字段名 |
| F-04 | 扫描 DDL 字段类型，金额类字段（_amt）须 decimal，禁止 float/double |
| F-06 | 扫描 DDL，_dt 后缀字段须为 string 类型，禁止 date/int |
| F-07 | 扫描 DDL，_tm 后缀字段须为 datetime/timestamp，禁止 varchar/string |
| F-08 | 扫描 DDL，枚举值/编码类字段须 string，禁止 int/tinyint |
| M-01 | 对照需求分析报告 Grain 与 DDL 主键定义是否一致 |
| P-01 | 扫描 DDL 分区定义（PARTITION BY），主分区字段须为 part_ymd/part_ym/part_yw |
| S-01 | 若 `数仓设计.md` 已含同步/加速方案：检查文档表述是否满足外表/抽数红线；无则标「不适用」 |
| E-01 | 扫描 `src/*_DDL.sql`，禁止出现物理库名（须用 ${db_xxx} 变量） |
| C-01 | 检查 `数仓设计.md` 是否含 DQC 规则要点章节 |
| C-02 | 检查 `*_DDL.sql` 是否有 ALTER 语句而非 CREATE TABLE |
| C-03 | 检查新增字段是否有 NULL 或 DEFAULT 约束 |
| D-04 | 检查 DWS 表是否被 2+ DM 表引用（依赖图分析）；启发式扫描 DWS SELECT 列表与上游 DWD 字段重合度，超过 80% 且无聚合计算（无 SUM/COUNT/AVG/MAX等）则触发 Warning |
| N-03 | 表名正则扫描，临时表须 _tmp 后缀，备份表须 _bak_yyyyMMdd 后缀 |
| L-01 | 检查表属性（生命周期、保留策略）是否声明 |
| E-03 | 扫描 `src/*_DDL.sql` 注释块是否含 Upstream/Schedule/Priority |

### ETL查询审查适用（ETL/查询层面检查）

| 规则ID | 校验逻辑（可自动化方向） |
|--------|--------------------------|
| D-01 | 扫描 `src/*_etl.sql`、`src/查询.sql` 的 FROM/JOIN，DWS/DM 直连 ods_ 即触发 |
| D-03 | 扫描 `src/*_etl.sql` 的 FROM/JOIN 分层前缀，DWD/DIM 读下层即触发 |
| D-05 | 扫描 `src/*_etl.sql` FROM/JOIN，检测是否存在跳过分层（如 dwd 直接从 ods 取数而非 dwd→dws） |
| F-05 | 扫描 `src/*_etl.sql`、`src/查询.sql`，禁止 SELECT * |
| M-03 | 扫描 ETL 逻辑，检查度量字段（_qty/_amt）是否有 COALESCE(..., 0) 兜底；检查维度外键 JOIN 条件是否有默认值填充 |
| Q-01 | 扫描 `src/*_etl.sql`、`src/查询.sql` 除法表达式，比率计算须有 NULLIF 防护 |
| E-01 | 扫描全部 SQL 脚本，禁止硬编码库名 |
| E-02 | 扫描 WHERE 分区条件，须使用 ${bizdate} / ${job_time} 等变量，禁止硬编码日期 |
| E-03 | 扫描 `src/*_etl.sql` 注释块是否含 Upstream/Schedule/Priority |
| DQC-01 | 分区内 GROUP BY 主键 + HAVING COUNT(1) > 1，任意结果 > 0 则触发 |
| DQC-02 | 扫描 ETL 逻辑，检测主键/审计字段/核心维度外键是否有可能写入 NULL（不含 COALESCE 填充路径） |
| M-02 | 启发式检查事实表 SELECT 是否冗余包含维度属性（应通过 JOIN DIM 获取） |
| Q-02 | 扫描 SELECT 列表，字符串字段建议有 COALESCE 兜底 |
| Q-03 | 扫描同一 ETL 内是否有重复 FROM 同一源表（应使用 CTE 复用） |
| S-02 | 扫描 `src/查询.sql`，建议使用 WITH 复用维表关联 |

---

## 三、分阶段审查（强制）

### 3.1 DDL设计审查 — 结构与设计（`dw-model` 落地 DDL 后执行）

| 类型 | 适用规则 ID | 说明 |
|------|-------------|------|
| Blocker | **ST-01, N-01, N-02, D-02, F-01, F-03, F-04, M-01** | 以需求报告 + 设计 + `src/*_DDL.sql` 为输入 |
| Blocker | **E-01, P-01, F-06, F-07, F-08** | 扫描 `src/*_DDL.sql`（E-01 至少覆盖 DDL 文件；P-01/F-06~F-08 为新增覆盖） |
| Blocker | **S-01** | 若 `数仓设计.md` 含同步方案则审查文档红线；无则标「不适用」 |
| Blocker | **D-01, D-03, D-05, F-05, Q-01, M-03, DQC-01, DQC-02, E-02** | **留待ETL查询审查判定**；须在报告中「留待ETL查询审查」逐条列出 |
| Warning | **C-01, C-02, C-03, D-04, N-03, L-01** | 可检则检 |
| Warning | **S-02, E-03, Q-02, Q-03, M-02** | 本阶段不强制，留待ETL查询审查 |

**DDL设计审查通过（0 Blocker）**：允许进入 **dw-dev**；不代表分层 FROM/JOIN、ETL 质量已达标。

### 3.2 ETL查询审查 — 实现全量（ETL/查询就绪后执行）

| 类型 | 适用规则 |
|------|----------|
| Blocker / Warning | **第一节、第二节全部规则** 按条文全文执行 |
| **ST-01** | 完整三方：**需求 Mapping ↔ STTM ↔ `*_DDL.sql` + `*_etl.sql`（及已存在的 `查询.sql`）** |
| **D-05, M-03, DQC-01, DQC-02, E-02** | ETL查询审查强制检查（新增 Blocker） |

**ETL查询审查通过（0 Blocker）**：进入 **dw-test** 的强制前置之一。

### 3.3 触发约定

| 时机 | 阶段 |
|------|------|
| `src/*_DDL.sql` 首次落地 / `dw-model` 闭环 | **DDL设计审查**（须执行） |
| `dw-dev` 写入或变更 `*_etl.sql`、`查询.sql` | **ETL查询审查**（强制，须同轮执行） |
| 用户仅说「检查规范」且目录下已有 ETL | 默认ETL查询审查；仅有 DDL 且无 ETL → DDL设计审查 |

### 3.4 与测试门禁的关系

进入 **`dw-test`** 前须满足 [dw-workflow.md](./dw-workflow.md) **§5.2 进入 dw-test 的前置审查**。

### 3.5 `verify-fix` 模式

| 项 | 说明 |
|----|------|
| **目的** | 在不重复全量扫规则的前提下，核验当前 `审查报告.md` 中已记录 Blocker 是否已消除 |
| **前置** | 同需求同阶段内已执行过至少一次 **full**；当前报告中 Blocker > 0 |
| **禁止** | 不可替代 dw-workflow.md **首次必须 full 的时点**（DDL 后首次DDL设计审查、每次 ETL/查询变更后第一次ETL查询审查必须 full） |
| **产出** | 更新 `审查报告.md`（文首概要 + §六最小附页；三、严重失败项与上轮对照） |
| **新发现问题** | 若发现新 Blocker（上轮未列），须在报告中新增并注明「建议补跑 full」 |
| **0 Blocker** | 与 full 结束于 0 Blocker 同等满足 dw-workflow.md §5.2 进入 dw-test 的前置审查 门禁语义 |

---

> **变更历史**：见 `git log --oneline .claude/rules/dw-review-rules.md`
