"""Run data processing and refresh observability reports."""
import os
from pathlib import Path
import subprocess
import sys

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]


def main():
    load_dotenv(ROOT / ".env")
    os.environ.setdefault("DBT_LOG_PATH", str(ROOT / "artifacts/logs"))
    os.environ.setdefault("DQ_REPORT_DB", str(ROOT / "artifacts/reports/elementary.duckdb"))
    (ROOT / "artifacts/reports").mkdir(parents=True, exist_ok=True)
    dbt = ROOT / "dbt"
    failures = []

    def execute(args, cwd=ROOT):
        print("Running " + " ".join(args), flush=True)
        code = subprocess.run(args, cwd=cwd).returncode
        if code:
            failures.append((args, code))
        return code == 0

    accepted = execute([sys.executable, "-m", "pipeline.ingest"])
    if accepted:
        built = execute(["uv", "run", "dbt", "run", "--select", "air_quality_dq",
                         "--target", "pipeline", "--profiles-dir", "."], dbt)
        if built:
            tested = execute(["uv", "run", "dbt", "test", "--target", "pipeline",
                              "--profiles-dir", "."], dbt)
            if tested:
                if execute([sys.executable, "-m", "pipeline.publish"]):
                    execute([sys.executable, "-m", "pipeline.alerts"])
                    execute([sys.executable, "-m", "pipeline.monitor_monthly"])
    # Reporting still runs after a failed validation or dbt command.
    execute(["uv", "run", "edr", "report", "--profiles-dir", ".",
             "--profile-target", "pipeline", "--project-dir", ".",
             "--target-path", str(ROOT / "artifacts/edr_target"),
             "--file-path", str(ROOT / "artifacts/reports/elementary-report.html"),
             "--open-browser", "false"], dbt)
    if failures:
        print("Failed commands", failures)
    return bool(failures)


if __name__ == "__main__":
    raise SystemExit(main())
