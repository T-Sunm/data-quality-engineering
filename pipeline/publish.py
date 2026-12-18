"""Publish one tested Gold Candidate batch atomically."""

import os
from uuid import UUID

import psycopg
from dotenv import load_dotenv
from psycopg import sql

from pipeline.ingest import ROOT

MODELS = ("aqi_daily_summary", "station_summary", "aqi_city_ranking")


def publish(conn):
    with conn.transaction():
        # Serializes publication with other publishers; dbt writers must not run concurrently.
        conn.execute("SELECT pg_advisory_xact_lock(41242)")
        rows = conn.execute("""SELECT pipeline_run_id, execution_id, stage, results
            FROM quality_results.validation_runs
            WHERE tool = 'dbt' AND stage IN ('silver', 'gold_candidate')
            ORDER BY executed_at DESC""").fetchall()
        if not rows:
            raise ValueError("No saved dbt test results")
        run_id, execution_id = rows[0][:2]
        selected = [r for r in rows if r[0] == run_id and r[1] == execution_id]
        if len(selected) != 2 or {r[2] for r in selected} != {"silver", "gold_candidate"}:
            raise ValueError("Incomplete dbt test execution")
        expected = set(selected[0][3]["expected_tests"])
        tests = [t for r in selected for t in r[3]["tests"]]
        if len(tests) != len(expected) or {t["test_id"] for t in tests} != expected:
            raise ValueError("Missing or duplicated dbt tests")
        if any(t["status"] != "PASS" and not (
            t["rule_id"] == "DQ-003" and t["status"] == "FAIL" and t["dbt_status"] == "WARN"
        ) for t in tests):
            raise ValueError("A mandatory dbt test did not pass")
        versions = selected[0][3]["candidate_versions"]
        if set(versions) != set(MODELS) or any(r[3]["candidate_versions"] != versions for r in selected):
            raise ValueError("Incomplete candidate snapshot")
        current = dict(conn.execute("""SELECT c.relname, pg_relation_filenode(c.oid)
            FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
            WHERE n.nspname = 'gold_candidate' AND c.relname = ANY(%s)""", (list(MODELS),)))
        if current != {name: int(version) for name, version in versions.items()}:
            raise ValueError("Gold Candidate changed since dbt test")
        accepted = conn.execute("""SELECT 1 FROM quality_results.validation_runs
            WHERE pipeline_run_id = %s AND tool = 'GX' AND stage = 'pre_ingestion'
              AND decision = 'ACCEPTED'""", (run_id,)).fetchone()
        batches = conn.execute("SELECT DISTINCT pipeline_run_id FROM silver.fact_aqi").fetchall()
        if not accepted or batches != [(run_id,)]:
            raise ValueError("Candidate does not belong to the accepted batch")
        for model in MODELS:
            target = sql.Identifier("gold_published", model)
            source = sql.Identifier("gold_candidate", model)
            conn.execute(sql.SQL("DROP TABLE IF EXISTS {}").format(target))
            conn.execute(sql.SQL("CREATE TABLE {} AS SELECT * FROM {}").format(target, source))
        conn.execute("""CREATE TABLE IF NOT EXISTS quality_results.publication (
            id boolean PRIMARY KEY DEFAULT true CHECK (id),
            pipeline_run_id uuid NOT NULL, execution_id uuid NOT NULL,
            published_at timestamptz NOT NULL DEFAULT now())""")
        conn.execute("""INSERT INTO quality_results.publication (pipeline_run_id, execution_id)
            VALUES (%s, %s) ON CONFLICT (id) DO UPDATE SET
            pipeline_run_id = EXCLUDED.pipeline_run_id,
            execution_id = EXCLUDED.execution_id, published_at = now()""", (run_id, execution_id))
    return run_id, execution_id


if __name__ == "__main__":
    load_dotenv(ROOT / ".env")
    with psycopg.connect(host="127.0.0.1", port=os.getenv("POSTGRES_PORT", "5433"),
                        dbname="air_quality_dq", user="air_quality",
                        password=os.environ["POSTGRES_PASSWORD"]) as connection:
        run, execution = publish(connection)
        print(f"PUBLISHED pipeline_run_id={run} execution_id={execution}")
