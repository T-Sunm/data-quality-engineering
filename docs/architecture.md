# Data Quality Engineering — Architecture Overview

## 1. Architecture Goal

This project adopts a **Shift-left Data Quality** approach: validate data as early as possible, continue validating it after transformation, and publish analytical data only after the required quality checks have passed.

The architecture separates responsibilities across the following stages:

1. **Pre-ingestion validation:** Great Expectations (GX Core) checks incoming data before it enters the trusted landing layer.
2. **Data transformation:** dbt builds Silver and Gold Candidate models from accepted source data, using DuckDB as its query engine.
3. **Quality-controlled publication:** the dbt workflow applies the Write-Audit-Publish (WAP) pattern to Gold models, using model tests and a Quality Gate to control publication.
4. **Observability:** Elementary collects and presents dbt execution metadata and test results for monitoring, while the Results Store retains quality results across stages.

The selected storage and processing split is:

- **PostgreSQL:** persistent storage for Bronze, Silver, Gold Candidate, Gold Published, and the Results Store.
- **DuckDB:** analytical query engine used by dbt to execute transformations and model tests. DuckDB reads from and writes to PostgreSQL; it is not the persistent storage layer for the Medallion models.
- **dbt Workflow:** defines the transformation logic, runs model tests, and coordinates the publication decision and action.

This is a learning-project architecture: intentionally small, but with explicit responsibilities for each component.

## 2. High-Level Architecture

```mermaid
flowchart LR
    A["Data Sources"] --> GX["Great Expectations<br/>Data Validation"]

    subgraph STORAGE["Data Transformation — Stored in PostgreSQL"]
        direction LR
        B["Bronze"] --> S["Silver"]
        subgraph GOLD["Gold"]
            direction LR
            C["Candidate"]
            P["Published"]
        end
        S --> C
    end

    subgraph WORKFLOW["dbt Workflow"]
        direction LR
        T["Transformation"]
        G["Quality Gate<br/>Model Tests"]
    end

    D["DuckDB<br/>Query Engine"]
    R["Results Store<br/>PostgreSQL"]
    F["Failure Handling"]
    U["Data Consumers"]

    GX -->|PASS| B
    T -.-> S
    T -.-> C
    WORKFLOW -. "Execute SQL" .-> D
    D <-->|Read / Write| STORAGE
    C -. "Audit" .-> G
    G -->|PASS| P
    P --> U
    GX -. "Validation results" .-> R
    G -. "Test results" .-> R
    GX -->|FAIL| F
    G -->|FAIL| F
```

The diagram represents the logical data flow, workflow dependencies, and quality-control decisions rather than a sequence of physical data transfers through every component.

- The **Data Transformation** boundary represents the Bronze, Silver, and Gold data layers stored in PostgreSQL. The transformations themselves are defined by dbt.
- The **dbt Workflow** contains Transformation and Quality Gate. Both use DuckDB for SQL execution.
- The **Read / Write** connection between DuckDB and PostgreSQL applies to the relevant data layers, not only Bronze. It is an execution dependency, not an additional processing stage in the data flow.
- Candidate and Published are two states within the Gold layer. The PASS connection represents authorization and execution of publication, not data physically passing through the Quality Gate.
- Great Expectations and the Quality Gate both contribute to the Results Store; only blocking outcomes are routed to Failure Handling.

The Results Store is shown separately for readability but can use a separate schema in the same PostgreSQL database. The Data Quality Specification and Elementary are not shown in this overview: the specification supplies the validation criteria, and Elementary supports the monitoring activities introduced later in the tutorial.

## 3. End-to-End Data Flow

### 3.1 Source Data

The project uses the historical Air Quality CSV described in `docs/dataset.md`.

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

- **PASS:** accept the checked input and persist it in the Bronze layer in PostgreSQL.
- **FAIL:** reject or hold the affected input for investigation; invalid data should not silently proceed as trusted input.

The pipeline evaluates the GX results against the applicable quality policy. A failure of a mandatory check, or the inability to complete that check, blocks ingestion. Non-blocking findings may be recorded as warnings where the policy allows them.

The skipped and deduplicated row counts in `docs/dataset.md` describe the current load. They are observations to examine before choosing acceptance criteria, not thresholds already approved for the tutorial.

Persist GX validation results in the Results Store for both accepted and blocked inputs. Record the run identifier, dataset scope, execution time, rule identifier, observed result, and validation status. GX does not need to use DuckDB to write its results to PostgreSQL.

### 3.3 Data Layers — PostgreSQL

**Tool:** PostgreSQL

PostgreSQL provides persistent storage for all three Medallion data layers, not only the raw/landing layer. Each layer has a distinct purpose:

| Layer / state | Responsibility |
|---|---|
| Bronze | Retain accepted source data in a traceable raw/landing representation. |
| Silver | Store refined records produced through cleaning, standardization, and other justified transformations. |
| Gold Candidate | Store analytical models built from Silver that are awaiting quality-controlled publication. |
| Gold Published | Expose the approved analytical models to data consumers. |

Bronze stores inputs accepted by the pre-ingestion gate rather than every unvalidated source record. Preserve access to the original input and sufficient batch metadata for investigation and reprocessing.

Candidate and Published are separate logical states within Gold, not additional Medallion layers. Candidate models must not replace the published models before the Quality Gate permits publication.

The layers and the Results Store may be organized using separate PostgreSQL schemas. A possible layout is:

| Schema | Content |
|---|---|
| `bronze` | Accepted raw/landing data |
| `silver` | Refined models |
| `gold_candidate` | Unpublished analytical models |
| `gold` | Published analytical models |
| `data_quality` | Validation and test results |

These schema names are proposed implementation conventions, not additional database services.

### 3.4 Analytical Processing — dbt and DuckDB

**Tools:** dbt and DuckDB

The dbt workflow defines the SQL models, their dependencies, and the model tests. DuckDB executes the SQL submitted through the `dbt-duckdb` adapter. PostgreSQL remains the persistent storage destination for the resulting data models.

```text
Logical data flow (stored in PostgreSQL):

Bronze --> Silver --> Gold Candidate

Execution dependency:

dbt Workflow -- Execute SQL --> DuckDB <-- Read / Write --> PostgreSQL
```

The dbt transformations build Silver from Bronze and Gold Candidate from Silver. Build dimensions, facts, or aggregated models only where the source data supports a meaningful analytical use case.

DuckDB can attach PostgreSQL as an external database through its [PostgreSQL extension](https://duckdb.org/docs/stable/core_extensions/postgres/overview). The [`dbt-duckdb` adapter](https://github.com/duckdb/dbt-duckdb) supports attached PostgreSQL databases and allows an attached catalog to be configured as the default model target by alias. This provides an implementation path for reading and writing PostgreSQL while using DuckDB for query execution.

Configure model targets explicitly so the persistent Silver and Gold Candidate relations are created in PostgreSQL, rather than in a local DuckDB database by default. DuckDB may use temporary or intermediate relations during execution; these do not constitute another persistent Medallion layer.

Keep **one coherent dbt transformation flow** rather than creating separate, duplicated transformation pipelines for PostgreSQL and DuckDB.

Before implementing the full workflow, verify the selected adapter and extension versions, read/write permissions, model materializations, SQL and type compatibility, and transaction behavior against PostgreSQL. The architecture establishes the intended responsibilities, not a claim that every dbt materialization or publication mechanism has already been tested.

### 3.5 Transformation-layer Validation and Quality Gate

**Tool:** dbt Tests, coordinated by the dbt workflow

dbt tests validate the data produced by transformation models. They complement GX rather than duplicating every pre-ingestion expectation.

Examples:

- `not_null`: required model fields are populated.
- `unique`: a key is unique at the intended grain.
- `relationships`: foreign-key-like relationships between models are valid.
- `accepted_values`: categorical fields contain permitted values.
- Custom data tests: business rules, reconciliation, and model-specific constraints.

Tests should be attached to the models or sources they are intended to validate. Silver models may be tested during transformation; Gold Candidate is the explicit audit target for publication in the high-level diagram. Required upstream checks must also be satisfied before publication.

The **Quality Gate** evaluates the required model-test results and the quality policy:

- **PASS:** all mandatory checks have passed, allowing the workflow to publish the audited Gold Candidate.
- **FAIL:** a blocking condition prevents publication and routes the affected run to Failure Handling.

A mandatory check that errors, is skipped, or cannot be evaluated does not count as a pass. Distinguish these cases from an actual data-quality violation in the persisted results. Warnings that are explicitly non-blocking do not prevent publication.

The Quality Gate and model tests are grouped together in the diagram, but they have distinct responsibilities: dbt tests produce evidence; the workflow evaluates that evidence and controls the publication action. Elementary reports and monitors results; it does not decide whether data may be published.

### 3.6 Publish / Consume — Write-Audit-Publish

The Gold layer implements the **Write-Audit-Publish (WAP)** pattern:

| Step | Action |
|---|---|
| Write | Build or refresh Gold Candidate without changing the consumer-facing Published models. |
| Audit | Run the required tests and evaluate the quality policy for the candidate and its required upstream dependencies. |
| Publish | If the Quality Gate passes, promote the audited candidate to Gold Published. |

If a mandatory check fails or cannot be completed, hold the candidate for investigation and do not modify the previously published data. On a first run with no previously approved version, no unapproved output should become available to consumers.

Consumers access Gold Published only, not the candidate relations. Consumers may include analytical queries, BI/reporting models, or downstream applications.

The publication mechanism must preserve the isolation of Candidate and Published and ensure that the version made available is the version that passed the audit. A transactionally controlled promotion or a switch of a stable consumer-facing view to an approved version is a possible implementation. The exact mechanism and its behavior on failure must be verified on the selected PostgreSQL and DuckDB/dbt setup before it is used in the tutorial.

A successful `dbt test` alone is not a publication mechanism. The workflow must execute a separate, conditional publication action and record its outcome.

### 3.7 Failure Handling

Failure Handling is a shared logical function for both quality-control boundaries:

- **Pre-ingestion:** reject or quarantine the blocked input before Bronze, retain the evidence, investigate, and revalidate corrected input before accepting it.
- **Publication:** hold the failed Gold Candidate, preserve the last successfully published version, investigate the source data or transformation logic, and rerun the required checks before publication.

Use the remediation process introduced earlier in the tutorial. Automatic reprocessing, dedicated incident services, and complex orchestration are not required for the initial implementation. Record blocking decisions and their reasons in the Results Store.

## 4. Monitoring and Quality Results

### 4.1 Elementary OSS

**Tool:** [Elementary OSS](https://github.com/elementary-data/elementary)

Elementary provides dbt-native data observability. It works with dbt artifacts and execution results to help inspect:

- dbt test outcomes and failures.
- Model and test execution information.
- Test history across runs for a short monitoring walkthrough.
- A basic report and alert example.

Elementary is introduced in the monitoring chapter and is intentionally omitted from the Data Quality Assurance overview diagram. Its primary integration is with dbt metadata and results.

**Important boundary:** Elementary does not automatically collect GX validation results or every record in the shared Results Store. GX results need an explicit persistence path, and a unified monitoring view would require deliberate integration.

Verify Elementary compatibility with the selected dbt adapter and attached PostgreSQL target before implementing the monitoring walkthrough.

### 4.2 Results Store — PostgreSQL

The Results Store is the logical Quality Results Store for validation and test execution history across stages. It is implemented in PostgreSQL, independently of the Bronze, Silver, and Gold business-data layers. Great Expectations and the dbt workflow explicitly persist their results here.

Use the same quality-result structure introduced during assessment and extend it with execution metadata only where necessary. The store should retain enough information to interpret each result and connect it to its data asset, rule, and pipeline run.

| Field | Purpose |
|---|---|
| `run_id` | Identifies the validation or pipeline execution |
| `dataset_or_model` | Identifies the data asset being checked |
| `stage` | Stage, such as `pre_ingestion` or `transformation` |
| `rule_id` | Stable identifier for the quality rule |
| `observed_value` | Actual metric or observed result, where applicable |
| `threshold_or_criteria` | Criterion used to evaluate the result |
| `status` | PASS, FAIL, ERROR, NOT_EVALUABLE, or another explicitly defined result status |
| `executed_at` | Timestamp of the check |

The fields above describe the logical record; existing assessment fields can be retained rather than renamed unnecessarily. Preserve additional context when relevant, such as source batch, candidate version, severity, failure details, gate decision, and publication outcome. A rule result and the gate's proceed/block decision are different concepts and should not be conflated.

Store results from successful and unsuccessful runs, including blocked ingestion, failed audits, and failed publication attempts. Record them independently of any transaction that might roll back a data write or publication action, so that failure evidence is not lost.

GX and dbt may produce different native result formats. Map their outputs into the shared logical result structure and preserve native details where useful. Elementary remains a separate dbt-native observability capability; placing GX and dbt results in PostgreSQL does not automatically integrate them into Elementary.

### 4.3 Historical Monitoring

The tutorial uses a few runs with changed Air Quality data to show test history and a basic alert. Record a run identifier and execution timestamp for each result. Statistical anomaly detection is outside the first implementation.

## 5. Data Quality Specification and Rule Management

Use one **canonical Data Quality Specification** to define what quality means for the dataset. It remains the shared reference for GX and dbt even though it is omitted from the high-level architecture diagram for readability.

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
| Monitoring | Elementary + Results Store | Observe dbt execution history and retain cross-stage quality results |

Implement each check where it protects the relevant data. A dbt test may refer to the same Rule ID when its condition and scope still mean the same thing; use a separate Rule ID when the transformed model changes either one. Document intentional checks at both stages.

The Rule Repository is the logical collection of reusable rule definitions and identifiers. It does not need to be a separate software service in this project.

## 6. Technology Responsibility Map

| Component | Selected technology | Responsibility | Does not replace |
|---|---|---|---|
| Initial validation | Great Expectations Core | Validate incoming data before Bronze | Downstream model tests |
| Persistent storage | PostgreSQL | Store Bronze, Silver, Gold Candidate, Gold Published, and quality results | Transformation workflow and quality policy |
| Analytical query execution | DuckDB | Execute SQL submitted by dbt and read/write PostgreSQL | Persistent Medallion storage or model orchestration |
| Transformation | dbt | Define and build Silver and Gold Candidate models | Ingestion validation |
| Quality Gate | dbt tests + workflow logic | Evaluate model-test results and control publication | A safe publication mechanism by itself |
| Publication | dbt workflow + PostgreSQL promotion mechanism | Make only approved Gold models available to consumers | Model validation |
| Failure handling | Pipeline logic and remediation process | Investigate blocked inputs or candidates and coordinate revalidation | Results persistence |
| Quality history | PostgreSQL Results Store | Retain structured validation and test results across stages | Elementary's native dbt observability |
| Observability | Elementary OSS | Observe dbt artifacts, test results, and supported trends | GX result collection or Quality Gate decisions |

## 7. Important Design Decisions and Constraints

1. **Shift-left is the guiding principle.** Catch source-level problems before they enter the trusted Bronze layer, then validate again after transformations.
2. **GX and dbt have different validation boundaries.** GX protects ingestion; dbt tests protect transformed models and supply evidence for the publication gate.
3. **Separate storage, query execution, and workflow.** PostgreSQL holds all persistent data layers and quality history; DuckDB executes analytical SQL; dbt defines and coordinates the transformation and testing workflow.
4. **Implement Medallion with meaningful transformations.** Bronze, Silver, and Gold represent distinct data responsibilities, not merely renamed tables.
5. **Implement WAP for Gold.** Isolate Candidate from Published; publish only after the required checks pass; preserve the last approved version when a run is blocked.
6. **Record quality outcomes across stages.** Persist GX and dbt results in PostgreSQL even when ingestion, testing, or publication fails. Keep check results distinct from gate decisions and publication outcomes.
7. **Keep one coherent dbt project.** Configure and verify the DuckDB adapter, attached PostgreSQL target, and supported materializations instead of duplicating transformation flows.
8. **Elementary is an observability layer.** It surfaces dbt quality signals but does not replace the Quality Gate or automatically collect GX results.
9. **Do not force a Star Schema.** Build dimensions and facts only when the source data's grain and attributes support them.
10. **Keep the MVP small.** Use a simple workflow and a few controlled runs to demonstrate quality history, failure handling, safe publication, and basic monitoring. Complex orchestration and anomaly detection remain extensions.

## 8. Proposed Implementation Sequence

1. Inspect the CSV and document its schema, grain, and business meaning.
2. Define or reuse the Data Quality Specification, stable Rule IDs, and the policies for blocking and non-blocking checks.
3. Prepare PostgreSQL storage for Bronze, Silver, Gold Candidate, Gold Published, and the Results Store.
4. Reuse the existing GX expectations and implement pre-ingestion validation, the acceptance decision, and result persistence.
5. Persist accepted input in Bronze and retain access to original or blocked input for investigation.
6. Configure DuckDB to attach PostgreSQL, set up the `dbt-duckdb` project, and verify read/write access and model materializations in the intended PostgreSQL schemas.
7. Build Silver and Gold Candidate models with dbt, keeping Published isolated from candidate builds.
8. Add the required model tests, persist their results, and implement the Quality Gate and shared Failure Handling.
9. Implement and verify the conditional WAP publication action. Confirm that a successful run publishes the audited candidate and a blocked or failed run leaves the previous Published version unchanged.
10. Introduce Elementary in the monitoring chapter, using dbt execution information and the persisted cross-stage quality history. Verify the integration before relying on it.
11. Run controlled examples to demonstrate successful ingestion and publication, blocked input, failed candidate audit, remediation, reassessment, result history, and a basic alert.

For the historical Air Quality dataset, reuse the existing assessment and remediation work. The acceptance policy and test examples must account for outstanding rule violations rather than assume all remediated data already passes every mandatory check.

## 9. Scope Note

This is a learning-project architecture, not a claim that every production data platform should use this exact combination of tools.

The stack demonstrates complementary responsibilities:

- GX for validation at the ingestion boundary.
- PostgreSQL for persistent business-data layers and quality execution history.
- DuckDB for analytical SQL execution.
- dbt for model transformation, downstream tests, and workflow-controlled publication.
- Elementary for dbt-native observability.

Medallion organizes the data layers, Shift-left places validation early in the pipeline, and WAP protects the publication boundary. These are complementary design approaches, not additional software services.

Keep the implementation as simple as possible while making each component's responsibility explicit.
