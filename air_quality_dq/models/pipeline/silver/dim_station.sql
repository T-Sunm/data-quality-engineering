SELECT station_id, station_name, station_url, latitude, longitude, city_key
FROM {{ ref('stg_air_quality') }}
QUALIFY ROW_NUMBER() OVER (
    PARTITION BY station_id ORDER BY observation_time DESC
) = 1
