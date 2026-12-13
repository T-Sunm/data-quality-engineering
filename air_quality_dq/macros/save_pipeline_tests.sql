{% macro save_pipeline_tests(results) %}
    {% if not execute or target.name != 'pipeline' or flags.WHICH != 'test' %}
        {{ return('') }}
    {% endif %}

    {% set stages = {} %}
    {% for result in results if result.node.resource_type == 'test' %}
        {% set node = result.node %}
        {% set models = [] %}
        {% set schemas = [] %}
        {% for model in node.depends_on.nodes if model.startswith('model.') %}
            {% do models.append(model) %}
            {% do schemas.append(graph.nodes[model].schema) %}
        {% endfor %}
        {% set stage = 'gold_candidate' if 'gold_candidate' in schemas else 'silver' %}
        {% set dbt_status = result.status | upper %}
        {% set rule_id = node.config.meta.get('rule_id') %}
        {# DQ-003 requires 100% completeness even when dbt only warns. #}
        {% set status = 'FAIL' if rule_id == 'DQ-003' and dbt_status == 'WARN' else dbt_status %}
        {% do stages.setdefault(stage, []).append({
            'test_id': node.unique_id,
            'rule_id': rule_id,
            'models': models,
            'status': status,
            'dbt_status': dbt_status,
            'failures': result.failures if status in ['PASS', 'FAIL', 'WARN'] else none,
            'criteria': {
                'fail_calc': node.config.fail_calc,
                'severity': node.config.severity | upper,
                'error_if': node.config.error_if,
                'warn_if': node.config.warn_if
            }
        }) %}
    {% endfor %}
    {% if not stages %}
        {{ return('') }}
    {% endif %}

    {# Require one shared batch in both Silver tables and its accepted GX record. #}
    {% set statement %}
        WITH batch AS (
            SELECT DISTINCT pipeline_run_id FROM silver.stg_air_quality
            UNION ALL
            SELECT DISTINCT pipeline_run_id FROM silver.fact_aqi
        ), accepted AS (
            SELECT DISTINCT pipeline_run_id, dataset
            FROM quality_results.validation_runs
            WHERE tool = 'GX' AND stage = 'pre_ingestion' AND decision = 'ACCEPTED'
              AND pipeline_run_id = (SELECT DISTINCT pipeline_run_id FROM batch)
              AND EXISTS (SELECT 1 FROM silver.stg_air_quality)
              AND EXISTS (SELECT 1 FROM silver.fact_aqi)
        )
        INSERT INTO quality_results.validation_runs
            (pipeline_run_id, execution_id, tool, stage, dataset,
             rule_definition_version, executed_at, decision, results)
        VALUES
        {% for stage, tests in stages.items() %}
            ((SELECT pipeline_run_id FROM accepted), '{{ invocation_id }}', 'dbt',
             '{{ stage }}', (SELECT dataset FROM accepted), 'air_quality_pipeline_v2',
             '{{ run_started_at.isoformat() }}', 'RECORDED',
             '{{ tojson(tests) | replace("'", "''") }}'::jsonb)
            {% if not loop.last %},{% endif %}
        {% endfor %}
        ON CONFLICT (pipeline_run_id, tool, execution_id, stage) DO NOTHING
    {% endset %}
    CALL postgres_execute('pg', '{{ statement | replace("'", "''") }}')
{% endmacro %}
