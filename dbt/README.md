# Air quality dbt project

The directory is named **dbt**. The project, profile and PostgreSQL database retain the name **air_quality_dq**.

| Target | Inputs and outputs |
| --- | --- |
| dev | Run the [notebooks](../notebooks/) in order, then run the commands below from this directory. The loader reads the local remediated CSV and creates a DuckDB database for staging tests. |
| pipeline | Follow the [root setup](../README.md#run-the-pipeline). DuckDB attaches PostgreSQL for business data and a separate database for Elementary metadata. |

~~~powershell
uv run python load_input.py
uv run --env-file ../.env dbt run --target dev --profiles-dir .
uv run --env-file ../.env dbt test --target dev --profiles-dir .
~~~

For the pipeline target, the [runner](../pipeline/run.py) builds and tests the models before [publication](../pipeline/publish.py). Set DQ_REPORT_DB to an absolute path when invoking Elementary separately. See the [monitoring guide](../docs/monitoring.md).
