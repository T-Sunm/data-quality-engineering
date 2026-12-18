"""Report published AQI completeness and saved quality warnings."""

import os
import sys

import psycopg
from dotenv import load_dotenv

from pipeline.ingest import ROOT


def report(conn):
    months = conn.execute("""SELECT month_start, SUM(observation_count),
        SUM(missing_aqi_count), ROUND(100.0 * SUM(aqi_count) / SUM(observation_count), 2)
        FROM gold_published.station_summary
        GROUP BY month_start ORDER BY month_start""").fetchall()
    if not months:
        raise ValueError("No published station summary")
    print("MONTH        OBSERVATIONS  MISSING_AQI  COMPLETENESS_PCT")
    for month, observations, missing, completeness in months:
        print(f"{month}  {observations:12}  {missing:11}  {completeness:16.2f}")

    stations = conn.execute("""SELECT station_id, station_name,
        SUM(observation_count), SUM(missing_aqi_count),
        ROUND(100.0 * SUM(aqi_count) / SUM(observation_count), 2) AS completeness
        FROM gold_published.station_summary
        GROUP BY station_id, station_name
        ORDER BY completeness, station_id LIMIT 5""").fetchall()
    print("\nLOWEST COMPLETENESS BY STATION")
    for station_id, name, observations, missing, completeness in stations:
        print(f"station_id={station_id} name={name} observations={observations} "
              f"missing_aqi={missing} completeness_pct={completeness:.2f}")

    latest = conn.execute("""SELECT pipeline_run_id, execution_id, dataset, results
        FROM quality_results.validation_runs
        WHERE tool = 'dbt' AND stage = 'silver'
        ORDER BY executed_at DESC, execution_id DESC LIMIT 1""").fetchone()
    if latest is None:
        raise ValueError("No saved Silver test results")
    run_id, execution_id, dataset, results = latest
    print(f"\nLATEST SAVED CHECKS pipeline_run_id={run_id} execution_id={execution_id}")
    for check in results["tests"]:
        if check["status"] == "PASS":
            continue
        severity = "WARNING" if check["rule_id"] == "DQ-003" and check["dbt_status"] == "WARN" else "CRITICAL"
        print(f"[{severity}] dataset={dataset} rule_id={check['rule_id'] or check['test_id']} "
              f"status={check['status']} dbt_status={check['dbt_status']} "
              f"failed_rows={check['failures']} pipeline_run_id={run_id} execution_id={execution_id}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    load_dotenv(ROOT / ".env")
    with psycopg.connect(host="127.0.0.1", port=os.getenv("POSTGRES_PORT", "5433"),
                         dbname="air_quality_dq", user="air_quality",
                         password=os.environ["POSTGRES_PASSWORD"]) as connection:
        report(connection)
