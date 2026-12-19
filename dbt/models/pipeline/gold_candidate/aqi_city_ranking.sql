WITH monthly AS (
    SELECT
        city_key,
        city_name,
        DATE_TRUNC('month', observation_date)::DATE AS month_start,
        COUNT(avg_aqi) AS days_with_aqi,
        AVG(avg_aqi) AS avg_daily_aqi
    FROM {{ ref('aqi_daily_summary') }}
    GROUP BY city_key, city_name, month_start
)
SELECT
    *,
    CASE WHEN days_with_aqi > 0 THEN
        DENSE_RANK() OVER (PARTITION BY month_start ORDER BY avg_daily_aqi DESC NULLS LAST)
    END AS aqi_rank
FROM monthly
