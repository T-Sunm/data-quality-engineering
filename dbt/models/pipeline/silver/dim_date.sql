WITH dates AS (
    SELECT DISTINCT (observation_time AT TIME ZONE 'Asia/Ho_Chi_Minh')::DATE AS date_key
    FROM {{ ref('stg_air_quality') }}
)
SELECT
    date_key,
    DATE_TRUNC('month', date_key)::DATE AS month_start,
    YEAR(date_key) AS calendar_year,
    MONTH(date_key) AS calendar_month,
    ISODOW(date_key) AS day_of_week
FROM dates
