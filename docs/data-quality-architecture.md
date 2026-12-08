# Data Quality Engineering — Architecture Overview

## 1. Architecture Goal

This project adopts a **Shift-left Data Quality** approach: validate data as early as possible, then continue validating it after transformation.

The architecture separates responsibilities across three stages:

1. **Pre-ingestion validation:** Great Expectations (GX Core) checks incoming data before it enters the data platform.
2. **Transformation-layer validation:** dbt tests verify staging and analytical models after transformation.
3. **Observability:** Elementary collects and presents dbt test results and execution metadata for monitoring.

The selected storage and processing split is:
- **PostgreSQL:** persistent raw/landing storage for data that passes initial validation.
- **DuckDB:** analytical database/engine used by dbt to build and test downstream models.

This is a learning-project architecture: intentionally small, but with explicit responsibilities for each component.

## 2. High-Level Architecture

```mermaid
flowchart LR
    A["Source Data<br/>Air Quality CSV"] --> B["GX Core<br/>Pre-ingestion Validation"]
    B -->|PASS| C["PostgreSQL<br/>Raw / Landing"]
    B -->|FAIL| Q["Reject / Quarantine"]
    C --> D["DuckDB<br/>Analytical Layer"]
    D --> E["dbt Transformations<br/>staging → dimensions / facts"]
    E --> F["dbt Tests"]
    F --> G["Quality Gate"]
    G -->|PASS| I["Publish / Consume"]
    F -->|FAIL| H["Investigation / Remediation"]
    H --> J["Fix Source or Transformation"]
    J --> E
    F -. "dbt artifacts and test results" .-> K["Elementary OSS<br/>Observability"]
    B -. "GX validation results" .-> L["Quality Results Store"]
    F -. "dbt test results" .-> L
    K --> M["Data Quality Monitoring"]
    L --> M
```

The diagram shows the logical flow. DuckDB can attach PostgreSQL as a source so dbt can access landed data. The implementation should keep one coherent dbt transformation flow rather than creating separate, duplicated pipelines.

## 3. End-to-End Data Flow

### 3.1 Source Data

The project uses the historical Air Quality CSV described in `docs/data.md`.

Before implementation:
- Inspect the source structure and business meaning.
- Identify the dataset grain and candidate keys.
- Define expected data types, required fields, valid values, and quality criteria.
- Determine whether the attributes support analytical models such as dimensions and fact tables.

A Star Schema should only be created when the source data supports a meaningful fact grain and dimension attributes. Do not split arbitrary columns into multiple tables just to make the architecture look more complex.

### 3.2 Pre-ingestion Validation — Great Expectations

**Tool:** Great Expectations Core

GX performs the first quality checks on incoming Air Quality data before it is accepted into the platform. Typical checks include:
- Schema and column expectations.
- Required-field completeness.
- Data type and format validity.
- Valid value ranges and accepted values.
- Basic uniqueness or other source-level constraints where appropriate.

The ingestion decision is:
- **PASS:** accept the checked input and proceed to PostgreSQL raw/landing.
- **FAIL:** hold the affected input for investigation; invalid data should not silently proceed as trusted input.

The skipped and deduplicated row counts in `docs/data.md` describe the current load. They are observations to examine before choosing acceptance criteria, not thresholds already approved for the tutorial.

Persist GX validation results with enough context for later review: run identifier, dataset scope, execution time, expectation/rule identifier, observed result, and validation status.

### 3.3 Raw / Landing Layer — PostgreSQL

**Tool:** PostgreSQL

PostgreSQL stores source data that passes the initial GX validation. Its responsibilities are to:
- Persist accepted source data.
- Preserve a traceable representation of the ingested dataset.
- Provide a stable source for downstream analytical processing.

Retain enough metadata to identify the input batch or run, especially when comparing quality results across repeated loads.

### 3.4 Analytical Processing — DuckDB and dbt

**Tools:** DuckDB and dbt

DuckDB is the analytical database/engine for downstream processing; dbt defines and executes transformation models.

```text
PostgreSQL raw / landing
          |
          v
DuckDB analytical processing
          |
          v
dbt staging models
          |
          v
dbt dimension and fact models
```

DuckDB can attach PostgreSQL as an external database. This is one possible way for DuckDB/dbt to access landed data while preserving the separate roles of the two systems.

Keep **one coherent dbt transformation flow** rather than creating separate and duplicated transformation pipelines for PostgreSQL and DuckDB.

### 3.5 Transformation-layer Validation — dbt Tests

**Tool:** dbt Tests

dbt tests validate the data produced by transformation models. They complement GX rather than duplicating every pre-ingestion expectation.

Examples:
- `not_null`: required model fields are populated.
- `unique`: a key is unique at the intended grain.
- `relationships`: foreign-key-like relationships between models are valid.
- `accepted_values`: categorical fields contain permitted values.
- Custom data tests: business rules, reconciliation, and model-specific constraints.

Tests should be attached to the models or sources they are intended to validate.

The **Quality Gate** controls publication:
- **PASS:** validated models can proceed to publish/consumer.
- **FAIL:** affected output is blocked until the issue is investigated or an explicitly approved exception is applied.

The gate is an execution decision made by the dbt workflow or its orchestrator. Elementary reports and monitors results; it is not itself the component that decides whether data may be published.

### 3.6 Publish / Consume

Only data that has passed the relevant downstream checks should be treated as approved output. Consumers may include analytical queries, BI/reporting models, or downstream applications. For this project, the publish layer can be represented by the final approved dbt models.

## 4. Monitoring and Quality Results

### 4.1 Elementary OSS

**Tool:** [Elementary OSS](https://github.com/elementary-data/elementary)

Elementary provides dbt-native data observability. It works with dbt artifacts and execution results to help inspect:
- dbt test outcomes and failures.
- Model and test execution information.
- Test history across runs for a short monitoring walkthrough.
- A basic report and alert example.

Elementary is positioned after the dbt workflow because its primary integration is with dbt metadata and results.

**Important boundary:** Elementary does not automatically become the monitoring system for GX validation results. GX results need to be stored separately or explicitly integrated into a shared reporting solution if a unified view across both stages is required.

### 4.2 Quality Results Store

The Quality Results Store is a logical storage component for quality execution history across stages. It should capture enough information to interpret a result later.

| Field | Purpose |
|---|---|
| `run_id` | Identifies the validation or pipeline execution |
| `dataset_or_model` | Identifies the data asset being checked |
| `stage` | Stage, such as `pre_ingestion` or `transformation` |
| `rule_id` | Stable identifier for the quality rule |
| `observed_value` | Actual metric or observed result, where applicable |
| `threshold_or_criteria` | Criterion used to evaluate the result |
| `status` | Pass, fail, warning, or another defined outcome |
| `executed_at` | Timestamp of the check |

This is a project-level design component. It does not mean Elementary automatically ingests every record from it. The first implementation can persist GX and dbt results separately, then standardize their record structure for cross-stage analysis.

### 4.3 Historical Monitoring

The tutorial uses a few runs with changed Air Quality data to show test history and a basic alert. Record a run identifier and execution timestamp for each result. Statistical anomaly detection is outside the first implementation.

## 5. Data Quality Specification and Rule Management

Use one **canonical Data Quality Specification** to define what quality means for the dataset.

The specification should describe:
- Data asset and business context.
- Dataset grain and schema.
- Critical Data Elements (CDEs), where applicable.
- Quality dimensions and rules relevant to each field or asset.
- Measurement method, target, threshold, and severity.
- Stable Rule IDs so requirements can be traced across documentation and execution results.

### 5.1 One Specification, Stage-specific Implementations

The specification is the shared reference for Rule IDs, scope, measurement, and acceptance criteria. Assessment and pre-ingestion validation reuse the same GX checks. dbt tests are written for transformed models and mapped back to the specification.

| Stage | Implementation | Main responsibility |
|---|---|---|
| Pre-ingestion | GX Expectations | Validate incoming data before acceptance |
| Transformation | dbt Tests | Validate transformed models and business constraints |
| Monitoring | Elementary + Quality Results Store | Observe dbt execution history and retain cross-stage quality results |

Implement each check where it protects the relevant data. A dbt test may refer to the same Rule ID when its condition and scope still mean the same thing; use a separate Rule ID when the transformed model changes either one. Document intentional checks at both stages.

The Rule Repository is the logical collection of reusable rule definitions and identifiers. It does not need to be a separate software service in this project.

## 6. Technology Responsibility Map

| Component | Selected technology | Responsibility | Does not replace |
|---|---|---|---|
| Initial validation | Great Expectations Core | Validate incoming data before ingestion | Downstream model tests |
| Raw / landing storage | PostgreSQL | Persist accepted source data | Analytical transformation logic |
| Analytical processing | DuckDB | Query and process data for analytical models | Data quality specification |
| Transformation | dbt | Build staging, dimension, and fact models | Ingestion validation |
| Downstream validation | dbt Tests | Test transformed data and enforce model-level criteria | Pre-ingestion GX checks |
| Observability | Elementary OSS | Observe dbt artifacts, test results, and supported trends | GX result collection or Quality Gate decisions |
| Quality history | Quality Results Store | Retain structured results across validation stages | Elementary's native dbt observability |

## 7. Important Design Decisions and Constraints

1. **Shift-left is the guiding principle.** Catch source-level problems before they enter the trusted landing layer, then validate again after transformations.
2. **GX and dbt have different validation boundaries.** GX protects the ingestion boundary; dbt tests protect transformed models.
3. **Elementary is an observability layer.** It surfaces dbt quality signals but does not replace the pipeline's Quality Gate.
4. **GX results require an explicit persistence path.** Do not assume Elementary automatically collects them.
5. **PostgreSQL and DuckDB must have distinct roles.** PostgreSQL is the landing store; DuckDB is the analytical engine/database. If this separation is not needed in implementation, a single database may be simpler.
6. **Do not duplicate transformation flows.** Keep one dbt project and a clear target/adapter configuration for the chosen analytical destination.
7. **Do not force a Star Schema.** Build dimensions and facts only when the source data's grain and attributes support them.
8. **Monitoring uses a few runs.** Changed data across runs is enough to demonstrate result history and a basic alert; anomaly detection remains an extension.

## 8. Proposed Implementation Sequence

1. Inspect the CSV and document its schema, grain, and business meaning.
2. Define the Data Quality Specification and stable Rule IDs.
3. Implement initial GX Expectations and the PASS/FAIL ingestion decision.
4. Persist accepted data in PostgreSQL.
5. Configure DuckDB to access the landed data and set up the dbt project.
6. Build staging models and, where justified by the source, dimension and fact models.
7. Add dbt tests and configure the Quality Gate.
8. Install and configure Elementary to observe dbt runs and test outcomes.
9. Persist GX validation results and standardize quality-result records across stages.
10. Run a few changed data examples to demonstrate result history, a basic alert, remediation, and reassessment.

## 9. Scope Note

This is a learning-project architecture, not a claim that every production data platform should use this exact combination of tools.

The stack demonstrates complementary responsibilities:
- GX for Python-based validation at the ingestion boundary.
- PostgreSQL for persistent raw/landing storage.
- DuckDB for local analytical processing.
- dbt for model transformation and downstream tests.
- Elementary for dbt-native observability.

Keep the implementation as simple as possible while making each component's responsibility explicit.
