"""Evaluate illustrative station-month completeness alerts on published data."""
import argparse
from datetime import datetime, timezone
import json
import os

import psycopg
from dotenv import load_dotenv

from pipeline.ingest import ROOT


def severity(observations, valid, threshold):
    if observations <= 0:
        return None
    if valid == 0:
        return "CRITICAL"
    return "WARNING" if 100 * valid / observations < threshold else None


def evaluate(conn, threshold):
    rows = conn.execute("""SELECT station_id, station_name, month_start,
        observation_count, aqi_count, missing_aqi_count
        FROM gold_published.station_summary ORDER BY month_start, station_id""").fetchall()
    if not rows:
        raise ValueError("No published station summary available")
    alerts = []
    for station_id, name, month, observations, valid, missing in rows:
        level = severity(observations, valid, threshold)
        if level:
            alerts.append(dict(
                severity=level, station_id=station_id, station_name=name,
                month=str(month), observations=observations, missing_aqi=missing,
                completeness_pct=round(100 * valid / observations, 2),
                action="Review missing AQI for this station and month with the data owner.",
            ))
    return alerts, len(rows)


def update_issues(conn):
    """Record consecutive months with observations but no AQI."""
    conn.execute("""CREATE TABLE IF NOT EXISTS quality_results.station_issues (
        rule_id text NOT NULL DEFAULT 'DQ-003', station_id integer NOT NULL,
        station_name text, start_month date NOT NULL, end_month date NOT NULL,
        consecutive_months integer NOT NULL, observations integer NOT NULL,
        missing_aqi integer NOT NULL, completeness_pct numeric NOT NULL,
        pipeline_run_id uuid, status text NOT NULL DEFAULT 'Open'
            CHECK (status IN ('Open', 'In Progress', 'Resolved')),
        assignee text, root_cause text, action_taken text, notes text,
        first_seen timestamptz NOT NULL DEFAULT now(),
        updated_at timestamptz NOT NULL DEFAULT now(),
        PRIMARY KEY (rule_id, station_id)
    )""")
    rows = conn.execute("""SELECT station_id, station_name, month_start,
        observation_count, aqi_count, missing_aqi_count
        FROM gold_published.station_summary ORDER BY station_id, month_start""").fetchall()
    conn.execute("ALTER TABLE quality_results.station_issues ADD COLUMN IF NOT EXISTS execution_id uuid")
    run = conn.execute("SELECT pipeline_run_id, execution_id FROM quality_results.publication").fetchone()
    if run is None:
        raise ValueError("No published batch metadata")
    issues = []
    current = None
    for station, name, month, total, valid, missing in rows:
        if current and (station != current[0] or
                        (month.year - current[3].year) * 12 + month.month - current[3].month != 1 or valid):
            issues.append(current)
            current = None
        if total > 0 and valid == 0:
            if current is None:
                current = [station, name, month, month, 0, 0, 0]
            current[3] = month
            current[4] += 1
            current[5] += total
            current[6] += missing
    if current:
        issues.append(current)
    latest = {}
    for issue in issues:
        if issue[0] not in latest or issue[3] > latest[issue[0]][3]:
            latest[issue[0]] = issue
    for station, name, start, end, months, total, missing in latest.values():
        conn.execute("""INSERT INTO quality_results.station_issues
            (station_id, station_name, start_month, end_month, consecutive_months,
             observations, missing_aqi, completeness_pct, pipeline_run_id, execution_id)
            VALUES (%s, %s, %s, %s, %s, %s, %s, 0, %s, %s)
            ON CONFLICT (rule_id, station_id) DO UPDATE SET
            station_name = EXCLUDED.station_name, start_month = EXCLUDED.start_month,
            end_month = EXCLUDED.end_month, consecutive_months = EXCLUDED.consecutive_months,
            observations = EXCLUDED.observations, missing_aqi = EXCLUDED.missing_aqi,
            completeness_pct = EXCLUDED.completeness_pct,
            pipeline_run_id = EXCLUDED.pipeline_run_id, execution_id = EXCLUDED.execution_id,
            updated_at = now()""",
            (station, name, start, end, months, total, missing, *run))
    return latest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--warning-below", type=float, default=80.0)
    args = parser.parse_args()
    if not 0 < args.warning_below <= 100:
        parser.error("--warning-below must be greater than 0 and at most 100")
    load_dotenv(ROOT / ".env")
    with psycopg.connect(host="127.0.0.1", port=os.getenv("POSTGRES_PORT", "5433"),
                         dbname="air_quality_dq", user="air_quality",
                         password=os.environ["POSTGRES_PASSWORD"]) as conn:
        conn.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ")
        alerts, evaluated = evaluate(conn, args.warning_below)
        issues = update_issues(conn)
    report = dict(evaluated_at=datetime.now(timezone.utc).isoformat(),
                  source="gold_published.station_summary", scope="station-month",
                  policy="Illustrative operational policy. Does not change publication eligibility.",
                  warning_below_pct=args.warning_below, critical_when="No non-null AQI observations",
                  evaluated_groups=evaluated, alerts=alerts)
    output = ROOT / "artifacts/reports/station-completeness-alerts.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    print(f"STATION COMPLETENESS ALERTS evaluated={evaluated} alerts={len(alerts)}")
    print(f"ISSUES updated={len(issues)}")
    for alert in alerts:
        print(f"[{alert['severity']}] station_id={alert['station_id']} month={alert['month']} "
              f"completeness={alert['completeness_pct']:.2f}% "
              f"missing={alert['missing_aqi']}/{alert['observations']}")
    print(f"Saved {output}")


if __name__ == "__main__":
    main()
