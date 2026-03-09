{{ config(
    materialized='table',
    format='parquet',
    s3_data_dir=var('s3_bucket') ~ 'tables/',
    s3_data_naming='table',
    external_location=var('s3_bucket') ~ 'tables/silver_orders/'
) }}

SELECT 
    after.id AS order_id,
    after.customer_name,
    after.product_name,
    TRY_CAST(from_utf8(from_base64(after.price)) AS DOUBLE) AS price,
    CAST(from_iso8601_timestamp(after.order_date) AS TIMESTAMP) AS order_at,
    op AS operation_type,
    CAST(from_unixtime(CAST(ts_ms AS DOUBLE) / 1000.0) AS TIMESTAMP) AS kafka_timestamp
FROM {{ source('s3_staging', 'orders') }}
WHERE after.id IS NOT NULL