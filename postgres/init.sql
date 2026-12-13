CREATE SCHEMA IF NOT EXISTS bronze;
CREATE SCHEMA IF NOT EXISTS silver;
CREATE SCHEMA IF NOT EXISTS gold_candidate;
CREATE SCHEMA IF NOT EXISTS gold_published;
CREATE SCHEMA IF NOT EXISTS quality_results;

CREATE TABLE IF NOT EXISTS quality_results.validation_runs (
    pipeline_run_id uuid NOT NULL,
    execution_id uuid NOT NULL,
    tool text NOT NULL,
    stage text NOT NULL,
    dataset text NOT NULL,
    rule_definition_version text NOT NULL,
    executed_at timestamptz NOT NULL,
    decision text NOT NULL,
    results jsonb NOT NULL,
    PRIMARY KEY (pipeline_run_id, tool, execution_id, stage)
);

CREATE TABLE IF NOT EXISTS quality_results.remediation_runs (
    pipeline_run_id uuid NOT NULL,
    reason text NOT NULL,
    record_count integer NOT NULL,
    PRIMARY KEY (pipeline_run_id, reason)
);

CREATE TABLE IF NOT EXISTS bronze.air_quality_remediated (
    "Station ID" text, "AQI index" text, "Location" text, "Station name" text,
    "Url" text, "Dominent pollutant" text, "CO" text, "Dew" text,
    "Humidity" text, "NO2" text, "O3" text, "Pressure" text, "PM10" text,
    "PM2.5" text, "SO2" text, "Temperature" text, "Wind" text,
    "Data Time S" text, "Data Time Tz" text, "Status" text, "Alert level" text,
    _station_id text, _observation_time text,
    pipeline_run_id uuid NOT NULL,
    source_file text NOT NULL,
    ingested_at timestamptz NOT NULL DEFAULT CURRENT_TIMESTAMP
);
