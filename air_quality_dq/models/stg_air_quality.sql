SELECT
    TRY_CAST("_station_id" AS BIGINT)
        AS station_id,

    TRY_CAST("_observation_time" AS TIMESTAMPTZ)
        AS observation_time,

    TRY_CAST(
        NULLIF(
            REPLACE(TRIM("AQI index"), ',', ''),
            ''
        ) AS DOUBLE
    ) AS aqi_index

FROM {{ source(
    'air_quality_input',
    'air_quality_remediated'
) }}
