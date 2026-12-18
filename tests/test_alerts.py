"""Check the tutorial dataset and roll back all test changes."""
import os
from datetime import date

import psycopg
from dotenv import load_dotenv

from pipeline.alerts import update_issues
from pipeline.ingest import ROOT


def test_station_issues():
    load_dotenv(ROOT / ".env")
    with psycopg.connect(host="127.0.0.1", port=os.getenv("POSTGRES_PORT", "5433"),
                         dbname="air_quality_dq", user="air_quality",
                         password=os.environ["POSTGRES_PASSWORD"]) as conn, conn.transaction(force_rollback=True):
        first = update_issues(conn)
        assert first[12488][2:] == [date(2021, 4, 1), date(2021, 11, 1), 8, 80, 80]
        conn.execute("""UPDATE quality_results.station_issues SET status='In Progress',
            assignee='tester', notes='verify', root_cause='pending', action_taken='review'
            WHERE rule_id='DQ-003' AND station_id=12488""")
        assert update_issues(conn) == first
        assert conn.execute("""SELECT status, assignee, notes, root_cause, action_taken,
            i.pipeline_run_id=p.pipeline_run_id, i.execution_id=p.execution_id
            FROM quality_results.station_issues i CROSS JOIN quality_results.publication p
            WHERE rule_id='DQ-003' AND station_id=12488""").fetchall() == [
                ('In Progress', 'tester', 'verify', 'pending', 'review', True, True)]

        # Move October and November across New Year, leaving a gap after September.
        conn.execute("""UPDATE gold_published.station_summary
            SET month_start=month_start + interval '2 months'
            WHERE station_id=12488 AND month_start IN ('2021-10-01','2021-11-01')""")
        assert update_issues(conn)[12488][2:] == [date(2021, 12, 1), date(2022, 1, 1), 2, 14, 14]
        conn.execute("""UPDATE gold_published.station_summary
            SET aqi_count=observation_count, missing_aqi_count=0, completeness_pct=100
            WHERE station_id=12488 AND month_start='2022-01-01'""")
        assert update_issues(conn)[12488][4] == 1
        assert conn.execute("""SELECT status FROM quality_results.station_issues
            WHERE rule_id='DQ-003' AND station_id=12488""").fetchone() == ('In Progress',)


if __name__ == "__main__":
    test_station_issues()
