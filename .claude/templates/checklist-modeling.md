# 建模/审查共用检查清单（引用式）

> version: 0.2.0
> last_updated: 2026-04-14

## 分层规范

- [ ] ODS → DWD/DWS → DIM → DM → HOLOGRES/StarRocks 加速层
- [ ] D-02: 维度表须在 DIM 层，禁止其它层单独建维表
- [ ] D-01: 禁止 DWS/DM 直接读取 ODS
- [ ] D-05: 禁止跳过 ODS 层直接建设下层表
- [ ] DIM/DWD 可直接引用 ODS
- [ ] HOLOGRES/StarRocks 为加速层，用于 BI 和报表查询

## 命名规范

- [ ] N-01: 表名符合分层命名格式（小写英文字母+下划线，禁止拼音/大写混乱/非法字符）
- [ ] N-02: 业务域/主题域缩写在全局缩写字典内
- [ ] F-03: 字段命名符合后缀规范，禁止 SQL 保留字/纯拼音

## 字段与审计规范

- [ ] F-01: 所有表包含 `etl_update_time`
- [ ] P-01: 分区字段须为 `part_ymd` / `part_ym` / `part_yw`
- [ ] F-06: 日期类字段（_dt）须 string(yyyyMMdd)，禁止 date/int
- [ ] F-07: 时间戳类字段（_tm）须 datetime/timestamp，禁止 varchar/string
- [ ] F-08: 枚举值/编码类字段须 string，禁止 int/tinyint

## 模型与主键规范

- [ ] M-01: 事实表须有主键/联合主键，与需求 Grain 一致
- [ ] ST-01: STTM 矩阵与 `src/*_DDL.sql` 字段及加工逻辑一致
- [ ] D-02: 维度表须在 DIM 层

## SQL 质量

- [ ] Q-01: 比率计算须 NULLIF 防除零
- [ ] F-05: 禁止 SELECT *；分区字段须显式列出
- [ ] E-01: 禁止硬编码库名，须使用 `${db_xxx}` 变量
- [ ] E-02: 增量分区过滤须使用 `${bizdate}` 等业务日期参数
- [ ] Q-03: 同一源表建议单次扫描，复用 CTE

## 同步与查询规范

- [ ] S-01: MC→Hologres 须用外表等合规同步方案
- [ ] S-02: 前端/加速层查询建议关联维表下拉，优先 WITH

## 变更规范

- [ ] C-02: 存量变更优先 ALTER，避免删表重建
- [ ] C-03: 新增字段建议可 NULL 或提供默认值以兼容存量
