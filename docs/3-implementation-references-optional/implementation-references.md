[Skip to main content](https://atlan.com/open-source-data-quality-tools/#main-content)
On this page Quick answer
##  Quick answer
Copy
Copy Markdown link [ View as Markdown ](https://atlan.com/open-source-data-quality-tools.md) [ Open in ChatGPT ](https://chatgpt.com/?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fopen-source-data-quality-tools.md) [ Open in Claude ](https://claude.ai/new?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fopen-source-data-quality-tools.md)
Data quality tools help teams ensure their data is accurate, complete, consistent, and usable across systems. With open-source tools, you can operate at lower fixed costs while still maintaining the flexibility and control teams desire.
  * Great Expectations (GX): Python-first validation with strong orchestration integration
  * Soda Core: Lightweight SQL-native checks with broad connector coverage
  * dbt: Shift-left quality embedded directly in transformation layer
  * Deequ: Big-data-scale checks on Spark for massive datasets
  * MobyDQ: Collaborative monitoring with web UI for non-engineers


Show 4 more
Is your data quality AI-ready?
[ Assess Context Maturity ](https://tools.atlan.com/tools/context-maturity-assessment/?utm_source=seo&utm_medium=quick_answer_cta&utm_campaign=seo-answer-first&utm_content=seo-af-open-source-data-quality-tools)
AI-ready data must be quality-assured. Quality is the difference between a great agent and a useless one. Open-source tools are how many teams catch bad data before an agent or a dashboard ever reads it. Most data teams wake up to a broken dashboard or an executive asking why yesterday’s number no longer matches last week’s.
[Data quality](https://atlan.com/data-quality-explained/) becomes visible when it fails. Then, stakeholders decide to solve for it. According to Gartner, when data quality fails, it costs organizations an average of [$12.9 million a year](https://www.gartner.com/en/data-analytics/topics/data-quality). To ensure you aren’t at risk of such damages, multiple tools, teams, and frameworks play a part.
Open-source data quality tools exist because the failure patterns are predictable. For example, schema changes slip through. Volumes drop quietly. A null creeps into a key column and cascades into bad decisions. Naturally, teams respond by adding checks, then more checks, until quality becomes a pile of scripts no one wholly owns.
This article cuts through that noise. Instead of treating data quality tools as interchangeable rule engines, it explores what each open-source tool is actually good at and how teams use it in production. This helps you choose a tool that matches your data maturity, not your ambitions.
Data quality is not about running more tests. It’s about knowing when to trust your data and when not to. This guide helps you get there without the pretext that one tool can do everything.
## Top 10 open source data quality tools: At a Glance[](https://atlan.com/open-source-data-quality-tools/#top-10-open-source-data-quality-tools-at-a-glance)
Here’s an overview of the top open source data quality tools and when they’re a best fit for an organization:
  * **Great Expectations (GX):** Best when a data engineering team wants expressive Python-based tests tightly integrated into CI pipelines and orchestration workflows.
  * **Soda Core:** Best when teams want lightweight SQL-native quality checks with broad connector support and fast setup inside existing pipelines.
  * **dbt:** Best when transformations are already run in dbt and teams want shift-left quality checks embedded directly in the modeling layer.
  * **Cucumber:** Best when business, product, and engineering teams need shared human-readable specifications that double as executable data validation rules.
  * **Deequ:** Best when data processing happens on Spark and quality checks must scale across massive datasets without sampling.
  * **DataCleaner:** Best for early-stage audits, ad-hoc profiling, and visual inspection of messy data before formal pipelines exist.
  * **MobyDQ:** Best when teams want collaborative indicator-based quality monitoring with a web UI rather than code-only frameworks.
  * **OpenMetadata:** Best when data quality must connect to ownership lineage and governance across a large shared data estate.
  * **Datachecks:** Best when teams want simple configuration-driven monitoring to detect reliability and distribution changes over time.
  * **Open Source Data Quality (OSDQ):** Best when the primary goal is profiling, cleansing, and standardizing messy data rather than pure validation.


## When to use an open source vs. a licensed platform?[](https://atlan.com/open-source-data-quality-tools/#when-to-use-an-open-source-vs-a-licensed-platform)
Licensed data quality tools make a case when teams require a vendor to support service-level agreements (SLAs), governance workflows, and need packaged integrations. If the organization lacks data engineering bandwidth, onboarding a platform can be the right call. Moreover, it makes it easier for non-technical stakeholders to operate.
You can start with an open-source data quality tool to prove value. Then graduate to a unified [data quality and observability](https://atlan.com/data-quality-and-observability/) platform as volume and regulatory requirements increase.
If you’re confused about whether you should go with open-source vs. licensed platforms, the following section provides the clarity you need.
### Open-source data quality tools vs. licensed data quality tools[](https://atlan.com/open-source-data-quality-tools/#open-source-data-quality-tools-vs-licensed-data-quality-tools)
Here’s a small reflection checklist that will help you get a clearer picture of which tool you need:  
| **Ask yourself**  | **Yes**  |  
| --- | --- |  
| Is the data environment getting too large to manage manually?  |  
| Do compliance and audit needs go beyond basic checks?  |  
| Are teams able to link data issues to business impact?  |  
| Is data quality now a shared responsibility across teams?  |  
| Is tool maintenance taking more time than fixing data?  |  
If you have answered “Yes” to one or more questions in the table above, there is a high chance that you need a robust, licensed enterprise plan from a reliable vendor for data quality monitoring. Teams outgrow open source data quality tools when scale, governance, and coordination start to slow them down.
As data environments expand, manual setup and maintenance become increasingly complex, especially across hundreds of pipelines and datasets. Moreover, when data quality moves beyond engineering, leaders need to see how data issues affect dashboards and AI models, not just technical checks.
## How this fits in the Context Layer[](https://atlan.com/open-source-data-quality-tools/#how-this-fits-in-the-context-layer)
Data Quality is one piece of the broader Context Layer — the bedrock that makes every AI agent in your business useful, accurate, and trustworthy. It connects to:
  * **Data Lineage** — how an agent traces an answer back to source so the output is auditable and trustworthy.
  * **Metadata Management** — the continuous enrichment that keeps an agent’s context fresh — descriptions, lineage, and quality signals.
  * **Data Observability** — the telemetry that tells you why an agent’s answer drifted and which upstream signal to fix.


Together, these surfaces give every agent — Genie, Cortex, Claude, Cursor, and the next one — the same governed view of your business.
## What are the top open source data quality tools in 2026?[](https://atlan.com/open-source-data-quality-tools/#what-are-the-top-open-source-data-quality-tools-in-2026)
If you’re starting and want to prove value with open source data quality tools, here’s a deep dive into the top options on the market.
In this article, we’ll talk about these open-source data quality tools in detail:
  1. **Validation and testing frameworks:** Great Expectations (GX), Soda Core, data build tool (dbt), Cucumber*
  2. **Big data and distributed processing tools:** Deequ
  3. **Profiling and discovery tools:** DataCleaner
  4. **Collaborative and Web-Based Platforms:** MobyDQ and OpenMetadata
  5. **Specialized and Emerging Tools:** Datachecks and Open Source Data Quality (OSDQ)


> _**Note: Go through this list chronologically, or feel free to check out the choices under your consideration individually.**_
### A. Validation and testing frameworks[](https://atlan.com/open-source-data-quality-tools/#a-validation-and-testing-frameworks)
Validation and testing frameworks define rules for correct data and ensure all data meet quality standards before being used in dashboards or models. [Data teams](https://atlan.com/modern-data-team-101/) write reusable tests that run automatically as part of pipelines or on a schedule. When a test fails, the system immediately flags the issue, making data quality observable and repeatable rather than manual and ad hoc.
### 1. Great Expectations[](https://atlan.com/open-source-data-quality-tools/#1-great-expectations)
Great Expectations (GX) takes a Python-first approach and asks teams to define expectations that clearly describe what valid data should look like. These expectations serve as tests and documentation simultaneously.
GX works best when [data quality](https://atlan.com/data-quality-management/) is treated as part of engineering, not as an afterthought.
### Why practitioners choose GX[](https://atlan.com/open-source-data-quality-tools/#why-practitioners-choose-gx)
Here are a few things about GX that make it stand out:
  * **Clear and expressive validation model:** Teams write rules such as “this column should never be null” or “values should fall within this range” in a readable format. These rules look close to business logic, and non-authors can review them easily.
  * **Large library of built-in checks:** GX ships with hundreds of prebuilt expectations covering completeness, uniqueness, formats, distributions, and basic statistics. This saves time compared to writing custom SQL or Python checks for common issues.
  * **Strong ecosystem integrations:** Teams frequently [highlight how well GX fits](https://www.reddit.com/r/dataengineering/comments/1f2xhr3/were_the_great_expectations_team_we_just_launched/) into modern data stacks. It integrates natively with orchestration tools and works across warehouses and file systems.
  * **Data Docs improve visibility:** GX automatically generates them, turning test results into browsable reports. It makes data quality visible without building custom dashboards.
  * **Scales with disciplined teams:** For large data engineering teams, GX becomes a shared language for quality. Expectations live in version control, run in CI pipelines, and fail builds when data breaks contracts.


Did you know? Open-source data quality tools determine whether the data is valid right now. However, business teams ask if they can trust this data to make a decision. This disconnect between data validity and the trust needed to make a decision creates friction. Atlan removes the friction.
**Why do you need Atlan with an open-source data quality tool like GX?**
[Atlan Data Quality Studio](https://atlan.com/data-quality-studio/) sits above GX and connects the dots. It uses data quality signals from tools like GX and aggregates business context by attaching quality checks to tables, columns, models, and metrics, with clear descriptions.
Atlan maps failed checks to owners and downstream assets, so issues don’t die in logs. This helps you operate on data quality rather than just running checks.
### What to look out for when choosing Great Expectations[](https://atlan.com/open-source-data-quality-tools/#what-to-look-out-for-when-choosing-great-expectations)
GX might feel heavy for simple checks. Even basic validations require configuring datasources, suites, and storage backends. It can feel excessive if your team only needs row counts, null checks, or freshness checks.
Some users [feel the need for more consistent documentation](https://www.reddit.com/r/dataengineering/comments/1dpjhvw/great_expectations_is_shit/) and expect it to match the current product. GX works best when a dedicated data engineering team owns it.
**Best fit for:** GX is suitable for data engineering teams seeking comprehensive Python-based testing with strong orchestration integration.
### 2. Soda Core: what it means in practice[](https://atlan.com/open-source-data-quality-tools/#2-soda-core-what-it-means-in-practice)
Soda Core is an open-source command-line tool and Python library that helps teams test data quality directly within their data platform. It uses Soda Checks Language (SodaCL), a YAML-based domain-specific language (DSL) built specifically for data reliability checks.
Teams prefer Soda Core when they want a lightweight way to define checks or run scans in a CI/CD or orchestration.
### Why practitioners choose Soda Core[](https://atlan.com/open-source-data-quality-tools/#why-practitioners-choose-soda-core)
Below are some reasons people choose Soda Core.
  * **SodaCL keeps checks simple and readable:** SodaCL reads like “`row_count > 0`” or “`missing_count(column) = 0,`” so engineers and analysts collaborate on what constitutes good data without writing much Python.
  * **Soda Core stays SQL-native:** Soda Core translates checks into aggregated SQL queries and runs them where the data lives. This design reduces data movement and fits modern warehouse-first stacks.
  * **Strong connector coverage:** Soda publishes connectors for newer platforms and formats, not just the usual big three warehouses. For example, it supports DuckDB, Trino, Dremio, and Dask/Pandas workflows.
  * **Works well in pipelines and orchestration:** Users regularly run Soda scans as a CLI step or programmatically via Python. Then, they use exit codes to determine whether a pipeline step passes or fails. This makes it easy to integrate into Airflow, Dagster, dbt workflows, and CI jobs.


### What to look out for when choosing Soda Core[](https://atlan.com/open-source-data-quality-tools/#what-to-look-out-for-when-choosing-soda-core)
Some practitioners describe Soda Core OSS as nice but [somewhat limited](https://www.reddit.com/r/dataengineering/comments/1ain8i3/preferred_data_quality_tools/) compared to full observability platforms. Teams often pair Soda Core with additional tooling to gain broader visibility and improve operational workflows.
Soda introduced SodaGPT for generating checks from natural language. Still, Soda now positions this capability as “Ask AI,” and it is tied to Soda’s product packaging rather than to pure open-source usage. Treat it as a productivity layer, not a substitute for data domain knowledge.
**Best fit for:** Soda Core is ideal for teams wanting comprehensive connector coverage with an accessible domain-specific language for defining checks. To get unified monitoring, an organization can rely on Atlan to aggregate Soda Core checks alongside various other quality signals.
### 3. data build tool (dbt)[](https://atlan.com/open-source-data-quality-tools/#3-data-build-tool-dbt)
dbt treats data quality as part of the transformation work. It runs tests right next to the SQL models that create your tables and views.
dbt’s quality model is simple: define tests in the codebase, run them every time the pipeline builds, and decide whether failures should warn or stop the run.
### Why practitioners prefer dbt[](https://atlan.com/open-source-data-quality-tools/#why-practitioners-prefer-dbt)
Below are a few reasons why people choose dbt as their data quality tool.
  * **Puts quality where most breakages happen:** Most analytics break when transformations change. dbt catches these failures in the transformation layer, where teams write business logic.
  * **Ships with useful default tests:** dbt includes four built-in generic tests that cover many first-line-of-defense quality needs, such as unique, not_null, accepted_values, and relationships (foreign-key-style checks).
  * **Makes testing repeatable inside the DAG:** dbt compiles models, builds them in dependency order, and runs tests as part of the same workflow. Teams treat transformations and tests as a single deployable unit rather than as scattered scripts and ad hoc queries.
  * **Scales test coverage through packages:** dbt-expectations ports Great Expectations-style checks into dbt macros. It allows teams to run richer validation directly in the warehouse.


### What to look out for when choosing dbt[](https://atlan.com/open-source-data-quality-tools/#what-to-look-out-for-when-choosing-dbt)
dbt tests may not automatically detect every anomaly, like a subtle distribution drift, unless you explicitly add a test for it. They work best for rule-based checks and contract-like constraints. Many teams add monitoring on top when early detection is required across hundreds of tables.
Additionally, [dbt might feel cumbersome](https://www.reddit.com/r/dataengineering/comments/1jafpb3/thoughts_on_dbt/) due to poor project structure and weak modeling discipline.
**Best fit for:** Organizations already using dbt for transformations wanting to consolidate testing within existing workflows.
### 4. Cucumber[](https://atlan.com/open-source-data-quality-tools/#4-cucumber)
Cucumber is a behavior-driven development (BDD) framework that lets teams write tests in plain language using [Gherkin](https://cucumber.io/docs/gherkin/reference/). It does not typically start as a data quality tool. Still, teams can use it to express data rules as executable specifications when they need tight alignment between business intent and technical validation.
Gherkin isn’t a prettier way to write automation scripts. It’s more of a [collaboration artifact](https://cucumber.io/blog/collaboration/the-worlds-most-misunderstood-collaboration-tool/).
### Why practitioners prefer Cucumber[](https://atlan.com/open-source-data-quality-tools/#why-practitioners-prefer-cucumber)
Here’s an overview of why people prefer Cucumber when comparing options:
  * **Offers plain-language specs:** Gherkin provides teams with a consistent format for describing expected behavior using Given/When/Then steps. Cucumber executes those steps through step definitions, so the spec stays connected to real checks.
  * **Executable specifications that double as documentation:** Cucumber encourages living documentation where the same scenarios describe requirements and confirm them in automation runs. This reduces drift between what teams say they want and what the system actually enforces.
  * **Strong fit for requirement alignment:** Practitioners often r[eport that BDD with Cucumber](https://www.reddit.com/r/softwaretesting/comments/qqlvie/tell_me_about_your_experience_using_bdd_and/) improves consistency in acceptance criteria and reduces chaos across teams when they focus on shared understanding first, not automation first.
  * **Language-agnostic ecosystem:** Cucumber implementations exist for multiple programming languages, making it easier to adopt across different stacks.


### What to look out for when choosing Cucumber[](https://atlan.com/open-source-data-quality-tools/#what-to-look-out-for-when-choosing-cucumber)
Cucumber delivers on collaboration when QA, product, and engineering actively co-author scenarios. If used in a vacuum, you might not get the benefits of its collaboration features.
**Best fit for:** Organizations that practice BDD and need a tight alignment between business requirements and technical validation.
### B. Big Data and Distributed Processing Tools[](https://atlan.com/open-source-data-quality-tools/#b-big-data-and-distributed-processing-tools)
When your data lives in Spark, Hadoop, or massive lakehouse tables, standard data quality tools might choke. Big data and distributed processing data quality tools run quality checks in parallel, close to where the data already sits.
These tools scale quality checks across large datasets and run rules such as completeness, uniqueness, range, and schema checks as distributed jobs on Spark.
Deequ is a popular tool in this category.
### 5. Deequ: what it means in practice[](https://atlan.com/open-source-data-quality-tools/#5-deequ-what-it-means-in-practice)
Deequ is AWS Labs’ open-source library that helps teams run unit tests on data for huge datasets using Apache Spark. It runs natively on Spark, so it can validate data at the same scale and speed as the rest of your Spark jobs. This makes it a strong fit for Spark-based stacks.
Deequ focuses on computing [quality metrics](https://atlan.com/data-quality-measures/) at scale and verifying constraints over time.
### Why practitioners prefer Deequ[](https://atlan.com/open-source-data-quality-tools/#why-practitioners-prefer-deequ)
Here are some reasons why people pick Deequ in their data quality tech stack:
  * **Built for big data scale:** Deequ runs checks using Spark’s distributed processing. If your data already lives in Spark DataFrames, Deequ can test it without pulling data into a smaller system or sampling too aggressively.
  * **Works on almost anything Spark can read:** Deequ validates relational tables, CSVs, logs, and flattened JSON, as long as you can load it into a Spark DataFrame. This flexibility is practical for lake-style architectures.
  * **Suggest constraints instead of starting from zero:** Deequ includes a [constraint suggestion system](https://aws.amazon.com/blogs/big-data/test-data-quality-at-scale-with-deequ/) that profiles data and recommends checks based on observed patterns. This allows teams to bootstrap coverage faster, especially on unfamiliar datasets.
  * **Scala-first with Python access when needed:** Deequ is Scala-native. Teams that run Spark with Scala get the smoothest experience, and Python users can use PyDeequ for many workflows.


### What to look out for when choosing Deequ[](https://atlan.com/open-source-data-quality-tools/#what-to-look-out-for-when-choosing-deequ)
It’s not lightweight. If your pipelines don’t run on Spark, Deequ will feel heavier than warehouse-native tools that run simple SQL checks.
Although it’s powerful, Deequ isn’t a plug-and-play solution. You need orchestration, profiling, rule generation, and recurring jobs to run Deequ reliably in production. AWS published a [DQAF framework](https://aws.amazon.com/blogs/big-data/building-a-serverless-data-quality-and-analysis-framework-with-deequ-and-aws-glue/) to simplify several steps involved in production usage.
**Best fit for:** Deequ is suitable for organizations that use Spark-based data processing and AWS infrastructure and require big-data-scale validation.
### C. Profiling and discovery tools[](https://atlan.com/open-source-data-quality-tools/#c-profiling-and-discovery-tools)
Profiling and discovery tools sit upstream in a data quality tech stack. These tools turn unknown, messy datasets into what you can govern and test with confidence.
### 6. DataCleaner[](https://atlan.com/open-source-data-quality-tools/#6-data-cleaner)
DataCleaner is suitable for quick, visual inspection of data quality issues. Teams often use it early in the data lifecycle for audits, cleanup, and exploratory quality analysis. DataCleaner works best as a plug-and-play profiling tool, but not as a continuous data quality system.
### Why practitioners prefer DataCleaner[](https://atlan.com/open-source-data-quality-tools/#why-practitioners-prefer-data-cleaner)
Below are some reasons why people choose DataCleaner.
  * **Broad data source support:** It connects to many relational databases, such as Oracle, MySQL, PostgreSQL, and SQL Server, as well as flat files such as CSV and Excel. It also handles less-structured and NoSQL-style sources, which helps teams dealing with heterogeneous data.
  * **Visual dashboards help non-engineers:** Unlike code-first tools, DataCleaner includes a GUI with charts and dashboards. These visuals help analysts and data stewards quickly spot quality issues without writing SQL or Python.
  * **Usefulness for ad-hoc cleanup and audits:** Teams often use DataCleaner for one-time data hygiene tasks, audits, or cleanup before loading data into analytics systems. Its profiling engine helps identify where problems exist before deciding how to fix them.


### What to look out for when choosing DataCleaner[](https://atlan.com/open-source-data-quality-tools/#what-to-look-out-for-when-choosing-data-cleaner)
The project is maintained for compatibility, community feedback, and repository activity. There might be fewer frequent capability improvements.
The tool is inherently more manual. It expects users to run profiling jobs and review results manually. It makes it less suitable for automated CI/CD pipelines or production-grade data quality enforcement.
**Best fit for:** DataCleaner suits organizations needing visual profiling tools with minimal setup complexity.
### D. Collaborative and web-based platforms[](https://atlan.com/open-source-data-quality-tools/#d-collaborative-and-web-based-platforms)
There are a few options that prioritize collaboration in data quality monitoring. MobyDQ and OpenMetadata are two popular names in this category.
### 7. MobyDQ: what it means in practice[](https://atlan.com/open-source-data-quality-tools/#7-moby-dq-what-it-means-in-practice)
MobyDQ measures and tracks data quality indicators rather than building a complete observability platform. It offers a web interface, a Docker-based deployment model, and prebuilt indicator types. This allows teams to run quality checks without assembling the entire stack themselves.
MobyDQ positions data quality as something teams can monitor together, not just validate in code.
### Why practitioners prefer MobyDQ[](https://atlan.com/open-source-data-quality-tools/#why-practitioners-prefer-moby-dq)
Here are a few reasons why practitioners prefer MobyDQ:
  * **Ready-made indicators reduce setup effort:** MobyDQ ships with predefined indicator types such as completeness, freshness, latency, and validity. Teams configure these indicators instead of writing custom logic for every check, which speeds up initial adoption.
  * **Web interface lowers the barrier for non-engineers:** Unlike code-only tools, MobyDQ includes a web UI that allows users to define indicators, run checks, and review results. This makes quality metrics visible to analysts, product owners, and other stakeholders.
  * **Centralized storage of results:** MobyDQ stores execution results in a Postgres backend. This allows teams to query historical outcomes and connect results to alerting or downstream workflows.
  * **Docker-based deployment is practical:** The project ships with Docker Compose, which makes it easier to deploy locally or in production environments. Teams do not need to wire together databases and services from scratch.
  * **Designed to integrate into existing pipelines:** MobyDQ does not try to replace orchestration tools. It focuses on running checks and exposing results, leaving scheduling, alerting, and remediation to the surrounding platform if needed.


### What to look out for when choosing MobyDQ[](https://atlan.com/open-source-data-quality-tools/#what-to-look-out-for-when-choosing-moby-dq)
MobyDQ focuses on predefined indicators and result storage. It doesn’t include advanced anomaly detection or a large ecosystem of third-party integration out of the box.
While indicators simplify setup, they may limit flexibility for teams with complex or highly custom business rules. Extending beyond built-in indicators requires a deeper understanding of the framework.
**Best fit for:** Teams needing collaborative quality monitoring with accessible interfaces for business stakeholders.
### 8. OpenMetadata[](https://atlan.com/open-source-data-quality-tools/#8-open-metadata)
OpenMetadata combines metadata management, data discovery, lineage, and data quality into a single system. Instead of treating quality as a standalone activity, OpenMetadata connects quality checks directly to tables, schemas, owners, and downstream usage.
It positions data quality as a governance and visibility problem, not just a testing problem.
### Why practitioners choose OpenMetadata[](https://atlan.com/open-source-data-quality-tools/#why-practitioners-choose-open-metadata)
Below are a few reasons why OpenMetadata is a preferred choice for businesses:
  * **Centralized metadata with real context:** OpenMetadata ingests metadata from databases, data warehouses, BI tools, pipelines, and messaging systems. Teams can search datasets, understand schemas, see owners, and trace where data comes from and where it goes. This context is critical for making quality issues actionable.
  * **End-to-end lineage and impact analysis:** The platform provides lineage for tables, columns, and pipelines. When a quality check fails, teams immediately see downstream dashboards, reports, or models that may be affected.
  * **Built-in data quality framework:** OpenMetadata includes native support for data quality tests such as freshness, volume, null checks, and column-level rules. Teams define tests inside the platform and track results over time.
  * **Works with existing quality tools** OpenMetadata does not force teams to replace their current tools. It ingests quality results from external systems and displays them alongside metadata, lineage, and ownership. This creates a single place to understand data health.
  * **Open source and extensible by design:** The platform exposes APIs and supports custom ingestion connectors, policies, and extensions. Engineering teams adapt it to internal workflows and integrate it with CI/CD, access control, and governance systems.
  * **Collaboration and ownership features:** OpenMetadata supports documentation and issue tracking directly on data assets. This helps teams move from detecting issues to assigning and resolving problems.


### What to look out for when choosing OpenMetadata[](https://atlan.com/open-source-data-quality-tools/#what-to-look-out-for-when-choosing-open-metadata)
It might take some time to set up. Teams without a dedicated data platform might feel that the initial setup is heavy. Additionally, its community ecosystem is still maturing. Some features and connectors might need extra tuning in a real environment.
Verify these before you transition to OpenMetadata.
### E. Specialized and emerging tools[](https://atlan.com/open-source-data-quality-tools/#e-specialized-and-emerging-tools)
There are a few data quality tools that are currently emerging and are specialized in a certain data quality practice, for example:
### 9. Datachecks[](https://atlan.com/open-source-data-quality-tools/#9-datachecks)
Datachecks is a newer open-source, configuration-driven tool for data quality monitoring. It focuses on running predefined metric checks from a YAML config and producing terminal and HTML reports that teams share. It supports both SQL databases and search data sources.
Datachecks positions itself closer to data monitoring than testing frameworks. It helps teams track whether data stays reliable over time, not just whether a single rule passes.
### Why practitioners prefer Datachecks[](https://atlan.com/open-source-data-quality-tools/#why-practitioners-prefer-datachecks)
Here are a few reasons why people choose Datachecks in their data quality tech stack:
  * **Simple YAML configuration keeps adoption easy:** Datachecks runs from a config file and a CLI command. This makes it approachable for teams that do not want a heavy framework, extensive code scaffolding, or a big UI rollout.
  * **Metric-based monitoring covers early warning signals:** Datachecks groups checks into reliability, numeric distribution, uniqueness, completeness, and validity metrics. This design helps teams detect both apparent failures and quieter changes, such as distribution drift or variance shifts.
  * **SQL + search support is a practical differentiator:** Many open source tools focus only on SQL sources. Datachecks explicitly supports SQL and search data sources, including Elasticsearch and OpenSearch, which can matter for log analytics and search-backed applications.
  * **Reports make results shareable:** Datachecks generates output in the terminal and can create an HTML report. That makes it easier to share findings with stakeholders who do not want to read logs.


### What to look out for when choosing Datachecks[](https://atlan.com/open-source-data-quality-tools/#what-to-look-out-for-when-choosing-datachecks)
On PyPI, the project lists its development status as “Alpha.” You might expect breaking changes and occasional rough edges. On GitHub, there are a few operational rough spots, for example, the [HTML report generation failing](https://github.com/datachecks/dcs-core/issues). There are multiple open feature requests, suggesting that the tool is evolving, and you would need hands-on troubleshooting in real-world deployments.
Datachecks emphasizes metric generation and reporting. It does not position itself as a complete incident management, lineage, and ownership workflows suite. If you need advanced alert routing, SLAs, anomaly models, and rich dashboards, you will likely add other tooling.
### 10. Open Source Data Quality (OSDQ)[](https://atlan.com/open-source-data-quality-tools/#10-open-source-data-quality-osdq)
OSDQ is a suite of open-source tools focused on data quality and data preparation. It gives teams a single place for profiling, governance-style checks, similarity matching, enrichment, and alerting, rather than stitching together many small utilities.
OSDQ exists in multiple forms, like a core library, a classic desktop UI, a web/REST layer, and a Spark/Hadoop-oriented module for big data scenarios.
### Why practitioners prefer OSDQ[](https://atlan.com/open-source-data-quality-tools/#why-practitioners-prefer-osdq)
Here are a few reasons why people get OSDQ in their data quality tech stack:
  * **Covers quality and preparation on a single platform:** OSDQ explicitly targets profiling, filtering, governance-style checks, similarity checks, and enrichment/alteration as part of a single toolkit. That makes it worthwhile when the real need is to fix and standardize messy data, not just run tests.
  * **Supports similarity checks with fuzzy logic:** OSDQ highlights similarity checks and fuzzy matching as core capabilities, which can help with deduplication and entity resolution tasks. For example, matching customer names or addresses that do not precisely match.
  * **Offers big data support through Spark/Hadoop modules:** OSDQ publishes a Spark-based module and related Hadoop-oriented work to support large-scale profiling and processing. This matters if your quality work runs in a big data environment rather than only inside a warehouse.


### What to look out for when choosing OSDQ[](https://atlan.com/open-source-data-quality-tools/#what-to-look-out-for-when-choosing-osdq)
The Spark module is explicitly [labeled](https://github.com/arrahtech/osdq-spark) as beta with an older release date, suggesting you should expect gaps compared to modern Spark-first quality tools.
Additionally, OSDQ offers a broad scope. In practice, broad-scope tools often require more configuration and more substantial internal ownership to fit cleanly into a real data platform. The web/ project itself positions itself as [pre-beta](https://github.com/arrahtech/osdq-web), which is a sign to plan for hands-on integration work.
## How to choose the right open-source data quality tool?[](https://atlan.com/open-source-data-quality-tools/#how-to-choose-the-right-open-source-data-quality-tool)
Most teams do not fail at data quality because they lack rules. They fail because they choose tools that do not match their maturity.
  * **Early teams** should prioritize simple [profiling](https://atlan.com/know/data-profiling-tools/), easy rule definition, and low setup cost.
  * **Growing teams** need strong validation frameworks and orchestration support to keep quality checks reliable at scale.
  * **Mature organizations** should focus on trend analysis, [metadata integration](https://atlan.com/know/metadata-orchestration/), and operational visibility, not just on pass/fail checks.


The right data quality tool is the one that fits your workflows and does not block where your data platform is headed next.
Here’s an overview of what evaluation areas to look for and capabilities to compare while choosing an open-source data quality tool:  
| **Evaluation Area**  | **What It Covers**  | **Key Capabilities To Look For**  |  
| --- | --- | --- |  
| **Data Profiling and Discovery**  | Helps teams understand data before defining quality rules by analyzing structure, distributions, and patterns  | • Basic profiling: data types, null rates, value distributions • Advanced profiling: outliers, correlations, seasonality • Automated rule suggestions based on discovered patterns • Optional ML-based anomaly detection without fixed thresholds  |  
| **Validation and Testing Frameworks**  | Defines how quality rules are written, executed, and maintained  | • Schema validation • Completeness checks • Uniqueness checks • Range and format validation • Cross-column logic (e.g., end_date > start_date) • Referential integrity checks • DSL-based rules for accessibility or Python for flexibility  |  
| **Integration and Orchestration**  | Ensures quality checks run within existing [data pipelines](https://atlan.com/testing-data-pipelines/) and tools  | • Native support for databases, warehouses, lakes, and file formats • Orchestration integrations (Airflow, Prefect, Dagster, dbt) • Metadata and catalog integrations • Alerting via Slack, PagerDuty, Jira, or email  |  
| **Results Storage**  | Stores historical validation results and enables long-term analysis  | • Result storage in object storage, databases, or Parquet • Long-term retention support • Time-based trending of quality metrics • Visual indicators of degradation vs one-off failures  |  
### Practical guidelines on choosing the best data quality approach[](https://atlan.com/open-source-data-quality-tools/#practical-guidelines-on-choosing-the-best-data-quality-approach)
The biggest mistake teams make is evaluating tools in isolation. The right choice depends on where and when quality checks run, not how powerful the rule engine looks on paper.
[Data quality](https://atlan.com/automated-data-quality/) typically falls into four distinct categories. Your tool should align with at least one approach clearly and not fight the others.
### 1. Pipeline-embedded validation[](https://atlan.com/open-source-data-quality-tools/#1-pipeline-embedded-validation)
> _Best for teams that want to stop bad data early._
If your goal is to prevent broken data from reaching dashboards, models, or downstream systems, you should prioritize tools that embed validation directly into pipelines. This approach shifts quality left. Checks run during transformations and [block bad data before it spreads.](https://atlan.com/data-quality-problems/)
Use this to guide tool choice:
  * dbt tests work well if transformations already live in dbt and teams want simple, SQL-native checks.
  * Great Expectations and Soda Core fit teams that need more expressive rules but still want validation tied to pipeline stages.
  * Orchestrator support matters. Airflow, Prefect, or Dagster must treat quality checks as first-class pipeline tasks.


Pipeline-embedded validation is the default for modern data teams. You should choose based on how tightly these tools integrate with the transformation and orchestration layers.
**Choose this approach if:**
  * Your transformations already run in dbt or orchestrated pipelines
  * You want data quality failures to fail pipelines, not dashboards
  * Engineers own quality rules and want them versioned with code


### 2. Orchestrated scheduled checks[](https://atlan.com/open-source-data-quality-tools/#2-orchestrated-scheduled-checks)
> _Best for monitoring drift and compliance_
Not all quality issues appear during pipeline execution. Some emerge gradually as upstream systems change, volumes grow, or business behavior shifts. Scheduled checks run independently of pipelines and monitor data at regular intervals.
Modern implementations rely on [orchestration tools](https://atlan.com/know/data-orchestration-tools/) to schedule execution, manage dependencies, and route alerts. More advanced setups use metadata-driven scheduling, where quality rules stored in catalogs automatically trigger execution without manual orchestration configuration.
**Choose this approach if:**
  * You need visibility into quality trends over time
  * Checks should run even when pipelines do not
  * Multiple teams consume the same datasets
  * Scheduled validation complements pipeline checks and doesn’t replace them


### 3. Real-time validation at ingestion[](https://atlan.com/open-source-data-quality-tools/#3-real-time-validation-at-ingestion)
> _Best for high-risk or high-volume data_
Some organizations cannot afford bad data entering the platform at all. In these cases, quality checks must run at ingestion boundaries before data is written to storage. Real-time validation commonly applies to streaming pipelines, APIs, and CDC systems. Patterns include validating events before writing to Kafka topics, enforcing schema and format checks at API gateways, and verifying CDC payloads as they arrive.
Most open source data quality tools are not designed for low-latency execution. Teams typically rely on streaming frameworks such as Kafka Streams, Apache Flink, or cloud-native services to embed validation logic directly into ingestion flows.
**Choose this approach if:**
  * You process high-volume or real-time data
  * Data errors create immediate business or operational risk
  * Latency and throughput matter more than rich reporting


Be cautious here. Forcing batch-oriented tools into real-time paths usually creates reliability issues.
### 4. Metadata-driven quality enforcement[](https://atlan.com/open-source-data-quality-tools/#4-metadata-driven-quality-enforcement)
> _Best for scaling across large data estates._
As data platforms grow, table-by-table rule configuration becomes unmanageable. Metadata-driven quality enforcement ties rules to data classifications and policies rather than individual assets.
For example, [fields classified as PII](https://atlan.com/know/data-governance/automated-pii-classification/) may automatically require completeness and format checks. Business-critical tables may trigger stricter thresholds and improved [monitoring](https://atlan.com/data-quality-monitoring-tools/). Ownership and alerting routes are derived from metadata rather than hardcoded logic. This approach scales quality management across thousands of assets without manual configuration. It also shifts quality from isolated checks to shared accountability.
[Atlan’s Data Quality Studio](https://atlan.com/data-quality-studio/) follows this model by acting as a unified control plane. It integrates with open source and commercial tools and centralizes visibility. [Quality issues](https://atlan.com/data-quality-issues/) get routed into daily workflows such as Slack, Jira, and BI tools.
**Choose this approach if:**
  * You manage hundreds or thousands of datasets
  * Multiple teams share responsibility for data quality
  * Governance and accountability matter as much as validation


## How Atlan empowers a data quality tech stack[](https://atlan.com/open-source-data-quality-tools/#how-atlan-empowers-a-data-quality-tech-stack)
Open source data quality tools solve isolated problems well, but they struggle to deliver end to end [data quality](https://atlan.com/data-quality-explained/). They generate signals, not outcomes. The real challenge is not detection, but coordination and accountability. [Harvard Business Review reports that only 3 percent of company data meets basic quality standards](https://hbr.org/2017/09/only-3-of-companies-data-meets-basic-quality-standards). Atlan closes this gap by turning technical checks into business confidence. Think of it as a control panel for data quality.
Atlan is the only [active metadata platform](https://atlan.com/active-metadata-101/) that brings data quality, governance, and discovery into a single control plane. With [Data Quality Studio](https://atlan.com/data-quality-studio/), teams define, automate, and monitor quality rules directly in cloud warehouses like Snowflake and Databricks. Trust signals, contracts, and alerts are embedded into everyday workflows, making data quality visible, actionable, and ready for AI. Atlan also integrates upstream tools like Monte Carlo, Soda, and Anomalo to deliver a complete, 360 degree view, and is recognized as a leader by [Gartner](https://atlan.com/gartner-magic-quadrant-for-metadata-management/), [Forrester](https://atlan.com/know/forrester-wave-data-governance-2025/), and [Snowflake](https://atlan.com/snowflake-data-governance-partner-of-the-year-2025/).
Here’s an overview of how AItlan acts as [the operating model to derive quality outcomes](https://atlan.com/data-quality-management/) for business teams:
**A. Business-first data quality**
  * No-code templates and natural language rules let any domain certify data is fit-for-purpose.
  * AI-suggested rules and smart scheduling scale quality coverage without bottlenecks.


**B. Unified control plane**
  * Integrates discovery, governance, and quality for a single source of truth.
  * Pulls in signals from partner tools for a holistic, 360° view of data health.


**C. Embedded trust & automation**
  * Quality checks run natively in Snowflake/Databricks—no data movement, instant results.
  * Trust signals, badges, and alerts surface in Atlan, BI tools, and Slack for real-time action.


**D. AI & compliance ready**
  * Data contracts and policy enforcement ensure only high-quality data powers analytics and AI.
  * Lineage and reporting center provide auditability and compliance at scale.


While open-source tools excel at execution, Atlan provides the coordination required to enable organization-wide trust in data.
### Key capabilities of Atlan and pairing it with open source tools[](https://atlan.com/open-source-data-quality-tools/#key-capabilities-of-atlan-and-pairing-it-with-open-source-tools)
  * No-code & SQL rule creation: For business and technical users to define expectations.
  * Native warehouse execution: [Quality checks](https://atlan.com/data-quality-testing/) run directly in Snowflake/Databricks, leveraging existing compute.
  * Real-time trust signals: Badges, scores, and lineage overlays show [data fitness instantly](https://atlan.com/data-quality-measures/).
  * 360° quality integration: Aggregates signals from Monte Carlo, Soda, Anomalo, and more.
  * Automated alerts & reporting: Slack notifications, dashboards, and a reporting center for coverage, failures, and business impact.
  * [Data contracts](https://atlan.com/data-contracts/) & policy enforcement: Formalize expectations and automate compliance.


Avoid simply running more checks. Think qualitatively and operate on data quality to drive outcomes with Atlan.
Ready to transform data quality signals into business confidence?
[ Book a Personalized Demo ](https://atlan.com/forms/talk-to-sales-contact/)
## FAQs about open source data quality tools[](https://atlan.com/open-source-data-quality-tools/#faqs-about-open-source-data-quality-tools)
### Are open source data quality tools free?[](https://atlan.com/open-source-data-quality-tools/#are-open-source-data-quality-tools-free)
Open source is no license, but not free. Checks run on warehouse/Spark compute, and noisy checks create alert fatigue. These checks increase the cost of Snowflake/Databricks queries. There might be an additional maintenance burden aggregated by schema changes, late-arriving data, evolving accepted values, or upstream source changes.
### Where do data teams get stuck with open source data quality tools?[](https://atlan.com/open-source-data-quality-tools/#where-do-data-teams-get-stuck-with-open-source-data-quality-tools)
Here are some common situations:
  * Overfitting to the current schema makes every change painful.
  * Alert fatigue occurs because thresholds and severities are not tuned.
  * Lack of ownership with hundreds of tests and no clear owners.
  * Siloed implementations per team (analytics vs. ML vs. ops) without central standards.


### What core capabilities do open source data quality tools cover?[](https://atlan.com/open-source-data-quality-tools/#what-core-capabilities-do-open-source-data-quality-tools-cover)
  * Data profiling, validation against rules, anomaly detection, lineage context, and continuous monitoring/alerts.


### When should teams choose open source vs. buy?[](https://atlan.com/open-source-data-quality-tools/#when-should-teams-choose-open-source-vs-buy)
  * Open source fits teams prioritizing flexibility, code-first workflows, and lower software cost; consider total effort for maintenance and scale.
  * “Build vs. buy” often hinges on time-to-market, breadth/depth of checks, and ongoing maintenance burden noted by many teams evaluating DQ stacks. Internal doc (access required).


### What are the 7 C’s of data quality?[](https://atlan.com/open-source-data-quality-tools/#what-are-the-7-c-s-of-data-quality)
The 7 C’s of data quality include Completeness, Consistency, Accuracy, Timeliness, Uniqueness, Validity, and Relevance. These principles help organizations assess and improve the quality of their data.
### How does Atlan work with open-source data quality?[](https://atlan.com/open-source-data-quality-tools/#how-does-atlan-work-with-open-source-data-quality)
  * Atlan integrates with several DQ/observability tools (e.g., Great Expectations, Monte Carlo, Soda) and surfaces quality metrics and alerts on asset pages via metadata ingestion/APIs.
  * Atlan Data Quality Studio runs checks natively in your warehouse (Snowflake DMFs; Databricks) with a push-down model, and centralizes results in Atlan for trust signals/alerts.
  * Today, Atlan’s DQ checks execute in-warehouse (not at diverse upstream sources); for cross-system edge checks, customers often pair Atlan with open-source/partner tools and surface results in the catalog. Internal docs (access required).


Written by
[Emily Winks](https://www.linkedin.com/in/emily-winks/), Data Governance Expert 
18+ years in information architecture, data governance, and enterprise data management
## Bridge the context gap.Ship AI that works.
[Watch Context Studio Demo](https://atlan.com/live-demo-series-context-studio-demo-recording/?utm_source=seo&utm_medium=closing_cta_secondary&utm_campaign=seo-answer-first&utm_content=seo-af-open-source-data-quality-tools)
## What has AI changed about **your data team?**
Dec 3 · Virtual · 11 AM ET
With speakers from
Answered live on Dec 3
  * Do talk-to-data agents really work?
  * What has AI changed about the data catalog?
  * How are companies building agents that consistently give the right answers?
  * What are traces and how do I use them?
  * How do I build my AI context plan for 2027?
  * What's changing for data teams and tools with AI?




[Skip to main content](https://atlan.com/know/data-quality/top-tools/#main-content)
On this page Quick answer
##  Quick answer
Copy
Copy Markdown link [ View as Markdown ](https://atlan.com/know/data-quality/top-tools.md) [ Open in ChatGPT ](https://chatgpt.com/?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fknow%2Fdata-quality%2Ftop-tools.md) [ Open in Claude ](https://claude.ai/new?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fknow%2Fdata-quality%2Ftop-tools.md)
There are data quality tools spanning distinct categories: observability (Monte Carlo, Bigeye), testing frameworks (Great Expectations, Soda, dbt), cleansing (Alteryx, Trifacta), master data management (Ataccama ONE, Informatica MDM), and catalog-based quality enablers (Atlan). Only 26% of CDOs are confident their data supports AI-driven revenue. This guide gives you 11 options.
  * Observability for automated anomaly detection (Monte Carlo, Bigeye)
  * Testing frameworks for pipeline validation (Great Expectations, Soda, dbt)
  * Cleansing tools for data preparation (Alteryx, Trifacta)
  * MDM platforms for golden records (Ataccama ONE, Informatica MDM)
  * Data catalogs for contextualizing quality signals (Atlan)


Show 4 more
Is your data AI-ready?
[ Assess Context Maturity ](https://tools.atlan.com/tools/context-maturity-assessment/?utm_source=seo&utm_medium=quick_answer_cta&utm_campaign=seo-answer-first&utm_content=seo-af-know-data-quality-top-tools)
AI-ready data must be quality-assured. Quality is the difference between a great agent and a useless one. Choosing the right tool decides which agents you can trust. Many tools surface when you search for data quality tools; they share the same label but cater to different teams and solve distinct problems.  
| Tool  | Category  | Best For  | Key Strength  |  
| --- | --- | --- | --- |  
| **Monte Carlo**  | Observability  | Enterprise-grade anomaly detection  | ML-driven “unknown unknown” detection  |  
| **Bigeye**  | Observability  | Automated enterprise observability  | 100+ prebuilt monitors, AI resolutions  |  
| **Great Expectations**  | Testing  | Python-based pipeline validation  | Expressive test definitions + CI/CD integration  |  
| **Soda**  | Testing  | SQL-native quality checks  | Lightweight, broad connector support  |  
| **dbt**  | Testing  | Shift-left quality in transformation  | Built-in tests within the modeling layer  |  
| **Alteryx**  | Cleansing  | Visual data wrangling at scale  | Drag-and-drop + code-based hybrid  |  
| **Trifacta**  | Cleansing  | Cloud-native data preparation  | Google Cloud Dataprep integration  |  
| **Ataccama ONE**  | Master data management  | Unified quality + MDM + governance  | AI-powered matching and deduplication  |  
| **Informatica MDM**  | Master data management  | Multi-domain enterprise mastering  | Configurable match/merge rules  |  
| **Atlan**  | Active Data Governance + Quality Command Center  | Unifying quality signals across your entire data stack  | Aggregates quality scores from Monte Carlo, Great Expectations, Soda, and others into one actionable view  |  
| **Talend Data Quality**  | All-in-One  | Full-suite profiling + cleansing  | Integrated with the Talend ecosystem  |  
What a data engineer needs for pipeline validation is different from what a governance lead building a compliance program needs. If your team is preparing data for AI, the tool categories relevant to that goal matter too. The answer is usually more than one tool.  
| Category  | What It Does  | When You Need It  | Example Tools  |  
| --- | --- | --- | --- |  
| **Data Observability**  | Monitors pipeline health, detects anomalies automatically  | Proactive anomaly detection at scale across production data  | Monte Carlo, Bigeye  |  
| **Testing Frameworks**  | Validates data against defined expectations and rules  | Shift-left quality checks embedded in CI/CD pipelines  | Great Expectations, Soda, dbt  |  
| **Cleansing and Standardization**  | Transforms messy, inconsistent data into clean formats  | Format inconsistencies, duplicates, and standardization issues  | Alteryx, Trifacta  |  
| **Master Data Management**  | Creates a single trusted view of key business entities  | Golden records for customers, products, or locations  | Ataccama ONE, Informatica MDM  |  
| **Data Catalogs (Quality Enablers)**  | Connects quality signals to owners, consumers, and the business context  | Quality needs to be actionable and traceable, not just visible  | Atlan  |  
You’ll notice some overlap between categories. That’s expected.
## What are data quality tools?[](https://atlan.com/know/data-quality/top-tools/#what-are-data-quality-tools)
Poor data quality costs organizations an average of [$12.9 million per year](https://www.gartner.com/en/data-analytics/topics/data-quality). Data quality tools are specialized software that profile, monitor, cleanse, and validate your data across pipelines, warehouses, and lakes. Unlike general data management platforms, these tools focus on detecting duplicates, missing values, schema drift, and format inconsistencies before they corrupt downstream systems.
Every data team faces quality issues. These tools catch them before they cause damage. But many different capabilities get grouped under a single label. A Python testing framework like Great Expectations solves a different problem than a [master data management (MDM) tool](https://atlan.com/rds-master-data-management/). Understanding which category you need matters more than which vendor you pick. There are also [open-source data quality tools](https://atlan.com/open-source-data-quality-tools/) to consider.
## What makes a great data quality tool?[](https://atlan.com/know/data-quality/top-tools/#what-makes-a-great-data-quality-tool)
A great data quality tool scores high on six evaluation criteria: detection intelligence (finding issues before users report them), resolution speed (minutes, not days), stack integration (native connectors for Snowflake, Databricks, dbt), learning capability (reducing false alerts over time), scalability (handling billions of rows without performance degradation), and actionability (routing alerts to the right owner with full context).  
| Evaluation criterion  | What it measures  | What “good” looks like  | Why it matters  |  
| --- | --- | --- | --- |  
| **Detection intelligence**  | Whether the tool catches only known issues (rules) or also unknown ones (ML)  | Combines rule-based precision with ML-based anomaly detection  | Rule-only tools miss unexpected failures. ML-only tools generate noise. You need both.  |  
| **Resolution speed**  | How fast you go from alert to fix, including root cause analysis and owner routing  | Lineage-aware triage, automated routing to asset owners, impact analysis in one view  | Detection without resolution is just expensive monitoring. Speed here is where ROI lives.  |  
| **Stack integration**  | Native connectivity to your warehouses, orchestrators, transformation layers, and BI tools  | Out-of-the-box connectors for Snowflake, Databricks, BigQuery, Airflow, dbt, Tableau, Looker  | A tool that doesn’t plug into your existing stack creates silos instead of solving them.  |  
| **Learning capability**  | Whether detection baselines adapt over time or stay static  | Auto-adjusting thresholds based on historical patterns, plus feedback loops that suppress false positives  | Static thresholds break in dynamic environments. Seasonality, schema changes, and growth all shift what “normal” looks like.  |  
| **Scalability**  | Performance across 50 tables versus 50,000  | Consistent monitoring speed and accuracy as your data estate grows  | A tool that works in a pilot but degrades at enterprise scale becomes a liability, not an asset.  |  
| **Actionability**  | Whether alerts include enough context for someone to act on them  | Alerts route to the right owner with asset context, downstream impact, and lineage attached  | An alert without context on who owns the asset, what breaks downstream, or why it matters is just noise in a Slack channel.  |  
## How do the different categories of data quality tools work together?[](https://atlan.com/know/data-quality/top-tools/#how-do-the-different-categories-of-data-quality-tools-work-together)
Data quality tools fall into five categories that serve distinct functions in the quality lifecycle. Observability tools detect anomalies, testing tools validate expectations, cleansing tools fix errors, MDM tools master golden records, and catalogs contextualize quality signals across your stack. Most teams need tools from two to three categories working together to cover the full detect, validate, and fix workflow.
Consider these scenarios:
  * **dbt tests validate data** during the transformation process. Monte Carlo monitors production pipelines for anomalies that those tests didn’t anticipate. When either tool fires an alert, Atlan’s Data Quality Studio routes it to the right owner with full lineage context, showing exactly which dashboards or models are affected. The engineer resolves the issue, knowing what’s at stake.
  * **Great Expectations runs validation checks** in CI/CD before code merges. Soda runs scheduled checks against production tables. Alerts from both feeds are fed into a governance platform that tracks quality scores over time and ties them to compliance reporting.


The pattern across both scenarios is the same: detection tools need a connection to context tools. Without that connection, quality programs plateau. Teams spot problems but can’t prioritize or resolve them fast enough.
## Which data quality tools support AI workflows?[](https://atlan.com/know/data-quality/top-tools/#which-data-quality-tools-support-ai-workflows)
If your team is preparing data for AI or governing AI agents, three tools on this list are worth a closer look.
  * **Atlan** connects quality signals to AI workflows through its MCP Server. It bridges metadata directly to AI tools so agents can check governance context in real time. Its [AI Governance Studio](https://atlan.com/ai-governance/) handles model documentation, approval workflows, and compliance tracking. At Activate 2026, Atlan announced [Context Engineering Studio](https://atlan.com/activate/) and Agentic Data Stewards to generate and maintain enterprise context at scale.
  * **Monte Carlo** released Agent Observability in 2026. It unifies data and AI observability on one platform. Teams can trace issues from data inputs through to AI agent outputs. If your AI pipeline breaks, Monte Carlo shows you where.
  * **Ataccama ONE’s** AI-powered profiling and remediation handle quality for AI training data. The gap is in governance for unstructured data and agentic AI workflows, which newer platforms cover more deeply.


For teams building agentic AI systems, ask vendors directly: Does the tool enforce least-privilege access for an AI agent? Can it log every autonomous action? Can it constrain what an agent reads, writes, or acts on?
## What are the top use cases for data quality tools?[](https://atlan.com/know/data-quality/top-tools/#what-are-the-top-use-cases-for-data-quality-tools)
Data quality tools are specialized software that profile, monitor, cleanse, and validate data across pipelines, warehouses, and lakes. Each category serves a different type of team, maturity level, and use case.
[Gartner research lists](https://www.gartner.com/en/data-analytics/topics/data-quality) data analytics, AI and machine learning, data engineering, and D&A governance as the top use cases for data quality tools. However, different types of tools cater to specific types of teams, maturity levels, and use cases.
Depending on how organizations manage scale, complexity, and ownership across their data stacks, data quality tools fall into three clear categories.
**Data quality tool types and their use cases**  
| Data quality tool type  | What they include  | Use case  | Best for  | Examples  |  
| --- | --- | --- | --- | --- |  
| Enterprise data quality platforms  | End-to-end data quality embedded within broader data and analytics governance.  | Data & analytics governance, regulatory compliance, MDM, enterprise reporting, AI governance.  | Large enterprises, regulated industries.  | Atlan, Informatica, Talend, SAP, Collibra, Ataccama ONE  |  
| Cloud-native data quality and observability tools  | Modern, warehouse-native tools focused on automated monitoring and anomaly detection.  | Data engineering reliability, pipeline monitoring, analytics uptime, incident detection.  | Cloud-first, engineering-led teams.  | Monte Carlo, Anomalo, Metaplane  |  
| Open-source data quality tools  |  [Open-source frameworks](https://atlan.com/open-source-data-quality-tools/) are code-first tools for defining tests and assertions.  | Custom validation logic, embedded checks in data pipelines, early-stage quality programs.  | Engineering-first teams prioritizing flexibility.  | Great Expectations, Soda Core, Deequ  |  
## Best data quality tools in 2026[](https://atlan.com/know/data-quality/top-tools/#best-data-quality-tools-in-2026)
The best data quality tools in 2026 fall into five categories: observability (Monte Carlo, Bigeye), testing frameworks (Great Expectations, Soda, dbt), cleansing (Alteryx, Trifacta), master data management (Ataccama ONE, Informatica MDM), and catalog-based quality enablers (Atlan).
### 1. Atlan[](https://atlan.com/know/data-quality/top-tools/#1-atlan)
Atlan is an [active metadata platform](https://atlan.com/active-metadata-101/) that unifies data quality, governance, and discovery in a single control plane, using context signals to identify critical assets and automate quality checks.
Atlan’s [Data Quality Studio](https://atlan.com/data-quality-studio/) uses context based on lineage, ownership, usage, and consumption to identify business-critical assets. It automates rule generation and aligns teams around a shared definition of “good data.”
**Recognition:** Leader in the [2026 Gartner MQ for D&A Governance Platforms](https://atlan.com/gartner-magic-quadrant-data-governance-2026/) and the [2025 Gartner MQ for Metadata Management Solutions](https://atlan.com/gartner-magic-quadrant-metadata-management-solutions-2025/).
#### Key features:[](https://atlan.com/know/data-quality/top-tools/#key-features)
  * Metadata signals like ownership, [data products](https://atlan.com/know/what-is-a-data-product/), starred assets, and downstream impact.
  * Lineage to identify high-impact upstream assets.
  * No-code rule creation with business-friendly templates and AI-assisted rule suggestions.
  * Custom SQL rules for domain-specific validation logic.
  * [Quality signals](https://atlan.com/data-quality-metrics/) connected to assets, owners, and downstream usage for a full view of data health.
  * MCP Server that bridges Atlan’s metadata directly to AI tools, making quality and governance context available to AI agents in real time.
  * AI Governance Studio for managing AI lifecycle governance, including model documentation, approval workflows, and compliance tracking.
  * Context Engineering Studio and [Agentic Data Stewards](https://atlan.com/ai-data-steward/) for automatically generating and maintaining enterprise context at scale.


**Best suited for:** Enterprises running multi-platform data estates on Snowflake, Databricks, and BigQuery that need quality checks, governance, and AI readiness from one control plane.
**Pricing:**
  * Starting price: Custom pricing (enterprise)
  * Free trial: Yes, contact sales.
  * Free plan: No


### 2. Monte Carlo[](https://atlan.com/know/data-quality/top-tools/#2-monte-carlo)
Monte Carlo uses machine learning to detect data anomalies without requiring manual rule definitions. You don’t write rules for every table. The platform learns what “normal” looks like and alerts you when something shifts. This catches the unknowns that rule-based tools miss entirely.
Monte Carlo launched Observability Agents:
  * A Monitoring Agent that recommends quality rules
  * A Troubleshooting Agent that investigates root causes.


It also released Agent Observability, which unifies data and AI observability on a single platform. Teams can now trace issues from data inputs through to AI agent outputs.
Monte Carlo is named a Representative Vendor in the [2026 Gartner Market Guide for Data Observability Tools](https://www.montecarlodata.com/blog-what-2026-gartner-market-guide-for-data-observability-tools-means-for-your-data-and-ai-team-my-take/).
**Best for:** Enterprise teams that need full pipeline monitoring, incident management, and are extending observability into AI workloads.
#### Key features:[](https://atlan.com/know/data-quality/top-tools/#key-features-1)
  * ML-driven anomaly detection across freshness, volume, schema, and distribution
  * Unified data + AI observability for monitoring agent inputs and outputs
  * AI-powered monitoring and troubleshooting with root cause analysis
  * Field-level lineage for tracing disruptions back to originating jobs


#### Pros and cons:[](https://atlan.com/know/data-quality/top-tools/#pros-and-cons)  
| What users like about Monte Carlo:  | What users dislike about Monte Carlo:  |  
| --- | --- |  
| ML-powered monitors catch anomalies that are true positives in most cases. Field-level lineage cuts triage time.  | Default monitors can be noisy in high-volume environments. Tuning is essential to avoid alert fatigue. ([AWS Marketplace](https://aws.amazon.com/marketplace/reviews/reviews-list/prodview-hikicsfohm3gg))  |  
| Teams report detecting data issues within days of completing deployment.  | Alert configuration takes effort. Users report notification overload when default settings aren’t tuned. ([G2](https://www.g2.com/products/monte-carlo/reviews?qs=pros-and-cons))  |  
### 3. Bigeye[](https://atlan.com/know/data-quality/top-tools/#3-bigeye)
Bigeye focuses on column-level metrics and SLA-style monitoring for enterprise data pipelines. It offers 100+ prebuilt monitors and AI-powered resolution recommendations.
Bigeye’s approach leans toward structured, enterprise-grade observability. You set SLAs on your data. The platform monitors freshness, volume, and column-level metrics. When something violates a threshold, you get an alert with AI-driven resolution recommendations.
It emphasizes automation. Rather than building monitors manually, Bigeye’s prebuilt options cover common failure patterns. For teams seeking proactive monitoring across complex stacks without spending weeks on setup, Bigeye offers a fast path to coverage.
Bigeye is also named a Representative Vendor in the 2026 Gartner Market Guide for Data Observability Tools.
**Best for:** Large enterprises that need proactive, automated monitoring with SLA enforcement across complex stacks.
#### Key features:[](https://atlan.com/know/data-quality/top-tools/#key-features-2)
  * 100+ prebuilt monitors for freshness, volume, and column-level metrics
  * SLA-style monitoring and automated alerting
  * AI-driven resolution recommendations
  * Integrations with major warehouses and BI tools


#### Pros and cons:[](https://atlan.com/know/data-quality/top-tools/#pros-and-cons-1)  
| What users like about Bigeye:  | What users dislike about Bigeye:  |  
| --- | --- |  
| Core concepts are simple to understand while still offering advanced features.  | Limited features and integrations don’t fully align with every tech stack.  |  
| Catches major customer-impacting issues monthly that get fixed in hours instead of days.  | Workspace management can be clunky. Some setups report duplicate connections. ([G2](https://www.g2.com/products/bigeye/reviews/bigeye-review-9368278))  |  
### 4. Great Expectations (GX)[](https://atlan.com/know/data-quality/top-tools/#4-great-expectations-gx)
Great Expectations is a standard Python-based data testing framework. You define expectations about your data and validate them systematically.
You tell GX what your data should look like. A column should never be null. Values should fall within a range. Revenue should always be positive. GX validates those expectations and tells you when something breaks.
GX Cloud adds a managed layer with collaboration features. But the open-source core remains the primary driver of adoption.
**Best for:** Engineering-heavy teams that want Python-first test definitions embedded in CI/CD pipelines.
#### Key features:[](https://atlan.com/know/data-quality/top-tools/#key-features-3)
  * Supports Spark, Pandas, BigQuery, PostgreSQL, MySQL, and more as validation backends
  * Auto-generates human-readable Data Docs that serve as living quality reports
  * Custom expectation authoring for domain-specific validation logic beyond built-in rules
  * Checkpoint-based workflows that batch multiple validations into scheduled runs


#### Pros and cons:[](https://atlan.com/know/data-quality/top-tools/#pros-and-cons-2)  
| What users like about Great Expectations:  | What users dislike about Great Expectations:  |  
| --- | --- |  
| Open-source, free, and accessible to all organizations. The 200+ built-in expectations cover most common validation needs.  | Steep learning curve. Setup is complex for teams without strong Python skills.  |  
| Auto-generated Data Docs serve as living quality reports that stay in sync with tests.  | A large dependency list may cause conflicts. Maintaining similar test sets across environments means changing each one separately.  |  
### 5. Soda[](https://atlan.com/know/data-quality/top-tools/#5-soda)
Soda takes a SQL-native approach to data quality checks. SodaCL uses a declarative YAML syntax that reads like plain English. It integrates with CI/CD pipelines, dbt, Airflow, and Dagster.
Where Great Expectations is Python-first, Soda is SQL-first. You define checks in YAML. They’re human-readable even for team members who don’t write Python. The open-source engine, Soda Core, is free. Soda Cloud adds dashboards, anomaly detection, and alerting on top.
SodaGPT adds natural language check generation. You describe what you want to validate in plain English, and Soda converts it into a check.
**Best for:** Teams that want lightweight, developer-friendly quality checks with broad connector support and SQL-first simplicity.
#### Key features:[](https://atlan.com/know/data-quality/top-tools/#key-features-4)
  * Schema evolution tracking that alerts when upstream sources change column types or names
  * Anomaly detection in Soda Cloud for patterns that threshold-based checks miss
  * Built-in freshness and volume monitoring without writing custom SQL
  * Incident history and trend visualization for tracking quality over time


#### Pros and cons:[](https://atlan.com/know/data-quality/top-tools/#pros-and-cons-3)  
| What users like  | What users dislike  |  
| --- | --- |  
| Both technical and non-technical users can implement quality checks.  | It would be helpful if Soda added a description field to each check.  |  
| SodaCL integrates well with CI/CD pipelines, dbt, Airflow, and Dagster.  | Pricing may not suit smaller organizations. Customization options are limited for specific use cases.  |  
Source: [G2](https://www.g2.com/products/soda/reviews), [Sifflet](https://www.siffletdata.com/blog/soda-review)
### 6. dbt (built-in tests)[](https://atlan.com/know/data-quality/top-tools/#6-dbt-built-in-tests)
dbt embeds quality checks directly in the transformation layer. Built-in schema tests and custom data tests run as part of every dbt build. This is a form of “shift-left” quality.
Tests live alongside the models they validate. Built-in schema tests (not_null, unique, accepted_values, relationships) catch common issues. Custom data tests handle anything else. Every dbt build runs your tests automatically.
dbt tests only validate data within the transformation layer. To monitor your full data estate, including ingestion, BI, and AI pipelines, you need a complementary tool.
**Best for:** Teams already using dbt that want quality checks in the modeling layer without adding another tool.
#### Key features:[](https://atlan.com/know/data-quality/top-tools/#key-features-5)
  * Packages ecosystem (dbt_utils, dbt_expectations) extending test coverage beyond built-in options
  * Freshness checks on source tables using dbt source freshness command
  * Test severity levels (warn vs. error) for non-blocking quality gates in development
  * Macro-powered custom tests that reuse validation logic across multiple models


#### Pros and cons:[](https://atlan.com/know/data-quality/top-tools/#pros-and-cons-4)  
| What users like about dbt:  | What users dislike about dbt:  |  
| --- | --- |  
| Clean, developer-friendly SQL-first approach that encourages best practices like version control and testing.  | No data ingestion or real-time support. No built-in scheduler. You need Airflow, Prefect, or another orchestrator.  |  
| Excellent documentation and active community support, including a large Slack community.  | Limited Python support on some data platforms. No query cost estimation, which can lead to high compute bills.  |  
Source: [G2](https://www.g2.com/products/dbt/reviews)
### 7. Alteryx[](https://atlan.com/know/data-quality/top-tools/#7-alteryx)
Alteryx is a drag-and-drop tool for cleaning, combining, and organizing data. It works for both non-technical analysts and experienced data engineers. In March 2024, Clearlake Capital and Insight Partners took Alteryx private.
Alteryx isn’t just a quality tool. It’s an analytics automation platform. But its cleansing and preparation capabilities make it a strong fit for teams dealing with messy, inconsistent data that needs standardizing before analysis or reporting.
**Best for:** Teams that need visual data wrangling with code-based flexibility for cleansing, blending, and standardization at scale.
#### Key features:[](https://atlan.com/know/data-quality/top-tools/#key-features-6)
  * 60+ prebuilt tools for spatial, predictive, and statistical analytics within the same workflow
  * Scheduled workflow automation that runs cleansing jobs on a recurring basis without manual triggers
  * Alteryx Server for enterprise-scale sharing, governance, and workflow deployment
  * Community-built Analytics Gallery with hundreds of downloadable workflow templates


#### Pros and cons:[](https://atlan.com/know/data-quality/top-tools/#pros-and-cons-5)  
| What users like about Alteryx:  | What users dislike about Alteryx:  |  
| --- | --- |  
| Reduces the number of data quality issues reaching dashboards by automating pipelines that used to take days of manual work.  | In-memory processing can struggle with very large datasets, causing occasional crashes.  |  
| Transforms raw data into clean, blended datasets with accuracy that users say speaks for itself.  | Licensing costs are high. The total cost of ownership, including governance overhead, should be evaluated upfront.  |  
Source: [Gartner Peer Insights](https://www.gartner.com/reviews/product/alteryx-one-platform)
### 8. Trifacta (Google Cloud Dataprep)[](https://atlan.com/know/data-quality/top-tools/#8-trifacta-google-cloud-dataprep)
Trifacta, now part of Alteryx, powers Google Cloud Dataprep. It’s a cloud-native data preparation tool that uses ML to suggest transformations, identify quality issues, and standardize data for downstream analytics.
Trifacta was [acquired by Alteryx in 2022](https://www.alteryx.com/blog/trifacta-joins-the-alteryx-family) for $400 million. Google Cloud Dataprep by Trifacta continues to operate as a standalone product within GCP. It’s tightly integrated with BigQuery, Cloud Storage, and Dataflow.
The tool’s strength is its visual interface and ML-driven suggestions. It scans your data, identifies quality issues, and suggests transformation steps. Business analysts can prepare data without writing code.
**Best for:** GCP-native teams that need visual data preparation with ML-assisted cleansing and transformation.
#### Key features:[](https://atlan.com/know/data-quality/top-tools/#key-features-7)
  * Scheduled and automated data flows that operationalize recurring preparation pipelines
  * Exportable, reusable macros for maintaining consistency across departments and environments
  * Local settings for region-specific date, currency, and format inference
  * Consumption-based pricing that scales with actual data processing volume


#### Pros and cons:[](https://atlan.com/know/data-quality/top-tools/#pros-and-cons-6)  
| What users like  | What users dislike  |  
| --- | --- |  
| Powerful and collaborative, with an interface that makes data preparation accessible to anyone.  | Connection errors with some data sources. Limited flexibility for custom template changes.  |  
| Saves significant time in routine data processing work.  | Integration with other GCP tools can be inconsistent. Costs can add up with heavy consumption.  |  
Source: [Gartner Peer Insights](https://www.gartner.com/reviews/product/google-cloud-dataprep)
### 9. Ataccama ONE[](https://atlan.com/know/data-quality/top-tools/#9-ataccama-one)
Ataccama unifies data quality, MDM, and governance in a single platform. Its AI-powered matching and deduplication capabilities create golden records across customer, product, and location data. The integration between quality rules and governance workflows is tighter than that of most competitors.
The platform has a flexible, modular architecture that works across cloud and on-premise setups. Customer support is a common highlight. The main gaps are limited [AI governance](https://atlan.com/ai-governance-readiness-check/) for unstructured data and the lack of a built-in data product marketplace, which newer platforms now offer.
**Best for:** Organizations that need a unified data trust layer across quality, governance, and master data.
#### Key features:[](https://atlan.com/know/data-quality/top-tools/#key-features-8)
  * Prebuilt governance workflows for certification, approval, and issue escalation
  * Role-based access that scopes quality views and actions to specific teams or domains
  * API-first architecture supporting programmatic integration with CI/CD and orchestration tools


#### Pros and cons:[](https://atlan.com/know/data-quality/top-tools/#pros-and-cons-7)  
| What users like about Ataccama ONE:  | What users dislike about Ataccama ONE:  |  
| --- | --- |  
| Creating quality rules and reviewing results requires minimal configuration.  | Deployment can take a while despite the friendly interface. Non-standard data sources are tricky to integrate.  |  
| The support team gives honest assessments without upselling.  | Support is concentrated in Eastern Europe. Asia-Pacific customers report difficulty with urgent requests.  |  
Source: [Gartner Peer Insights](https://www.gartner.com/reviews/product/ataccama-one-dq)
### 10. Informatica MDM[](https://atlan.com/know/data-quality/top-tools/#10-informatica-mdm)
Informatica provides multi-domain master data management for enterprises that need a single, trusted view of key business entities.
Informatica is part of Salesforce: [the acquisition closed on November 18, 2025](https://www.salesforce.com/news/press-releases/2025/11/18/salesforce-completes-acquisition-of-informatica/). The product is being embedded into Salesforce’s ecosystem (Agentforce 360, Data 360) rather than staying within IDMC alone, and Informatica’s data catalog, integration, governance, quality, metadata management, and MDM services were brought to the Salesforce platform.
The hard problem is entity resolution: the same customer, product, or supplier appears in multiple systems under different names, formats, or identifiers. Configurable match-and-merge rules create golden records that downstream systems can trust.
**Best for:** Fortune 500 organizations with complex, multi-domain master data needs across customers, products, and suppliers.
#### Key features:[](https://atlan.com/know/data-quality/top-tools/#key-features-9)
  * Business-user-facing data stewardship dashboards for review and approval of merge candidates
  * Hierarchy management for modeling parent-child relationships across organizational entities
  * Real-time MDM capabilities for synchronizing golden records across operational systems
  * Broad scanner coverage across on-prem databases, cloud warehouses, and data lakes


#### Pros and cons:[](https://atlan.com/know/data-quality/top-tools/#pros-and-cons-8)  
| What users like about Informatica MDM:  | What users dislike about Informatica MDM:  |  
| --- | --- |  
| Catalogs on-prem SQL Server, Oracle, and S3-based data lakes without needing separate tools.  | IPU allocations burn faster than projected. The line between profiling costs and catalog scan costs isn’t clear.  |  
| CLAIRE flagged duplicate customer records across two datasets that had caused reconciliation headaches for months.  | Documentation is inconsistent. Error logs are hard to interpret. Getting business users onboarded takes hands-on workshops.  |  
Source: [Gartner Peer Insights](https://www.gartner.com/reviews/product/informatica-intelligent-data-management-cloud)
### 11. Talend Data Quality[](https://atlan.com/know/data-quality/top-tools/#11-talend-data-quality)
Talend today is a commercial, cloud-based data integration and data quality platform under Qlik, not an actively maintained open-source tool. Qlik Talend Cloud (including Talend Data Quality) combines data ingestion, transformation, and quality controls in one environment, with strong support for hybrid and multi-cloud architectures.
**Best for:** Teams that need full-suite profiling, cleansing, and standardization integrated with a data integration ecosystem.
#### Key features:[](https://atlan.com/know/data-quality/top-tools/#key-features-10)
  * Survivorship rules for choosing the best value when merging duplicate records
  * Address verification and geocoding for location data standardization
  * Extensive component library with prebuilt jobs for common quality patterns
  * Scheduled quality jobs that run profiling and cleansing on a recurring cadence


#### Pros and cons:[](https://atlan.com/know/data-quality/top-tools/#pros-and-cons-9)  
| What users like about Talend Data Quality:  | What users dislike about Talend Data Quality:  |  
| --- | --- |  
| Reduces development time from weeks to a day with an extensive component library.  | Frequent NullPointerExceptions and heap space issues cause inconsistent performance.  |  
| Strong data profiling and intuitive visualization of quality issues.  | No built-in AI capabilities or native reporting. Dashboards require a separate tool.  |  
Source: [PeerSpot](https://www.peerspot.com/products/talend-data-quality-pros-and-cons)
## How does a data catalog improve data quality?[](https://atlan.com/know/data-quality/top-tools/#how-does-a-data-catalog-improve-data-quality)
Data catalogs make quality alerts actionable by linking them to asset owners, lineage, and business impact. When an observability tool detects an anomaly or a testing tool flags a failure, the catalog connects that alert to the asset owner, downstream consumers, and business context. Without this connection, quality alerts go unresolved in Slack channels or engineer inboxes, and data issues persist unchecked.
Say Monte Carlo detects a freshness anomaly on a table. That alert alone doesn’t tell you who owns the table. It doesn’t tell you which downstream dashboards will break. And it doesn’t reveal whether the table feeds an AI model in production. A catalog or governance platform like Atlan fills in those blanks.
Without that connection, quality alerts pile up in Slack channels. Engineers investigate issues without knowing which ones matter most. Business users discover broken dashboards days after the upstream failure.
Detection tools find problems. Catalogs make those problems solvable. Organizations that combine both move from reactive firefighting to proactive quality management.
## How Atlan’s Data Quality Studio works[](https://atlan.com/know/data-quality/top-tools/#how-atlan-s-data-quality-studio-works)
Quality tools generate alerts. Without business context, those alerts lack prioritization. Teams don’t know which failed check matters most, who owns the affected asset, or which downstream dashboards will break. This context gap is why most quality programs stall at monitoring without reaching resolution.
[Atlan’s Data Quality Studio](https://atlan.com/data-quality-studio/) pulls quality checks from tools like Great Expectations, Soda, and Monte Carlo into a single business-context view. Failed checks map to specific tables, columns, models, and metrics with clear ownership. Quality signals propagate through lineage. When a source fails, downstream consumers get notified with impact context.
The result: issues route to the right owner with full context. Resolution time drops because engineers see the impact before they start investigating. Quality becomes a shared responsibility, not just an engineering concern.
## Frequently asked questions about best data quality tools[](https://atlan.com/know/data-quality/top-tools/#frequently-asked-questions-about-best-data-quality-tools)
### What are the main types of data quality tools?[](https://atlan.com/know/data-quality/top-tools/#what-are-the-main-types-of-data-quality-tools)
Data quality tools fall into five main categories: data observability (automated anomaly detection and monitoring), data testing (rule-based validation against defined expectations), data cleansing (error correction, standardization, and deduplication), master data management (golden record creation and entity resolution), and data catalogs (contextualizing quality signals with lineage, ownership, and business impact). Most teams combine two to three categories for full lifecycle coverage.
### Do I need a data quality tool for AI?[](https://atlan.com/know/data-quality/top-tools/#do-i-need-a-data-quality-tool-for-ai)
Yes. AI models amplify data quality issues because bad input produces unreliable output at scale. 43% of organizations cite data quality and readiness as the top obstacle to AI success, according to Informatica’s CDO Insights 2025 survey. You need automated profiling, validation, and monitoring to catch schema drift, missing values, and distribution shifts before they corrupt model training or inference.
### What is the difference between data quality and data observability?[](https://atlan.com/know/data-quality/top-tools/#what-is-the-difference-between-data-quality-and-data-observability)
Data quality is the broader discipline of ensuring that your data is accurate, complete, consistent, and timely throughout its lifecycle. Data observability is a specific practice within that discipline. It uses automated monitoring to detect anomalies, schema changes, volume shifts, and freshness issues across pipelines in real time. Think of observability as the detection layer and quality as the full lifecycle covering prevention, detection, and resolution.
### Which data quality tools are open source?[](https://atlan.com/know/data-quality/top-tools/#which-data-quality-tools-are-open-source)
Several widely adopted data quality tools are open source. Great Expectations handles rule-based testing and validation. Soda Core provides data monitoring with check-based syntax. Deequ (built by Amazon) runs quality checks on Apache Spark. Elementary layers observability into dbt workflows. OpenMetadata combines cataloging with quality scoring. Each tool covers a different part of the quality stack, and most require engineering effort to deploy and maintain.
### How much do data quality tools cost?[](https://atlan.com/know/data-quality/top-tools/#how-much-do-data-quality-tools-cost)
Data quality tool pricing varies widely by category, deployment model, and data volume. Open-source tools like Great Expectations and Soda Core are free to deploy but require internal engineering resources for setup and maintenance. Commercial platforms use usage-based or tiered licensing models. Your total cost depends on the number of data sources, volume of tables monitored, integration complexity, and level of vendor support you need.
### Can a data catalog replace a data quality tool?[](https://atlan.com/know/data-quality/top-tools/#can-a-data-catalog-replace-a-data-quality-tool)
No. A data catalog contextualizes quality signals by connecting alerts to owners, lineage, and business impact. However, it does not detect anomalies or validate rules on its own. You still need dedicated observability or testing tools to identify issues. The catalog makes those tools more effective by ensuring alerts reach the right people with the right context, turning detection into action rather than noise.
### What is the best data quality tool for Snowflake?[](https://atlan.com/know/data-quality/top-tools/#what-is-the-best-data-quality-tool-for-snowflake)
The best data quality tool for Snowflake depends on your approach. Monte Carlo and Anomalo offer native Snowflake integration for automated observability. Great Expectations and Soda Core support Snowflake for rule-based testing. Elementary works well if your team uses dbt with Snowflake. Evaluate based on whether you need automated anomaly detection, explicit validation rules, or both, and how deeply the tool integrates with your transformation layer.
### How do I choose between data quality tools?[](https://atlan.com/know/data-quality/top-tools/#how-do-i-choose-between-data-quality-tools)
Start by identifying your biggest quality gap: detection, validation, or remediation. Map your existing stack (warehouse, orchestrator, transformation layer) and check native integration support. Evaluate tools on six criteria: detection intelligence, resolution speed, stack integration, scalability, learning capability, and actionability. Run a proof of concept on your most critical data pipeline before committing to any vendor or open-source deployment.
### What is shift-left data quality?[](https://atlan.com/know/data-quality/top-tools/#what-is-shift-left-data-quality)
Shift-left data quality moves validation and testing upstream, closer to where data is created or ingested, rather than catching issues at the dashboard layer. You embed quality checks into ingestion pipelines, transformation logic, and CI/CD workflows using tools like dbt tests, data contracts, and pipeline validators. This approach catches issues earlier and reduces remediation costs significantly, following the 1-10-100 rule, where fixing issues at source costs a fraction of fixing them downstream.
### How many data quality tools does a typical organization need?[](https://atlan.com/know/data-quality/top-tools/#how-many-data-quality-tools-does-a-typical-organization-need)
Most organizations use two to three data quality tools covering different functions. A common combination includes one observability tool for automated anomaly detection, one testing tool for rule-based validation, and a data catalog to connect quality signals to business context and asset ownership. Larger enterprises with complex master data requirements or heavy cleansing needs add a fourth or fifth specialized tool to their stack.
## Which data quality tools does your stack need?[](https://atlan.com/know/data-quality/top-tools/#which-data-quality-tools-does-your-stack-need)
The data quality market in 2026 is not a single category. It’s five categories that intersect. Observability tools detect. Testing frameworks validate. Cleansing tools fix. MDM tools create golden records. Catalogs make it all actionable.
The organizations getting quality right are not buying the most tools. They pick the right categories for their maturity level and connect them so detection leads to resolution. Start with the category that matches your most urgent gap. Build from there.
Make sure the tools you choose actually talk to each other. Quality signals that never reach the right person at the right time are just noise.
## 7 Shifts Reshaping the Data Stack
Seven structural shifts transforming the modern data stack for an AI-first world — and what they mean for your team.
Written by
[Emily Winks](https://www.linkedin.com/in/emily-winks/), Data Governance Expert 
18+ years in information architecture, data governance, and enterprise data management
Published 28 Sep 2024, updated 21 Sep 2026
## Bridge the context gap.Ship AI that works.
[Watch Context Studio Demo](https://atlan.com/live-demo-series-context-studio-demo-recording/?utm_source=seo&utm_medium=closing_cta_secondary&utm_campaign=seo-answer-first&utm_content=seo-af-know-data-quality-top-tools)
## What has AI changed about **your data team?**
Dec 3 · Virtual · 11 AM ET
With speakers from
Answered live on Dec 3
  * Do talk-to-data agents really work?
  * What has AI changed about the data catalog?
  * How are companies building agents that consistently give the right answers?
  * What are traces and how do I use them?
  * How do I build my AI context plan for 2027?
  * What's changing for data teams and tools with AI?




[Skip to main content](https://atlan.com/dbt-data-quality/#main-content)
On this page Quick answer
##  Quick answer
Copy
Copy Markdown link [ View as Markdown ](https://atlan.com/dbt-data-quality.md) [ Open in ChatGPT ](https://chatgpt.com/?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fdbt-data-quality.md) [ Open in Claude ](https://claude.ai/new?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fdbt-data-quality.md)
dbt data quality relies on three native features: data tests that validate datasets post-materialization, unit tests that check SQL logic before transformation, and model contracts that enforce schema requirements. Atlan complements dbt with centralized data profiling, contract management, and integrations with tools like Anomalo and Monte Carlo.
  * Data tests with singular and generic assertions for dataset validation
  * Unit tests that validate SQL modeling logic using static mock inputs
  * Model contracts enforcing schema, data types, and key constraints
  * Atlan data profiling for continuous monitoring of missing values and uniqueness
  * Third-party integrations with Anomalo, Soda, and Monte Carlo for observability


Show 4 more
Is your data stack AI-ready?
[ Assess Context Maturity ](https://tools.atlan.com/tools/context-maturity-assessment/?utm_source=seo&utm_medium=quick_answer_cta&utm_campaign=seo-answer-first&utm_content=seo-af-dbt-data-quality)
AI-ready data must be quality-assured. Quality is the difference between a great agent and a useless one. dbt is where much of that quality gets enforced, since every transformation it runs can either protect or corrupt the data downstream systems rely on. dbt is a widely used data transformation tool that offers an optional orchestration layer in its cloud version, and because data movement and transformation can introduce defects, **dbt data quality** is crucial for extracting value from data. [  
Watch Context Engineering Studio Demo  
](https://atlan.com/live-demo-series-context-studio-demo-recording/)
Initially, dbt supported only data tests for validating entire datasets, which lacked flexibility for model-specific use cases. With the release of v1.8, dbt introduced a built-in unit testing framework, enabling users to conduct isolated, customizable tests at the model level.
This article examines how dbt’s data quality features, including unit testing, improve data reliability and trust. It also discusses how a control plane for data can further optimize your data quality management.
## dbt data quality: Native features[](https://atlan.com/dbt-data-quality/#dbt-data-quality-native-features)
Three broad categories allow you to manage **dbt data quality** natively, and these include:
  1. Data tests
  2. Unit tests
  3. Model contracts


Let’s explore the specifics of each category further.
### 1. Data tests: what it means in practice[](https://atlan.com/dbt-data-quality/#1-data-tests-what-it-means-in-practice)
Previously known simply as “tests” in dbt, data tests are commonly associated with the [dbt test command](https://docs.getdbt.com/reference/commands/test), which indicates whether a test has passed or failed through a command line response. These tests help validate your data by asserting specific conditions and checking if those assertions hold true.
> “ _dbt test quickly became a beloved command, allowing me to run our full suite of data quality tests in production each day. And these same tests would run in CI and development._ ” - [Doug Beatty, Senior Developer Experience Advocate, dbt Labs](https://docs.getdbt.com/blog/announcing-unit-testing#introducing-unit-testing-in-dbt)
For instance, an assertion might be to check whether a specific field in your dataset contains any null values. This ensures that critical fields, such as customer IDs or transaction dates, are not left empty, which could otherwise compromise downstream processes like reporting or analytics.
Data tests can be of two types:
  * **Singular** : Defined as SQL queries, singular data tests are one-off assertions used for a single purpose
  * **Generic** : Defined in special blocks in YAML files using [Jinja-based macros](https://docs.getdbt.com/docs/build/jinja-macros), generic tests are reusable. dbt comes with four generic tests out of the box: 
    * `unique`
    * `not_null`
    * `accepted_values`
    * `relationships`


You can [build more generic tests](https://docs.getdbt.com/best-practices/writing-custom-generic-tests) and save them to your test library.
### 2. Unit tests: what it means in practice[](https://atlan.com/dbt-data-quality/#2-unit-tests-what-it-means-in-practice)
A major limitation of data tests was that they could only be executed after fully materializing a model, which required significant computational resources for moving and transforming data—only to discover quality issues afterward.
dbt addressed this with **unit tests** , which validate SQL modeling logic using static mock inputs before data transformations occur. Similar to application programming unit tests, these checks ensure models function correctly in isolation, reducing resource usage and identifying issues early.
Unit tests streamline the development cycle, allowing data engineers to test business logic efficiently before integrating data.
[dbt recommends adding unit tests to a model](https://docs.getdbt.com/docs/build/unit-tests#when-to-add-a-unit-test-to-your-model) if:
  * Your SQL contains complex logic (Regex, date math, window functions, etc.)
  * You’re writing logic with a history of reported bugs
  * You must handle edge cases not yet seen in your data
  * You have to refactor transformation logic
  * You have models with high ‘criticality’ (public, contracted models, or those upstream of key exposures)


dbt also advises running these tests in development or lower CI (Continuous Integration) cycles to catch issues before deployment, avoiding their use in production environments.
> “ _Since the inputs of the unit tests are static, there’s no need to use additional compute cycles running them in production. Use them in development for a test-driven approach and CI to ensure changes don’t break them_.” - [dbt documentation](https://docs.getdbt.com/docs/build/unit-tests#when-to-add-a-unit-test-to-your-model)
### 3. Model contracts: what it means in practice[](https://atlan.com/dbt-data-quality/#3-model-contracts-what-it-means-in-practice)
Unit and data tests provide coverage before and after model materialization, respectively. **Model contracts** , on the other hand, address testing during model creation by defining [data contracts](https://atlan.com/data-contracts/) that must be met before downstream processing. These contracts enforce schema validation, column names, data types, precision checks, and constraints like primary and foreign keys.
**Also, read →** [dbt data contracts](https://atlan.com/dbt-data-contracts/)
When you define a model contract, dbt runs preflight checks to ensure the model adheres to the structure and requirements defined in the contract. However, some structural and constraint aspects depend on the data platform hosting your data, meaning dbt has [platform-specific limitations](https://docs.getdbt.com/docs/collaborate/govern/model-contracts#platform-constraint-support) on model contract definitions.
Here’s a handy table that summarizes and compares the three native dbt data quality options available.
An overview of unit tests, model contracts, and data tests in dbt - Source: [ dbt Blog. ](https://docs.getdbt.com/blog/announcing-unit-testing#unit-tests-vs-model-contracts-vs-data-tests)
While dbt is often the central transformation tool, in practice, business logic is frequently split across stored procedures, standalone SQL queries, and even the ingestion layer, requiring a seamless integration of contracts and tests across the stack.
A control plane for data can help in managing data quality for your broader data ecosystem that extends beyond dbt. That’s where Atlan comes in, with its native data quality features and [close integrations with dbt](https://atlan.com/partners/dbt/) as well as [other data quality tools](https://docs.atlan.com/faq/support-and-technical-help#is-atlan-compatible-with-data-quality-tools).
## Holistic data quality with dbt and Atlan[](https://atlan.com/dbt-data-quality/#holistic-data-quality-with-dbt-and-atlan)
Atlan integrates with [a wide range of tools](https://atlan.com/connectors/#all) to bring metadata into a unified control plane, enabling centralized management of data access, governance, lineage, and quality. [Atlan’s partnership with dbt](https://atlan.com/partners/dbt/) enhances this capability by making dbt-specific metadata—such as metrics, asset ownership, and lineage—accessible within Atlan, providing a 360° view for data teams.
In addition to cataloging and lineage, Atlan offers features focused on data quality, policy management, and contract enforcement:
  * [**Data contracts**](https://docs.atlan.com/product/capabilities/governance/contracts/how-tos/create-data-contracts): Define data contracts in YAML specs to validate agreements between producers and consumers of data. Using the contract metadata, you can enforce data quality rules as part of your workflows. Currently, data contracts are supported for tables, materialized views, views, and [output ports of data products in Atlan](https://docs.atlan.com/product/capabilities/data-products/concepts/what-are-data-products#h_01HGDV7EHS7HK7PPWBD9JBTECD).
  * [**Data profiling**](https://docs.atlan.com/product/capabilities/playbooks/how-tos/automate-data-profiling): Continuously profile existing data to monitor metrics like missing values, uniqueness, and length. Atlan allows you to create profiling playbooks that can check for metrics around missing, unique, minimum, maximum, and average length values, among other things. You can run these profiling playbooks on-demand or based on a schedule.
  * [**Data policy compliance**](https://docs.atlan.com/product/capabilities/governance/stewardship/how-tos/automate-policy-compliance): Define six types of policies in the Policy Center, including those for data quality, which ensure data accuracy, reliability, and consistency within your system.


While Atlan supports data profiling and natively integrates with dedicated tools like [Anomalo](https://docs.atlan.com/apps/connectors/observability/anomalo/how-tos/set-up-anomalo), [Soda](https://docs.atlan.com/apps/connectors/observability/soda/how-tos/set-up-soda), and [Monte Carlo](https://docs.atlan.com/apps/connectors/observability/monte-carlo/how-tos/set-up-monte-carlo), it does not currently ingest testing or data quality metadata directly from dbt. By combining cataloging, lineage, governance, and integrations with third-party tools, Atlan provides a comprehensive solution for managing data quality alongside metadata.
## Summing up[](https://atlan.com/dbt-data-quality/#summing-up)
This article introduced you to dbt’s native data quality features, which include data tests, unit tests, and model contracts.
It also introduced you to the concept of a singular control plane for data, not just for data access control and governance, but also for data quality. We explored how Atlan can be that singular control plane, especially with its integration capabilities for data quality tools and native data quality and profiling features. We also saw [how Atlan integrates closely with dbt](https://docs.atlan.com/apps/connectors/etl-tools/dbt/how-tos/set-up-dbt-cloud), which you can learn more about on [Atlan’s official blog](https://atlan.com/dbt-data-catalog/).
Written by
[Emily Winks](https://www.linkedin.com/in/emily-winks/), Data Governance Expert 
18+ years in information architecture, data governance, and enterprise data management
Published 4 Dec 2024, updated 5 Dec 2024
## Bridge the context gap.Ship AI that works.
[Watch Context Studio Demo](https://atlan.com/live-demo-series-context-studio-demo-recording/?utm_source=seo&utm_medium=closing_cta_secondary&utm_campaign=seo-answer-first&utm_content=seo-af-dbt-data-quality)


[Skip to main content](https://docs.getdbt.com/docs/build/data-tests#__docusaurus_skipToContent_fallback)
[Relive the best of dbt Summit! Get access to the keynotes and breakout sessions from dbt Summit 2026. See the latest product innovations from dbt, and hear how data teams are leveling up for the agentic era.](https://www.getdbt.com/dbt-summit/registration/online)
Copy page
Copy page
Copy page as Markdown for LLMs
[ View as Markdown View this page as plain Markdown ](https://docs.getdbt.com/docs/build/data-tests.md)[ Open in ChatGPT Ask questions about this page ](https://chatgpt.com/?hints=search&prompt=Read+from+https%3A%2F%2Fdocs.getdbt.com%2Fdocs%2Fbuild%2Fdata-tests.md+so+I+can+ask+questions+about+it.)[ Open in Claude Ask questions about this page ](https://claude.ai/new?q=Read+from+https%3A%2F%2Fdocs.getdbt.com%2Fdocs%2Fbuild%2Fdata-tests.md+so+I+can+ask+questions+about+it.)[ Open in Perplexity Ask questions about this page ](https://www.perplexity.ai/search/new?q=Read+from+https%3A%2F%2Fdocs.getdbt.com%2Fdocs%2Fbuild%2Fdata-tests.md+so+I+can+ask+questions+about+it.)
On this page
Tip
Use [dbt Wizard](https://docs.getdbt.com/docs/platform/wizard-overview) to generate data tests in the dbt platform or locally in the CLI.
## Related reference docs[​](https://docs.getdbt.com/docs/build/data-tests#related-reference-docs "Direct link to Related reference docs")
  * [Data test properties](https://docs.getdbt.com/reference/resource-properties/data-tests)
  * [Data test configurations](https://docs.getdbt.com/reference/data-test-configs)
  * [Test selection examples](https://docs.getdbt.com/reference/node-selection/test-selection-examples)


important
Tests are now called data tests to disambiguate from [unit tests](https://docs.getdbt.com/docs/build/unit-tests). The YAML key `tests:` is still supported as an alias for `data_tests:`. Refer to [New `data_tests:` syntax](https://docs.getdbt.com/docs/build/data-tests#new-data_tests-syntax) for more information.
## Overview[​](https://docs.getdbt.com/docs/build/data-tests#overview "Direct link to Overview")
Data tests are assertions you make about your models and other resources in your dbt project (for example, sources, seeds, and snapshots). When you run `dbt test`, dbt will tell you if each test in your project passes or fails.
You can use data tests to improve the integrity of the SQL in each model by making assertions about the results generated. Out of the box, you can test whether a specified column in a model only contains non-null values, unique values, or values that have a corresponding value in another model (for example, a `customer_id` for an `order` corresponds to an `id` in the `customers` model), and values from a specified list. You can extend data tests to suit business logic specific to your organization – any assertion that you can make about your model in the form of a select query can be turned into a data test.
Data tests return a set of failing records. Generic data tests (also known as schema tests) are defined using `test` blocks.
Like almost everything in dbt, data tests are SQL queries. In particular, they are `select` statements that seek to grab "failing" records, ones that disprove your assertion. If you assert that a column is unique in a model, the test query selects for duplicates; if you assert that a column is never null, the test seeks nulls. If the data test returns zero failing rows, it passes, and your assertion has been validated.
There are two ways of defining data tests in dbt:
  * A **singular** data test, in its simplest form, is when you write a SQL query that returns failing rows, you can save that query in a `.sql` file within your [test directory](https://docs.getdbt.com/reference/project-configs/test-paths). It's now a data test, and it will be executed by the `dbt test` command.
  * A **generic** data test is a parameterized query that accepts arguments. The test query is defined in a special `test` block (like a [macro](https://docs.getdbt.com/docs/build/jinja-macros)). Once defined, you can reference the generic test by name throughout your `.yml` files—define it on models, columns, sources, snapshots, and seeds. dbt ships with four generic data tests built in, and we think you should use them!


Defining data tests is a great way to confirm that your outputs and inputs are as expected, and helps prevent regressions when your code changes. Because you can use them over and over again, making similar assertions with minor variations, generic data tests tend to be much more common—they should make up the bulk of your dbt data testing suite. That said, both ways of defining data tests have their time and place.
Creating your first data tests
If you're new to dbt, we recommend that you check out our [online dbt Fundamentals course](https://learn.getdbt.com/learn/course/dbt-fundamentals/data-tests-30min/building-tests?page=1) or [quickstart guide](https://docs.getdbt.com/guides) to build your first dbt project with models and tests.
## Singular data tests[​](https://docs.getdbt.com/docs/build/data-tests#singular-data-tests "Direct link to Singular data tests")
The simplest way to define a data test is by writing the exact SQL that will return failing records. We call these "singular" data tests, because they're one-off assertions usable for a single purpose.
These tests are defined in `.sql` files, typically in your `tests` directory (as defined by your `test-paths` config). **Note:** The `tests/` directory (`test-paths`) is reserved for singular and generic data tests (SQL). Unit test YAML definitions must live under your project’s `model-paths` (for example, in the `models/` directory), not in `tests/`. You can use Jinja (including `ref` and `source`) in the test definition, just like you can when creating models. Each `.sql` file contains one `select` statement, and it defines one data test:
tests/assert_total_payment_amount_is_positive.sql

```
-- Refunds have a negative amount, so the total amount should always be >= 0.-- Therefore return records where total_amount < 0 to make the test fail.    order_id,sum(amount)as total_amountfrom {{ ref('fct_payments') }}groupby1having total_amount 0
```

Report incorrect code
The test name is the file name: `assert_total_payment_amount_is_positive`.
Note:
  * Omit semicolons (;) at the end of the SQL statement in your singular test files, as they can cause your data test to fail.
  * Singular data tests placed in the tests directory are automatically executed when running `dbt test`. Don't reference singular tests in `model_name.yml`, as they are not treated as generic tests or macros, and doing so will result in an error.


To add a description to a singular data test in your project, add a `.yml` file to your `tests` directory, for example, `tests/schema.yml` with the following content:
tests/schema.yml

```
data_tests:-name: assert_total_payment_amount_is_positivedescription:      Refunds have a negative amount, so the total amount should always be >= 0.      Therefore return records where total amount < 0 to make the test fail.
```

Report incorrect code
Singular data tests are so easy that you may find yourself writing the same basic structure repeatedly, only changing the name of a column or model. By that point, the test isn't so singular! In that case, we recommend generic data tests.
## Generic data tests[​](https://docs.getdbt.com/docs/build/data-tests#generic-data-tests "Direct link to Generic data tests")
Certain data tests are generic: they can be reused over and over again. A generic data test is defined in a `test` block, which contains a parameterized query and accepts arguments. It might look like:

```
{% test not_null(model, column_name)%}select*from {{ model }}where {{ column_name }} isnull{% endtest %}
```

Report incorrect code
You'll notice that there are two arguments, `model` and `column_name`, which are then templated into the query. This is what makes the data test "generic": it can be defined on as many columns as you like, across as many models as you like, and dbt will pass the values of `model` and `column_name` accordingly. Once that generic test has been defined, it can be added as a _property_ on any existing model (or source, seed, or snapshot). These properties are added in `.yml` files in the same directory as your resource.
info
If this is your first time working with adding properties to a resource, check out the docs on [declaring properties](https://docs.getdbt.com/reference/configs-and-properties).
Out of the box, dbt ships with four generic data tests already defined: `unique`, `not_null`, `accepted_values`, and `relationships`. Here's a full example using those tests on an `orders` model:

```
models:-name: orderscolumns:-name: order_iddata_tests:- unique- not_null-name: statusdata_tests:-accepted_values:arguments:# available in v1.10.5 and higher. Older versions can set the <argument_name> as the top-level property.values:['placed','shipped','completed','returned']-name: customer_iddata_tests:-relationships:arguments:to: ref('customers')field: id
```

Report incorrect code
In plain English, these data tests translate to:
  * `unique`: the `order_id` column in the `orders` model should be unique
  * `not_null`: the `order_id` column in the `orders` model should not contain null values
  * `accepted_values`: the `status` column in the `orders` model should be one of `'placed'`, `'shipped'`, `'completed'`, or `'returned'`
  * `relationships`: each `customer_id` in the `orders` model exists as an `id` in the `customers` table (also known as referential integrity)


Behind the scenes, dbt constructs a `select` query for each data test, using the parameterized query from the generic test block. These queries return the rows where your assertion is _not_ true; if the test returns zero rows, your assertion passes.
You can find more information about these data tests, and additional configurations (including [`severity`](https://docs.getdbt.com/reference/resource-configs/severity) and [`tags`](https://docs.getdbt.com/reference/resource-configs/tags)) in the [reference section](https://docs.getdbt.com/reference/resource-properties/data-tests). You can also add descriptions to the Jinja macro that provides the core logic of a generic data test. Refer to the [Add description to generic data test logic](https://docs.getdbt.com/best-practices/writing-custom-generic-tests#add-description-to-generic-data-test-logic) for more information.
### More generic data tests[​](https://docs.getdbt.com/docs/build/data-tests#more-generic-data-tests "Direct link to More generic data tests")
Those four tests are enough to get you started. You'll quickly find you want to use a wider variety of data tests — a good thing! You can also install generic data tests from a package, or write your own, to use (and reuse) across your dbt project. Check out the [guide on custom generic data tests](https://docs.getdbt.com/best-practices/writing-custom-generic-tests) for more information.
info
There are generic data tests defined in some open-source packages, such as [dbt-utils](https://hub.getdbt.com/dbt-labs/dbt_utils/latest/) and [dbt-expectations](https://hub.getdbt.com/calogica/dbt_expectations/latest/) — skip ahead to the docs on [packages](https://docs.getdbt.com/docs/build/packages) to learn more!
### Example[​](https://docs.getdbt.com/docs/build/data-tests#example "Direct link to Example")
To add a generic (or "schema") data test to your project:
  1. Add a `.yml` file to your `models` directory, for example, `models/schema.yml`, with the following content (you may need to adjust the `name:` values for an existing model)


models/schema.yml

```
models:-name: orderscolumns:-name: order_iddata_tests:- unique- not_null
```

Report incorrect code
  1. Run the [`dbt test` command](https://docs.getdbt.com/reference/commands/test):



```
$ dbt testFound 3 models, 2 tests, 0 snapshots, 0 analyses, 130 macros, 0 operations, 0 seed files, 0 sources17:31:05 | Concurrency: 1 threads (target='learn')17:31:05 |17:31:05 | 1 of 2 START test not_null_order_order_id..................... [RUN]17:31:06 | 1 of 2 PASS not_null_order_order_id........................... [PASS in 0.99s]17:31:06 | 2 of 2 START test unique_order_order_id....................... [RUN]17:31:07 | 2 of 2 PASS unique_order_order_id............................. [PASS in 0.79s]17:31:07 |17:31:07 | Finished running 2 tests in 7.17s.Completed successfullyDone. PASS=2 WARN=0 ERROR=0 SKIP=0 TOTAL=2
```

Report incorrect code
  1. Check out the SQL dbt is running by either: 
     * **dbt :** checking the Details tab.
     * **dbt v1 :** checking the `target/compiled` directory


**Unique test**
  * Compiled SQL
  * Templated SQL



```
select*        order_idfrom analytics.orderswhere order_id isnotnullgroupby order_idhavingcount(*)1) validation_errors
```

Report incorrect code

```
select*        {{ column_name }}from {{ model }}where {{ column_name }} isnotnullgroupby {{ column_name }}havingcount(*)1) validation_errors
```

Report incorrect code
**Not null test**
  * Compiled SQL
  * Templated SQL



```
select*from analytics.orderswhere order_id isnull
```

Report incorrect code

```
select*from {{ model }}where {{ column_name }} isnull
```

Report incorrect code
## Running only data tests[​](https://docs.getdbt.com/docs/build/data-tests#running-only-data-tests "Direct link to Running only data tests")
To run data tests while excluding unit tests, use the `test_type` selector — this works across all engines (dbt v1 and dbt v2):

```
dbt test--select"test_type:data"
```

Report incorrect code
In dbt (v1.9+), you can also use `dbt test --resource-type test`. For more options, refer to [test selection examples](https://docs.getdbt.com/reference/node-selection/test-selection-examples).
## Batch your data tests[​](https://docs.getdbt.com/docs/build/data-tests#batch-your-data-tests "Direct link to Batch your data tests")
In dbt v2, you can reduce the number of queries dbt issues for tests by enabling [batch tests](https://docs.getdbt.com/reference/global-configs/batch-tests). Batching groups `unique` and `not_null` tests that are attached to the same model into one query per test type, and each test still reports its own pass or fail result.
## Storing data test failures[​](https://docs.getdbt.com/docs/build/data-tests#storing-data-test-failures "Direct link to Storing data test failures")
Normally, a data test query will calculate failures as part of its execution. If you set the optional `--store-failures` flag, the [`store_failures`](https://docs.getdbt.com/reference/resource-configs/store_failures), or the [`store_failures_as`](https://docs.getdbt.com/reference/resource-configs/store_failures_as) configs, dbt will first save the results of a test query to a table in the database, and then query that table to calculate the number of failures.
This workflow allows you to query and examine failing records much more quickly in development:
Store test failures in the database for faster development-time debugging.
Note that, if you choose to store data test failures:
  * Test result tables are created in a schema suffixed or named `dbt_test__audit`, by default. It is possible to change this value by setting a `schema` config. (For more details on schema naming, see [using custom schemas](https://docs.getdbt.com/docs/build/custom-schemas).)
  * A test's results will always **replace** previous failures for the same test.


## New `data_tests:` syntax[​](https://docs.getdbt.com/docs/build/data-tests#new-data_tests-syntax "Direct link to new-data_tests-syntax")
Data tests were historically called "tests" in dbt as the only form of testing available. With the introduction of unit tests, the key was renamed from `tests:` to `data_tests:`.
dbt still supports `tests:` in your YAML configuration files for backward-compatibility purposes, and you might see it used throughout our documentation. However, you can't have a `tests` and a `data_tests` key associated with the same resource (for example, a single model) at the same time.
models/schema.yml

```
models:-name: orderscolumns:-name: order_iddata_tests:- unique- not_null
```

Report incorrect code
dbt_project.yml

```
data_tests:+store_failures:true
```

Report incorrect code
## Tests with and without `arguments`[​](https://docs.getdbt.com/docs/build/data-tests#tests-with-and-without-arguments "Direct link to tests-with-and-without-arguments")
Some generic data tests need only the test name. Others need extra inputs, which you nest under an `arguments` property (available in v1.10.5 and higher). In v2, nesting test inputs under `arguments` is required. You will get a validation error if you set test inputs as top-level properties next to the test name.
### Without `arguments`[​](https://docs.getdbt.com/docs/build/data-tests#without-arguments "Direct link to without-arguments")
Tests like `unique` and `not_null` don't need extra inputs. For example, `unique` asserts that a column has no duplicate values, and `not_null` asserts that a column has no nulls. dbt already knows the model and column from the YAML context, so you can list the test by name:
models/schema.yml

```
models:-name: orderscolumns:-name: order_iddata_tests:- unique- not_null
```

Report incorrect code
### With `arguments`[​](https://docs.getdbt.com/docs/build/data-tests#with-arguments "Direct link to with-arguments")
Tests like `accepted_values` and `relationships` need extra inputs for the test macro. For example, `accepted_values` asserts that a column's values are in a supplied list, and `relationships` asserts that each value exists in another model (referential integrity). Nest those inputs under `arguments:`:
models/schema.yml

```
models:-name: orderscolumns:-name: statusdata_tests:-accepted_values:arguments:# available in v1.10.5 and higher. values:['placed','shipped','completed','returned']-name: customer_iddata_tests:-relationships:arguments:to: ref('customers')field: id
```

Report incorrect code
Use `arguments:` for inputs to the test macro (for example, `values`, `to`, and `field`). Use [`config`](https://docs.getdbt.com/reference/data-test-configs) for framework options such as `severity`, `where`, and `store_failures`.
If you previously set test inputs as top-level properties next to the test name, nest them under `arguments:` instead. For details, refer to [`require_generic_test_arguments_property`](https://docs.getdbt.com/reference/global-configs/behavior-flags/require_generic_test_arguments_property) and [MissingArgumentsPropertyInGenericTestDeprecation](https://docs.getdbt.com/reference/deprecations#missingargumentspropertyingenerictestdeprecation).
## Add context to failing rows[​](https://docs.getdbt.com/docs/build/data-tests#add-context-to-failing-rows "Direct link to Add context to failing rows")
Data tests return one row for each failure. The columns in your test's SQL select statement are the columns you see when you debug failures, including when you [store test failures](https://docs.getdbt.com/docs/build/data-tests#storing-data-test-failures).
Built-in tests often return only the failing value. To include more context per failing row, write a [singular data test](https://docs.getdbt.com/docs/build/data-tests#singular-data-tests) (or a [custom generic data test](https://docs.getdbt.com/best-practices/writing-custom-generic-tests)) that selects the extra columns you want. Building on the `accepted_values` test above, here's a singular test that also captures `customer_id` for context.
tests/assert_unexpected_order_status.sql

```
select    order_id,status,    customer_idfrom {{ ref('orders') }}wherestatusnotin('placed','shipped','completed','returned')
```

Report incorrect code
When you run `dbt test --store-failures` (or set the [`store_failures`](https://docs.getdbt.com/reference/resource-configs/store_failures) config), dbt saves those rows so you can query them and inspect every selected column.
## FAQs[​](https://docs.getdbt.com/docs/build/data-tests#faqs "Direct link to FAQs")
What data tests are available for me to use in dbt?
Out of the box, dbt ships with the following data tests:
  * `unique`
  * `not_null`
  * `accepted_values`
  * `relationships` (for example, referential integrity)


You can also write your own [custom generic tests](https://docs.getdbt.com/docs/build/data-tests#generic-data-tests).
Some additional generic tests have been open-sourced in the [dbt-utils package](https://github.com/dbt-labs/dbt-utils#generic-tests). Check out the docs on [packages](https://docs.getdbt.com/docs/build/packages) to learn how to make these tests available in your project.
How do I test one model at a time?
Running tests on one model looks very similar to running a model: use the `--select` flag (or `-s` flag), followed by the name of the model:

```
dbt test--select customers
```

Report incorrect code
Check out the [model selection syntax documentation](https://docs.getdbt.com/reference/node-selection/syntax) for full syntax, and [test selection examples](https://docs.getdbt.com/reference/node-selection/test-selection-examples) in particular.
One of my tests failed, how can I debug it?
To debug a failing test, find the SQL that dbt ran by:
  * dbt:
    * Within the test output, click on the failed test, and then select "Details".
  * dbt v1:
    * Open the file path returned as part of the error message.
    * Navigate to the `target/compiled/schema_tests` directory for all compiled test queries.


Copy the SQL into a query editor (in dbt, you can paste it into a new `Statement`), and run the query to find the records that failed.
What data tests should I add to my project?
We recommend that every model has a data test on a primary key, that is, a column that is `unique` and `not_null`.
We also recommend that you test any assumptions on your source data. For example, if you believe that your payments can only be one of three payment methods, you should test that assumption regularly — a new payment method may introduce logic errors in your SQL.
In advanced dbt projects, we recommend using [sources](https://docs.getdbt.com/docs/build/sources) and running these source data-integrity tests against the sources rather than models.
When should I run my data tests?
You should run your data tests whenever you are writing new code (to ensure you haven't broken any existing models by changing SQL), and whenever you run your transformations in production (to ensure that your assumptions about your source data are still valid).
Can I store my data tests in a directory other than the `tests` directory in my project?
By default, dbt expects your singular data test files to be located in the `tests` subdirectory of your project, and generic data test definitions to be located in `tests/generic` or `macros`.
To change this, update the [test-paths](https://docs.getdbt.com/reference/project-configs/test-paths) configuration in your `dbt_project.yml` file, like so:
dbt_project.yml

```
test-paths:["my_cool_tests"]
```

Report incorrect code
Then, you can define generic data tests in `my_cool_tests/generic/`, and singular data tests everywhere else in `my_cool_tests/`.
How do I run data tests on just my sources?
To run data tests on all sources, use the following command:

```
  dbt test--select"source:*"
```

Report incorrect code
(You can also use the `-s` shorthand here instead of `--select`)
To run data tests on one source (and all of its tables):

```
$ dbt test--select source:jaffle_shop
```

Report incorrect code
And, to run data tests on one source table only:

```
$ dbt test--select source:jaffle_shop.orders
```

Report incorrect code
Can I set test failure thresholds?
You can use the `error_if` and `warn_if` configs to set custom failure thresholds in your tests. For more details, see [reference](https://docs.getdbt.com/reference/resource-configs/severity) for more information.
You can also try the following solutions:
  * Setting the [severity](https://docs.getdbt.com/reference/resource-configs/severity) to `warn` or `error`
  * Writing a [custom generic test](https://docs.getdbt.com/best-practices/writing-custom-generic-tests) that accepts a threshold argument ([example](https://discourse.getdbt.com/t/creating-an-error-threshold-for-schema-tests/966))


Can I test the uniqueness of two columns?
Yes, there's a few different options for testing the uniqueness of two columns.
Consider an orders table that contains records from multiple countries, and the combination of ID and country code is unique:  
| order_id  | country_code  |  
| --- | --- |  
| 1  | AU  |  
| 2  | AU  |  
| ...  | ...  |  
| 1  | US  |  
| 2  | US  |  
| ...  | ...  |  
Here are some approaches:
#### 1. Create a unique key in the model and test that[​](https://docs.getdbt.com/docs/build/data-tests#1-create-a-unique-key-in-the-model-and-test-that "Direct link to 1. Create a unique key in the model and test that")
models/orders.sql

```
  country_code ||'-'|| order_id as surrogate_key,
```

Report incorrect code
models/orders.yml

```
models:-name: orderscolumns:-name: surrogate_keydata_tests:- unique
```

Report incorrect code
#### 2. Test an expression[​](https://docs.getdbt.com/docs/build/data-tests#2-test-an-expression "Direct link to 2. Test an expression")
models/orders.yml

```
models:-name: ordersdata_tests:-unique:arguments:# available in v1.10.5 and higher. Older versions can set the <argument_name> as the top-level property.column_name:"(country_code || '-' || order_id)"
```

Report incorrect code
#### 3. Use the `dbt_utils.unique_combination_of_columns` test[​](https://docs.getdbt.com/docs/build/data-tests#3-use-the-dbt_utilsunique_combination_of_columns-test "Direct link to 3-use-the-dbt_utilsunique_combination_of_columns-test")
This is especially useful for large datasets since it is more performant. Check out the docs on [packages](https://docs.getdbt.com/docs/build/packages) for more information.
models/orders.yml

```
models:-name: ordersdata_tests:-dbt_utils.unique_combination_of_columns:arguments:# available in v1.10.5 and higher. Older versions can set the <argument_name> as the top-level property.combination_of_columns:- country_code- order_id
```

Report incorrect code
## Was this page helpful?
[Privacy policy](https://www.getdbt.com/cloud/privacy-policy)[Create a GitHub issue](https://github.com/dbt-labs/docs.getdbt.com/issues)
This site is protected by reCAPTCHA and the Google [Privacy Policy](https://policies.google.com/privacy) and [Terms of Service](https://policies.google.com/terms) apply.
100
## Fivetran's Use of Cookies
By clicking "Accept All Cookies", you consent to the storage of cookies on your device for improved site navigation, analyzing site usage, and supporting our marketing efforts. [Refer to our Privacy Notice section on "Cookies and similar tracking technology" for more details.](https://www.fivetran.com/legal/privacy)
Accept All Cookies
Personalize My Choices
## Privacy Preference Center
Opt-Out Request Honored
## Privacy Preference Center
  * ### Your Privacy
  * ### Required Cookies
  * ### Functional Cookies
  * ### Advertising Cookies
  * ### Performance Cookies


#### Your Privacy
When you visit any website, it may store or retrieve information on your browser, mostly in the form of cookies. This information might be about you, your preferences, or your device, and is mostly used to make the site work as you expect. The information does not usually identify you directly, but it can give you a more personalized web experience. Because we respect your right to privacy, you can choose not to allow some types of cookies. Click on the different category headings to learn more and change our default settings. Blocking some types of cookies may impact your experience of the site and the services we are able to offer.
_This User ID will be used as a unique identifier while storing and accessing your preferences for future._
**User ID:** 75684f9c-91e8-4e0e-9f76-4d3d8524773a
#### Required Cookies
Always Active
These cookies are necessary for the website to function and cannot be switched off in our systems. They are usually only set in response to actions made by you which amount to a request for services, such as setting your privacy preferences, logging in or filling in forms. You can set your browser to block or alert you about these cookies, but some parts of the site will not then work. These cookies do not store any personally identifiable information.
#### Functional Cookies
Functional Cookies Inactive
These cookies enable the website to provide enhanced functionality and personalisation. They may be set by us or by third party providers whose services we have added to our pages. If you do not allow these cookies then some or all of these services may not function properly.
#### Advertising Cookies
Advertising Cookies Inactive
These cookies may be set through our site by our advertising partners. They may be used by those companies to build a profile of your interests and show you relevant adverts on other sites. They do not store directly personal information, but are based on uniquely identifying your browser and internet device. If you do not allow these cookies, you will experience less targeted advertising.
#### Performance Cookies
Performance Cookies Inactive
These cookies allow us to count visits and traffic sources so we can measure and improve the performance of our site. They help us to know which pages are the most and least popular and see how visitors move around the site. All information these cookies collect is aggregated and therefore anonymous. If you do not allow these cookies we will not know when you have visited our site, and will not be able to monitor its performance.
Back Button
### Cookie List
Filter Button
Consent Leg.Interest
checkbox label label
checkbox label label
checkbox label label
Clear
  * checkbox label label


Apply Cancel
Confirm My Choices
Reject All Allow All


[Skip to main content](https://docs.greatexpectations.io/docs/core/introduction/gx_overview/#__docusaurus_skipToContent_fallback)
Version: 1.25.0
On this page
This overview is for new users of GX Core and those looking for an improved understanding of GX Core components and primary workflows. It is an ideal place to start before exploring more advanced topics found in the GX Core documentation.
## GX Core components and workflows[​](https://docs.greatexpectations.io/docs/core/introduction/gx_overview/#gx-core-components-and-workflows "Direct link to GX Core components and workflows")
**Great Expectations (GX)** is a framework for describing data using expressive tests and then validating that the data meets test criteria. **GX Core** is a Python library that provides a programmatic interface to building and running data validation workflows using GX.
GX Core is versatile and supports a variety of workflows. It can be used for interactive, exploratory data validation as well as data validation within production deployments.
**GX components** are Python classes that represent your data and data validation entities.
**GX workflows** are programmatically defined data validation processes. GX workflows are built using GX components.
## The pattern of a GX workflow[​](https://docs.greatexpectations.io/docs/core/introduction/gx_overview/#the-pattern-of-a-gx-workflow "Direct link to The pattern of a GX workflow")
All GX workflows share a common pattern:
  1. Set up a GX environment
  2. Connect to data
  3. Define Expectations
  4. Run Validations


At each workflow step, different GX components are defined and used. This section introduces the key GX Core components required to create a data validation workflow.
### Set up a GX environment[​](https://docs.greatexpectations.io/docs/core/introduction/gx_overview/#set-up-a-gx-environment "Direct link to Set up a GX environment")
You use a **Data Context** to define and run a GX workflow. The Data Context is a Python object that provides access to the configurations, metadata, and actions of your GX workflow components and the results of data validations.
All GX workflows start with the creation of a Data Context.
For more information on the types of Data Context, see [Create a Data Context](https://docs.greatexpectations.io/docs/core/set_up_a_gx_environment/create_a_data_context).
### Connect to data[​](https://docs.greatexpectations.io/docs/core/introduction/gx_overview/#connect-to-data "Direct link to Connect to data")
A **Data Source** is the GX representation of a data store. The Data Source tells GX how to connect to your data, and supports connection to different types of data stores, including databases, schemas, and data files in cloud object storage.
A **Data Asset** is a collection of records within a Data Source. A useful analogy is: if a Data Source is a relational database, then a Data Asset is a table within that database, or the results of a select query on a table within that database.
A **Batch Definition** tells GX how to organize the records within a Data Asset. The Batch Definition Python object enables you to retrieve a **Batch** , or collection of records from a Data Asset, for validation at runtime. A Data Asset can be validated as a single Batch, or partitioned into multiple Batches for separate validations.
For more information on connecting to data, see [Connect to data](https://docs.greatexpectations.io/docs/core/connect_to_data/).
### Define Expectations[​](https://docs.greatexpectations.io/docs/core/introduction/gx_overview/#define-expectations "Direct link to Define Expectations")
An **Expectation** is a verifiable assertion about data. Similar to assertions in traditional Python unit tests, Expectations provide a flexible, declarative language for describing expected data qualities. An Expectation can be used to validate a Batch of data.
For a full list of available Expectations, see [the Expectation Gallery](https://greatexpectations.io/expectations/).
An **Expectation Suite** is a collection of Expectations. Expectation Suites can be used to validate a Batch of data using multiple Expectations, streamlining the validation process. You can define multiple Expectation Suites for the same data to cover different use cases, and you can apply the same Expectation Suite to different Batches.
For more information about defining Expectations and creating Expectation Suites, see [Define Expectations](https://docs.greatexpectations.io/docs/core/define_expectations/).
### Run Validations[​](https://docs.greatexpectations.io/docs/core/introduction/gx_overview/#run-validations "Direct link to Run Validations")
A **Validation Definition** explicitly associates a Batch Definition to an Expectation Suite, defining what data should be validated against which Expectations.
A **Validation Result** is returned by GX after data validation. The Validation Results tell you how your data corresponds to what you expected of it.
A **Checkpoint** is the primary means for validating data in a production deployment of GX. Checkpoints enable you to run a list of Validation Definitions with shared parameters. Checkpoints can be configured to run Actions, and can pass Validation Results to a list of predefined Actions for processing.
**Actions** provide a mechanism to integrate Checkpoints into your data pipeline infrastructure by automatically processing Validation Results. Typical use cases include sending email alerts, Slack/Microsoft Teams messages, or custom notifications based on the result of data validation.
**Data Docs** are human-readable documentation generated by GX that host your Expectation Suite definitions and Validation Results. Using Checkpoints and Actions, you can configure your GX workflow to automatically write Validation Results to a chosen Data Docs site.
For more information on defining and running Validations, see [Run Validations](https://docs.greatexpectations.io/docs/core/run_validations/).
## Customize GX Core workflows[​](https://docs.greatexpectations.io/docs/core/introduction/gx_overview/#customize-gx-core-workflows "Direct link to Customize GX Core workflows")
While all GX Core workflows follow a shared pattern, the outcome and operation of a workflow can be customized based on how you create Batches, define Expectations, and run Validations. GX Core components are building blocks that can be applied in a variety of ways to satisfy your data validation use case.
For instance, a GX Core workflow might:
  * Create a Batch using data from a Spark DataFrame and allow you to interactively validate the Batch with Expectations and immediately review the Validation Results. This workflow could serve to inform your exploration of which Expectations you want to use in a production deployment of GX.
  * Connect to data in a SQL table, define multiple Expectation Suites that each test for a desired data quality characteristic, and use a Checkpoint to run all Expectation Suites. This workflow, when integrated with and triggered by an orchestrator, could enable automated, scheduled data quality testing on an essential data table.
  * Connect to a group of SQL tables and define a collection of Data Assets, each batched on a time-based column, and validate the data within each Data Asset using the same Expectation Suite. This workflow could provide a way to implement consistent data quality testing across a sharded data infrastructure.


Equipped with an understanding of the GX Core components, you can design data validation workflows that logically and effectively validate your data across a variety of data store types, environments, and business use cases.
## Next steps[​](https://docs.greatexpectations.io/docs/core/introduction/gx_overview/#next-steps "Direct link to Next steps")
Visit [Try GX Core](https://docs.greatexpectations.io/docs/core/introduction/try_gx) to see example workflows implemented using GX Core.
  * [GX Core components and workflows](https://docs.greatexpectations.io/docs/core/introduction/gx_overview/#gx-core-components-and-workflows)
  * [The pattern of a GX workflow](https://docs.greatexpectations.io/docs/core/introduction/gx_overview/#the-pattern-of-a-gx-workflow)
    * [Set up a GX environment](https://docs.greatexpectations.io/docs/core/introduction/gx_overview/#set-up-a-gx-environment)
  * [Customize GX Core workflows](https://docs.greatexpectations.io/docs/core/introduction/gx_overview/#customize-gx-core-workflows)




[Skip to main content](https://docs.greatexpectations.io/docs/core/introduction/try_gx/#__docusaurus_skipToContent_fallback)
Version: 1.25.0
On this page
Start here to learn how to connect to data, create Expectations, validate data, and review Validation Results. This is an ideal place to start if you're new to GX Core and want to experiment with features and see what it offers.
To complement your code exploration, check out the [GX Core overview](https://docs.greatexpectations.io/docs/core/introduction/gx_overview) for a primer on the GX Core components and workflow pattern used in the examples.
## Prerequisites[​](https://docs.greatexpectations.io/docs/core/introduction/try_gx/#prerequisites "Direct link to Prerequisites")
  * [Python version 3.10 to 3.14](https://docs.greatexpectations.io/docs/core/set_up_a_gx_environment/install_python)


## Setup[​](https://docs.greatexpectations.io/docs/core/introduction/try_gx/#setup "Direct link to Setup")
GX Core is a Python library you can install with the Python `pip` tool.
For more comprehensive guidance on setting up a Python environment, installing GX Core, and installing additional dependencies for specific data formats and storage environments, see [Set up a GX environment](https://docs.greatexpectations.io/docs/core/set_up_a_gx_environment/).
  1. Run the following terminal command to install the GX Core library:
Terminal input

```
pip install great_expectations
```

  2. Verify GX Core installed successfully by running the command below in your Python interpreter, IDE, notebook, or script:
Python input

```
import great_expectations as gxprint(gx.__version__)
```

If GX was installed correctly, the version number of the installed GX library will be printed.


## Sample data[​](https://docs.greatexpectations.io/docs/core/introduction/try_gx/#sample-data "Direct link to Sample data")
The examples provided on this page use a sample of [NYC taxi trip record data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page). The sample data is provided using multiple mediums (CSV file, Postgres table) to support each workflow.
When using the taxi data, you can make certain assumptions. For example:
  * The passenger count should be greater than zero because at least one passenger needs to be present for a ride. And, taxis can accommodate a maximum of six passengers.
  * Trip fares should be greater than zero.


## Validate data in a DataFrame[​](https://docs.greatexpectations.io/docs/core/introduction/try_gx/#validate-data-in-a-dataframe "Direct link to Validate data in a DataFrame")
This example workflow walks you through connecting to data in a Pandas DataFrame and validating the data using a single Expectation.
Pandas install
This example requires that [Pandas](https://pandas.pydata.org/) is installed in the same Python environment where you are running GX Core.
### Procedure[​](https://docs.greatexpectations.io/docs/core/introduction/try_gx/#procedure-1 "Direct link to Procedure")
  * Instructions
  * Sample code


Run the following steps in a Python interpreter, IDE, notebook, or script.
  1. Import the `great_expectations` library.
The `great_expectations` module is the root of the GX Core library and contains shortcuts and convenience methods for starting a GX project in a Python session.
The `pandas` library is used to ingest sample data for this example.
Python input

```
import great_expectations as gximport pandas as pd
```

  2. Download and read the sample data into a Pandas DataFrame.
Python input

```
df = pd.read_csv("https://raw.githubusercontent.com/great-expectations/gx_tutorials/main/data/yellow_tripdata_sample_2019-01.csv"
```

  3. Create a Data Context.
A Data Context object serves as the entrypoint for interacting with GX components.
Python input

```
context = gx.get_context()
```

  4. Connect to data and create a Batch.
Define a Data Source, Data Asset, Batch Definition, and Batch. The Pandas DataFrame is provided to the Batch Definition at runtime to create the Batch.
Python input

```
data_source = context.data_sources.add_pandas("pandas")data_asset = data_source.add_dataframe_asset(name="pd dataframe asset")batch_definition = data_asset.add_batch_definition_whole_dataframe("batch definition")batch = batch_definition.get_batch(batch_parameters={"dataframe": df})
```

  5. Create an Expectation.
Expectations are a fundamental component of GX. They allow you to explicitly define the state to which your data should conform and the [severity](https://docs.greatexpectations.io/docs/core/define_expectations/create_an_expectation#severity) of the impact to your business if data fails to conform.
Run the following code to define a warning-level Expectation that the contents of the column `passenger_count` consist of values ranging from `1` to `6`:
Python input

```
expectation = gx.expectations.ExpectColumnValuesToBeBetween(    column="passenger_count", min_value=1, max_value=6, severity="warning"
```

  6. Run the following code to validate the sample data against your Expectation and view the results:
Python input

```
validation_result = batch.validate(expectation)print(validation_result)
```

The sample data conforms to the defined Expectation and the following Validation Results are returned:
Python output

```
"success": true,"expectation_config":{"type":"expect_column_values_to_be_between","severity":"warning","kwargs":{"batch_id":"pandas-pd dataframe asset","column":"passenger_count","min_value":1.0,"max_value":6.0"meta":{}"result":{"element_count":10000,"unexpected_count":0,"unexpected_percent":0.0,"partial_unexpected_list":[],"missing_count":0,"missing_percent":0.0,"unexpected_percent_total":0.0,"unexpected_percent_nonmissing":0.0,"partial_unexpected_counts":[],"partial_unexpected_index_list":[]"meta":{},"exception_info":{"raised_exception": false,"exception_traceback": null,"exception_message": null
```



Full example code

```
# Import required modules from GX library.import great_expectations as gximport pandas as pd# Create Data Context.context = gx.get_context()# Import sample data into Pandas DataFrame.df = pd.read_csv("https://raw.githubusercontent.com/great-expectations/gx_tutorials/main/data/yellow_tripdata_sample_2019-01.csv"# Connect to data.# Create Data Source, Data Asset, Batch Definition, and Batch.data_source = context.data_sources.add_pandas("pandas")data_asset = data_source.add_dataframe_asset(name="pd dataframe asset")batch_definition = data_asset.add_batch_definition_whole_dataframe("batch definition")batch = batch_definition.get_batch(batch_parameters={"dataframe": df})# Create Expectation.expectation = gx.expectations.ExpectColumnValuesToBeBetween(    column="passenger_count", min_value=1, max_value=6, severity="warning"# Validate Batch using Expectation.validation_result = batch.validate(expectation)print(validation_result)
```

## Validate data in a SQL table[​](https://docs.greatexpectations.io/docs/core/introduction/try_gx/#validate-data-in-a-sql-table "Direct link to Validate data in a SQL table")
This example workflow walks you through connecting to data in a Postgres table, creating an Expectation Suite, and setting up a Checkpoint to validate the data.
### Procedure[​](https://docs.greatexpectations.io/docs/core/introduction/try_gx/#procedure-2 "Direct link to Procedure")
  * Instructions
  * Sample code


Run the following steps in a Python interpreter, IDE, notebook, or script.
  1. Import the `great_expectations` library.
The `great_expectations` module is the root of the GX Core library and contains shortcuts and convenience methods for starting a GX project in a Python session.
Python input

```
import great_expectations as gx
```

  2. Create a Data Context.
A Data Context object serves as the entrypoint for interacting with GX components.
Python input

```
context = gx.get_context()
```

  3. Connect to data and create a Batch.
Define a Data Source, Data Asset, Batch Definition, and Batch. The connection string is used by the Data Source to connect to the cloud Postgres database hosting the sample data.
Python input

```
connection_string ="postgresql+psycopg2://try_gx:try_gx@postgres.workshops.greatexpectations.io/gx_example_db"data_source = context.data_sources.add_postgres("postgres db", connection_string=connection_stringdata_asset = data_source.add_table_asset(name="taxi data", table_name="nyc_taxi_data")batch_definition = data_asset.add_batch_definition_whole_table("batch definition")batch = batch_definition.get_batch()
```

  4. Create an Expectation Suite.
Expectations are a fundamental component of GX. They allow you to explicitly define the state to which your data should conform and the [severity](https://docs.greatexpectations.io/docs/core/define_expectations/create_an_expectation#severity) of the impact to your business if data fails to conform. Expectation Suites are collections of Expectations.
Run the following code to define an Expectation Suite containing two Expectations. The first is a warning-level Expectation that the column `passenger_count` consists of values ranging from `1` to `6`, and the second is a critical-level Expectation that the column `fare_amount` contains non-negative values.
Python input

```
suite = context.suites.add(    gx.core.expectation_suite.ExpectationSuite(name="expectations")suite.add_expectation(    gx.expectations.ExpectColumnValuesToBeBetween(        column="passenger_count", min_value=1, max_value=6, severity="warning"suite.add_expectation(    gx.expectations.ExpectColumnValuesToBeBetween(        column="fare_amount", min_value=0, severity="critical"
```

  5. Create an Validation Definition.
The Validation Definition explicitly ties together the Batch of data to be validated to the Expectation Suite used to validate the data.
Python input

```
validation_definition = context.validation_definitions.add(    gx.core.validation_definition.ValidationDefinition(        name="validation definition",        data=batch_definition,        suite=suite,
```

  6. Create and run a Checkpoint to validate the data based on the supplied Validation Definition. `.describe()` is a convenience method to view a summary of the Checkpoint results.
Python input

```
checkpoint = context.checkpoints.add(    gx.checkpoint.checkpoint.Checkpoint(        name="checkpoint", validation_definitions=[validation_definition]checkpoint_result = checkpoint.run()print(checkpoint_result.describe())
```

The returned results reflect the passing of one Expectation and the failure of one Expectation.
When an Expectation fails, the Validation Results of the failed Expectation include metrics to help you assess the scope of the issue:
Python input

```
"success": false,"statistics":{"evaluated_validations":1,"success_percent":0.0,"successful_validations":0,"unsuccessful_validations":1"validation_results":["success": false,"statistics":{"evaluated_expectations":2,"successful_expectations":1,"unsuccessful_expectations":1,"success_percent":50.0"expectations":["type":"expect_column_values_to_be_between","success": true,"severity":"warning","kwargs":{"batch_id":"postgres db-taxi data","column":"passenger_count","min_value":1.0,"max_value":6.0"result":{"element_count":20000,"unexpected_count":0,"unexpected_percent":0.0,"partial_unexpected_list":[],"missing_count":0,"missing_percent":0.0,"unexpected_percent_total":0.0,"unexpected_percent_nonmissing":0.0,"partial_unexpected_counts":[]"type":"expect_column_values_to_be_between","success": false,"severity":"critical","kwargs":{"batch_id":"postgres db-taxi data","column":"fare_amount","min_value":0.0"result":{"element_count":20000,"unexpected_count":14,"unexpected_percent":0.06999999999999999,"partial_unexpected_list":["missing_count":0,"missing_percent":0.0,"unexpected_percent_total":0.06999999999999999,"unexpected_percent_nonmissing":0.06999999999999999,"partial_unexpected_counts":["value":-52.0,"count":4"value":-5.5,"count":2"value":-4.0,"count":2"value":-3.0,"count":2"value":-0.1,"count":2"value":-0.01,"count":2"result_url": null
```

To reduce the size of the results and make it easier to review, only a portion of the failed values and record indexes are included in the Checkpoint results. The failed counts and percentages correspond to the failed records in the validated data.


Full example code

```
# Import required modules from GX library.import great_expectations as gx# Create Data Context.context = gx.get_context()# Connect to data.# Create Data Source, Data Asset, Batch Definition, and Batch.connection_string ="postgresql+psycopg2://try_gx:try_gx@postgres.workshops.greatexpectations.io/gx_example_db"data_source = context.data_sources.add_postgres("postgres db", connection_string=connection_stringdata_asset = data_source.add_table_asset(name="taxi data", table_name="nyc_taxi_data")batch_definition = data_asset.add_batch_definition_whole_table("batch definition")batch = batch_definition.get_batch()# Create Expectation Suite containing two Expectations.suite = context.suites.add(    gx.core.expectation_suite.ExpectationSuite(name="expectations")suite.add_expectation(    gx.expectations.ExpectColumnValuesToBeBetween(        column="passenger_count", min_value=1, max_value=6, severity="warning"suite.add_expectation(    gx.expectations.ExpectColumnValuesToBeBetween(        column="fare_amount", min_value=0, severity="critical"# Create Validation Definition.validation_definition = context.validation_definitions.add(    gx.core.validation_definition.ValidationDefinition(        name="validation definition",        data=batch_definition,        suite=suite,# Create Checkpoint, run Checkpoint, and capture result.checkpoint = context.checkpoints.add(    gx.checkpoint.checkpoint.Checkpoint(        name="checkpoint", validation_definitions=[validation_definition]checkpoint_result = checkpoint.run()print(checkpoint_result.describe())
```

## Next steps[​](https://docs.greatexpectations.io/docs/core/introduction/try_gx/#next-steps "Direct link to Next steps")
  * Go to the [Expectations Gallery](https://greatexpectations.io/expectations) and experiment with other Expectations.
  * If you're ready to start using GX Core with your own data, the [Set up a GX environment](https://docs.greatexpectations.io/docs/core/set_up_a_gx_environment/install_gx) documentation provides a more comprehensive guide to setting up GX to work with specific data formats and environments.


  * [Validate data in a DataFrame](https://docs.greatexpectations.io/docs/core/introduction/try_gx/#validate-data-in-a-dataframe)
  * [Validate data in a SQL table](https://docs.greatexpectations.io/docs/core/introduction/try_gx/#validate-data-in-a-sql-table)




Table of contents  Exit editor mode
Ask Learn Ask Learn
Reading mode Table of contents [ Read in English ](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-profiling) Add to Collections Add to Plans [ Edit ](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-profiling) Copy Markdown Print
Note
Access to this page requires authorization. You can try [signing in](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-profiling#) or changing directories. 
Access to this page requires authorization. You can try changing directories. 
# Configure and run data profiling for a data asset
Feedback
Summarize this article for me 
Important
**Retirement of Microsoft Purview data governance capabilities only**
Microsoft Purview Unified Catalog and classic Microsoft Purview data governance capabilities (formerly Azure Purview) are being retired. **Microsoft Purview as a whole is not being retired. Microsoft Purview data security and compliance capabilities are not affected by this announcement, and Microsoft will continue investing in them.**
Microsoft is consolidating its **data governance** capabilities in Microsoft Fabric. New Microsoft Purview data governance accounts can no longer be created, and existing data governance capabilities will remain in maintenance mode through November 12, 2027.
For retirement timelines, transition guidance, and recommended next steps, see the [Microsoft Purview data governance retirement announcement](https://aka.ms/DG-Deprecation).
Data profiling is the process of examining the data available in different data sources and collecting statistics and information about this data. Data profiling helps you assess the quality level of the data according to a defined set of goals. If data is of poor quality, or managed in structures that can't be integrated to meet the needs of the organization, business processes and decision making suffer. Data profiling allows you to understand the trustworthiness and quality of your data, which is a prerequisite for making data-driven decisions that boost revenue and foster growth.
## Prerequisites
  * To run and schedule data quality assessment scans, your users must be in the [data quality steward role](https://learn.microsoft.com/en-us/purview/data-governance-roles-permissions#how-to-assign-governance-domain-roles).
  * Currently, you can set the Microsoft Purview account to allow public access or managed virtual network access so data quality scans can run.


## Data quality life cycle
Data profiling is the **fifth** step in the [data quality life cycle for a data asset](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality#data-quality-life-cycle). The previous steps are:
  1. [Assign users(s) data quality steward permissions in Unified Catalog](https://learn.microsoft.com/en-us/purview/data-governance-roles-permissions#how-to-assign-catalog-level-roles) to use all data quality features.
  2. [Register](https://learn.microsoft.com/en-us/purview/data-map-data-sources-register-manage#register-a-new-source) and [scan](https://learn.microsoft.com/en-us/purview/data-map-scan-data-sources) a data source in your Purview Data Map.
  3. [Add your data asset to a data product](https://learn.microsoft.com/en-us/purview/unified-catalog-data-products-create-manage#add-and-remove-data-assets).
  4. [Set up a data source connection to prepare your source for data quality assessment](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-supported-sources-connection).


## Supported multicloud data sources
Browse the [supported data source document](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-supported-sources-file-formats) to view the list of supported data sources, including file formats for data profiling and data quality scanning, with and without virtual network support.
Important
Data quality for Parquet file is designed to support:
  1. A directory with Parquet Part File. For example: **./Sales/{Parquet Part Files}**. The Fully Qualified Name must follow `https://(storage account).dfs.core.windows.net/(container)/path/path2/{SparkPartitions}`. Make sure not to have {n} patterns in directory or subdirectory structure; it must be a direct FQN leading to {SparkPartitions}.
  2. A directory with Partitioned Parquet Files, partitioned by columns within the dataset like sales data partitioned by year and month. For example: **./Sales/{Year=2018}/{Month=Dec}/{Parquet Part Files}.**


Both of these essential scenarios, which present a consistent Parquet dataset schema, are supported. **Limitation:** It isn't designed to or won't support N arbitrary hierarchies of directories with Parquet files. **We recommend presenting data in (1) or (2) constructed structure.**
## Supported authentication methods
Currently, Microsoft Purview can only run data quality scans by using [Managed Identity](https://learn.microsoft.com/en-us/purview/data-map-data-scan-credentials#use-microsoft-purview-system-assigned-managed-identity-to-set-up-scans) as authentication option. Data quality services run on **Apache Spark 3.5** and **Delta Lake 3.2.1**. For more information about supported regions, see the [data quality overview](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality).
Important
  * If you update the schema on the data source, you need to import schema from data quality overview page by using **schema import feature** before running data profiling.
  * Virtual network isn't supported for Google BigQuery.
  * In the current version, you can profile 50 columns per batch. If your data asset has more than 50 columns, you can profile extra columns in more batches.
  * Profiling is using random sample from the selected data asset, the sample size is 1 million records.
  * If a column contains distinct value, don't profile that column. A column with distinct values can't create a normal distribution.


### Steps to configure data profiling job
  1. Configure a [data source connection to the assets you're scanning for data quality](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-supported-sources-connection) if you haven't already done so.
  2. From Microsoft Purview Unified Catalog, select **Health Management** , then select **Data quality**.
  3. Select a **governance domain** from the list.
  4. Select a **data product** to profile a **data asset** linked to that product.
  5. Select a data asset to navigate into data quality **Overview** page for profiling.
  6. Select **Profile** button to run profiling job for the selected data asset.
  7. The AI recommendation engine suggests potentially important columns to run data profiling against. You can deselect recommended columns and/or select more columns to be profiled.
  8. Once you've selected the relevant columns, select **Run Profile**.
  9. While the job is running, [you can track its progress from the data quality monitoring page in the governance domain](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-job-monitor).
  10. When the job is complete, select the **Profile** tab from left menu of the asset's data quality page to list browse the profiling result and statistical snapshot. There could be several profile result pages depending on how many columns your data assets have.
  11. Browse the profiling results and statistical measures for each column.


## Understanding profiling results
  * **Minimum** : Minimum length of the characters in the column.
  * **Maximum** : Maximum length of the characters in the column.
  * **Distribution** : Normal distribution of your data.
  * **Unique values** : Values that don't repeat; they're unique.
  * **Duplicate values** : Values that repeat more than once.
  * **Empty/blank values** : The column is blank or empty.
  * **Null** : Null values in the column.
  * **Average** : Mid value or arithmetic average.
  * **Standard deviation** : A statistical measure that quantifies the amount of variation or dispersion in a set of values.


## Related content
  * [Data quality for Fabric data estate](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-fabric-lakehouse)
  * [Data quality for Fabric Mirrored data sources](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-fabric-mirrored-databases)
  * [Data quality for Fabric shortcut data sources](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-fabric-shortcut-databases)
  * [Data quality for Azure Synapse serverless and data warehouses](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-azure-synapse)
  * [Data quality for Azure Databricks Unity Catalog](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-azure-databricks-unity-catalog)
  * [Data quality for Snowflake data sources](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-snowflake)
  * [Data quality for Google BigQuery](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-google-big-query)


## Next steps
  1. [Set up data quality rules](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-rules) based on the profiling results, and apply them to your data asset.
  2. [Configure and run a data quality scan](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-scan) on a data product to assess the quality of all supported assets in the data product.
  3. [Review your scan results](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-scores) to evaluate your data product's current data quality.


**Note:** The author created this article with assistance from AI. [Learn more](https://learn.microsoft.com/principles-for-ai-generated-content)
Reading mode disabled
## Feedback
Was this page helpful? 
Yes
Need help with this topic? 
Want to try using Ask Learn to clarify or guide you through this topic? 
Ask Learn Ask Learn
Suggest a fix? 
##  Additional resources 
  * Last updated on 11/13/2026


Ask Learn is an AI assistant that can answer questions, clarify concepts, and define terms using trusted Microsoft documentation.
Please sign in to use Ask Learn.
[Sign in](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-profiling#)


Table of contents  Exit editor mode
Ask Learn Ask Learn
Reading mode Table of contents [ Read in English ](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-rules) Add to Collections Add to Plans [ Edit ](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-rules) Copy Markdown Print
Note
Access to this page requires authorization. You can try [signing in](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-rules#) or changing directories. 
Access to this page requires authorization. You can try changing directories. 
# Create data quality rules
Feedback
Summarize this article for me 
Important
**Retirement of Microsoft Purview data governance capabilities only**
Microsoft Purview Unified Catalog and classic Microsoft Purview data governance capabilities (formerly Azure Purview) are being retired. **Microsoft Purview as a whole is not being retired. Microsoft Purview data security and compliance capabilities are not affected by this announcement, and Microsoft will continue investing in them.**
Microsoft is consolidating its **data governance** capabilities in Microsoft Fabric. New Microsoft Purview data governance accounts can no longer be created, and existing data governance capabilities will remain in maintenance mode through November 12, 2027.
For retirement timelines, transition guidance, and recommended next steps, see the [Microsoft Purview data governance retirement announcement](https://aka.ms/DG-Deprecation).
Data quality measures the integrity of data in an organization. You assess data quality by using data quality scores. Microsoft Purview Unified Catalog generates scores based on the assessment of the data against rules that you define.
Data quality rules are essential guidelines that organizations establish to ensure the accuracy, consistency, and completeness of their data. These rules help maintain data integrity and reliability.
Here are some key aspects of data quality rules:
  * **Accuracy** : Data should accurately represent real-world entities. Context matters! For example, if you’re storing customer addresses, ensure they match the actual locations.
  * **Completeness** : This rule identifies empty, null, or missing data. It validates that all values are present, though not necessarily correct.
  * **Conformity** : This rule ensures that the data follows data formatting standards such as representation of dates, addresses, and allowed values.
  * **Consistency** : This rule checks that different values of the same record conform to a given rule and that there are no contradictions. Data consistency ensures that the same information is represented uniformly across different records. For instance, if you have a product catalog, consistent product names and descriptions are crucial.
  * **Timeliness** : This rule aims to ensure that the data is accessible in as short a time as possible. It ensures that the data is up to date.
  * **Uniqueness** : This rule checks that values aren't duplicated. For example, if there's supposed to be only one record per customer, then there aren't multiple records for the same customer. Each customer, product, or transaction should have a unique identifier.


## Data quality life cycle
Creating data quality rules is the **sixth** step in the data quality lifecycle. The previous steps are:
  1. [Assign users data quality steward permissions in Unified Catalog](https://learn.microsoft.com/en-us/purview/data-governance-roles-permissions#how-to-assign-catalog-level-roles) to use all data quality features.
  2. [Register](https://learn.microsoft.com/en-us/purview/data-map-data-sources-register-manage#register-a-new-source) and [scan](https://learn.microsoft.com/en-us/purview/data-map-scan-data-sources) a data source in Microsoft Purview Data Map.
  3. [Add your data asset to a data product](https://learn.microsoft.com/en-us/purview/unified-catalog-data-products-create-manage#add-and-remove-data-assets).
  4. [Set up a data source connection to prepare your source for data quality assessment](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-supported-sources-connection).
  5. [Configure and run data profiling for an asset in your data source](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-profiling).


## Required roles
  * To create and manage data quality rules, users need the [data quality steward role](https://learn.microsoft.com/en-us/purview/data-governance-roles-permissions#how-to-assign-governance-domain-roles).
  * To view existing quality rules, users need the [data quality reader role](https://learn.microsoft.com/en-us/purview/data-governance-roles-permissions#how-to-assign-governance-domain-roles).


Note
When you create a rule through the API, first create the associated asset metadata. Rule creation depends on this metadata. If the asset metadata doesn't exist, the rule creation request fails. For a successful workflow:
  1. Create the asset metadata.
  2. Verify that the asset is successfully registered.
  3. Create the data quality rule and associate it with the asset.


## View existing data quality rules
  1. In Unified Catalog, select **Health Management** , then select **Data quality**.
  2. Select a **governance domain** , then select a data product.
  3. Select a data asset from the **Data assets** list.
  4. Select the **Rules** tab to see the existing rules applied to the asset.
  5. Select a rule to browse the performance history of the applied rule to the selected data asset.


## Available data quality rules
Microsoft Purview Data Quality enables configuration of the following rules. These rules are available out of the box and offer a low-code to no-code way to measure the quality of your data.
Expand table  
| Rule  | Definition  |  
| --- | --- |  
| Confirms that all values are up to date.  |  
| [Unique values](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-rules#unique-values)  | Confirms that the values in a column are unique.  |  
| [String format match](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-rules#string-format-match)  | Confirms that the values in a column match a specific format or other criteria.  |  
| [Data type match](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-rules#data-type-match)  | Confirms that the values in a column match their data type requirements.  |  
| [Duplicate rows](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-rules#duplicate-rows)  | Checks for duplicate rows with the same values across two or more columns.  |  
| [Empty/blank fields](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-rules#emptyblank-fields)  | Looks for blank and empty fields in a column where there should be values.  |  
| Confirms that a value in one table can be found in the specific column of another table.  |  
| Create a custom rule with the visual expression builder.  |  
### Freshness
The **freshness rule** checks if the asset is updated within the expected time. Freshness is determined by the selection of _last modified dates_.
Note
The freshness rule score is either 100 (pass) or 0 (fail). The freshness rule isn't supported for Snowflake, Azure Databricks Unity Catalog, Google BigQuery, Synapse, and Microsoft Azure SQL.
### Unique values
The **Unique values** rule states that all the values in the specified column must be unique. All values that are unique are treated as pass, and values that aren't unique are treated as fail. If the **Empty/blank fields** rule isn't defined on the column, then null or empty values are ignored for the purposes of this rule.
### String format match
The **Format match** rule checks if all the values in the column are valid. If you don't define the **Empty/blank fields** rule on a column, the rule ignores null or empty values.
This rule can validate each value in the column by using three different approaches:
  1. **Enumeration** : This approach uses a comma-separated list of values. If the value you evaluate doesn't match one of the listed values, it fails the check. You can escape commas and backslashes by using a backslash (`\`). So, `a \, b, c` contains two values: the first is `a , b` and the second is `c`.


  1. **Like Pattern** : **`like(<i>&lt;string&gt;</i> : string, <i>&lt;pattern match&gt;</i> : string) => boolean`**The pattern is a string that the rule matches literally. The exceptions are the following special symbols: _ matches any one character in the input (similar to`.` in `posix` regular expressions) % matches zero or more characters in the input (similar to `.` in `posix` regular expressions). The escape character is `.` If an escape character precedes a special symbol or another escape character, the following character is matched literally. It's invalid to escape any other character.
     * `like('icecream', 'ice%') -> true`
  2. **Regular Expression** : **`regexMatch(<i>&lt;string&gt;</i> : string, <i>&lt;regex to match&gt;</i> : string) => boolean`**
Checks if the string matches the given regex pattern. Use `<regex>`(back quote) to match a string without escaping.
     * `regexMatch('200.50', '(\\d+).(\\d+)') -> true`
     * `regexMatch('200.50', `(\d+).(\d+)`) -> true`


### Data type match
The **Data type match** rule specifies the expected data type for the associated column. Since the rule engine runs across many different data sources, it can't use native types like BIGINT or VARCHAR. Instead, it uses its own type system and translates native types into this system. This rule tells the quality scan engine which of its built-in types to use for the native type. The data type system comes from the Microsoft Azure Data Flow type system used in Azure Data Factory.
During a quality scan, the engine tests all native types against the data type match type. If it can't translate the native type into the data type match type, it treats that row as an error.
### Duplicate rows
The **Duplicate rows** rule checks if the combination of the values in the column is unique for every row in the table.
In the following example, the expectation is that the concatenation of _CompanyName_ , _CustomerID_ , _EmailAddress_ , _FirstName_ , and _LastName_ produces a value that's unique for all the rows in the table.
Each asset can have zero or one instance of this rule.
### Empty/blank fields
The **Empty/blank fields** rule asserts that the identified columns shouldn't contain any null values. For strings, the rule also disallows empty or whitespace-only values. During a data quality scan, the engine treats any value in this column that isn't null as correct. This rule affects other rules such as the **Unique values** or **Format match** rules. If you don't define this rule on a column, those rules automatically ignore any null values when they run on that column. If you define this rule on a column, those rules examine null or empty values on that column and consider them for score purposes.
### Table lookup
The **Table lookup** rule examines each value in the column where you define the rule and compares it to a reference table. For example, a primary table has a column called "location" that contains cities, states, and zip codes in the form "city, state zip". A reference table called "citystate" contains all the legal combinations of cities, states, and zip codes supported in the United States. The goal is to compare all the locations in the current column against that reference list to make sure that only legal combinations are used.
To set up this rule, enter the "citystatezip" name into the search assets dialog. Then select the desired asset and the column you want to compare against.
Note
The reference table or data asset must belong to the same governance domain. You can't compare a data asset across different governance domains.
## Custom rules
The **Custom** rule enables you to specify rules that validate rows based on one or more values in that row. You can use [regular expression language](https://learn.microsoft.com/en-us/dotnet/standard/base-types/regular-expression-language-quick-reference), [Azure Data Factory expression](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-rules#create-a-custom-rule-using-azure-data-factory-adf-expression), and [SQL expression language](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-rules#create-a-custom-rule-using-sql-expression) to create custom rules.
A custom rule has three parts:
  1. **Row expression** : This Boolean expression applies to each row that the filter expression approves. If this expression returns true, the row passes. If it returns false, the row fails.
  2. **Filter expression** : This optional condition narrows down the dataset on which the row condition is evaluated. You activate it by selecting the **Use filter expression** checkbox. This expression returns a Boolean value. The filter expression applies to a row and if it returns true, then that row is considered for the rule. If the filter expression returns false for that row, then it means that row is ignored for the purposes of this rule. The default behavior of the filter expression is to pass all rows, so if you don't specify a filter expression, all rows are considered.
  3. **Null expression** : Checks how NULL values should be handled. This expression returns a Boolean that handles cases where data is missing. If the expression returns true, the row expression isn't applied.


Each part of the rule works similarly to existing Microsoft Purview Data Quality conditions. A rule only passes if the row expression evaluates to TRUE for the dataset that matches the filter expression and handles missing values as specified in the null expression.
Example: A rule to ensure "fareAmount" is positive and "tripDistance" is valid:
  * Row expression: tripDistance > 0 AND fareAmount > 0
  * Filter expression: paymentType = 'CRD'
  * Null expression: tripDistance IS NULL


### Create a custom rule
  1. In Unified Catalog, go to **Health management** > **Data quality**.
  2. Select a governance domain, select a data product, then select a data asset.
  3. On the **Rules** tab, select **New rule**.


#### Create a custom rule using Azure Data Factory (ADF) expression
  1. To create the rule by using regular expression or ADF expression, select **Custom** from the rule list of options, then select **Next**.
  2. Add **Rule name** and **Description** , then select **Create**.


#### Examples of custom rules
Expand table  
| Scenario  | Expressions  |  
| --- | --- |  
| Validate if _state_id_ is equal to California, and _aba_Routing_Number_ matches a certain regex pattern, and date of birth falls in a certain range  | `state_id=='California' && regexMatch(toString(aba_Routing_Number), '^((0[0-9])|(1[0-2])|(2[1-9])|(3[0-2])|(6[1-9])|(7[0-2])|80)([0-9]{7})$') && between(dateOfBirth,toDate('1968-12-13'),toDate('2020-12-13'))==true()`  |  
| Verify if _VendorID_ is equal to 124  | `{VendorID}=='124'`  |  
| Check if _fare_amount_ is equal or greater than 100  | `{fare_amount} >= "100"`  |  
| Validate if _fare_amount_ is greater than 100 and _tolls_amount_ isn't equal to 100  | `{fare_amount} >= "100"||{tolls_amount} != "400"`  |  
| Check if _Rating_ is less than 5  | `Rating < 5`  |  
| Verify if number of digits in _year_ is 4  | `length(toString(year)) == 4`  |  
| Compare two columns _bbToLoanRatio_ and _bankBalance_ to check if their values are equal  | `compare(variance(toLong(bbToLoanRatio)),variance(toLong(bankBalance)))<0`  |  
| Check if trimmed and concatenated number of characters in _firstName_ , _lastName_ , _LoanID_ , _uuid_ is greater than 20  | `length(trim(concat(firstName,lastName,LoanID,uuid())))>20`  |  
| Verify if _aba_Routing_Number_ matches certain regex pattern, and initial transaction date is greater than 2022-11-12, and _Disallow-Listed_ is false, and average _bankBalance_ is greater than 50000, and _state_id_ is equal to 'Massachusetts', 'Tennessee', 'North Dakota' or 'Alabama'  | `regexMatch(toString(aba_Routing_Number), '^((0[0-9])|(1[0-2])|(2[1-9])|(3[0-2])|(6[1-9])|(7[0-2])|80)([0-9]{7})$') &&  toDate(addDays(toTimestamp(initialTransaction, 'yyyy-MM-dd\'T\'HH:mm:ss'),15))>toDate('2022-11-12') &&  ({Disallow-Listed}=='false') &&  avg(toLong(bankBalance))>50000 &&  (state_id=='Massachusetts' || state_id=='Tennessee ' || state_id=='North Dakota' || state_id=='Alabama')`  |  
| Validate if _aba_Routing_Number_ matches certain regex pattern, and _dateOfBirth_ is between 1968-12-13 and 2020-12-13  | `regexMatch(toString(aba_Routing_Number), '^((0[0-9])|(1[0-2])|(2[1-9])|(3[0-2])|(6[1-9])|(7[0-2])|80)([0-9]{7})$') && between(dateOfBirth,toDate('1968-12-13'),toDate('2020-12-13'))==true() `  |  
| Check if number of unique values in _aba_Routing_Number_ is equal to 1,000,000, and number of unique values in _EMAIL_ADDR_ is equal to 1,000,000  | `approxDistinctCount({aba_Routing_Number})==1000000 && approxDistinctCount({EMAIL_ADDR})==1000000`  |  
Both the filter expression and row expression are defined using the [Azure Data Factory expression language](https://learn.microsoft.com/en-us/azure/data-factory/concepts-data-flow-expression-builder), with the [language defined here](https://learn.microsoft.com/en-us/azure/data-factory/data-flow-expression-functions). However, not all the functions defined for the generic ADF expression language are available. The full list of available functions is in the Functions list available in the expression dialog. The following functions defined in [here](https://learn.microsoft.com/en-us/azure/data-factory/data-flow-expression-functions) aren't supported: isDelete, isError, isIgnore, isInsert, isMatch, isUpdate, isUpsert, partitionId, cached lookup, and Window functions.
Note
`<regex>` (back quote) can be used in regular expressions included in custom rules to match string without escaping special characters. The regular expression language is based on Java. Learn about [regular expressions and Java](https://www.oracle.com/technical-resources/articles/java/regex.html) and understand [the characters that need to be escaped](https://jenkov.com/tutorials/java-regex/index.html#escaping-characters).
#### Create a custom rule using SQL expression
Custom SQL rules in Microsoft Purview Data Quality provide a flexible way to define data quality checks using Spark SQL predicates. This feature allows users to author rules directly in Spark SQL for advanced validation scenarios. Only a row expression is required; filter and null expressions are optional for further customization. Use Custom SQL rules to address complex business requirements and enhance data quality, using the full capabilities of Spark SQL. Custom SQL rules enable complex data validation that might not be possible with ADF expressions alone. By writing Spark SQL predicates, you can meet unique business needs and maintain high data quality standards.
  1. To create the rule by using SQL expression language, select **Custom (SQL)** from the rule list of options, then select **Next**.
  2. Add **Rule name** and **Description** , then select **Create**.
Expand table  
| Scenario  | Expressions  |  
| --- | --- |  
| Validates correct string patterns (for example, rateCodeId starting with '1' and numeric) and filters by valid payment types.  |  `Row: rateCodeId RLIKE '^1[0-9]+$'` `Filter: paymentType IN ('CRD', 'CSH')` `Null: rateCodeId IS NULL`  |  
| Ensures correct column comparisons between puLocationId and doLocationId, and fare compared to trip distance.  |  `Row: puLocationId > doLocationId AND fareAmount > tripDistance * 10'` `Filter: paymentType <> 'CSH''` `Null: tripDistance IS NULL`  |  
| Checks if the paymentType is in a given list (Card, Cash), filtering rows based on fare amounts.  |  `Row: paymentType IN ('CRD', 'CSH')'` `Filter: fareAmount >= 50` ` Null: paymentType IS NULL`  |  
| Ensures distance is within an inclusive range (5-10 miles) while handling NULL and filtering for valid payment types.  |  `Row: tripDistance BETWEEN 5 AND 10 ` ` Filter: paymentType <> 'CRD'` `Null: tripDistance IS NULL`  |  
| Ensures that the dataset doesn't exceed a 20% NULL value for fareAmount.  |  `Row: (SELECT avg(CASE WHEN fareAmount IS NULL THEN 1 ELSE 0 END) FROM nycyellowtaxidelta1BillionPartitioned) < 0.20'` ` Filter: vendorID IN ('VTS', 'CMT')`  |  
| Verifies that there are at least 2 distinct paymentType values in the dataset.  |  `Row: (SELECT count(DISTINCT paymentType) FROM nycyellowtaxidelta1BillionPartitioned) >= 2 ` `Filter: vendorID IN ('1', '2')`  |  
| Ensures that the dataset's average fare amount falls within a specified range (80 <= avg <= 140).  |  `Row: (SELECT avg(fareAmount) FROM nycyellowtaxidelta1BillionPartitioned) BETWEEN 80 AND 140 '` `Filter: paymentType IN ('CRD', 'CSH')  `  |  
| Ensures the maximum tripDistance in the dataset is <= 10 miles.  |  `Row: (SELECT max(tripDistance) FROM nycyellowtaxidelta1BillionPartitioned) <= 10.0 ` `Filter: vendorID IN ('VTS', 'CMT')`  |  
| Ensures that the standard deviation of fareAmount is below a certain threshold (< 30).  |  `Row: (SELECT stddev_samp(fareAmount) FROM nycyellowtaxidelta1BillionPartitioned) < 30.0 ` `Filter: vendorID IN ('VTS', 'CMT')`  |  
| Ensures that the dataset's median fare amount is within the specified threshold (<= 15).  |  `Row: (SELECT percentile_approx(fareAmount, 0.5) FROM nycyellowtaxidelta1BillionPartitioned) <= 15.0 `` Filter: vendorID IN ('VTS', 'CMT')`  |  
| Ensures that vendorId is unique in the dataset within specific paymentType.  |  `Row: COUNT(1) OVER (PARTITION BY vendorID) = 1 ``Filter: paymentType IN ('CRD', 'CSH','1', '2')`` Null: vendorID IS NULL`  |  
| Ensures that the combination of puLocationId and doLocationId is unique within the dataset.  |  `Row: COUNT(1) OVER (PARTITION BY puLocationId, doLocationId) = 1 ``Filter: paymentType IN ('CRD', 'CSH')`` Null: puLocationId IS NULL OR doLocationId IS NULL`  |  
| Ensures that vendorId is unique per paymentType.  | `Row: COUNT(1) OVER (PARTITION BY paymentType, vendorID) = 1 ,Filter: rateCodeId < 25, Null: vendorID IS NULL`  |  
| Ensures that the row's tpepPickupDateTime is greater than a given cutoff timestamp.  |  `Row: tpepPickupDateTime >= TIMESTAMP '2014-01-03 00:00:00' ``Filter: paymentType IN ('CRD', 'CSG', '1', '2')``Null: tpepPickupDateTime IS NULL `  |  
| Each trip must be completed within 1 hour  |  `Row: (unix_timestamp(tpepDropoffDateTime) - unix_timestamp(tpepPickupDateTime)) <= 3600 ``Filter: paymentType IN ('CRD', 'CSH', '1', '2')``Null: tpepPickupDateTime IS NULL OR tpepDropoffDateTime IS NULL`  |  
| Keeps only highest fare trip per pickup location.  | `Row: row_number() OVER (PARTITION BY puLocationId ORDER BY fareAmount DESC) = 1, Filter: paymentType IN ('CRD', 'CSH','1','2') AND tripDistance > 0, Null: fareAmount IS NULL OR puLocationId IS NULL`  |  
| All tied highest fares per pickup location pass (not just first by row_number).  |  `Row: rank() OVER (PARTITION BY puLocationId ORDER BY fareAmount DESC) = 1 ``Filter: paymentType IN ('CRD', 'CSH','1','2') AND tripDistance > 0``Null: fareAmount IS NULL OR puLocationId IS NULL`  |  
| Fare must not decrease over time for each payment type.  |  `Row: fareAmount >= lag(fareAmount) OVER (PARTITION BY paymentType ORDER BY tpepPickupDateTime) ``Null: tpepPickupDateTime IS NULL OR fareAmount IS NULL`  |  
| Each row’s fare within 10 of group average by payment type.  |  `Row: abs(fareAmount - avg(fareAmount) OVER (PARTITION BY paymentType)) <= 10 ``Filter: paymentType IN ('CRD', 'CSH','1','2')``Null: fareAmount IS NULL `  |  
| Running total of trip distances must not exceed 20 miles.  |  `Row: sum(tripDistance) OVER (ORDER BY tpepPickupDateTime ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) <= 20 ``Filter: paymentType = '1'``Null: tripDistance IS NULL`  |  
| Checks if each trip’s fare is above the global average for eligible vendors.  |  `Row: fareAmount > (SELECT avg(fareAmount) FROM nycyellowtaxidelta1BillionPartitioned) ``Filter: vendorID IN ('VTS', 'CMT') `` Null: fareAmount IS NULL`  |  
| Checks if each row’s tripDistance is greater than the minimum for its paymentType (Card/Cash).  |  `Row: tripDistance > (SELECT min(u.tripDistance) FROM (SELECT tripDistance, paymentType AS pt FROM nycyellowtaxidelta1BillionPartitioned) u WHERE u.pt = paymentType) ``Filter: paymentType IN ('CRD', 'CSH')``Null: tripDistance IS NULL`  |  
| For each trip, checks if the fare is above the average for its payment type  |  `Row: fareAmount > (SELECT avg(u.fareAmount) FROM (SELECT fareAmount, paymentType AS pt FROM nycyellowtaxidelta1BillionPartitioned) u WHERE u.pt = paymentType) ``Filter: paymentType IN ('CRD','CSH','1','2') AND vendorID IN ('VTS','CMT')``Null: fareAmount IS NULL `  |  
| Validates if the fareAmount column (numeric) can be correctly represented as a string matching the numeric pattern (positive numbers with optional decimal). This uses casting as fareAmount is a numeric column.  |  `Row: CAST(fareAmount AS STRING) RLIKE '^[0-9]+(\.[0-9]+)?$' ``Filter: paymentType IN ('CRD', 'CSH') ``Null: fareAmount IS NULL`  |  
| Ensures that the tpepPickupDateTime is a valid timestamp in yyyy-MM-dd HH:mm:ss format. This column is already in DATETIME format  |  `Row: to_timestamp(tpepPickupDateTime, 'yyyy-MM-dd HH:mm:ss') IS NOT NULL ``Filter: paymentType IN ('CRD', ``'CSH')``Null: tpepPickupDateTime IS NULL `  |  
| Ensures that paymentType values are normalized to lowercase and have no leading or trailing spaces.  |  `Row: lower(trim(paymentType)) IN ('card','cash') AND length(trim(paymentType)) > 0 ``Null: paymentType IS NULL OR trim(paymentType) = '' `  |  
| Safely calculates the ratio of fareAmount to tripDistance, ensuring that division by zero doesn't occur by first checking if tripDistance > 0.  |  `Row: CASE WHEN tripDistance > 0 THEN fareAmount / tripDistance ELSE NULL END >= 10 ``Filter: tripDistance > 0 AND vendorID IN ('VTS', 'CMT') `  |  
| Demonstrates how coalesce can replace null values with default values (for example, 0.0), and ensures only valid rows are returned.  |  `Row: coalesce(fareAmount, 0.0) >= 5 ``Filter: paymentType IN ('CRD','CSH') `  |  


#### Best practices for writing custom SQL rules
  * Keep expressions simple. Aim to write clear, straightforward expressions that are easy to maintain.
  * Use built-in Spark SQL functions. Use Spark SQL’s rich library of functions for string manipulation, date handling, and numeric operations to minimize errors and improve performance.
  * Test with a small dataset first. Validate rules on a small dataset before applying them at scale to identify potential issues early.


#### Known limitations and considerations for SQL expressions rules
##### Ambiguous column references and column shadowing
  * Problem: When a column appears in both the outer query and subquery (or across different parts of the query) with the same name, Spark SQL might not be able to resolve which column to use. This issue results in logical errors or incorrect query execution. This problem can arise in nested queries, subqueries, or joins, leading to ambiguity or shadowing.
  * Ambiguity: Occurs when a column name is present in both the outer query and the subquery without clear qualification, causing Spark SQL to be uncertain about which column to reference.
  * Shadowing: Refers to when a column in the outer query is "overridden" or "shadowed" by the same column in the subquery, causing the outer reference to be ignored.
Example Expression:
SQL
Copy

```
distance_km > 
( 
SELECT min(distance_km) 
FROM Tripdata t  
WHERE t.payment_type = payment_type -- ambiguous outer reference  
)

```

  * Issue: Unqualified payment_type is resolved to the nearest scope that has a column of that name, that is, the inner t.payment_type - not the outer row’s payment_type. That turns the predicate into t.payment_type = t.payment_type (always TRUE), so your subquery becomes a global min instead of a group min.
  * Solution: To resolve this ambiguity and avoid column shadowing, rename the inner column in the subquery, ensuring that the outer query’s payment_type remains unambiguous.


Corrected Expression:
SQL
Copy

```
  distance_km > 
  ( 
  SELECT min(u.distance_km) 
  FROM ( 
  SELECT distance_km, payment_type AS pt 
  FROM Tripdata 
  ) u 
   WHERE u.pt = payment_type   -- this `payment_type` now binds to OUTER row 
  )

```

  * In the subquery, the column payment_type is aliased as pt (that is, payment_type AS pt), and u.pt is used in the condition.
  * In the outer query, the original payment_type can now be clearly referenced, and Spark SQL correctly resolves it as the outer payment_type.


##### Window operations (performance consideration)
  * Window operations such as ROW_NUMBER() and RANK() can be expensive, especially for large datasets. Use them judiciously and test performance on smaller datasets before applying them at scale. Consider using PARTITION BY to reduce the data scope.


##### Column name escaping in Spark SQL
  * If column names contain special characters (such as spaces, hyphens, or other non-alphanumeric characters), they must be escaped using backticks.
  * Example if the column name is order-id and the rule needs to be that it should be greater than 10.
  * Incorrect expression: order-id > 10
  * Correct expression: ``order-id`` > 10


##### Data asset name referencing in expressions
When referencing your data asset in SQL expressions, you need to follow specific sanitization rules. The original data asset name doesn't need to be updated, but the data asset name referenced in SQL expressions must be sanitized to meet the following criteria:
Expand table  
| Rule  | Description  | Example- Original Name  | Example- Sanitized Name  |  
| --- | --- | --- | --- |  
| Allowable Characters  | Only letters (A-Z, a-z), numbers (0-9), and underscores (_) are allowed. Special characters (spaces, hyphens, periods, etc.) must be removed.  | my-dataset_v1+2023  | mydataset_v12023  |  
| Trim Underscores  | Underscores at the beginning or end of the name must be removed.  | my_dataset_  | my_dataset  |  
| Character Limit  | The final, sanitized name must not exceed 64 characters.  | [A long name exceeding 64 characters]  | [The first 64 characters of the sanitized name]  |  
If your data asset name already follows these guidelines (that is, it doesn't contain any special characters, leading/trailing underscores, and is within the 64-character limit), it can be used as-is in your SQL expressions without any modification.
##### How to sanitize a dataset name
Follow these steps to ensure your dataset name is valid for SQL expressions:
  1. Remove special characters: Strip out all characters except letters, numbers, and underscores.
  2. Trim underscores: Remove any leading or trailing underscores.
  3. Truncate: If the resulting name exceeds 64 characters, truncate it to fit within the 64-character limit.


Example: Data asset name f07d724d-82c9-4c75-97c4-c5baf2cd12a4.parquet
  1. Remove special characters: f07d724d82c94c7597c4c5baf2cd12a4parquet
  2. Trim underscores: (N/A in this case, as there are no leading or trailing underscores.)
  3. Truncate: The resulting name is 54 characters long, which is under the 64-character limit.


Final SQL reference name: f07d724d82c94c7597c4c5baf2cd12a4parquet
Note
The original data asset name remains unchanged. Only the data asset name used in the SQL expressions needs to follow these rules. For column names that contain special characters, such as spaces or hyphens, you can escape them using back quotes in SQL expressions.
##### Joins aren't supported
Custom SQL rules in Microsoft Purview Data Quality don't support joins. The rules must operate on a single dataset. You can't join multiple tables or datasets when writing these custom rules.
##### Unsupported SQL operations (DML, DCL, and harmful SQL)
Custom SQL rules don't support Data Manipulation Language (DML) or Data Control Language (DCL) operations such as INSERT, UPDATE, DELETE, GRANT, and other harmful SQL operations like TRUNCATE, DROP, and ALTER. These operations aren't supported because they modify the data or the database's state.
## AI-assisted autogenerated rules
AI-assisted automated rule generation for data quality measurement uses artificial intelligence (AI) techniques to automatically create rules for assessing and improving the quality of data. Autogenerated rules are content specific. Most of the common rules are generated automatically so that you don't need to put much effort into creating custom rules.
To browse and apply autogenerated rules:
  1. On the **Rules** tab of a data asset, select **Suggest rules**.
  2. Browse the list of suggested rules.
  3. Select rules from the suggested rule list to apply to the data asset.


## Limitation
You can apply a maximum of 200 data quality rules per data asset for a data quality scan. The scan fails if more than 200 rules are active for a single asset. If you need to define more than 200 rules for a data asset, they can do so, but only up to 200 rules can be in an active (ON) state at any given time.
To work around this limit:
  * Add the same data asset to multiple data products to distribute rules across them.
  * Activate and deactivate rules as needed to ensure no more than 200 rules are active at once.


## Next steps
  1. [Configure and run a data quality scan](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-scan) on a data product to assess the quality of all supported assets in the data product.
  2. [Review your scan results](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-scores) to evaluate your data product's current data quality.


**Note:** The author created this article with assistance from AI. [Learn more](https://learn.microsoft.com/principles-for-ai-generated-content)
## Feedback
Was this page helpful? 
Yes
Need help with this topic? 
Want to try using Ask Learn to clarify or guide you through this topic? 
Ask Learn Ask Learn
Suggest a fix? 
##  Additional resources 
Training
Module
[Define and create business rules in Microsoft Dataverse - Training](https://learn.microsoft.com/en-us/training/modules/define-create-business-rules/?source=recommendations)
The ability to build business rules that ensure consistent business logic whatever app is accessing that data set is imperative to a successful business operation. This module will show you how you can build business rules that are triggered anytime they're used within Dataverse.
Certification
[Microsoft Certified: Azure Data Fundamentals - Certifications](https://learn.microsoft.com/en-us/credentials/certifications/azure-data-fundamentals/?source=recommendations)
Demonstrate foundational knowledge of core data concepts related to Microsoft Azure data services.
  * Last updated on 10/13/2026


Reading mode disabled
Ask Learn is an AI assistant that can answer questions, clarify concepts, and define terms using trusted Microsoft documentation.
Please sign in to use Ask Learn.
[Sign in](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-rules#)


Table of contents  Exit editor mode
Ask Learn Ask Learn
Reading mode Table of contents [ Read in English ](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-threshold) Add to Collections Add to Plans [ Edit ](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-threshold) Copy Markdown Print
Note
Access to this page requires authorization. You can try [signing in](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-threshold#) or changing directories. 
Access to this page requires authorization. You can try changing directories. 
# Data quality thresholds
Feedback
Summarize this article for me 
Important
**Retirement of Microsoft Purview data governance capabilities only**
Microsoft Purview Unified Catalog and classic Microsoft Purview data governance capabilities (formerly Azure Purview) are being retired. **Microsoft Purview as a whole is not being retired. Microsoft Purview data security and compliance capabilities are not affected by this announcement, and Microsoft will continue investing in them.**
Microsoft is consolidating its **data governance** capabilities in Microsoft Fabric. New Microsoft Purview data governance accounts can no longer be created, and existing data governance capabilities will remain in maintenance mode through November 12, 2027.
For retirement timelines, transition guidance, and recommended next steps, see the [Microsoft Purview data governance retirement announcement](https://aka.ms/DG-Deprecation).
A data quality threshold is a predefined limit that determines whether data meets an acceptable level of quality. In simple terms, it answers the question: How good is good enough?
For example, if you run a completeness rule on a column:
  * Total records: 1,000
  * Records with values: 920
  * Completeness score: 92%


If your threshold is 90%, the data meets the expectation.
If your threshold is 95%, the data doesn't meet the expectation.
The threshold is the cutoff point that defines whether the data meets the expectation for specific use cases.
## Why thresholds matter
Different types of data require different quality expectations. For example:
  * Email address column: Might require 99–100% completeness.
  * Description column: Perhaps 80–90% is acceptable.
  * Financial transactions: Might require 100% accuracy.


Using one fixed threshold, such as 80% for everything, can be misleading, especially for critical or regulated data.
## Types of thresholds
  * Rule-level threshold: Set for each rule (for example, completeness must be ≥ 95%).
  * Data asset level threshold: Different expectations for different columns.
  * Data product level threshold: Overall score requirement.


## Configurable data quality thresholds
You can configure Data Quality thresholds to set minimum acceptable quality scores at the rule and data asset levels. Define the threshold to align quality evaluation with business criticality.
### Configure or edit the default threshold for a data asset
  1. In Microsoft Purview Unified Catalog, select **Health management** , and then select **Data quality**.
  2. Select a governance domain, select a data product, and then select a data asset.
  3. On the **Overview** page, select **Set score threshold**.
  4. Change the default threshold.
  5. Select **Save**.


### Configure the threshold for a data quality rule
  1. In Unified Catalog, select **Health management** , and then select **Data quality**.
  2. Select a governance domain, select a data product, and then select a data asset.
  3. On the **Rules** page, select **New rule**.
  4. Select the out-of-the-box rule or the custom rule, and select **Next**.
  5. Select **Score threshold** and change the default threshold value.
  6. Select **Save**.


### Edit a data quality rule threshold
  1. On the **Rules** page of a data asset, select the edit icon for a rule.
  2. From the overview, select **Score threshold**.
  3. Edit the threshold value.
  4. Select **Save**.


### Configure alerts
Set an alert to notify you when the data quality score of a data asset or rule falls below a defined threshold. When you set up or edit a rule threshold, follow these steps:
  * Set the **Alert** toggle to on.
  * At **Recipient** , add one or more users.
  * Select **Save**.


Note
If you don't configure a threshold, the default threshold values and colors are used. The default threshold score values are:
  * **Low (red)** : 0-40
  * **Medium (orange)** : 40-80
  * **High (green)** : 80-100


Important
Threshold metadata doesn't publish to Azure Data Lake Storage Gen2 or Fabric Lakehouse for self-serve analytics.
**The benefits that an organization gets from the configurable data quality threshold feature are:**
  * Enables the enterprise to align their organization with quality governance.
  * Improves trust in the data quality scores produced by Microsoft Purview Data Quality, enabling teams across the enterprise to confidently determine whether data is fit for their specific use cases.
  * Helps organizations move beyond generic quality checks and toward business-driven data quality management.
  * Supports regulatory and decision-critical use cases.
  * Reduces user or organizational confusion caused by uniform threshold evaluation.


Setting rule-level thresholds creates a clear standard for what "good" looks like. Alerts ensure you act the moment data drifts below that standard. This has several practical benefits:
  * **Early detection of issues** : Catch things like missing, inconsistent, or incorrect data before they impact reports, pipelines, or models.
  * **Reduced business risk** : Prevents bad data from driving incorrect decisions, financial errors, or compliance issues.
  * **Faster remediation** : Alerts enable teams to respond immediately instead of discovering issues days or weeks later.
  * **Accountability and governance** : Clear thresholds define ownership and expectations for data quality.
  * **Operational efficiency** : Eliminates manual monitoring and reduces reliance on ad hoc checks.
  * **Trust in data** : Consistent enforcement of quality standards increases confidence in analytics and AI outputs.


In short, **thresholds** define acceptable quality, and alerts make that standard actionable.
## Next steps
  * [Data quality scan](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-scan)


**Note:** The author created this article with assistance from AI. [Learn more](https://learn.microsoft.com/principles-for-ai-generated-content)
Reading mode disabled
## Feedback
Was this page helpful? 
Yes
Need help with this topic? 
Want to try using Ask Learn to clarify or guide you through this topic? 
Ask Learn Ask Learn
Suggest a fix? 
##  Additional resources 
  * Last updated on 11/13/2026


Ask Learn is an AI assistant that can answer questions, clarify concepts, and define terms using trusted Microsoft documentation.
Please sign in to use Ask Learn.
[Sign in](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-threshold#)

