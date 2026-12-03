[Skip to main content](https://atlan.com/data-quality-dimensions/#main-content)
On this page Quick answer
##  Quick answer
Copy
Copy Markdown link [ View as Markdown ](https://atlan.com/data-quality-dimensions.md) [ Open in ChatGPT ](https://chatgpt.com/?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fdata-quality-dimensions.md) [ Open in Claude ](https://claude.ai/new?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fdata-quality-dimensions.md)
Data quality dimensions are measurable aspects defining how fit data is for use. The key dimensions include accuracy (correctness), completeness (no missing values), consistency (uniform across systems), timeliness (up-to-date), validity (conforms to rules), uniqueness (no duplicates), integrity (relationships maintained), reliability (trustworthy source), and relevance (meets needs). Understanding and operationalizing these dimensions ensures high-quality data for decision-making.
  * Core dimensions accuracy, completeness, consistency, and timeliness
  * Extended dimensions validity, uniqueness, integrity, reliability, relevance
  * Why they matter impact on analytics, decisions, and operational efficiency
  * Implementation guide operationalizing dimensions using metadata platforms


Show 3 more
Is your data quality AI-ready?
[ Assess Context Maturity ](https://tools.atlan.com/tools/context-maturity-assessment/?utm_source=seo&utm_medium=quick_answer_cta&utm_campaign=seo-answer-first&utm_content=seo-af-data-quality-dimensions)
### Data quality dimensions: the fundamentals[](https://atlan.com/data-quality-dimensions/#data-quality-dimensions-the-fundamentals)
AI-ready data must be quality-assured. Quality is the difference between a great agent and a useless one. Data quality dimensions are the standardized criteria that tell you whether the data feeding an agent is fit for use. These dimensions, such as accuracy, completeness, consistency, timeliness, and validity, help organizations assess the reliability and usability of their data.
Data quality dimensions serve as the yardstick by which we measure the reliability, trustworthiness, and actionability of our data. For data teams, they act as a common language to identify gaps, track improvements, and align quality with business goals.
Up next, we’ll explore the most common data quality dimensions, understand how to choose them, and discuss how to implement them in practice.
## Data quality dimensions explained[](https://atlan.com/data-quality-dimensions/#data-quality-dimensions-explained)
**Data quality dimensions** are the core attributes used to evaluate how trustworthy, usable, and effective data is for a specific purpose. They provide a framework for assessing the quality of a dataset.
Various models and frameworks identify different dimensions, but some commonly cited dimensions include completeness, consistency, validity, availability, accuracy, and timeliness, among others.
## What are the 9 key data quality dimensions?[](https://atlan.com/data-quality-dimensions/#what-are-the-9-key-data-quality-dimensions)
According to Gartner, here are the nine most commonly used dimensions:
  1. Completeness
  2. Consistency
  3. Validity
  4. Availability
  5. Non-duplication (Uniqueness)
  6. Accuracy
  7. Timeliness
  8. Precision
  9. Usability


Common data quality dimensions, according to Gartner - Source: [ Gartner. ](https://www.gartner.com/en/data-analytics/topics/data-quality)
Together, these dimensions provide a holistic view of data quality across the lifecycle—from ingestion and transformation to consumption and reporting.
Let’s explore each data quality dimension in detail.
### 1. Completeness[](https://atlan.com/data-quality-dimensions/#1-completeness)
Missing values can break analytics and delay critical business processes. [Completeness](https://atlan.com/what-is-data-completeness/) ensures that every required piece of data is available, giving a full picture and enabling confident decisions.
### 2. Consistency[](https://atlan.com/data-quality-dimensions/#2-consistency)
Inconsistencies introduce confusion and reduce trust. For instance, a CRM system might show a client’s address differently from an invoicing system, leading to confusion and potential missed opportunities.
[Consistency](https://atlan.com/data-consistency-101/) is the key to ensuring that your data aligns across systems and reports in your organization.
### 3. Validity[](https://atlan.com/data-quality-dimensions/#3-validity)
Validity is about ensuring that data fits the intended format and constraints.
It might sound basic, but consider the complexities of date formats between countries or the varied ways products might be categorized in an e-commerce database.
Valid data is standardized and structured, ensuring it can be effectively used in analyses. Invalid data (e.g., letters in phone fields) reduce usability.
### 4. Availability[](https://atlan.com/data-quality-dimensions/#4-availability)
Data should be available, easily retrieved and integrated into business processes. Even perfect data is useless if teams can’t access it in time.
### 5. Non-duplication (Uniqueness)[](https://atlan.com/data-quality-dimensions/#5-non-duplication-uniqueness)
For professionals dealing with vast databases, duplicate records can be a nightmare. They skew analysis, waste resources, and can lead to conflicting insights.
Ensuring data uniqueness means that each piece of information stands on its own merit.
### 6. Accuracy[](https://atlan.com/data-quality-dimensions/#6-accuracy)
[Accuracy](https://atlan.com/data-accuracy-101-guide/) is about ensuring that the data truly reflects reality. Professionals understand that even minor inaccuracies can have major repercussions.
Mistakes in names, IDs, or transactions degrade downstream outcomes. Imagine the implications of a financial error in a large transaction or a minor misrepresentation in a clinical trial dataset.
Accuracy ensures that decisions made based on the data will be sound.
### 7. Timeliness[](https://atlan.com/data-quality-dimensions/#7-timeliness)
Stale data can result in outdated insights and poor decision-making. For instance, outdated stock prices can lead to financial losses, while old patient records might not reflect recent diagnoses or treatments.
Timely data means that professionals can make decisions that are relevant right now.
### 8. Precision[](https://atlan.com/data-quality-dimensions/#8-precision)
Vague values (e.g., “APAC” vs. “Singapore”) reduce relevance for localized use cases. That’s why data should be recorded with the granular precision required by business processes.
### 9. Usability[](https://atlan.com/data-quality-dimensions/#9-usability)
Data should be presented in a way that makes it easy to understand and apply. Poor formatting and naming conventions slow down workflows.
## Why do data quality dimensions matter?[](https://atlan.com/data-quality-dimensions/#why-do-data-quality-dimensions-matter)
According to Gartner surveys, 59% of organizations do not measure data quality.
Data quality dimensions matter because poor data quality directly impacts decision-making, regulatory compliance, operational efficiency, and customer experience.
When teams lack a shared definition of “good data,” inconsistencies and costly mistakes follow.
## How do data quality dimensions differ from measures and metrics?[](https://atlan.com/data-quality-dimensions/#how-do-data-quality-dimensions-differ-from-measures-and-metrics)
Understanding data quality involves three distinct but related concepts: **dimensions** , **measures** , and **metrics**. Think of them as a progression from defining what good data is, to observing its current state, to tracking its performance over time.
### Data quality dimensions: What standards should good data have?[](https://atlan.com/data-quality-dimensions/#data-quality-dimensions-what-standards-should-good-data-have)
Data quality dimensions are the **qualitative categories** that define “good data.” They set the standards for how data should be. An example is completeness – is all required data present?. They provide the framework for evaluating your data’s health.
### Data quality measures: What are you observing?[](https://atlan.com/data-quality-dimensions/#data-quality-measures-what-are-you-observing)
Meanwhile, data quality measures are **quantitative** **observations** under each dimension (e.g., % of rows missing values under Completeness). They’re the raw counts or simple proportions that describe what you directly see in your data.
For example, let’s consider completeness to be the data quality dimension. The observation that ‘200 rows in a table have missing phone numbers’ is the measure. It tells you the absolute count of incomplete records for the phone number field.
### Data quality metrics: How are you tracking performance and trends?[](https://atlan.com/data-quality-dimensions/#data-quality-metrics-how-are-you-tracking-performance-and-trends)
Data quality metrics are **calculated indicators** that quantify data quality performance over time. Derived from measures, metrics usually express quality as a percentage, rate, or score, providing context and enabling comparisons. They’re what you’d typically see on dashboards.
For example, the data completeness rate for phone numbers could be 80%. This provides a clear indication of the data quality level for this specific attribute and can be tracked over time to monitor improvements or degradation.
In short:
  * **Dimensions** define quality
  * **Measures** count observed quality issues
  * **Metrics** track the performance of that quality over time


## How can you select the right data quality dimensions for your organization?[](https://atlan.com/data-quality-dimensions/#how-can-you-select-the-right-data-quality-dimensions-for-your-organization)
There’s no universal agreement on the right set of data quality dimensions for an organization. DAMA (Data Management Association) has famously documented [60 dimensions for data quality](https://www.dama-nl.org/wp-content/uploads/2020/11/3DQ-Dictionary-of-Dimensions-of-Data-Quality-version-1.2-d.d.-14-Nov-2020.pdf).
The various data quality dimensions, according to DAMA - Source: [ DAMA. ](https://kamal-ahmed.github.io/DQ-Dimensions.github.io/)
[Gartner recommends](https://www.gartner.com/en/data-analytics/topics/data-quality) picking the dimensions relevant to your use cases:
> “ _Select the data quality dimensions that are useful to your use cases and identify data quality metrics for them. There is no need to apply all of them at once, nor to apply all in the same way to all data assets_.”
So, the best way to choose the right data quality dimensions for your organization is by:
  1. Understanding which data is important
  2. Identifying the dimensions essential for that data
  3. Ensuring that the dimensions chosen can be tied to your overall business goals
  4. Establishing measures and metrics for the selected dimensions


## What is an example of a data quality dimensions framework? The 6Cs of data quality[](https://atlan.com/data-quality-dimensions/#what-is-an-example-of-a-data-quality-dimensions-framework-the-6-cs-of-data-quality)
The **6Cs of data quality** is a practical framework that helps teams structure how they evaluate, maintain, and communicate about data quality. Each “C” represents a foundational dimension that must be addressed to ensure your data is trustworthy and actionable across business workflows.
Here’s a quick overview of the 6Cs:
  1. **Correctness** : Measures whether data accurately reflects the real-world object or event it describes. In practical scenarios, data incorrectness can lead to a multitude of issues and the cascading [impact of such inaccuracies](https://atlan.com/what-is-bad-data/) could be significant, from health hazards to financial discrepancies.
  2. **Completeness** : Ensures all necessary data is present and ensures that the entire narrative your data is supposed to tell is intact. For instance, if a retailer is tracking sales transactions but fails to record all sales channels, they might miss significant insights about customer behavior.
  3. **Consistency** : Confirms data matches across systems and formats. If your marketing system and billing system show different names for the same customer, it creates confusion and erodes trust in data.
  4. **Currency** : Focuses on timeliness. Even accurate data loses value if it’s outdated. For example, stock prices from a month ago or yesterday’s weather data won’t be much help in making decisions today. Currency ensures data is up to date and relevant for current decisions.
  5. **Conformity** : Checks whether data follows predefined formats, codes, or schemas. For example, dates should be in a standard format (e.g., YYYY-MM-DD), and state names should conform to official abbreviations.
  6. **Cardinality** : Cardinality emphasizes that each record should be unique, ensuring clean, lean, and efficient databases. If your database has duplicate entries, they can skew analytical results, inflate figures, or cause redundancy in communications (like sending two copies of the same promotional email to a customer).


## What are the benefits of using data quality dimensions?[](https://atlan.com/data-quality-dimensions/#what-are-the-benefits-of-using-data-quality-dimensions)
Data quality dimensions offer practical ways to translate [data governance policies](https://atlan.com/data-governance-policy/) into tangible outcomes. Here’s how they add value:
  * **Create a common language:** Dimensions standardize how teams define and discuss data quality, eliminating ambiguity across technical and business stakeholders.
  * **Improve decision-making:** Reliable, accurate, and complete data ensures that business decisions are grounded in fact, not assumptions or flawed inputs.
  * **Increase operational efficiency:** Dimensions like consistency and availability help eliminate bottlenecks and rework caused by bad data—saving time, effort, and money across teams.
  * **Support regulatory compliance:** Ensuring validity, accuracy, and completeness is essential for meeting requirements under GDPR, HIPAA, BCBS 239, and more. Dimensions help standardize how these quality checks are applied and monitored.
  * **Provide a competitive advantage:** High-quality data is a foundational asset for analytics, AI, and innovation. By systematizing quality using dimensions, organizations can move faster and with greater confidence than competitors struggling with unreliable data.
  * **Support consistent measurement** : Dimensions act as the foundation for building meaningful metrics that can be tracked over time, supporting continuous improvement and accountability.
  * **Build trust across the organization:** A structured, dimension-led approach to data quality fosters transparency and accountability, giving data consumers more confidence in what they’re using.


## What are the challenges in maintaining data quality dimensions?[](https://atlan.com/data-quality-dimensions/#what-are-the-challenges-in-maintaining-data-quality-dimensions)
Even with well-defined data quality dimensions, organizations often struggle to maintain consistently high-quality data. Here are some of the most common challenges:
  1. **Volume and velocity of data** : Modern organizations generate massive volumes of data at high speeds. The sheer volume can overwhelm traditional [data management](https://atlan.com/data-management-101/) systems, leading to potential issues with accuracy and consistency.
  2. **Diversity of data sources** : Data often flows in from CRMs, ERPs, marketing platforms, social channels, and more. Each source may have different formats, standards, and quality levels, making it difficult to maintain consistency, completeness, and validity.
  3. **Data decay over time** : Even accurate data degrades over time, becoming outdated and irrelevant. This is called data decay. Contact details become outdated, product prices change, and business entities evolve. Without regular updates and monitoring, dimensions like accuracy and timeliness suffer.
  4. **Human error** : Manual data entry, mislabeling, and inconsistent tagging remain major sources of quality issues. These errors affect completeness, precision, and validity, often corrupting dashboards and models downstream.
  5. **Complex data relationships** : Modern data is rarely flat. It spans nested structures, joins across domains, and complex transformations. Maintaining consistency and integrity across these relationships requires sophisticated lineage tracking and metadata management.
  6. **Evolving regulatory and compliance demands** : Dimensions like completeness, accuracy, and validity are often compliance-critical. As regulations like GDPR, HIPAA, and BCBS 239 evolve, keeping quality standards aligned with legal requirements adds ongoing pressure.
  7. **Integration of new technologies** : Emerging tools ( AI/ML systems, reverse ETL platforms, and new cloud services) introduce unfamiliar data types, sources, and flows. These can break existing quality checks or introduce new vulnerabilities.
  8. **Lack of standardization** : When teams across an organization define data quality differently, alignment becomes nearly impossible. Without shared definitions for dimensions like “timeliness” or “accuracy,” teams talk past each other and quality issues persist.
  9. **Resource constraints** : Data quality initiatives often compete for time, budget, and headcount. Without dedicated roles or automation, even basic quality checks and remediations can fall by the wayside.
  10. **Low prioritization of data quality** : Despite its impact, data quality is often an afterthought and only addressed when it breaks dashboards or triggers audit failures. Organizations without a data quality culture struggle to improve in a sustained way.


Addressing these challenges requires a strategic approach that includes the implementation of robust data governance policies, continuous monitoring of data quality dimensions, and the use of advanced metadata management tools.
Metadata, in particular, is crucial as it is vital to operationalizing data quality dimensions by anchoring them to real-world context.
Metadata tells you:
  * What each data field represents (definitions, formats)
  * Where the data came from (lineage)
  * Who owns it (accountability)
  * How it’s used downstream (business impact)


Without this context, it’s hard to understand which dimensions matter most, where to apply them, or how to act on quality issues. For example, if a dashboard is showing inconsistent values, metadata can help trace the inconsistency to an upstream pipeline transformation and identify the owner to fix it.
That’s why a metadata-led data quality studio like Atlan can help.
## How does a unified data quality studio help with data quality dimensions?[](https://atlan.com/data-quality-dimensions/#how-does-a-unified-data-quality-studio-help-with-data-quality-dimensions)
A [modern data quality studio like **Atlan**](https://atlan.com/data-quality-studio/) takes the theory of dimensions and turns it into a living, integrated system by:
  * **Mapping dimensions to metadata** : Atlan connects dimensions (e.g., completeness, timeliness) directly to fields and assets using metadata tags, lineage, and glossary terms—so quality rules are both visible and context-rich.
  * **Centralizing monitoring across tools** : Atlan integrates with tools like Anomalo, Soda, and Great Expectations, providing a single control plane for one trusted view of data health. You can monitor freshness, failure rates, or duplication across dimensions and systems.
  * **Automating enforcement via metadata policies** : Atlan allows you to automatically flag invalid data or low-quality assets based on custom dimension thresholds.
  * **Routing issues to the right owner** : When a dimension fails (e.g., low uniqueness), Atlan notifies the responsible data steward through Slack, Jira, or other workflows.
  * **Tracking trust with dashboards** : Atlan’s Reporting Center lets you track coverage, failures, and business impact at a glance.


By integrating metadata, lineage, quality signals, and ownership, Atlan turns data quality dimensions from static ideas into living controls embedded across your ecosystem.
## Summing up: Turn data quality dimensions into operational advantage[](https://atlan.com/data-quality-dimensions/#summing-up-turn-data-quality-dimensions-into-operational-advantage)
Data quality dimensions lay the foundation for building trust in data across your organization. From improving decisions and compliance to streamlining operations and enabling AI, these dimensions give teams a shared language to define, track, and act on what “good data” really means.
But dimensions alone won’t solve your data quality challenges. You need the right context (metadata), the right workflows (automation), and the right culture (ownership). A metadata-led platform like Atlan bridges the gap between theory and execution—making your dimensions visible, measurable, and enforceable across every part of your stack.
## Data quality dimensions: Frequently asked questions (FAQs)[](https://atlan.com/data-quality-dimensions/#data-quality-dimensions-frequently-asked-questions-faqs)
### 1. What are data quality dimensions?[](https://atlan.com/data-quality-dimensions/#1-what-are-data-quality-dimensions)
Data quality dimensions are standardized attributes, such as accuracy, completeness, and timeliness. They’re used to assess whether data is trustworthy, usable, and fit for a specific purpose.
### 2. How do data quality dimensions differ from metrics and measures?[](https://atlan.com/data-quality-dimensions/#2-how-do-data-quality-dimensions-differ-from-metrics-and-measures)
Dimensions define what good data looks like (e.g., completeness). Measures quantify observations (e.g., 200 rows have missing values). Metrics track performance over time (e.g., 90% completeness score this month).
### 3. Why are data quality dimensions important?[](https://atlan.com/data-quality-dimensions/#3-why-are-data-quality-dimensions-important)
Data quality dimensions help data teams assess and improve the fitness of data for key business tasks, enabling better decision-making, operational efficiency, compliance, and trust across the organization.
### 4. How many data quality dimensions are there?[](https://atlan.com/data-quality-dimensions/#4-how-many-data-quality-dimensions-are-there)
There’s no universal number, but Gartner identifies nine key dimensions: completeness, consistency, validity, availability, uniqueness, accuracy, timeliness, precision, and usability.
### 5. Can you customize data quality dimensions for your organization?[](https://atlan.com/data-quality-dimensions/#5-can-you-customize-data-quality-dimensions-for-your-organization)
Yes. While standard dimensions provide a starting point, organizations often tailor them based on specific data products, domains, or regulatory requirements.
### 6. How do metadata and data lineage support data quality dimensions?[](https://atlan.com/data-quality-dimensions/#6-how-do-metadata-and-data-lineage-support-data-quality-dimensions)
Metadata provides context (what data means, where it comes from, who owns it), while lineage shows data’s journey. Together, they make it easier to enforce dimensions and trace quality issues back to their source.
### 7. How can a data quality platform like Atlan help?[](https://atlan.com/data-quality-dimensions/#7-how-can-a-data-quality-platform-like-atlan-help)
Atlan connects dimensions with metadata, automates issue detection, integrates with popular DQ tools, and routes quality tasks to the right people, turning static frameworks into active, scalable workflows.
Written by
[Emily Winks](https://www.linkedin.com/in/emily-winks/), Data Governance Expert 
18+ years in information architecture, data governance, and enterprise data management
Published 29 Aug 2023, updated 13 Jun 2025
## Bridge the context gap.Ship AI that works.
[Watch Context Studio Demo](https://atlan.com/live-demo-series-context-studio-demo-recording/?utm_source=seo&utm_medium=closing_cta_secondary&utm_campaign=seo-answer-first&utm_content=seo-af-data-quality-dimensions)


[Skip to main content](https://atlan.com/data-quality-measures/#main-content)
On this page Quick answer
##  Quick answer
Copy
Copy Markdown link [ View as Markdown ](https://atlan.com/data-quality-measures.md) [ Open in ChatGPT ](https://chatgpt.com/?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fdata-quality-measures.md) [ Open in Claude ](https://claude.ai/new?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fdata-quality-measures.md)
Data quality measures are quantitative observations that reflect the current state of data against predefined quality dimensions like completeness, accuracy, or timeliness. They help teams identify specific issues such as missing values or invalid entries, forming the diagnostic foundation for data quality improvement.
  * Accuracy measures that check data for errors against real-world values
  * Completeness measures ensuring all required data fields are present
  * Consistency measures verifying uniformity across multiple systems
  * Timeliness measures tracking data freshness and availability windows


Show 3 more
Is your data quality AI-ready?
[ Assess Context Maturity ](https://tools.atlan.com/tools/context-maturity-assessment/?utm_source=seo&utm_medium=quick_answer_cta&utm_campaign=seo-answer-first&utm_content=seo-af-data-quality-measures)
### Data quality measures: the fundamentals[](https://atlan.com/data-quality-measures/#data-quality-measures-the-fundamentals)
AI-ready data must be quality-assured. Quality is the difference between a great agent and a useless one. Data quality measures are how you put numbers on that readiness, scoring data against the dimensions an agent depends on. They are quantitative observations that reflect the current state of data against predefined quality dimensions like completeness, accuracy, or timeliness, helping teams identify specific issues such as how many rows are missing values or contain invalid entries.
Key metrics include:
  * Accuracy, which checks for errors;
  * Completeness, ensuring all required data is present; and
  * Consistency, verifying uniformity across systems.

[ Watch Context Engineering Studio Demo ](https://atlan.com/live-demo-series-context-studio-demo-recording/)
Up next, we’ll explore the most common data quality measures, understand how they’re observed, and how to implement them in practice.
## Data quality measures explained[](https://atlan.com/data-quality-measures/#data-quality-measures-explained)
Data quality measures are raw counts or percentages that answer: _What does the data look like right now?_ They’re essential for spotting quality issues early and guiding remediation and form the foundation for diagnostics, reporting, and improving trust in data-driven decisions.
Think of measures as the diagnostic layer in your data quality strategy. They tell you what’s broken, where it’s broken, and how severe the issue is. For example:
  * If 200 out of 1,000 customer records are missing phone numbers, that’s a **measure** of completeness.
  * If 45% of product IDs fail a validation rule, that’s a **measure** of validity.
  * If 300 duplicate records exist in a CRM system, that’s a **measure** of uniqueness.


### Why do data quality measures matter?[](https://atlan.com/data-quality-measures/#why-do-data-quality-measures-matter)
Data quality measures matter because they bring visibility and specificity to your data quality initiatives. They make quality issues concrete by providing actual numbers that teams can act on, rather than vague notions of “bad data.”
They help you focus on the most impactful data quality problems, thereby driving prioritization.
Lastly, data quality measures are the raw inputs that feed into performance metrics, KPIs, and trust indicators used across the business.
### How do data quality measures differ from dimensions and metrics?[](https://atlan.com/data-quality-measures/#how-do-data-quality-measures-differ-from-dimensions-and-metrics)
Data quality dimensions, measures, and metrics work together to define and track data quality, but they serve different roles:
  * **Dimensions** set the standards (e.g., completeness, accuracy). They define what “good” data looks like.
  * **Measures** are the raw counts or observations (e.g., 200 missing phone numbers). They tell you what’s wrong and where.
  * **Metrics** track performance over time (e.g., 80% completeness rate). They help you monitor trends and improvements.


Think of it this way – dimensions describe, measures detect, and metrics monitor.
**Also, read →** [Do data quality dimensions matter?](https://atlan.com/data-quality-dimensions/)
## What are the 9 key data quality measures?[](https://atlan.com/data-quality-measures/#what-are-the-9-key-data-quality-measures)
Here’s how key measures map to the [most common data quality dimensions](https://atlan.com/data-quality-dimensions/):
  1. Completeness
  2. Consistency
  3. Validity
  4. Availability
  5. Non-duplication (Uniqueness)
  6. Accuracy
  7. Timeliness
  8. Precision
  9. Usability


Let’s explore each data quality measure in detail.
### 1. Completeness[](https://atlan.com/data-quality-measures/#1-completeness)
Completeness helps in determining if any essential data is missing from the collection.
For completeness, the measure is the count of missing values in required fields. For example, 200 rows missing phone numbers out of 1,000 total records.
### 2. Consistency[](https://atlan.com/data-quality-measures/#2-consistency)
Consistency evaluates whether data is consistent across different data sources or systems.
For [consistency](https://atlan.com/data-consistency-101/), the measure is the number of conflicting values for the same entity across systems. For example, customer addresses differ in CRM vs. billing systems in 75 cases.
### 3. Validity[](https://atlan.com/data-quality-measures/#3-validity)
Validity involves data being in the proper format, within acceptable ranges, and aligned with predetermined standards. A date field containing “32/01/2023” would be invalid since there’s no 32nd day in a month.
For validity, the measure is the percentage of values that violate expected formats, types, or allowed values. For example, 5% of email addresses fail the required format validation.
### 4. Availability[](https://atlan.com/data-quality-measures/#4-availability)
Availability ensures that data can be easily accessed and is available to those who need it.
For availability, the measure is the percentage of time data is accessible to users or systems.
For example, data was accessible 99.5% of the time over the past month.
### 5. Non-duplication (Uniqueness)[](https://atlan.com/data-quality-measures/#5-non-duplication-uniqueness)
Uniqueness refers to the elimination or reduction of duplicate records. For uniqueness, the measure is the number of duplicate records found within a dataset.
For example, 120 duplicate customer IDs were detected in the CRM.
### 6. Accuracy[](https://atlan.com/data-quality-measures/#6-accuracy)
[Accuracy](https://atlan.com/data-accuracy-101-guide/) refers to the extent to which data is correct, reliable, and free from errors. For accuracy, the measure is the percentage of values that correctly reflect real-world data.
For example, 92% of product SKUs match the official master inventory list.
### 7. Timeliness[](https://atlan.com/data-quality-measures/#7-timeliness)
Timeliness assesses if data is available when it’s needed and whether it’s up-to-date. For timeliness, the measure is the percentage of records updated within an acceptable time window.
For example, 85% of transaction records were refreshed within 24 hours of the event.
### 8. Precision[](https://atlan.com/data-quality-measures/#8-precision)
For precision, the measure is the count of generalized or overly broad values that reduce usability.
For example, 300 entries list “APAC” instead of specifying a country like “Singapore” or “India.”
### 9. Usability[](https://atlan.com/data-quality-measures/#9-usability)
Data should be presented in a way that makes it easy to understand and apply. For usability, the measure is the percentage of fields that are readable, well-labeled, and documented.
For example, 65% of columns in the dataset include standardized names and clear descriptions.
## What are the benefits of tracking data quality measures?[](https://atlan.com/data-quality-measures/#what-are-the-benefits-of-tracking-data-quality-measures)
Tracking data quality measures translates abstract concepts into actionable insights. Key benefits include:
  * **Improved decision-making** : Quantitative data quality measures help teams identify exactly where quality breaks down, so decisions aren’t based on guesswork.
  * **Faster root cause analysis** : Measures help pinpoint specific tables, fields, or processes causing downstream issues.
  * **Regulatory compliance** : Measurable data quality supports audit readiness and adherence to standards like GDPR, HIPAA, or BCBS 239.
  * **Operational efficiency** : Detecting issues early through measures reduces time spent on manual cleanup and rework.
  * **Continuous improvement** : Teams can set thresholds, track improvements, and hold stakeholders accountable for measurable progress.


## What are the challenges in implementing data quality measures?[](https://atlan.com/data-quality-measures/#what-are-the-challenges-in-implementing-data-quality-measures)
Despite their value, implementing and maintaining quality measures comes with obstacles:
  * **Resistance to change** : Teams may be hesitant to adopt new quality checks that expose flaws in their data processes.
  * **Inadequate resources** : Data quality often lacks dedicated personnel, tools, or budget.
  * **Lack of clear ownership** : Without defined accountability, quality issues go unresolved.
  * **Data silos** : Quality measures lose value if they’re not consistently applied across fragmented systems.
  * **Inconsistent data standards** : Varying rules across departments make it difficult to enforce uniform measurement.
  * **Legacy systems and outdated technology** : Older systems often lack the flexibility or integration support to support automated measures.
  * **Data privacy and security concerns** : Sensitive data can’t always be accessed freely for validation and measurement.
  * **Complexity of data** : Nested structures, external data sources, and multi-domain models make measuring quality more difficult.
  * **Monitoring and measuring data quality** : Continuous tracking requires automation as manual reviews don’t scale.
  * **Skills gap** : Teams may lack the analytical or technical expertise needed to design, implement, and interpret quality measures.


Addressing these challenges requires a strategic approach that includes choosing the right data quality dimensions and ensuring that metadata is managed well.
Metadata is what gives data quality measures their meaning and context. When metadata is managed well, it turns raw measures into actionable insights for both technical and business teams.
Metadata helps by:
  * Defining field-level expectations (e.g., required fields, allowed values)
  * Tracking lineage to understand where quality breaks occur
  * Tagging data with ownership and business context
  * Identifying impacted downstream assets (like dashboards or ML models)
  * Supporting audits and compliance through traceability


Without metadata, a measure like “200 missing values” lacks clarity on what field it refers to, why it matters, or who should act.
That’s why a metadata-led data quality studio like Atlan is essential to ensuring effective data quality management in your organization.
## How does a unified data quality studio help with data quality measures?[](https://atlan.com/data-quality-measures/#how-does-a-unified-data-quality-studio-help-with-data-quality-measures)
A [unified data quality studio like Atlan](https://atlan.com/data-quality-studio/) transforms data quality measures from isolated stats into a connected, operational system. Here’s how:
  * **Connects measures to metadata** : Atlan maps quality measures to specific fields and assets using tags, lineage, and glossary terms.
  * **Centralizes monitoring** : Integrates with tools like Monte Carlo, Soda, and Great Expectations to provide a single view of quality metrics across dimensions and systems.
  * **Automates issue detection and routing** : When a measure exceeds a threshold (e.g., >10% null values), Atlan alerts the right data owner via Slack, Jira, or email.
  * **Visualizes impact** : With column-to-dashboard lineage, you can instantly see what downstream assets are affected by quality issues.
  * **Supports continuous improvement** : Dashboards and reporting centers help track historical trends, coverage, and failures across teams.


By uniting metadata, automation, and collaboration, Atlan turns static data quality measures into a living system that enforces and improves data quality at scale.
## 9 best practices to implement data quality measures[](https://atlan.com/data-quality-measures/#9-best-practices-to-implement-data-quality-measures)
Implementing data quality measures can be a challenging task, but it’s crucial for organizations to ensure reliable and accurate data for making informed decisions.
In this section, we’ll take a closer look at the best practices to implement data quality measures and how they can help organizations establish a data-driven culture.
### 1. Data governance policy[](https://atlan.com/data-quality-measures/#1-data-governance-policy)
  * Form a Data Governance Committee with representatives from various departments to oversee the development and enforcement of the policy.
  * Define roles and responsibilities related to [data management](https://atlan.com/data-management-101/), such as data owners, data stewards, and data custodians.
  * Document the processes for data collection, storage, access, sharing, and security.
  * Establish guidelines for data privacy and compliance with relevant regulations.
  * Regularly review and update the [data governance policy](https://atlan.com/data-governance-policy/) to ensure it remains relevant and effective.


### 2. Data quality framework[](https://atlan.com/data-quality-measures/#2-data-quality-framework)
  * Identify the [key dimensions of data quality for your organization](https://atlan.com/data-quality-dimensions/), such as accuracy, completeness, consistency, timeliness, and relevancy.
  * Develop a set of data quality metrics and indicators for each dimension.
  * Establish data quality goals and targets for each metric.
  * Create a process for assessing and monitoring data quality using the defined metrics and indicators.
  * Set up regular [data quality](https://atlan.com/data-quality-explained/) audits to ensure adherence to the framework.


### 3. Data stewards[](https://atlan.com/data-quality-measures/#3-data-stewards)
  * Appoint data stewards from various departments or functional areas.
  * Define the responsibilities of data stewards, such as identifying [data quality issues](https://atlan.com/data-quality-issues/), resolving them, and ensuring data adheres to the organization’s data governance policy and quality standards.
  * Provide training and support to data stewards to help them effectively perform their roles.
  * Establish communication channels for data stewards to report on data quality issues and collaborate with other stakeholders.


### 4. Data quality tools[](https://atlan.com/data-quality-measures/#4-data-quality-tools)
  * Research and evaluate data quality tools that align with your organization’s needs.
  * Implement chosen tools to automate data validation, cleansing, profiling, and enrichment.
  * Train employees on the proper usage of these tools.
  * Continuously monitor the effectiveness of the tools and make adjustments as needed.


### 5. Data catalog[](https://atlan.com/data-quality-measures/#5-data-catalog)
  * Identify the key data sources, data sets, and data elements within your organization.
  * Collect and document metadata, including data definitions, [data lineage](https://atlan.com/data-lineage-explained/), and data sources.
  * Develop a centralized, searchable data catalog to store and manage the metadata.
  * Regularly update the catalog to reflect any changes in data sources or data elements.


### 6. Data quality dashboards and reports[](https://atlan.com/data-quality-measures/#6-data-quality-dashboards-and-reports)
  * Identify key data quality metrics to monitor.
  * Design and develop data quality dashboards and reports that display these metrics.
  * Set up automated processes to regularly update the dashboards and reports with the latest data.
  * Share the dashboards and reports with relevant stakeholders to promote transparency and accountability.


### 7. Training and education[](https://atlan.com/data-quality-measures/#7-training-and-education)
  * Develop training materials and resources on data quality, data governance principles, and best practices for working with data.
  * Offer regular training sessions or workshops for employees.
  * Encourage participation in external training events, conferences, or webinars to stay up-to-date with industry best practices.
  * Include data quality and governance topics in onboarding processes for new employees.


### 8. Continuous improvement[](https://atlan.com/data-quality-measures/#8-continuous-improvement)
  * Establish a process for gathering feedback from users, data stewards, and other stakeholders on data quality processes and tools.
  * Analyze feedback and identify areas for improvement.
  * Implement changes and improvements based on feedback.
  * Regularly review and update data quality processes, tools, and metrics to ensure their effectiveness.


### 9. Collaboration and communication[](https://atlan.com/data-quality-measures/#9-collaboration-and-communication)
  * Set up regular meetings or forums for the data curation and modification team to collaborate with other stakeholders.
  * Create channels for open communication, such as chat groups, email lists, or shared project spaces.
  * Encourage a culture of openness and transparency around data quality issues and initiatives.
  * Share data quality successes and challenges with the organization to foster a data-driven culture.


**Also, read →** [Data Quality Best Practices for Accurate Insights](https://www.gartner.com/en/data-analytics/topics/data-quality)
## Summing up: Why data quality measures matter more than ever[](https://atlan.com/data-quality-measures/#summing-up-why-data-quality-measures-matter-more-than-ever)
Data quality measures are the bridge between theory and action. They quantify how well your data meets key dimensions like completeness, accuracy, and consistency, making it possible to monitor, improve, and govern data with precision.
When paired with strong metadata and a centralized trust engine like Atlan, these measures not only flag issues but also help teams resolve them quickly and track progress over time.
## Data quality measures: Frequently asked questions (FAQs)[](https://atlan.com/data-quality-measures/#data-quality-measures-frequently-asked-questions-faqs)
### 1. What are data quality measures?[](https://atlan.com/data-quality-measures/#1-what-are-data-quality-measures)
Data quality measures are quantitative observations that reflect how data performs under specific quality dimensions. For example, the number of missing values in a required field is a measure of completeness.
### 2. How are data quality measures different from metrics?[](https://atlan.com/data-quality-measures/#2-how-are-data-quality-measures-different-from-metrics)
Measures are raw counts or proportions (e.g., 200 missing values). Metrics are calculated performance indicators derived from measures (e.g., 80% completeness score). Metrics are used for trend tracking and decision-making.
### 3. How do data quality measures relate to dimensions?[](https://atlan.com/data-quality-measures/#3-how-do-data-quality-measures-relate-to-dimensions)
Dimensions are the qualitative standards (like accuracy or consistency). Measures capture how well your data conforms to these standards by counting issues or errors.
### 4. Why are data quality measures important?[](https://atlan.com/data-quality-measures/#4-why-are-data-quality-measures-important)
They allow teams to track data health, prioritize remediation, and monitor improvements. Without them, quality issues stay hidden and unaddressed.
### 5. What tools can help manage data quality measures?[](https://atlan.com/data-quality-measures/#5-what-tools-can-help-manage-data-quality-measures)
Modern tools like Atlan integrate quality measures with metadata, lineage, and workflows. They help automate monitoring, alert stakeholders, and surface issues in real time.
### 6. Who is responsible for tracking data quality measures?[](https://atlan.com/data-quality-measures/#6-who-is-responsible-for-tracking-data-quality-measures)
Data quality analysts, data stewards, and data engineers typically manage and monitor quality measures. But clear ownership and collaboration across teams are key to resolving issues.
### 7. Can data quality measures be automated?[](https://atlan.com/data-quality-measures/#7-can-data-quality-measures-be-automated)
Yes. With the right tools, you can automate profiling, rule validation, anomaly detection, and alerts, reducing manual effort and catching issues early.
### 8. What role does metadata play in data quality measures?[](https://atlan.com/data-quality-measures/#8-what-role-does-metadata-play-in-data-quality-measures)
Metadata provides the context behind every measure—what the data field represents, where it came from, who owns it, and how it’s used.
Without metadata, it’s difficult to interpret quality issues or take corrective action. Tools like Atlan use metadata to connect quality measures to business impact, ownership, and lineage.
Written by
[Emily Winks](https://www.linkedin.com/in/emily-winks/), Data Governance Expert 
18+ years in information architecture, data governance, and enterprise data management
Published 13 May 2023, updated 13 Jun 2025
## Bridge the context gap.Ship AI that works.
[Watch Context Studio Demo](https://atlan.com/live-demo-series-context-studio-demo-recording/?utm_source=seo&utm_medium=closing_cta_secondary&utm_campaign=seo-answer-first&utm_content=seo-af-data-quality-measures)


[Skip to main content](https://atlan.com/data-quality-metrics/#main-content)
On this page Quick answer
##  Quick answer
Copy
Copy Markdown link [ View as Markdown ](https://atlan.com/data-quality-metrics.md) [ Open in ChatGPT ](https://chatgpt.com/?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fdata-quality-metrics.md) [ Open in Claude ](https://claude.ai/new?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fdata-quality-metrics.md)
Data quality metrics are quantifiable indicators that track how well your data meets defined quality standards over time. They are typically expressed as percentages, ratios, or scores and provide a measurable way to monitor, compare, and improve data quality across systems, domains, or teams.
  * Completeness and accuracy ensuring no blanks and values mirror reality
  * Consistency and validity verifying alignment across systems and adherence to standards
  * Timeliness and availability checking data freshness and guaranteed access
  * Uniqueness, precision, and usability avoiding duplicates and ensuring clarity


Show 3 more
Is your data quality AI-ready?
[ Assess Context Maturity ](https://tools.atlan.com/tools/context-maturity-assessment/?utm_source=seo&utm_medium=quick_answer_cta&utm_campaign=seo-answer-first&utm_content=seo-af-data-quality-metrics)
### Data quality metrics: the fundamentals[](https://atlan.com/data-quality-metrics/#data-quality-metrics-the-fundamentals)
AI-ready data must be quality-assured. Quality is the difference between a great agent and a useless one. Data quality metrics are how you measure whether the data an agent reads actually meets your standards. They are quantifiable indicators that track how well your data meets defined quality standards, such as completeness, accuracy, or timeliness, over time.
They are typically expressed as percentages, ratios, or scores and provide a measurable way to monitor, compare, and improve data quality across systems, domains, or teams. They are the backbone of data quality dashboards and continuous improvement efforts.
The 9 data quality metrics that are universally applicable include:
  * **Completeness** to leave no room for blanks
  * **Consistency** to ensure alignment and agreement
  * **Validity** to warrant adherence to standards
  * **Availability** to guarantee timely access
  * **Uniqueness** to ascertain novelty and avoid duplicates
  * **Accuracy** to mirror real-world value
  * **Timeliness** to check preparedness and freshness
  * **Precision** to deliver the right level of detail
  * **Usability** to make data easy to understand and apply


Up next, we’ll explore the essential data quality metrics, understand how they’re measured, and how to implement them in practice.
## Data quality metrics explained[](https://atlan.com/data-quality-metrics/#data-quality-metrics-explained)
Data quality metrics are standards used to evaluate the quality of a dataset. They’re like a health check for your data. These metrics help in tracking changes to [data quality](https://atlan.com/data-quality-explained/) whenever it moves, gets cleaned, transforms, or gets stored in new systems.
Unlike raw observations (measures), metrics standardize and contextualize these observations to track performance over time.
For example, if 200 out of 1,000 records are missing phone numbers, the data completeness metric would be **80%**. This percentage makes it easy to benchmark against goals, compare across datasets, or detect quality decay.
### Why do data quality metrics matter?[](https://atlan.com/data-quality-metrics/#why-do-data-quality-metrics-matter)
Data quality metrics matter because they translate abstract quality goals into measurable outcomes. They provide a clear, quantifiable way to track how well your data meets expectations and where it’s falling short.
> Did you know that poor data quality can adversely impact your organization? 👀You may witness:- Decreased efficiency in operations.- Lower accuracy of analytics and insights.- Compromised decision-making.- Reduced customer satisfaction.- Increased costs.
> — MarkovML (@markov_ml) [May 16, 2023](https://twitter.com/markov_ml/status/1658341699528318977?ref_src=twsrc%5Etfw)
Here’s why they’re essential:
  * **Preserve data integrity** : Metrics help ensure your data remains trustworthy and untampered as it moves through pipelines.
  * **Ensure data consistency across systems** : Measuring discrepancies between sources reveals integration issues before they create downstream confusion.
  * **Support regulatory compliance** : Many frameworks (e.g., GDPR, HIPAA, BCBS 239) require you to document and monitor data quality. Metrics provide the evidence you need to prove compliance.
  * **Improve decision-making** : When you know which data is reliable and which isn’t, you can route insights accordingly or exclude problematic sources.
  * **Support accountability** : They help assign responsibility by showing which teams or systems are linked to recurring quality issues.
  * **Enable continuous improvement** : Metrics let you track trends over time, so you can spot degradation early and measure the impact of improvements.
  * **Justify investments** : Data leaders can use metrics to demonstrate how poor data quality affects revenue, compliance, or efficiency, building the case for better tooling or headcount.
  * **Power automation and alerts** : Threshold-based metrics can trigger alerts or remediation workflows when quality dips below acceptable levels.


Without metrics, data quality is an aspiration. With them, it becomes a measurable, accountable business function.
### How do data quality metrics differ from dimensions and measures?[](https://atlan.com/data-quality-metrics/#how-do-data-quality-metrics-differ-from-dimensions-and-measures)
**Data quality metrics** are calculated indicators that quantify data quality performance over time, typically expressed as percentages or rates (e.g., 80% completeness rate).
They are derived from **data quality measures** , which are raw, quantitative observations of data issues (e.g., 200 missing phone numbers).
**Also, read →** [What are data quality measures?](https://atlan.com/data-quality-measures/)
Both measures and metrics relate back to **data quality dimensions** , which are the overarching qualitative categories defining what “good data” looks like (e.g., completeness, accuracy). In essence, dimensions define, measures count, and metrics track.
**Also, read →** [Do data quality dimensions matter?](https://atlan.com/data-quality-dimensions/)
## What are the 9 key data quality metrics?[](https://atlan.com/data-quality-metrics/#what-are-the-9-key-data-quality-metrics)
There’s no one-size-fits-all when it comes to data quality metrics. Different data types require different metrics to gauge their quality accurately.
For example, numerical data might need precision and outlier detection, while textual data might require spelling accuracy and readability scores.
Let’s explore the specific details of each of the nine metric types mentioned at the beginning of the article:
Here’s how key metrics map to the [most common data quality dimensions](https://atlan.com/data-quality-dimensions/):
  1. Completeness
  2. Consistency
  3. Validity
  4. Availability
  5. Non-duplication (Uniqueness)
  6. Accuracy
  7. Timeliness
  8. Precision
  9. Usability


Let’s explore each data quality metric in detail.
### 1. Completeness to leave no room for blanks[](https://atlan.com/data-quality-metrics/#1-completeness-to-leave-no-room-for-blanks)
Completeness refers to the degree to which all required data is available in the data asset. This metric tells you how much essential data is absent. For instance, if 80 out of 1,000 records are missing email addresses, your completeness rate is 92%.
Here is a table listing methods that ensure completeness.  
| **Method**  | **Description**  |  
| --- | --- |  
| Null check  | Find and fill empty or null data points in the dataset.  |  
| Coverage check  | Make sure your data covers all necessary dimensions of the entity it represents.  |  
| Missing value analysis  | Identify patterns in missing data to find systematic data collection issues.  |  
| Data imputation  | Fill in missing data based on various strategies like mean, median, mode, or predictive modeling.  |  
| Cross-reference check  | Compare your data with a trusted source to identify any missing elements.  |  
| Cardinality check  | Assess if the number of unique values in a field matches expectations.  |  
| Data sufficiency verification  | Ensure you have enough data to support your analysis and conclusions.  |  
| Business rule confirmation  | Verify that all business rules or conditions are met in the data collection process.  |  
**Null/Not null check: A common method to measure completeness**
The Null/Not Null check targets empty or null values in your dataset, identifying gaps that could compromise the validity of your analysis.
Here’s a step-by-step process to conduct a Null/Not Null check:
  1. **Identify your dataset** : Choose the dataset you want to inspect.
  2. **Define your null hypothesis** : Decide what it means for your data to be null.
  3. **Prepare your tools** : Use a data analysis tool like Python, R, or Excel.
  4. **Scan each field** : Check each field in your dataset to see if there are any null values.
  5. **Record null locations** : Note the locations of any null values.
  6. **Analyze the pattern** : Look for patterns in the occurrence of nulls and their causes.
  7. **Decide how to handle null** : Choose how to handle null values by deciding whether to replace, eliminate, or keep them.
  8. **Take action** : Put your choice for how to handle null values into practice.
  9. **Verify the changes** : Make sure your action was appropriately implemented.
  10. **Document your process** : List the steps you took so you may refer to them later or apply them to different datasets.


### 2. Consistency to ensure alignment and agreement[](https://atlan.com/data-quality-metrics/#2-consistency-to-ensure-alignment-and-agreement)
[Consistency](https://atlan.com/data-consistency-101/) is about making sure your data is standardized across different platforms, systems, and even within the same dataset.
This metric measures how often a single data point (like a customer ID) appears with conflicting values across sources (e.g., CRM vs. ERP). A lower percentage signals mismatches.
The following table covers the methods typically employed to ensure consistency.  
| **Method**  | **Description**  |  
| --- | --- |  
| Cross-system check  | Compare data across different systems. They should match.  |  
| Standardization  | Maintain uniform data formats. For instance, date fields should follow one format throughout.  |  
| Data deduplication  | Remove duplicate data entries to avoid confusion and inconsistency.  |  
| Business rule check  | Ensure data complies with the rules or constraints defined by your business requirements.  |  
| Harmonization  | Align disparate data representations to achieve uniformity.  |  
| Entity resolution  | Identify and link different representations of the same entity within or across datasets.  |  
| Temporal consistency check  | Check if data maintains logical order and sequencing over time.  |  
**Cross-system check: A common method to measure consistency**
A cross-system check involves comparing the same data points across different systems or platforms and examining them for discrepancies. It flags disparities and enables corrective action.
Here’s a step-by-step process to conduct a cross-system check:
  1. **Identify systems** : Determine which systems hold the data you want to compare.
  2. **Choose data points** : Pick key data points that are common to these systems.
  3. **Establish a baseline** : Decide which system will serve as the standard or baseline for comparison.
  4. **Collect data** : From each system, extract the chosen data points.
  5. **Compare** : Match the same data points across systems. Look for discrepancies.
  6. **Record differences** : If you spot differences, document them. This record helps pinpoint inconsistencies.
  7. **Analyze differences** : Understand why the differences exist. This might involve checking data entry procedures or system updates.
  8. **Resolve differences** : Plan how to align inconsistent data. This could mean changing data collection or updating processes.
  9. **Implement changes** : Carry out the changes in each system or adjust the way data is handled.
  10. **Monitor consistency** : After implementing changes, keep monitoring data consistency across systems over time.


### 3. Validity to warrant adherence to standards[](https://atlan.com/data-quality-metrics/#3-validity-to-warrant-adherence-to-standards)
Validity checks if data follows set rules, like a specific format or range. This data quality metric assesses whether data entries conform to the expected type, range, or format. For example, all phone numbers must follow a specified pattern (e.g., +1-XXX-XXX-XXXX).
The methods listed in the table below help in measuring validity checks.  
| **Method**  | **Description**  |  
| --- | --- |  
| Format checks  | Checks if the data matches the expected format.  |  
| Range checks  | Confirms data falls within a specific range.  |  
| Existence checks  | Makes sure data is present where required.  |  
| Consistency checks  | Verifies data is uniform across all sources.  |  
| Cross-reference Checks  | Compares data with another reliable source for confirmation.  |  
| Logical checks  | Reviews data to see if it makes sense. For example, a customer’s age can’t be negative.  |  
**Format check: A common method to measure validity**
A format check ensures that each data field adheres to the expected pattern or format (like YYYY-MM-DD for dates or a 10-digit numeric phone number).
Here’s a step-by-step guide to conduct a format check:
  1. **Define expected format** : Specify what the correct format should be for each field (e.g., phone number = 10 digits).
  2. **Select target fields** : Identify which fields need format validation.
  3. **Build or choose a regex rule** : Use regular expressions to define the valid structure (e.g., `^d{10}$` for phone).
  4. **Scan data** : Run the regex against each record to flag invalid entries.
  5. **Count and report** : Calculate the number of valid vs. invalid entries.
  6. **Investigate outliers** : Review the malformed entries for source issues.
  7. **Correct errors** : Apply transformations or escalate remediation.
  8. **Monitor ongoing validity** : Set up automated validation as part of your data pipeline.
  9. **Document rules** : Ensure format checks are standardized across datasets and teams.


### 4. Availability to guarantee timely access[](https://atlan.com/data-quality-metrics/#4-availability-to-guarantee-timely-access)
Availability measures whether data is accessible when needed, especially for critical workflows and decision-making. This metric evaluates how often data is missing from required systems or is inaccessible due to outages, delays, or permission issues.
For instance, if a report fails 3 times out of 30 due to missing or unavailable data sources, the data availability rate is 90%.
Here is a table listing common methods to ensure availability:  
| **Method**  | **Description**  |  
| --- | --- |  
| Data pipeline monitoring  | Tracks whether data pipelines complete successfully and on time.  |  
| Uptime/downtime tracking  | Measures system or dataset availability using SLAs.  |  
| Access audit logs  | Analyzes who accessed which data and whether access was blocked.  |  
| Latency measurement  | Measures how long it takes for data to be ready after it's ingested.  |  
| Permissions check  | Verifies if users have access to necessary datasets.  |  
| Data freshness monitoring  | Ensures datasets are refreshed at expected intervals.  |  
| SLA compliance tracking  | Tracks whether data meets defined service-level agreements.  |  
**Data pipeline monitoring: A common method to measure availability**
Monitoring the success and timeliness of data pipeline runs helps ensure that data is consistently available when needed.
**Step-by-step to monitor data pipeline availability:**
  1. **Define critical pipelines** : Identify pipelines whose output is essential for daily operations or reporting.
  2. **Set success criteria** : Define what constitutes a successful run (e.g., no errors, completed within X minutes).
  3. **Track execution status** : Log every pipeline run, including success/failure, time taken, and errors.
  4. **Alert on failures** : Set up automatic notifications when a pipeline fails or exceeds latency thresholds.
  5. **Analyze failure patterns** : Identify recurring issues—delays, dependencies, infrastructure problems.
  6. **Escalate to owners** : Route alerts to responsible teams for investigation.
  7. **Document SLA thresholds** : Clearly define acceptable limits for delays or failures.
  8. **Review regularly** : Conduct post-mortems and tune systems for improved reliability.


### 5. Uniqueness to ascertain novelty and avoid duplicates[](https://atlan.com/data-quality-metrics/#5-uniqueness-to-ascertain-novelty-and-avoid-duplicates)
Uniqueness in data points ensures they only exist once in the system. Here’s a table covering popular methods that ensure data uniqueness.  
| **Method**  | **Description**  |  
| --- | --- |  
| Deduplication  | Removes identical entries from the dataset.  |  
| Key constraint  | Enforces unique keys in a database to prevent duplicate entries.  |  
| Record matching  | Finds and merges similar records based on set rules.  |  
| Data cleansing  | Removes duplicates through a process of checking and correcting data.  |  
| Normalization  | Minimizes data duplication by arranging data in tables.  |  
| Fuzzy matching  | Uses logic that looks for patterns to detect non-identical duplicates.  |  
**Key constraint: A common method to measure uniqueness**
The key constraint method is often used to avoid duplicates before they enter the system.
In databases, unique keys are defined to ensure that no two records or entries are the same. This means every entry must be unique, stopping duplicates right at the gate.
With key constraints, you can maintain the quality of your data and keep your system efficient.
Here’s a step-by-step process for the key constraint method:
  1. **Identify your data** : Know the data you’re working with.
  2. **Choose your key** : Select a unique field. This could be an ID, email, or something else unique.
  3. **Set key constraint** : In your database, set this field as the unique key.
  4. **Verify the constraint** : Make sure your database rejects duplicate entries for this field.
  5. **Input data** : Start entering your data. The system should now prevent duplicates.
  6. **Monitor and test** : Regularly try adding duplicates to make sure the constraint is still working.
  7. **Handle errors** : If a duplicate slips through, have a plan. You could either delete it or update the original.
  8. **Review the constraint** : Check if the field still serves as a good unique key over time. If not, you may need to adjust.
  9. **Document your process** : Write down your steps, errors, and adjustments. This record can guide you in future data management tasks.


### 6. Accuracy to mirror real-world value[](https://atlan.com/data-quality-metrics/#6-accuracy-to-mirror-real-world-value)
[Accuracy](https://atlan.com/data-accuracy-101-guide/) is a vital data quality metric that evaluates whether data is correct and free from error. There are several methods that can help you ensure accuracy, as mentioned in the table below.  
| **Method**  | **Description**  |  
| --- | --- |  
| Equality check  | Compare the original and transformed data field by field. The values should match.  |  
| Validation rules  | Set conditions that data must meet like an age field can’t exceed 120 or go negative.  |  
| Data profiling  | Use statistical methods to find errors within the data.  |  
| Reference data check  | Cross-check data values with a trusted external source to ensure data values are correct and consistent.  |  
| Completeness check  | Verify that all expected data is present. The absence of data can lead to inaccurate results.  |  
| Consistency check  | Ensure that data is consistent across all systems. Inconsistent data can lead to wrong conclusions.  |  
| Uniqueness check  | Make sure there are no unnecessary data duplications in the dataset. Duplicate data can lead to misleading analytics.  |  
| Timeliness check  | Make sure the data is relevant and up-to-date. Outdated data may not reflect current trends or situations.  |  
Let’s explore one such method — equality check.
**Equality check: A common method to measure accuracy**
Equality check is a method where we compare the original data (source) with the transformed data (target) for each field. This helps us see if the values remain consistent and correct.
Here’s a step-by-step process to conduct an equality check:
  1. **Identify the source and target data** : Determine which datasets you are comparing — a source (original data) and a target (data that’s moved or transformed).
  2. **Align data fields** : Make sure you’re comparing the same data fields or elements in each data asset.
  3. **Formulate equality conditions** : Define what constitutes “equal” data points. This may be an exact match or within a tolerance range, based on your data type.
  4. **Perform the check** : Use tools or scripts to compare each data point in the source and target datasets.
  5. **Document any discrepancies** : Make a record of any mismatches you discover. This is crucial for identifying patterns or recurring issues.
  6. **Analyze disparities** : Examine the reasons behind any disparities. It can be the result of problems with data transformation, data entry mistakes, or technical difficulties.
  7. **Correct discrepancies** : Make the appropriate adjustments to clear up the errors. This can entail updating data or modifying problematic procedures.
  8. **Revalidate data** : After making corrections, perform the equality check again to ensure that the issues have been resolved.
  9. **Monitor over time** : Regularly repeat this process as data changes over time.


### 7. Timeliness to check preparedness and freshness[](https://atlan.com/data-quality-metrics/#7-timeliness-to-check-preparedness-and-freshness)
Timeliness checks if your data is up-to-date and ready when needed.
The following table lists the most popular methodologies for ensuring timeliness.  
| **Methodology**  | **Description**  |  
| --- | --- |  
| Real-time monitoring  | Allows instant tracking of data as it moves through pipelines.  |  
| Automated alerts  | Sends notifications when there are significant delays or failures.  |  
| Scheduled jobs  | Runs data jobs at optimal times to avoid bottlenecks and improve flow.  |  
| Load balancing  | Distributes data jobs across systems to prevent overload and ensure swift processing.  |  
| Parallel processing  | Uses multiple cores or servers to process data simultaneously, improving speed.  |  
| Data partitioning  | Divides data into smaller, more manageable parts, speeding up processing time.  |  
| Late arrival handling  | Implements strategies to manage late-arriving data, such as using default placeholders.  |  
**Real-time monitoring: A common method to measure timeliness**
Real-time monitoring tracks data movement through pipelines instantly so that you can visualize data flow. With real-time monitoring, you can spot delays or disruptions quickly. So, if a job fails or takes too long, you’ll know right away.
Here’s a step-by-step process for real-time monitoring:
  1. **Define objectives** : Identity what data or processes you need to monitor. This could be a data flow, job completion, or error detection.
  2. **Choose tools** : Pick a real-time monitoring tool that suits your needs. This could be an in-house tool or a third-party solution.
  3. **Configure the tool** : Install and set up the monitoring tool in your environment. This configuration entails defining the data or procedures that the instrument should monitor.
  4. **Customize alerts** : Specify what counts as a problem or a delay. Create alerts for these occurrences so that you are informed right away.
  5. **Test the system** : Test the monitoring tool to see if it performs as planned. Make sure it can correctly identify and report problems.
  6. **Start monitoring** : With your tool configured and tested, begin monitoring your data or processes in real time. Be alert to any issues or delays that surface.
  7. **Evaluate and modify** : Periodically review the performance of your monitoring system. Simplify or refine configurations and alert settings as needed. This continual adjustment ensures that your tool remains effective and relevant.


### 8. Precision to deliver the right level of detail[](https://atlan.com/data-quality-metrics/#8-precision-to-deliver-the-right-level-of-detail)
**Precision** refers to the level of detail and granularity in data values.
For example, a customer location listed as “Asia” is far less precise than “Mumbai, India.” If 60 out of 500 records use generalized values like region or continent instead of city-level detail, your precision rate is 88%.
Here’s a table listing methods that help ensure precision:  
| **Method**  | **Description**  |  
| --- | --- |  
| Granularity checks  | Evaluate whether data is captured at the required level of detail.  |  
| Domain-specific pattern check  | Verify values follow precise formats relevant to the business (e.g., GPS vs. city names).  |  
| Data normalization  | Convert vague terms into standard, specific representations.  |  
| Controlled vocabulary enforcement  | Restrict input to predefined values with sufficient precision.  |  
| Completeness of subfields  | Check whether all parts of a multi-field element (e.g., address) are populated.  |  
| Audit of default values  | Identify and reduce use of placeholder or generic entries (e.g., “Unknown”).  |  
**Granularity check: A common method to measure precision**
A granularity check ensures that data is captured at the level of detail necessary for its intended purpose—such as ensuring “product category” isn’t stored instead of “product SKU.”
Here’s a step-by-step walkthrough to conduct a granularity check:
  1. **Define required precision** : Clarify the expected detail (e.g., city vs. country, SKU vs. product category).
  2. **Identify key fields** : Focus on attributes where loss of precision affects business outcomes.
  3. **Scan for vague values** : Use pattern matching to flag generic entries (e.g., “APAC”, “Unknown”, “Default”).
  4. **Quantify impact** : Count how many records fall below the desired precision level.
  5. **Analyze context** : Understand if precision is missing due to data entry, system limits, or legacy issues.
  6. **Set correction rules** : Where feasible, enrich or replace vague data using authoritative sources.
  7. **Monitor ongoing quality** : Build alerts for future vague values and track improvements over time.


### 9. Usability to make data easy to understand and apply[](https://atlan.com/data-quality-metrics/#9-usability-to-make-data-easy-to-understand-and-apply)
**Usability** refers to how easily data can be accessed, interpreted, and applied by its intended users. Even if data is accurate and complete, it’s not truly valuable unless it’s understandable and usable in real-world decision-making.
For example, 40 out of 500 product entries contain non-standard codes or unclear field names that confuse users. That brings the usability rate to 92%.
Here’s a table of methods commonly used to measure and improve usability:  
| **Method**  | **Description**  |  
| --- | --- |  
| Naming convention checks  | Ensure column and table names follow clear, human-readable standards.  |  
| Label audits  | Validate that fields have business-friendly labels (e.g., "Date of Purchase" vs. "dop").  |  
| Field clarity reviews  | Identify fields with ambiguous meanings and clarify them via glossary or tooltips.  |  
| Data formatting validation  | Check for consistent units, date formats, currencies, etc. across records.  |  
| Business glossary mapping  | Map technical terms to business terms using a centralized glossary.  |  
| Redundancy detection  | Identify overlapping or unused fields that reduce data clarity.  |  
| Metadata enrichment  | Add contextual metadata (description, owner, usage notes) to make data self-explanatory.  |  
**Naming convention check: A common method to measure usability**
A naming convention check ensures that data assets (tables, columns, fields) are labeled in a way that’s meaningful to both technical and business users.
Here’s a step-by-step guide to conduct a naming convention check:
  1. **Define standards** : Establish a naming convention guide (e.g., use camelCase, include units, avoid abbreviations).
  2. **Extract metadata** : Use metadata tools to list all field names across critical datasets.
  3. **Compare against rules** : Flag names that violate your standard (e.g., cryptic names like “`fld_1`”).
  4. **Engage domain owners** : Collaborate with data stewards and domain experts to suggest replacements.
  5. **Implement updates** : Rename columns and update documentation or glossaries where applicable.
  6. **Educate teams** : Communicate updated standards across teams to promote adoption.
  7. **Automate future checks** : Use a metadata control plane or linter to catch future violations automatically.


## Other data quality metrics to consider[](https://atlan.com/data-quality-metrics/#other-data-quality-metrics-to-consider)
Domain-specific data quality metrics consider unique characteristics, requirements, and challenges of different domains and provide a targeted assessment of data quality.
Let’s look at a few domain-specific data quality metrics relevant to:
  * Specific industries, such as high-frequency trading and telecommunications
  * Specific data types, such as geospatial, time-series, and graph data


### High-frequency trading[](https://atlan.com/data-quality-metrics/#high-frequency-trading)
  * **Latency** : Determines how long it takes to analyze data after it is generated in order to allow for timely execution.
  * **Data integrity** : Assesses the accuracy and dependability of the trading data.
  * **Order synchronization** : Examines the accuracy of order data when used with various trading platforms.


### Telecommunications[](https://atlan.com/data-quality-metrics/#telecommunications)
  * **Call drop rate** : Measures the percentage of dropped calls to assess network reliability.
  * **Voice clarity** : Evaluates the clarity and quality of voice communication.
  * **Signal strength** : Assesses the strength and coverage of the network signal.


### Geospatial data[](https://atlan.com/data-quality-metrics/#geospatial-data)
  * **Spatial accuracy** : Determines how well borders and locations are located.
  * **Attribute consistency** : Measures the degree to which attribute data from various sources is consistent.
  * **Topology validation** : Determines whether the geometric connections between spatial entities are accurate.


### Time-series data[](https://atlan.com/data-quality-metrics/#time-series-data)
  * **Data completeness** : Determines whether all necessary data points exist within a certain time frame.
  * **Temporal consistency** : Determines how consistently data values change over time.
  * **Data granularity** : Assesses the level of detail and precision of time-series data.


### Graph data[](https://atlan.com/data-quality-metrics/#graph-data)
  * **Connectivity** : Measures the presence and accuracy of relationships between entities in the graph.
  * **Graph integrity** : Evaluates the correctness and validity of the graph structure.
  * **Centrality measures** : Assesses the importance and influence of nodes within the graph.


**Also, read →** [An implementation guide for data quality measures](https://atlan.com/data-quality-measures/)
## What role does metadata play in tracking data quality metrics?[](https://atlan.com/data-quality-metrics/#what-role-does-metadata-play-in-tracking-data-quality-metrics)
Metadata is the connective tissue that gives your data quality metrics meaning and context.
Without it, even the most precise metric—say, “completeness score = 92%”—doesn’t tell you _what’s missing, where it’s missing, or who’s responsible for fixing it._
Here’s how metadata strengthens data quality metrics:
  * **Contextual clarity:** Metadata tells you what each field represents, its expected format, and business meaning. This is crucial for interpreting whether a low validity score is a real issue or just noise.
  * **Lineage visibility:** You can trace where the metric applies across upstream and downstream systems. This helps locate the exact pipeline, job, or transformation that introduced a data issue.
  * **Ownership assignment:** Good metadata systems link data assets to responsible individuals or teams, enabling clear accountability for metrics that fall below thresholds.
  * **Business impact mapping:** With metadata, you can see which reports, dashboards, or regulatory filings depend on assets with poor quality. This helps you prioritize what to fix first.
  * **Glossary alignment:** Metrics can be tagged and tracked against consistent business definitions, ensuring everyone evaluates data quality the same way.


In short, metadata turns raw metric numbers into actionable, business-relevant signals.
## How does a data quality studio like Atlan make metrics actionable?[](https://atlan.com/data-quality-metrics/#how-does-a-data-quality-studio-like-atlan-make-metrics-actionable)
A metadata-led [data quality studio like Atlan](https://atlan.com/data-quality-studio/) embeds data quality metrics across your actual workflows. Here’s how:
  * **Connects metrics to metadata:** Atlan maps quality metrics directly to data assets, glossary terms, and lineage graphs, so that every score comes with its context, owner, and downstream impact.
  * **Lineage overlays** : You can view rule status inline across lineage and search, so impact is obvious at a glance.
  * **Smart scheduling** : Run checks on a CRON, on-demand, or whenever fresh data lands
  * **Centralized quality monitoring:** Atlan integrates with tools like Anomalo, Great Expectations, and Soda, unifying metric signals in a single pane of glass with real-time visibility.
  * **360o quality** : Atlan pulls upstream quality signals from Monte Carlo, Soda, Anomalo, and more for a 360° quality view.
  * **Routes issues to owners** : When a metric fails, Atlan sends alerts via Slack, Jira, or email to the relevant steward. So, you get instant notifications that pinpoint what broke, why, and who’s affected.
  * **Tracks and reports trust:** Atlan’s Reporting Center helps you visualize data quality trends over time, tie them to business KPIs, and report progress to leadership.


By combining metadata, automation, and collaboration, Atlan turns your data quality metrics into a living part of how your teams work every day.
## Data quality metrics: From observation to optimization[](https://atlan.com/data-quality-metrics/#data-quality-metrics-from-observation-to-optimization)
Data quality metrics transform vague concerns about “bad data” into concrete, measurable indicators you can monitor and improve over time.
By linking each metric to a specific dimension (completeness, accuracy, or timeliness), you give teams a shared language for identifying issues, prioritizing fixes, and tracking progress.
Paired with metadata and automated data quality platforms like Atlan, these metrics help you understand where, why, and how to take action. As a result, you get cleaner pipelines, better decisions, and a more trustworthy data ecosystem.
## Data quality metrics: Frequently asked questions (FAQs)[](https://atlan.com/data-quality-metrics/#data-quality-metrics-frequently-asked-questions-faqs)
### 1. What is a data quality metric?[](https://atlan.com/data-quality-metrics/#1-what-is-a-data-quality-metric)
A data quality metric is a calculated value that quantifies the performance of data against a specific quality dimension, such as completeness or accuracy. It typically appears as a percentage, rate, or score.
### 2. How do metrics differ from measures and dimensions?[](https://atlan.com/data-quality-metrics/#2-how-do-metrics-differ-from-measures-and-dimensions)
Dimensions define what good data looks like (e.g., accuracy), measures count data issues (e.g., 80 missing records), and metrics track performance over time (e.g., 92% completeness rate).
### 3. Why are data quality metrics important?[](https://atlan.com/data-quality-metrics/#3-why-are-data-quality-metrics-important)
Data quality metrics are essential for ensuring reliable and actionable insights. They help organizations avoid costly errors, improve decision-making, and maintain compliance with regulatory standards.
### 4. What are the most common metrics for data quality?[](https://atlan.com/data-quality-metrics/#4-what-are-the-most-common-metrics-for-data-quality)
The most common metrics include accuracy, completeness, consistency, timeliness, validity, availability, uniqueness, precision, and usability.
### 5. How do data quality metrics improve business performance?[](https://atlan.com/data-quality-metrics/#5-how-do-data-quality-metrics-improve-business-performance)
By tracking data quality metrics, businesses can reduce errors, enhance operational efficiency, and make informed decisions. High-quality data leads to better customer experiences, optimized processes, and increased profitability.
### 6. How can data quality metrics help in compliance auditing?[](https://atlan.com/data-quality-metrics/#6-how-can-data-quality-metrics-help-in-compliance-auditing)
Data quality metrics ensure that data complies with industry regulations and standards. Metrics like validity and accuracy play a crucial role in preparing for compliance audits by highlighting areas that require improvement.
### 7. What role does metadata play in tracking data quality metrics?[](https://atlan.com/data-quality-metrics/#7-what-role-does-metadata-play-in-tracking-data-quality-metrics)
Metadata provides essential context—like lineage, ownership, and usage—that helps you understand where metrics apply, trace the root cause of quality issues, and assign accountability for remediation.
Written by
[Emily Winks](https://www.linkedin.com/in/emily-winks/), Data Governance Expert 
18+ years in information architecture, data governance, and enterprise data management
Published 27 May 2023, updated 13 Jun 2025
## Bridge the context gap.Ship AI that works.
[Watch Context Studio Demo](https://atlan.com/live-demo-series-context-studio-demo-recording/?utm_source=seo&utm_medium=closing_cta_secondary&utm_campaign=seo-answer-first&utm_content=seo-af-data-quality-metrics)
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




[Skip to main content](https://atlan.com/know/data-quality-rules/#main-content)
On this page Quick answer
##  Quick answer
Copy
Copy Markdown link [ View as Markdown ](https://atlan.com/know/data-quality-rules.md) [ Open in ChatGPT ](https://chatgpt.com/?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fknow%2Fdata-quality-rules.md) [ Open in Claude ](https://claude.ai/new?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fknow%2Fdata-quality-rules.md)
Data quality rules are standardized criteria used to validate if data is fit for purpose. They act as "automated checkpoints" within your pipelines, preventing bad data from entering downstream applications. Organizations use these rules to automatically check data against business requirements before being used in analytics or AI.
  * Business-centric: Each rule connects to specific business requirements like "customer emails must contain @ symbol" or "order dates cannot be in the future".
  * Measurable outcomes: Each rule must produce a binary "Pass/Fail" result to allow for automated quality scoring.
  * Automated and proactive: Rules should be embedded directly into data pipelines to catch errors before they impact downstream systems.
  * Context-aware: Logic must adapt to the field's importance (e.g., a null value is critical for "Customer ID" but optional for "Middle Name").
  * Traceable: When a rule fails, it must provide sufficient metadata to pinpoint the exact source of the error for rapid remediation.
  * Scalable enforcement: Modern platforms apply rules across entire data domains using metadata tags rather than manual configuration.
  * Collaborative ownership: Data producers and consumers co-create rules through contracts that align expectations, and document definitions centrally.


Show 6 more
Is your data quality AI-ready?
[ Assess Context Maturity ](https://tools.atlan.com/tools/context-maturity-assessment/?utm_source=seo&utm_medium=quick_answer_cta&utm_campaign=seo-answer-first&utm_content=seo-af-know-data-quality-rules)
## Data quality rules at a glance[](https://atlan.com/know/data-quality-rules/#data-quality-rules-at-a-glance)  
| Dimension  | Rule Definition  | Practical Example  |  
| --- | --- | --- |  
| **Accuracy**  | Does the data reflect the real-world entity?  | Latitude/Longitude must fall within specific country borders.  |  
| **Completeness**  | Are all required fields populated?  | Every ‘Lead’ record must have an ‘Email’ or ‘Phone Number’.  |  
| **Consistency**  | Does the data match across different systems?  | ‘Product_ID’ in the CRM must match ‘SKU’ in the ERP.  |  
| **Validity**  | Does the data follow a specific format?  | ‘US_Zip_Code’ must be exactly 5 or 9 numeric digits.  |  
| **Uniqueness**  | Are there any duplicate records?  | No two ‘User’ records can share the same ‘Social_Security_Number’.  |  
| **Timeliness**  | Is the data sufficiently up-to-date?  | ‘Stock_Price’ must have been updated within the last 60 seconds.  |  
## What are data quality rules and why do they matter?[](https://atlan.com/know/data-quality-rules/#what-are-data-quality-rules-and-why-do-they-matter)
AI-ready data must be quality-assured. Quality is the difference between a great agent and a useless one. Data quality rules are how you enforce that quality at the level of individual fields and relationships. They are the programmable “contracts” that define what high-performance data looks like for your business, specifying acceptable values, formats, relationships, and constraints that data must satisfy to be considered trustworthy.
Data quality rules are the primary defense against data downtime and the erosion of trust across the information ecosystem. By codifying business requirements into automated logic, these rules turn abstract “governance” into a tangible, measurable asset.
### The financial and operational cost of bad data[](https://atlan.com/know/data-quality-rules/#the-financial-and-operational-cost-of-bad-data)
[Data quality](https://atlan.com/data-quality-explained/) is the bedrock of AI readiness. While traditional rules focused on basic hygiene, the rise of generative AI has made them a prerequisite for AI success.
[Gartner’s Distinguished VP Analyst Rita Sallam predicts](https://www.gartner.com/en/newsroom/press-releases/2024-07-29-gartner-predicts-30-percent-of-generative-ai-projects-will-be-abandoned-after-proof-of-concept-by-end-of-2025) that “at least **30%** of generative AI projects will be abandoned by the end of 2025 because of poor data quality (besides rising costs and inadequate risk controls).” When the underlying data fails, the entire return on investment for high-cost infrastructure and model development disappears.
Poor data quality is also a financial debt, with Gartner estimating that organizations lose an average of [$12.9 million annually](https://www.gartner.com/en/data-analytics/topics/data-quality) due to sub-par data quality. This debt leads to project failure at a massive scale, negatively impacting revenue, customer satisfaction, and regulatory compliance.
### The purpose of data quality rules[](https://atlan.com/know/data-quality-rules/#the-purpose-of-data-quality-rules)
Data quality rules provide the mechanism to prevent these costs through proactive detection rather than reactive cleanup. They serve three primary functions:
  1. **Enabling prevention at the source** : Catch errors during ingestion before bad data pollutes downstream systems or fine-tuned models.
  2. **Shifting toward continuous monitoring** : Rather than one-time cleanup projects, rules enable ongoing quality assessment with automated checks that scale with your data volume.
  3. **Providing trust signaling** : When rules pass consistently, they build confidence that data is reliable for decision-making. The quality metrics derived from these rules provide transparency into data health, allowing teams to understand which datasets meet standards and which require attention.


Modern [data quality frameworks](https://atlan.com/data-quality-framework/) integrate rules as a core component alongside profiling, monitoring, and governance. So next, let’s explore the different types of data quality rules.
## What are the different types of data quality rules?[](https://atlan.com/know/data-quality-rules/#what-are-the-different-types-of-data-quality-rules)
Data quality rules are generally organized into the core dimensions of data quality, serving as the automated logic that determines if a record is fit for use in production.
### 1. Accuracy[](https://atlan.com/know/data-quality-rules/#1-accuracy)
[Accuracy](https://atlan.com/data-accuracy-101-guide/) rules verify that data correctly represents real world entities or events. This category is often the most challenging to automate because it requires a trusted reference source for comparison.
For example, a rule might validate that a customer’s shipping address matches an official postal service database or that a recorded transaction amount aligns with the original bank ledger.
### 2. Completeness[](https://atlan.com/know/data-quality-rules/#2-completeness)
Completeness rules identify missing or null values in mandatory fields. This is critical because missing attributes can skew analytics and lead to biased outcomes in automated systems.
A typical completeness rule might require that every customer profile must contain both an email address and a phone number to be considered valid for marketing outreach.
### 3. Consistency and integrity[](https://atlan.com/know/data-quality-rules/#3-consistency-and-integrity)
Consistency rules ensure that data remains uniform as it moves across different systems or storage locations. This prevents contradictory information from reaching decision makers and maintains a single version of the truth.
For instance, if a customer is listed as “Active” in a CRM, a consistency rule ensures the status is not listed as “Inactive” in the billing system.
Meanwhile, [referential integrity rules](https://atlan.com/data-quality-testing/) maintain the relationships between different datasets. They verify that a child record always points to a valid parent record, such as ensuring every transaction in a sales table is linked to an existing account ID in the master customer table.
### 4. Validity[](https://atlan.com/know/data-quality-rules/#4-validity)
[Validity](https://atlan.com/what-is-data-validity/) rules ensure that data conforms to specific formats, patterns, or business logic. Common examples include verifying that a Zip Code contains only numeric digits or that a birth date does not occur in the future.
Validity rules generally act as a primary filter during data ingestion to prevent incorrectly formatted data from polluting downstream warehouses.
### 5. Timeliness and freshness[](https://atlan.com/know/data-quality-rules/#5-timeliness-and-freshness)
Timeliness rules measure the delay between a real-world event and its availability in your system. This is especially vital for high-frequency use cases like fraud detection or supply chain optimization.
Meanwhile, a freshness rule might flag a data asset if it has not been updated within a specified time window, such as the last fifteen minutes for inventory stock levels.
### 6. Uniqueness[](https://atlan.com/know/data-quality-rules/#6-uniqueness)
Uniqueness rules prevent the creation of duplicate records that can inflate metrics and increase storage costs. These rules ensure that each entity, such as a product or a user, is represented exactly once in a dataset.
For instance, a rule might dictate that no two records in a database can share the same Social Security Number or unique internal employee ID.
### 7. Custom business logic[](https://atlan.com/know/data-quality-rules/#7-custom-business-logic)
Beyond the standard dimensions, organizations increasingly rely on custom business rules. These rules validate data based on specific, high-context domain knowledge.
A custom rule might compare two different fields for logical consistency, such as flagging an error if the “Shipping Cost” exceeds the “Total Product Value.” This catches “silent” failures where data is technically valid in format but operationally incorrect.
## What are the most common data quality rule examples?[](https://atlan.com/know/data-quality-rules/#what-are-the-most-common-data-quality-rule-examples)
While [dimensions](https://atlan.com/data-quality-dimensions/) provide the framework, specific rules act as the enforcement mechanism. Organizations typically implement a “starter set” of rules to address the most frequent points of data failure. The following table provides concrete examples across the six core dimensions.  
| Dimension  | Rule Category  | Practical Example  |  
| --- | --- | --- |  
| **Accuracy**  | Range check  | A “Sensor_Temperature” reading must fall between -50 and 150 degrees.  |  
| **Completeness**  | Mandatory field  | Every “Insurance_Claim” record must contain a “Policy_Number” and “Incident_Date.”  |  
| **Consistency**  | Cross-system sync  | A “Customer_Status” in the CRM must match the “Billing_Status” in the ERP.  |  
| **Integrity**  | Orphan detection  | Flag any “Support_Ticket” assigned to an “Employee_ID” no longer in the directory.  |  
| **Validity**  | Pattern matching  | Every “User_Email” must follow the regex pattern for a standard email address.  |  
| **Uniqueness**  | Primary key check  | No two “Employee” records can share the same “Government_ID” or “Email.”  |  
| **Freshness**  | Freshness SLA  | The “Stock_Inventory” table must be refreshed every 30 minutes.  |  
| **Timeliness**  | Delivery window  | Daily sales reports must be available in the BI tool by 7:00 AM local time.  |  
| **Custom logic**  | Anomaly detection  | Alert if “Daily_Signups” is 3 standard deviations above the 90-day average.  |  
Organizations using [automated data quality](https://atlan.com/automated-data-quality/) approaches combine these rule types into comprehensive validation suites. Modern platforms suggest rules based on data profiling and [metadata analysis](https://atlan.com/know/metadata-analytics/), accelerating implementation.
## How can organizations create effective data quality rules?[](https://atlan.com/know/data-quality-rules/#how-can-organizations-create-effective-data-quality-rules)
Creating effective data quality rules is a collaborative process that bridges the gap between technical execution and business requirements. Organizations that succeed in 2026 [treat these rules as living assets](https://atlan.com/data-quality-studio/) that evolve alongside their [data products](https://atlan.com/know/what-is-a-data-product/) rather than static, one-time configurations.
### 1. Profile and assess your current data state[](https://atlan.com/know/data-quality-rules/#1-profile-and-assess-your-current-data-state)
Before defining new rules, you must understand the existing health of your datasets. Use data profiling tools to interrogate your data for patterns, null values, outliers, and schema drift. This assessment benchmarks your current quality levels and identifies the critical data elements that require the most rigorous controls.
### 2. Collaborate with business and domain experts[](https://atlan.com/know/data-quality-rules/#2-collaborate-with-business-and-domain-experts)
Rules created in a technical vacuum often fail to address operational realities. Effective rule creation requires input from the business users who understand the context of the data.
So, once you have a baseline, collaborate with business stakeholders to identify which fields directly affect revenue or compliance. This ensures rules are tied to actual outcomes rather than just technical perfection.
### 3. Implement contracts and automated thresholds[](https://atlan.com/know/data-quality-rules/#3-implement-contracts-and-automated-thresholds)
Shift quality checks “left” by using [data contracts](https://atlan.com/data-contracts/). These are formal agreements between data producers and consumers that codify quality standards directly into the ingestion process.
To stay realistic, set appropriate tolerance levels. While a “Customer ID” might require 100% compliance, a “Lead Source” field might only require 95% to balance quality with operational speed.
### 4. Automate monitoring and remediation[](https://atlan.com/know/data-quality-rules/#4-automate-monitoring-and-remediation)
Manual checks cannot scale with modern data volumes. [Deploy continuous monitoring](https://atlan.com/data-quality-monitoring-tools/) by embedding rules directly into your pipelines. When a rule is violated, the system should automatically trigger alerts to the appropriate data steward or even initiate remediation workflows to quarantine the bad data.
Embed rules directly into your pipelines to run automatically during ingestion or specific events. When a rule fails, the system should trigger an immediate remediation workflow, alerting the specific data steward responsible for that domain. This replaces reactive cleanup with proactive, automated governance.
### 5. Establish clear ownership and accountability[](https://atlan.com/know/data-quality-rules/#5-establish-clear-ownership-and-accountability)
[Data quality is a shared responsibility](https://atlan.com/who-is-responsible-for-data-quality/), but it requires clear accountability to be effective. Assign data stewards within business units to own the functional quality rules for their respective domains.
For example, the finance team should own the rules for expense categorization, while sales operations manages the integrity of CRM data. By mapping rules to specific owners, you ensure that when quality drops, there is a clear path for rapid resolution and continuous improvement.
## What are the most common challenges with implementing data quality rules?[](https://atlan.com/know/data-quality-rules/#what-are-the-most-common-challenges-with-implementing-data-quality-rules)
Implementing data quality rules is often [hindered by the following primary challenges](https://atlan.com/data-quality-problems/):
  * **Scaling across fragmentation:** Manually managing rules across diverse legacy systems, cloud warehouses, and SaaS apps is nearly impossible, often leaving [data quality](https://atlan.com/data-quality-explained/) high in central hubs but poor at the source.
  * **Lack of business context:** Technical teams often write rules in a vacuum, failing to identify which specific data errors actually impact revenue, compliance, or model performance.
  * **Rule decay and fatigue:** As schemas and business logic evolve, old rules produce false positives, leading to alert fatigue where teams begin to ignore critical quality warnings.
  * **Remediation bottlenecks:** Identifying an error is useless without ownership; lack of clear stewardship means failed checks sit in queues for days rather than being resolved.


## What are the best practices for implementing data quality rules?[](https://atlan.com/know/data-quality-rules/#what-are-the-best-practices-for-implementing-data-quality-rules)
Successful rule implementation requires organizational change management alongside technical deployment.
### 1. Prioritize rules by business value[](https://atlan.com/know/data-quality-rules/#1-prioritize-rules-by-business-value)
Identify 20% of data elements driving 80% of business value and concentrate rule creation there first. Use criticality assessments considering regulatory requirements, revenue impact, and operational dependencies.
### 2. Implement data contracts[](https://atlan.com/know/data-quality-rules/#2-implement-data-contracts)
Move away from reactive cleanup by using [data contracts](https://atlan.com/data-contracts/). These agreements enforce quality rules at the source, ensuring that data producers are held accountable for the health of the information before it ever hits your warehouse.
### 3. Create reusable rule templates[](https://atlan.com/know/data-quality-rules/#3-create-reusable-rule-templates)
Build rule templates defining validation patterns once, then apply templates across multiple instances. Email validation logic applies to customer emails, employee emails, and vendor contact emails.
### 4. Leverage AI and active metadata[](https://atlan.com/know/data-quality-rules/#4-leverage-ai-and-active-metadata)
Manual rule creation cannot scale in 2026. Use [data quality tools](https://atlan.com/know/data-quality/top-tools/) with [active metadata management](https://atlan.com/active-metadata-101/) to set up an always-on, intelligent system and leverage AI to suggest rules automatically based on historical patterns.
### 5. Automate stewardship and remediation[](https://atlan.com/know/data-quality-rules/#5-automate-stewardship-and-remediation)
A rule failure must trigger an immediate workflow. Map every rule to a specific data steward so that alerts are sent to the person with the business context to fix them. Transparency is key; make these pass/fail rates visible in a central catalog to build organizational trust.
### 6. Communicate quality metrics transparently[](https://atlan.com/know/data-quality-rules/#6-communicate-quality-metrics-transparently)
Make rule execution results visible to all stakeholders. [Data quality metrics](https://atlan.com/data-quality-metrics/) tracking pass rates, trend lines, and violation patterns help teams understand current state and measure improvement. Some examples include:
  * **Data uptime:** The percentage of time your critical data assets meet all defined quality rules. This is the ultimate “SLO” for a data team.
  * **Time to detection (TTD):** The average time between a data quality rule failure and the automated alert being issued to a steward.
  * **Data quality ROI:** The estimated cost savings from preventing downtime and manual cleanup, measured against the cost of your governance tools and personnel.


Organizations adopting [data quality management](https://atlan.com/data-quality-management/) approaches treat rule implementation as an ongoing program rather than a one-time project.
## How do modern platforms streamline data quality rules?[](https://atlan.com/know/data-quality-rules/#how-do-modern-platforms-streamline-data-quality-rules)
Modern [data quality platforms](https://atlan.com/know/data-quality-platforms/) are shifting from manual, labor-intensive setups to [metadata-driven](https://atlan.com/what-is-metadata/) automation and intelligent rule management. This transition allows teams to manage thousands of rules with minimal operational burden.
### AI-driven rule generation[](https://atlan.com/know/data-quality-rules/#ai-driven-rule-generation)
Instead of writing logic from scratch, [modern data quality software](https://atlan.com/know/data-quality-software/) uses AI to analyze data patterns and suggest relevant validation checks. Teams simply review and approve machine-generated rules, reducing the setup time from hours to minutes.
### Metadata-driven enforcement[](https://atlan.com/know/data-quality-rules/#metadata-driven-enforcement)
Rules are applied automatically based on [classifications](https://atlan.com/what-is-data-classification/). For example, tagging a column as “PII” or “Financial” can instantly trigger a suite of pre-defined privacy and accuracy rules across the entire data estate.
### Native warehouse execution and observability[](https://atlan.com/know/data-quality-rules/#native-warehouse-execution-and-observability)
Rules now run directly within the cloud warehouse (like [Snowflake](https://atlan.com/know/snowflake/data-quality/) or [Databricks](https://atlan.com/know/databricks/data-quality/)) using native compute. [Metadata control planes](https://atlan.com/know/dynamic-metadata-management/) like Atlan unify these platforms and integrate with [observability tools](https://atlan.com/know/data-observability-tools/) like Monte Carlo or Soda to surface quality signals alongside catalog metadata, creating unified quality dashboards.
They also support automated column-level lineage for root cause and impact analysis. This allows teams to see exactly which downstream dashboards are affected by a failure.
### Collaborative data contracts[](https://atlan.com/know/data-quality-rules/#collaborative-data-contracts)
Modern platforms like Atlan embed data contracts directly within [workflows](https://atlan.com/demos/workflows-introduction/), formalizing quality agreements between producers and consumers. This creates a shared source of truth where both parties are automatically notified if a contract is breached, ensuring immediate accountability.
### Atlan’s Data Quality Studio for unified data quality management[](https://atlan.com/know/data-quality-rules/#atlan-s-data-quality-studio-for-unified-data-quality-management)
Teams using [Atlan’s Data Quality Studio](https://atlan.com/data-quality-studio/) report significant efficiency gains compared to manual rule management. Point-and-click rule templates, smart scheduling, and Slack alerts that pinpoint failures with business context reduce operational burden while expanding validation coverage.
See how Atlan's metadata-driven approach reduces manual work
[ Book a Demo ](https://atlan.com/forms/talk-to-sales-contact/)
## Real stories from real customers: Transforming data quality with effective rules[](https://atlan.com/know/data-quality-rules/#real-stories-from-real-customers-transforming-data-quality-with-effective-rules)
Organizations implementing systematic data quality rule programs achieve measurable improvements in data trust and operational efficiency.
### General Motors: Data Quality as a System of Trust[](https://atlan.com/know/data-quality-rules/#general-motors-data-quality-as-a-system-of-trust)
> “By treating every dataset like an agreement between producers and consumers, GM is embedding trust and accountability into the fabric of its operations. Engineering and governance teams now work side by side to ensure meaning, quality, and lineage travel with every dataset — from the factory floor to the AI models shaping the future of mobility.” — Sherri Adame, Enterprise Data Governance Leader, General Motors
[See how GM builds trust with quality data →](https://atlan.com/regovern-watch-center/contracts-context-and-cars-general-motors/)
### Workday: Data Quality for AI-Readiness[](https://atlan.com/know/data-quality-rules/#workday-data-quality-for-ai-readiness)
> “Our beautiful governed data, while great for humans, isn’t particularly digestible for an AI. In the future, our job will not just be to govern data. It will be to teach AI how to interact with it.” — Joe DosSantos, VP of Enterprise Data and Analytics, Workday
[See how Workday makes data AI-ready →](https://atlan.com/regovern-watch-center/workday-context-as-culture/)
## Moving forward with data quality rules[](https://atlan.com/know/data-quality-rules/#moving-forward-with-data-quality-rules)
Implementing effective data quality rules requires balancing comprehensive validation with operational feasibility. Start by identifying high-impact data elements, engage both technical and business stakeholders in defining criteria, and adopt platforms that automate rule management through metadata intelligence.
The organizations seeing greatest success treat rules as living specifications that evolve with business requirements rather than static technical constraints.
Transform your data quality with Atlan's AI powered rule suggestions.
[ Book a Demo ](https://atlan.com/forms/talk-to-sales-contact/)
## FAQs about data quality rules[](https://atlan.com/know/data-quality-rules/#faqs-about-data-quality-rules)
### 1. What is the difference between data quality rules and business rules?[](https://atlan.com/know/data-quality-rules/#1-what-is-the-difference-between-data-quality-rules-and-business-rules)
Data quality rules validate whether data meets technical and format standards like “email must contain @ symbol.” Business rules encode operational logic like “orders over $10,000 require manager approval.” Quality rules ensure data is structurally correct while business rules determine how data should be processed or used in workflows.
### 2. How many data quality rules should an organization have?[](https://atlan.com/know/data-quality-rules/#2-how-many-data-quality-rules-should-an-organization-have)
The appropriate number varies based on data complexity and business criticality rather than following fixed targets. Most organizations benefit from 50-100 foundational rules covering critical data elements, expanding coverage iteratively based on quality issues encountered and business priorities. Focus on depth of coverage for important data rather than breadth across all data.
### 3. Should data quality rules block data or just flag issues?[](https://atlan.com/know/data-quality-rules/#3-should-data-quality-rules-block-data-or-just-flag-issues)
The decision depends on data criticality and downstream impact tolerance. Block data for critical fields where errors cause immediate business harm like financial transactions or regulatory reporting. Flag issues for less critical data where some tolerance exists and human review adds value before rejection.
### 4. How often should data quality rules be reviewed and updated?[](https://atlan.com/know/data-quality-rules/#4-how-often-should-data-quality-rules-be-reviewed-and-updated)
Review rules quarterly to ensure alignment with current business requirements and validate that thresholds remain appropriate. Additionally, trigger reviews when business processes change, new data sources integrate, or rule violation patterns shift significantly indicating evolving data characteristics or quality challenges.
### 5. Can data quality rules be applied to unstructured data?[](https://atlan.com/know/data-quality-rules/#5-can-data-quality-rules-be-applied-to-unstructured-data)
Traditional rules work best for structured data with defined schemas and formats. Unstructured data like documents, images, or free text requires different approaches including completeness checks for required attachments, format validation for acceptable file types, and metadata rules for classification and tagging rather than content validation.
### 6. What is the relationship between data quality rules and data governance?[](https://atlan.com/know/data-quality-rules/#6-what-is-the-relationship-between-data-quality-rules-and-data-governance)
Data governance provides the framework establishing who defines rules, approval processes for new rules, and escalation paths for violations. Rules are the operational implementation of governance policies, translating high-level quality standards into executable validation logic embedded in systems and workflows.
Written by
[Emily Winks](https://www.linkedin.com/in/emily-winks/), Data Governance Expert 
18+ years in information architecture, data governance, and enterprise data management
Published 18 Feb 2026, updated 18 Feb 2026
## Bridge the context gap.Ship AI that works.
[Watch Context Studio Demo](https://atlan.com/live-demo-series-context-studio-demo-recording/?utm_source=seo&utm_medium=closing_cta_secondary&utm_campaign=seo-answer-first&utm_content=seo-af-know-data-quality-rules)


## Cookies on GOV.UK
We use some essential cookies to make this website work.
We’d like to set additional cookies to understand how you use GOV.UK, remember your settings and improve government services.
We also use cookies set by other sites to help us deliver content from their services.
You have accepted additional cookies. You can [change your cookie settings](https://www.gov.uk/help/cookies) at any time.
You have rejected additional cookies. You can [change your cookie settings](https://www.gov.uk/help/cookies) at any time.
Accept additional cookies Reject additional cookies [View cookies](https://www.gov.uk/help/cookies)
Hide cookie message 
[Skip to main content](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance#content)
Print this page
© Crown copyright 2020 
This publication is licensed under the terms of the Open Government Licence v3.0 except where otherwise stated. To view this licence, visit [nationalarchives.gov.uk/doc/open-government-licence/version/3](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3) or write to the Information Policy Team, The National Archives, Kew, London TW9 4DU, or email: psi@nationalarchives.gov.uk. 
Where we have identified any third party copyright information you will need to obtain permission from the copyright holders concerned. 
This publication is available at https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance 
This guidance document supports the main [Data Quality Framework](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework). It provides a set of practical tools and techniques which can be used to assess, communicate and improve data quality.
## Data quality action planning
This advice is aimed at data owners and data managers who are responsible for actively managing data sets over time.
### What is a data quality action plan?
A data quality action plan will help you to identify and understand the strengths and limitations of your critical data. It will help you to demonstrate whether your data is fit for purpose, understand where to put resource to improve its quality and set out goals to consistently improve your data.
### How often should I create a data quality action plan?
You should review your data quality regularly, but the frequency of this will be specific to your organisation and data.
By regularly benchmarking data quality levels, data quality changes can be assessed, and quality can be measured over time.
### How to create your data quality action plan
#### 1. Identify your critical data
Identify the data that is most important for the work you are doing. Not all data that you have is critical data, so it is important to effectively target your resources at this critical data.
Critical data is data on which business or operational success depends, and which is the most important for organisational decision making. Setting out your critical data within your process, during the planning stage, will help you to decide what fit for purpose looks like.
When identifying your critical data, you should consider:
  * whether business or operational success depends on this data
  * whether the data is vital for decision-making in your organisation or team
  * whether there is a high impact on your operations if this data is of low quality


Within your critical data, identify the fields or tables that have the greatest impact on users. For example, very few business processes will fail if ‘fax number’ is incomplete. The importance of fields or tables will vary depending on how the data is used. Assessing data quality for different uses will therefore give different results.
#### 2. Identify your data quality rules
Set out data quality rules which priority fields in your data must follow to be fit for purpose. These rules set out the quality requirements for your data and should align with your user needs and business objectives, as well as being realistic and achievable. These data quality rules are different to business rules that might be applied as validation or standardisation routines during data processing.
Data quality rules allow for the measurement of [data quality dimensions](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework#Data-quality-dimensions). Data quality dimensions are measurable characteristics of data quality and can act as a guide for data quality rules. If using data quality dimensions, consider the prioritisation of the dimensions. This should be dictated by your user needs.
For example, you may have a data quality rule for timeliness which states that data must be entered into your database within three days of collection. Data must conform to this rule to be considered ‘timely’, and the timeliness of the data can be measured against this rule.
For each check, decide what fit for purpose looks like. These are not rules that every value must meet, but they should describe what typical good quality looks like. For example, an animal’s date of birth will typically be within the last 50 years, but the data set would not suddenly become unfit for purpose if a tortoise born in 1900 was entered. We might set this value at a target of 98%.
#### 3. Perform an initial data quality assessment
Measure your data against your data quality rules to get a baseline understanding of its level of data quality. You should only be measuring things that have been identified as critical and that are tied to a specific data use.
##### Metrics
Use metrics to measure your data’s compliance with your quality rules. Use the metric that is most appropriate for the check you are measuring; you may use different metrics for different fields and checks within the same data set. Quantitative metrics will allow you to see clear trends over time.
Here are some examples of metrics that you may wish to use:
  * percentages: measuring the whole data set, or a part of it - percentages can indicate the scale of a problem
  * count: measuring errors, particularly where this can’t be considered as a percentage of the data set - typically counts are used to measure incorrect data
  * true or false: things that will compromise the entire data set if they are wrong
  * ratio: the ratio of errors or problems to data without errors or problems


When you have decided on the checks that form part of your data quality assessment it is recommended that you automate them. Automating your assessments can save time and resources and can help to ensure your measurements are consistent.
#### 4. Document your findings
Log your data quality over time by documenting results of each data quality assessment. This means that problems can be identified and fixed, and these documented findings can be used as a benchmark to compare against future data quality assessments.
Logging data quality also helps find trends in data quality which can help identify points of failure in the data or systems to prevent future problems.
Documentation helps future users:
  * understand previous data quality problems
  * know where improvements may need to be made in the future
  * get information about where data quality may limit the use of the data


#### 5. Identify and prioritise potential improvements
When you have assessed your data, identify which areas require improvements and prioritise the most pressing ones.
#### 6. Define goals for data quality improvement
Once you have prioritised the areas to focus on, goals should be set to improve the data quality. The goals should set out the specific fixes that you are aiming to implement alongside considering the return on investment of fixing data quality problems.
When creating your goals, consider:
  * the importance of the data affected by data quality problems
  * how much data is affected
  * the risk that the data quality problem creates
  * the cost of making improvements


#### 7. Identify the root cause and take action to address this
[Root cause analysis](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance#data-quality-root-cause-analysis) involves understanding your data’s fundamental quality problem and solving it at source.
For checks that do not meet your data quality rules, conduct a root cause analysis to identify how the errors arose. Identify whether the cause of the errors is a systemic problem or the result of a one-off event, such as an incorrect data migration or import. Remember that there may be more than one cause.
Only when you understand the root cause of an error can you take effective action to address the problem. Root cause analysis ensures that you are treating the cause of poor data quality, rather than the symptoms.
##### Decide on actions to take
There are several different ways to improve data quality. The actions you take will depend on the root cause of the problems you have identified, along with the specific needs of your organisation and users.
Data quality remediation actions include:
  * ensuring that you have an organisation-wide data management strategy, and that teams understand and implement the principles and policies within it
  * introducing data quality checks for data entry, such as data validation
  * improving data storage and data architecture
  * improving training and guidance for those involved in data entry
  * introducing automation, such as validation on data entry, automated quality checks or using specialist coding tools rather than spreadsheets
  * addressing team culture and behaviours, such as creating a clear culture of accountability for data
  * correcting low quality data directly (but this can be risky and cause more problems if done incorrectly, so prioritise other fixes before attempting this)
  * accepting the risk and revisiting the issue in the future, though this action should only be taken after weighing up the trade-offs between the cost of correcting the root cause and the value of high quality data


To choose which actions to take, you should assess the costs and benefits of different options and put together a plan to implement the solution.
#### 8. Report on your data quality
There are different ways to report data quality. Choose a method of reporting that communicates your data quality most clearly and presents data quality in the context of being fit for purpose. You may need to communicate quality differently with different audiences. Stakeholders and data users must be equally clear on the strengths and limitations of your data.
Informing users about your data quality is important for them to understand the data and use it appropriately. If the data quality action plan highlights any problem areas in the data, caveat these when telling users about the data quality. If you have implemented improvements following the outcomes of the action plan, it is important to discuss these with users, so they know what has changed and how it might affect the data.
#### 9. Repeat measurements of data quality over time
Return to your data set and assess it using the same assessment methods as before. This will allow you to compare the data quality over time. Record the data quality and take actions as necessary.
#### Case study
The following case study provides examples of actions NHS Digital has taken to improve data quality:
[NHS Digital: Developing the Data Quality Maturity Index](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-case-studies#nhs-digital-developing-the-data-quality-maturity-index)
## Data quality root cause analysis
### Why is root cause analysis important?
Root cause analysis involves finding and fixing the cause of problems, rather than applying superficial fixes to problems as they occur.
Underneath a large percentage of technical and system problems there are often issues of data quality. The root cause of the problem is often not established and even if the root cause is established, sticking plaster fixes are applied to the symptoms rather than fixing the cause.
Problems can become accepted and repeat fixes become part of processes, consuming time and resource. Completing root cause analysis means that problems can be dealt with at the source and avoid these costly and inefficient fixes.
### How can root cause analysis be used?
Root cause analysis can be used to identify data quality issues that have caused problems in work projects and processes. The [data quality dimensions](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework#Data-quality-dimensions) can help to diagnose specific data quality problems and [action plans](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance#data-quality-action-planning) can be used to address them.
#### 1. Log data quality problems
The first step to effective root cause analysis is to have an effective process for reporting and managing data quality risks and issues. Risks should be categorised by severity and the most serious should be reported to senior managers. Data quality action plans can be used to identify and report problems in data quality and to set out steps for improvement.
#### 2. Understand the data journey
The system landscape in most organisations is complex. It can be difficult to understand where data comes from and where the errors are originating. Having a clear understanding of the data lifecycle makes finding the likely source of the problem easier to work out.
#### 3. Estimate the cost of fixing and not fixing
Often fixes are not made because the cost of fixing is seen to be too high. The cost of not fixing should therefore also be understood and estimated. Sometimes this can be underestimated as individuals start to accept multiple data quality problems.
#### 4. Fix as close to source as possible
Always fix problems in data quality as close to the source as possible. Sometimes a short-term fix will need to be applied but try to push this closer to the source over time.
#### 5. Is it correct for its original purpose?
As data moves through the system the use of data can change. You should assess whether the data is suitable for both its original purpose and its future use. This will impact where the proposed fix is applied and whether data at source can and should change.
#### 6. Continue to monitor your data
Data quality is never perfect. Certain applications and areas have a degradation rate, however. Try to monitor the degradation of data quality and consider how to improve it. Understand where errors creep into the system.
#### Case study
The following case study describes how the Government Digital Service addressed the root cause of their data quality issues:
[Government Digital Service: Improving pipeline data quality](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-case-studies#government-digital-service-improving-pipeline-data-quality)
## Data quality and metadata
This guide gives advice on how metadata can support your data quality work. This is for anyone managing data, creating metadata or those using data managed by others.
### What is metadata and why is it important?
Metadata is information about a data set. The structure of metadata will vary between data sets but it typically contains information such as:
  * the name of the data set
  * a description of the content
  * the area or time period the data covers
  * the frequency of updates
  * any other important information


Good metadata will help people working with the data to understand the context in which data was collected, helping them to use and interpret it properly. Metadata can also include information about the quality of data.
All well-managed data has metadata. Properly describing your data will enable it to be better managed, understood and used. Metadata helps reduce duplication, saves time spent searching for data, and improves the usability of data. Good quality, regularly updated metadata is also a route for communicating data quality to users.
Metadata comes in different forms, including written documentation, automatically generated audit information and data catalogued by data set owners.
### Metadata for data managers
#### Metadata standards
Different standards exist for metadata; some are set by legislation for specific types of data. The [Data Standards Authority have published metadata standards](https://www.gov.uk/government/collections/metadata-standards-for-sharing-and-publishing-data) for sharing and publishing data which recommends the Dublin Core standard. [INSPIRE](https://inspire.ec.europa.eu/metadata/6541) is recommended when creating and managing geographic data.
You should ensure that metadata exists for all data sets you manage and that these records are kept up to date.
#### Metadata and data quality
Good metadata supports data quality work. If you have a known quality problem, your metadata is a good way of communicating this to your users. This can be included in the description, along with any caveats about using the data. Alternatively, it can be included in a specific data quality metadata section if available. This should not be your only way of communicating the quality of the data. See [communicating data quality to users](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance#communicating-data-quality-to-users) for more information.
Metadata should be updated whenever a data set is updated. It is important that your metadata doesn’t give false information about the quality of your data by including out of date information.
If your metadata is updated less frequently than the data set, you should only include information on known quality problems that will not change in the short term. Examples of long-term quality problems include:
  * data for a given year is missing
  * definitions of a classification changed at a certain point
  * dummy codes have been used in certain fields
  * certain geographical areas are missing from the data set


Some metadata standards may include quantitative information about a data set such as completeness checks and error counts. This metadata can only be trusted if it is always updated at the same time as the data set. It may be possible to automate the update of quantitative quality checks in metadata records as part of the processes used to produce a data set.
If you cannot automate population of metadata with the same frequency as the data set production, carefully consider the risks and benefits of including quantitative quality measurements in your metadata record. If you choose to automate quality checks, these should be regularly reviewed to ensure the measurements used continue to be meaningful. The results should be regularly reviewed to investigate any emerging or unusual quality issues.
#### Achieving good quality metadata
Your organisation’s metadata is like any other data set: it is a valuable asset that must be properly maintained and stored consistently. Those responsible for metadata should keep their records up to date and accurate and the corporate owner of the metadata catalogue should actively monitor the quality of metadata.
As with all data sets, it is important to frame quality in terms of fitness for purpose. Typical purposes for metadata include:
  * finding data within an organisation
  * making appropriate use of data sets
  * sharing metadata for integration with other organisations, for example [data.gov.uk](https://data.gov.uk/)


Your organisation’s metadata standard will support, but not replace, your assessment of metadata quality. The quality of your metadata should be monitored frequently.
You may also choose to identify critical data sets where users have a higher expectation of, and dependency upon, quality metadata. These data sets may require more stringent monitoring of their metadata to reduce the risk of misuse. These may include data sets that underpin important outcomes elsewhere in government or data sets that are widely shared. As with all data quality monitoring, it is important that the quality of this metadata is measured regularly and that any problems are tackled following root cause analysis.
### Metadata for data users
#### Understanding quality through metadata
Metadata can help data users to understand quality at different stages of data collection, analysis and dissemination. It is not an alternative to proper data quality measurement.
We can use the stages of [the data lifecycle](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework#The-Data-Lifecycle) to identify aspects of quality that may appear in metadata. The table below provides examples of areas where quality may be compromised and types of metadata that may provide this information.  
| Data lifecycle phase  | Quality consideration  | Metadata example  |  
| --- | --- | --- |  
| Plan  | What is the structure of the data set? Is the structure defined and consistent? What user needs were considered? Does it contain unique identifiers? What purpose(s) was the data set designed for?  | Subject information Data set description Structure information  |  
| Collect, acquire, ingest  | Have consistent definitions been used across time/location? Has data validation been used? Has data standardisation been included in any data processing? Have any other data sets been incorporated into the data?   | Data set description Controlled lists Third party data rights statement  |  
| Prepare, store and maintain  | Has the data been combined with data from another source? If so, how was this done and is the process repeatable? What format is the data held in, and have there been any changes to this? What is the size of the data set? How frequently does the data set update? What is the geographical coverage of the data set? Has it been geocoded? And if so, how? Has data been anonymised in any way? If so, how? What quality monitoring is in in place for the data set? Who is responsible for maintaining the data?  | Data set description Process information Technical metadata Ownership metadata Update frequencies Geographical extent  |  
| Use and process  | Are there any legal, regulatory or administrative restrictions on access? How were adjustments to the data decided?  | Data set description Data set licence Third party data rights statement Documentation of processes and quality  |  
| Share and publish  | Has any data been removed from publication due to legal, regulatory or administrative restrictions? Has any data been anonymised for publication? What format is the published data set supplied in? What quality information do users need to know? For example methods used to collect data, changes made to the data, contributors involved or known quality issues.  | Data set description National security, personal data or commercial confidentiality flags Documentation of processes and quality  |  
| Archive or destroy  | Is there comprehensive information required to supplement the archived data? What is the quality of the data at the point of archiving? What are the known quality issues in the data set? What processing or aggregation was done to prepare for archiving?  | Data management history Data set documentation Data quality measurements over time  |  
### Metadata recommendations
  1. Organisations should have a centrally managed metadata system and owner responsible for managing the quality of the organisation’s metadata.
  2. Organisations should have a data ownership policy that includes responsibility for maintaining metadata records for data sets.
  3. Metadata records must be comprehensive throughout a data set’s lifecycle.
  4. Metadata records must be updated in line with data set updates.
  5. Use metadata when reporting the quality of data to users.


## Communicating data quality to users
This advice is for anyone working with data who may need to inform others about the quality of the data. It is also for anyone who wants to understand the quality of incoming data and what to expect from data suppliers.
### Why communicate data quality?
Understanding data quality is essential to be able to use data effectively. Users need context to decide on appropriate uses of the data, which in turn reduces the risk of misuse. Data quality information can also help users to determine whether the data meets their needs.
Explaining data quality caveats to users and providing explanations for them can provide users with a more complete picture of the data and can prevent queries and confusion in the long run.
Users should be kept informed about data quality regularly and the information should be included with any data sets, reports or other data products delivered to users.
### Who needs to know about data quality?
[Data quality action planning](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance#data-quality-action-planning) discusses how to understand your users’ quality needs and priorities. This is important for knowing who needs quality information and how to pitch that information. For example, if you have some data that will go to both an analysis area and to another area for archiving, you may give more technical quality information to the analysts, and more detail about the data lifecycle processes to the archiving area.
### What do users need to know?
What users need to know will depend on their needs and any agreements in place between parties.
#### Is the quality as expected from the terms of agreements in place?
If you have a service level agreement (SLA) or any other documentation outlining the data that will be provided to users, this can be used to report on quality metrics. For example:
  * does the data set contain the expected number of records?
  * does it have all the required variables?
  * has the data been quality assured as expected?


#### Are there any changes to data that users need to know about?
If you are reporting on data trends or changes to data, provide users with context for this change. Are figures naturally volatile, or has there been a change to policy or process that may have contributed to the changes?
It is important to communicate anything that has changed since the last time the data was provided as this may affect interpretation of the data. For example, the data may have been collected in a different way.
#### Are there any caveats to the data?
Important information about the data lifecycle should be highlighted to users. For example, what changes were made to the data during processing and how were these decisions made? Giving users information about the process will help them make assessments about whether the data is fit for their purposes.
You can use the [data quality dimensions](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework#Data-quality-dimensions) to describe data quality trade-offs. For example, if there is a quick turnaround, there may not be time to complete some quality assurance processes which may affect data accuracy.
#### Does the data quality meet the data quality dimensions?
You can use the data quality dimensions to report on data quality.
##### Completeness
Tell users if the data set includes all the expected records and if any records are missing important data. It is useful to report on missing data and the reasons for this. If data is missing for a systematic reason, users may need to account for this in any analysis they do. If data is meant to be missing (for example variables that don’t apply to all cases), informing users about this upfront will prevent confusion and queries later in the process.
##### Uniqueness
Inform users if some records in the data set are not unique. Describe de-duplication processes where appropriate.
##### Consistency
Data cleaning checks should pick up on any inconsistencies in the data. Describe to users any data cleaning done to resolve inconsistent data and any reasons for inconsistencies that remain.
##### Timeliness
Timeliness depends on the intended use of the data. Telling users when the data was collected will inform them of the period the data reflects, which will help them decide if the data is appropriate for their needs. Timeliness is sometimes in a trade off with accuracy or the amount of data available to users. Timely data may have been collected and processed more quickly, limiting the amount of data collected and the quality assurance done. You can communicate this trade-off when informing users about data quality and provide any justifications for it.
##### Validity
Validity is data being in the correct range and format. Inform users about any data that does not conform to the expected validity rules.
##### Accuracy
Accuracy is the degree to which data matches reality. Report on any biases in the data that may affect its quality.
#### Background to the data
[The data lifecycle](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework#The-Data-Lifecycle) can be complex, with several parties and processes involved. You can use the stages of the data lifecycle to inform users of any other background information they may need to know, such as how the data was collected and by whom.
#### Example: why communicating data quality can be important
Imagine you are sending some pay data to another area of the office for analysis. This year some changes were made to the variables to include bonuses in the main total pay variable. There has been a delay getting data from one of the larger business areas, meaning any total organisation figures would need to be treated as provisional and would not reflect the whole organisation. The data set was linked with last year’s data, however there were some issues with updating leavers and new staff records in the data set.
The potential consequences of the analysis area not receiving these pieces of information are:
  * the incorrect data are used to make organisation-wide pay estimates
  * the figures are inappropriately used to compare pay across years
  * potential linkage error may not be accounted for by analysts


These areas need to be described to data users clearly and in detail so they can make appropriate decisions when using the data.
### How should data quality be presented?
There are several ways to present data quality information to users. Whichever way data quality is presented, it is important that this information is easy for users to access and easy to understand, without jargon. Present the most important details early on in quality documentation so users understand key quality issues and are less likely to misinterpret the data.
A lot of the information users need to know comes from metadata, including information about processes and information about the data set structure and content. You can report against stages of the data lifecycle using metadata to describe the journey the data has taken. You can also use the data quality dimensions to report against.
If producing statistics, it is important to present quality information clearly in line with the [Code of Practice for Statistics](https://code.statisticsauthority.gov.uk/the-code/). For more information, see the Government Statistical Service’s [quality statistics in government guidance](https://gss.civilservice.gov.uk/policy-store/quality-statistics-in-government).
#### Example: Department for Transport
The Department for Transport (DfT) used [a timeline (PDF, 801KB)](https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/906834/nts-2019-quality-report.pdf#page=17) to communicate methodological changes to the National Travel Survey and outline changes planned for the future. This gave users background to the data and information on how the quality has improved over time. Their quality report is published alongside the main publication.
#### Example: Office for National Statistics
The Office for National Statistics told users what data was appropriate to use for measuring migration flows:
> The number of migrants working in the UK is not a measure of how many migrate to work. While the Labour Force Survey (LFS) data appear consistent with the International Passenger Survey (IPS) migration flows, users should not use the LFS employment trends as a measure of migration flows. The best measure of total migration flows into and out of the UK is the Long-Term International Migration (LTIM) estimates. Not all data sources are directly comparable and users should be aware of these differences before drawing conclusions.
These caveats are included in the publication alongside the data. Providing this information upfront to users reduced the risk of data misuse.
## Data maturity models and quality
This section of the framework provides an overview of data maturity models. It is aimed at those who want to take a holistic approach to assessing and improving data quality. It illustrates how maturity models can be useful tools to apply in this context and highlights existing cross-government work in this area.
### What is a data maturity model?
Data maturity models are tools used to assess an organisation’s level of data capability and to highlight areas where progress can be made. Data capability is broken down into a set of themes which are assessed against a series of maturity levels. These themes can differ slightly between models, but data quality is typically covered under one of them.
At each level, characteristics are defined which indicate an organisation has reached that stage of maturity. The table below shows a fictional maturity model with five possible maturity levels. For each theme, it highlights the level the organisation is at currently, and the level it aspires to.  
| Level 1 (e.g. limited)  | Level 2 (e.g. reactive)  | Level 3 (e.g. stable)  | Level 4 (e.g. proactive)  | Level 5 (e.g. exemplar)  |  
| --- | --- | --- | --- | --- |  
| Leadership and culture  | Now  | **Future**  |  
| Skills  | Now  | **Future**  |  
| Tools and architecture  | Now  | **Future**  |  
| Data governance  | Now  | **Future**  |  
| Quality and standards  | Now  | **Future**  |  
A maturity model approach can help leaders to set strategic direction for data capability, as well as helping to benchmark progress over time. In order to drive change, regular maturity assessments can be made, allowing consistent comparisons to be made over time and across business areas. This promotes a culture of continuous improvement and enables leaders to focus resource on areas where it is needed most.
Many organisations across the private, public and third sectors have adopted a data maturity model approach in recent years. Examples include maturity models developed by the [Local Government Association](https://www.local.gov.uk/), the [Higher Education Statistics Agency](https://www.hesa.ac.uk/) and [Data Orchard](https://www.dataorchard.org.uk/). Maturity model approaches are also being trialled and implemented in some central government departments and agencies including the [Department for Transport](https://www.gov.uk/government/organisations/department-for-transport), the [Home Office](https://www.gov.uk/government/organisations/home-office) and the [Environment Agency](https://www.gov.uk/government/organisations/environment-agency).
### Applying maturity models in a data quality context
There are typically several themes within a data maturity model. Data quality is often incorporated as one of these. In a quality context, maturity models can provide a holistic view of data quality management and highlight areas that need improvement. They can support an organisation to move from ad-hoc or reactive approaches to data quality, towards a culture where managing and communicating quality proactively is considered business as usual.
Many of the tools described in this framework can help an organisation to progress and improve their data quality maturity:
  * [the data quality principles](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework#Data-Quality-Principles)
  * [data quality action plans](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance#data-quality-action-planning)
  * [root cause analysis](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance#data-quality-root-cause-analysis)
  * [metadata quality](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance#data-quality-and-metadata)
  * [communicating data quality to users](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance#communicating-data-quality-to-users)


#### Example: Environment Agency
The [Environment Agency](https://www.gov.uk/government/organisations/environment-agency) data integrity maturity model defines five maturity levels, ranging from unacceptable to optimised. The Environment Agency has applied this to their organisational functions and has seen a notable improvement in maturity over recent years.
The model includes a data quality and confidence theme:
##### Maturity Level 1: Unacceptable
  * We do not consider data quality when creating data or commissioning new IT.
  * We do not measure or report on data quality.
  * We have no plan to improve data quality.
  * Key staff do not have the right skills to monitor and improve data quality.
  * We do not consider the confidence that we have in our data and information.


##### Maturity Level 2: Improvement Required
  * We have reactive processes in place after data creation to control data input.
  * Our data quality monitoring and reporting is largely ad-hoc or reactive.
  * We cleanse data rather than focus on root causes of data quality issues.
  * We have trained staff to reactively manage data quality.
  * We can define the confidence we have in our data and information qualitatively.


##### Maturity Level 3: Acceptable
  * There are measures in place at IT/data creation to control data quality.
  * We have data quality action plans for our priority data and use them to improve our data.
  * We have trained staff who proactively monitor and improve data quality.
  * We quantitatively define the confidence we have in our data and information.


##### Maturity Level 4: Good
  * When we create data or new IT systems, we define the level of data quality and confidence needed for our purposes.
  * We have ongoing data quality monitoring and improvement programmes for our priority data sets.
  * We give our staff the time to ensure data is fit for purpose.
  * We help others understand what we have confidence in using the data for.
  * We are taking actions to improve confidence in the data.


##### Maturity Level 5: Optimised
  * Monitoring data quality is an integral part of our data set and systems design.
  * Evidence based risks and opportunities from data quality form a key part of our data management and decision making.
  * All data quality issues are dealt with at source.
  * We build data quality and confidence best practice into new systems, data sets and reports.
  * Defining, improving and communicating confidence in our data and information is business as usual.
  * We share data quality and confidence best practice within the business area and with others.


### Towards a single data maturity model for government
As maturity models become more common, there is a risk that they are applied inconsistently across government. The [Government Data Quality Hub](https://www.gov.uk/government/organisations/government-data-quality-hub) is therefore leading a piece of work to develop a single data maturity model for use across government, with implementation expected in 2021. This single, consistently applied maturity model will cover all aspects of government data. It will develop a cross-government picture of data capability, facilitate more effective targeting of interventions, and promote the sharing of best practice between departments.
The work will build on existing models, standards and frameworks. It is not intended to replace maturity models which have been developed with specific organisational priorities in mind, but rather to work in tandem and allow for consistent assessments across government.
When released, the single data maturity model for government will include reference to data quality and will be accompanied by detailed implementation guidance. Until then, the Environment Agency model may assist you in identifying areas for improvement in your organisation.
For more information about the project, or if you wish to contribute to developing the model, please email DQHub@ons.gov.uk.
## Is this page useful?
  * Yes this page is useful
  * No this page is not useful


Thank you for your feedback 
Report a problem with this page 
## Help us improve GOV.UK
To help us improve GOV.UK, we’d like to know more about your visit today. [Please fill in this survey (opens in a new tab)](https://www.smartsurvey.co.uk/s/gov-uk-banner/?c=/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance). 
Cancel

