# Data Quality Engineering

## Introduction

Hệ thống dữ liệu có thể vận hành ổn định mà dữ liệu vẫn bị thiếu, trùng lặp, sai lệch hoặc cập nhật muộn. Những vấn đề này ảnh hưởng đến các quyết định và ứng dụng sử dụng dữ liệu.

Lộ trình bắt đầu từ chất lượng dữ liệu, tác động của nó và các yêu cầu theo mục đích sử dụng (01). Những yêu cầu đó được chuyển thành các khía cạnh chất lượng, chỉ số đo lường và quy tắc đánh giá (02). Tiếp theo là khảo sát, đánh giá dữ liệu hiện tại (03), rồi phân tích nguyên nhân, khắc phục vấn đề và đánh giá lại (04).

Để phát hiện vấn đề khi chúng tái diễn, dự án tự động hóa kiểm tra (05) và tích hợp kiểm tra vào quy trình xử lý dữ liệu (06). Chất lượng được theo dõi theo thời gian khi dữ liệu và yêu cầu sử dụng thay đổi (07). Nguyên tắc quản trị, trách nhiệm và cơ chế cải tiến được xác định từ đầu, cập nhật trong quá trình triển khai và hệ thống hóa ở chương 08.

Dự án kết hợp kiến thức nền tảng với việc xây dựng hệ thống đảm bảo chất lượng dữ liệu. Công nghệ và kiến trúc được chọn theo bài toán cụ thể.

## 1. Learning Roadmap

Ưu tiên tài liệu công khai theo thứ tự trong từng chương. Các nguồn có nội dung tương tự có thể đọc chọn lọc; LinkedIn Learning là tài liệu tùy chọn, không phải điều kiện để hoàn thành lộ trình.

| Chapter | Motivation | Kiến thức trọng tâm | Tài liệu theo thứ tự đọc |
| --- | --- | --- | --- |
| **01. Data Quality Fundamentals** | Tại sao chất lượng dữ liệu quan trọng và dữ liệu cần đáp ứng mục đích sử dụng nào? | Data Quality, Fitness for Purpose, Business Impact, Data Lifecycle, Quality Requirements, Ownership | 1. [Data Quality Explained — Atlan](https://atlan.com/data-quality-explained/)<br>2. [Data Quality — IBM](https://www.ibm.com/think/topics/data-quality)<br>3. [Data Quality Issues — Atlan](https://atlan.com/data-quality-issues/)<br>4. [Government Data Quality Framework — GOV.UK](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework)<br>5. [Data Quality Framework — Atlan](https://atlan.com/data-quality-framework/)<br>6. [Data Quality: Core Concepts — LinkedIn Learning (tùy chọn)](https://www.linkedin.com/learning/data-quality-core-concepts) |
| **02. Data Quality Dimensions, Metrics & Rules** | Làm sao chuyển yêu cầu chất lượng thành tiêu chí có thể đo lường và kiểm tra? | Quality Dimensions, Measures & Metrics, Quality Rules, Thresholds | 1. [Data Quality Dimensions — Atlan](https://atlan.com/data-quality-dimensions/)<br>2. [Data Quality Measures — Atlan](https://atlan.com/data-quality-measures/)<br>3. [Data Quality Metrics — Atlan](https://atlan.com/data-quality-metrics/)<br>4. [Data Quality Rules — Atlan](https://atlan.com/know/data-quality-rules/)<br>5. [Data Quality Framework: Guidance — GOV.UK](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance) |
| **03. Data Profiling & Assessment** | Làm sao hiểu đặc điểm dữ liệu hiện tại và đánh giá mức độ đáp ứng các yêu cầu chất lượng? | Data Profiling, Metric Collection, Quality Assessment, Quality Baseline | 1. [Data Profiling — IBM](https://www.ibm.com/think/topics/data-profiling)<br>2. [Data Profiling 101 — Atlan](https://atlan.com/data-profiling-101/)<br>3. [Data Profiling vs Data Quality — Atlan](https://atlan.com/blog/data-quality/vs-data-profiling/)<br>4. [Data Quality Issues — Atlan (phần Assessment)](https://atlan.com/data-quality-issues/)<br>5. [Data Quality Action Plan — GOV.UK (phần đánh giá hiện trạng)](https://www.gov.uk/government/publications/implement-a-data-quality-action-plan/data-quality-action-plan-implementation-guide) |
| **04. Data Quality Issues & Remediation** | Khi phát hiện vấn đề, làm sao xác định nguyên nhân, mức độ ảnh hưởng và phương án xử lý phù hợp? | Issue Identification, Impact & Prioritization, Root Cause Analysis, Data Cleansing, Remediation, Reassessment | 1. [Data Quality Issues Framework — GOV.UK](https://www.gov.uk/government/publications/implement-a-data-quality-action-plan/data-quality-issues-framework)<br>2. [Data Quality Problems — Atlan](https://atlan.com/data-quality-problems/)<br>3. [Data Cleaning — IBM](https://www.ibm.com/think/topics/data-cleaning)<br>4. [Data Scrubbing — Atlan](https://atlan.com/what-is/data-scrubbing/)<br>5. [Fix Data Quality Problems at the Source — Atlan](https://atlan.com/know/data-governance/how-to-fix-data-quality-problems-at-the-source-with-governance/)<br>6. [How to Improve Data Quality — Atlan (đọc chọn lọc)](https://atlan.com/improve-data-quality/) |
| **05. Data Validation & Testing** | Làm sao kiểm tra dữ liệu một cách nhất quán, lặp lại và tự động? | Validation Methods, Data Tests, Automated Checks, Test Results | 1. [Data Validation — IBM](https://www.ibm.com/think/topics/data-validation)<br>2. [Data Validation — Atlan](https://atlan.com/what-is-data-validation/)<br>3. [Data Quality Testing — Atlan](https://atlan.com/data-quality-testing/)<br>4. [Automated Data Quality — Atlan](https://atlan.com/automated-data-quality/) |
| **06. Data Quality in Data Pipelines** | Làm sao tích hợp các kiểm tra vào vòng đời dữ liệu và xử lý khi dữ liệu không đạt yêu cầu? | Quality Checks across the Data Lifecycle, Quality Gates, Failure Handling, Pipeline Integration | 1. [Testing Data Pipelines — Atlan](https://atlan.com/testing-data-pipelines/)<br>2. [Data Quality in Data Warehouse — Atlan (ví dụ triển khai)](https://atlan.com/data-quality-in-data-warehouse/)<br>3. [Data Quality: Transactions, Ingestions, and Storage — LinkedIn Learning (tùy chọn)](https://www.linkedin.com/learning/data-quality-transactions-ingestions-and-storage)<br>4. [Data Quality: Analytics and Serving — LinkedIn Learning (tùy chọn)](https://www.linkedin.com/learning/data-quality-analytics-and-serving) |
| **07. Data Quality Monitoring & Reporting** | Làm sao duy trì khả năng phát hiện và theo dõi các thay đổi về chất lượng trong quá trình vận hành? | Periodic Measurement, Quality Trends, Monitoring, Reporting, Alerting | 1. [Data Quality Monitoring — IBM](https://www.ibm.com/think/topics/data-quality-monitoring-techniques)<br>2. [Data Anomaly & Quality Monitoring — Atlan](https://atlan.com/data-anomaly-and-quality-monitoring/)<br>3. [Data Quality Dashboards — Atlan](https://atlan.com/know/data-quality-dashboards/)<br>4. [Data Quality Alerts — Atlan](https://atlan.com/know/data-quality-alerts/)<br>5. [Data Quality Action Plan — GOV.UK (phần báo cáo và đo lường lại)](https://www.gov.uk/government/publications/implement-a-data-quality-action-plan/data-quality-action-plan-implementation-guide) |
| **08. Data Quality Governance & Continuous Improvement** | Làm sao duy trì trách nhiệm, chuẩn hóa hoạt động và cải thiện chất lượng theo thời gian? | Quality Policies, Ownership & Responsibilities, Issue Management, Continuous Improvement | 1. [Data Quality Management — IBM](https://www.ibm.com/think/topics/data-quality-management)<br>2. [Data Quality Management — Atlan](https://atlan.com/data-quality-management/)<br>3. [Data Quality Management Policy — ONS](https://www.ons.gov.uk/aboutus/transparencyandgovernance/datastrategy/datapolicies/dataqualitymanagementpolicy)<br>4. [Data Quality Best Practices — Atlan](https://atlan.com/data-quality-best-practices/)<br>5. [Data Quality Action Plan — GOV.UK (tổng hợp)](https://www.gov.uk/government/publications/implement-a-data-quality-action-plan/data-quality-action-plan-implementation-guide)<br>6. [Data Contracts — Atlan (mở rộng)](https://atlan.com/data-contracts/) |

Thứ tự học không quy định trình tự triển khai: các hoạt động có thể lặp lại hoặc diễn ra đồng thời. Yêu cầu nghiệp vụ và trách nhiệm quản trị được xác định từ đầu, rồi cập nhật xuyên suốt; chương 08 hệ thống hóa các hoạt động này. Có thể dùng kiểm tra dữ liệu ngay khi đánh giá hiện trạng (03) và khắc phục vấn đề (04).

## 2. Project Roadmap

Các giai đoạn cùng phát triển một hệ thống. Đầu ra trong bảng là mục tiêu đề xuất; cấu trúc module và công nghệ được chọn theo bài toán.

| Chapter | Implementation | Expected outcome |
| --- | --- | --- |
| 01 | Xác định bài toán, phạm vi dữ liệu, mục đích sử dụng và yêu cầu chất lượng. | Problem statement và quality requirements. |
| 02 | Định nghĩa metrics và rules theo yêu cầu sử dụng. | Danh sách quy tắc và tiêu chí đánh giá có thể thực thi. |
| 03 | Thu thập đặc điểm và chỉ số dữ liệu; đánh giá dựa trên các tiêu chí. | Profiling report và quality baseline. |
| 04 | Phân tích lỗi, triển khai biện pháp khắc phục phù hợp và đánh giá lại. | Kết quả xử lý và so sánh chất lượng trước/sau. |
| 05 | Tự động hóa các kiểm tra và ghi nhận kết quả. | Bộ kiểm tra có thể chạy lại và kết quả validation. |
| 06 | Tích hợp kiểm tra vào luồng xử lý và xác định cách phản hồi khi thất bại. | Data pipeline có cơ chế kiểm soát chất lượng. |
| 07 | Lưu lịch sử kết quả và theo dõi chất lượng định kỳ. | Báo cáo xu hướng và cơ chế phát hiện vấn đề. |
| 08 | Hoàn thiện trách nhiệm, quy trình xử lý sự cố và đánh giá lại các tiêu chí. | Quy trình quản lý và cải tiến chất lượng. |

**Mục tiêu MVP:** có thể thực thi kiểm tra trên dữ liệu mẫu, phát hiện lỗi, xử lý hoặc báo cáo lỗi theo yêu cầu, tích hợp vào luồng xử lý và lưu kết quả để theo dõi qua nhiều lần chạy. Phạm vi triển khai cụ thể sẽ được xác định theo bài toán.

## 3. Implementation References (Optional)

Các nguồn dưới đây minh họa nhiều cách triển khai. Chỉ cần chọn công cụ phù hợp với bài toán. Tài liệu công khai không đồng nghĩa với dịch vụ triển khai miễn phí.

| Chủ đề | Tài liệu |
| --- | --- |
| Tổng quan công cụ | [Open Source Data Quality Tools — Atlan](https://atlan.com/open-source-data-quality-tools/) · [Data Quality Tools — Atlan](https://atlan.com/know/data-quality/top-tools/) |
| Pipeline implementation | [dbt Data Quality — Atlan](https://atlan.com/dbt-data-quality/) |
| SQL-based data testing | [dbt Data Tests](https://docs.getdbt.com/docs/build/data-tests) |
| Python-based validation | [GX Core Overview](https://docs.greatexpectations.io/docs/core/introduction/gx_overview/) · [Try GX Core](https://docs.greatexpectations.io/docs/core/introduction/try_gx/) |
| Profiling and rule configuration | [Microsoft Purview — Data Profiling](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-profiling) · [Data Quality Rules](https://learn.microsoft.com/en-us/purview/concepts-data-quality-rules) |
| Data Quality thresholds | [Microsoft Purview — Data Quality Thresholds](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-threshold) |

## References

- [DAMA-DMBOK Framework](https://www.damadmbok.org/dmbok-framework) và [DMBOK 2 Revision](https://www.damadmbok.org/dmbok2-revisions): phạm vi kiến thức quản lý dữ liệu.
- [Government Data Quality Framework](https://www.gov.uk/government/publications/the-government-data-quality-framework) và [Data Quality Action Plan](https://www.gov.uk/government/publications/implement-a-data-quality-action-plan): quy trình đánh giá và cải tiến chất lượng.
- [Learn with Atlan](https://atlan.com/know/) và [Data Quality Framework — Atlan](https://atlan.com/data-quality-framework/): thư viện bài đọc theo chủ đề, không phải outline chuẩn bắt buộc.

Lộ trình này được tổng hợp theo hướng Data Engineering và không đại diện cho chương trình chính thức của tổ chức nào. Các khóa LinkedIn Learning có thể yêu cầu quyền truy cập. Nội dung giữa các bài Atlan có thể trùng lặp; nên đọc chọn lọc theo mục tiêu từng chương. Các liên kết chưa được kiểm tra lại.
