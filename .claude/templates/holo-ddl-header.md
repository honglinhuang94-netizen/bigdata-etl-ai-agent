-- ************************************************************************************************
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
-- 使用说明：
-- 1. 内部表必须指定主键（PRIMARY KEY）和分布键（distribution_key）
-- 2. ${PK_COLUMNS} 为主键列，须与 ${COLUMNS_DEFINITION} 中定义一致
-- 3. ${DISTRIBUTION_KEY} 为分布键，建议使用高频 JOIN 列或主键列
-- 4. Hologres 不支持表级 COMMENT
-- =================================================================================================

CREATE TABLE IF NOT EXISTS ${DB_NAME}.${TABLE_NAME} (
    ${COLUMNS_DEFINITION},
    etl_update_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '数据最后更新时间',
    PRIMARY KEY (${PK_COLUMNS})
)
WITH (
    distribution_key = '${DISTRIBUTION_KEY}'
);

-- ====================================== Hologres Foreign Table ======================================
-- 外表（_outer 后缀）- 用于访问 MC/Hive 数据源
-- 使用说明：
-- 1. 外表为只读，无需主键和分布键
-- 2. ${FOREIGN_TABLE_OPTIONS} 格式示例：link_name '${LINK_NAME}', table_name '${SOURCE_TABLE_NAME}'
-- 3. 建完内部表后需执行 ANALYZE TABLE ${DB_NAME}.${TABLE_NAME} 收集统计信息
-- =================================================================================================

CREATE FOREIGN TABLE IF NOT EXISTS ${DB_NAME}.${TABLE_NAME}_outer (
    ${COLUMNS_DEFINITION},
    etl_update_time TIMESTAMP COMMENT '数据最后更新时间'
)
SERVER ${FOREIGN_SERVER_NAME}
OPTIONS (
    ${FOREIGN_TABLE_OPTIONS}
);
