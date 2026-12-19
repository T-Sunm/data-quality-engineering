{% macro save_pipeline_tests(results) %}
    {% if not execute or target.name != 'pipeline' or flags.WHICH != 'test' %}
        {{ return('') }}
    {% endif %}

    {% set stages = {} %}
    {% for result in results if result.node.resource_type == 'test' and 'quality_monitoring' not in result.node.tags %}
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

    {% set expected_tests = [] %}
    {% for node in graph.nodes.values() if node.resource_type == 'test' and node.config.enabled and 'quality_monitoring' not in node.tags %}
        {% set pipeline_models = [] %}
        {% for model in node.depends_on.nodes if model.startswith('model.') and graph.nodes[model].schema in ['silver', 'gold_candidate'] %}
            {% do pipeline_models.append(model) %}
        {% endfor %}
        {% if pipeline_models %}{% do expected_tests.append(node.unique_id) %}{% endif %}
    {% endfor %}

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
             jsonb_build_object(
                 'tests', '{{ tojson(tests) | replace("'", "''") }}'::jsonb,
                 'expected_tests', '{{ tojson(expected_tests) | replace("'", "''") }}'::jsonb,
                 'candidate_versions', (
                     SELECT jsonb_object_agg(c.relname, pg_relation_filenode(c.oid))
                     FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
                     WHERE n.nspname = 'gold_candidate' AND c.relname IN
                         ('aqi_daily_summary', 'station_summary', 'aqi_city_ranking')
                 )))
            {% if not loop.last %},{% endif %}
        {% endfor %}
        ON CONFLICT (pipeline_run_id, tool, execution_id, stage) DO NOTHING
    {% endset %}
    CALL postgres_execute('pg', '{{ statement | replace("'", "''") }}')
{% endmacro %}
