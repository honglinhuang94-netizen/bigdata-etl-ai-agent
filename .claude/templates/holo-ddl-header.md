-- ************************************************************************************************
-- 表说明：${TABLE_COMMENT}
-- 业务域：${BIZ_DOMAIN}
-- 主题域：${SUBJECT_AREA}
-- 依赖表：${DEPENDENT_TABLES}
-- 业务粒度：${GRAIN}
-- 更新频率：${FREQUENCY}
-- 目标环境：Hologres（内部表 + Foreign Table）
-- 头模板修订：v0.3.0（技能/流程版本见项目 .claude/rules/dw-canonical.md）
-- 创建日期：${CREATE_DATE}
-- 参考：https://help.aliyun.com/zh/hologres/developer-reference/create-tables
-- ************************************************************************************************

-- ====================================== Hologres 内部表 ======================================
-- 使用说明：
-- 1. 推荐使用 Hologres V2.1+ 新版语法，WITH 中指定 orientation/clustering_key/event_time_column
-- 2. ${PK_COLUMNS} 为主键列，须与 ${COLUMNS_DEFINITION} 中定义一致
-- 3. ${DISTRIBUTION_KEY} 为分布键，建议使用高频 JOIN 列或主键列
-- 4. 须执行 COMMENT ON TABLE / COMMENT ON COLUMN 添加注释
-- 5. 建完内部表后须执行 ANALYZE TABLE 收集统计信息
-- 6. 分区表须使用 PARTITION BY LIST (dt) 且主键须包含分区字段
-- =================================================================================================

-- ====================================== 单表语法（推荐） =====================================
BEGIN;

CREATE TABLE IF NOT EXISTS ${DB_NAME}.${TABLE_NAME} (
    ${COLUMNS_DEFINITION},
    etl_update_time TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (${PK_COLUMNS})
)
WITH (
    orientation = 'column',
    distribution_key = '${DISTRIBUTION_KEY}',
    clustering_key = '${CLUSTERING_KEY}',
    event_time_column = '${EVENT_TIME_COLUMN}',
    bitmap_columns = '${BITMAP_COLUMNS}',
    dictionary_encoding_columns = '${DICTIONARY_ENCODING}'
);

-- 表注释
COMMENT ON TABLE ${DB_NAME}.${TABLE_NAME} IS '${TABLE_COMMENT}';
-- 字段注释（按需逐列添加）
-- COMMENT ON COLUMN ${DB_NAME}.${TABLE_NAME}.col_name IS '字段说明';

COMMIT;

-- 收集统计信息（建表后必须执行）
ANALYZE TABLE ${DB_NAME}.${TABLE_NAME};

-- ====================================== 分区表语法（按需） =====================================
-- 分区表示例（PARTITION BY LIST）
BEGIN;

CREATE TABLE IF NOT EXISTS ${DB_NAME}.${TABLE_NAME}_part (
    ${COLUMNS_DEFINITION},
    etl_update_time TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    dt TEXT NOT NULL,
    PRIMARY KEY (${PK_COLUMNS}, dt)
)
PARTITION BY LIST (dt)
WITH (
    orientation = 'column',
    distribution_key = '${DISTRIBUTION_KEY}',
    clustering_key = '${CLUSTERING_KEY}',
    event_time_column = '${EVENT_TIME_COLUMN}'
);

-- 创建子分区
CREATE TABLE IF NOT EXISTS ${DB_NAME}.${TABLE_NAME}_part_20260101
    PARTITION OF ${DB_NAME}.${TABLE_NAME}_part FOR VALUES IN ('20260101');

-- 更多子分区按需创建...

COMMIT;

-- ====================================== Hologres Foreign Table（外表） ======================================
-- 外表（_outer 后缀）- 用于访问 MC/Hive 等外部数据源
-- 使用说明：
-- 1. 外表为只读，无需主键和分布键
-- 2. OPTIONS 中 link_name 对应 CREATE SERVER 时定义的连接名
-- 3. 常用外部数据源：MC（MaxCompute）、Hive、Pg 等
-- =================================================================================================

CREATE FOREIGN TABLE IF NOT EXISTS ${DB_NAME}.${TABLE_NAME}_outer (
    ${COLUMNS_DEFINITION},
    etl_update_time TIMESTAMPTZ
)
SERVER ${FOREIGN_SERVER_NAME}
OPTIONS (
    ${FOREIGN_TABLE_OPTIONS}
    -- MC 示例：link_name 'mc_inside', table_name 'project.table_name'
    -- Hive 示例：link_name 'hive_meta', table_name 'db.table_name'
);