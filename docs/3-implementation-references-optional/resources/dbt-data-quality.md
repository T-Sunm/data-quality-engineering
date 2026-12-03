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
