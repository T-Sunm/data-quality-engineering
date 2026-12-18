import great_expectations as gx
import pandas as pd


def assess(prepared, *, docs_context=None):
    profile = prepared.drop(columns=["_station_id", "_observation_time"])
    station = prepared["_station_id"]
    times = prepared["_observation_time"]
    numeric_aqi = pd.to_numeric(profile["AQI index"].str.replace(",", "", regex=False), errors="coerce")
    keys = prepared[["_station_id", "_observation_time"]]
    usable = keys.notna().all(axis=1)
    inline = profile["Data Time S"].str.extract(r"(Z|[+-]\d{2}:\d{2})$", expand=False).replace("Z", "+00:00")
    offset = profile["Data Time Tz"]
    complete = profile["Data Time S"].notna() & (inline.notna() | offset.notna())
    both = inline.notna() & offset.notna()
    same = (offset.str.fullmatch(r"[+-]\d{2}:\d{2}", na=False) & inline.eq(offset)).fillna(False)
    first = pd.Series(False, index=profile.index)
    first.loc[usable] = ~keys.loc[usable].duplicated()
    all_rows = pd.Series(True, index=profile.index)
    rules = {
        "DQ-001": (all_rows, profile["Station ID"].notna()),
        "DQ-002": (all_rows, complete),
        "DQ-003": (all_rows, profile["AQI index"].notna()),
        "DQ-004": (profile["Station ID"].notna(), station.notna()),
        "DQ-005": (complete, times.notna()),
        "DQ-006": (profile["AQI index"].notna(), numeric_aqi.notna()),
        "DQ-007": (both, same),
        "DQ-008": (usable, first),
    }
    context = docs_context or gx.get_context(mode="ephemeral")
    source = context.data_sources.add_pandas(name="air_quality_pandas")
    asset = source.add_dataframe_asset(name="air_quality_input")
    batch = asset.add_batch_definition_whole_dataframe(name="whole_input")
    suite = gx.ExpectationSuite(name="air_quality_input_suite")
    data = profile[["Station ID", "AQI index"]].copy()
    for rule_id, (eligible, passed) in rules.items():
        if rule_id in {"DQ-001", "DQ-003"}:
            column = "Station ID" if rule_id == "DQ-001" else "AQI index"
            expectation = gx.expectations.ExpectColumnValuesToNotBeNull(column=column, meta={"rule_id": rule_id})
        else:
            column = rule_id.lower().replace("-", "_")
            indicator = pd.Series(float("nan"), index=profile.index)
            indicator.loc[eligible] = passed.loc[eligible].astype(float)
            data[column] = indicator
            expectation = gx.expectations.ExpectColumnValuesToBeInSet(
                column=column, value_set=[1.0], mostly=1.0, meta={"rule_id": rule_id}
            )
        suite.add_expectation(expectation)
    definition = context.validation_definitions.add(gx.ValidationDefinition(
        name="air_quality_input_validation",
        data=batch,
        suite=context.suites.add(suite),
    ))
    if docs_context is None:
        validation = definition.run(batch_parameters={"dataframe": data})
    else:
        checkpoint = context.checkpoints.add(gx.Checkpoint(
            name="air_quality_reporting", validation_definitions=[definition],
            actions=[gx.checkpoint.actions.UpdateDataDocsAction(name="update_docs")],
            result_format={"result_format": "SUMMARY"},
        ))
        checkpoint_result = checkpoint.run(batch_parameters={"dataframe": data})
        validation = next(iter(checkpoint_result.run_results.values()))
    outcomes = {item.expectation_config.meta["rule_id"]: bool(item.success) for item in validation.results}
    results = []
    for rule_id, (eligible, passed) in rules.items():
        total = int(eligible.sum())
        good = int((eligible & passed).sum())
        metric = good / total * 100 if total else None
        results.append({
            "rule_id": rule_id,
            "eligible_count": total,
            "passed_count": good,
            "metric_pct": round(metric, 2) if metric is not None else None,
            "threshold_pct": 100.0,
            "quality_gap_pct": round(100 - metric, 2) if metric is not None else None,
            "gx_success": outcomes[rule_id],
            "status": "N/A" if not total else "PASS" if outcomes[rule_id] and metric >= 100 else "FAIL",
        })
    return results
