import json
from pathlib import Path

target = Path("target")

run = json.loads(
    (target / "run_results.json").read_text(
        encoding="utf-8"
    )
)
manifest = json.loads(
    (target / "manifest.json").read_text(
        encoding="utf-8"
    )
)

run_id = run["metadata"]["invocation_id"]

if manifest["metadata"]["invocation_id"] != run_id:
    raise ValueError("Artifacts belong to different runs")

failure_units = {
    "not_null": "rows_with_null",
    "assert_unique_station_time": "duplicate_key_groups"
}

results = []

for item in run["results"]:
    node = manifest["nodes"].get(item["unique_id"])

    if not node or node["resource_type"] != "test":
        continue

    config = node["config"]
    status = item["status"].upper()

    test_type = (node.get("test_metadata") or {}).get(
        "name", node["name"]
    )

    results.append({
        "test_id": item["unique_id"],
        "models": [
            node_id
            for node_id in node["depends_on"]["nodes"]
            if node_id.startswith("model.")
        ],
        "status": status,
        "failures": (
            item.get("failures")
            if status in {"PASS", "FAIL", "WARN"}
            else None
        ),
        "failure_unit": (
            failure_units.get(test_type, "query_rows")
            if config.get("fail_calc", "count(*)") == "count(*)"
            else None
        ),
        "criteria": {
            key: config.get(key)
            for key in [
                "fail_calc",
                "severity",
                "error_if",
                "warn_if"
            ]
        }
    })

record = {
    "run_id": run_id,
    "generated_at": run["metadata"]["generated_at"],
    "dataset": "air_quality_remediated.csv",
    "scope": "Model",
    "tool": "dbt",
    "rule_definition_version": "air_quality_model_v1",
    "results": results
}

output_dir = Path("../artifacts/results")
output_dir.mkdir(parents=True, exist_ok=True)

output_path = output_dir / f"dbt_tests_{run_id}.json"

with output_path.open("x", encoding="utf-8") as file:
    json.dump(record, file, ensure_ascii=False, indent=2)

print(output_path)
