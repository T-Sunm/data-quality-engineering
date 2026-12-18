import os
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

import pandas as pd
import psycopg
from dotenv import load_dotenv
from psycopg import sql
from psycopg.types.json import Jsonb

from pipeline.preparation import prepare, remediate
from pipeline.validation import assess

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data/historical_air_quality_2021_en.csv"
MANDATORY = {"DQ-001", "DQ-002", "DQ-004", "DQ-005", "DQ-006", "DQ-007", "DQ-008"}


def save_validation(conn, run_id, stage, dataset, decision, results):
    with conn.transaction():
        conn.execute(
            """INSERT INTO quality_results.validation_runs
               (pipeline_run_id, execution_id, tool, stage, dataset,
                rule_definition_version, executed_at, decision, results)
               VALUES (%s, %s, 'GX', %s, %s, 'air_quality_input_v1', %s, %s, %s)""",
            (run_id, uuid4(), stage, dataset, datetime.now(timezone.utc), decision, Jsonb(results)),
        )


def refresh_bronze(conn, prepared, run_id, source_file):
    columns = [*prepared.columns, "pipeline_run_id", "source_file"]
    statement = sql.SQL("COPY bronze.air_quality_remediated ({}) FROM STDIN").format(
        sql.SQL(", ").join(map(sql.Identifier, columns))
    )
    with conn.transaction(), conn.cursor() as cursor:
        cursor.execute("TRUNCATE bronze.air_quality_remediated")
        with cursor.copy(statement) as copy:
            for row in prepared.itertuples(index=False, name=None):
                copy.write_row([None if pd.isna(v) else v for v in row] + [run_id, source_file])


def ingest(conn, run_id, path=INPUT):
    try:
        raw = pd.read_csv(path, dtype="string", keep_default_na=False)
        if raw.empty:
            raise ValueError("Empty input batch")
        prepared = prepare(raw)
        initial = assess(prepared)
        save_validation(conn, run_id, "initial_validation", path.name, "RECORDED", initial)
        cleaned, remediation_counts = remediate(prepared)
        if cleaned.empty:
            raise ValueError("No usable observations remain after remediation")
        from pipeline.report_gx import reporting_context
        results = assess(cleaned, docs_context=reporting_context())
        passed = {row["rule_id"] for row in results if row["status"] == "PASS"}
        decision = "ACCEPTED" if MANDATORY <= passed else "BLOCKED"
    except Exception as exc:
        results = [{"status": "ERROR", "message": str(exc)}]
        decision = "BLOCKED"

    save_validation(conn, run_id, "pre_ingestion", path.name, decision, results)
    print(f"Pipeline {run_id} | GX: {decision}")
    for result in results:
        if result["status"] != "PASS":
            print(result)
    if decision == "BLOCKED":
        return False

    with conn.transaction():
        conn.execute(
            """CREATE TABLE IF NOT EXISTS quality_results.remediation_runs (
                   pipeline_run_id uuid NOT NULL,
                   reason text NOT NULL,
                   record_count integer NOT NULL,
                   PRIMARY KEY (pipeline_run_id, reason))"""
        )
        for reason, count in remediation_counts.items():
            conn.execute(
                """INSERT INTO quality_results.remediation_runs
                   (pipeline_run_id, reason, record_count) VALUES (%s, %s, %s)""",
                (run_id, reason, int(count)),
            )
    refresh_bronze(conn, cleaned, run_id, path.name)
    print(f"Remediation: {remediation_counts}")
    print(f"Bronze: {len(cleaned)} rows")
    return True


if __name__ == "__main__":
    load_dotenv(ROOT / ".env")
    with psycopg.connect(
        host="127.0.0.1", port=os.getenv("POSTGRES_PORT", "5433"),
        dbname="air_quality_dq", user="air_quality",
        password=os.environ["POSTGRES_PASSWORD"], autocommit=True,
    ) as conn:
        if not ingest(conn, uuid4()):
            raise SystemExit(1)
