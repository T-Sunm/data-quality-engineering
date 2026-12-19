{{ config(enabled=target.name == 'pipeline') }}

WITH expected AS (
    SELECT s.city_key, f.date_key AS observation_date, COUNT(*) AS total, COUNT(f.aqi_index) AS valid_aqi
    FROM {{ ref('fact_aqi') }} AS f
    LEFT JOIN {{ ref('dim_station') }} AS s USING (station_id)
    GROUP BY s.city_key, f.date_key
)
SELECT city_key, observation_date
FROM expected
FULL JOIN {{ ref('aqi_daily_summary') }} USING (city_key, observation_date)
QUALIFY city_name IS NULL OR observation_date IS NULL
   OR observation_count IS DISTINCT FROM total
   OR aqi_count IS DISTINCT FROM valid_aqi
   OR (aqi_count = 0) <> (avg_aqi IS NULL)
   OR avg_aqi NOT BETWEEN min_aqi AND max_aqi
   OR COUNT(*) OVER (PARTITION BY city_key, observation_date) > 1
