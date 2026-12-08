# 1. Introduction

Trong Data Engineering, một Data Pipeline có thể thực thi thành công nhưng dữ liệu đầu ra vẫn bị thiếu, trùng lặp, sai lệch hoặc không được cập nhật kịp thời. Những vấn đề này có thể ảnh hưởng đến kết quả phân tích và các quyết định dựa trên dữ liệu, song mức độ ảnh hưởng còn tùy thuộc vào yêu cầu của từng bài toán. Khi đánh giá **Data Quality** (chất lượng dữ liệu), điều quan trọng là mức độ phù hợp của dữ liệu với mục đích sử dụng (*Fitness for Purpose*).

Để đáp ứng các yêu cầu về chất lượng, chúng ta cần đưa việc đánh giá, kiểm soát và cải thiện dữ liệu vào quá trình thiết kế và vận hành hệ thống. Đây là cách tiếp cận của **Data Quality Engineering**, bắt đầu từ việc cụ thể hóa các yêu cầu chất lượng thành những tiêu chí có thể đo lường và kiểm tra. Các phép kiểm tra phù hợp được tích hợp tại những điểm kiểm soát trong Data Pipeline, với kết quả được lưu lại để theo dõi chất lượng qua các lần chạy.

*[Overview Diagram]*

Thông qua kết quả kiểm tra, chúng ta có thể xác định những vấn đề cần được khắc phục và tìm hiểu nguyên nhân khiến dữ liệu không đáp ứng yêu cầu. Thay vì chỉ sửa những sai sót hiện có, việc cải thiện chất lượng còn hướng đến ngăn ngừa các vấn đề tương tự tái diễn, đồng thời đánh giá lại dữ liệu để xác nhận những biện pháp đã áp dụng mang lại kết quả mong muốn.

## 2. Data Quality Requirements and Specification

Để đánh giá chất lượng dữ liệu, trước hết chúng ta cần hiểu dữ liệu được sử dụng vào mục đích gì và cần đáp ứng những yêu cầu nào. Từ đó, chúng ta có thể xác định những khía cạnh chất lượng cần quan tâm và xây dựng các tiêu chí cụ thể để đo lường, kiểm tra mức độ đáp ứng của dữ liệu.

### 2.1. Data Quality Requirements and Standards

#### Data Quality Requirements

Ngay cả khi sử dụng cùng một tập dữ liệu, các nhóm người dùng có thể có những kỳ vọng khác nhau về chất lượng. Chẳng hạn, hệ thống giám sát theo thời gian thực thường có yêu cầu về độ trễ dữ liệu khác với hệ thống báo cáo định kỳ. Những khác biệt về nhu cầu nghiệp vụ (Business Requirements) là cơ sở để xác định các yêu cầu chất lượng tương ứng.

**Data Quality Requirements**

> Là tập hợp các yêu cầu về đặc tính và mức chất lượng mà dữ liệu cần đáp ứng để phù hợp với mục đích sử dụng.

*[Figure 1. Defining Data Quality Requirements]*

Để xác định các yêu cầu chất lượng phù hợp, chúng ta cần hiểu ngữ cảnh (Data Context) và đặc điểm của dữ liệu (Data Characteristics) thông qua các thông tin mô tả (Metadata) như ý nghĩa, nguồn gốc và cấu trúc. Trong đó, **Data Grain** cho biết mỗi bản ghi đại diện cho điều gì, còn **Critical Data Elements (CDEs)** là những thành phần dữ liệu có ảnh hưởng đáng kể đến hoạt động nghiệp vụ hoặc kết quả phân tích, thường được ưu tiên khi kiểm soát chất lượng.

#### Data Standards

Khi tích hợp dữ liệu từ nhiều hệ thống, cùng một thông tin có thể được biểu diễn theo những cách khác nhau. Chẳng hạn, thời điểm ghi nhận một sự kiện có thể được lưu theo giờ địa phương hoặc UTC, khiến việc đối chiếu trở nên khó khăn nếu không có quy ước chung.

**Data Standards**

> Là tập hợp các quy ước và yêu cầu được thống nhất về cách định nghĩa, cấu trúc, biểu diễn và sử dụng dữ liệu.

Các tiêu chuẩn có thể xuất phát từ quy ước nội bộ của tổ chức, tiêu chuẩn ngành hoặc những quy định có liên quan và là một trong những căn cứ để xác định yêu cầu chất lượng. Khi dữ liệu được trao đổi giữa bên cung cấp (Data Producer) và bên sử dụng (Data Consumer), các yêu cầu và tiêu chuẩn có thể được thống nhất thông qua một thỏa thuận gọi là **Data Contract**.

*[Figure 2. Data Quality Requirements, Standards and Contract]*

Thỏa thuận này giúp các bên hiểu rõ trách nhiệm của mình và có cơ sở phối hợp khi dữ liệu không đáp ứng yêu cầu hoặc khi cấu trúc dữ liệu thay đổi.

#### Applying to the Air Quality Dataset

Để áp dụng những kiến thức trên, chúng ta sử dụng Air Quality Dataset, một tập dữ liệu quan trắc chất lượng không khí tại các trạm ở Việt Nam. Với mục tiêu phân tích sự thay đổi của chỉ số chất lượng không khí (Air Quality Index – AQI) theo từng trạm và thời gian, Station ID, Observation Time và AQI index được xem là các CDEs, còn grain mong muốn của dữ liệu phân tích là một quan sát tại một trạm vào một thời điểm cụ thể.

Từ đó, chúng ta có thể xác định các yêu cầu chất lượng và tiêu chuẩn mong muốn đối với dữ liệu sau khi chuẩn hóa:

| Data Element | Quality Requirement | Data Standard |
|---|---|---|
| Station ID | Xác định được trạm quan trắc | Kiểu số nguyên |
| Observation Time | Xác định được thời điểm quan sát | Timestamp có thông tin múi giờ, được chuẩn hóa từ `Data Time S` và `Data Time Tz` |
| AQI index | Có giá trị phục vụ phân tích | Kiểu dữ liệu số |
| Observation Record | Mỗi quan sát chỉ xuất hiện một lần | Định danh theo tổ hợp Station ID và Observation Time |

### 2.2. Data Quality Dimensions

Một tập dữ liệu có thể chứa đầy đủ thông tin cần thiết nhưng vẫn tồn tại những giá trị sai lệch hoặc các bản ghi trùng lặp. Vì vậy, khi đánh giá chất lượng dữ liệu, chúng ta cần xem xét nhiều khía cạnh thay vì chỉ dựa trên một đặc tính riêng lẻ.

**Data Quality Dimensions**

> Là những khía cạnh có thể được đo lường để đánh giá chất lượng dữ liệu.

Chúng ta sẽ tập trung vào sáu Data Quality Dimensions phổ biến:

*[Figure 3. Six Data Quality Dimensions]*

Dựa trên các yêu cầu và tiêu chuẩn ở mục 2.1, chúng ta có thể xem xét từng dimension trong ngữ cảnh của Air Quality Dataset:

| Dimension | Description | Example |
|---|---|---|
| **Accuracy** | Mức độ dữ liệu phản ánh đúng thực tế | Đối chiếu giá trị AQI với kết quả quan sát từ nguồn đáng tin cậy. |
| **Completeness** | Mức độ đầy đủ của các bản ghi và giá trị cần thiết | Kiểm tra các giá trị thiếu trong Station ID, Observation Time và AQI index. |
| **Consistency** | Mức độ nhất quán giữa các thông tin có liên quan | Kiểm tra sự thống nhất của UTC offset trong `Data Time S` và `Data Time Tz` khi cả hai trường cùng chứa thông tin này. |
| **Validity** | Mức độ tuân thủ các tiêu chuẩn và ràng buộc đã xác định | Kiểm tra khả năng chuyển đổi Station ID thành số nguyên, AQI index thành số và Observation Time thành timestamp hợp lệ có thông tin múi giờ. |
| **Uniqueness** | Tính duy nhất của dữ liệu theo Data Grain đã xác định | Kiểm tra tính duy nhất của tổ hợp Station ID và Observation Time trong dữ liệu phân tích. |
| **Timeliness** | Mức độ kịp thời của dữ liệu so với nhu cầu sử dụng | Kiểm tra dữ liệu có được cung cấp kịp thời theo nhu cầu phân tích hay không. |

Để phân biệt **Validity** với **Accuracy**, cần lưu ý rằng một giá trị AQI có thể hợp lệ về kiểu dữ liệu nhưng vẫn sai so với kết quả quan sát.

### 2.3. Data Quality Measurement and Rules

Sau khi lựa chọn các dimensions cần quan tâm, chúng ta cần xác định cách đo lường chất lượng và những điều kiện mà dữ liệu phải đáp ứng.

**Data Quality Measurement**

> Là quá trình sử dụng các phép đo và chỉ số để định lượng chất lượng dữ liệu.

*[Figure 4. Data Quality Measurement]*

Data Quality Measures là những giá trị thu được từ việc đo lường dữ liệu, chẳng hạn số lượng bản ghi hoặc số giá trị thiếu. Data Quality Metrics là những chỉ số được lựa chọn hoặc xây dựng từ các Measures để đánh giá một khía cạnh chất lượng cụ thể.

Xét năm bản ghi minh họa cho việc đo lường Completeness của Station ID trong Air Quality Dataset:

| Record | Station ID |
|---|---|
| 1 | 8767 |
| 2 | 8688 |
| 3 | NULL |
| 4 | 13012 |
| 5 | NULL |

Trong ví dụ này, số bản ghi có Station ID (3) và tổng số bản ghi (5) là các Measures được sử dụng để tính Metric tương ứng:

**Completeness Rate = (3 / 5) × 100% = 60%**

Tùy thuộc vào dimension và phạm vi dữ liệu cần đánh giá, chúng ta có thể xây dựng các Metrics với phương pháp tính khác nhau:

| Metric | Calculation |
|---|---|
| Completeness Rate | Số bản ghi có đủ giá trị cần thiết / Tổng số bản ghi × 100% |
| Validity Rate | Số bản ghi có giá trị hợp lệ / Số bản ghi có giá trị không thiếu thuộc phạm vi kiểm tra × 100% |
| Consistency Rate | Số bản ghi có thông tin nhất quán / Số bản ghi đủ điều kiện đối chiếu × 100% |
| Uniqueness Rate | Số tổ hợp khóa phân biệt / Số bản ghi có khóa hợp lệ × 100% |

Phạm vi đo lường ảnh hưởng trực tiếp đến cách diễn giải kết quả. Chẳng hạn, việc loại các giá trị thiếu khỏi phạm vi đo Validity Rate giúp chúng ta phân biệt vấn đề về tính hợp lệ với Completeness. Khi không có bản ghi nào thuộc phạm vi đo lường, Metric tương ứng không có giá trị xác định.

Kết quả đo lường cho biết mức chất lượng hiện tại, nhưng chưa cho biết liệu mức chất lượng đó có đáp ứng yêu cầu sử dụng hay không.

**Data Quality Rules**

> Là những điều kiện được xác định dựa trên các yêu cầu và tiêu chuẩn chất lượng mà dữ liệu cần đáp ứng.

Một Rule có thể xác định điều kiện trên từng bản ghi, chẳng hạn Station ID không được thiếu, hoặc trên toàn bộ tập dữ liệu thông qua một Metric. Khi đánh giá dựa trên Metrics, chúng ta có thể xác định mức chất lượng mong muốn (Target) và giới hạn chấp nhận (Threshold). Tùy thuộc vào yêu cầu sử dụng, Threshold có thể bằng Target hoặc cho phép một mức sai lệch nhất định. Hãy xét một ví dụ đánh giá Completeness Rate với Target và Threshold được giả định như sau:

*[Figure 5. Data Quality Rule Evaluation]*

---

Cùng một yêu cầu chất lượng có thể được kiểm tra nhiều lần hoặc bằng những công cụ khác nhau, vì vậy chúng ta cần thống nhất các tiêu chí đánh giá ngay từ đầu.

**Data Quality Specification**

> Là bản đặc tả ghi nhận các yêu cầu chất lượng, phạm vi áp dụng, điều kiện kiểm tra, phương pháp đo lường và tiêu chí chấp nhận đối với dữ liệu.

Dựa trên các yêu cầu, tiêu chuẩn và dimensions đã xác định, chúng ta xây dựng Data Quality Specification ban đầu cho Air Quality Dataset, trong đó mỗi Rule được gán một mã định danh (Rule ID) để liên kết với các phép kiểm tra và kết quả đánh giá tương ứng.

Các Rules được áp dụng trên dữ liệu đầu vào (Input) sau khi đọc và chuẩn bị cho việc kiểm tra, trước khi khắc phục các vấn đề chất lượng hoặc loại bỏ bản ghi. Trong phạm vi bài toán này, chúng ta chọn ngưỡng chấp nhận ban đầu là 100% cho các Rules.

| Rule ID | Scope | Data Element | Dimension | Rule | Metric | Threshold |
|---|---|---|---|---|---|---|
| DQ-001 | Input | Station ID | Completeness | Không thiếu mã trạm | Completeness Rate | 100% |
| DQ-002 | Input | Observation Time | Completeness | Có đủ thông tin về thời gian và UTC offset | Completeness Rate | 100% |
| DQ-003 | Input | AQI index | Completeness | Không thiếu giá trị AQI | Completeness Rate | 100% |
| DQ-004 | Input | Station ID | Validity | Có thể chuyển đổi thành số nguyên | Validity Rate | 100% |
| DQ-005 | Input | Observation Time | Validity | Có thể chuẩn hóa thành timestamp hợp lệ có thông tin múi giờ | Validity Rate | 100% |
| DQ-006 | Input | AQI index | Validity | Có thể chuyển đổi thành giá trị số | Validity Rate | 100% |
| DQ-007 | Input | Observation Time | Consistency | UTC offset trong hai trường thời gian thống nhất khi cả hai cùng chứa offset | Consistency Rate | 100% |
| DQ-008 | Input | Observation Record | Uniqueness | Không trùng tổ hợp Station ID và Observation Time sau khi chuẩn hóa khóa | Uniqueness Rate | 100% |
