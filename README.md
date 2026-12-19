# Data Quality Engineering

When should a missing air quality reading block publication? This project works through that question using **2021 air quality observations from Vietnam**. It follows a batch from a raw CSV to published tables, then checks whether missing Air Quality Index (AQI) values cluster at particular stations.

[Read the tutorial in Vietnamese](docs/tutorial.md) · [Explore the notebooks](notebooks/) · [Run the pipeline](#run-the-pipeline)

## From requirements to quality rules

A record can have every required field and still duplicate another observation. The tutorial uses station IDs and observation times to show how completeness and uniqueness answer different questions. It then turns those requirements into checks and reassesses the data after remediation.

[![Data quality cycle from rule definition and profiling through assessment, root cause analysis, remediation and monitoring](docs/images/quality-cycle.png)](docs/images/overview.pdf)

Follow the notebooks in order to see how each decision affects the next step.

| Step | Question |
| --- | --- |
| [1. Profile](notebooks/01_profiling.ipynb) | Which fields are missing, and which station–time pairs repeat? |
| [2. Assess](notebooks/02_assessment.ipynb) | Which records violate the quality rules? |
| [3. Investigate](notebooks/03_issues.ipynb) | How do missing values and conflicting observations affect analysis? |
| [4. Remediate](notebooks/04_remediation.ipynb) | Which records can we keep, consolidate or quarantine? |

## Pipeline architecture

[![Great Expectations validates incoming records. DuckDB runs dbt transformations over PostgreSQL. A quality gate separates candidate and published tables.](docs/images/data-quality-assurance-architecture.png)](docs/images/data-quality-assurance-architecture.pdf)

1. **Ingestion.** Great Expectations checks the input. The pipeline prepares and reassesses records before loading the accepted batch into Bronze.
2. **Transformation.** dbt uses DuckDB to query PostgreSQL and build Silver models and Gold candidate tables.
3. **Publication.** The [publication gate](pipeline/publish.py) checks the test results before publishing. A missing AQI value can trigger a DQ-003 warning without blocking publication.
4. **Monitoring.** Elementary tracks historical changes in completeness. A separate [station-level check](pipeline/alerts.py) flags months when fewer than 80% of recorded observations have an AQI value. A station with no recorded observations in a month has no denominator and will not appear in that check.

## Run the pipeline

Use Python 3.14 or later, [uv](https://docs.astral.sh/uv/) and Docker with Compose. Run the following PowerShell commands from the repository root.

The [input CSV](data/historical_air_quality_2021_en.csv) contains 3,415 observations. See the [dataset notes](docs/dataset.md) for field definitions and provenance. The pipeline reads the CSV directly. The notebooks generate local files in `data/processed/`.

### 1. Prepare the environment

```powershell
uv sync --locked
if (!(Test-Path .env)) { Copy-Item .env.example .env }
New-Item -ItemType Directory -Force -Path artifacts/reports | Out-Null
```

Set a nonempty `POSTGRES_PASSWORD` in `.env` before starting PostgreSQL. The default host port is `5433`. Compose runs [the initialization SQL](postgres/init.sql) when it creates the database volume for the first time.

### 2. Initialize PostgreSQL and Elementary

Set `DQ_REPORT_DB` to an absolute path so dbt and Elementary share the same local metadata file. Set it again when opening a new PowerShell session.

```powershell
docker compose up -d --wait
$env:DBT_LOG_PATH = Join-Path $PWD.Path 'artifacts/logs'
$env:DQ_REPORT_DB = Join-Path $PWD.Path 'artifacts/reports/elementary.duckdb'
uv run --env-file .env dbt deps --project-dir dbt --profiles-dir dbt
uv run --env-file .env dbt run --select elementary --target pipeline --project-dir dbt --profiles-dir dbt
```

### 3. Process the batch and inspect the results

```powershell
uv run python -m pipeline.run
```

Check the exit code and run timestamp first. The runner attempts to refresh the Elementary report even after a failure, so the HTML file can still show earlier results.

| Output | What to inspect |
| --- | --- |
| `artifacts/reports/elementary-report.html` | Test history, model dependencies and monthly AQI completeness |
| `artifacts/reports/station-completeness-alerts.json` | Latest station-month warnings and critical alerts after publication |

The [monitoring guide](docs/monitoring.md) explains how to generate Great Expectations Data Docs and interpret the historical reports.

## Repository structure

~~~text
data-quality-engineering/
├── data/
│   ├── historical_air_quality_2021_en.csv   # Raw input
│   └── processed/                           # Local notebook outputs (ignored)
├── notebooks/
│   ├── 01_profiling.ipynb
│   ├── 02_assessment.ipynb
│   ├── 03_issues.ipynb
│   ├── 04_remediation.ipynb
│   └── air_quality_checks.py
├── pipeline/                                # Ingestion, publication and monitoring
│   └── run.py                               # Pipeline entry point
├── dbt/
│   ├── models/                              # Staging, Silver and Gold candidate models
│   ├── macros/
│   ├── tests/                               # SQL assertions
│   ├── dbt_project.yml
│   └── profiles.yml
├── postgres/
│   └── init.sql
├── docs/
│   ├── tutorial.md
│   ├── architecture.md
│   ├── dataset.md
│   ├── monitoring.md
│   ├── images/
│   ├── latex/
│   ├── research/                            # Roadmap, outline and topic references
│   │   └── scripts/                         # Reference collection utilities
│   └── slides/
├── artifacts/
│   ├── results/                             # Three tracked JSON examples, new runs ignored
│   ├── reports/                             # GX, Elementary and station alerts (local)
│   ├── logs/                                # dbt logs (local)
│   └── edr_target/                          # Elementary working files (local)
├── tests/                                   # Python tests
├── .env.example
├── compose.yaml
├── pyproject.toml
└── uv.lock
~~~

See the [architecture notes](docs/architecture.md) and [dbt project guide](dbt/README.md) for implementation details.
