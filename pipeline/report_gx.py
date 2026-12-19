"""Generate native GX Data Docs using the existing input rules."""
import great_expectations as gx
from great_expectations.exceptions import DataContextError
import pandas as pd

from pipeline.ingest import INPUT, ROOT
from pipeline.preparation import prepare, remediate
from pipeline.validation import assess


def reporting_context():
    (ROOT / "artifacts/reports").mkdir(parents=True, exist_ok=True)
    context = gx.get_context(mode="file", project_root_dir=str(ROOT / "artifacts/reports"))
    # Reuse definitions on subsequent executions while retaining validation history.
    for collection, name in [
        (context.checkpoints, "air_quality_reporting"),
        (context.validation_definitions, "air_quality_input_validation"),
        (context.suites, "air_quality_input_suite"),
        (context.data_sources, "air_quality_pandas"),
    ]:
        try:
            collection.delete(name)
        except (KeyError, ValueError, DataContextError):
            pass
    return context


def main():
    prepared = prepare(pd.read_csv(INPUT, dtype="string", keep_default_na=False))
    cleaned, _ = remediate(prepared)
    context = reporting_context()
    results = assess(cleaned, docs_context=context)
    for result in results:
        print(result)
    print(context.get_docs_sites_urls())


if __name__ == "__main__":
    main()
