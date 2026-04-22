-- ************************************************************************************************
-- 表说明：${TABLE_COMMENT}
-- 业务域：${BIZ_DOMAIN}
-- 主题域：${SUBJECT_AREA}
-- 依赖表：${DEPENDENT_TABLES}
-- 业务粒度：${GRAIN}
-- 更新频率：${FREQUENCY}
-- 目标环境：MaxCompute（ODPS）
-- 头模板修订：v0.2.0（技能/流程版本见项目 .claude/rules/dw-canonical.md）
-- 创建日期：${CREATE_DATE}
-- 参考：https://help.aliyun.com/zh/maxcompute/user-guide/create-table
-- ************************************************************************************************

-- ====================================== MaxCompute 建表语法 =====================================
-- 使用说明：
-- 1. 分区列不能在主字段列表中定义，须在 PARTITIONED BY 中单独声明
-- 2. 生命周期 LIFECYCLE 单位为天，非分区表自最后修改计算，分区表按分区 LastModifiedTime
-- 3. 聚簇表（CLUSTERED BY）可提升 JOIN 性能，SORTED BY 指定排序方式
-- 4. TBLPROPERTIES 可设置事务性（transactional）、写入 bucket 数等
-- 5. 支持 DEFAULT 值（但数仓规范禁止依赖默认值）
-- =================================================================================================

-- ====================================== 标准建表（分区表） =====================================
CREATE TABLE IF NOT EXISTS ${DB_NAME}.${TABLE_NAME} (
    ${COLUMNS_DEFINITION},
    etl_update_time TIMESTAMP COMMENT '数据最后更新时间'
)
COMMENT '${TABLE_COMMENT}'
PARTITIONED BY (${PART_FIELD})
LIFECYCLE ${LIFECYCLE_DAYS};

-- ====================================== 聚簇表（按需，提升 JOIN 性能） =====================================
-- 注意：CLUSTERED BY / SORTED BY 须在 PARTITIONED BY 之后
-- INTO N BUCKETS 指定桶数，通常设置为 64 或 128
CREATE TABLE IF NOT EXISTS ${DB_NAME}.${TABLE_NAME}_clustered (
    ${COLUMNS_DEFINITION},
    etl_update_time TIMESTAMP COMMENT '数据最后更新时间'
)
COMMENT '${TABLE_COMMENT}'
PARTITIONED BY (${PART_FIELD})
CLUSTERED BY (${CLUSTER_KEY}) SORTED BY (${SORT_KEY}) INTO ${BUCKET_NUM} BUCKETS
LIFECYCLE ${LIFECYCLE_DAYS};

-- ====================================== 事务表（Delta Table，按需） =====================================
-- TBLPROPERTIES 设置 transactional=true 后支持行级更新/删除
-- 注意：PRIMARY KEY NOT ENFORCED 须在 PARTITIONED BY 之后，TBLPROPERTIES 之前
CREATE TABLE IF NOT EXISTS ${DB_NAME}.${TABLE_NAME}_delta (
    ${COLUMNS_DEFINITION},
    etl_update_time TIMESTAMP COMMENT '数据最后更新时间'
)
COMMENT '${TABLE_COMMENT}'
PARTITIONED BY (${PART_FIELD})
PRIMARY KEY (${PK_COLUMNS}) NOT ENFORCED
TBLPROPERTIES (
    "transactional" = "true",
    "write.bucket.num" = "${WRITE_BUCKET_NUM}"
);

-- ====================================== ETL 逻辑示例 =============================================
-- INSERT OVERWRITE 写入分区数据（注意 PARTITION 后的括号）
SET odps.sql.type.system.odps2 = true;
INSERT OVERWRITE TABLE ${DB_NAME}.${TABLE_NAME} PARTITION (${PART_FIELD})
SELECT
    ${SELECT_COLUMNS},
    CURRENT_TIMESTAMP as etl_update_time
FROM ${SOURCE_TABLE}
WHERE dt = '${BIZ_DATE}';

-- ====================================== 外部表（按需，访问 OSS 等外部数据源） =======================
CREATE EXTERNAL TABLE IF NOT EXISTS ${DB_NAME}.${TABLE_NAME}_ext (
    ${COLUMNS_DEFINITION}
)
COMMENT '${TABLE_COMMENT}'
STORED AS ${FILE_FORMAT}
LOCATION '${OSS_LOCATION}';