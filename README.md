# Data Quality Engineering

When should a missing air quality reading block publication? This project works through that question using **2021 air quality observations from Vietnam**. It follows a batch from a raw CSV to published tables, then checks whether missing Air Quality Index (AQI) values cluster at particular stations.

[Read the tutorial in Vietnamese](docs/tutorial.md) · [Explore the notebooks](notebooks/) · [Run the pipeline](#run-the-pipeline)

## From requirements to quality rules

A record can have every required field and still duplicate another observation. The tutorial uses station IDs and observation times to show how completeness and uniqueness answer different questions. It then turns those requirements into checks and reassesses the data after remediation.

[![Data quality cycle from rule definition and profiling through assessment, root cause analysis, remediation and monitoring](docs/images/quality-cycle.png)](docs/images/overview.pdf)

Follow the notebooks in order to see how each decision affects the next step.

| Step | Question |
| --- | --- |
| [1. Profile](notebooks/air_quality_profiling.ipynb) | Which fields are missing, and which station–time pairs repeat? |
| [2. Assess](notebooks/air_quality_assessment.ipynb) | Which records violate the quality rules? |
| [3. Investigate](notebooks/air_quality_issues.ipynb) | How do missing values and conflicting observations affect analysis? |
| [4. Remediate](notebooks/air_quality_remediation.ipynb) | Which records can we keep, consolidate or quarantine? |

## Pipeline architecture

[![Great Expectations validates incoming records. DuckDB runs dbt transformations over PostgreSQL. A quality gate separates candidate and published tables.](docs/images/data-quality-assurance-architecture.png)](docs/images/data-quality-assurance-architecture.pdf)

1. **Ingestion.** Great Expectations checks the input. The pipeline prepares and reassesses records before loading the accepted batch into Bronze.
2. **Transformation.** dbt uses DuckDB to query PostgreSQL and build Silver models and Gold candidate tables.
3. **Publication.** The [publication gate](pipeline/publish.py) checks the test results before publishing. A missing AQI value can trigger a DQ-003 warning without blocking publication.
4. **Monitoring.** Elementary tracks historical changes in completeness. A separate [station-level check](pipeline/alerts.py) flags months when fewer than 80% of recorded observations have an AQI value. A station with no recorded observations in a month has no denominator and will not appear in that check.

## Run the pipeline

Use Python 3.14 or later, [uv](https://docs.astral.sh/uv/) and Docker with Compose. Run the following PowerShell commands from the repository root.

**Bring the input CSV.** The dataset is not included in this repository. Place the original export at `data/historical_air_quality_2021_en.csv`. The [dataset notes](docs/data.md) describe the expected columns and provenance limitations. You can read the tutorial and inspect the diagrams without the file.

### 1. Prepare the environment

```powershell
uv sync --locked
if (!(Test-Path .env)) { Copy-Item .env.example .env }
New-Item -ItemType Directory -Force -Path data, reports | Out-Null
```

Set a nonempty `POSTGRES_PASSWORD` in `.env` before starting PostgreSQL. The default host port is `5433`. Compose runs [the initialization SQL](postgres/init.sql) when it creates the database volume for the first time.

### 2. Initialize PostgreSQL and Elementary

Set `DQ_REPORT_DB` to an absolute path so dbt and Elementary share the same local metadata file. Set it again when opening a new PowerShell session.

```powershell
docker compose up -d --wait
$env:DQ_REPORT_DB = Join-Path $PWD.Path 'reports/elementary.duckdb'
uv run --env-file .env dbt deps --project-dir air_quality_dq --profiles-dir air_quality_dq
uv run --env-file .env dbt run --select elementary --target pipeline --project-dir air_quality_dq --profiles-dir air_quality_dq
```

### 3. Process the batch and inspect the results

```powershell
uv run python -m pipeline.run
```

Check the exit code and run timestamp first. The runner attempts to refresh the Elementary report even after a failure, so the HTML file can still show earlier results.

| Output | What to inspect |
| --- | --- |
| `reports/elementary-report.html` | Test history, model dependencies and monthly AQI completeness |
| `reports/station-completeness-alerts.json` | Latest station-month warnings and critical alerts after publication |

The [monitoring guide](docs/monitoring-reports.md) explains how to generate Great Expectations Data Docs and interpret the historical reports.

## Repository guide

| Path | Contents |
| --- | --- |
| [docs/](docs/) | Tutorial, dataset notes, diagrams, LaTeX source and topic references |
| [notebooks/](notebooks/) | Interactive profiling, assessment and remediation exercises |
| [pipeline/](pipeline/) | Python entry points for ingestion, publication, reporting and monitoring |
| [air_quality_dq/](air_quality_dq/) | dbt project with SQL models, macros and data tests |
| [postgres/](postgres/) | Database initialization scripts |
| [tests/](tests/) | Python tests for publication, alerts and monthly monitoring |
| [results/](results/) | Saved examples of validation and dbt test results |
