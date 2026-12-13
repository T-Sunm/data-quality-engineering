{{ config(enabled=target.name == 'pipeline') }}

SELECT city_key, month_start
FROM {{ ref('aqi_city_ranking') }}
QUALIFY city_key IS NULL OR month_start IS NULL
   OR (days_with_aqi = 0) <> (avg_daily_aqi IS NULL)
   OR (avg_daily_aqi IS NULL AND aqi_rank IS NOT NULL)
   OR (avg_daily_aqi IS NOT NULL AND aqi_rank IS DISTINCT FROM
       DENSE_RANK() OVER (PARTITION BY month_start ORDER BY avg_daily_aqi DESC NULLS LAST))
   OR COUNT(*) OVER (PARTITION BY city_key, month_start) > 1
