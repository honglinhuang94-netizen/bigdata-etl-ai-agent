-- ************************************************************************************************
-- 表说明：${TABLE_COMMENT}
-- 业务域：${BIZ_DOMAIN}
-- 主题域：${SUBJECT_AREA}
-- 依赖表：${DEPENDENT_TABLES}
-- 业务粒度：${GRAIN}
-- 更新频率：${FREQUENCY}
-- 目标环境：MaxCompute（ODPS）
-- 头模板修订：v0.2.0
-- 创建日期：${CREATE_DATE}
-- ************************************************************************************************

-- 标准建表（分区表）
CREATE TABLE IF NOT EXISTS ${DB_NAME}.${TABLE_NAME} (
    ${COLUMNS_DEFINITION},
    etl_update_time TIMESTAMP COMMENT '数据最后更新时间'
)
COMMENT '${TABLE_COMMENT}'
PARTITIONED BY (${PART_FIELD})
LIFECYCLE ${LIFECYCLE_DAYS};

-- ETL 逻辑示例
SET odps.sql.type.system.odps2 = true;
INSERT OVERWRITE TABLE ${DB_NAME}.${TABLE_NAME} PARTITION (${PART_FIELD})
SELECT
    ${SELECT_COLUMNS},
    CURRENT_TIMESTAMP as etl_update_time
FROM ${SOURCE_TABLE}
WHERE dt = '${BIZ_DATE}';
