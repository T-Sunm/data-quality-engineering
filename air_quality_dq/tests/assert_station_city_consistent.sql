{{ config(enabled=target.name == 'pipeline') }}

SELECT station_id
FROM {{ ref('stg_air_quality') }}
GROUP BY station_id
HAVING COUNT(DISTINCT city_key) <> 1 OR COUNT(city_key) <> COUNT(*)
