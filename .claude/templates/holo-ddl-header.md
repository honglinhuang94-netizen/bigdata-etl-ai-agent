-- ************************************************************************************************
-- Hologres 建表语句（含内部表 + 外表）
-- 表说明：${TABLE_COMMENT}
-- 业务域：${BIZ_DOMAIN}
-- 主题域：${SUBJECT_AREA}
-- 依赖表：${DEPENDENT_TABLES}
-- 业务粒度：${GRAIN}
-- 更新频率：${FREQUENCY}
-- 目标环境：Hologres（内部表 + Foreign Table）
-- 头模板修订：v0.2.0（技能/流程版本见项目 .claude/rules/dw-canonical.md）
-- 创建日期：${CREATE_DATE}
-- ************************************************************************************************

-- ====================================== Hologres 内部表 ======================================
-- 建表语句 (DDL) - 内部物理表
CREATE TABLE IF NOT EXISTS ${DB_NAME}.${TABLE_NAME} (
    ${COLUMNS_DEFINITION},
    etl_create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '数据首次插入时间',
    etl_update_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '数据最后更新时间',
    is_deleted SMALLINT DEFAULT 0 COMMENT '逻辑删除位',
    PRIMARY KEY (${PK_COLUMNS})
)
COMMENT '${TABLE_COMMENT}'
PARTITION BY (${PART_FIELD});

-- ====================================== Hologres Foreign Table ======================================
-- 外表（_outer 后缀）- 用于访问 MC/Hive 数据源
CREATE FOREIGN TABLE IF NOT EXISTS ${DB_NAME}.${TABLE_NAME}_outer (
    ${COLUMNS_DEFINITION},
    etl_create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '数据首次插入时间',
    etl_update_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '数据最后更新时间',
    is_deleted SMALLINT DEFAULT 0 COMMENT '逻辑删除位'
)
SERVER ${FOREIGN_SERVER_NAME}
OPTIONS (
    ${FOREIGN_TABLE_OPTIONS}
);
