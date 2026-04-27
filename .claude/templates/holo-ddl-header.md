-- ************************************************************************************************
-- 表说明：${TABLE_COMMENT}
-- 业务域：${BIZ_DOMAIN}
-- 主题域：${SUBJECT_AREA}
-- 依赖表：${DEPENDENT_TABLES}
-- 业务粒度：${GRAIN}
-- 更新频率：${FREQUENCY}
-- 目标环境：Hologres（内部表 + Foreign Table）
-- 头模板修订：v0.3.0
-- 创建日期：${CREATE_DATE}
-- ************************************************************************************************

-- Hologres 内部表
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

COMMENT ON TABLE ${DB_NAME}.${TABLE_NAME} IS '${TABLE_COMMENT}';

COMMIT;

ANALYZE TABLE ${DB_NAME}.${TABLE_NAME};

-- Hologres Foreign Table（外表）
CREATE FOREIGN TABLE IF NOT EXISTS ${DB_NAME}.${TABLE_NAME}_outer (
    ${COLUMNS_DEFINITION},
    etl_update_time TIMESTAMPTZ
)
SERVER ${FOREIGN_SERVER_NAME}
OPTIONS (
    ${FOREIGN_TABLE_OPTIONS}
);
