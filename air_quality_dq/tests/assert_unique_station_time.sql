SELECT
    station_id,
    observation_time,
    COUNT(*) AS duplicate_count

FROM {{ ref('stg_air_quality') }}

GROUP BY
    station_id,
    observation_time

HAVING COUNT(*) > 1
