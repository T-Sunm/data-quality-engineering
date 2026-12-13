WITH observations AS (
    SELECT *, observation_time AT TIME ZONE 'Asia/Ho_Chi_Minh' AS local_time
    FROM {{ ref('stg_air_quality') }}
)
SELECT
    pipeline_run_id,
    station_id,
    observation_time,
    local_time::DATE AS date_key,
    HOUR(local_time) AS hour_key,
    city_key,
    aqi_index,
    dominant_pollutant,
    pm25, pm10, co, no2, o3, so2,
    humidity, temperature, pressure, wind, dew
FROM observations
