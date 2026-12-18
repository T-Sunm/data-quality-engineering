import json
from pathlib import Path
from uuid import uuid4

import great_expectations as gx
import pandas as pd


def build_rules(prepared):
    profile = prepared.drop(columns=['_station_id', '_observation_time'])
    station = prepared['_station_id']
    times = prepared['_observation_time']
    numeric_aqi = pd.to_numeric(profile['AQI index'].str.replace(',', '', regex=False), errors='coerce')
    keys = prepared[['_station_id', '_observation_time']]
    usable = keys.notna().all(axis=1)
    inline = profile['Data Time S'].str.extract(r'(Z|[+-]\d{2}:\d{2})$', expand=False).replace('Z', '+00:00')
    offset = profile['Data Time Tz']
    complete = profile['Data Time S'].notna() & (inline.notna() | offset.notna())
    both = inline.notna() & offset.notna()
    same = (offset.str.fullmatch(r'[+-]\d{2}:\d{2}', na=False) & inline.eq(offset)).fillna(False)
    first = pd.Series(False, index=profile.index)
    first.loc[usable] = ~keys.loc[usable].duplicated()
    all_rows = pd.Series(True, index=profile.index)
    return {
        'DQ-001': (all_rows, profile['Station ID'].notna()),
        'DQ-002': (all_rows, complete),
        'DQ-003': (all_rows, profile['AQI index'].notna()),
        'DQ-004': (profile['Station ID'].notna(), station.notna()),
        'DQ-005': (complete, times.notna()),
        'DQ-006': (profile['AQI index'].notna(), numeric_aqi.notna()),
        'DQ-007': (both, same),
        'DQ-008': (usable, first),
    }


def validate_rules(profile, rules):
    context = gx.get_context(mode='ephemeral')
    source = context.data_sources.add_pandas(name='air_quality_pandas')
    asset = source.add_dataframe_asset(name='air_quality_input')
    batch = asset.add_batch_definition_whole_dataframe(name='whole_input')
    suite = gx.ExpectationSuite(name='air_quality_input_suite')
    data = profile[['Station ID', 'AQI index']].copy()
    for rule_id, (eligible, passed) in rules.items():
        if rule_id in {'DQ-001', 'DQ-003'}:
            column = 'Station ID' if rule_id == 'DQ-001' else 'AQI index'
            expectation = gx.expectations.ExpectColumnValuesToNotBeNull(column=column, meta={'rule_id': rule_id})
        else:
            column = rule_id.lower().replace('-', '_')
            indicator = pd.Series(float('nan'), index=profile.index)
            indicator.loc[eligible] = passed.loc[eligible].astype(float)
            data[column] = indicator
            expectation = gx.expectations.ExpectColumnValuesToBeInSet(column=column, value_set=[1.0], mostly=1.0, meta={'rule_id': rule_id})
        suite.add_expectation(expectation)
    suite = context.suites.add(suite)
    definition = context.validation_definitions.add(gx.ValidationDefinition(name='air_quality_input_validation', data=batch, suite=suite))
    validation = definition.run(batch_parameters={'dataframe': data})
    return {r.expectation_config.meta['rule_id']: bool(r.success) for r in validation.results}


def evaluate_results(rules, outcomes):
    rows = []
    for rule_id, (eligible, passed) in rules.items():
        total = int(eligible.sum())
        good = int((eligible & passed).sum())
        metric = good / total * 100 if total else None
        if not total:
            status = 'N/A'
        elif outcomes[rule_id] and metric >= 100:
            status = 'PASS'
        else:
            status = 'FAIL'

        rows.append({
            'rule_id': rule_id,
            'eligible_count': total,
            'passed_count': good,
            'metric_pct': round(metric, 2) if total else None,
            'threshold_pct': 100.0,
            'quality_gap_pct': round(100 - metric, 2) if total else None,
            'gx_success': outcomes[rule_id],
            'status': status,
        })
    return rows


def assess(prepared):
    rules = build_rules(prepared)
    outcomes = validate_rules(prepared, rules)
    return evaluate_results(rules, outcomes)


def save_assessment(rows, output_dir, scope):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    run_id = uuid4().hex
    result = {'run_id': run_id, 'executed_at': pd.Timestamp.now(tz='UTC').isoformat(), 'dataset': 'historical_air_quality_2021_en.csv', 'scope': scope, 'rule_definition_version': 'air_quality_input_v1', 'results': rows}
    path = output_dir / f'air_quality_assessment_{run_id}.json'
    with path.open('x', encoding='utf-8') as file:
        json.dump(result, file, ensure_ascii=False, indent=2, allow_nan=False)
    return path
