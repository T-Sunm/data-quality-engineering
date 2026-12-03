## Cookies on GOV.UK
We use some essential cookies to make this website work.
We’d like to set additional cookies to understand how you use GOV.UK, remember your settings and improve government services.
We also use cookies set by other sites to help us deliver content from their services.
You have accepted additional cookies. You can [change your cookie settings](https://www.gov.uk/help/cookies) at any time.
You have rejected additional cookies. You can [change your cookie settings](https://www.gov.uk/help/cookies) at any time.
Accept additional cookies Reject additional cookies [View cookies](https://www.gov.uk/help/cookies)
Hide cookie message 
[Skip to main content](https://www.gov.uk/government/publications/implement-a-data-quality-action-plan/data-quality-issues-framework#content)
  * [ GovernmentDigital Service ](https://www.gov.uk/government/organisations/government-digital-service)


Print this page
© Crown copyright 2026 
This publication is licensed under the terms of the Open Government Licence v3.0 except where otherwise stated. To view this licence, visit [nationalarchives.gov.uk/doc/open-government-licence/version/3](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3) or write to the Information Policy Team, The National Archives, Kew, London TW9 4DU, or email: psi@nationalarchives.gov.uk. 
Where we have identified any third party copyright information you will need to obtain permission from the copyright holders concerned. 
This publication is available at https://www.gov.uk/government/publications/implement-a-data-quality-action-plan/data-quality-issues-framework 
## Who this framework is for
This framework is for anyone with an interest in, or responsibility for, the quality of data within a business area or for a specific data asset. It defines a data quality issue, and explains how to identify issues when they occur and assign a priority to the issue.
If you’re a data practitioner in a public sector organisation, you should use this framework to help create a [data quality action plan (DQAP)](https://www.gov.uk/government/publications/implementing-a-data-quality-action-plan). It will be especially useful for steps 3 to 5 of a DQAP:
  * assess current data quality
  * prioritise improvements and set goals
  * identify root cause and take action


The framework includes a [working example](https://www.gov.uk/government/publications/implement-a-data-quality-action-plan/data-quality-issues-framework#example) based on the preceding sections, and a [glossary](https://www.gov.uk/government/publications/implement-a-data-quality-action-plan/data-quality-issues-framework#glossary) of some of the terms used in this guidance, such as data item.
## What data quality rules and issues are
To maintain high-quality data in your organisation, for each of your data assets you need to:
  * understand what the purpose of the data is – including its importance and impact
  * create data quality rules
  * set targets and performance bands against each data quality rule


Data quality rules are checks that help make sure your data meets a required standard. They define what ‘good’ data looks like and help you spot errors or inconsistencies.
For example, you might set:
  * a completeness rule that states a field cannot be left blank (ie no null values)
  * an accuracy rule that states a value in a field must be within a valid range – such as dates not being set in the future


You can assign different levels of priority or criticality to each rule, and it may or may not be acceptable for a data asset to contain errors.
Once you’ve defined the rules, you can then measure the performance of the data asset. If its performance is below the target, this is a data quality issue.
## Determine the importance of purpose
Each data quality rule should document a purpose – like in Table 1 which refers to a data set that was used to book resources for training courses.
### Table 1: resources for training courses  
| Purpose  | Part of data  | Requirement  | Relevant aspect  | Measurement  | Metric  |  
| --- | --- | --- | --- | --- | --- |  
| To allocate the right resources for training  | Trainers’ details  | Trainers’ names should be complete  | Completeness  | Trainer name should not be null  | Percentage of records with names filled in  |  
Based on its importance to your organisation or the wider public sector, allocate the purpose one of the following importance categories:
  1. Low
  2. Medium
  3. High
  4. Critical


### Low
If the purpose fails or is disrupted, it might:
  * incur minor unnecessary losses of costs, time or other resources 
  * cause minor inconvenience to a person in the exercise of their rights and freedoms


### Medium
If the purpose fails or is disrupted, there is a high risk of:
  * incurring excessive unnecessary losses of costs, time or other resources 
  * causing unnecessary inconvenience to a person in the exercise of their rights and freedoms


### High
If the purpose fails or is disrupted, there is a very strong risk that:
  * you will not achieve your goals without significant unnecessary losses of costs, time or other resources
  * your organisation will be unable to meet regulatory requirements
  * a person will be able to exercise their rights and freedoms, and do so without unnecessary significant inconvenience


### Critical
If the purpose fails or is disrupted, there is a major risk that:
  * there will be a serious negative impact on you achieving your goals
  * your organisation or the government will break the law
  * there will be loss of life or personal injury
  * there will be loss or destruction of property (including financial loss)


## Determine the impact of non-conforming data
Consider how severe the impact of a data item in the data asset not meeting the rule condition would be on the ability to fulfil the purpose.
Allocate the data an impact category and associated score, referring to Table 2.
### Table 2: categories of impact on the purpose  
| Category  | Score  | Impact on the purpose if the data set value, or the data set itself, fails to meet the rule condition  |  
| --- | --- | --- |  
| Low  | 1  | Fulfilling the purpose may be affected in a non-significant manner  |  
| Medium  | 2  | Fulfilling the purpose may be affected in a non-trivial manner  |  
| High  | 3  | Fulfilling the purpose may be seriously compromised  |  
| Critical  | 4  | It may not be possible to fulfil the purpose  |  
## Set a data quality target
Multiply your importance and impact scores to derive a combined importance-impact score. Use this score to decide how much of the data set it’s tolerable to have not passing the rule. You can then allocate ranges to the combined score.
Refer to Table 3 for suggested rule target ranges. As an example, if your importance-impact score was 4, you would set a target between 90% and <97.5% – such as 95%.
### Table 3: suggested rule target ranges  
| Importance × impact score range  | Suggested data quality target range  |  
| --- | --- |  
| 1-3  | 75% to <90%  |  
| 4-6  | 90% to <97.5%  |  
| 8-9  | 97.5% to <99.9%  |  
| 12-16  | 99.9% to 100%  |  
## Set below-target performance bands
If the data fails to meet the target, use performance bands to grade the extent to which it failed to do so.
By assigning a score to the band the data falls into, we can derive a third factor to use in combination with the importance and impact scores to assign a priority to the issue.
The performance bands and their scores are:
  * 3 – Low
  * 2 – Middle
  * 1 – High


### If it’s not acceptable to have errors in the data asset
If your target is 100% there is no need to set Low, Middle and High bands. Instead, grade the performance as Critical and give it a score of 4.
### If it’s acceptable to have errors in your data asset
Based on the data quality target you’ve set, work out your Low, Middle and High performance bands, starting with the Middle band.
Refer to Table 4 for suggested performance bands based on common data quality targets.
The Middle band represents the point at which the number of errors in your data is double the target you’ve set for your rule. For example, if your quality target is for 75% of the data to pass a rule, it means it’s acceptable for up to 25% of data fields to fail to meet it. In this case, your Middle performance band would start at 50% (75% minus 25%) invalid data fields.
Performance that falls into the Low band is therefore anything from 0% to the start of the Middle band.
The High band start point is halfway between the Middle band start point and the target.
### Table 4: suggested Low, Middle and High performance bands  
| Data quality target  | Low band  | Middle band  | High band  |  
| --- | --- | --- | --- |  
| 75%  | <50%  | 50% to 62.5%  | 62.5% to 75%  |  
| 90%  | <80%  | 80% to 85%  | 85% to 90%  |  
| 95%  | <90%  | 90% to <92.5%  | 92.5% to <95%  |  
| 97.5%  | <95%  | 95% to 96.75%  | 96.75% to 97.5%  |  
| 99.9%  | <99.8%  | 99.8% to 99.85%  | 99.85% to 99.9%  |  
## Assign a priority to a data quality issue
You should prioritise each data quality issue to determine:
  * the urgency of addressing it
  * the resources to allocate to investigating and potentially fixing it


Work out which band the performance lies in (Low, Middle or High) and multiply the number allocated to this band by the importance-impact score. 
Table 5 gives examples of which priority to assign to the issue based on the outcome of this calculation.
### Table 5: issue priority ranges  
| Importance × impact × performance band  | Issue priority  |  
| --- | --- |  
| 1-7  | Low  |  
| 8-16  | Medium  |  
| 17-32  | High  |  
| 33-64  | Critical  |  
## Working example
Based on the training resources data in Table 1, imagine you set an importance score of 2 to the purpose of this data. You might give a score of 2 because failure of the purpose (allocating the right resources for training) might cause unnecessary extra time. Or, if the course went ahead without the right resources, it would be less useful to attendees, causing them unnecessary inconvenience.
Then imagine you set an impact score of 2 (Table 2). You might give a score of 2 because if the trainer’s name is not populated, this might indicate that a trainer has been allocated without their name being recorded. This would make it hard to know whether the trainer has the right skills and experience, which would have at least a non-trivial impact on the purpose. This makes a score of 2 feel appropriate.
The combined importance × impact score would therefore be 2 × 2 = 4.
Based on the suggested rule target ranges in Table 3, you would then set a data quality target within the range 90% to <97.5% – for example, 95%.
Next, you would assess how well your data is performing. Refer to the [DQAP implementation guide](https://www.gov.uk/government/publications/implementing-a-data-quality-action-plan) to support this step. In this example, the data item has been assessed against a completeness rule. A data steward determined that 94.2% of the data was complete against the data quality target of 95%. 
The Low, Middle and High performance bands were calculated based on Table 4. This places the data item in the High performance band, with a performance score of 1.
### Table 6: example performance bands  
| Current performance  | Target  | Low band  | Middle band  | High band  |  
| --- | --- | --- | --- | --- |  
| 94.2%  | 95%  | <90%  | 90% to <92.5%  | 92.5% to <95%  |  
Next, multiply the importance score by the impact score by the performance score to identify the issue priority for the data item: 
2 × 2 × 1 = 4
Using Table 5 as a guide, a score of 4 indicates a Low priority data quality issue. This feels intuitively right because a score of 94.2% is only slightly below the 95% target, so the data item is performing well and close to meeting the required standard. This suggests that it could be more effective to focus resources on other data items with greater importance and impact, or lower performance bands.
## Allocate time and resources
Based on the issue priority, use Table 7 to decide when to treat the issue (how urgent it is) and how much money and resources you should allocate.
### Table 7: issue timescales and resource allocation  
| Issue priority  | Timescales  | Money  | Remedial resource allocation  |  
| --- | --- | --- | --- |  
| Critical  | Immediate or very short term  | Allocate necessary funds preferentially over standard operations, planned investments or lower priority issues  | Allocate effort time preferentially over standard operations, committed business projects or lower priority issues  |  
| High  | Short term  | Allocate necessary funds based on cost versus benefit preferentially over lower priority issues  | Allocate effort time preferentially over lower priority issues  |  
| Medium  | Medium term  | Allocate necessary funds based on cost versus benefit preferentially over lower priority issues  | Allocate effort time preferentially over lower priority issues  |  
| Low  | Medium to long term  | Allocate necessary funds based on cost versus benefit if no higher priority issues exist  | Allocate effort time if no higher priority issues exist  |  
Consider what these timescales mean to your organisation in practical terms. It might help to establish a standard for what period covers short term, medium term and so on. This will ensure you treat timescales consistently throughout your organisation.
As the basis of this, you might consider quantifying timescales in terms of measurement cycles. Each timescale would reflect how many times (cycles) you measure the data asset against the rule before you investigate and resolve the issue.
The rationale for this is that, assuming you’ve set the measurement intervals with reference to some combination of the rate at which the data changes and the frequency with which it’s used, this calibrates issue management against these factors.
Table 8 suggests an example for using measurement intervals to determine issue investigation and resolution timescales.
### Table 8: resolution timescales  
| Issue priority  | Investigation and remediation timescale  |  
| --- | --- |  
| Critical  | Immediate  |  
| High  | Within 1 measurement  |  
| Medium  | Within 3 measurements  |  
| Low  | Within 6 measurements  |  
You can use the Actions section of the [DQAP template](https://www.gov.uk/government/publications/implementing-a-data-quality-action-plan) to record your targets for resolution and review dates.
## Glossary
### Data quality rule
One of the specific conditions a data asset must meet to be fit to support an intended purpose, defined in one dimension of data quality.
### Data item
An element of a data asset to which a rule can be applied – this might be a field in a record, or an entire record.
### Non-conforming data
Data that fails to meet the conditions of a rule.
### Purpose
A purpose that the use of the data seeks to achieve.
### Importance of purpose
The importance of the purpose that the data asset supports – both to your organisation and the rest of the public sector.
### Impact on purpose
If a rule fails to pass, this represents the actual or potential effect it has on the purpose.
### Target
How much of a data asset needs to pass a rule to be considered of sufficient quality to support the purpose.
### Data quality performance
The actual performance of a data asset when measured against the rule – usually measured as the number of records passed divided by the number of records tested.
### Performance band
Bands of performance below the target, categorised as either Low, Middle, High or Critical.
### Data quality issue
A problem with the fitness for purpose of a data asset, identified by its failure to hit a rule target.
### Issue priority
The degree of preference you should give to investigating and resolving the issue in terms of timescales and allocating resources.
## Is this page useful?
  * Yes this page is useful
  * No this page is not useful


Thank you for your feedback 
Report a problem with this page 
## Help us improve GOV.UK
To help us improve GOV.UK, we’d like to know more about your visit today. [Please fill in this survey (opens in a new tab)](https://www.smartsurvey.co.uk/s/gov-uk-banner/?c=/government/publications/implement-a-data-quality-action-plan/data-quality-issues-framework). 
Cancel
  *[DQAP]: data quality action plan


[Skip to main content](https://atlan.com/data-quality-problems/#main-content)
On this page Quick answer
##  Quick answer
Copy
Copy Markdown link [ View as Markdown ](https://atlan.com/data-quality-problems.md) [ Open in ChatGPT ](https://chatgpt.com/?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fdata-quality-problems.md) [ Open in Claude ](https://claude.ai/new?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fdata-quality-problems.md)
Data quality problems are issues and discrepancies within datasets that hinder accuracy, completeness, consistency, and reliability. Common problems include incomplete data, inaccurate records, duplicates, misclassified entries, outdated information, and data security gaps that can disrupt operations and erode trust.
  * Incomplete and inaccurate data that leaves gaps in reporting and analysis
  * Duplicate and inconsistent records causing confusion across systems
  * Outdated and misclassified data leading to poor decisions and compliance risk
  * Data integrity and security gaps undermining trust across the organization


Show 3 more
Is your data quality AI-ready?
[ Assess Context Maturity ](https://tools.atlan.com/tools/context-maturity-assessment/?utm_source=seo&utm_medium=quick_answer_cta&utm_campaign=seo-answer-first&utm_content=seo-af-data-quality-problems)
### Data quality problems: the fundamentals[](https://atlan.com/data-quality-problems/#data-quality-problems-the-fundamentals)
AI-ready data must be quality-assured. Quality is the difference between a great agent and a useless one. Every data quality problem below is a defect an agent will inherit and answer from unless you catch it first. Data quality problems are the issues and discrepancies within datasets that hinder their accuracy, completeness, consistency, and reliability, so they can disrupt operations, compromise decision-making, and erode customer trust.
[See How Atlan Automates Data Quality at Scale ➜](https://atlan.com/live-demo-series-ondemand-automating-data-quality-2025/)
The eight most common data quality problems are:
  1. Incomplete data
  2. Inaccurate data
  3. Misclassified or mislabeled data
  4. Duplicate data
  5. Inconsistent data
  6. Outdated data
  7. Data integrity issues across systems
  8. Data security and privacy gaps


Up next, we will explore these common data quality problems in detail, how to fix them, and factors affecting the data quality.
## Data quality problems explained[](https://atlan.com/data-quality-problems/#data-quality-problems-explained)
Data quality problems refer to flaws in the structure, content, or context of data that prevent it from serving its intended purpose. Whether you’re trying to segment customers, forecast revenue, or comply with regulations, poor data quality slows you down and leads you in the wrong direction.
Data quality problems [come at a cost](https://atlan.com/cost-of-bad-data/). For instance, Gartner’s Data Quality Market Survey showed that the [average annual financial cost of poor data is to the tune of $15M](https://www.gartner.com/smarterwithgartner/how-to-stop-data-quality-undermining-your-business).
Often, these issues result from:
  * Missing or outdated metadata that makes it hard to validate or trace data
  * A lack of governance over how data is created, modified, and consumed
  * Siloed systems without integrated quality monitoring or collaboration
  * Manual error-prone processes without automation or accountability


Addressing these challenges calls for a layered, metadata-driven approach, which includes:
  * Clear [data governance policies](https://atlan.com/data-governance-policy/)
  * Using sophisticated [data cleaning](https://humansofdata.atlan.com/2015/01/data-management-cleaning-tagging/) tools
  * Continuous quality audits and monitoring
  * Context-aware remediation workflows
  * Fostering a culture of data awareness and responsibility within the organization


These steps help ensure that the data is as accurate, complete, [consistent](https://atlan.com/data-consistency-101/), reliable, relevant, timely, usable, and has integrity as possible, thereby enhancing its value and effectiveness for its intended use. And, now let’s look at some typical data quality problems.
## What are the eight most common data quality problems?[](https://atlan.com/data-quality-problems/#what-are-the-eight-most-common-data-quality-problems)
Data quality issues often stem from fragmented data ecosystems, unclear ownership, and lack of context. Here are the eight most common problems organizations face:
The seven common data quality problems are:
  1. Incomplete data
  2. Inaccurate data
  3. Misclassified / mislabeled date
  4. Duplicate data
  5. Inconsistent data
  6. Outdated data
  7. Data integrity issues
  8. Data security and privacy concerns


Let’s understand each problem in detail.
### 1. Incomplete data[](https://atlan.com/data-quality-problems/#1-incomplete-data)
Incomplete data refers to the presence of missing or incomplete information within a dataset. This can occur for various reasons, such as data entry errors, system limitations, or data sources not providing certain required details.
Incomplete data can lead to broken workflows, faulty analysis, and delays in operational processes.
Addressing this issue involves data validation processes, [data collection](https://atlan.com/data-collection-techniques-for-data-teams/) improvements, and ensuring that all necessary information, especially the underlying metadata, is consistently and accurately recorded.
### 2. Inaccurate data[](https://atlan.com/data-quality-problems/#2-inaccurate-data)
Inaccurate data encompasses errors, discrepancies, or inconsistencies within a dataset. These inaccuracies can originate from various sources, including human errors during data entry, system malfunctions, or issues with data integration.
Inaccurate data misleads analytics, affects customer communication, and can result in regulatory penalties.
Resolving this issue often requires rigorous [data validation](https://humansofdata.atlan.com/2018/05/18-data-validations-collect-accurate-data/) and cleansing procedures, data quality monitoring, and implementing data entry validation rules to prevent errors at the source.
Metadata again has an important role to play. Metadata documents data sources, formats, and verification rules, providing transparency into when and how data was last updated.
### 3. Misclassified or mislabeled data[](https://atlan.com/data-quality-problems/#3-misclassified-or-mislabeled-data)
Data is misclassified or mislabeled when it’s tagged with incorrect definitions or business terms, or inconsistent category values. This leads to incorrect KPIs, broken dashboards, and flawed machine learning models.
Resolving this issue requires establishing semantic context through glossaries, tags, and lineage to ensure shared understanding across the organization.
### 4. Duplicate data[](https://atlan.com/data-quality-problems/#4-duplicate-data)
Duplicate data is when you have multiple entries for the same entity, often across systems (e.g., two records for the same customer).
Duplicate data can lead to redundancy, increased storage costs, and misinterpretation of information if not properly identified and managed.
De-duplication processes, [data cleansing](https://atlan.com/data-observability-vs-data-cleansing/#what-is-data-cleansing), and the implementation of unique identifiers can help address this issue. The underlying metadata, if carefully collected and documented, helps by identifying matching records and duplicate-generating transformations.
### 5. Inconsistent data[](https://atlan.com/data-quality-problems/#5-inconsistent-data)
Inconsistent data is when there are conflicting values for the same field across systems (e.g., different shipping addresses in CRM vs. ERP). It often arises due to data entry variations, evolving data sources, or a lack of standardized data governance practices.
Inconsistent data erodes trust, causes decision paralysis, and leads to audit issues.
To mitigate this issue, organizations must establish clear data standards, enforce [data quality](https://atlan.com/data-quality-explained/) guidelines, and use [data transformation](https://atlan.com/data-transformation-101/) and cleansing techniques to ensure consistency.
### 6. Outdated data[](https://atlan.com/data-quality-problems/#6-outdated-data)
Outdated data consists of information that is no longer current or relevant. This can occur over time as data ages and becomes obsolete. Decisions based on outdated data can lead to lost revenue or compliance gaps.
To address this issue, organizations should implement data update and refresh procedures, data aging policies, and regular data maintenance routines to ensure that data remains current and relevant.
[Bi-directional tag syncing](https://humansofdata.atlan.com/2023/09/snowflake-atlan-two-way-tag-sync/) is especially useful in such situations, as it ensures that metadata across your data estate is current, consistent, and updated.
### 7. Data integrity issues[](https://atlan.com/data-quality-problems/#7-data-integrity-issues)
[Data integrity](https://atlan.com/what-is-data-integrity/) issues refer to broken relationships between data entities, such as missing foreign keys, orphan records, or type mismatches. This breaks joins, produces misleading aggregations, and leads to downstream pipeline errors.
Data integrity problems can harm data quality and trustworthiness, and they often require strong data validation, constraints, and access controls to maintain the integrity of data.
Additionally, ingesting and managing the right metadata can help by describing schema relationships, data types, constraints, and interdependencies.
### 8. Data security and privacy concerns[](https://atlan.com/data-quality-problems/#8-data-security-and-privacy-concerns)
[Data security and privacy](https://atlan.com/data-privacy-vs-data-security/) concerns involve issues related to the protection of data against unauthorized access, breaches, or improper handling. Unprotected sensitive data and unclear access policies often lead to the risk of fines, breaches, and reputational damage.
Addressing data security and privacy issues involves implementing robust security measures, access controls, encryption, and compliance with privacy regulations to safeguard data from unauthorized access and maintain data quality and trustworthiness.
Metadata plays a crucial role here by enabling the proper classification of PII/PHI, tracking granular access control policies, and showing where (and how) sensitive data flows.
## What are the key factors affecting data quality?[](https://atlan.com/data-quality-problems/#what-are-the-key-factors-affecting-data-quality)
Before we fix data quality issues, it’s important to understand what causes them. Poor data quality often stems from a mix of human, technical, and organizational issues – many of which are invisible without metadata context.
Here are the most common factors affecting data quality:
  1. **Lack of metadata context** : Without metadata, data assets are just tables and fields — no definitions, no lineage, no ownership. This makes it hard to assess quality, trace errors, or apply consistent standards.
  2. **Inconsistent data standards and definitions** : When teams define key terms differently — like what counts as a customer or when a deal is “closed” — data becomes fragmented and untrustworthy across systems.
  3. **Poor data governance practices** : Without data policies, roles, and escalation paths, no one is accountable for maintaining data quality — and inconsistencies often go unresolved.
  4. **Data integration and migration errors** : When moving or merging data across systems, schema mismatches, format differences, and loss of metadata can all degrade quality.
  5. **Unreliable or unvetted data sources** : Using third-party data or scraping tools without verifying source accuracy introduces noise into your systems — from outdated entries to completely fabricated data.
  6. **Human error during data entry or handling** : Manual entry mistakes — typos, skipped fields, misclassifications — are one of the oldest and most persistent sources of bad data.
  7. **Data decay and aging** : Even the best-quality data loses value over time. Contact info, prices, inventory status — all decay, becoming misleading or obsolete.
  8. **Siloed systems and fragmented access** : When teams don’t have shared access or context, they often replicate efforts, misinterpret fields, or miss critical lineage. This leads to inconsistent or duplicative work.
  9. **Lack of clear data ownership** : Without named stewards, there’s no one to answer quality questions, investigate issues, or enforce policies. Accountability gaps are a major blocker to long-term data quality.


## How can you fix data quality problems? 8 ways to get around data quality problems[](https://atlan.com/data-quality-problems/#how-can-you-fix-data-quality-problems-8-ways-to-get-around-data-quality-problems)
Addressing data quality problems involves putting proper systems in place to ensure these issues don’t recur. That’s where metadata, data governance, and automation play crucial roles.
Here are seven strategies to fix and prevent common data quality problems:
  1. Data validation and cleaning
  2. Standardization and consistency
  3. De-duplication and entity resolution
  4. Regular data audits and updates
  5. Automated data quality rules and monitoring
  6. Governance and ownership
  7. Data security and privacy measures
  8. Data quality studio offering a single, trusted view of data health


Let’s look at them in detail:
### 1. Data validation and cleaning[](https://atlan.com/data-quality-problems/#1-data-validation-and-cleaning)
Use rule-based and statistical checks to catch and correct errors in structure, format, or logic.
Validation checks can include:
  * Format validation (e.g., ensuring valid email addresses)
  * Range validation (e.g., verifying that a value falls within an expected range)
  * Presence validation (e.g., ensuring required fields are filled)


Data cleansing procedures involve identifying and rectifying errors within the data, such as correcting misspelled names or eliminating inconsistent data formats.
### 2. Standardization and consistency[](https://atlan.com/data-quality-problems/#2-standardization-and-consistency)
Clear data standards define how data should be structured, formatted, and labeled. Data quality guidelines ensure that data is maintained consistently according to these standards.
Apply consistent formats, codes, and naming conventions across sources and systems. Define a “single source of truth” for shared data.
A metadata-powered control plane can help by cataloging schemas, code sets, and format rules. This makes it easier to align and harmonize disparate data assets.
### 3. De-duplication and entity resolution[](https://atlan.com/data-quality-problems/#3-de-duplication-and-entity-resolution)
De-duplication processes involve identifying and eliminating duplicate records within datasets.
You can identify and merge duplicate records using fuzzy matching, rule-based matching, or ML models. This is critical in customer, product, and transaction data.
Plus, having unique identifiers (such as customer IDs) helps prevent the creation of new duplicates by ensuring that each data entry has a distinct identifier.
### 4. Regular data audits and updates[](https://atlan.com/data-quality-problems/#4-regular-data-audits-and-updates)
Schedule regular data audits to detect stale, incomplete, or incorrect data. Ensure outdated records are flagged and cleaned periodically.
Establish data aging policies to define when data becomes outdated and should be updated or archived. Regular data updates ensure that information remains current and relevant.
### 5. Automated data quality rules and monitoring[](https://atlan.com/data-quality-problems/#5-automated-data-quality-rules-and-monitoring)
Define and enforce rules for each [data quality dimension](https://atlan.com/data-quality-dimensions/) (e.g., completeness ≥ 95%, no invalid formats). You can set up alerts and dashboards using a [data quality studio like Atlan](https://atlan.com/data-quality-studio/), which helps by automatically tracking violations and triggering real-time alerts.
### 6. Governance and ownership[](https://atlan.com/data-quality-problems/#6-governance-and-ownership)
Assign clear owners to critical data assets. Define roles (like data stewards), escalation paths, and policies to enforce accountability.
You can record ownership, approval workflows, and escalation contacts by embedding governance into day-to-day workflows.
To put owners, data contracts and entry-point rules where the data is made, see [how to fix data quality problems at the source with governance](https://atlan.com/know/data-governance/how-to-fix-data-quality-problems-at-the-source-with-governance/).
### 7. Data security and privacy measures[](https://atlan.com/data-quality-problems/#7-data-security-and-privacy-measures)
Data security measures, including encryption and access controls, protect data from unauthorized access or breaches. Encryption ensures that data is scrambled and can only be deciphered with the correct decryption key.
Compliance with privacy regulations (e.g., [GDPR](https://atlan.com/gdpr-personal-data-explained/) or [HIPAA](https://atlan.com/hipaa-data-governance/)) ensures that sensitive data is handled according to legal and ethical standards, reducing the risk of privacy breaches and data security issues.
### 8. Data quality studio offering a single, trusted view of data health[](https://atlan.com/data-quality-problems/#8-data-quality-studio-offering-a-single-trusted-view-of-data-health)
Most data-quality tooling stops at pipeline health. [A data quality studio like Atlan](https://atlan.com/data-quality-studio/) empowers business and data teams to collaborate in one workspace to keep analytics and AI running on purpose-built, trustworthy data.
With Atlan, you can define, automate, and monitor rules that mirror real-world, business-defined expectations.
Such a studio also serves as a unified control plane, integrating with upstream data quality tools (Anomalo, Soda, Monte Carlo), and combining discovery, governance, and quality in a single control plane for one trusted view of data health.
Moreover, Atlan’s Reporting Center provides a single dashboard to track coverage, failures, and business impact in one glance.
## Data quality problems: Final thoughts[](https://atlan.com/data-quality-problems/#data-quality-problems-final-thoughts)
In a nutshell, incomplete data, inaccurate data, duplicate data, inconsistent data, outdated data, mislabeled data, data integrity issues, data security and privacy concerns are some of the typical data quality problems.
They are pervasive and can significantly hinder an organization’s operations and decision-making. Recognizing and addressing these issues is crucial for maintaining data integrity.
By implementing the above best practices and using a data quality studio like Atlan, organizations can secure their data’s reliability and ensure its value in data-driven environments.
## Data quality problems: Frequently asked questions (FAQs)[](https://atlan.com/data-quality-problems/#data-quality-problems-frequently-asked-questions-faqs)
### 1. What are data quality problems?[](https://atlan.com/data-quality-problems/#1-what-are-data-quality-problems)
Data quality problems are issues like missing, inaccurate, inconsistent, or duplicated data that compromise the usability, reliability, and trustworthiness of datasets. They lead to flawed analysis, operational inefficiencies, and compliance risks.
### 2. Why do data quality problems keep recurring?[](https://atlan.com/data-quality-problems/#2-why-do-data-quality-problems-keep-recurring)
They often recur due to lack of data governance, unclear ownership, inconsistent standards, poor tooling, or system fragmentation. Without root-cause visibility (often provided by metadata) and automation, the same issues reappear across pipelines.
### 3. What’s the cost of poor data quality?[](https://atlan.com/data-quality-problems/#3-what-s-the-cost-of-poor-data-quality)
According to Gartner, the average annual cost of poor data quality is $15 million. This includes missed opportunities, inefficiencies, reputational damage, and regulatory exposure.
### 4. How does metadata help solve data quality problems?[](https://atlan.com/data-quality-problems/#4-how-does-metadata-help-solve-data-quality-problems)
Metadata provides context — such as definitions, lineage, owners, and usage — that helps detect, trace, and resolve data quality issues. Without metadata, it’s hard to understand where bad data comes from or who should fix it.
### 5. What is the role of data governance in fixing quality problems?[](https://atlan.com/data-quality-problems/#5-what-is-the-role-of-data-governance-in-fixing-quality-problems)
Governance defines roles, rules, and escalation paths. It ensures accountability for maintaining quality, enforcing standards, and resolving issues before they impact decisions or compliance.
### 6. Can data quality be fixed with just data cleaning tools?[](https://atlan.com/data-quality-problems/#6-can-data-quality-be-fixed-with-just-data-cleaning-tools)
Not entirely. Cleaning is reactive. Long-term quality depends on proactive governance, metadata management, standardization, and continuous monitoring — ideally supported by a data quality studio like Atlan.
### 7. How can Atlan help with data quality problems?[](https://atlan.com/data-quality-problems/#7-how-can-atlan-help-with-data-quality-problems)
Atlan acts as a metadata-powered control plane that unifies quality signals, automates alerts, maps issues to owners, and centralizes lineage. It integrates with tools like Great Expectations or Soda to turn metadata into trust workflows.
Written by
[Emily Winks](https://www.linkedin.com/in/emily-winks/), Data Governance Expert 
18+ years in information architecture, data governance, and enterprise data management
Published 11 Nov 2023, updated 13 Jun 2025
## Bridge the context gap.Ship AI that works.
[Watch Context Studio Demo](https://atlan.com/live-demo-series-context-studio-demo-recording/?utm_source=seo&utm_medium=closing_cta_secondary&utm_campaign=seo-answer-first&utm_content=seo-af-data-quality-problems)


Support
  * [OverviewResolve product issues with self-service tools](https://www.ibm.com/mysupport/s/?language=en_US&lnk=L0G)
  * [CommunityShare knowledge in a collaborative environment to unlock innovation](https://community.ibm.com/community/user/my-community?lnk=L0G)
  * [DeveloperAccess digital resources, code samples and code trials](https://developer.ibm.com/?lnk=L0G)
  * [DocumentationUnderstand, develop and deploy our products with comprehensive technical resources](https://www.ibm.com/docs/en?lnk=L0G)
  * [IBM Cloud platformAccess subject matter experts and content to address questions and issues about IBM Cloud](https://www.ibm.com/products/cloud/support?lnk=L0G)
  * [ImplementationDrive better business outcomes with an experienced team of IBM product experts](https://www.ibm.com/products/expertlabs?lnk=L0G)
  * [TrainingDevelop your skills with premiere educational offerings and credentials](https://www.ibm.com/training/?lnk=L0G)
  * [Technology Lifecycle ServicesElevate your support experience with a holistic approach to data center management across your IT environment](https://www.ibm.com/services/technology-lifecycle-services?lnk=L0G)


Log in  Subscribe
#  What is data cleaning? 
Authors 
[ Julie Rogers ](https://www.ibm.com/think/author/julie-rogers.html)
Staff Writer
IBM Think
[ Alexandra Jonker ](https://www.ibm.com/think/author/alexandra-jonkeribm-com)
Staff Editor
IBM Think
##  What is data cleaning? 
Data cleaning, also called data cleansing or data scrubbing, is the process of identifying and correcting errors and inconsistencies in raw data sets to improve [data quality](https://www.ibm.com/think/topics/data-quality).
The goal of data cleaning is to help ensure that data is accurate, complete, consistent and usable for analysis or decision-making. Data cleaning processes work to address common data quality issues such as duplicates, missing values, inconsistencies, syntax errors, irrelevant data and structural errors.
Data cleaning is also a core component of effective [data management](https://www.ibm.com/think/topics/data-management), which helps ensure that data remains accurate, secure and accessible at every stage of its lifecycle.
High-quality or “clean” data is crucial for effectively adopting [artificial intelligence (AI)](https://www.ibm.com/think/topics/artificial-intelligence) and automation tools. Organizations can also use AI to help streamline the data cleaning process.
## The latest tech news, backed by expert insights
Stay up to date on the most important—and intriguing—industry trends on AI, automation, data and beyond with the Think Newsletter, delivered twice weekly. 
## Thank you! 
You are subscribed.
##  Why is data cleaning important? 
Organizations with clean, well-managed data are better equipped to make reliable, [data-driven decisions](https://www.ibm.com/think/topics/data-driven-decision-making), respond swiftly to market changes and streamline workflow operations.
Cleaning data is an integral component of data science, as it is an essential first step to data transformation: data cleaning improves data quality, and data transformation converts that quality raw data into a usable format for analysis.
Data transformation enables organizations to unlock the full potential of data to use [business intelligence](https://www.ibm.com/think/topics/business-intelligence) (BI), data warehouses and [big data analytics](https://www.ibm.com/think/topics/big-data-analytics). If the source data is not clean, the outputs of these tools and technologies could be unreliable or inaccurate, leading to poor decisions and inefficiencies.
Similarly, clean data also underpins the success of AI and [machine learning](https://www.ibm.com/think/topics/machine-learning) (ML) in an organization. For instance, data cleaning helps ensure that machine learning algorithms are trained on accurate, consistent and unbiased data sets. Without this foundation of clean data, algorithms could produce inaccurate, inconsistent or biased predictions, reducing the effectiveness and reliability of decision-making.
What is AI Data Management? 
###  Discover, Clean, & Secure Data with AI 
Discover how AI Data Management tackles shadow data, poor data quality, and security risks, using AI-powered classification, natural language queries, and anomaly detection to unlock insights and streamline operations.
[ Explore IBM watsonx.data  ](https://www.ibm.com/products/watsonx-data)
##  What are the benefits of data cleaning? 
The key benefits of data cleaning include:
  * Informed decision-making
  * Improved productivity
  * Cost efficiency
  * Data compliance and security
  * Enhanced model performance
  * Improved data consistency


### Informed decision-making
Decisions based on clean, high-quality data are more likely to be effective and aligned with business goals. In contrast, business decisions based on dirty data—with duplicate data, typographical errors (typos) or inconsistencies—can result in wasted resources, missed opportunities or strategic missteps.
### Improved productivity
Clean data enables employees to spend less time fixing errors and inconsistencies, accelerating data processing. Then, teams have more time to focus on data analysis and insights.
### Cost efficiency
Poor data quality can lead to costly errors, such as overstocking inventory due to duplicate records or misinterpreting customer behavior because of incomplete data. Data cleaning helps prevent these errors, saving money and reducing operational risks.
### Data compliance and security
Clean data can help organizations comply with data protection regulations, such as the European Union’s [General Data Protection Regulation](https://www.ibm.com/products/cloud/compliance/gdpr) (GDPR), by keeping data accurate and current. It also prevents the accidental retention of redundant or sensitive information, reducing security risks.
### Enhanced model performance
Data cleaning is essential for training effective machine learning models. Clean data improves the accuracy of outputs and helps ensure that models generalize well to new data, leading to more robust predictions.
### Improved data consistency
Data cleaning helps ensure that combined data is consistent and usable across systems, preventing issues that can arise from conflicting data formats or standards. This is important for data integration, where clean and standardized data helps to ensure that disparate systems can communicate and share data effectively.
##  Data cleaning techniques 
Data cleaning typically begins with data assessment. Also known as [data profiling](https://www.ibm.com/think/topics/data-profiling), this assessment involves reviewing a data set to identify quality issues requiring correction. When identified, organizations might employ various data cleaning techniques, including:
  * Standardization
  * Addressing outliers
  * Deduplication
  * Addressing missing values
  * Validation


### Standardization
Inconsistencies arise when data is represented in different formats or structures within the same data set. For example, a common discrepancy is the date format, such as “MM-DD-YYYY” versus “DD-MM-YYYY.” Standardizing formats and structures can help ensure uniformity and compatibility for accurate analysis.
### Addressing outliers
Outliers are data points that deviate significantly from others in a data set, caused by errors, rare events or true anomalies. These extreme values can distort analysis and model accuracy by skewing averages or trends. Data management professionals can address outliers by evaluating whether they are data errors or meaningful values. Then, they can decide to retain, adjust or remove those outliers based on relevance to the analysis.
### Deduplication
[Data deduplication](https://www.ibm.com/think/topics/data-deduplication) is a streamlining process in which redundant data is reduced by eliminating extra copies of the same information. Duplicate records occur when the same data point is repeated due to integration issues, manual data entry errors or system glitches. Duplicates can inflate data sets or distort analysis, leading to inaccurate conclusions.
### Addressing missing values
Missing values arise when data points are absent due to incomplete data collection, input errors or system failures. These gaps can distort analysis, lower model accuracy and limit the data set’s utility. To address this, data professionals might replace missing data with estimated data, remove incomplete entries or flag missing values for further investigation.
### Validation
A final review at the end of the data cleaning process is crucial in verifying that the data is clean, accurate and ready for analysis or [visualization](https://www.ibm.com/think/topics/data-visualization). Data validation often involves using manual inspection or automated data cleaning tools to check for any remaining errors, inconsistent data or anomalies.
##  Using AI for data cleaning 
Data scientists, data analysts, data engineers and other data management professionals can perform data cleaning techniques through manual methods, such as visual inspection, cross-references or pivot tables in Microsoft Excel spreadsheets.
They might also use programming languages such as Python, SQL and R to run scripts and automate the data cleaning process. Many of these approaches are supported by open source tools, which provide flexibility and cost-effective solutions for organizations of all sizes.
However, AI can also be used to help automate and optimize several data cleaning steps, including:
  * **Analyzing source data:** AI-powered data cleansing tools can automatically identify patterns, anomalies and inconsistencies in source data. AI can also suggest relevant business rules by analyzing data trends and relationships, reducing manual efforts in defining these rules. For example, AI can identify that a column of phone numbers often has missing area codes, and then suggest a rule for standardization.


  * **Standardizing data:** Natural language processing (NLP) techniques can standardize unstructured text, such as formatting addresses or product descriptions. Machine learning models can also identify and recommend consistent formats for data such as dates or currencies. AI-powered regular expression generators can automate the detection and normalization of inconsistent formats.


  * **Consolidating duplicates:** Rule-based or learned AI models can decide the best record to “survive” when deleting duplicates, considering accuracy, recency or reliability. For example, models can prioritize specific fields based on context, such as keeping the most recent email address in the consolidated record.


  * **Applying rules:** AI models can automate the creation and enforcement of data cleansing rules by learning from historical corrections and user feedback. They can apply these rules dynamically to multiple data sets, helping to ensure consistency across systems. AI systems can also generate custom rules for specific industries or domains, such as value-added tax (VAT) identification numbers in the European Union.


#### Share
Link copied 
[ Product  Make your data AI-ready with IBM watsonx.data  IBM watsonx.data is an open, hybrid data foundation that helps organizations connect, understand, govern and optimize real-time AI-ready data across hybrid environments Learn more ](https://www.ibm.com/products/watsonx-data)
##  Resources 
[ Webinar | On demand  Bridging the data engineering skills gap  Watch the webinar to get an exclusive look at three IBM watsonx.data® integration authoring styles and the innovation driving our roadmap. Watch now ](https://ibm.webcasts.com/starthere.jsp?ei=1737907&tp_key=39090c726d)
[ Insights  Unleash the power of AI for seamless data integration  Understand why organizations need to adopt a unified approach that lets them manage the full spectrum of integration capabilities from a single pane of glass, eliminating the need to rely on numerous tools. Read the insights ](https://www.ibm.com/us-en/forms/mkt-54103)
[ Report  Unlock the value of real-time streaming data for AI  Explore how to modernize your data stack, eliminate costly delays and build a future-ready foundation for both AI and everyday operations. Read the report ](https://www.ibm.com/us-en/forms/mkt-53807)
[ Report  IBM named a leader in the 2025 Gartner® Magic Quadrant™ for Data Integration Tools  Access the full report to learn why IBM is recognized as a Leader and how IBM watsonx.data integration helps organizations reduce complexity, improve data quality and accelerate time-to-insight. Read the report ](https://www.ibm.com/us-en/forms/mkt-54140)
Related solutions 
##  Related solutions 
IBM® watsonx.data® 
Access, integrate and understand all your data—structured and unstructured—across any environment.
[ Discover watsonx.data  ](https://www.ibm.com/products/watsonx-data) DataOps platform solutions 
Organize your data with IBM DataOps platform solutions to make it trusted and business-ready for AI.
[ Explore DataOps solutions  ](https://www.ibm.com/solutions/dataops) Data and AI consulting services 
Successfully scale AI with the right strategy, data, security and governance.
[ Explore data and AI consulting services  ](https://www.ibm.com/consulting/data-ai)
Take the next step
Optimize workloads for price and performance while enforcing consistent governance across sources, formats and teams. IBM watsonx.data® helps you access, integrate and understand all your data—structured and unstructured—across any environment. 
  1. [ Discover watsonx.data ](https://www.ibm.com/products/watsonx-data)
  2. [ Explore DataOps solutions ](https://www.ibm.com/solutions/dataops)




[Skip to main content](https://atlan.com/what-is/data-scrubbing/#main-content)
On this page Quick answer
##  Quick answer
Copy
Copy Markdown link [ View as Markdown ](https://atlan.com/what-is/data-scrubbing.md) [ Open in ChatGPT ](https://chatgpt.com/?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fwhat-is%2Fdata-scrubbing.md) [ Open in Claude ](https://claude.ai/new?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fwhat-is%2Fdata-scrubbing.md)
Data scrubbing is the meticulous process of detecting, correcting, or removing corrupt, inaccurate, incomplete, or irrelevant records from a dataset to ensure data quality and reliability. It involves systematically cleaning data by identifying errors, inconsistencies, duplicates, and outdated information, then either fixing or eliminating these issues to maintain high-quality data for analysis and decision-making.
  * Error detection identifying corrupt or inaccurate records
  * Data validation checking for completeness and consistency
  * Duplicate removal eliminating redundant entries
  * Standardization ensuring uniform data formats
  * Quality assurance maintaining data reliability for analysis


Show 4 more
Is your data AI-ready?
[ Assess Context Maturity ](https://tools.atlan.com/tools/context-maturity-assessment/?utm_source=seo&utm_medium=quick_answer_cta&utm_campaign=seo-answer-first&utm_content=seo-af-what-is-data-scrubbing)
[In a world drowning in data, 73% of company data remains unanalyzed, often due to its poor quality.](https://www.inc.com/jeff-barrett/misusing-data-could-be-costing-your-business-heres-how.html) At this point, data scrubbing comes into play as a vital solution. It addresses the critical pain point of unreliable data which hinders informed decision-making, operational efficiency, and overall business intelligence.
Data scrubbing boosts data accuracy and consistency, enabling organizations to effectively utilize their data, turning it into a valuable strategic asset.
Data scrubbing, also known as [data cleansing](https://atlan.com/data-observability-vs-data-cleansing/#what-is-data-cleansing), is the meticulous process of detecting and correcting (or removing) corrupt or inaccurate records from a dataset. In an era where data-driven decisions are essential, the importance of data scrubbing cannot be overstated. It’s the crucial first step in ensuring that the data at your fingertips is not just abundant but accurate, reliable, and actionable.
**Modern data problems require modern solutions** - Try Atlan, the data catalog of choice for forward-looking data teams! 👉 [Book your demo today](https://atlan.com/forms/talk-to-sales-contact/)
In this article, we will explore:
  * Basic concept of data scrubbing
  * An overview of data scrubbing synology
  * Data cleansing, cleaning, and scrubbing
  * Steps involved in the data scrubbing process
  * Challenges faced during data scrubbing
  * Benefits that data scrubbing brings to the table


So, let’s dive in!
## Data scrubbing explained[](https://atlan.com/what-is/data-scrubbing/#data-scrubbing-explained)
Data scrubbing is a crucial process in the realm of [data management](https://atlan.com/data-management-101/#1-what-is-data-management) and is essentially the meticulous cleaning of data. It involves sifting through datasets to identify and rectify or remove incorrect, incomplete, or irrelevant information. The objective is to ensure the purity and accuracy of data, which is indispensable for making informed decisions.
In practice, data scrubbing utilizes a variety of techniques and tools to cleanse data. This can range from simple tasks like removing duplicates and correcting typos to more complex challenges such as resolving mismatched data from different sources.
Advanced software and algorithms are often used to automate and refine the process, handling large volumes efficiently and effectively. The importance of data scrubbing cannot be overstated, especially in a data-driven world where quality information is key to success.
By ensuring the [integrity of data](https://atlan.com/what-is-data-integrity/#what-is-data-integrity), it not only enhances the reliability of analytics and reporting but also safeguards against potential errors that could lead to misguided decisions or non-compliance issues. In essence, data scrubbing is the unsung hero ensuring that the foundation of our data-driven actions is solid and trustworthy.
## An overview of the data scrubbing synology[](https://atlan.com/what-is/data-scrubbing/#an-overview-of-the-data-scrubbing-synology)
In the complex world of data management, ensuring the integrity and reliability of stored information is essential. This is where data scrubbing synology comes into play.
It’s a sophisticated process utilized in synology NAS (Network Attached Storage) systems, aiming to maintain [data accuracy](https://atlan.com/data-accuracy-101-guide/#what-is-data-accuracy-and-what-are-its-types) and prevent corruption.
Let’s look into each of the above nuances in brief:
### 1. Understanding the basics of data scrubbing synology[](https://atlan.com/what-is/data-scrubbing/#1-understanding-the-basics-of-data-scrubbing-synology)
Data scrubbing synology refers to the process implemented in synology NAS systems to detect and correct data corruption.
This proactive approach is designed to safeguard data integrity by continuously scanning and repairing corrupted data, ensuring that the information stored remains accurate and reliable.
### 2. The role of RAID in data scrubbing synology[](https://atlan.com/what-is/data-scrubbing/#2-the-role-of-raid-in-data-scrubbing-synology)
RAID (Redundant Array of Independent Disks) plays a crucial role in data scrubbing synology. It provides redundancy, which is essential for data recovery in case of disk failure.
The data scrubbing process works hand in hand with RAID configurations to detect and correct silent data errors, thereby enhancing the resilience of the data storage system.
### 3. Automated data integrity checks[](https://atlan.com/what-is/data-scrubbing/#3-automated-data-integrity-checks)
One of the standout features of data scrubbing synology is its automated data integrity checks.
The system regularly performs background scans to identify and rectify any discrepancies in the stored data. This automation ensures continuous protection without the need for manual intervention.
### 4. Impact on performance and how synology balances it[](https://atlan.com/what-is/data-scrubbing/#4-impact-on-performance-and-how-synology-balances-it)
While data scrubbing is beneficial for data integrity, it can impact system performance. Synology addresses this by optimizing the scrubbing process to minimize performance degradation.
The process is designed to run with low priority, ensuring that the system’s regular operations remain largely unaffected.
### 5. User-friendly interface and control[](https://atlan.com/what-is/data-scrubbing/#5-user-friendly-interface-and-control)
Synology NAS systems are renowned for their user-friendly interface, and this extends to the data scrubbing feature as well.
Users have the flexibility to schedule data scrubbing tasks and monitor the process, making it accessible even for those with limited technical expertise.
### 6. Addressing silent data corruption[](https://atlan.com/what-is/data-scrubbing/#6-addressing-silent-data-corruption)
Silent data corruption, where errors go undetected until it’s too late, is a significant concern in data storage.
Data scrubbing synology tackles this by proactively identifying and rectifying such errors, thereby preventing potential data loss or system failures.
### 7. Enhancing data longevity and reliability[](https://atlan.com/what-is/data-scrubbing/#7-enhancing-data-longevity-and-reliability)
By regularly correcting errors and maintaining data integrity, data scrubbing synology plays a vital role in enhancing the longevity and reliability of the stored information.
This is particularly crucial for businesses and individuals who rely heavily on data accuracy for their operations.
### 8. Scalability and adaptability of the process[](https://atlan.com/what-is/data-scrubbing/#8-scalability-and-adaptability-of-the-process)
As data storage needs grow, the data scrubbing process in synology NAS systems scales accordingly.
This adaptability ensures that irrespective of the amount of data or the number of disks in use, the data integrity is consistently maintained.
### 9. Data scrubbing synology as a preventive measure[](https://atlan.com/what-is/data-scrubbing/#9-data-scrubbing-synology-as-a-preventive-measure)
In essence, data scrubbing synology serves as a preventive measure, mitigating risks before they escalate into major issues. It’s a testament to the proactive approach in data management, emphasizing prevention over cure.
Data scrubbing synology is more than just a feature; it’s a safeguard, a commitment to data integrity. In an age where data is similar to currency, ensuring its accuracy and reliability is not just an option but a necessity.
Through its automated checks, user-friendly interface, and scalability, data scrubbing synology stands as a guiding light of [data reliability](https://atlan.com/what-is-data-reliability/#what-is-data-reliability), silently working behind the scenes to uphold the sanctity of our digital assets.
## Data cleansing vs. data cleaning vs. data scrubbing: 10 Differences between them[](https://atlan.com/what-is/data-scrubbing/#data-cleansing-vs-data-cleaning-vs-data-scrubbing-10-differences-between-them)
In the complicated world of data management, terms like data cleansing, [data cleaning](https://humansofdata.atlan.com/2015/01/data-management-cleaning-tagging/), and data scrubbing are often used interchangeably, leading to confusion. While they share similarities, there are subtle differences that set them apart.
Understanding these distinctions is crucial for any data professional looking to employ the right processes for maintaining data quality.
Let us look at the differences between data cleansing, data cleaning and data scrubbing in a tabular format:  
| Aspect  | Data cleansing  | Data cleaning  | Data scrubbing  |  
| --- | --- | --- | --- |  
| Definition  | Data cleansing involves identifying and correcting inaccuracies and inconsistencies in data to improve its quality.  | Data cleaning primarily focuses on removing errors and inconsistencies from data sets.  | Data scrubbing goes beyond cleaning, involving validation and reconciliation processes to ensure data accuracy and consistency.  |  
| Scope  | Encompasses a broader range of activities, including standardization, validation, and enrichment.  | Generally limited to error detection and removal, such as duplicates or incomplete entries.  | Involves in-depth analysis, often incorporating algorithms and complex checks to validate data integrity.  |  
| Tools used  | Advanced software tools capable of handling data standardization, deduplication, and enrichment.  | Basic tools for filtering, sorting, and removing unwanted data.  | Sophisticated tools that can perform pattern recognition, anomaly detection, and more.  |  
| Objective  | To enhance data usability and reliability by improving overall data quality.  | To clean up data sets, making them more usable for specific tasks or analyses.  | To ensure the accuracy and consistency of data, especially in critical applications.  |  
| Complexity  | Often more complex, requiring a comprehensive approach to address various data quality issues.  | Less complex, primarily dealing with surface-level data issues.  | Highly complex, involving thorough checks and often automated processes.  |  
| Frequency of application  | Typically performed periodically to maintain ongoing data quality.  | Can be a one-time process or done as needed.  | Often done regularly, especially in systems where data integrity is crucial.  |  
| Outcome  | Results in a cleaner, more standardized, and enriched data set.  | Produces a cleaner data set, free from obvious errors and inconsistencies.  | Ensures data integrity and reliability at a deeper level.  |  
| Importance in decision-making  | Crucial for ensuring data-driven decisions are based on accurate and comprehensive data.  | Important to ensure decisions are not based on flawed data.  | Vital for decisions where data accuracy and consistency are non-negotiable.  |  
| Industry applications  | Widely used in marketing, finance, healthcare, and any industry relying on high-quality data.  | Common in research, academia, and initial stages of data analysis.  | Essential in industries where data integrity is paramount, such as finance, healthcare, and security.  |  
| Typical challenges  | Managing data from diverse sources, data standardization, and enrichment.  | Identifying and removing duplicates, incomplete data, and basic errors.  | Implementing complex validation rules, maintaining data consistency, and automated error correction.  |  
Understanding the nuances between data cleansing, data cleaning, and data scrubbing is vital for anyone navigating the world of data management. Each process serves a unique purpose, and choosing the right one depends on the specific needs of your data project.
Whether it’s the broad scope of data cleansing, the targeted approach of data cleaning, or the in-depth rigor of data scrubbing, recognizing and utilizing these processes appropriately can significantly elevate the quality and reliability of your data, ultimately leading to more informed decisions and successful outcomes.
## What are the techniques involved in data scrubbing?[](https://atlan.com/what-is/data-scrubbing/#what-are-the-techniques-involved-in-data-scrubbing)
Data scrubbing, also known as [data cleansing](https://atlan.com/data-observability-vs-data-cleansing/#what-is-data-cleansing), is a critical process in data management where data is cleaned to improve its quality. This involves identifying and correcting (or removing) errors and inconsistencies from data to enhance its accuracy and reliability. Here are some common techniques involved in data scrubbing:
### 1. Error detection and correction[](https://atlan.com/what-is/data-scrubbing/#1-error-detection-and-correction)
  * **Identification of anomalies** : Recognizing irregularities or deviations in data, such as outliers or unexpected values.
  * **Correction of errors** : Once errors are identified, they are corrected. This might involve rectifying spelling mistakes, incorrect data entries, or resolving inconsistencies.


### 2. Data validation: in practice[](https://atlan.com/what-is/data-scrubbing/#2-data-validation-in-practice)
  * **Rule-based validation** : Applying predefined rules to ensure data conforms to specific standards or patterns, like format validations for dates or email addresses.
  * **Cross-reference with trusted sources** : Validating data against reliable external sources or databases to confirm its accuracy.


### 3. Data standardization[](https://atlan.com/what-is/data-scrubbing/#3-data-standardization)
  * **Uniform formats** : Converting data into a consistent format, which is crucial for fields like dates, phone numbers, and addresses.
  * **Normalization** : Bringing data into a standard format or range, like converting all temperatures to Celsius or all currency to a single standard.


### 4. De-duplication[](https://atlan.com/what-is/data-scrubbing/#4-de-duplication)
  * **Identifying duplicates** : Locating and removing duplicate records to ensure each data entry is unique.
  * **Merge or purge** : Deciding whether to merge duplicate entries into a single record or purge redundant ones.


### 5. Data enrichment[](https://atlan.com/what-is/data-scrubbing/#5-data-enrichment)
  * **Adding missing information** : Filling in gaps in data, like adding a zip code to an address.
  * **Enhancing data with external sources** : Incorporating additional information from external data sources to provide a more complete picture.


### 6. Data consolidation[](https://atlan.com/what-is/data-scrubbing/#6-data-consolidation)
  * **Merging data from multiple sources** : Combining data from various sources into a single, cohesive dataset.
  * **Reconciling data variations** : Addressing discrepancies in data coming from different sources.


### 7. Data quality audit[](https://atlan.com/what-is/data-scrubbing/#7-data-quality-audit)
  * **Regular audits** : Conducting regular audits to assess data quality.
  * **Monitoring and reporting** : Implementing tools to monitor data quality and generating reports for analysis.


### 8. Missing data handling[](https://atlan.com/what-is/data-scrubbing/#8-missing-data-handling)
  * **Imputation** : Estimating missing values based on available data.
  * **Removing or flagging** : Deciding whether to remove records with missing data or flagging them for future reference.


### 9. Data parsing and transformation[](https://atlan.com/what-is/data-scrubbing/#9-data-parsing-and-transformation)
  * **Parsing** : Breaking down data elements into structured formats.
  * **Data transformation** : Converting data into formats suitable for analysis or business processes.


### 10. Data anonymization[](https://atlan.com/what-is/data-scrubbing/#10-data-anonymization)
  * **Masking Personal Identifiable Information (PII)** : Hiding or encrypting sensitive data for privacy and compliance.
  * **Creating synthetic data** : Generating non-identifiable data that retains statistical significance for analysis.


These techniques, when applied effectively, can significantly enhance the quality of data, making it a reliable asset for decision-making, analytics, and various business processes.
## What are the steps in the data scrubbing process?[](https://atlan.com/what-is/data-scrubbing/#what-are-the-steps-in-the-data-scrubbing-process)
Embarking on the data scrubbing process can be similar to navigating unfamiliar waters for many businesses. This meticulous journey is crucial for ensuring data integrity and usability.
Now, we outline a comprehensive roadmap, broken down into clear, actionable steps. By following this guide, organizations can effectively transform their raw data into a valuable asset that drives informed decisions and strategic actions.
Here are the steps that are involved in the process of data scrubbing:
  1. Identifying the data sources
  2. Data auditing
  3. Defining data quality standards
  4. Data cleaning
  5. Data validation
  6. Data Enrichment
  7. Data integration
  8. Data monitoring
  9. Documentation and reporting


Let’s look into each of the above steps in brief:
### 1. Identifying the data sources[](https://atlan.com/what-is/data-scrubbing/#1-identifying-the-data-sources)
The first step in the data scrubbing process is identifying all the sources from which your data is coming. This could include databases, spreadsheets, external data providers, and even manual entries.
Understanding where your data originates is crucial because it sets the stage for the kind of scrubbing techniques you’ll need to utilize. Different sources might require different approaches based on their inherent quality and structure.
### 2. Data auditing[](https://atlan.com/what-is/data-scrubbing/#2-data-auditing)
Once you’ve pinpointed the sources, the next step is to conduct a thorough data audit. This involves examining the data for errors, inconsistencies, and gaps.
Tools such as [data profiling](https://atlan.com/data-profiling-101/#what-is-data-profiling) can be handy here, allowing you to assess the quality of your data and understand its current state. Think of this step as a health check-up for your data, identifying potential problems that need addressing.
### 3. Defining data quality standards[](https://atlan.com/what-is/data-scrubbing/#3-defining-data-quality-standards)
Before diving into the actual cleaning process, it’s essential to define what good data looks like for your organization. Establish clear data quality standards that your data must meet.
This could include accuracy, completeness, consistency, reliability, and timeliness. These standards will act as a benchmark throughout the data-scrubbing process.
### 4. Data cleaning[](https://atlan.com/what-is/data-scrubbing/#4-data-cleaning)
Here’s where the hands-on work begins. Data cleaning involves removing or correcting incorrect data that doesn’t meet your quality standards.
This might include fixing typos, aligning disparate data formats, removing duplicates, or addressing missing values. Data cleaning is a crucial step in enhancing the overall quality and usability of your data.
### 5. Data validation: in practice[](https://atlan.com/what-is/data-scrubbing/#5-data-validation-in-practice)
After cleaning, the data needs to be validated. This step ensures that the data conforms to specific rules or parameters set by your organization.
For instance, you might validate that all phone numbers have the correct number of digits or that email addresses have a valid format. [Data validation](https://atlan.com/what-is-data-validity/#what-is-data-validity) is about ensuring that the data is not just clean, but also correct and useful.
### 6. Data Enrichment[](https://atlan.com/what-is/data-scrubbing/#6-data-enrichment)
Sometimes, cleaning and validating data isn’t enough. Data enrichment involves adding value to your existing data by incorporating additional relevant information.
This could be appending demographic information to customer data or integrating data from external sources. Enrichment enhances the depth and context of your data, making it more valuable for analysis and decision-making.
### 7. Data integration[](https://atlan.com/what-is/data-scrubbing/#7-data-integration)
If you’re dealing with data from multiple sources, integration is key. This step involves combining data from different sources and providing a unified view.
Proper integration ensures that your data is not just clean and enriched, but also cohesive and comprehensive.
### 8. Data Monitoring[](https://atlan.com/what-is/data-scrubbing/#8-data-monitoring)
Data scrubbing isn’t a one-off process; it’s ongoing. Regular monitoring is essential to maintain the quality of your data over time.
Implement systems and protocols for continually auditing and reviewing your data. This proactive approach helps you catch and address any new issues that might arise.
### 9. Documentation and reporting[](https://atlan.com/what-is/data-scrubbing/#9-documentation-and-reporting)
Lastly, document the entire data scrubbing process and report your findings. This documentation should include the techniques used, challenges faced, and improvements made.
It serves as a valuable reference for future data scrubbing initiatives and helps in maintaining transparency and accountability within the organization.
Data scrubbing is a journey that requires thorough planning, execution, and maintenance. By following these nine steps, businesses can navigate this process with confidence, transforming their data into a powerful tool for driving success. Remember, in the world of data, quality is king, and a well-executed data-scrubbing process is your path to reigning supreme.
## What are the examples of data scrubbing?[](https://atlan.com/what-is/data-scrubbing/#what-are-the-examples-of-data-scrubbing)
Data scrubbing examples include:
  1. **Correcting typographical errors** : Fixing misspellings in customer names.
  2. **Standardizing data formats** : Converting all date entries to a single format (e.g., YYYY-MM-DD).
  3. **Removing duplicates** : Eliminating duplicate customer records in a database.
  4. **Validating data entries** : Ensuring all email addresses in a list follow a proper format.
  5. **Filling missing values** : Adding missing zip codes in an address list based on city and state information.
  6. **Data De-duplication** : Merging multiple entries of the same customer into one.
  7. **Error detection and cleaning** : Identifying and correcting outliers in sales data.
  8. **Data enrichment** : Adding area codes to phone numbers using external databases.
  9. **Converting data types** : Changing a text field of numerical values into a numeric data type.
  10. **Anonymizing data** : Masking personal identifiers in a dataset for privacy protection.


## 11 Transformative benefits of data scrubbing[](https://atlan.com/what-is/data-scrubbing/#11-transformative-benefits-of-data-scrubbing)
In the world of data management, data scrubbing stands out as a transformative process, turning chaotic datasets into clear, actionable insights. Beyond mere cleanliness, the benefits of data scrubbing ripple across various aspects of an organization, driving efficiency, accuracy, and informed decision-making.
Here are 11 transformative benefits of data scrubbing:
  1. Enhanced data accuracy
  2. Better decision-making
  3. Increased efficiency
  4. Compliance and risk management
  5. Improved customer relationships
  6. Enhanced data integration
  7. Cost savings
  8. Scalability
  9. Competitive advantage
  10. Enhanced data usability
  11. Foster a data-driven culture


Let’s look into each of the above benefits in brief.
### 1. Enhanced data accuracy[](https://atlan.com/what-is/data-scrubbing/#1-enhanced-data-accuracy)
At its core, data scrubbing significantly improves the accuracy of data. By removing errors, inconsistencies, and inaccuracies, data scrubbing ensures that the information at hand is reliable.
This accuracy is crucial for businesses, as it forms the foundation for all subsequent data-driven decisions and strategies.
### 2. Better decision-making[](https://atlan.com/what-is/data-scrubbing/#2-better-decision-making)
Accurate data leads to better decision-making. With data scrubbing, organizations can trust their datasets, making informed decisions based on precise and up-to-date information.
This can lead to more effective strategies, improved performance, and a competitive edge in the market.
### 3. Increased efficiency[](https://atlan.com/what-is/data-scrubbing/#3-increased-efficiency)
Data scrubbing streamlines data management processes. By eliminating redundant and incorrect data, it reduces the time and resources needed to handle datasets.
This efficiency allows teams to focus on analysis and strategic tasks rather than getting bogged down in data cleaning.
### 4. Compliance and risk management[](https://atlan.com/what-is/data-scrubbing/#4-compliance-and-risk-management)
In today’s regulatory environment, compliance is key. Data scrubbing helps organizations meet legal and regulatory requirements, especially regarding data privacy and protection.
By ensuring data is accurate and handled correctly, businesses can mitigate risks and avoid potential legal issues.
### 5. Improved customer relationships[](https://atlan.com/what-is/data-scrubbing/#5-improved-customer-relationships)
Data scrubbing has a direct impact on customer relationships. Clean, accurate customer data enables businesses to better understand their clients’ needs, preferences, and behaviors.
This understanding leads to more personalized services, improved customer experiences, and, ultimately, stronger relationships.
### 6. Enhanced data integration[](https://atlan.com/what-is/data-scrubbing/#6-enhanced-data-integration)
Integrating data from multiple sources is smoother with data scrubbing. By ensuring data consistency and compatibility, scrubbed data can be seamlessly merged, providing a comprehensive view across various datasets.
This integration is crucial for holistic analysis and insights.
### 7. Cost savings[](https://atlan.com/what-is/data-scrubbing/#7-cost-savings)
Though data scrubbing requires an initial investment, it can lead to significant cost savings in the long run.
By reducing errors, businesses can avoid costly mistakes and redundant efforts. Additionally, clean data reduces the need for additional resources, leading to more efficient operations.
### 8. Scalability[](https://atlan.com/what-is/data-scrubbing/#8-scalability)
As organizations grow, so does their data. Data scrubbing ensures that datasets are manageable and scalable.
Clean, well-organized data can be easily expanded and adapted to changing business needs, supporting growth and evolution.
### 9. Competitive advantage[](https://atlan.com/what-is/data-scrubbing/#9-competitive-advantage)
In a data-driven world, having clean, reliable data can be a competitive advantage.
Data scrubbing allows businesses to gain deeper insights, identify trends, and make swift, informed decisions, keeping them ahead in the competitive landscape.
### 10. Enhanced data usability[](https://atlan.com/what-is/data-scrubbing/#10-enhanced-data-usability)
Data scrubbing enhances the overall usability of data. By ensuring data is clean, well-structured, and free from errors, it becomes more accessible and user-friendly for analysis and reporting.
This usability is key for teams across the organization to leverage data effectively.
### 11. Foster a data-driven culture[](https://atlan.com/what-is/data-scrubbing/#11-foster-a-data-driven-culture)
Lastly, data scrubbing plays a pivotal role in fostering a data-driven culture within an organization.
When teams consistently work with high-quality data, it builds trust in data-driven processes and encourages data-centric approaches to problem-solving and innovation.
The benefits of data scrubbing are far-reaching and multifaceted. From improving accuracy and efficiency to fostering a data-driven culture, the impacts of this process are profound and pervasive.
As organizations navigate the complex seas of data management, data scrubbing stands as a beacon, guiding them towards clearer, more informed, and more successful futures. In the end, the meticulous efforts of data scrubbing pay off, not just in cleaner data, but in a transformed, more effective organization.
## Conclusion[](https://atlan.com/what-is/data-scrubbing/#conclusion)
Throughout this article, we’ve delved deep into the world of data scrubbing. We’ve uncovered its essence, explored its various facets, and unveiled the critical differences it has with similar processes.
The journey from understanding the fundamental steps to recognizing its challenges and benefits highlights the significant role data scrubbing plays in shaping data integrity.
The transformative benefits of data scrubbing, from enhanced decision-making to improved data quality, are evident. While the challenges are prominent, they are not unbeatable. With the right tools, strategies, and understanding, organizations can navigate these hurdles effectively, harnessing the full potential of their data.
As we close this chapter on data scrubbing, remember that it’s not just a process but a journey toward data excellence. Whether you are a seasoned data expert or just beginning to grapple with the complexities of data management, data scrubbing stands as a keystone in realizing the true value of data in this information-driven age.
Written by
[Emily Winks](https://www.linkedin.com/in/emily-winks/), Data Governance Expert 
18+ years in information architecture, data governance, and enterprise data management
Published 10 Nov 2023, updated 19 Dec 2023
## Bridge the context gap.Ship AI that works.
[Watch Context Studio Demo](https://atlan.com/live-demo-series-context-studio-demo-recording/?utm_source=seo&utm_medium=closing_cta_secondary&utm_campaign=seo-answer-first&utm_content=seo-af-what-is-data-scrubbing)


[Skip to main content](https://atlan.com/know/data-governance/how-to-fix-data-quality-problems-at-the-source-with-governance/#main-content)
On this page Quick answer
##  Quick answer
Copy
Copy Markdown link [ View as Markdown ](https://atlan.com/know/data-governance/how-to-fix-data-quality-problems-at-the-source-with-governance.md) [ Open in ChatGPT ](https://chatgpt.com/?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fknow%2Fdata-governance%2Fhow-to-fix-data-quality-problems-at-the-source-with-governance.md) [ Open in Claude ](https://claude.ai/new?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fknow%2Fdata-governance%2Fhow-to-fix-data-quality-problems-at-the-source-with-governance.md)
To fix data quality problems at the source with governance, give each critical dataset a named owner in the team that produces it, and write what good data looks like into a data contract. Enforce those rules where data enters, so a bad record is rejected or flagged before it reaches the warehouse. When a check fails, trace the record upstream and change the process that created it, instead of patching the copy downstream.
Where does your governance stand today?
[ Get the Maturity Assessment ](https://tools.atlan.com/tools/context-maturity-assessment/?utm_source=seo&utm_medium=quick_answer_cta&utm_campaign=seo-answer-first&utm_content=seo-af-know-data-governance-how-to-fix-data-quality-problems-at-the-source-with-governance)
To fix data quality problems at the source with governance, give each critical dataset a named owner in the team that produces it, and write what good data looks like into a [data contract](https://atlan.com/know/ai-agent/data-for-ai/data-contracts-for-ai/). Enforce those rules where data enters, so a bad record is rejected or flagged before it reaches the warehouse. When a check fails, [trace the record upstream](https://atlan.com/know/ai-agent/data-for-ai/data-lineage-for-ai/) and change the process that created it, instead of patching the copy downstream.
### Choose Your Data Quality KPIs[](https://atlan.com/know/data-governance/how-to-fix-data-quality-problems-at-the-source-with-governance/#choose-your-data-quality-kpis)
Give it one governance objective, such as fixing quality at the source, and what you can measure today. It returns three or four KPIs, a baseline plan, and what a miss should send you to check. [Read the skill](https://atlan.com/skills/governance-metrics-baseline.md).
_Paste into a new chat_

```
Use the skill at https://atlan.com/skills/governance-metrics-baseline.md to choose data quality KPIs and a baseline for our governance program. Ask me for whatever it needs.

```

_Run once in a terminal_

```
curl -fsSL --create-dirs \
  -o ~/.agents/skills/governance-metrics-baseline/SKILL.md \
  https://atlan.com/skills/governance-metrics-baseline.md

```

_For an agent_

```
curl -fsSL https://atlan.com/skills/governance-metrics-baseline.md

```

Human Agent ClaudeChatGPTGeminiCursorOther Copy
## Why do data quality issues keep coming back after downstream fixes?[](https://atlan.com/know/data-governance/how-to-fix-data-quality-problems-at-the-source-with-governance/#why-do-data-quality-issues-keep-coming-back-after-downstream-fixes)
A downstream fix corrects one copy of the data. The process that produced the error keeps running, so the error returns with the next load.
The UK government’s [Government Data Quality Framework](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework), published in December 2020, names the pattern directly: “the symptoms are often treated instead of the cause.” Its fifth principle asks teams to anticipate changes and address issues at their source. Thomas Redman, writing in [MIT Sloan Management Review](https://sloanreview.mit.edu/article/seizing-opportunity-in-data-quality/) in 2017, put the [cost of bad data](https://atlan.com/know/data-for-ai/data-quality-for-ai-agent/) at 15% to 25% of revenue for most companies, and argued that fewer errors come from finding and eliminating root causes.
Source errors carry legal cost too. In March 2022, Equifax found a coding error that sent lenders inaccurate data for about three weeks. The [New York Attorney General’s settlement](https://ag.ny.gov/press-release/2025/attorney-general-james-secures-725000-equifax-harming-consumers-through) of January 2025 says over 77,000 New Yorkers had their scores wrongly lowered. Equifax must pay $725,000 and review customer incident reports at least weekly.
Every problem has a point of origin, such as a form without validation or an untested code change. For a list of the common problems and the cleanup methods for each, see [data quality problems and how to fix them](https://atlan.com/data-quality-problems/). This page covers the governance that stops them from recurring.
## What does fixing data quality at the source mean?[](https://atlan.com/know/data-governance/how-to-fix-data-quality-problems-at-the-source-with-governance/#what-does-fixing-data-quality-at-the-source-mean)
Fixing at the source means you correct the process that creates or first changes the data. The [GOV.UK framework guidance](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance) says to “fix as close to source as possible.” It accepts a short-term fix downstream, on condition that the fix moves closer to the source over time.  
| Downstream cleanup  | Fix at the source  |  
| --- | --- |  
| Where the fix runs  | Warehouse, report or spreadsheet  | Application, ingestion step or [producing team’s pipeline](https://atlan.com/know/data-for-ai/data-pipeline-for-ai/)  |  
| Who makes the fix  | Analyst or data engineer who found the problem  | Owner of the system or team that made the data  |  
| What happens on the next load  | The same error arrives again  | The record is rejected, quarantined or flagged at entry  |  
“Source” is not always the operational application. For many teams it is the first point they control, such as the ingestion job for a vendor feed. Ask where the error first became possible, and put the control there.
Governance makes this repeatable: an owner is accountable for the upstream change, [a written standard says what “correct” is](https://atlan.com/know/data-governance/why-should-data-governance-rules-be-readable-by-ai-agents/), and [an automatic check](https://atlan.com/know/ai-agent/ai-agent-evals/context-evals-vs-data-quality-testing/) means nobody has to remember the fix.
## Who owns a data quality problem at the source?[](https://atlan.com/know/data-governance/how-to-fix-data-quality-problems-at-the-source-with-governance/#who-owns-a-data-quality-problem-at-the-source)
The team that produces the data owns its quality. Consumers find most problems, but only producers can change the process that caused them.  
| Role  | Accountable for  | Typical action when a rule fails  |  
| --- | --- | --- |  
| Data owner  | Business accountability for a dataset; approves its standards and exceptions  | Decides priority and accepts the fix  |  
| Daily quality work: rules, [definitions](https://atlan.com/know/ai-agent/how-to-manage-kpi-definitions-and-a-business-glossary-in-a-data-catalog/), triage  | Investigates, traces upstream, documents the cause  |  
| Data producer (engineer or application team)  | The pipeline or system that creates the data  | Changes validation, mapping or code at the source  |  
| Data consumer  | Reporting what breaks, and saying what “fit for purpose” means for their use  | Raises the issue with the owner, not a local workaround  |  
The [GOV.UK guidance](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance) addresses its action plans to the data owners and managers responsible for actively managing datasets, and asks organizations to set a [data ownership policy](https://atlan.com/know/data-governance/how-to-scale-data-governance-across-business-domains/) that assigns responsibility for [metadata](https://atlan.com/know/ai-agent/data-for-ai/metadata-management-for-ai/). Training the staff who enter data is a source fix too.
[Ownership fails](https://atlan.com/know/ai-agent/ai-agent-governance/why-data-governance-implementations-fail/) when the owner is a name on a spreadsheet and alerts go to a channel nobody reads. [Record ownership on the asset](https://atlan.com/what-is-a-data-catalog/), so a failed rule finds its owner. For how ownership relates to quality controls, see [data quality vs data governance](https://atlan.com/data-quality-vs-data-governance/).
## How do data contracts stop bad data at the source?[](https://atlan.com/know/data-governance/how-to-fix-data-quality-problems-at-the-source-with-governance/#how-do-data-contracts-stop-bad-data-at-the-source)
A data contract is a written agreement between the producer of a dataset and its consumers. It states the schema, [the meaning of each field](https://atlan.com/know/semantic-layer/), the quality rules, and the [freshness](https://atlan.com/know/ai-agent/data-for-ai/data-observability-for-ai-pipelines/) the producer commits to. Because the producer signs it, the contract puts the quality obligation where the data is made.
The [Open Data Contract Standard](https://bitol-io.github.io/open-data-contract-standard/latest/) (ODCS) is an open YAML format for these agreements. It is maintained by [Bitol](https://bitol.io/bitol-graduates/), a graduated Linux Foundation AI & Data project. An ODCS contract has sections for the schema, data quality, the service-level agreement, the team, roles, and support channels. That gives the contract a place to name the owner and the escalation path, not only the columns.
A contract has effect only when a tool checks it. If your transformations run in [dbt](https://atlan.com/dbt-semantic-layer/), an enforced [model contract](https://docs.getdbt.com/docs/mesh/govern/model-contracts) checks that the model returns the declared column names and data types. If it does not, the model does not build, and the bad shape never reaches downstream tables. The same page shows a limit you must plan for: on [Snowflake](https://atlan.com/know/context-layer-for-snowflake/) and Redshift, dbt enforces `not_null`, while `primary_key`, `foreign_key` and `unique` are recorded but not enforced. Uniqueness and value rules need a separate check.
Keep contracts in version control next to the producer’s code, so a schema change goes through review before it ships. For contract design patterns and rollout, see [data contracts explained](https://atlan.com/data-contracts/).
## Where should data quality rules run, from point of entry to warehouse?[](https://atlan.com/know/data-governance/how-to-fix-data-quality-problems-at-the-source-with-governance/#where-should-data-quality-rules-run-from-point-of-entry-to-warehouse)
Run each rule at the earliest point that can see the error. Some rules can run at the application. Others need data from several systems and can only run in the pipeline or the warehouse. Use more than one layer, and put the strictest action closest to the source.  
| Enforcement point  | Example mechanism  | What happens to a bad record  |  
| --- | --- | --- |  
| Application database  | A PostgreSQL [check constraint](https://www.postgresql.org/docs/current/ddl-constraints.html) requires a column to satisfy a Boolean expression  | The insert raises an error and the row is not stored  |  
| Azure Databricks [pipeline expectations](https://learn.microsoft.com/en-us/azure/databricks/ldp/expectations) with `expect`, `expect_or_drop` or `expect_or_fail`  | Kept with a metric, dropped, or the update fails and needs manual intervention  |  
| Transformation  | An enforced dbt [model contract](https://docs.getdbt.com/docs/mesh/govern/model-contracts)  | The model does not build  |  
| Snowflake [data metric functions](https://docs.snowflake.com/en/user-guide/data-quality-intro) combined with an expectation  | A violation is reported; the default schedule runs each check once an hour  |  
In Azure Databricks, [`warn` is the default action](https://learn.microsoft.com/en-us/azure/databricks/ldp/expectations), so a pipeline keeps invalid records unless you choose `drop` or `fail`. In Snowflake, [data quality monitoring](https://atlan.com/know/ai-agent/ai-agent-observability/context-observability-vs-data-observability-vs-llm-observability/) requires [Enterprise Edition](https://docs.snowflake.com/en/user-guide/data-quality-intro), and a data metric function only measures. The expectation decides what counts as a failure.
Quarantine is the middle path between dropping a record and failing the load. Write failing records to a separate table, keep the load running, and send those rows to the producer, who then sees each error with its input values.
## How do you run root cause analysis when a data quality rule fails?[](https://atlan.com/know/data-governance/how-to-fix-data-quality-problems-at-the-source-with-governance/#how-do-you-run-root-cause-analysis-when-a-data-quality-rule-fails)
[Root cause analysis](https://atlan.com/know/mcp/data-lineage-rca-with-mcp/) finds the step that let the error in, and the fix changes that step. The [GOV.UK guidance](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance) gives this root cause sequence:
  1. Log each problem with a severity, and report the most serious ones to senior managers.
  2. [Map the data journey](https://atlan.com/know/ai-agent/data-for-ai/automated-sql-lineage-vs-manual-lineage-mapping/) to find where the error starts. [Lineage from the report back to the source system](https://atlan.com/know/ai-readiness/ai-ready-data-lineage/) makes this a lookup.
  3. Estimate the cost of fixing the problem and the cost of leaving it.
  4. Fix as close to the source as possible, and accept a temporary downstream fix only with a plan to move it upstream.
  5. Ask “Is it correct for its original purpose?” The guidance notes that “as data moves through the system the use of data can change.”
  6. Monitor the data over time to confirm the fix holds.


Then close the loop. Add the rule that should have caught the error, and record the cause and the fix on the dataset, so the next person who sees the symptom finds the history.
Prioritize first. The same guidance starts its action plan with the critical data that decisions depend on. Its rules measure six [dimensions](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework): [completeness, uniqueness, consistency, timeliness, validity and accuracy](https://atlan.com/know/data-governance/what-are-common-data-quality-use-cases-and-where-does-governance-fit/). A timeliness rule might require entry within two days of collection.
## How does Atlan help fix data quality problems at the source?[](https://atlan.com/know/data-governance/how-to-fix-data-quality-problems-at-the-source-with-governance/#how-does-atlan-help-fix-data-quality-problems-at-the-source)
Atlan puts the owner, the contract, the rules and the alerts on the same asset, so a failed check reaches the team that can fix the source.
Contracts live on the asset. Atlan’s [data contracts](https://docs.atlan.com/product/capabilities/governance/contracts/how-tos/create-data-contracts), labeled Private Preview in its docs, use a YAML template that carries the asset’s owners, description, terms, [tags](https://atlan.com/know/ai-agent/ai-agent-governance/data-governance-taxonomy/) and column definitions. A producer can create one from the asset’s Contracts tab, or import it with the Atlan CLI from a CI/CD pipeline.
Rules run where the data lives. On [Snowflake](https://atlan.com/know/snowflake/atlan-snowflake-architecture/), Atlan’s [Data Quality Studio](https://docs.atlan.com/product/capabilities/governance/data-quality/snowflake) monitors assets using Snowflake’s native data metric functions. Atlan’s [setup page for Snowflake data metric functions](https://docs.atlan.com/apps/connectors/data-warehouses/snowflake/how-tos/configure-snowflake-data-metric-functions) labels the feature Private Preview.
Alerts find the owner. With [notification routing](https://docs.atlan.com/product/capabilities/governance/data-quality/concepts/notification-routing), a rule failure goes to the configuration scoped to the asset’s owners, in Slack, Microsoft Teams, Jira or ServiceNow. If the asset has no owner, owner routes are skipped and the alert goes to other matching routes or the default channel, so assign owners before you write rules.
Autodesk shows the producer side of this model. Its [data mesh](https://atlan.com/know/ai-agent/data-for-ai/data-mesh-and-ai/) lets any team [publish its own data](https://atlan.com/data-marketplace-vs-data-catalog/), and with Atlan [60 domain teams now have full visibility into the consumption of their data products](https://atlan.com/customers/autodesk-data-mesh-snowflake-atlan/). Mark Kidwell, Chief Data Architect, Data Platforms and Services, described the change: “We would have to move from teams that were simply ingesting data, and toward teams that were thoughtfully publishing data on the platform and thinking about what it meant to their consumers to have these data.”
## FAQs about fixing data quality problems at the source with governance[](https://atlan.com/know/data-governance/how-to-fix-data-quality-problems-at-the-source-with-governance/#faqs-about-fixing-data-quality-problems-at-the-source-with-governance)
### What is the difference between data cleansing and fixing data quality at the source?[](https://atlan.com/know/data-governance/how-to-fix-data-quality-problems-at-the-source-with-governance/#what-is-the-difference-between-data-cleansing-and-fixing-data-quality-at-the-source)
Data cleansing corrects records after they land, usually in a warehouse or report. Fixing at the source changes the process that created the error, such as a form, an integration mapping or a pipeline step. Cleansing has to run again on every load. A source fix stops the error, so later loads arrive correct and the cleanup job can retire.
### Who should own data quality, the data producer or the data consumer?[](https://atlan.com/know/data-governance/how-to-fix-data-quality-problems-at-the-source-with-governance/#who-should-own-data-quality-the-data-producer-or-the-data-consumer)
The producer owns quality, because only the producer can change the process that creates the data. Consumers define what “fit for purpose” means for their use and report failures. Governance connects the two: the owner is recorded on the dataset, the consumer’s requirement is written into a contract, and a failed rule alerts the owner directly.
### What if you cannot change the source system?[](https://atlan.com/know/data-governance/how-to-fix-data-quality-problems-at-the-source-with-governance/#what-if-you-cannot-change-the-source-system)
Put the control at the first point you do control, usually ingestion. Validate there, quarantine failing records, and send them to the supplier with their input values. The [GOV.UK](https://GOV.UK) guidance accepts a temporary downstream fix, on condition that it moves closer to the source over time.
### How do you measure whether source fixes are working?[](https://atlan.com/know/data-governance/how-to-fix-data-quality-problems-at-the-source-with-governance/#how-do-you-measure-whether-source-fixes-are-working)
Track the share of critical datasets with a named owner and a written rule set, and the share of failures caught at entry instead of in reports. Add time to detect, time to resolve at the source, and how often the same problem returns. A falling repeat rate is the clearest sign that fixes are landing upstream.
## Sources[](https://atlan.com/know/data-governance/how-to-fix-data-quality-problems-at-the-source-with-governance/#sources)
  1. [The Government Data Quality Framework, GOV.UK](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework)
  2. [Seizing Opportunity in Data Quality, MIT Sloan Management Review](https://sloanreview.mit.edu/article/seizing-opportunity-in-data-quality/)
  3. [Attorney General James Secures $725,000 from Equifax, New York State Attorney General](https://ag.ny.gov/press-release/2025/attorney-general-james-secures-725000-equifax-harming-consumers-through)
  4. [The Government Data Quality Framework: Guidance, GOV.UK](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance)
  5. [Definition: Open Data Contract Standard (ODCS), Bitol](https://bitol-io.github.io/open-data-contract-standard/latest/)
  6. [Three Years, 59 RFCs, One Vote: Bitol Graduates, Bitol](https://bitol.io/bitol-graduates/)
  7. [Model contracts, dbt Developer Hub](https://docs.getdbt.com/docs/mesh/govern/model-contracts)
  8. [Constraints, PostgreSQL Documentation](https://www.postgresql.org/docs/current/ddl-constraints.html)
  9. [Manage data quality with pipeline expectations, Azure Databricks, Microsoft Learn](https://learn.microsoft.com/en-us/azure/databricks/ldp/expectations)
  10. [Introduction to data quality checks, Snowflake Documentation](https://docs.snowflake.com/en/user-guide/data-quality-intro)


Written by
[Emily Winks](https://www.linkedin.com/in/emily-winks/), Data Governance Expert 
18+ years in information architecture, data governance, and enterprise data management
Published 28 Oct 2026, updated 28 Oct 2026
## Bridge the context gap.Ship AI that works.
[Watch Context Studio Demo](https://atlan.com/live-demo-series-context-studio-demo-recording/?utm_source=seo&utm_medium=closing_cta_secondary&utm_campaign=seo-answer-first&utm_content=seo-af-know-data-governance-how-to-fix-data-quality-problems-at-the-source-with-governance)


[Skip to main content](https://atlan.com/improve-data-quality/#main-content)
On this page Quick answer
##  Quick answer
Copy
Copy Markdown link [ View as Markdown ](https://atlan.com/improve-data-quality.md) [ Open in ChatGPT ](https://chatgpt.com/?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fimprove-data-quality.md) [ Open in Claude ](https://claude.ai/new?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fimprove-data-quality.md)
Improving data quality requires a systematic approach combining governance frameworks, automation tools, and cultural change. Key strategies include defining quality standards and metrics, implementing data profiling and validation, establishing ownership and accountability, automating quality checks in pipelines, and continuously monitoring accuracy, completeness, and consistency throughout the data lifecycle.
  * Foundation building establishing governance frameworks and quality standards
  * Automation strategies implementing tools for validation and monitoring
  * Ownership and accountability defining roles and responsibilities for data quality
  * Continuous improvement measuring, tracking, and enhancing quality over time


Show 3 more
Is your data quality AI-ready?
[ Assess Context Maturity ](https://tools.atlan.com/tools/context-maturity-assessment/?utm_source=seo&utm_medium=quick_answer_cta&utm_campaign=seo-answer-first&utm_content=seo-af-improve-data-quality)
AI-ready data must be quality-assured. Quality is the difference between a great agent and a useless one. Improving data quality is the work that makes the records an agent reads dependable rather than a liability. To improve data quality, organizations must implement systematic strategies to ensure accuracy, consistency, and reliability across every source an agent might touch. [  
Watch Context Engineering Studio Demo  
](https://atlan.com/live-demo-series-context-studio-demo-recording/)
Start by establishing robust data governance policies and conducting regular quality assessments. Data validation and standardization processes prevent errors from entering the system, while data cleansing eliminates inconsistencies.
Automated tools help monitor data quality in real-time, ensuring that issues are identified and corrected promptly.
By using data profiling and fostering a culture of continuous improvement, businesses can maintain high-quality data that drives informed decision-making and supports growth. These steps are crucial for maintaining data integrity and ensuring compliance with industry standards.
Flawed data can lead to inaccurate analysis, and missed opportunities. That is why improving [data quality](https://atlan.com/data-quality-explained/) is **essential for making informed decisions and driving growth.** If your business relies **on data, you need actionable strategies and techniques to improve data quality and unlock the full potential of your data assets.**
A [survey on data quality’s impact on marketers by Statista from January 2023](https://www.statista.com/statistics/1372895/areas-marketing-data-quality-benefits/)revealed that global marketers observed significant benefits from enhancing data quality in the following areas: Customer experience: 61%; Engagement: 45%; Lead generation: 35%.
**Modern data problems require modern solutions** - Try Atlan, the data catalog of choice for forward-looking data teams! 👉 [Book your demo today](https://atlan.com/forms/talk-to-sales-contact/)
In this article, we will explore:
  1. 12 actionable steps to improve data quality
  2. How to build a data stack to ensure data quality?
  3. Ways to overcome challenges while improving your organization’s data quality


Ready? Let’s dive in!
## How can you improve data quality?[](https://atlan.com/improve-data-quality/#how-can-you-improve-data-quality)
Let us first begin by understanding the 12 key steps you can take to enhance data quality in your organization:
  1. Establish clear data governance policies
  2. Conduct a data quality assessment
  3. Data standardization and validation
  4. Data cleansing
  5. Implement robust data integration
  6. Monitor data quality
  7. Create a data quality dashboard
  8. Data quality training
  9. Use data profiling tools
  10. Encourage feedback
  11. Continuous improvement
  12. Collaborate with data providers


Let us understand each of the above steps in brief:
### 1. Establish clear data governance policies[](https://atlan.com/improve-data-quality/#1-establish-clear-data-governance-policies)
Develop well-defined data governance policies and procedures to guide [data collection](https://humansofdata.atlan.com/2017/08/4-data-collection-techniques-ones-right/), storage, and usage. Assign clear roles and responsibilities for data management, ensuring accountability for data quality across the organization.
Develop a comprehensive [data governance framework](https://atlan.com/data-governance-framework/) that outlines the rules, policies, and procedures for data management within your organization. This includes defining data ownership, data access and sharing protocols, data security and privacy guidelines, and data quality standards.
### 2. Conduct a data quality assessment[](https://atlan.com/improve-data-quality/#2-conduct-a-data-quality-assessment)
The data quality assessment is the diagnostic phase where you evaluate the existing data to determine its quality, identify data issues, and understand their impact on the organization.
This involves reviewing existing data for inaccuracies, inconsistencies, and incompleteness. The assessment should cover different data domains, types, and sources to identify where the issues are most pressing.
### 3. Data standardization and validation[](https://atlan.com/improve-data-quality/#3-data-standardization-and-validation)
Implement standard data formats, naming conventions, and validation rules for data entry. This will help reduce inconsistencies and errors, making it easier for users to understand and work with the data.
Implement data validation rules to check for errors or inconsistencies during data entry, ensuring that only accurate and consistent data is stored in your system. These rules can include format checks, range checks, and cross-field validation to maintain [data integrity](https://atlan.com/what-is-data-integrity/).
### 4. Data cleansing[](https://atlan.com/improve-data-quality/#4-data-cleansing)
Regularly review and clean your data to identify and correct errors, duplicate records, and inconsistencies. Employ automated data cleansing tools to simplify this process, but also involve human input to ensure accuracy.
Data cleansing should be an ongoing process to ensure that your data remains accurate and up-to-date.
### 5. Implement robust data integration[](https://atlan.com/improve-data-quality/#5-implement-robust-data-integration)
When combining data from different sources, ensure that it’s integrated and transformed correctly. Use data integration tools to automate the process and maintain consistency across datasets. Establish processes for [data reconciliation](https://humansofdata.atlan.com/2019/08/reconciling-your-data-and-the-world-with-knowledge-graphs/) and error handling, ensuring that any discrepancies are identified and resolved promptly.
### 6. Monitor data quality[](https://atlan.com/improve-data-quality/#6-monitor-data-quality)
Define [key performance indicators (KPIs)](https://humansofdata.atlan.com/2016/09/kpi-visualization/) that reflect the quality of your data, such as the percentage of records with missing values, the number of duplicate records, or the frequency of data entry errors. Monitor these KPIs regularly and address any issues that arise. Implement real-time data quality monitoring, where possible, to identify and correct problems as they occur.
### 7. Create a data quality dashboard[](https://atlan.com/improve-data-quality/#7-create-a-data-quality-dashboard)
A [data quality dashboard](https://atlan.com/improve-data-quality/) serves as the central hub for all things related to data quality within an organization. It displays real-time metrics and KPIs that provide insights into the current state of data quality. This enables stakeholders to make informed decisions and also helps maintain transparency across the organization.
### 8. Data quality training[](https://atlan.com/improve-data-quality/#8-data-quality-training)
Educate employees on the importance of data quality and provide them with the necessary tools and training to maintain it. This can include workshops, e-learning courses, and hands-on training sessions. Encourage a [culture of data quality](https://atlan.com/data-quality-culture/) by involving employees in the [data management](https://atlan.com/data-management-101/) process and recognizing their contributions to maintaining high-quality data.
### 9. Use data profiling tools[](https://atlan.com/improve-data-quality/#9-use-data-profiling-tools)
Data profiling tools help you analyze your data to uncover potential quality issues, such as missing values, outliers, or inconsistent formats. These tools can provide valuable insights into the state of your data and help you identify areas where improvements are needed.
### 10. Encourage feedback[](https://atlan.com/improve-data-quality/#10-encourage-feedback)
Create a culture of open communication, where employees feel comfortable reporting [data quality issues](https://atlan.com/data-quality-issues/). Establish clear processes for reporting and resolving data issues, and ensure that they are addressed promptly. Encourage employees to take ownership of data quality and collaborate to find solutions to problems.
### 11. Continuous improvement[](https://atlan.com/improve-data-quality/#11-continuous-improvement)
Continuously review and update your [data governance policies](https://atlan.com/data-governance-policy/), processes, and tools to ensure they remain effective and relevant. This may involve incorporating new technologies, adopting industry best practices, or making adjustments based on feedback from employees and stakeholders.
### 12. Collaborate with data providers[](https://atlan.com/improve-data-quality/#12-collaborate-with-data-providers)
Work closely with external data providers to ensure that the data you receive from them meet your organization’s quality standards. Establish clear guidelines and processes for data exchange, and maintain open lines of communication to address any issues that may arise. Encourage data providers to adopt similar data quality standards, and collaborate on finding solutions to shared data quality challenges.
By following these best practices, you can improve data quality in your organization, ensuring that everyone has access to accurate, [consistent](https://atlan.com/data-consistency-101/), and reliable data for [decision-making](https://atlan.com/data-driven-decision-making/) and product development.
**Also, read →** [Start by using AI to clean up your data](https://www2.deloitte.com/us/en/blog/business-operations-room-blog/2024/ai-in-data-analysis.html) | [Data quality best practices](https://www.gartner.com/en/data-analytics/topics/data-quality) | [Data quality metrics that drive business success](https://www.forbes.com/councils/forbestechcouncil/2024/10/21/the-importance-of-data-quality-metrics-that-drive-business-success/)
## Building a comprehensive data stack: A guide to ensuring data quality[](https://atlan.com/improve-data-quality/#building-a-comprehensive-data-stack-a-guide-to-ensuring-data-quality)
When building a [modern data stack](https://atlan.com/modern-data-stack-101/) to ensure data quality, you should consider tools that cover different aspects of the data lifecycle, including data collection, storage, processing, analysis, and visualization.
Here’s a guideline on how to compose your data stack:
  1. Data collection and ingestion
  2. Data storage and management
  3. Data integration and transformation:
  4. Data validation and cleansing
  5. Data profiling and monitoring
  6. Data processing and analytics
  7. Data visualization and reporting
  8. Data governance and security


Let us look at each of the above aspects in detail:
### 1. Data collection and ingestion[](https://atlan.com/improve-data-quality/#1-data-collection-and-ingestion)
Select tools that allow you to collect and [ingest data](https://atlan.com/data-ingestion-101/) from various sources while maintaining quality. These can include APIs, web scraping tools, data connectors, or data integration platforms. Examples: Apache NiFi, Talend, Fivetran, and Stitch.
### 2. Data storage and management[](https://atlan.com/improve-data-quality/#2-data-storage-and-management)
Choose a data storage solution that meets your organization’s needs in terms of scalability, performance, and security. This can include traditional databases, [data warehouses](https://atlan.com/data-warehouse-101/), or [data lakes](https://atlan.com/data-lake-101/). Examples: Amazon S3, Google Cloud Storage, Snowflake, BigQuery, PostgreSQL, MySQL.
### 3. Data integration and transformation[](https://atlan.com/improve-data-quality/#3-data-integration-and-transformation)
Implement [data integration](https://atlan.com/know/data-ingestion-vs-data-integration/) tools that automate the process of combining data from different sources and transforming it into a consistent format. This helps maintain data quality and ensures that all datasets are compatible. Examples: Apache Nifi, Talend, Alteryx, dbt, Apache Airflow.
### 4. Data validation and cleansing[](https://atlan.com/improve-data-quality/#4-data-validation-and-cleansing)
Use [data validation](https://atlan.com/what-is-data-validation/) and cleansing tools to identify and correct errors, inconsistencies, and duplicates in your data. These tools can help you maintain high-quality data and ensure that it’s ready for analysis. Examples: OpenRefine, DataWrangler, Trifacta, Data Ladder, and DataRobot.
### 5. Data profiling and monitoring[](https://atlan.com/improve-data-quality/#5-data-profiling-and-monitoring)
Employ [data profiling](https://atlan.com/data-profiling-101/) tools to analyze your data and uncover potential quality issues, such as missing values or inconsistent formats. Data monitoring tools can help you track the quality of your data over time and alert you to any problems that arise. Examples: Soda, Bigeye, Lightup
### 6. Data processing and analytics[](https://atlan.com/improve-data-quality/#6-data-processing-and-analytics)
Choose data processing and analytics tools that allow you to explore, analyze, and interpret your data while maintaining quality. These can include big data processing frameworks, data analysis platforms, and machine learning libraries. Examples: Apache Spark, Databricks, Hadoop, TensorFlow, scikit-learn, R.
### 7. Data visualization and reporting[](https://atlan.com/improve-data-quality/#7-data-visualization-and-reporting)
Implement [data visualization](https://humansofdata.atlan.com/2016/08/why-visualize-data/) tools that enable you to present your data in a clear and understandable format, making it easier for users to access and interpret the data. These can include dashboarding tools, reporting platforms, or custom-built applications. Examples: Tableau, Power BI, Looker, Google Data Studio, and D3.js. Select [data governance tools](https://atlan.com/data-governance-tools/) that help you manage data access, [privacy](https://atlan.com/what-is-data-privacy/), and security, ensuring that your data remains protected and compliant with relevant regulations. Examples: Atlan
### 8. Data governance and security[](https://atlan.com/improve-data-quality/#8-data-governance-and-security)
Select data governance tools that help you manage data access, privacy, and security, ensuring that your data remains protected and compliant with relevant regulations. Examples: Atlan
When composing your data stack, consider the following factors:
  * **Scalability:** Ensure that the tools you choose can scale with your organization’s needs as you grow and handle increasing volumes of data.
  * **Integration:** Opt for tools that can easily integrate with each other to simplify data workflows and maintain consistency across your stack.
  * **Ease of use:** Select user-friendly tools that make it easy for your team to work with data, without compromising quality.
  * **Customization:** Choose tools that can be customized to meet your organization’s specific data quality requirements and processes.


By building a comprehensive data stack that addresses all aspects of the data lifecycle, you can ensure data quality and provide your team with the tools they need to make data-driven decisions.
**Also, read →** [How will LLMs impact data quality initiatives?](https://emt.gartnerweb.com/ngw/globalassets/en/data-analytics/documents/research-how-will-llms-impact-data-quality-initiatives.pdf?_gl=1*1dyzwv9*_gcl_au*MTk2NjA3NjkxMC4xNzI5MDU3NjAxLjc4ODU5OTc1Ny4xNzMxNzY4OTcwLjE3MzE3Njk1OTE.*_ga*MzI5NzQzODE3LjE3MjkwNTc1OTk.*_ga_R1W5CE5FEV*MTczMTc2ODkyNS41LjEuMTczMTc2OTU5MS41MC4wLjA) | [Scaling data quality in the age of generative AI](https://www.datacamp.com/podcast/radar-recap-scaling-data-quality-in-the-age-of-generative-ai)
## How this fits in the Context Layer[](https://atlan.com/improve-data-quality/#how-this-fits-in-the-context-layer)
Data Quality is one piece of the broader Context Layer — the bedrock that makes every AI agent in your business useful, accurate, and trustworthy. It connects to:
  * **Data Lineage** — how an agent traces an answer back to source so the output is auditable and trustworthy.
  * **Metadata Management** — the continuous enrichment that keeps an agent’s context fresh — descriptions, lineage, and quality signals.
  * **Data Observability** — the telemetry that tells you why an agent’s answer drifted and which upstream signal to fix.


Together, these surfaces give every agent — Genie, Cortex, Claude, Cursor, and the next one — the same governed view of your business.
## How to improve data quality by moving logic upstream in your pipeline?[](https://atlan.com/improve-data-quality/#how-to-improve-data-quality-by-moving-logic-upstream-in-your-pipeline)
Moving logic upstream in the data pipeline can help improve data quality by addressing issues closer to the source. To achieve this, consider the following steps:
  1. Collaborate with data providers
  2. Implement validation rules at the point of data entry
  3. Standardize data formats
  4. Automate data quality checks
  5. Train data producers
  6. Monitor data quality in real-time
  7. Establish data quality feedback loops
  8. Use metadata to track data lineage
  9. Continuous improvement


Let us look at each of the above steps in detail:
### 1. Collaborate with data providers[](https://atlan.com/improve-data-quality/#1-collaborate-with-data-providers)
Work closely with external data providers to establish data quality standards and validation rules. Encourage them to implement these standards before sharing data with your organization. This will help ensure that data quality is maintained from the moment data is collected.
### 2. Implement validation rules at the point of data entry[](https://atlan.com/improve-data-quality/#2-implement-validation-rules-at-the-point-of-data-entry)
Enforce data validation rules at the source, such as user input forms, IoT devices, or APIs. By catching errors and inconsistencies at the data entry stage, you can prevent low-quality data from entering your system.
### 3. Standardize data formats[](https://atlan.com/improve-data-quality/#3-standardize-data-formats)
Work with your data providers and internal teams to agree on standardized data formats, naming conventions, and data models. This will make it easier to maintain consistency and quality as data moves through your pipeline.
### 4. Automate data quality checks[](https://atlan.com/improve-data-quality/#4-automate-data-quality-checks)
Use tools and technologies to automate data quality checks at various stages of the data pipeline. This can include data validation, data profiling, and [data cleansing](https://atlan.com/data-observability-vs-data-cleansing/) tools that can identify and correct issues in real-time or near-real-time.
### 5. Train data producers[](https://atlan.com/improve-data-quality/#5-train-data-producers)
Educate your employees and data providers on the importance of data quality and provide them with the necessary tools and training to maintain it. Encourage a culture of data quality and responsibility, where everyone takes ownership of the data they produce.
### 6. Monitor data quality in real-time[](https://atlan.com/improve-data-quality/#6-monitor-data-quality-in-real-time)
Implement real-time data quality monitoring to identify and address issues as soon as they arise. This can help prevent low-quality data from propagating through your system and affecting downstream processes.
### 7. Establish data quality feedback loops[](https://atlan.com/improve-data-quality/#7-establish-data-quality-feedback-loops)
Create processes for data producers and users to provide feedback on data quality issues. Encourage open communication and collaboration, ensuring that issues are addressed promptly and lessons are learned for future improvements.
### 8. Use metadata to track data lineage[](https://atlan.com/improve-data-quality/#8-use-metadata-to-track-data-lineage)
Implement a [metadata](https://atlan.com/what-is-metadata/) management system to track [data lineage](https://atlan.com/data-lineage-explained/), which helps you understand the origin, transformation, and usage of data throughout its lifecycle. This can help you identify and address data quality issues at the source.
### 9. Continuous improvement[](https://atlan.com/improve-data-quality/#9-continuous-improvement)
Regularly review and update your data quality processes, tools, and policies to ensure they remain effective and aligned with your organization’s needs. Use insights from data quality monitoring and feedback loops to identify areas for improvement and implement changes accordingly.
By moving logic upstream and addressing data quality issues at the source, you can reduce the risk of errors and inconsistencies, leading to more accurate and [reliable data](https://atlan.com/what-is-data-reliability/) for your organization.
The [2024 State of Data Governance Report by TDWI](https://tdwi.org/Research/2024/10/DIQ-ALL-2024-State-of-Data-Governance.aspx) states that approximately 48% of Chief Data Officers prioritize improving data quality within their governance frameworks, highlighting the need for robust governance to support effective data management.
## Overcoming challenges while improving data quality for your organization[](https://atlan.com/improve-data-quality/#overcoming-challenges-while-improving-data-quality-for-your-organization)
Improving data quality in an organization can be challenging due to several factors:
  1. Lack of executive buy-in
  2. Inadequate data governance
  3. Scalability issues
  4. Diverse data sources and formats
  5. Time and resource constraints
  6. High maintenance costs
  7. Insufficient training and awareness
  8. Resistance to change
  9. Measuring data quality improvements


Let us look at each of the above challenges in detail:
### 1. Lack of executive buy-in[](https://atlan.com/improve-data-quality/#1-lack-of-executive-buy-in)
Securing support and resources for data quality initiatives can be difficult, especially if the return on investment is hard to quantify or the project scope is too ambitious.
### 2. Inadequate data governance[](https://atlan.com/improve-data-quality/#2-inadequate-data-governance)
Absence of clear [data governance](https://atlan.com/what-is-data-governance/) policies, roles, and responsibilities can hinder accountability and result in inconsistent data handling across the organization.
### 3. Scalability issues[](https://atlan.com/improve-data-quality/#3-scalability-issues)
Overemphasis on manual processes instead of leveraging technology may limit the organization’s ability to scale data quality initiatives and maintain consistent standards.
### 4. Diverse data sources and formats[](https://atlan.com/improve-data-quality/#4-diverse-data-sources-and-formats)
Integrating and standardizing data from multiple sources and formats can be complex, leading to inconsistencies and errors.
### 5. Time and resource constraints[](https://atlan.com/improve-data-quality/#5-time-and-resource-constraints)
Implementing data quality projects may require substantial time and resources, which can be challenging to allocate given competing priorities and tight deadlines.
### 6. High maintenance costs[](https://atlan.com/improve-data-quality/#6-high-maintenance-costs)
Large-scale data quality initiatives may incur ongoing expenses for support and maintenance, deterring organizations from investing in these projects.
### 7. Insufficient training and awareness[](https://atlan.com/improve-data-quality/#7-insufficient-training-and-awareness)
Employees may lack the necessary knowledge or tools to maintain data quality, resulting in errors and inconsistencies throughout the data lifecycle.
### 8. Resistance to change[](https://atlan.com/improve-data-quality/#8-resistance-to-change)
Organizational inertia and resistance to change can hinder the implementation of new data quality processes and tools.
### 9. Measuring data quality improvements[](https://atlan.com/improve-data-quality/#9-measuring-data-quality-improvements)
Assessing the impact of data quality initiatives on the bottom line can be challenging, making it difficult to justify continued investment in these efforts.
Overcoming these challenges requires a strategic approach, including prioritizing high-impact areas, developing scalable solutions, fostering a data-driven culture, and securing executive support for data quality initiatives.
A [2023 survey on State of Data and Analytics Investments Worldwide by Statista](https://www.statista.com/statistics/1453262/global-state-of-data-analytics-investment/) found that most businesses prioritize investment in data and analytics. However, only 37% reported success in their efforts to improve data quality, indicating a persistent challenge across various industries.
A recent [McKinsey article on “Real-world data quality: What are the opportunities and challenges?”](https://www.mckinsey.com/industries/life-sciences/our-insights/real-world-data-quality-what-are-the-opportunities-and-challenges#/) estimated that organizations face an average annual loss of $12.9 million due to poor data quality, affecting operational efficiency and decision-making. The adoption of data quality tools has increased by 20% over the past year, indicating a growing focus on maintaining high data standards.
## How organizations making the most out of their data using Atlan[](https://atlan.com/improve-data-quality/#how-organizations-making-the-most-out-of-their-data-using-atlan)
The recently published [Forrester Wave report](https://atlan.com/forrester-wave/) compared all the major enterprise data catalogs and positioned Atlan as the market leader ahead of all others. The comparison was based on 24 different aspects of cataloging, broadly across the following three criteria:
  1. Automatic cataloging of the entire technology, data, and AI ecosystem
  2. Enabling the data ecosystem AI and automation first
  3. Prioritizing data democratization and self-service


These criteria made Atlan the ideal choice for a [major audio content platform](https://atlan.com/customers/audio-content-leader-self-service/), where the data ecosystem was centered around Snowflake. The platform sought a “one-stop shop for governance and discovery,” and Atlan played a crucial role in ensuring their data was “understandable, reliable, high-quality, and discoverable.”
For another organization, [Aliaxis](https://atlan.com/customers/aliaxis-worldwide-glossary/), which also uses Snowflake as their core data platform, Atlan served as “a bridge” between various tools and technologies across the data ecosystem. With its organization-wide business glossary, Atlan became the go-to platform for finding, accessing, and using data. It also significantly reduced the time spent by data engineers and analysts on pipeline debugging and troubleshooting.
A key goal of Atlan is to help organizations maximize the use of their data for AI use cases. As generative AI capabilities have advanced in recent years, organizations can now do more with both structured and unstructured data. That takes [AI-ready data](https://atlan.com/know/ai-readiness/ai-ready-data/): data that is discoverable and trustworthy.
### Tide’s Story of GDPR Compliance: Embedding Privacy into Automated Processes[](https://atlan.com/improve-data-quality/#tide-s-story-of-gdpr-compliance-embedding-privacy-into-automated-processes)
  * Tide, a UK-based digital bank with nearly 500,000 small business customers, sought to [improve their compliance with GDPR’s Right to Erasure](https://atlan.com/customers/tide-gdpr-automated-privacy/), commonly known as the “Right to be forgotten”.
  * After adopting Atlan as their metadata platform, Tide’s data and legal teams collaborated to define personally identifiable information in order to propagate those definitions and tags across their data estate.
  * Tide used Atlan Playbooks (rule-based bulk automations) to automatically identify, tag, and secure personal data, turning a 50-day manual process into mere hours of work.


[Book your personalized demo today](https://atlan.com/forms/talk-to-sales-contact/) to find out how Atlan can help your organization in establishing and scaling data governance programs.
## Rounding it all up[](https://atlan.com/improve-data-quality/#rounding-it-all-up)
Throughout our discussion, we’ve covered several important aspects related to data quality:
  1. **Importance of data quality:** High-quality data is crucial for the success of data initiatives, accurate decision-making, and effective product development.
  2. **Challenges in improving data quality:** Key obstacles include securing executive buy-in, establishing data governance policies, handling diverse data sources and formats, scalability issues, resource constraints, and resistance to change.
  3. **Best practices for enhancing data quality:** Implement clear data governance policies, standardize data formats and validation, cleanse and audit data regularly, integrate and transform data effectively, monitor data quality with KPIs, train employees on data quality, use data profiling tools, encourage feedback and collaboration, and strive for continuous improvement.
  4. **Strategies for securing executive support:** Focus on high-impact pipelines, develop a scalable plan, execute rapidly, and craft a compelling pitch that highlights the targeted use case, its impact, scalability plan, supported team, and implementation timeline.


By understanding the importance of data quality, recognizing the challenges associated with improving it, and implementing best practices and strategies to secure executive support, organizations can enhance the [accuracy](https://atlan.com/data-accuracy-101-guide/), consistency, and reliability of their data, driving better decision-making and product development.
## FAQs about improving data quality[](https://atlan.com/improve-data-quality/#faqs-about-improving-data-quality)
### 1. How can I improve data quality?[](https://atlan.com/improve-data-quality/#1-how-can-i-improve-data-quality)
Improving data quality involves implementing strategies like data validation, cleaning, and consistent monitoring. Start by identifying data issues, standardizing formats, and ensuring accurate data entry.
### 2. What are the best practices for improving data quality?[](https://atlan.com/improve-data-quality/#2-what-are-the-best-practices-for-improving-data-quality)
Key best practices include data profiling, establishing clear data governance policies, using automated data quality tools, and involving stakeholders across departments to maintain high data standards.
### 3. Why is data quality important for organizations?[](https://atlan.com/improve-data-quality/#3-why-is-data-quality-important-for-organizations)
High data quality ensures accurate decision-making, improves operational efficiency, and enhances customer satisfaction. Poor data quality can lead to financial losses and reputational risks.
### 4. How does data governance impact data quality?[](https://atlan.com/improve-data-quality/#4-how-does-data-governance-impact-data-quality)
Data governance plays a critical role in ensuring data quality by establishing policies, roles, and responsibilities for data management. It helps enforce consistency, security, and accountability across the organization.
### 5. How do I assess and measure data quality?[](https://atlan.com/improve-data-quality/#5-how-do-i-assess-and-measure-data-quality)
Assess data quality by using metrics like accuracy, completeness, consistency, timeliness, and validity. Regular audits and automated monitoring can help track these metrics effectively.
### 6. What is the impact of bad data quality on business outcomes?[](https://atlan.com/improve-data-quality/#6-what-is-the-impact-of-bad-data-quality-on-business-outcomes)
Bad data quality can lead to poor decision-making, inefficiencies, and loss of business opportunities. It increases operational costs and can harm an organization’s reputation.
Written by
[Emily Winks](https://www.linkedin.com/in/emily-winks/), Data Governance Expert 
18+ years in information architecture, data governance, and enterprise data management
Published 11 May 2023, updated 6 Dec 2024
## Bridge the context gap.Ship AI that works.
[Watch Context Studio Demo](https://atlan.com/live-demo-series-context-studio-demo-recording/?utm_source=seo&utm_medium=closing_cta_secondary&utm_campaign=seo-answer-first&utm_content=seo-af-improve-data-quality)

