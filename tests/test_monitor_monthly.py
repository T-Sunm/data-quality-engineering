"""Check historical windows and invocation isolation without a live pipeline."""
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

import duckdb

from pipeline.monitor_monthly import monthly_window, normalize_monthly_results


def test_monthly_window():
    window = monthly_window(date(2021, 1, 5), date(2021, 11, 20))
    assert window == {
        "custom_run_started_at": "2021-12-01T00:00:00",
        "days_back": 334,
        "backfill_days": 30,
    }
    for month, days in [(2, 29), (12, 31)]:
        assert monthly_window(date(2024, 1, 1), date(2024, month, 1))["backfill_days"] == days


def test_monthly_results():
    with TemporaryDirectory() as folder:
        path = Path(folder) / "test.duckdb"
        with duckdb.connect(str(path)) as db:
            db.execute("CREATE SCHEMA elementary")
            db.execute("""
                CREATE TABLE elementary.elementary_test_results AS
                SELECT invocation_id, status, test_sub_type, md5(invocation_id) AS id,
                       'model.air_quality_dq.fact_aqi' AS model_unique_id,
                       'aqi_index' AS column_name, 'column_anomalies' AS test_short_name,
                       '{"column_anomalies":["not_null_percent"]}' AS test_params,
                       'select * from (None) results' AS test_results_query
                FROM (VALUES ('old', 'pass', 'not_null_percent'),
                             ('new', 'pass', 'not_null_percent'),
                             ('failed', 'error', 'generic')) t(invocation_id, status, test_sub_type)
            """)
        normalize_monthly_results(path, "new")
        normalize_monthly_results(path, "failed")
        with duckdb.connect(str(path)) as db:
            failed, new, old = db.execute("""
                SELECT status, test_sub_type, test_results_query
                FROM elementary.elementary_test_results ORDER BY invocation_id
            """).fetchall()
            assert failed[:2] == ("error", "not_null_percent")
            assert "test_result_rows" in new[2] and "(None)" in old[2]


if __name__ == "__main__":
    test_monthly_window()
    test_monthly_results()
