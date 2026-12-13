{{ config(enabled=target.name == 'pipeline') }}

WITH staged AS (
    SELECT pipeline_run_id, station_id, observation_time, aqi_index
    FROM {{ ref('stg_air_quality') }}
),
facts AS (
    SELECT pipeline_run_id, station_id, observation_time, aqi_index
    FROM {{ ref('fact_aqi') }}
)
(SELECT * FROM staged EXCEPT ALL SELECT * FROM facts)
UNION ALL
(SELECT * FROM facts EXCEPT ALL SELECT * FROM staged)
