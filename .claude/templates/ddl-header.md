-- ************************************************************************************************
-- 表说明：${TABLE_COMMENT}
-- 业务域：${BIZ_DOMAIN}
-- 主题域：${SUBJECT_AREA}
-- 依赖表：${DEPENDENT_TABLES}
-- 业务粒度：${GRAIN}
-- 更新频率：${FREQUENCY} (分区字段: ${PART_FIELD})
-- 头模板修订：v0.1.3（技能/流程版本见项目 .claude/rules/dw-canonical.md）
-- 创建日期：${CREATE_DATE}
-- ************************************************************************************************

-- 建表语句 (DDL)
CREATE TABLE IF NOT EXISTS ${DB_NAME}.${TABLE_NAME} (
    ${COLUMNS_DEFINITION},
    etl_create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '数据首次插入时间',
    etl_update_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '数据最后更新时间',
    is_deleted TINYINT DEFAULT 0 COMMENT '逻辑删除位',
    PRIMARY KEY (${PK_COLUMNS})
)
COMMENT '${TABLE_COMMENT}'
PARTITION BY (${PART_FIELD})
${ENGINE_PROPERTIES};

-- ETL 逻辑 (DML)
INSERT OVERWRITE TABLE ${DB_NAME}.${TABLE_NAME} PARTITION (${PART_FIELD})
SELECT
    ${SELECT_COLUMNS},
    CURRENT_TIMESTAMP as etl_create_time,
    CURRENT_TIMESTAMP as etl_update_time,
    0 as is_deleted
FROM ${SOURCE_TABLE}
WHERE ${GLOBAL_FILTERS};
