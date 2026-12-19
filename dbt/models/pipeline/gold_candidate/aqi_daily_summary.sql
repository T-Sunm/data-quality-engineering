SELECT
    s.city_key,
    s.city_name,
    f.date_key AS observation_date,
    COUNT(*) AS observation_count,
    COUNT(f.aqi_index) AS aqi_count,
    AVG(f.aqi_index) AS avg_aqi,
    MIN(f.aqi_index) AS min_aqi,
    MAX(f.aqi_index) AS max_aqi
FROM {{ ref('fact_aqi') }} AS f
LEFT JOIN {{ ref('dim_station') }} AS s USING (station_id)
GROUP BY s.city_key, s.city_name, f.date_key
