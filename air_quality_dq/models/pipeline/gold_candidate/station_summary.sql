SELECT
    f.station_id,
    s.station_name,
    d.month_start,
    COUNT(*) AS observation_count,
    COUNT(f.aqi_index) AS aqi_count,
    COUNT(*) - COUNT(f.aqi_index) AS missing_aqi_count,
    ROUND(100.0 * COUNT(f.aqi_index) / COUNT(*), 2) AS completeness_pct,
    AVG(f.aqi_index) AS avg_aqi
FROM {{ ref('fact_aqi') }} AS f
LEFT JOIN {{ ref('dim_station') }} AS s USING (station_id)
LEFT JOIN {{ ref('dim_date') }} AS d USING (date_key)
GROUP BY f.station_id, s.station_name, d.month_start
