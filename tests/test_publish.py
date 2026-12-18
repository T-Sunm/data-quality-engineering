"""One transaction check for the publication gate."""

import os

import psycopg
from dotenv import load_dotenv

from pipeline.ingest import ROOT
from pipeline.publish import MODELS, publish


def test_blocked_gate_preserves_published_tables():
    load_dotenv(ROOT / ".env")
    with psycopg.connect(host="127.0.0.1", port=os.getenv("POSTGRES_PORT", "5433"),
                         dbname="air_quality_dq", user="air_quality",
                         password=os.environ["POSTGRES_PASSWORD"]) as conn:
        before = [conn.execute(f"SELECT count(*) FROM gold_published.{model}").fetchone()[0]
                  for model in MODELS]
        try:
            with conn.transaction():
                conn.execute("""UPDATE quality_results.validation_runs
                    SET results = jsonb_set(results, '{tests,0,status}', '"FAIL"')
                    WHERE tool = 'dbt' AND stage = 'gold_candidate'
                      AND execution_id = (SELECT execution_id FROM quality_results.validation_runs
                          WHERE tool = 'dbt' ORDER BY executed_at DESC LIMIT 1)""")
                try:
                    publish(conn)
                except ValueError as exc:
                    assert "mandatory" in str(exc)
                else:
                    raise AssertionError("Gate allowed a failed mandatory test")
                raise RuntimeError("rollback simulated failure")
        except RuntimeError as exc:
            assert str(exc) == "rollback simulated failure"
        after = [conn.execute(f"SELECT count(*) FROM gold_published.{model}").fetchone()[0]
                 for model in MODELS]
        assert after == before


if __name__ == "__main__":
    test_blocked_gate_preserves_published_tables()
