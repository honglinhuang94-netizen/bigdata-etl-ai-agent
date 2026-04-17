-- ************************************************************************************************
-- 表说明：${TABLE_COMMENT}
-- 业务域：${BIZ_DOMAIN}
-- 主题域：${SUBJECT_AREA}
-- 依赖表：${DEPENDENT_TABLES}
-- 业务粒度：${GRAIN}
-- 更新频率：${FREQUENCY}
-- 目标环境：StarRocks
-- 头模板修订：v0.1.0（技能/流程版本见项目 .claude/rules/dw-canonical.md）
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
DISTRIBUTED BY HASH(${PK_COLUMNS})
PROPERTIES (
    "replication_num" = "${REPLICATION_NUM}"
);
