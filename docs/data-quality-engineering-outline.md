# Data Quality Engineering

Trong tutorial này, chúng ta sẽ tìm hiểu cách xây dựng một hệ thống đảm bảo chất lượng dữ liệu, từ việc xác định các yêu cầu chất lượng, đánh giá và cải thiện dữ liệu cho đến tự động hóa kiểm tra, tích hợp vào Data Pipeline và theo dõi chất lượng trong quá trình vận hành.

Thay vì tách riêng lý thuyết và thực hành, tutorial được tổ chức xoay quanh một kiến trúc tổng thể (Overview Architecture). Mỗi phần sẽ giới thiệu những kiến thức cần thiết, đồng thời hướng dẫn người học xây dựng các thành phần tương ứng trong kiến trúc. Qua đó, người học không chỉ hiểu từng khái niệm mà còn biết chúng được sử dụng ở đâu và phối hợp với nhau như thế nào trong một hệ thống thực tế.

## 1. Introduction

Trong một hệ thống dữ liệu, việc Data Pipeline thực thi thành công không đồng nghĩa với việc dữ liệu đầu ra có chất lượng tốt. Dữ liệu vẫn có thể bị thiếu, trùng lặp, sai lệch hoặc cập nhật chậm mà không gây ra bất kỳ lỗi thực thi nào. Những vấn đề này có thể ảnh hưởng trực tiếp đến các báo cáo phân tích, quyết định kinh doanh và các ứng dụng AI sử dụng dữ liệu.

Từ những vấn đề trên, chúng ta sẽ tìm hiểu Data Quality là gì, tại sao chất lượng dữ liệu cần được đánh giá dựa trên mục đích sử dụng (Fitness for Purpose), cũng như vai trò của Data Quality trong Data Engineering.

Để hiểu rõ cách những kiến thức này được áp dụng trong thực tế, chúng ta sẽ tiếp cận một bài toán nghiệp vụ cụ thể, tìm hiểu nguồn dữ liệu, nhu cầu sử dụng và những vấn đề chất lượng đang tồn tại. Dựa trên bài toán đó, chúng ta giới thiệu kiến trúc tổng thể của hệ thống Data Quality mà tutorial sẽ từng bước xây dựng.

## 2. Data Quality Framework

Sau khi hiểu được những vấn đề mà hệ thống đang gặp phải, câu hỏi tiếp theo là làm thế nào để xác định dữ liệu có chất lượng tốt hay không. Thay vì kiểm tra và sửa lỗi một cách riêng lẻ, chúng ta cần một khung tổ chức các hoạt động quản lý chất lượng dữ liệu một cách có hệ thống.

### 2.1. Overview of Data Quality Framework

Tìm hiểu Data Quality Management và cách Data Quality Framework tổ chức các hoạt động quản lý chất lượng dữ liệu. Phần này giới thiệu tổng quan các nguyên tắc, thành phần và mối quan hệ giữa việc xác định yêu cầu, đánh giá, cải thiện, kiểm soát và duy trì chất lượng trong suốt vòng đời dữ liệu (Data Lifecycle).

Thông qua kiến trúc tổng thể, chúng ta xác định vai trò của từng nhóm thành phần và hiểu được tại sao một hệ thống Data Quality cần nhiều hơn những phép kiểm tra dữ liệu đơn thuần.

### 2.2. Data Quality Requirements and Standards

Trước khi đánh giá chất lượng, chúng ta cần hiểu dữ liệu đang phục vụ mục đích gì, ai sử dụng dữ liệu và những thành phần nào có ảnh hưởng trực tiếp đến mục đích đó.

Phần này giới thiệu cách xác định yêu cầu nghiệp vụ (Business Requirements), ngữ cảnh dữ liệu (Data Context), mức độ chi tiết của dữ liệu (Data Grain), các thành phần dữ liệu quan trọng (Critical Data Elements) và tiêu chuẩn chất lượng cần đáp ứng.

Dựa trên bài toán đã giới thiệu, chúng ta bắt đầu khảo sát sơ bộ dữ liệu, xác định những trường thông tin cần được kiểm soát, kỳ vọng của người sử dụng và trách nhiệm của các bên liên quan.

### 2.3. Data Quality Dimensions

Chất lượng dữ liệu có thể được nhìn nhận từ nhiều khía cạnh khác nhau. Một tập dữ liệu có thể đầy đủ nhưng không chính xác, hoặc chính xác nhưng không được cập nhật kịp thời.

Phần này tập trung vào sáu khía cạnh chất lượng phổ biến:

- **Accuracy:** Tính chính xác của dữ liệu so với thực tế.
- **Completeness:** Mức độ đầy đủ của dữ liệu cần thiết.
- **Consistency:** Tính nhất quán giữa các giá trị và hệ thống.
- **Validity:** Mức độ tuân thủ các quy tắc, định dạng và ràng buộc.
- **Uniqueness:** Tính duy nhất của dữ liệu theo ngữ cảnh nghiệp vụ.
- **Timeliness:** Mức độ kịp thời của dữ liệu so với nhu cầu sử dụng.

Với mỗi dimension, chúng ta sử dụng các ví dụ trực tiếp trên dataset để hiểu đặc điểm, sự khác biệt và cách lựa chọn những khía cạnh chất lượng phù hợp với bài toán. Đặc biệt, cần phân biệt giữa Validity và Accuracy, bởi dữ liệu hợp lệ chưa chắc đã phản ánh đúng thực tế.

### 2.4. Data Quality Measures and Metrics

Các dimensions giúp chúng ta xác định những khía cạnh cần quan tâm, nhưng chưa cho biết dữ liệu thực tế đang đạt chất lượng ở mức nào.

Phần này giới thiệu cách chuyển những khía cạnh chất lượng thành các giá trị đo lường (Measures) và chỉ số đánh giá (Metrics). Chúng ta sẽ xây dựng các công thức đo lường và thực hiện những truy vấn đầu tiên trên dataset để tính toán các chỉ số chất lượng.

Ngoài ra, phần này cũng giới thiệu cách tổng hợp các chỉ số thành Data Quality Score khi phù hợp, đồng thời làm rõ những hạn chế của việc sử dụng điểm tổng hợp mà bỏ qua kết quả của từng tiêu chí riêng biệt.

### 2.5. Data Quality Rules and Thresholds

Khi đã xác định những khía cạnh cần đánh giá và cách đo lường chúng, chúng ta cần xây dựng các quy tắc cụ thể để kiểm tra dữ liệu, đồng thời xác định mức chất lượng có thể chấp nhận được.

Phần này giải thích cách xây dựng Data Quality Rules, thiết lập Quality Targets và Thresholds dựa trên yêu cầu nghiệp vụ, cũng như mối quan hệ giữa Dimensions, Measures, Metrics, Rules và Thresholds.

Thay vì định nghĩa các quy tắc rải rác trong code xử lý, chúng ta sẽ tổ chức chúng thành một nơi quản lý tập trung (Rule Repository). Các quy tắc này sẽ được tái sử dụng trong quá trình đánh giá và kiểm tra dữ liệu ở những chương tiếp theo.

**Kết quả đạt được:** Hoàn thành bộ yêu cầu, chỉ số, quy tắc chất lượng và Rule Repository của hệ thống.

## 3. Data Quality Assessment and Improvement

Sau khi xác định được dữ liệu cần đáp ứng những tiêu chí nào, chúng ta sẽ sử dụng các tiêu chí đó để đánh giá chất lượng dữ liệu hiện tại. Nếu phát hiện vấn đề, cần hiểu nguyên nhân, mức độ ảnh hưởng và lựa chọn phương án cải thiện phù hợp.

### 3.1. Data Profiling

Trước khi có thể đánh giá hoặc cải thiện dữ liệu một cách hiệu quả, chúng ta cần hiểu rõ những đặc điểm của dữ liệu đang có.

Phần này giới thiệu Data Profiling và các hình thức khảo sát cấu trúc, nội dung, mối quan hệ giữa các thành phần dữ liệu (Structure Discovery, Content Discovery và Relationship Discovery).

Chúng ta sẽ xây dựng thành phần Data Profiler để thực hiện các phép thống kê, phân tích giá trị thiếu, phân phối dữ liệu, tính duy nhất và các mẫu dữ liệu. Kết quả thu được giúp phát hiện những vấn đề tiềm ẩn, đồng thời có thể được sử dụng để bổ sung hoặc điều chỉnh các quy tắc chất lượng đã xây dựng ở chương trước.

### 3.2. Data Quality Assessment

Nếu Data Profiling giúp chúng ta hiểu dữ liệu đang có những đặc điểm gì, thì Data Quality Assessment giúp xác định những đặc điểm đó có đáp ứng yêu cầu sử dụng hay không.

Dựa trên các metrics, rules và thresholds đã được định nghĩa, chúng ta sẽ xây dựng cơ chế đánh giá chất lượng dữ liệu, xác định khoảng cách giữa chất lượng hiện tại và chất lượng mong muốn.

Kết quả đánh giá được ghi nhận thành Data Quality Baseline, làm cơ sở để so sánh mức độ cải thiện sau khi thực hiện các biện pháp khắc phục.

### 3.3. Data Quality Issues and Root Cause Analysis

Khi phát hiện dữ liệu không đáp ứng yêu cầu chất lượng, việc xác định bản ghi nào bị lỗi mới chỉ là bước đầu tiên. Chúng ta cần hiểu những vấn đề đó ảnh hưởng đến hệ thống như thế nào và tại sao chúng lại xuất hiện.

Phần này giới thiệu các vấn đề chất lượng thường gặp, cách đánh giá tác động nghiệp vụ, xác định mức độ ưu tiên và thực hiện Root Cause Analysis để tìm nguyên nhân gốc rễ.

Thông qua các vấn đề được phát hiện trong dataset, chúng ta sẽ truy tìm nguồn gốc dữ liệu, xem xét các bước xử lý liên quan và phân biệt giữa biểu hiện của lỗi với nguyên nhân thực sự tạo ra lỗi.

### 3.4. Data Cleansing and Remediation

Sau khi xác định được vấn đề và nguyên nhân, chúng ta sẽ tìm hiểu các phương pháp cải thiện chất lượng dữ liệu như xử lý giá trị thiếu, loại bỏ dữ liệu trùng lặp, chuẩn hóa định dạng và xử lý các giá trị không hợp lệ.

Tuy nhiên, không phải mọi dữ liệu lỗi đều có thể hoặc nên được tự động sửa chữa. Trong nhiều trường hợp, chúng ta cần đối chiếu với nguồn dữ liệu đáng tin cậy, giữ lại bản ghi kèm cảnh báo hoặc cách ly dữ liệu để xử lý sau.

Phần này cũng làm rõ sự khác biệt giữa Data Cleansing và Data Remediation. Trong khi Cleansing tập trung vào việc sửa chữa dữ liệu, Remediation có thể bao gồm cả việc điều chỉnh hệ thống nguồn, logic xử lý hoặc quy trình nghiệp vụ nhằm ngăn vấn đề tái diễn.

Chúng ta sẽ triển khai các chức năng khắc phục phù hợp và thực hiện đánh giá lại (Reassessment) để so sánh kết quả với Data Quality Baseline ban đầu.

**Kết quả đạt được:** Hoàn thành các chức năng profiling, đánh giá, xác định vấn đề và cải thiện chất lượng dữ liệu.

## 4. Data Quality Assurance in Data Pipelines

Việc cải thiện chất lượng của một tập dữ liệu tại một thời điểm chưa đảm bảo rằng những vấn đề tương tự sẽ không xuất hiện trong tương lai. Khi dữ liệu liên tục được đưa vào hệ thống, chúng ta cần xây dựng những cơ chế kiểm tra và kiểm soát chất lượng có thể thực thi tự động.

Trong chương này, các quy tắc và phương pháp đánh giá đã xây dựng trước đó sẽ được tái sử dụng để tích hợp Data Quality vào quá trình vận hành của Data Pipeline.

### 4.1. Data Quality Assurance and Control

Tìm hiểu sự khác biệt và mối quan hệ giữa Data Quality Assurance và Data Quality Control.

Trong khi Data Quality Assurance hướng đến việc xây dựng các quy trình và cơ chế nhằm đảm bảo chất lượng một cách có hệ thống, Data Quality Control tập trung vào việc kiểm tra dữ liệu thực tế và phát hiện những trường hợp không đáp ứng yêu cầu.

Qua đó, chúng ta hiểu được vai trò của việc phòng ngừa, phát hiện và kiểm soát các vấn đề chất lượng, từ đó xác định những chức năng cần xây dựng trong hệ thống.

### 4.2. Data Validation and Testing

Để xác định dữ liệu có đáp ứng yêu cầu chất lượng hay không, chúng ta cần chuyển những quy tắc đã xây dựng thành các phép kiểm tra có thể thực thi.

Phần này giới thiệu Data Validation, Data Quality Testing và các kỹ thuật kiểm tra phổ biến như kiểm tra schema, kiểu dữ liệu, giá trị thiếu, tính duy nhất, phạm vi giá trị, tính toàn vẹn tham chiếu và logic nghiệp vụ.

Chúng ta sẽ tái sử dụng những phép đo và quy tắc ở các chương trước để xây dựng Data Quality Engine, có khả năng đọc cấu hình, thực thi các phép kiểm tra và trả về kết quả một cách nhất quán.

Đồng thời, phần này cũng làm rõ sự khác biệt giữa việc kiểm tra chất lượng dữ liệu và việc kiểm tra tính đúng đắn của logic xử lý trong Data Pipeline.

### 4.3. Data Quality across Data Pipelines

Dữ liệu có thể gặp vấn đề tại bất kỳ giai đoạn nào trong quá trình thu thập, truyền tải, biến đổi, lưu trữ và cung cấp cho người dùng. Vì vậy, việc chỉ kiểm tra chất lượng ở đầu ra cuối cùng có thể khiến các vấn đề được phát hiện quá muộn.

Phần này tập trung vào cách xác định vị trí và loại kiểm tra phù hợp tại từng giai đoạn của Data Pipeline, bao gồm Source, Ingestion, Transformation, Storage và Serving.

Chúng ta sẽ xây dựng luồng xử lý dữ liệu và tích hợp Data Quality Engine vào những vị trí cần thiết, đồng thời tổ chức việc thực thi các phép kiểm tra như một phần của pipeline.

### 4.4. Quality Gates and Failure Handling

Việc phát hiện dữ liệu không đạt chất lượng mới chỉ giải quyết được một phần vấn đề. Hệ thống còn cần quyết định dữ liệu có được tiếp tục xử lý hoặc cung cấp cho người dùng hay không.

Phần này giới thiệu cơ chế Quality Gates và các phương án xử lý khi kiểm tra thất bại, chẳng hạn như ghi nhận cảnh báo, cách ly dữ liệu lỗi (Quarantine), từ chối dữ liệu, dừng quá trình xử lý hoặc thực hiện xử lý lại (Reprocessing).

Chúng ta sẽ xây dựng Quality Gate dựa trên kết quả từ Data Quality Engine, triển khai các cơ chế phản hồi phù hợp và ghi nhận kết quả của mỗi lần kiểm tra vào Quality Results Store.

### 4.5. Data Quality Design Patterns *(Optional)*

Sau khi đã hiểu cách kiểm tra và kiểm soát chất lượng trong Data Pipeline, chúng ta có thể tìm hiểu thêm những phương pháp thiết kế giúp hệ thống chủ động phòng ngừa lỗi và hạn chế ảnh hưởng của dữ liệu kém chất lượng.

Phần này giới thiệu Shift-left Data Quality, Write-Audit-Publish (WAP) và cách triển khai Data Contracts để thực thi những yêu cầu đã được thống nhất giữa bên cung cấp và bên sử dụng dữ liệu.

Đây là những kiến thức mở rộng. Tùy thuộc vào bài toán và kiến trúc được lựa chọn, chúng ta có thể áp dụng một hoặc nhiều phương pháp mà không nhất thiết phải triển khai tất cả.

**Kết quả đạt được:** Hoàn thành Data Quality Engine, Data Pipeline, Quality Gates, cơ chế xử lý lỗi và lưu trữ kết quả kiểm tra.

## 5. Data Quality Monitoring and Governance

Khi Data Pipeline đã được tích hợp các cơ chế kiểm soát chất lượng, chúng ta vẫn cần theo dõi dữ liệu trong quá trình vận hành. Dữ liệu, hệ thống nguồn và yêu cầu nghiệp vụ đều có thể thay đổi theo thời gian, khiến những tiêu chí từng phù hợp trở nên không còn đầy đủ.

Vì vậy, chất lượng dữ liệu cần được quản lý như một quá trình liên tục, có khả năng phát hiện vấn đề, xác định trách nhiệm xử lý và cải thiện dựa trên kết quả thực tế.

### 5.1. Data Quality Monitoring

Tìm hiểu cách theo dõi chất lượng dữ liệu theo thời gian thông qua việc thực thi các phép kiểm tra định kỳ, lưu trữ lịch sử kết quả và phân tích xu hướng thay đổi của các chỉ số.

Dựa trên Quality Results Store đã xây dựng, chúng ta sẽ phát triển cơ chế theo dõi chất lượng qua nhiều lần chạy pipeline, từ đó nhận biết những vấn đề mới phát sinh hoặc sự suy giảm chất lượng theo thời gian.

Phần này cũng giới thiệu Anomaly Detection ở mức cơ bản để phát hiện những thay đổi bất thường mà các quy tắc cố định có thể chưa phát hiện được. Các phương pháp thống kê và Machine Learning chuyên sâu được xem là kiến thức mở rộng.

### 5.2. Data Quality Reporting and Alerting

Những kết quả kiểm tra và chỉ số chất lượng cần được trình bày theo cách mà những người liên quan có thể hiểu và sử dụng. Việc lưu trữ kết quả sẽ không mang lại nhiều giá trị nếu không có cơ chế cung cấp thông tin và thông báo khi vấn đề xảy ra.

Phần này giới thiệu Data Quality Reports, Scorecards, Dashboards và Alerting.

Chúng ta sẽ sử dụng lịch sử kết quả kiểm tra để xây dựng dashboard theo dõi trạng thái chất lượng, xu hướng thay đổi và những quy tắc đang bị vi phạm. Đồng thời, hệ thống sẽ được bổ sung cơ chế cảnh báo khi phát hiện dữ liệu không đáp ứng yêu cầu.

### 5.3. Metadata Management and Data Lineage

Khi phát hiện một vấn đề chất lượng, chúng ta cần biết dữ liệu đến từ đâu, đã trải qua những quá trình biến đổi nào và đang được sử dụng bởi những hệ thống nào.

Phần này giới thiệu vai trò của Metadata Management và Data Lineage trong việc cung cấp ngữ cảnh, truy vết dữ liệu, hỗ trợ phân tích nguyên nhân và xác định phạm vi ảnh hưởng.

Chúng ta sẽ bổ sung các thông tin cần thiết vào hệ thống, chẳng hạn như nguồn dữ liệu, phiên bản quy tắc, thời điểm kiểm tra và các bước xử lý liên quan.

Qua đó, người học cũng tiếp cận khái niệm Data Observability và hiểu mối quan hệ giữa việc theo dõi chất lượng dữ liệu với khả năng quan sát, phát hiện và chẩn đoán vấn đề trong hệ sinh thái dữ liệu.

### 5.4. Data Quality Governance

Đảm bảo chất lượng dữ liệu không chỉ là trách nhiệm của Data Engineer mà còn liên quan đến những người tạo ra, quản lý và sử dụng dữ liệu.

Phần này tìm hiểu cách thiết lập các chính sách, tiêu chuẩn, quyền sở hữu và trách nhiệm liên quan đến chất lượng dữ liệu. Chúng ta sẽ làm rõ vai trò của Data Owner, Data Steward, Data Producer và Data Consumer, cũng như vai trò của Data Contracts trong việc thống nhất kỳ vọng giữa các bên.

Dựa trên những vấn đề được hệ thống phát hiện, chúng ta sẽ xây dựng quy trình Data Quality Issue Management để ghi nhận, phân công, theo dõi, xử lý và xác nhận việc khắc phục các sự cố chất lượng dữ liệu.

### 5.5. Continuous Data Quality Improvement

Các yêu cầu và quy tắc chất lượng dữ liệu không phải lúc nào cũng cố định. Khi hệ thống và nhu cầu sử dụng thay đổi, chúng ta cần thường xuyên xem xét lại hiệu quả của những cơ chế đang được áp dụng.

Phần này giới thiệu Data Quality Action Plan, cách đánh giá định kỳ, điều chỉnh tiêu chí và cải thiện các quy trình kiểm soát chất lượng dựa trên kết quả thực tế.

Chúng ta sẽ sử dụng thông tin từ hệ thống Monitoring và Issue Management để xác định những điểm cần cải thiện, cập nhật lại Rule Repository hoặc logic xử lý, sau đó tiếp tục đánh giá hiệu quả của các thay đổi.

Ngoài ra, Data Quality Maturity được giới thiệu như một chủ đề mở rộng để đánh giá mức độ trưởng thành của hoạt động quản lý chất lượng dữ liệu trong tổ chức.

**Kết quả đạt được:** Hoàn thành hệ thống theo dõi, báo cáo, cảnh báo, quản lý vấn đề và cơ chế cải tiến chất lượng dữ liệu.

---

## Mục lục tổng hợp

1. Introduction
2. Data Quality Framework
   - 2.1. Overview of Data Quality Framework
   - 2.2. Data Quality Requirements and Standards
   - 2.3. Data Quality Dimensions
   - 2.4. Data Quality Measures and Metrics
   - 2.5. Data Quality Rules and Thresholds
3. Data Quality Assessment and Improvement
   - 3.1. Data Profiling
   - 3.2. Data Quality Assessment
   - 3.3. Data Quality Issues and Root Cause Analysis
   - 3.4. Data Cleansing and Remediation
4. Data Quality Assurance in Data Pipelines
   - 4.1. Data Quality Assurance and Control
   - 4.2. Data Validation and Testing
   - 4.3. Data Quality across Data Pipelines
   - 4.4. Quality Gates and Failure Handling
   - 4.5. Data Quality Design Patterns *(Optional)*
5. Data Quality Monitoring and Governance
   - 5.1. Data Quality Monitoring
   - 5.2. Data Quality Reporting and Alerting
   - 5.3. Metadata Management and Data Lineage
   - 5.4. Data Quality Governance
   - 5.5. Continuous Data Quality Improvement

## Định hướng triển khai tutorial

Toàn bộ tutorial vẫn giữ nguyên **5 chương và 19 mục con**, nhưng mỗi chương giờ đây có một mục tiêu triển khai cụ thể trong kiến trúc tổng thể.

| Chapter | Architecture Components | Expected Outcome |
| --- | --- | --- |
| 01. Introduction | Data Source, Overview Architecture | Hiểu bài toán và hệ thống cần xây dựng |
| 02. Framework | Quality Specifications, Rule Repository | Bộ tiêu chí chất lượng có thể tái sử dụng |
| 03. Assessment & Improvement | Profiler, Assessment, Remediation | Khả năng đánh giá và cải thiện dữ liệu |
| 04. Assurance | Quality Engine, Quality Gate, Failure Handling, Results Store | Pipeline kiểm soát chất lượng tự động |
| 05. Monitoring & Governance | Monitoring, Reporting, Alerting, Issue Management | Hệ thống quản lý chất lượng liên tục |

Khi triển khai nội dung chi tiết, mỗi mục sẽ được dẫn dắt theo một mạch thống nhất:

1. **Motivation:** Đặt ra vấn đề mà hệ thống đang gặp phải.
2. **Concept:** Giới thiệu kiến thức cần thiết để giải quyết vấn đề.
3. **Architecture:** Xác định thành phần tương ứng trong kiến trúc.
4. **Implementation:** Áp dụng kiến thức để xây dựng thành phần đó.
5. **Result:** Giải thích kết quả và kết nối với những nội dung tiếp theo.

Đây là nguyên tắc tổ chức nội dung, không phải các tiêu đề bắt buộc trong từng mục. Những kiến thức mang tính tổng quan không nhất thiết phải có code hoặc một thành phần kỹ thuật riêng.

Phần thực hành sẽ được lồng ghép trực tiếp vào quá trình học, không tạo thêm các mục Hands-on riêng. Kiến trúc cũng sẽ được sử dụng xuyên suốt, với những thành phần đang xây dựng được làm nổi bật ở từng chương.

**Lưu ý về phạm vi:** Kiến trúc hiện tại là Logical Architecture, chưa cố định dataset, công nghệ hay nền tảng triển khai. Các thành phần là những nhóm chức năng, không nhất thiết phải là các service độc lập. Thứ tự trình bày phục vụ mục đích học tập, trong khi các hoạt động Data Quality thực tế có thể diễn ra đồng thời và lặp lại.

Như vậy, khi hoàn thành tutorial, người học không chỉ nắm được hệ thống kiến thức về Data Quality mà còn tự mình xây dựng được một hệ thống Data Quality Engineering từ đầu đến cuối.
