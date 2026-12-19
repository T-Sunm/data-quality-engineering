{{ config(enabled=target.name == 'pipeline') }}

WITH expected AS (
    SELECT
        station_id,
        DATE_TRUNC('month', date_key)::DATE AS month_start,
        COUNT(*) AS total,
        COUNT(*) FILTER (WHERE aqi_index IS NULL) AS missing
    FROM {{ ref('fact_aqi') }}
    GROUP BY station_id, month_start
)
SELECT station_id, month_start
FROM expected
FULL JOIN {{ ref('station_summary') }} USING (station_id, month_start)
QUALIFY observation_count IS DISTINCT FROM total
   OR missing_aqi_count IS DISTINCT FROM missing
   OR completeness_pct IS DISTINCT FROM ROUND(100.0 * (total - missing) / total, 2)
   OR COUNT(*) OVER (PARTITION BY station_id, month_start) > 1
