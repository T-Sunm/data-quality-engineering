{{ config(materialized='table' if target.name == 'pipeline' else 'view') }}

SELECT
    {% if target.name == 'pipeline' %}
    pipeline_run_id,
    TRIM("Station name") AS station_name,
    TRIM("Url") AS station_url,
    TRY_CAST(SPLIT_PART("Location", ',', 1) AS DOUBLE) AS latitude,
    TRY_CAST(SPLIT_PART("Location", ',', 2) AS DOUBLE) AS longitude,
    CASE
        WHEN "_station_id" = '13252' THEN 'cao-bang' -- cem.gov.vn has no city slug
        WHEN city_slug = 'hanoi' THEN 'ha-noi'
        ELSE NULLIF(city_slug, '')
    END AS city_key,
    CASE WHEN TRIM("Dominent pollutant") NOT IN ('', '-', 'aqi')
         THEN TRIM("Dominent pollutant") END AS dominant_pollutant,
    {% for field in ['PM2.5', 'PM10', 'CO', 'NO2', 'O3', 'SO2', 'Humidity', 'Temperature', 'Pressure', 'Wind', 'Dew'] %}
    TRY_CAST(REPLACE("{{ field }}", ',', '') AS DOUBLE) AS {{ field | lower | replace('.', '') }},
    {% endfor %}
    {% endif %}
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
{% if target.name == 'pipeline' %}
CROSS JOIN LATERAL (
    SELECT REGEXP_EXTRACT(LOWER("Url"), '/city/vietnam/([^/?#]+)', 1) AS city_slug
) AS location_data
{% endif %}
