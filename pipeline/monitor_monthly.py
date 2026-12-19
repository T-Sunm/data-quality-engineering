"""Replay native Elementary monitoring over the historical observation window."""
import json
import os
import subprocess
from datetime import date

import duckdb
import psycopg
from dotenv import load_dotenv

from pipeline.ingest import ROOT


def monthly_window(first, latest):
    start = latest.replace(day=1)
    end = date(latest.year + latest.month // 12, latest.month % 12 + 1, 1)
    return {
        "custom_run_started_at": end.isoformat() + "T00:00:00",
        "days_back": (end - first.replace(day=1)).days,
        "backfill_days": (end - start).days,
    }


def normalize_monthly_results(database, invocation_id):
    # Elementary 0.26.1 groups compilation errors separately and emits FROM (None).
    # Reuse persisted rows for each execution, including after temp tables expire.
    with duckdb.connect() as db:
        path = str(database).replace("'", "''")
        db.execute(f"ATTACH '{path}' AS observability")
        db.execute("""
            UPDATE observability.elementary.elementary_test_results
            SET test_sub_type = 'not_null_percent',
                test_results_query = CASE WHEN status = 'error' THEN test_results_query ELSE
                    format($$SELECT result_row FROM observability.elementary.test_result_rows
                              WHERE elementary_test_results_id = '{}' ORDER BY row_index$$, id)
                END
            WHERE invocation_id = ?
              AND model_unique_id = 'model.air_quality_dq.fact_aqi'
              AND column_name = 'aqi_index' AND test_short_name = 'column_anomalies'
              AND (test_params::JSON->'$.column_anomalies') = '["not_null_percent"]'::JSON
              AND (test_sub_type = 'generic' AND status = 'error'
                   OR regexp_full_match(id, '[0-9a-f]{32}')
                      AND test_results_query LIKE 'select * from (None)%')
        """, [invocation_id])


def main():
    (ROOT / "artifacts/reports").mkdir(parents=True, exist_ok=True)
    load_dotenv(ROOT / '.env')
    os.environ.setdefault("DBT_LOG_PATH", str(ROOT / "artifacts/logs"))
    os.environ.setdefault('DQ_REPORT_DB', str(ROOT / 'artifacts/reports/elementary.duckdb'))
    with psycopg.connect(host='127.0.0.1', port=os.getenv('POSTGRES_PORT', '5433'),
                         user='air_quality', dbname='air_quality_dq',
                         password=os.environ['POSTGRES_PASSWORD']) as conn:
        first, latest = conn.execute(
            "select min(date_key), max(date_key) from silver.fact_aqi"
        ).fetchone()
    if latest is None:
        raise ValueError('No observations available for monthly monitoring')
    variables = {"enable_monthly_monitoring": True, **monthly_window(first, latest)}
    project = ROOT / "dbt"
    results = project / "target/run_results.json"
    previous = results.stat().st_mtime_ns if results.exists() else None
    code = subprocess.run([
        "uv", "run", "dbt", "test", "--target", "pipeline", "--profiles-dir", ".",
        "--select", "tag:quality_monitoring", "--vars", json.dumps(variables),
    ], cwd=project).returncode
    if results.exists() and results.stat().st_mtime_ns != previous:
        metadata = json.loads(results.read_text(encoding="utf-8"))["metadata"]
        normalize_monthly_results(os.environ["DQ_REPORT_DB"], metadata["invocation_id"])
    return code


if __name__ == '__main__':
    raise SystemExit(main())
