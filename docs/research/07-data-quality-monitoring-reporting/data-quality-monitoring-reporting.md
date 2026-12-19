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
#  8 Data Quality Monitoring Techniques & Metrics to Watch 
## What is data quality monitoring? 
[Data quality](https://www.ibm.com/blog/6-pillars-of-data-quality-and-how-to-improve-your-data/) monitoring refers to the assessment, measurement and management of an organization’s data in terms of accuracy, consistency and reliability. It utilizes various techniques to identify and resolve data quality issues, ensuring that high-quality data is used for business processes and decision-making. 
The importance of data quality cannot be overstated, as poor-quality data can result in incorrect conclusions, inefficient operations and a lack of trust in the information provided by a company’s systems. Monitoring can ensure that data quality issues are detected early, before they can impact an organization’s business operations and customers.
In this article, you will learn about the key dimensions of data quality, specific metrics and techniques for monitoring data quality:
  * [Data quality dimensions](https://www.ibm.com/think/topics/data-quality-monitoring-techniques#data-quality-dimensions)
  * [Key metrics to monitor](https://www.ibm.com/think/topics/data-quality-monitoring-techniques#key-metrics)
  * [8 data quality monitoring techniques](https://www.ibm.com/think/topics/data-quality-monitoring-techniques#8-data-quality-monitoring-techniques)


## The latest tech news, backed by expert insights
Stay up to date on the most important—and intriguing—industry trends on AI, automation, data and beyond with the Think Newsletter, delivered twice weekly. 
## Thank you! 
You are subscribed.
##  Data quality dimensions 
The following are the key dimensions of data quality that are typically addressed by data quality monitoring:
  1. **Accuracy:** This measures the degree of correctness when comparing values with their true representation.
  2. **Completeness:** It evaluates the extent to which all required data is present and available.
  3. **Consistency:** This pertains to the uniformity of data across different sources or systems.
  4. **Timeliness:** It assesses how up-to-date the information is in relation to its intended use.
  5. **Validity:** This refers to the adherence to predefined formats, rules, or standards for each attribute within a dataset.
  6. **Uniqueness:** This ensures that no duplicate records exist within a dataset.
  7. **Integrity:** This helps maintain referential relationships between datasets without any broken links.


What is AI Data Management? 
###  Discover, Clean, & Secure Data with AI 
Discover how AI Data Management tackles shadow data, poor data quality, and security risks, using AI-powered classification, natural language queries, and anomaly detection to unlock insights and streamline operations.
[ Explore IBM watsonx.data  ](https://www.ibm.com/products/watsonx-data)
##  Key metrics to monitor 
Beyond the dimensions of data quality, there are specific metrics that can indicate quality problems with your data. Tracking these key metrics enables early identification and resolution of issues before they impact business decisions or customer experience.
### Error ratio
The error ratio measures the proportion of records with errors in a dataset. A high error ratio indicates poor data quality and could lead to incorrect insights or faulty decision-making. Divide the number of records with errors by the total number of entries to calculate the error ratio.
### Duplicate record rate
Duplicate records can occur when multiple entries are created for a single entity due to system glitches or human error. These duplicates not only waste storage space but also distort analysis results and hinder effective decision-making. The duplicate record rate calculates the percentage of duplicate entries within a given dataset compared to all records.
### Address validity percentage
An accurate address is crucial for businesses relying on location-based services, such as delivery or customer support. The address validity percentage measures the proportion of valid addresses in a dataset compared to all records with an address field. To maintain high data quality, it is essential to cleanse and validate your address data regularly.
### Data time-to-value
Data time-to-value describes the rate of obtaining value from data after it has been collected. A shorter time-to-value indicates that your organization is efficient at processing and analyzing data for decision-making purposes. Monitoring this metric helps identify bottlenecks in the data pipeline and ensures timely insights are available for business users.
##  8 data quality monitoring techniques 
Here are a few common data quality monitoring techniques you can use to monitor the quality of your data:
### Data profiling
Data profiling is the process of examining, analyzing and understanding the content, structure and relationships within your data. This technique involves reviewing data at the column and row level, identifying patterns, anomalies and inconsistencies. Data profiling helps you gain insights into the quality of your data by providing valuable information such as data types, lengths, patterns and unique values.
There are three main types of data profiling: Column profiling, which examines individual attributes in a dataset; dependency profiling, which identifies relationships between attributes; and redundancy profiling, which detects duplicate data. By using data profiling tools, you can gain a comprehensive understanding of your data and identify potential quality issues that need to be addressed.
### Data auditing
Data auditing is the process of assessing the accuracy and completeness of data by comparing it against predefined rules or standards. This technique helps organizations identify and track data quality issues, such as missing, incorrect, or inconsistent data. Data auditing can be performed manually by reviewing records and checking for errors or using automated tools that scan and flag data discrepancies.
To perform an effective data audit, you should first establish a set of data quality rules and standards that your data must adhere to. Next, you can use data auditing tools to compare your data against these rules and standards, identifying any discrepancies and issues. Finally, you should analyze the results of the audit and implement corrective actions to address any identified data quality problems.
### Data quality rules
Data quality rules are predefined criteria that your data must meet to ensure its accuracy, completeness, consistency and reliability. These rules are essential for maintaining high-quality data and can be enforced using data validation, transformation, or cleansing processes. Some examples of data quality rules include checking for duplicate records, validating data against reference data and ensuring that data conforms to specific formats or patterns.
To implement effective data quality rules, you should first define the rules based on your organization’s data quality requirements and standards. Next, you can use data quality tools or custom scripts to enforce these rules on your data, flagging any discrepancies or issues. Finally, you should continuously monitor and update your data quality rules to ensure they remain relevant and effective in maintaining data quality.
### Data cleansing
Data cleansing, also known as data scrubbing or data cleaning, is the process of identifying and correcting errors, inconsistencies and inaccuracies in your data. Data cleansing techniques involve various methods, such as data validation, data transformation and data deduplication, to ensure that your data is accurate, complete and reliable.
The process of data cleansing typically involves the following steps: Identifying data quality issues, determining the root causes of these issues, selecting appropriate cleansing techniques, applying the cleansing techniques to your data and validating the results to ensure that the issues have been resolved. By implementing a robust data cleansing process, you can maintain high-quality data that supports effective decision-making and business operations.
### Real-time data monitoring
Real-time data monitoring is the process of continuously tracking and analyzing data as it is generated, processed and stored within your organization. This technique enables you to identify and address data quality issues as they occur, rather than waiting for periodic data audits or reviews. Real-time data monitoring helps organizations maintain high-quality data and ensure that their decision-making processes are based on accurate, up-to-date information.
### Tracking data quality metrics
Data quality metrics are quantitative measures that help organizations assess the quality of their data. These metrics can be used to track and monitor data quality over time, identify trends and patterns and determine the effectiveness of your data quality monitoring techniques. Some common data quality metrics include completeness, accuracy, consistency, timeliness and uniqueness.
To track data quality metrics, you should first define the metrics that are most relevant to your organization’s data quality requirements and standards. Next, you can use data quality tools or custom scripts to calculate these metrics for your data, providing a quantitative assessment of your data quality. Finally, you should regularly review and analyze your data quality metrics to identify areas for improvement and ensure that your data quality monitoring techniques are effective.
### Data performance testing
Data performance testing is the process of evaluating the efficiency, effectiveness and scalability of your data processing systems and infrastructure. This technique helps organizations ensure that their data processing systems can handle increasing data volumes, complexity and velocity without compromising data quality.
To perform data performance testing, you should first establish performance benchmarks and targets for your data processing systems. Next, you can use data performance testing tools to simulate various data processing scenarios, such as high data volumes or complex data transformations and measure the performance of your systems against the established benchmarks and targets. Finally, you should analyze the results of your data performance tests and implement any necessary improvements to your data processing systems and infrastructure.
_**Learn more about** [**data reliability**](https://www.ibm.com/topics/data-reliability)_
### Metadata management
Metadata management is the process of organizing, maintaining and using metadata to improve the quality, consistency and usability of your data. Metadata is data about data, such as data definitions, data lineage and data quality rules, that helps organizations understand and manage their data more effectively. By implementing robust metadata management practices, you can improve the overall quality of your data and ensure that it is easily accessible, understandable and usable by your organization.
To implement effective metadata management, you should first establish a metadata repository that stores and organizes your metadata in a consistent and structured manner. Next, you can use metadata management tools to capture, maintain and update your metadata as your data and data processing systems evolve. Finally, you should implement processes and best practices for using metadata to support data quality monitoring, data integration and data governance initiatives.
Explore how IBM® Databand® delivers better data quality monitoring by detecting unexpected column changes and null records to help you meet data SLAs. If you’re ready to take a deeper look, [book a demo today](https://www.ibm.com/us-en/forms/mkt-demo-dataaidataband).
Author 
[ Niv Sluzki ](https://www.ibm.com/think/author/niv-sluzki.html)
Link copied 
[ Product  Make your data AI-ready with IBM watsonx.data  IBM watsonx.data is an open, hybrid data foundation that helps organizations connect, understand, govern and optimize real-time AI-ready data across hybrid environments Learn more ](https://www.ibm.com/products/watsonx-data)
##  Resources 
[ Report  Cost of a Data Breach report 2026  The global average cost of a data breach reached USD 4.99M while AI-driven attacks increased 56%. Explore the latest findings. Get the report ](https://www.ibm.com/reports/data-breach)
[ Insights  From data chaos to AI clarity: Activating AI through high-quality enterprise data  Understand how focusing on well-governed, secure and collaborative access to data at scale empowers enterprises to maximize their AI investments Read the insights ](https://www.ibm.com/forms/mkt-53865)
[ Webinar | On demand  AI agents run on data—is yours ready?  Your data is your competitive edge. Learn how to unlock it securely and drive measurable ROI from AI in this short webinar. Watch now ](https://ibm.webcasts.com/starthere.jsp?ei=1740011&tp_key=ada6dc37d2&sti=inbound)
[ Report  How the C-suite is turning information into impact  Explore insights from 1,700 CDOs in this cross-industry report for data leaders. Read the report ](https://www.ibm.com/forms/mkt-54212)
[ Techsplainers Podcast  Data quality management explained  Techsplainers by IBM breaks down the essentials of data for AI, from key concepts to real‑world use cases. Clear, quick episodes help you learn the fundamentals fast. Listen now ](https://www.ibm.com/think/podcasts/techsplainers#tabs-fw-44e285b2cc-item-16e8334e37-tab)
[ Guide  Is your data ready for gen AI?  Visit our Data Matters hub to learn how to ensure your data is fit-for-purpose, properly prepared and tailored to your needs. See why Data Matters ](https://www.ibm.com/think/insights/data-matters/manage-prepare-quality-data)
[ Webinar | On demand  Turning data strategy into AI impact  Discover how to scale AI with a strong data foundation, deliver explainable and governed outcomes and apply real-world lessons to your own AI roadmap. Watch now ](https://ibm.webcasts.com/starthere.jsp?ei=1740527&tp_key=cbbbb8980f&sti=bp)
[ Report  Your AI is only as good as your data  Get guidance on managing and preparing structured and unstructured data for AI success. Read the report ](https://www.ibm.com/forms/mkt-53765)
[ Report  IBM named a leader for Metadata Management  Discover why IBM has been named a leader in the 2025 Gartner® Magic Quadrant™ for Metadata Management for its watsonx.data intelligence. Read the report ](https://www.ibm.com/forms/mkt-54143)
Related solutions 
##  Related solutions 
IBM® watsonx.data® 
Access, integrate and understand all your data —structured and unstructured—across any environment.
[ Explore watsonx.data  ](https://www.ibm.com/products/watsonx-data) Data quality solutions 
IBM offers data quality solutions that optimize key dimensions like accuracy, completeness and consistency.
[ Explore data quality solutions  ](https://www.ibm.com/solutions/data-quality) Data and AI consulting services 
Successfully scale AI with the right strategy, data, security and governance in place.
[ Explore data and AI consulting services  ](https://www.ibm.com/consulting/data-ai)
Take the next step
IBM watsonx.data® optimizes workloads for price and performance while enforcing consistent governance across sources, formats and teams.
  1. [ Explore IBM watsonx.data ](https://www.ibm.com/products/watsonx-data)
  2. [ Explore data quality solutions ](https://www.ibm.com/solutions/data-quality)




[Skip to main content](https://atlan.com/data-anomaly-and-quality-monitoring/#main-content)
On this page Quick answer
##  Quick answer
Copy
Copy Markdown link [ View as Markdown ](https://atlan.com/data-anomaly-and-quality-monitoring.md) [ Open in ChatGPT ](https://chatgpt.com/?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fdata-anomaly-and-quality-monitoring.md) [ Open in Claude ](https://claude.ai/new?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fdata-anomaly-and-quality-monitoring.md)
Data anomaly and quality monitoring is the process of continuously examining datasets to detect unusual patterns, deviations from expected norms, and quality issues that could indicate errors, system failures, or data integrity problems. It combines automated detection techniques, statistical analysis, and ongoing surveillance to maintain data reliability, catch issues early, and ensure data meets quality standards for accurate analytics and decision-making.
  * Anomaly detection identifying unusual patterns and deviations
  * Quality monitoring continuous surveillance of data standards
  * Automated checks systematic validation and testing
  * Early warning catching issues before they impact decisions
  * Data reliability ensuring consistent accuracy and completeness


Show 4 more
Is your data quality AI-ready?
[ Assess Context Maturity ](https://tools.atlan.com/tools/context-maturity-assessment/?utm_source=seo&utm_medium=quick_answer_cta&utm_campaign=seo-answer-first&utm_content=seo-af-data-anomaly-and-quality-monitoring)
AI-ready data must be quality-assured. Quality is the difference between a great agent and a useless one. Anomaly and quality monitoring is how teams catch the deviations that would otherwise corrupt an agent’s answer. To ensure the reliability and effectiveness of data-driven processes, vigilant monitoring of data anomalies and quality is essential.
This practice goes beyond technicalities; it’s a strategic necessity for organizations seeking accurate insights, efficient operations, and competitive advantage.
In this article, we delve into the practical world of data anomaly and quality monitoring, uncovering its significance, methods, and real-world impacts. As businesses increasingly rely on data, understanding how to effectively monitor its quality and detect anomalies becomes a roadmap to success.
Let’s begin!
## What is a data anomaly?[](https://atlan.com/data-anomaly-and-quality-monitoring/#what-is-a-data-anomaly)
A [data anomaly](https://atlan.com/what-is-anomaly-detection/) is **a data point or a set of data points that deviate significantly from the expected patterns or behaviors within a dataset. Anomalies can arise due to various reasons, including system malfunctions, human errors, or rare events.**
They can sometimes indicate significant incidents or problems that need attention. In different contexts, anomalies might be referred to as outliers, exceptions, aberrations, or discrepancies.
### Detecting data anomalies: Why is it important?[](https://atlan.com/data-anomaly-and-quality-monitoring/#detecting-data-anomalies-why-is-it-important)
  * [Detecting anomalies is crucial](https://atlan.com/what-is-anomaly-detection/#what-is-the-significance-of-anomaly-detection) for a range of applications, including fraud detection, system health monitoring, fault detection, and network security.
  * Various techniques, both statistical and machine learning-based, have been employed to detect anomalies. Methods like **standard deviation, clustering algorithms, classification algorithms, and neural networks** can be used depending on the nature and volume of the data.
  * However, it’s essential to note that not all anomalies indicate problems. Some might be one-off occurrences or rare events that are still within the realm of possibility. Therefore, understanding the context and the domain in which the data resides is crucial when interpreting anomalies.


## What is data quality?[](https://atlan.com/data-anomaly-and-quality-monitoring/#what-is-data-quality)
[Data quality](https://atlan.com/data-quality-explained/) refers **to the condition or state of data in terms of its suitability to serve its intended purpose in a given context. Good data quality means that the data is accurate, reliable, and fit for its intended uses in operations, decision-making, and planning.**
On the other hand, poor data quality can lead to inaccurate insights, misguided strategies, and bad decision-making.
### Data quality: Why does it matter?[](https://atlan.com/data-anomaly-and-quality-monitoring/#data-quality-why-does-it-matter)
  * Data quality is of paramount importance because poor quality data can lead to wrong decisions, inefficiencies, increased costs, and decreased trust in systems.
  * Ensuring data quality often requires a combination of manual processes, automated tools, and policies to manage, cleanse, and validate data throughout its lifecycle.
  * Organizations often implement [data governance](https://atlan.com/what-is-data-governance/) and [stewardship](https://atlan.com/what-is-data-stewardship/) programs to monitor and maintain the quality of their data over time.


## The top 10 reasons why monitoring data anomalies and quality is critical[](https://atlan.com/data-anomaly-and-quality-monitoring/#the-top-10-reasons-why-monitoring-data-anomalies-and-quality-is-critical)
Monitoring data anomalies and quality is integral for a variety of reasons, spanning from operational efficiency to strategic decision-making. Here’s a quick look at why these aspects are crucial:
  1. Informed decision-making
  2. Operational efficiency
  3. Trustworthiness
  4. Compliance and regulatory needs
  5. Risk management
  6. Enhanced customer experiences
  7. Cost savings
  8. Competitive advantage
  9. Enhanced data usability
  10. Support for advanced analytics and AI


Let’s understand each reason briefly.
### 1. Informed decision-making[](https://atlan.com/data-anomaly-and-quality-monitoring/#1-informed-decision-making)
High-quality data ensures that decisions made by organizations or individuals are based on accurate, relevant, and timely information. When anomalies go unnoticed or data quality is poor, the resulting insights can be misleading. This can lead to strategic missteps, financial losses, and missed opportunities.
### 2. Operational efficiency[](https://atlan.com/data-anomaly-and-quality-monitoring/#2-operational-efficiency)
Anomalies in data can sometimes indicate system malfunctions or errors in data entry processes. By promptly detecting these anomalies, businesses can identify and rectify inefficiencies, leading to smoother operations and reduced costs.
### 3. Trustworthiness[](https://atlan.com/data-anomaly-and-quality-monitoring/#3-trustworthiness)
Stakeholders, whether they are internal (like employees) or external (like customers or investors), place trust in data-driven organizations. If data quality is compromised, it erodes that trust, which can have wide-ranging implications, from decreased employee morale to reduced customer loyalty.
### 4. Compliance and regulatory needs[](https://atlan.com/data-anomaly-and-quality-monitoring/#4-compliance-and-regulatory-needs)
Many industries have specific regulations around data quality and accuracy, especially in sectors like finance, healthcare, and real estate. Monitoring data for anomalies and ensuring its quality is paramount to adhering to these regulations and avoiding potential legal penalties.
### 5. Risk management[](https://atlan.com/data-anomaly-and-quality-monitoring/#5-risk-management)
Anomalies, especially in sectors like finance, can be indicative of fraud or malicious activities. Timely detection of these anomalies can help in proactively managing risks. Similarly, poor data quality can lead to erroneous risk assessments, which can expose businesses to unforeseen vulnerabilities.
### 6. Enhanced customer experiences[](https://atlan.com/data-anomaly-and-quality-monitoring/#6-enhanced-customer-experiences)
In customer-centric industries, data quality plays a pivotal role in understanding customer behaviors, preferences, and needs. Poor data can lead to misinformed marketing strategies or customer service mishaps. Monitoring data quality ensures that interactions with customers are based on accurate and relevant information, leading to better customer experiences.
### 7. Cost savings[](https://atlan.com/data-anomaly-and-quality-monitoring/#7-cost-savings)
Addressing issues arising from poor data quality after they’ve caused problems can be expensive. Monitoring allows for proactive management, reducing the potential costs associated with rectifying mistakes or addressing issues arising from poor-quality data.
### 8. Competitive advantage[](https://atlan.com/data-anomaly-and-quality-monitoring/#8-competitive-advantage)
Organizations that ensure high data quality and actively monitor for anomalies often have a competitive edge. They can derive more accurate insights from their data, innovate faster, and respond more agilely to market changes.
### 9. Enhanced data usability[](https://atlan.com/data-anomaly-and-quality-monitoring/#9-enhanced-data-usability)
High-quality data is easier to use and interpret. Analysts and data scientists can spend less time cleaning and preprocessing data and more time deriving actionable insights. This increases the productivity and effectiveness of data teams.
### 10. Support for advanced analytics and AI[](https://atlan.com/data-anomaly-and-quality-monitoring/#10-support-for-advanced-analytics-and-ai)
Advanced analytics, machine learning, and AI models are highly sensitive to data quality. Poor data can result in models that perform badly or offer incorrect predictions. Monitoring data quality is therefore crucial for organizations that rely on these advanced technologies.
In summary, monitoring data anomalies and quality is not just a technical necessity but a strategic imperative. The accuracy, reliability, and relevance of data directly influence an organization’s operational efficiency, decision-making capabilities, and overall success in today’s data-driven landscape.
## Unknown impacts of poor data quality and data anomalies[](https://atlan.com/data-anomaly-and-quality-monitoring/#unknown-impacts-of-poor-data-quality-and-data-anomalies)
Data plays a pivotal role in contemporary organizations, driving decision-making and strategic planning. However, the benefits drawn from this data-centric approach are only as good as the quality of the data used.
So, what if we don’t monitor the quality and anomalies? Well, the poor data quality and data anomalies can significantly hinder an organization’s endeavors, leading to a range of adverse outcomes. Let’s delve into the impacts of both of these phenomena.
### Impacts of poor data quality[](https://atlan.com/data-anomaly-and-quality-monitoring/#impacts-of-poor-data-quality)
#### 1. Misguided decision-making[](https://atlan.com/data-anomaly-and-quality-monitoring/#1-misguided-decision-making)
Poor data quality can lead to inaccurate insights and analyses. When decision-makers rely on this flawed information, it often results in decisions that do not align with the organization’s goals or market realities.
#### 2. Operational inefficiencies[](https://atlan.com/data-anomaly-and-quality-monitoring/#2-operational-inefficiencies)
Inaccurate or incomplete data can disrupt daily operations. This can manifest in various ways, from incorrect orders being shipped to wrong customer details leading to failed communications.
#### 3. Decreased trust[](https://atlan.com/data-anomaly-and-quality-monitoring/#3-decreased-trust)
Stakeholders, be it employees, customers, or partners, expect data-driven organizations to possess accurate data. When they encounter discrepancies, their trust in the organization diminishes.
#### 4. Increased costs[](https://atlan.com/data-anomaly-and-quality-monitoring/#4-increased-costs)
Rectifying mistakes arising from poor data quality can be expensive. These costs may come in the form of operational hiccups, remedial actions, or even regulatory fines in regulated industries.
#### 5. Compromised customer experience[](https://atlan.com/data-anomaly-and-quality-monitoring/#5-compromised-customer-experience)
Inaccurate data can lead to misinformed marketing campaigns, billing errors, or improper customer service, all of which degrade the customer experience.
#### 6. Regulatory non-compliance[](https://atlan.com/data-anomaly-and-quality-monitoring/#6-regulatory-non-compliance)
Industries such as finance, healthcare, and real estate often have stringent data regulations. Poor data quality can result in non-compliance, leading to penalties and reputational damage.
### Impacts of data anomalies[](https://atlan.com/data-anomaly-and-quality-monitoring/#impacts-of-data-anomalies)
#### 1. Masked real trends[](https://atlan.com/data-anomaly-and-quality-monitoring/#1-masked-real-trends)
Anomalies can overshadow actual trends in data. This makes it challenging to derive genuine insights, leading organizations down incorrect strategic paths.
#### 2. False alarms[](https://atlan.com/data-anomaly-and-quality-monitoring/#2-false-alarms)
Not all anomalies indicate problems. Sometimes, they might be genuine one-off occurrences. However, if they’re treated as errors or threats, they could lead to unnecessary panic or wastage of resources.
#### 3. Potential system malfunctions[](https://atlan.com/data-anomaly-and-quality-monitoring/#3-potential-system-malfunctions)
Data anomalies, especially in automated systems, can be symptoms of underlying system malfunctions or failures. If not addressed, these can escalate into larger operational issues.
#### 4. Risk exposure[](https://atlan.com/data-anomaly-and-quality-monitoring/#4-risk-exposure)
Especially in sectors like finance, anomalies might be indicative of fraud or security breaches. If undetected, this exposes the organization to potential losses and risks.
#### 5. Resource misallocation[](https://atlan.com/data-anomaly-and-quality-monitoring/#5-resource-misallocation)
Addressing anomalies, especially those that are false positives, can divert resources from more pressing matters, leading to inefficiencies.
#### 6. Impaired machine learning models[](https://atlan.com/data-anomaly-and-quality-monitoring/#6-impaired-machine-learning-models)
For organizations that utilize machine learning or AI, anomalies can distort the training of models, leading to incorrect predictions or analyses.
In conclusion, while data promises immense potential for insights and efficiency, the presence of poor data quality and anomalies can significantly impede an organization’s progress. Understanding these impacts underscores the importance of rigorous data quality management and anomaly detection procedures.
## Roadmaps to monitoring data anomaly and data quality[](https://atlan.com/data-anomaly-and-quality-monitoring/#roadmaps-to-monitoring-data-anomaly-and-data-quality)
The proliferation of data-driven decision-making in organizations necessitates the continuous monitoring of data quality and anomalies. Data quality ensures that the information used for analysis and decision-making is accurate, complete, and reliable.
On the other hand, monitoring data anomalies helps in detecting unusual patterns which might indicate issues or outliers. Both are vital components for ensuring the integrity and reliability of datasets. Here’s a detailed look at how one can monitor these aspects of data:
### How to monitor data quality?[](https://atlan.com/data-anomaly-and-quality-monitoring/#how-to-monitor-data-quality)
#### 1. Establish a data governance framework[](https://atlan.com/data-anomaly-and-quality-monitoring/#1-establish-a-data-governance-framework)
This involves creating a set of procedures, policies, and standards to manage and ensure the quality of data. It designates roles and responsibilities, setting clear expectations on who oversees various aspects of data quality.
**Detail:** A robust [data governance framework](https://atlan.com/data-governance-framework/) will define data owners, data stewards, and detail the processes on data acquisition, storage, processing, and usage. This organized approach provides a foundation for all subsequent data quality monitoring efforts.
#### 2. Implement data validation rules[](https://atlan.com/data-anomaly-and-quality-monitoring/#2-implement-data-validation-rules)
Create checks and rules to ensure the data entered or imported into systems is accurate and adheres to predefined standards.
**Detail:** These checks might involve format validations (e.g., email formats), range checks (e.g., age should be between 0-100), or referential integrity in databases.
#### 3. Regularly audit the data[](https://atlan.com/data-anomaly-and-quality-monitoring/#3-regularly-audit-the-data)
Periodically review datasets to ensure they maintain their quality over time. This helps in identifying any deterioration in data quality at early stages.
**Detail:** Audits can be done through random sampling or using automated tools that scan datasets and report inconsistencies or errors.
#### 4. Use automated data quality tools[](https://atlan.com/data-anomaly-and-quality-monitoring/#4-use-automated-data-quality-tools)
There are many tools available that can automate the process of monitoring data quality. These tools can detect issues like duplicates, missing values, and inconsistencies.
**Detail:** These tools operate autonomously, scanning datasets for anomalies within the information.
#### 5. Feedback loops[](https://atlan.com/data-anomaly-and-quality-monitoring/#5-feedback-loops)
Establish mechanisms where end users can report data quality issues they encounter. This provides a real-world check and can be instrumental in catching issues that might be missed in automated processes.
**Detail:** This can be as simple as a reporting button or a dedicated communication channel where anomalies or inconsistencies in data can be flagged by users.
### How to monitor data anomalies?[](https://atlan.com/data-anomaly-and-quality-monitoring/#how-to-monitor-data-anomalies)
#### 1. Statistical analysis[](https://atlan.com/data-anomaly-and-quality-monitoring/#1-statistical-analysis)
Techniques like the Z-score or the IQR (Interquartile Range) can help in identifying data points that deviate significantly from the norm.
**Detail:** For instance, a Z-score measures how many standard deviations a data point is from the mean. If it’s significantly high or low, that point can be considered an anomaly.
#### 2. Visual inspection[](https://atlan.com/data-anomaly-and-quality-monitoring/#2-visual-inspection)
Plotting data on graphs can sometimes make anomalies visually evident. Scatter plots, time series plots, or box plots can be particularly useful.
**Detail:** For instance, a sudden spike in a time series plot might indicate an anomaly.
#### 3. Machine learning[](https://atlan.com/data-anomaly-and-quality-monitoring/#3-machine-learning)
Algorithms like Isolation Forest, One-Class SVM, or autoencoders can be trained to detect anomalies in large datasets.
**Detail:** Machine learning models can be trained on “normal” data, and then they can detect data points that deviate from this pattern as anomalies.
#### 4. Threshold-based checks[](https://atlan.com/data-anomaly-and-quality-monitoring/#4-threshold-based-checks)
Set predefined limits or thresholds, and monitor the data for any values that cross these limits.
**Detail:** For example, in a temperature monitoring system, a sudden reading above 100°C might be considered anomalous and trigger an alert.
#### 5. Real-time monitoring tools[](https://atlan.com/data-anomaly-and-quality-monitoring/#5-real-time-monitoring-tools)
Use software solutions that monitor data streams in real-time for any unusual patterns or deviations.
**Detail:** Tools like Elasticsearch combined with Kibana, or specialized monitoring platforms, can continuously analyze data and alert users to potential anomalies as they occur.
In a nutshell, as organizations rely more heavily on data-driven insights, ensuring the fidelity of this data becomes paramount. By implementing structured monitoring processes for data quality and anomalies, businesses can make more informed decisions, reduce risks, and ensure operational efficiency.
## Bottom line[](https://atlan.com/data-anomaly-and-quality-monitoring/#bottom-line)
Effective monitoring of data quality and anomalies is essential for accurate decision-making, operational efficiency, risk management, customer satisfaction, cost savings, competitive advantage, and support for advanced analytics. By implementing structured monitoring processes and utilizing appropriate techniques, organizations can navigate the challenges of data anomalies and poor data quality, ensuring success in a data-driven landscape.
Written by
[Emily Winks](https://www.linkedin.com/in/emily-winks/), Data Governance Expert 
18+ years in information architecture, data governance, and enterprise data management
Published 12 Aug 2023, updated 12 Aug 2023
## Bridge the context gap.Ship AI that works.
[Watch Context Studio Demo](https://atlan.com/live-demo-series-context-studio-demo-recording/?utm_source=seo&utm_medium=closing_cta_secondary&utm_campaign=seo-answer-first&utm_content=seo-af-data-anomaly-and-quality-monitoring)


[Skip to main content](https://atlan.com/know/data-quality-dashboards/#main-content)
On this page Quick answer
##  Quick answer
Copy
Copy Markdown link [ View as Markdown ](https://atlan.com/know/data-quality-dashboards.md) [ Open in ChatGPT ](https://chatgpt.com/?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fknow%2Fdata-quality-dashboards.md) [ Open in Claude ](https://claude.ai/new?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fknow%2Fdata-quality-dashboards.md)
Data quality dashboards provide visual summaries of data health and reliability, displaying metrics like accuracy, completeness, and timeliness with drill-down capabilities to schema, table, or column level.
  * Visual Monitoring: Display key health metrics with filters and drill-downs by dataset or column
  * Real-Time Tracking: Monitor trends like nulls, duplicates, and schema drift as they happen
  * Issue Prioritization: Identify root causes using lineage and query history to fix problems fast
  * Trust Building: Set service-level indicators and alerts to maintain confidence across technical and business teams


Show 3 more
Is your data quality AI-ready?
[ Assess Context Maturity ](https://tools.atlan.com/tools/context-maturity-assessment/?utm_source=seo&utm_medium=quick_answer_cta&utm_campaign=seo-answer-first&utm_content=seo-af-know-data-quality-dashboards)
### Data quality dashboards: the fundamentals[](https://atlan.com/know/data-quality-dashboards/#data-quality-dashboards-the-fundamentals)
Data quality dashboards provide a visual summary of the health and reliability of your data assets. They display key metrics like accuracy, completeness, and timeliness, often allowing users to drill down to the schema, table, or column level. These dashboards help teams monitor trends, identify issues quickly, and prioritize fixes. In this article you will learn about the need for data quality dashboards and what metrics a typical data quality dashboard showcases. You will also learn about how a metadata foundation is needed for good data quality controls and dashboards.
## Data quality dashboards explained[](https://atlan.com/know/data-quality-dashboards/#data-quality-dashboards-explained)
AI-ready data must be quality-assured. Quality is the difference between a great agent and a useless one. A data quality dashboard makes that assurance visible, surfacing the health of every dataset before it reaches a report or an agent. Data quality dashboards help organizations keep tabs on the state of their data by visualizing quality indicators in real time, giving data teams a centralized view across the environment with filters and drill-downs by dataset or column, making it easier to detect issues early and maintain trust in data used for reporting or analytics.
### What do data quality dashboards actually do?[](https://atlan.com/know/data-quality-dashboards/#what-do-data-quality-dashboards-actually-do)
Data quality dashboards provide a centralized view of quality across your organization’s data assets. They aggregate insights into a visual, interactive format that allows for filtering and drilldowns by source, schema, table, or column.
Modern data teams use dashboards to:
  * Track metrics like nulls, duplicates, and schema drift in near real time
  * Identify root causes using lineage or query history
  * Set service-level indicators and receive alerts when thresholds are breached
  * Build internal trust in data across technical and business teams


This is a step change from the legacy approach where issues were often discovered downstream — after the damage was already done. Dashboards bring visibility upstream and enable faster action.
## Why do you need data quality dashboards?[](https://atlan.com/know/data-quality-dashboards/#why-do-you-need-data-quality-dashboards)
Over the last few years, organizations have been trying to adopt a shift-left approach to data governance, with the help of the various tools they use. A [shift-left approach](https://atlan.com/active-data-governance-explained/) means that you bring the governance as close to the action as possible.
While there are many aspects of governance that need to be addressed, data quality is undoubtedly the most challenging and impactful. This was reflected in [dbt Labs’ 2025 State of Analytics Engineering report](https://www.getdbt.com/dbt-assets/the-2025-state-of-analytics-engineering-report), where “poor data quality” was the most frequently reported challenge for data teams to do their work well, pointed out by over **56%** of organizations.
Traditionally, the approach to data quality was that quality checks happened downstream, after data was extracted, transformed, and loaded into a data warehouse or a data lake. This approach meant that you’d have to waste a lot of compute resources to find out whether there was a data quality issue in the first place. This was a rather passive approach to data quality.
More recently, [tracking data quality looks more like application or database monitoring](https://atlan.com/data-quality-studio/) has become much more active. Just like apps and databases observability platforms like [Grafana](https://grafana.com/), which let you create dashboards to observe the key performance and usage metrics, data platforms now have a growing need for data quality dashboards, where data quality metrics are actively tracked and reported.
## How this fits in the Context Layer[](https://atlan.com/know/data-quality-dashboards/#how-this-fits-in-the-context-layer)
Data Quality is one piece of the broader Context Layer — the bedrock that makes every AI agent in your business useful, accurate, and trustworthy. It connects to:
  * **Data Lineage** — how an agent traces an answer back to source so the output is auditable and trustworthy.
  * **Metadata Management** — the continuous enrichment that keeps an agent’s context fresh — descriptions, lineage, and quality signals.
  * **Data Observability** — the telemetry that tells you why an agent’s answer drifted and which upstream signal to fix.


Together, these surfaces give every agent — Genie, Cortex, Claude, Cursor, and the next one — the same governed view of your business.
## What are the benefits of using data quality dashboards?[](https://atlan.com/know/data-quality-dashboards/#what-are-the-benefits-of-using-data-quality-dashboards)
As highlighted earlier, you need data quality dashboards to track and observe key data quality metrics, so that you can detect abnormalities early and deploy fixes if and when required.
Having data quality dashboards also helps you prevent unnecessary compute and processing costs for data quality tests and checks after the fact.
This goes to the **shift-left approach to data quality** , similar to **shift-left in governance** , but here you try to measure all the key data quality metrics as close to the source of data as possible. That includes ensuring the structural compliance of data according to the data contracts, the service levels for various data assets and fields, among other things.
For reference, here is what a data quality dashboard looks like in Soda, which is a data quality monitoring tool.
Data quality dashboard in Soda - Source: [ Soda. ](https://docs.soda.io/api-docs/reporting-api-to-overview-dashboards.html)
Aside from the efficiency gains, data quality dashboards help enable transparency within an organization and build trust in data with an easy-to-use visual interface. This results in the various stakeholders having higher confidence in using data for making key decisions, not to mention the boost in trust of the data analysts and engineers who develop and maintain the data assets on a day to day basis.
With that in mind, let’s look at some of the metrics that help you build this trust in data within your organization.
## What metrics does a data quality dashboard track?[](https://atlan.com/know/data-quality-dashboards/#what-metrics-does-a-data-quality-dashboard-track)
Before setting up a holistic view into your organization’s data quality, you must ensure that all of your data assets are cataloged and discoverable from a single place. You have a place where all the metadata is stored because the metadata becomes the foundation for building and executing continuous data quality tests on the data.
After that, you can track data quality using metrics that roughly align into one of the following categories:
  * **Structure** : Involves continuously monitoring the data quality in terms of your data pipeline’s compliance with the [data contracts](https://docs.atlan.com/product/capabilities/governance/contracts/how-tos/create-data-contracts) in terms of the overall structure of the data assets and individual properties of the fields. This is the basis for completeness, accuracy, validity, integrity, and consistency tests on your data.
  * **Lineage** : Involves running continuous data quality tests for detecting breaks and inconsistencies in your organization’s [data lineage](https://atlan.com/automated-data-lineage/), i.e., to answer questions like: 
    * Where is the data coming from?
    * How has it been transformed?
    * What explicit actions have been taken on the data?
    * How has it been enriched?
    * Data owners can also get alerts and notifications based on any data quality issues, so that they can analyze the impact and prevent issues cascading downstream.
  * **Aggregate** : Helps you detect anomalies and track patterns for specific data assets and fields, where there might not be a strict data contract but there might be a service level agreement. This is definitely helpful in proactively raising alarms about any potential issues that might break things if left unhandled. An example would be calculating the count and percentage of unique values and null values in your data asset.
  * **Frequency** : Involves [continuously monitoring the freshness of data](https://atlan.com/active-metadata/automatically-assign-a-freshness-status-to-assets/), which is one of the key things that most organizations seek now-a-days. That’s because of a move towards streaming-first or more real-time data requirements for quicker and better decision-making.


### Examples of data quality metrics that a data quality dashboard would track[](https://atlan.com/know/data-quality-dashboards/#examples-of-data-quality-metrics-that-a-data-quality-dashboard-would-track)
Common data quality metrics that should be included in a data quality dashboard include completeness, uniqueness, freshness, accuracy, and timeliness, among other key metrics.
Moreover, you can include additional data quality metrics based on the data the data asset contains. For instance, you can have a test that checks whether a column only includes data from a predefined list of values.
For this and other metrics, you’ll need to set a baseline depending on service level or handshake agreements. Using that baseline, you can track metrics on the data quality dashboard. This way, you’ll be able to identify when the data quality breaches the threshold, triggering an alert or notification so that the data quality doesn’t have cascading side effects downstream.
## Why is metadata essential to building effective dashboards?[](https://atlan.com/know/data-quality-dashboards/#why-is-metadata-essential-to-building-effective-dashboards)
To have a data quality dashboard that tracks metrics under these categories, you need a wealth of metadata from all your data sources and the right set of connectors that can push down data quality metric calculations to the source systems.
A collated data dictionary isn’t enough, and neither is a technical data catalog by itself. What you need is a [metadata control plane](https://atlan.com/know/data-catalog/unified-control-plane-for-data/) that lets you activate your metadata by letting you use it for automation in all aspects of data, especially in governance and quality.
Without a unified metadata layer, data quality metrics remain siloed. Metadata bridges the gap between observability and actionability.
A metadata control plane aggregates technical and business metadata from across your data stack. This includes schema definitions, ownership, lineage, access patterns, and classifications.
That’s where a tool like [Atlan](https://atlan.com/) comes into the picture.
## How does Atlan help with tracking and improving data quality?[](https://atlan.com/know/data-quality-dashboards/#how-does-atlan-help-with-tracking-and-improving-data-quality)
As a unified metadata control plane, Atlan lets you bring all your organization’s metadata into one place and apply governance, policies, quality, and security to it. The idea is to build trust and derive the maximum business value from data.
This control plane is powered by [Atlan’s Metadata Lakehouse](https://atlan.com/metadata-lakehouse/) pattern, which serves as the unified context engine for your organization’s data use cases.
Atlan’s metadata-lakehouse-powered control plane for data - Image by [ Atlan. ](https://atlan.com/)
Data governance and quality are at the core of metadata activation in Atlan. Whether you want to use external data quality tools like [Anomalo](https://docs.atlan.com/apps/connectors/observability/anomalo/how-tos/integrate-anomalo), [Soda](https://docs.atlan.com/apps/connectors/observability/soda/how-tos/set-up-soda), and [Monte Carlo](https://docs.atlan.com/apps/connectors/observability/monte-carlo/how-tos/set-up-monte-carlo), or data-source-native functionality with something like [Snowflake Data Quality and Metric Functions (DMFs)](https://docs.snowflake.com/en/user-guide/data-quality-intro), Atlan lets you do that by natively integrating with all these tools.
Take, for example, Snowflake, where [Atlan’s Data Quality Studio](https://atlan.com/data-quality-studio/) connects with Snowflake and lets you:
  * Define data quality metrics from the Data Quality Studio interface
  * Define a schedule to run data quality metrics in Snowflake
  * Pushdown the metric calculation queries to Snowflake using DMFs
  * View the results of the metric calculations in a user-friendly data quality dashboard
  * Assess the impact of data quality issues downstream using lineage impact analysis


All in all, you get to define, automate, and monitor business-aligned data quality rules, which will produce metrics that you can monitor using [Atlan Data Quality Studio](https://atlan.com/data-quality-studio/) currently in Private Preview.
You can learn more about how Atlan’s Data Quality Studio can support your data quality workloads in both Snowflake and Databricks. The [data quality integration for Snowflake was recently announced by Atlan](https://atlan.com/announcing-data-quality-studio-for-snowflake/) at the Snowflake Summit 2025 and the data quality integration for Databricks was announced at the [Databricks Data + AI Summit 2025](https://www.databricks.com/dataaisummit).
For more information, head over to [Atlan’s official documentation](https://atlan.com/data-quality-studio/) and [product updates](https://shipped.atlan.com/).
## Final thoughts on data quality dashboards[](https://atlan.com/know/data-quality-dashboards/#final-thoughts-on-data-quality-dashboards)
This article introduced you to data quality dashboards, for which there’s a growing need as an organization’s data landscape grows with more data sources and assets.
Various studies from [Gartner](https://www.gartner.com/smarterwithgartner/how-to-create-a-business-case-for-data-quality-improvement), [Forrester](https://www.forrester.com/report/the-state-of-data-quality-2023/RES180814), and other research firms have found that organizations usually end up paying [a very high cost for bad data quality](https://www.gartner.com/smarterwithgartner/how-to-improve-your-data-quality) and that data quality is still one of the biggest pain points for data teams.
Better features in data platforms help solve the problem to an extent. However, without a metadata foundation, the problem isn’t solved for good, and without visibility into data quality, an organization cannot build trust in data.
That’s why data quality dashboards powered by something like Atlan’s Data Quality Studio are needed. Learn more about [Atlan’s Data Quality Studio](https://atlan.com/data-quality-studio/) to keep bad data out of your organization.
## Data quality dashboards: Frequently asked questions (FAQs)[](https://atlan.com/know/data-quality-dashboards/#data-quality-dashboards-frequently-asked-questions-faqs)
### 1. What is a data quality dashboard?[](https://atlan.com/know/data-quality-dashboards/#1-what-is-a-data-quality-dashboard)
A data quality dashboard is a concise, easy-to-understand visual representation of the data quality metrics for your data estate.
Such a dashboard might have various drill-down features, where you can drill down into the metrics on a more granular level. For instance, you can have schema, table, and column-level data quality metrics.
### 2. What are some examples of metrics that a data quality dashboard should display?[](https://atlan.com/know/data-quality-dashboards/#2-what-are-some-examples-of-metrics-that-a-data-quality-dashboard-should-display)
Some commonly used data quality metrics are the percentage of null values, the percentage of unique values, and deviation from standard or expected values. While these relate to the profile of the data, there are other data quality metrics, which are more operational, such as data freshness.
### 3. Why are data quality dashboards important in 2025?[](https://atlan.com/know/data-quality-dashboards/#3-why-are-data-quality-dashboards-important-in-2025)
With more real-time pipelines and AI models relying on reliable data, visibility into quality is no longer optional. Dashboards provide the transparency needed to catch issues early, maintain stakeholder trust, and avoid costly downstream errors.
### 4. How do data quality dashboards help reduce incident response time?[](https://atlan.com/know/data-quality-dashboards/#4-how-do-data-quality-dashboards-help-reduce-incident-response-time)
Dashboards surface quality issues in near real time and often integrate with alerts and lineage. This allows teams to quickly trace problems to their origin, assess downstream impact, and assign fixes — reducing downtime and effort.
### 5. What tools are commonly used to create data quality dashboards?[](https://atlan.com/know/data-quality-dashboards/#5-what-tools-are-commonly-used-to-create-data-quality-dashboards)
Data quality dashboards can be built using platforms like Soda, Monte Carlo, Anomalo, Bigeye, and Lightup. Many organizations integrate these tools into a metadata platform like Atlan to get a unified view that ties quality with governance.
### 6. Which integrations does Atlan’s Data Quality Studio support?[](https://atlan.com/know/data-quality-dashboards/#6-which-integrations-does-atlan-s-data-quality-studio-support)
Atlan’s Data Quality Studio currently supports data quality metrics natively for Snowflake and Databricks, but it also integrates with third-party data quality and observability tools, such as Anomalo, Monte Carlo, and Soda.
### 7. What are some of the key features of the Data Quality Studio?[](https://atlan.com/know/data-quality-dashboards/#7-what-are-some-of-the-key-features-of-the-data-quality-studio)
Atlan’s Data Quality Studio integrates with data platforms like Snowflake and Databricks, leveraging their native data quality functionality while allowing users to utilize it natively within Atlan’s user interface.
The Data Quality Studio provides a 360° view of data quality, allowing you to define data contracts near the source, integrate with lineage for an in-line view of data quality, and overall makes it easy for you to define and manage data quality for your data assets.
### 8. Does Atlan work with Snowflake’s native data quality functions?[](https://atlan.com/know/data-quality-dashboards/#8-does-atlan-work-with-snowflake-s-native-data-quality-functions)
Yes, Atlan leverages Snowflake’s Data Quality and Metric Functions (DMFs) for monitoring data quality. You can define these functions as quality rules and define a schedule for them to run. Atlan’s Data Quality Studio dashboard will automatically update based on the scheduled data quality checks.
Written by
[Emily Winks](https://www.linkedin.com/in/emily-winks/), Data Governance Expert 
18+ years in information architecture, data governance, and enterprise data management
Published 30 Jun 2025, updated 30 Jun 2025
## Bridge the context gap.Ship AI that works.
[Watch Context Studio Demo](https://atlan.com/live-demo-series-context-studio-demo-recording/?utm_source=seo&utm_medium=closing_cta_secondary&utm_campaign=seo-answer-first&utm_content=seo-af-know-data-quality-dashboards)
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




[Skip to main content](https://atlan.com/know/data-quality-alerts/#main-content)
On this page Quick answer
##  Quick answer
Copy
Copy Markdown link [ View as Markdown ](https://atlan.com/know/data-quality-alerts.md) [ Open in ChatGPT ](https://chatgpt.com/?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fknow%2Fdata-quality-alerts.md) [ Open in Claude ](https://claude.ai/new?q=Please%20read%20this%20article%20and%20help%20me%20understand%20the%20key%20concepts%3A%0A%0Ahttps%3A%2F%2Fatlan.com%2Fknow%2Fdata-quality-alerts.md)
Data quality alerts are automated notifications that trigger when data fails to meet predefined quality thresholds or standards. These alerts notify relevant stakeholders about issues like missing values, schema changes, freshness delays, or anomalies. Teams use alerts to detect and resolve data problems before they impact business decisions or analytics.
  * Context-aware triggering: Alerts fire based on lineage, usage patterns, and business criticality rather than blanket monitoring.
  * Actionable routing: Notifications reach the right owners through their preferred channels (Slack, email, Jira, Teams).
  * Impact visibility: Clear downstream consequences shown immediately so teams can prioritize responses.
  * Automated thresholds: ML-powered baselines that adapt to normal data patterns and reduce false positives.
  * Historical tracking: Audit trail of quality incidents, resolutions, and mean time to resolution (MTTR) for continuous improvement.


Show 4 more
Is your data quality AI-ready?
[ Assess Context Maturity ](https://tools.atlan.com/tools/context-maturity-assessment/?utm_source=seo&utm_medium=quick_answer_cta&utm_campaign=seo-answer-first&utm_content=seo-af-know-data-quality-alerts)
## What are the common data quality alert types and triggers?[](https://atlan.com/know/data-quality-alerts/#what-are-the-common-data-quality-alert-types-and-triggers)
AI-ready data must be quality-assured. Quality is the difference between a great agent and a useless one. Alerts are how teams keep that quality intact, flagging problems before bad data reaches an agent or a report. [Monitoring and alerting solutions are forecast](https://www.mordorintelligence.com/industry-reports/data-quality-tools-market) to grow at 22.67% CAGR, the highest among data quality tool types, because each alert type serves a specific purpose in maintaining trust.
### 1. Freshness alerts[](https://atlan.com/know/data-quality-alerts/#1-freshness-alerts)
Freshness alerts trigger when data hasn’t updated within expected timeframes. A sales dashboard expecting daily updates should alert if data is more than 24 hours old.
[Modern data quality platforms](https://atlan.com/know/data-quality/top-tools/) use historical patterns to set adaptive thresholds. Instead of static “must update by 9 AM” rules, systems learn that weekday updates happen at 8:47 AM on average and alert on meaningful deviations.
### 2. Volume anomaly alerts[](https://atlan.com/know/data-quality-alerts/#2-volume-anomaly-alerts)
Volume alerts detect unexpected changes in row counts or record volumes. A sudden 40% drop in daily transactions or a spike to 3x normal volume both warrant investigation.
Static thresholds often create noise. A threshold set at “alert if rows < 10,000” might trigger during legitimate weekend dips. Adaptive monitoring considers:
  * Historical baselines and seasonal patterns
  * Day-of-week variations
  * Growth trends over time


### 3. Schema change alerts[](https://atlan.com/know/data-quality-alerts/#3-schema-change-alerts)
Schema alerts notify teams when table structures change. Added columns, deleted fields, or data type modifications can break downstream pipelines and dashboards.
Critical for:
  * Preventing pipeline failures before they cascade
  * Coordinating changes across dependent teams
  * Maintaining backwards compatibility
  * Documenting evolution of data contracts


### 4. Data quality rule violations[](https://atlan.com/know/data-quality-alerts/#4-data-quality-rule-violations)
[Rule-based alerts](https://developer.atlan.com/patterns/create/dq_rules/) check specific business logic. Examples include:
  * Completeness: Email field cannot be null
  * Validity: Order total must be positive
  * Consistency: Customer state must match ZIP code
  * Accuracy: Revenue sum must equal individual line items


These alerts connect directly to business requirements rather than technical metrics.
### 5. Lineage-based impact alerts[](https://atlan.com/know/data-quality-alerts/#5-lineage-based-impact-alerts)
Advanced alerting considers downstream dependencies. When a source table fails [quality checks](https://atlan.com/data-quality-testing/), systems can automatically notify all teams consuming that data. This prevents surprises and enables proactive communication.
Teams using lineage-powered alerts report [faster identification and resolution of data quality issues](https://www.montecarlodata.com/blog-top-data-quality-alert-strategies-from-3-real-data-teams/), as context about impact accelerates triage decisions.
Assess your organization's data quality maturity in 3 minutes
[ Take the Assessment ](https://tools.atlan.com/tools/data-quality-assessment/)
## How to set up effective data quality alerting?[](https://atlan.com/know/data-quality-alerts/#how-to-set-up-effective-data-quality-alerting)
Implementing data quality alerts requires balancing coverage with signal-to-noise ratio. Start strategically rather than monitoring everything.
### Step 1: Identify critical assets[](https://atlan.com/know/data-quality-alerts/#step-1-identify-critical-assets)
Begin with the 50-100 tables and dashboards that actually drive business decisions. Not every table needs [monitoring](https://atlan.com/data-pipeline-monitoring/). Focus on:
  * Executive dashboards and KPI reports
  * Regulated data for compliance
  * Customer-facing analytics
  * High-traffic data products
  * AI model training datasets


Modern metadata platforms identify critical assets by observing actual usage patterns, query frequency, and who accesses data rather than relying on manual tagging.
### Step 2: Define quality expectations[](https://atlan.com/know/data-quality-alerts/#step-2-define-quality-expectations)
For each critical asset, establish what “good” looks like:
  * **Business owners** should define expectations in plain language. “Customer orders should arrive within 2 hours” translates to freshness rules without requiring SQL knowledge.
  * **Data engineers** can add technical validations like schema stability checks or referential integrity rules where needed.


### Step 3: Choose alert thresholds wisely[](https://atlan.com/know/data-quality-alerts/#step-3-choose-alert-thresholds-wisely)
Avoid static thresholds that ignore context. Instead:
  * Use ML-powered anomaly detection for metrics like volume and distribution
  * Set adaptive thresholds that learn from historical patterns
  * Consider time-of-day and seasonal variations
  * Start with warnings before escalating to critical alerts


[Studies show that teams receiving more than 50 alerts per week see a 15% drop in engagement](https://www.montecarlodata.com/blog-data-quality-statistics/), with another 20% decline above 100 alerts weekly.
### Step 4: Configure routing and ownership[](https://atlan.com/know/data-quality-alerts/#step-4-configure-routing-and-ownership)
Alerts must reach the right people through the right channels:
  * Route to **Slack or Teams** for 4x higher engagement than email
  * Assign clear owners so accountability is explicit
  * Use incident management tools (Jira, PagerDuty) for high-priority alerts
  * Escalate based on severity and response time


Never route alerts to shared email addresses or channels where accountability diffuses.
### Step 5: Enable execution where checks run[](https://atlan.com/know/data-quality-alerts/#step-5-enable-execution-where-checks-run)
Native execution reduces operational complexity. Running quality checks directly inside data warehouses like [Snowflake](https://atlan.com/know/snowflake/data-quality/) or [Databricks](https://atlan.com/know/databricks/data-quality/):
  * Uses existing compute resources
  * Avoids data movement and duplication
  * Minimizes security exposure
  * Simplifies architecture


Teams executing quality checks natively report lower operational costs and faster deployment.
## How to avoid alert fatigue and noise – Best practices[](https://atlan.com/know/data-quality-alerts/#how-to-avoid-alert-fatigue-and-noise-best-practices)
Alert fatigue occurs when teams become desensitized to constant notifications. [Research indicates](https://www.dropzone.ai/glossary/alert-fatigue-in-cybersecurity-definition-causes-modern-solutions-5tz9b), 66% of teams cannot keep pace with incoming alert volumes.
### Root causes of alert fatigue[](https://atlan.com/know/data-quality-alerts/#root-causes-of-alert-fatigue)
**Excessive coverage** monitoring everything creates noise. Most organizations don’t need alerts on millions of tables. The key is identifying what actually matters. [Alert engagement drops 15%](https://www.montecarlodata.com/blog-data-quality-statistics/) once a notification channel receives more than 50 alerts per week.
**Static thresholds** trigger false positives during normal variations. A CPU alert at 80% might fire during legitimate traffic spikes rather than actual problems.
**Poor routing** sends alerts to wrong channels or people without clear ownership. When everyone gets notified, nobody feels responsible.
**Dead-end alerts** provide no context for resolution. Alerts showing “quality score dropped to 72%” without explaining what failed or who owns it waste time.
**Lack of feedback loops** mean alert configurations never improve. Teams need mechanisms to mark false positives and tune thresholds.
### Strategies to reduce fatigue[](https://atlan.com/know/data-quality-alerts/#strategies-to-reduce-fatigue)
Start with critical assets only. Apply the [80/20 rule](https://www.montecarlodata.com/blog-data-quality-statistics/): 20% of users typically escalate 80% of alerts to incidents. Focus monitoring on assets where failures have real business impact.
Use adaptive thresholds. Anomaly detection monitors require 40% fewer updates than static rules because they automatically adjust baselines.
Route intelligently. [Alerts sent to Slack show 4x higher clickthrough rates than email](https://www.montecarlodata.com/blog-data-quality-statistics/), and incident management tools see 10% better engagement than persistent chat.
Provide context immediately. Include:
  * What failed and why
  * Downstream impact and affected users
  * Historical context (is this recurring?)
  * Suggested remediation steps
  * Clear ownership assignment


Enable feedback. Let teams mark false positives, adjust thresholds, or temporarily suppress alerts during known maintenance windows.
Track status updates. Monitor which alerts teams actually act on versus ignore to identify tuning opportunities.
## Data quality alert routing and notification strategies[](https://atlan.com/know/data-quality-alerts/#data-quality-alert-routing-and-notification-strategies)
Effective routing ensures alerts reach decision-makers who can act. Different alert types warrant different handling.
### 1. Severity-based routing[](https://atlan.com/know/data-quality-alerts/#1-severity-based-routing)  
| Severity Level  | Issue Types  | Routing Method  | Response SLA  | Notification  |  
| --- | --- | --- | --- | --- |  
| **Critical (Sev 1)**  | Regulated data failures, executive dashboard issues, customer-facing breakage  | On-call via PagerDuty/OpsGenie  | < 15 minutes  | Data owner + their manager  |  
| **High (Sev 2)**  | Important but not immediately business-critical  | Dedicated Slack channel + Jira ticket  | < 2 hours  | Data owner + dependent teams  |  
| **Medium (Sev 3)**  | Quality degradation without immediate impact  | Jira ticket only  | < 24 hours  | Data owner  |  
| **Low (Sev 4)**  | Informational warnings  | Aggregated daily digest  | Review during sprint planning  | Data owner  |  
### 2. Channel-specific considerations[](https://atlan.com/know/data-quality-alerts/#2-channel-specific-considerations)
Slack and Teams work best for real-time collaboration. Threads keep discussion organized and [create institutional knowledge](https://atlan.com/know/context-graph-vs-knowledge-graph/).
Email fails for on-call scenarios. If the recipient is offline, the alert disappears into a void.
Incident management tools provide structured workflows, SLA tracking, and escalation paths for complex issues. BI tools can surface quality signals directly where users work. Dashboard badges showing “data last updated 3 hours ago” or “quality score: 85%” build trust.
### 3. Ownership assignment matters[](https://atlan.com/know/data-quality-alerts/#3-ownership-assignment-matters)
[Research shows that designating an incident owner accelerates response time by 1.5x](https://www.montecarlodata.com/blog-data-quality-statistics/), even though resolution may take longer for complex issues. Explicit ownership creates accountability.
Avoid routing to entire teams or generic email addresses. Identify the specific engineer, analyst, or domain owner responsible for each asset.
## How to measure alert effectiveness and improvement?[](https://atlan.com/know/data-quality-alerts/#how-to-measure-alert-effectiveness-and-improvement)
[Track data quality metrics](https://atlan.com/data-quality-metrics/) that demonstrate whether alerting drives better outcomes rather than just generating activity.
### Key alerting metrics[](https://atlan.com/know/data-quality-alerts/#key-alerting-metrics)
**Alert engagement rate** : Percentage of alerts that receive status updates or actions
  * Target: >70% for critical alerts
  * Declining engagement signals noise or irrelevance


**Mean time to response (MTTR)** : How quickly teams acknowledge alerts
  * Track by severity level
  * Compare across teams to identify best practices


**Mean time to resolution (MTTR)** : Duration from alert to fix
  * Trending downward suggests improving efficiency
  * Trending upward may indicate growing complexity or inadequate resources


**False positive rate** : Percentage of alerts that don’t represent actual issues
  * Target: <10% for critical alerts
  * [Studies show 83% of everyday alerts turn out to be false alarms](https://strangebee.com/blog/what-is-cybersecurity-alert-fatigue-and-how-to-fight-back/) in poorly tuned systems


**Proactive vs reactive detection** : Ratio of issues caught by alerts versus reported by users
  * Target: >80% proactive detection
  * Indicates whether monitoring provides early warning


**Business impact prevented** : Quantify downstream effects avoided through early detection
  * Revenue protected
  * Customer-facing incidents prevented
  * Compliance violations caught before exposure


### Continuous improvement practices[](https://atlan.com/know/data-quality-alerts/#continuous-improvement-practices)
Review alert performance biweekly. Teams with strong executive involvement in these reviews show [1.5x better status update rates](https://www.montecarlodata.com/blog-data-quality-statistics/).
Analyze ignored alerts. When alerts consistently receive no action, either [improve context](https://atlan.com/know/what-is-a-context-graph/) or disable the alert. Keeping dead alerts active erodes trust in the entire system.
Tune thresholds based on feedback. If teams mark alerts as false positives repeatedly, adjust sensitivity.
Celebrate wins. When alerts catch issues before users report them, acknowledge the value. This reinforces the importance of monitoring and response.
Document incident patterns. Track common failure modes and their root causes to identify systemic improvements.
## How modern platforms automate data quality alerting[](https://atlan.com/know/data-quality-alerts/#how-modern-platforms-automate-data-quality-alerting)
Traditional data quality monitoring required extensive manual configuration. Modern approaches reduce this burden significantly.
### Challenge: Alert sprawl without context[](https://atlan.com/know/data-quality-alerts/#challenge-alert-sprawl-without-context)
Legacy tools monitored tables independently without understanding relationships. A failure in one source table generated dozens of downstream alerts as the impact cascaded. Teams spent more time correlating alerts than fixing issues.
Modern platforms use lineage to show root cause immediately. When a source table fails checks, the system identifies it as the origin point rather than alerting on every affected downstream asset. This cuts alert volume by 40-70% while improving clarity.
### Challenge: One-size-fits-all monitoring[](https://atlan.com/know/data-quality-alerts/#challenge-one-size-fits-all-monitoring)
Traditional systems applied the same monitoring approach to millions of tables. This created overwhelming noise as teams drowned in alerts for data nobody used.
Modern platforms start by identifying business-critical assets through usage observation. Monitoring focuses on the 50-100 tables that actually drive decisions rather than attempting comprehensive coverage. Quality checks are informed by metadata, lineage, and actual query patterns.
### Challenge: Technical barriers for business users[](https://atlan.com/know/data-quality-alerts/#challenge-technical-barriers-for-business-users)
Historically, only data engineers could define quality rules using SQL. Business stakeholders who understood data expectations couldn’t participate.
Modern platforms enable business-friendly, no-code rule creation. Domain owners define expectations in plain language while engineers retain control over technical validations. This shared ownership improves rule quality and relevance.
### Challenge: Delayed detection[](https://atlan.com/know/data-quality-alerts/#challenge-delayed-detection)
Batch-oriented monitoring ran checks on schedules, potentially missing issues for hours. By the time alerts fired, damage had already occurred.
Modern platforms monitor data in motion through streaming pipelines and real-time validation. Issues surface immediately rather than waiting for the next scheduled check.
## Real stories from real customers: Faster quality issue resolution[](https://atlan.com/know/data-quality-alerts/#real-stories-from-real-customers-faster-quality-issue-resolution)
###  **General Motors: Data Quality as a System of Trust**
> “By treating every dataset like an agreement between producers and consumers, GM is embedding trust and accountability into the fabric of its operations. Engineering and governance teams now work side by side to ensure meaning, quality, and lineage travel with every dataset — from the factory floor to the AI models shaping the future of mobility.” - Sherri Adame, Enterprise Data Governance Leader, General Motors
See how GM builds trust with quality data
[ Watch Now ](https://atlan.com/regovern-watch-center/contracts-context-and-cars-general-motors/)
###  **Workday: Data Quality for AI-Readiness**
> “Our beautiful governed data, while great for humans, isn’t particularly digestible for an AI. In the future, our job will not just be to govern data. It will be to teach AI how to interact with it.” - Joe DosSantos, VP of Enterprise Data and Analytics, Workday
See how Workday makes data AI-ready
[ Watch Now ](https://atlan.com/regovern-watch-center/workday-context-as-culture/)
## Key takeaways[](https://atlan.com/know/data-quality-alerts/#key-takeaways)
Data quality alerting transforms from reactive firefighting to proactive prevention when teams focus on critical assets, use context-aware monitoring, and route notifications intelligently. The goal is detecting issues before trust breaks, not generating maximum alert volume. Start with your most business-critical data, apply smart thresholds that adapt to patterns, and ensure alerts reach people who can act.
Atlan helps teams detect quality issues before they impact business decisions. [ Book a Demo](https://atlan.com/forms/talk-to-sales-contact/)
## FAQs about data quality alerts[](https://atlan.com/know/data-quality-alerts/#faqs-about-data-quality-alerts)
### 1. How do data quality alerts differ from data observability?[](https://atlan.com/know/data-quality-alerts/#1-how-do-data-quality-alerts-differ-from-data-observability)
Data quality alerts are one part of data observability. Observability monitors your entire data ecosystem—pipelines, transformations, and infrastructure. Alerts trigger when specific quality metrics fail thresholds. Observability provides the full health picture; alerts tell you when to act.
### 2. What percentage of data quality alerts should be actionable?[](https://atlan.com/know/data-quality-alerts/#2-what-percentage-of-data-quality-alerts-should-be-actionable)
Target 70-80% of critical alerts driving actual actions. Below 50% signals too much noise. When teams consistently ignore alerts, the system loses credibility and trust erodes.
### 3. Should every table in our data warehouse have quality monitoring?[](https://atlan.com/know/data-quality-alerts/#3-should-every-table-in-our-data-warehouse-have-quality-monitoring)
No. Focus on the 50-100 business-critical tables that drive decisions. Most organizations don’t need monitoring on thousands of rarely-used tables. Let usage patterns, dependencies, and business impact guide your scope.
### 4. How quickly should teams respond to data quality alerts?[](https://atlan.com/know/data-quality-alerts/#4-how-quickly-should-teams-respond-to-data-quality-alerts)
Match response time to severity. Critical alerts for customer-facing systems or regulated data need response within 15 minutes. High-priority issues need attention within 2 hours. Lower priorities follow standard workflows. Set SLAs based on business impact, not blanket rules.
### 5. Can machine learning reduce false positive alerts?[](https://atlan.com/know/data-quality-alerts/#5-can-machine-learning-reduce-false-positive-alerts)
Yes. ML-powered anomaly detection learns historical patterns, seasonal variations, and day-of-week behaviors to reduce false positives. But ML isn’t perfect—teams still need feedback loops to mark false positives and improve accuracy over time.
### 6. How do you implement data quality alerts in dbt?[](https://atlan.com/know/data-quality-alerts/#6-how-do-you-implement-data-quality-alerts-in-dbt)
Define tests in your dbt project for completeness, uniqueness, and custom logic. Run tests after each build. For alerting, use dbt Cloud notifications, elementary data’s observability package, or platforms that read dbt metadata. Route failures to Slack with context about what broke. Combine with orchestrators like Airflow for advanced workflows.
### 7. How do you set up data quality alerts in Snowflake?[](https://atlan.com/know/data-quality-alerts/#7-how-do-you-set-up-data-quality-alerts-in-snowflake)
Use Snowflake’s native alerts to monitor query results, table metrics, or warehouse usage through SQL checks. Configure notifications to email, webhooks, or procedures. For advanced needs, integrate platforms that run checks natively inside Snowflake and route alerts to Slack or incident tools while using your existing compute.
### 8. What are the best practices for reducing data alert fatigue?[](https://atlan.com/know/data-quality-alerts/#8-what-are-the-best-practices-for-reducing-data-alert-fatigue)
Monitor your critical 50-100 tables only. Use ML thresholds that adapt to patterns, not static rules. Route to Slack for collaboration, incident tools for on-call—never shared emails. Include downstream impact and ownership context. Let teams flag false positives to tune thresholds. Disable ignored alerts. Review biweekly with leadership. Maintain 70%+ engagement on critical alerts.
### 9. How do you connect data lineage with data quality alerts?[](https://atlan.com/know/data-quality-alerts/#9-how-do-you-connect-data-lineage-with-data-quality-alerts)
Lineage turns alerts into actionable intelligence. When a source table fails, lineage instantly shows affected dashboards, reports, and models. You identify root cause immediately instead of chasing symptoms. Configure alerts to show upstream and downstream context, route to affected asset owners, and suppress redundant downstream noise when root cause is found.
Written by
[Emily Winks](https://www.linkedin.com/in/emily-winks/), Data Governance Expert 
18+ years in information architecture, data governance, and enterprise data management
Published 28 Jan 2026, updated 28 Jan 2026
## Bridge the context gap.Ship AI that works.
[Watch Context Studio Demo](https://atlan.com/live-demo-series-context-studio-demo-recording/?utm_source=seo&utm_medium=closing_cta_secondary&utm_campaign=seo-answer-first&utm_content=seo-af-know-data-quality-alerts)


## Cookies on GOV.UK
We use some essential cookies to make this website work.
We’d like to set additional cookies to understand how you use GOV.UK, remember your settings and improve government services.
We also use cookies set by other sites to help us deliver content from their services.
You have accepted additional cookies. You can [change your cookie settings](https://www.gov.uk/help/cookies) at any time.
You have rejected additional cookies. You can [change your cookie settings](https://www.gov.uk/help/cookies) at any time.
Accept additional cookies Reject additional cookies [View cookies](https://www.gov.uk/help/cookies)
Hide cookie message 
[Skip to main content](https://www.gov.uk/government/publications/implement-a-data-quality-action-plan/data-quality-action-plan-implementation-guide#content)
  * [ GovernmentDigital Service ](https://www.gov.uk/government/organisations/government-digital-service)


Print this page
© Crown copyright 2026 
This publication is licensed under the terms of the Open Government Licence v3.0 except where otherwise stated. To view this licence, visit [nationalarchives.gov.uk/doc/open-government-licence/version/3](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3) or write to the Information Policy Team, The National Archives, Kew, London TW9 4DU, or email: psi@nationalarchives.gov.uk. 
Where we have identified any third party copyright information you will need to obtain permission from the copyright holders concerned. 
This publication is available at https://www.gov.uk/government/publications/implement-a-data-quality-action-plan/data-quality-action-plan-implementation-guide 
## What a DQAP is
A data quality action plan (DQAP) is a systematic approach for enhancing and sustaining the quality of data in your organisation.
It involves:
  * identifying critical data
  * setting quality standards
  * assessing current data quality
  * prioritising areas for improvement


The plan includes specific actions to address issues, targets for improvement, and ongoing monitoring. The aim is to ensure that your data consistently meets users’ needs and supports your business processes and effective decision making.
Your organisation should create a DQAP for each data asset that you identify as containing data that is critical to meeting your objectives.
This guide covers 7 steps for implementing your DQAP from start to finish, and includes relevant information from the:
  * [Government Data Quality Framework](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework)
  * [Government Data Quality Framework: guidance](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance)
  * [Government Data Quality Hub training modules](https://bpi-courses.github.io/Introduction_to_Data_Quality/)


We recommend that you use the [DQAP template](https://www.gov.uk/government/publications/implementing-a-data-quality-action-plan) and other [resources](https://www.gov.uk/government/publications/implement-a-data-quality-action-plan/data-quality-action-plan-implementation-guide#resources) to complete your DQAP, while the [terms and definitions](https://www.gov.uk/government/publications/implement-a-data-quality-action-plan/data-quality-action-plan-implementation-guide#definitions) explain more about data assets and data-related roles.
You may already have tools, processes or resources in your department that support some of these steps. Once you’ve assessed your data quality, you can prioritise issues, set goals, identify the root cause and communicate results (steps 4 to 6) in any order.
What matters is that you:
  * have a record of the actions taken
  * report your results
  * define how you’ll continue to monitor data quality for your data asset over time


You should use this guidance alongside, and aligned with, any data policies and guidance in place within your own organisation.
## Who this guidance is for
Central government departments should follow this guidance.
It’s also recommended for other public sector organisations including:
  * arm’s length bodies
  * government agencies
  * local government


### Devolved administrations
Data management is a devolved issue, so administrations in Scotland, Wales and Northern Ireland have their own approaches to maintaining data quality. However, there are many benefits to aligning data quality initiatives across the UK, and it’s important that administrations share good practice and learn from each other.
## Who should be involved
Your organisation should have one or more [data owners](https://www.gov.uk/government/publications/implement-a-data-quality-action-plan/data-quality-action-plan-implementation-guide#data-owner) or [process owners](https://www.gov.uk/government/publications/implement-a-data-quality-action-plan/data-quality-action-plan-implementation-guide#process-owner) that are responsible for actively monitoring the quality of your data assets over time.
A data owner or process owner should be responsible for producing your DQAP. They will need help from:
  * business and technical subject matter experts (SMEs)
  * business and data analysts
  * [information asset owners (IAOs)](https://www.gov.uk/government/publications/implement-a-data-quality-action-plan/data-quality-action-plan-implementation-guide#iao)


The RACI Matrix in the [DQAP template](https://www.gov.uk/government/publications/implementing-a-data-quality-action-plan) shows which roles should contribute to each step of the plan.
These roles align with the [data ownership model](https://www.gov.uk/government/publications/essential-shared-data-assets-and-data-ownership-in-government) which defines the main data ownership roles in government:
  * [data stewards](https://www.gov.uk/government/publications/implement-a-data-quality-action-plan/data-quality-action-plan-implementation-guide#data-steward)
  * [data custodians](https://www.gov.uk/government/publications/implement-a-data-quality-action-plan/data-quality-action-plan-implementation-guide#data-custodian)


If these roles do not match your organisation’s named roles, for each activity you should still allocate the most appropriate individual that has similar responsibilities for data. Across government, data management and data governance roles and responsibilities are carried out in various ways. In smaller organisations, one individual may perform several roles.
## Prioritise your DQAPs
You can use this guide to support all your data quality improvement initiatives, but you must prioritise your [critical data assets](https://www.gov.uk/government/publications/essential-shared-data-assets-and-data-ownership-in-government) (the most important assets in your organisation) that are shared across government. For example, where the data from one organisation helps another organisation deliver a public service or evaluate a policy.
If your organisation is in scope – including all central government departments – you must identify the critical data assets you share with other government organisations. Your lead data owner should be coordinating this activity.
For each critical data asset you identify, you should have a DQAP in place to assess and report on its quality. When recording your critical data, you should indicate if a DQAP exists, and if so provide a link to it.
## Step 1: Identify critical data
Critical data means the data that your organisation considers essential for delivering its business objectives. For example, data related to:
  * public service delivery
  * legislative, legal or contractual requirements
  * policy development and evaluation


Having this data defined and documented is an important part of good data management practice. To determine whether the data is critical, consider if business outcomes rely on the data, its role in decision making, and the impact of poor quality.
You need to:
  * identify a critical data asset for your DQAP and define its primary purpose – this will focus your plan on addressing specific data quality issues that are most critical to your organisation’s success 
    * start by [identifying your critical data assets](https://www.gov.uk/government/publications/essential-shared-data-assets-and-data-ownership-in-government) and determine the critical data in those before anything else
  * identify and document critical data items in the Data Criticality Matrix in the [DQAP template](https://www.gov.uk/government/publications/implementing-a-data-quality-action-plan)
  * log any known issues with the data in the Data Issues Log in the [DQAP template](https://www.gov.uk/government/publications/implementing-a-data-quality-action-plan)
  * prioritise critical data for measuring – use the [data quality issues framework](https://www.gov.uk/government/publications/implementing-a-data-quality-action-plan) to prioritise fields or tables that most affect operations and users
  * identify relevant technical and business SMEs


### Who in your organisation should be responsible for this
Data stewards or business SMEs with an understanding of the data they create or use.
### Build a data catalogue
This is an effective way to document all the critical data in your organisation. You can then record the underlying critical data elements for each of your critical data assets.
You might do this as part of a wider data mapping activity to support a range of data management activities such as:
  * data architecture impact assessments – for example, as a result of new legislation or regulations, or new or revised government policies
  * security planning
  * interoperability design
  * master data management
  * metadata, data quality and risk management


### Evaluate data quality
Evaluate data quality based on its specific use, recognising that importance may vary.
The quality of data can also vary depending on the specific purpose for which it is used. Different purposes may rely on different parts of the data or have varying expectations for those parts.
Your organisation’s risk appetite should inform any variations in data quality. For example, you may have a risk framework that sets a tolerance for data quality.
## Step 2: Identify data quality rules
You should have a comprehensive set of data quality rules, aligned with user needs and business goals, to assess the quality of a data asset. Focus your assessment on the main use of the data rather than any secondary uses. 
To determine what rules to apply, you need to understand both the data and how it’s applied in a business context. There may also be specific data standards that data quality rules must abide by or be validated against. 
Defining rules is often an iterative process, where the initial data quality assessment reveals data quality rules or thresholds that need further refining. It’s unlikely that you’ll correctly define all the rules on the first attempt.
For the data asset in your DQAP, you need to:
  * identify its users and their data quality needs – this will ensure that the rules define data that is fit for its intended purpose
  * define data quality rules for critical data items – the Rules section of the [DQAP template](https://www.gov.uk/government/publications/implementing-a-data-quality-action-plan) covers what to measure, identified methods, agreed targets and more 
    * make sure you keep the measurement criteria and details up to date
  * define the data quality dimensions and measures for data items in scope
  * define, as a percentage, the threshold for acceptance


### Who in your organisation should be responsible for this
Data stewards and SMEs with business knowledge should define the rules for the data asset.
They may need help from:
  * data custodians or technical SMEs to help translate the business requirements to technical application
  * business analysts – for example, to define user requirements


### Differentiate from business rules
Data quality rules focus on measuring and maintaining data quality. This is separate from the business rules used in data processing.
### Set realistic expectations
Define what ‘fit for purpose’ looks like, recognising that rules describe typical quality, not absolute perfection. For instance, a rule might set a 98% accuracy target, accepting occasional exceptions.
### Use data quality dimensions
Use measurable data quality dimensions as a guide for setting rules, prioritising them based on user needs.
To evaluate data quality, start with the [6 core data quality dimensions defined by DAMA UK](https://dqglobal.com/wp-content/uploads/2020/11/THE-SIX-PRIMARY-DIMENSIONS-FOR-DATA-QUALITY-ASSESSMENT.pdf):
  * completeness – ensuring that all required records and critical values in a data asset are present
  * uniqueness – ensuring that each record is unique, with no duplicates in the data asset
  * consistency – ensuring that data values do not contradict each other within or across data assets
  * timeliness – ensuring that data is up to date and reflects the appropriate period for its intended use
  * validity – ensuring that data is in the expected range and format, conforming to predefined rules
  * accuracy – ensuring that data correctly represents the real-world entities or events it is intended to describe


You may adapt or expand on these dimensions based on your organisation’s specific needs.
### Align data dimensions with your purpose
This will ensure you only measure what’s truly relevant. Not all dimensions will be necessary for every purpose in your plan.
Focus on the specific data fields that are most critical to your purpose and avoid the temptation to measure everything. For example, depending on the context, the completeness and accuracy of a postcode or house number might be crucial.
If you’re not familiar with the data fields in detail, involve a technical expert who knows the data set well to ensure you’re focusing on the right aspects.
### The data life cycle
You must assess and manage data quality across all stages of the data life cycle – from planning and collection to dissemination and archival. This will help you identify quality issues early on. Focus on improving data quality as early in the life cycle as possible – for example, by implementing validation rules or ensuring consistent standards.
Different stages of the data life cycle require specific quality assessment measures. Make sure you have appropriate quality rules and measures for each stage.
Find out more about the data life cycle in the:
  * [training modules](https://www.gov.uk/government/publications/implement-a-data-quality-action-plan/data-quality-action-plan-implementation-guide#training)
  * [Government Data Quality Framework](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework#The-Data-Lifecycle)


## Step 3: Assess current data quality
This allows you to baseline the current state of the data and then measure further assessments against this. Focus the assessment on critical data linked to its primary use.
You need to:
  * acquire the data for measuring
  * run quality checks
  * document your findings


### Who in your organisation should be responsible for this
Data stewards or business SMEs with a business understanding of the data they create or use.
They may need help from:
  * data custodians or technical SMEs to translate the business requirements to technical application
  * data analysts, or other business SMEs that use data analysis techniques, to perform the initial querying and analysis for the initial assessment


### Run quality checks
Apply relevant metrics to measure how well your data meets its defined quality rules. Different checks may require different metrics – such as percentages, counts, true or false, or ratios – to track trends and identify issues.
### Automate assessments
Automating your data quality checks using software or scripts can make the process faster, more consistent and easier to maintain. While manual assessments are valid, automation can reduce effort and improve accuracy. Consider the potential return on investment when deciding which approach to take.
### Identify and log data quality issues
Use the [data quality issues framework](https://www.gov.uk/government/publications/implementing-a-data-quality-action-plan) to determine when a suspected issue is a data quality issue, and how to assign it a priority.
You can then log any issues in the Data Issues Log in the [DQAP template](https://www.gov.uk/government/publications/implementing-a-data-quality-action-plan).
### Document findings
You should keep a well-documented record of your data quality assessment findings. This will provide a benchmark for tracking improvements, identifying trends and addressing issues over time. 
Documenting results also helps future users understand past challenges, improvement areas and data quality limitations.
Keep your DQAP up to date with identified data quality issues and the targets set for each quality measure. Review results regularly with [data users](https://www.gov.uk/government/publications/implement-a-data-quality-action-plan/data-quality-action-plan-implementation-guide#data-user) and communicate any issues and their potential impact to stakeholders.
### Relevant training modules
The [training](https://www.gov.uk/government/publications/implement-a-data-quality-action-plan/data-quality-action-plan-implementation-guide#training) will show you how to:
  * use evidence-based criteria to measure and monitor data quality, helping you quantify quality, track changes and assess the impact of improvements
  * link quality to purpose to understand how issues affect users and why certain problems matter
  * take a proactive approach by checking quality regularly throughout the data life cycle to identify and resolve issues early
  * communicate results clearly so users can choose appropriate data sources and adjust their work as needed
  * plan and document actions in your DQAP, setting review dates to track progress
  * account for delays where actions depend on factors such as funding or IT changes
  * make a strong business case by comparing the cost and risk of action versus inaction to show the value of improving data quality


## Step 4: Prioritise improvements and set goals
After carrying out your initial data quality assessment, you should:
  * identify and prioritise areas for improvement
  * investigate the most critical issues first to maximise potential benefits
  * set realistic, well-defined goals for improving data quality, considering the priority of issues and available resources


Note that steps 4 and 5 may have dependencies on each other, so you do not need to complete them in a particular order. For example, you might need to re-prioritise issues after doing a root cause analysis.
### Who in your organisation should be responsible for this
Data stewards or business SMEs with an understanding of the data they create or use.
If your organisation has data governance in place, your data governance board might establish working groups to agree the priority for improvements on a temporary or ongoing basis.
Data owners or process owners are accountable for the quality of the source data. They should share responsibility for setting the improvement goals with data stewards.
### Identify improvements and decide priority
The results of your data quality assessment will indicate where you need to make improvements based on the issues you’ve identified.
Set a priority for the data quality issues based on the importance, impact and performance of the data asset. You can use the [data quality issues framework](https://www.gov.uk/government/publications/implementing-a-data-quality-action-plan) to help with this.
Each issue should have an agreed action, target timeframe and assigned owner for resolution. It’s also important to define a review date for ongoing monitoring. You can record this in the Actions section of the [DQAP template](https://www.gov.uk/government/publications/implementing-a-data-quality-action-plan).
### Define goals for data quality improvements
Focus on practical fixes that will address each data quality issue and align your data asset with the rules you’ve set for it. You can record these in the Data Issues Log in the [DQAP template](https://www.gov.uk/government/publications/implementing-a-data-quality-action-plan).
Agree high-level goals for improving the data asset’s data quality, for example:
  * improving data quality by 5% a month
  * minimising costs by prioritising process improvements over system changes where possible


Keep your DQAP up to date with target percentages based on the baseline results and realistic improvement goals.
When setting goals, consider the:
  * importance of the affected data
  * extent of the issue
  * risk posed by poor data quality
  * cost of improvements


### Create a data quality dashboard
A data quality dashboard can provide an overview of data performance. It can help identify where to focus improvements and investment, and support decisions on balancing quick, tactical fixes with longer‑term, strategic remediation efforts.
## Step 5: Identify root cause and take action
You should identify and document the root causes of the data quality issues you identified and prioritised in your initial assessment (step 3).
You then need to establish actionable steps to address the root cause of each issue, rather than just treating the symptoms. Cleaning bad data is only cost effective if you address the root cause first. This will prevent the same issues recurring.
You need to:
  * identify and document the root causes of data issues – refer to the Causes section of the [DQAP template](https://www.gov.uk/government/publications/implementing-a-data-quality-action-plan)
  * assess and capture the resolution options for each data quality issue – refer to the Data Issues Log in the [DQAP template](https://www.gov.uk/government/publications/implementing-a-data-quality-action-plan)
  * assign an owner to resolve each root cause, and cleanse the data, in the Actions section of the [DQAP template](https://www.gov.uk/government/publications/implementing-a-data-quality-action-plan) – include a target date for resolution


### Who in your organisation should be responsible for this
Business analysts or data stewards should perform the root cause analysis.
They may collaborate with:
  * technical SMEs or data custodians to identify system solutions or make corrections to data
  * process managers for process improvements


### Differentiate between systemic and one-off issues
Determine whether the problem is systemic or a result of a specific event, such as an incorrect data migration.
### Select appropriate actions
Based on the root cause, choose actions that align with your organisation’s needs and will have the most impact.
Possible actions include:
  * improving data management strategies and standards
  * introducing data validation
  * enhancing data storage
  * system changes
  * automating processes
  * providing better guidance and training to staff
  * addressing team culture


### Evaluate costs and benefits
Assess the costs and benefits of potential solutions and develop an implementation plan, considering the trade-offs between fixing the issue and the value of high-quality data.
## Step 6: Report on data quality
You should establish a communication strategy for reporting data quality to all relevant stakeholders. Regular and clear communication about data quality is essential to:
  * ensure transparency
  * ensure the data is used appropriately
  * make users aware of any issues so they can determine if the data meets their needs
  * help stakeholders who rely on data to make decisions to understand how reliable the data is


You need to:
  * agree a list of stakeholders and stakeholder groups you need to communicate to
  * draw up a communication plan explaining how you’ll communicate the results of your assessed data asset to each group, and in what format 
    * include your DQAP in your communication plan
  * communicate the results to all stakeholders, including target resolution dates and actual resolution dates 
    * highlight any issues that were identified in the DQAP
  * ensure that the quality of the data for the assessed data asset is known and understood by all stakeholders – they should understand both the strengths and limitations of the data
  * schedule regular meetings to review progress and decision making – it’s important that you keep users informed about the improvements you’re making, and how changes may affect the data’s quality and usage


### Who in your organisation should be responsible for this
Data stewards or business SMEs with an understanding of the data they create or use. Data owners and data users will also need to be involved.
Data owners should provide data users with the necessary, up-to-date information to make informed decisions.
Data users should:
  * review the quality information provided
  * consult with data owners
  * consider all relevant caveats
  * report any quality problems they encounter


### What to communicate about data quality
Include details on:
  * known quality issues
  * the results of quality assessments
  * cleansing or standardisation actions and goals
  * data processing changes
  * caveats
  * context
  * infrastructure


### Use multiple communication routes
Employ various methods to communicate data quality, such as:
  * data sharing agreements
  * regular updates
  * data asset documentation
  * metadata


### Responsibilities of data owners
Data owners must ensure their communication is clear, engaging, up to date, and provides users with the necessary information to make informed decisions.
## Step 7: Repeat measure over time
You should have a process to continually assess the data asset, using consistent data quality methods to track changes over time. This will improve the data asset and identify any new data quality issues.
You need to:
  * review and refine your initial assessment criteria
  * establish the frequency of data quality checks – you can record the measurement frequency in the Details section of the [DQAP template](https://www.gov.uk/government/publications/implementing-a-data-quality-action-plan)
  * put feedback loops in place for data users
  * regularly record and analyse the results of data quality checks 
    * use repeated assessments to identify trends and improvements or deteriorations in data quality
  * establish a schedule for taking appropriate action
  * record the progress of issues – for example, by using the Data Issues Log in the [DQAP template](https://www.gov.uk/government/publications/implementing-a-data-quality-action-plan)
  * automate or streamline data quality checks where possible
  * check you’ve completed all of the DQAP


When taking these actions, you might need to prioritise new improvement measures, refine your goals or identify the root cause of new data quality issues.
### Who in your organisation should be responsible for this
Depending on the tooling and capability, one or both of the following:
  * data stewards or business SMEs with an understanding of the data they create or use
  * data analysts


### Prevent future data quality problems
You cannot predict all future data quality problems, but you can prevent them through:
  * proactive communication
  * effective change management
  * addressing quality issues at the source
  * engaging with data architects to thoroughly test any new data assets, processes or IT systems you’re designing – considering data quality from the outset


### Plan for and manage changes
Changes in data assets, such as shifts in collection or processing methods, can affect data quality. Data users and managers must adapt and plan for these changes.
If significant changes occur, make sure you assess the data quality of the data asset before, during and after the change. Compare the results to ensure the data remains fit for purpose.
Cultivating a strong data culture in your organisation equips people with the skills and knowledge to handle changing data needs, new sources, and system changes.
To manage and anticipate data quality changes, consider:
  * root cause analysis
  * regular communication with users
  * proactive impact consideration
  * quality integration in new systems
  * thorough metadata documentation


## Supporting resources
### Training
If you’re using this guide for the first time, we recommend that you complete the [Data Quality Action Plans e-learning course](https://bpi-courses.github.io/Data-Quality-Action-Plans/) in the Government Data Quality Hub.
The hub also includes the following courses:
  * [Introduction to data quality](https://bpi-courses.github.io/Introduction_to_Data_Quality/) – this introduces the content of the Data Quality Framework and principles you can apply to your data within your organisation
  * [Introduction to data quality assessments](https://bpi-courses.github.io/Introduction_to_data_quality_assessments/#/) – this covers the importance of good quality assessments, how this should look in practice, and some concepts behind DQAPs


We recommend these courses to anyone with an interest in, or responsibility for, the quality of data within a business area or for a specific data asset. Typically, this will be people in your organisation who have a defined role that includes data responsibilities, such as:
  * data owner
  * process owner
  * data steward
  * business SME
  * operational manager


###  DQAP template
You may wish to use the [DQAP template](https://www.gov.uk/government/publications/implementing-a-data-quality-action-plan) to capture all the relevant information in your DQAP for each data asset.
### Data quality issues framework
The [framework](https://www.gov.uk/government/publications/implementing-a-data-quality-action-plan) defines a data quality issue, and explains how to identify issues when they occur and assign a priority to the issue.
## Terms and definitions
### Data asset
A container that holds one or more data resources. The most common resources are data sets and data services.
### Data set
An individual, structured collection of data that can be accessed in one or more representations. Data comes in numbers, text, pixels, imagery, sound and other multimedia – any of which might be collected into a data set.
The scope and description of a data set will generally be meaningful to a business user of the data, containing fields and ranges of values they would recognise from their use of the data in its business context. For example, a project-based organisation might use an IT system to assign resources to projects. A data set called ‘Assignments’ that contains records of assignments extracted from this system might be meaningful to a resource manager.
### Data service
A data service is a specialised service or application that provides access, management, processing or integration of data – usually through an [Application Programming Interface (API)](https://www.gov.uk/service-manual/technology/application-programming-interfaces-apis).
A data service enables users and systems to retrieve, update or analyse data in a structured and secure way. Examples include:
  * [DEFRA Data Services Platform](https://environment.data.gov.uk/)
  * [Office for National Statistics (ONS) Secure Research Service](https://www.ons.gov.uk/aboutus/whatwedo/statistics/requestingstatistics/secureresearchservice)


### Data user
Anyone who interacts with data, even if their use differs from its original purpose. Users can include internal teams, other government organisations, businesses and the public.
### Data owner
Data owners are generally senior leaders. They’re responsible for setting the data priorities and policies, and approving standards for data, within a specific data domain or business area they manage. For example, the domain might be financial data, or the business area might be finance. They’re responsible for the quality of data within their remit but are not responsible for individual data assets.
Find out more about [data owners](https://www.gov.uk/government/publications/essential-shared-data-assets-and-data-ownership-in-government/data-ownership-in-government-html#data-owner-2).
### Data steward
Data stewards are business SMEs with delegated responsibility from the data owner. They manage the day-to-day operational activities to support data governance and implement the policies, standards and processes to improve data quality.
Find out more about [data stewards](https://www.gov.uk/government/publications/essential-shared-data-assets-and-data-ownership-in-government/data-ownership-in-government-html#data-steward).
### Data custodian
A data custodian is responsible for the technical management and safeguarding of data assets. They collaborate with data stewards, business SMEs and analysts to resolve data issues, specify technical quality rules and run data quality checks.
Find out more about [data custodians](https://www.gov.uk/government/publications/essential-shared-data-assets-and-data-ownership-in-government/data-ownership-in-government-html#data-custodian).
### Data analyst
A data analyst provides specialist professional support to data quality initiatives. The scope of their responsibilities will vary. Generally they:
  * are responsible for the initial profiling of data
  * assist with the configuration of technical rules, analysis of data quality results to identify issues and identify trends over time


### Information asset owner (IAO)
An IAO manages the risks to personal information and business critical information held within an organisation.
Find out more about the [role of IAOs in government](https://www.gov.uk/government/publications/information-asset-owner-role-guidance).
### Process owner
An individual with responsibility for the end-to-end management of a specific process within an organisation. They ensure processes run efficiently and optimise data usage and quality within the process.
## Is this page useful?
  * Yes this page is useful
  * No this page is not useful


Thank you for your feedback 
Report a problem with this page 
## Help us improve GOV.UK
To help us improve GOV.UK, we’d like to know more about your visit today. [Please fill in this survey (opens in a new tab)](https://www.smartsurvey.co.uk/s/gov-uk-banner/?c=/government/publications/implement-a-data-quality-action-plan/data-quality-action-plan-implementation-guide). 
Cancel
  *[DQAP]: data quality action plan
  *[SMEs]: subject matter experts
  *[DQAPs]: data quality action plans
  *[SME]: subject matter expert
  *[API]: Application Programming Interface
  *[ONS]: Office for National Statistics
  *[IAO]: Information asset owner


