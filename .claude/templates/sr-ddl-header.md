-- ************************************************************************************************
-- 表说明：${TABLE_COMMENT}
-- 业务域：${BIZ_DOMAIN}
-- 主题域：${SUBJECT_AREA}
-- 依赖表：${DEPENDENT_TABLES}
-- 业务粒度：${GRAIN}
-- 更新频率：${FREQUENCY}
-- 目标环境：StarRocks（加速层）
-- 头模板修订：v0.2.0（技能/流程版本见项目 .claude/rules/dw-canonical.md）
-- 创建日期：${CREATE_DATE}
-- ************************************************************************************************

-- ====================================== StarRocks 建表语句（DDL）======================================
-- 使用说明：
-- 1. 分区字段（${PART_FIELD}）须与 ${COLUMNS_DEFINITION} 中的分区列名一致，且只在一处定义
-- 2. ${PARTITION_RANGE} 为分区范围定义，格式示例：PARTITION p VALUES LESS THAN (MAXVALUE)
-- 3. DISTRIBUTED BY HASH 的列须是主键列子集，建议与分区键一致以减少跨分片JOIN开销
-- 4. ${REPLICATION_NUM} 建议配置为 3（生产环境）
-- =================================================================================================

CREATE TABLE IF NOT EXISTS ${DB_NAME}.${TABLE_NAME} (
    ${COLUMNS_DEFINITION},
    etl_update_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '数据最后更新时间',
    PRIMARY KEY (${PK_COLUMNS})
)
COMMENT '${TABLE_COMMENT}'
PARTITION BY RANGE (${PART_FIELD}) (
    ${PARTITION_RANGE}
)
DISTRIBUTED BY HASH (${PK_COLUMNS})
PROPERTIES (
    "replication_num" = "${REPLICATION_NUM}"
);
