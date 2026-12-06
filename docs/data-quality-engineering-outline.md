# Data Quality Engineering

Trong tutorial này, chúng ta sẽ tìm hiểu cách xây dựng một hệ thống đảm bảo chất lượng dữ liệu, từ việc xác định các yêu cầu chất lượng, đánh giá và cải thiện dữ liệu cho đến tự động hóa các phép kiểm tra, tích hợp vào Data Pipeline và theo dõi chất lượng trong quá trình vận hành.

Thay vì tách riêng lý thuyết và thực hành, tutorial được tổ chức xoay quanh một kiến trúc tổng thể (Overview Architecture). Mỗi chương giải quyết một nhóm vấn đề, giới thiệu những kiến thức cần thiết và từng bước xây dựng hoặc mở rộng các thành phần tương ứng trong kiến trúc. Những gì đã được xây dựng sẽ được tái sử dụng ở các chương tiếp theo, thay vì triển khai lại từ đầu.

## 1. Introduction

Trong một hệ thống dữ liệu, việc Data Pipeline thực thi thành công không đồng nghĩa với việc dữ liệu đầu ra có chất lượng tốt. Dữ liệu vẫn có thể bị thiếu, trùng lặp, sai lệch hoặc cập nhật chậm mà không gây ra bất kỳ lỗi thực thi nào. Những vấn đề này có thể ảnh hưởng trực tiếp đến các báo cáo phân tích, quyết định kinh doanh và các ứng dụng AI sử dụng dữ liệu.

Từ những vấn đề trên, chúng ta sẽ tìm hiểu Data Quality là gì, tại sao chất lượng dữ liệu cần được đánh giá dựa trên mục đích sử dụng (Fitness for Purpose), cũng như vai trò của Data Quality trong Data Engineering.

Để hiểu cách những kiến thức này được áp dụng trong thực tế, chúng ta sẽ tiếp cận một bài toán nghiệp vụ cụ thể, tìm hiểu nguồn dữ liệu, mục đích sử dụng, những người liên quan và các vấn đề chất lượng đang tồn tại. Chẳng hạn, trong một hệ thống phân tích đơn hàng, dữ liệu có thể chứa mã đơn hàng trùng lặp, thông tin khách hàng bị thiếu hoặc những đơn hàng đến muộn. Đây là một hướng minh họa cho bài toán xuyên suốt tutorial, chưa phải lựa chọn dataset cuối cùng.

Dựa trên bài toán đó, chúng ta giới thiệu Overview Architecture của hệ thống cần xây dựng. Kiến trúc gồm luồng xử lý dữ liệu từ nguồn đến nơi sử dụng, bộ quy tắc và các phép kiểm tra dùng chung, chức năng khảo sát và cải thiện dữ liệu, Quality Gate, nơi lưu kết quả và cơ chế theo dõi. Governance và Issue Management là các hoạt động hỗ trợ xuyên suốt, không nhất thiết là thành phần phần mềm riêng. Ở giai đoạn này, người học chỉ cần hiểu vai trò và mối liên hệ giữa các nhóm chức năng; cách triển khai sẽ được giải thích khi đến từng chương.

**Kết quả đạt được:** Hiểu bài toán, dữ liệu đầu vào, mục tiêu chất lượng và kiến trúc tổng thể mà chúng ta hướng đến. Chưa cần triển khai code.

## 2. Data Quality Requirements and Specification

Sau khi hiểu được những vấn đề mà hệ thống đang gặp phải, câu hỏi tiếp theo là làm thế nào để xác định dữ liệu có chất lượng tốt hay không. Thay vì kiểm tra và sửa lỗi một cách riêng lẻ, chúng ta cần một khung tổ chức các hoạt động quản lý chất lượng dữ liệu một cách có hệ thống.

Phần mở đầu giới thiệu Data Quality Management (DQM), các nguyên tắc quản lý chất lượng, Data Quality Framework và vai trò của chất lượng trong suốt vòng đời dữ liệu (Data Lifecycle). Data Quality Management bao quát các hoạt động duy trì và cải thiện chất lượng, còn Framework giúp tổ chức các hoạt động đó thành một hệ thống có sự phối hợp giữa con người, quy trình, tiêu chuẩn và công nghệ. Những hoạt động này có thể diễn ra đồng thời hoặc lặp lại, không nhất thiết tuân theo một trình tự cố định.

Framework là khung tư duy xuyên suốt tutorial, không chỉ giới hạn ở chương này. Riêng chương 2 tập trung vào việc thiết kế và đặc tả chất lượng dữ liệu. Chúng ta sẽ sử dụng bảng dữ liệu mẫu, ví dụ và các phép tính đơn giản để hiểu khái niệm, chưa cần xây dựng engine hay viết code thực thi.

### 2.1. Data Quality Requirements and Standards

Trước khi đánh giá chất lượng, chúng ta cần hiểu dữ liệu đang phục vụ mục đích gì, ai sử dụng dữ liệu và những thành phần nào có ảnh hưởng trực tiếp đến mục đích đó. Cùng một tập dữ liệu có thể phù hợp với một bài toán nhưng không đáp ứng được yêu cầu của bài toán khác.

Phần này giới thiệu cách xác định yêu cầu nghiệp vụ (Business Requirements), ngữ cảnh dữ liệu (Data Context), cấu trúc dữ liệu (Schema), mức độ chi tiết của dữ liệu (Data Grain), các thành phần dữ liệu quan trọng (Critical Data Elements) và tiêu chuẩn chất lượng (Data Quality Standards). Chẳng hạn, mã đơn hàng chỉ cần duy nhất trong một bảng có grain là mỗi dòng đại diện cho một đơn hàng; trong bảng chi tiết đơn hàng, cùng một mã có thể xuất hiện hợp lệ nhiều lần.

Data Standards giúp thống nhất cách biểu diễn và sử dụng dữ liệu. Ví dụ, thời điểm đặt hàng được lưu theo UTC, doanh thu theo ngày được tính theo múi giờ nghiệp vụ đã thống nhất, và trạng thái đơn hàng chỉ nhận các mã như `pending`, `completed` hoặc `cancelled`. Những quy ước này là cơ sở để xây dựng các quy tắc kiểm tra phù hợp.

Metadata là thông tin mô tả dữ liệu, giúp chúng ta hiểu dữ liệu có ý nghĩa gì, đến từ đâu và do ai chịu trách nhiệm. Ví dụ, metadata của bảng đơn hàng có thể gồm ý nghĩa các trường, schema, grain, hệ thống nguồn và Data Owner. Đây là những thông tin cần thiết để xây dựng quy tắc đúng ngữ cảnh. Thông tin về lần chạy, thời điểm cập nhật và trạng thái xử lý sẽ được bổ sung khi triển khai ở các chương sau; chưa cần xây dựng hệ thống quản lý metadata riêng.

Dựa trên bài toán đã giới thiệu, chúng ta xác định những trường dữ liệu cần kiểm soát, kỳ vọng của người sử dụng, người cung cấp dữ liệu và người chịu trách nhiệm. Qua đó, người học tiếp cận khái niệm Data Contract ở mức tổng quan như một thỏa thuận về cấu trúc, ý nghĩa, chất lượng, mức dịch vụ và trách nhiệm giữa Data Producer và Data Consumer. Chưa cần triển khai một hệ thống quản lý contract riêng.

### 2.2. Data Quality Dimensions

Chất lượng dữ liệu có thể được nhìn nhận từ nhiều khía cạnh khác nhau. Một tập dữ liệu có thể đầy đủ nhưng không chính xác, hoặc chính xác nhưng không được cập nhật kịp thời.

Phần này tập trung vào sáu khía cạnh chất lượng phổ biến:

- **Accuracy:** Mức độ dữ liệu phản ánh đúng thực tế.
- **Completeness:** Mức độ đầy đủ của dữ liệu cần thiết.
- **Consistency:** Mức độ nhất quán giữa các giá trị, tập dữ liệu hoặc hệ thống.
- **Validity:** Mức độ tuân thủ các quy tắc, định dạng và ràng buộc.
- **Uniqueness:** Tính duy nhất của dữ liệu theo ngữ cảnh và grain nghiệp vụ.
- **Timeliness:** Mức độ kịp thời của dữ liệu so với nhu cầu sử dụng.

Với mỗi dimension, chúng ta sử dụng các ví dụ trực tiếp trên dữ liệu mẫu để hiểu đặc điểm, sự khác biệt và cách lựa chọn những khía cạnh phù hợp với yêu cầu nghiệp vụ. Đặc biệt, Validity không đồng nghĩa với Accuracy: một giá trị đúng định dạng vẫn có thể sai so với thực tế. Để đánh giá Accuracy, trong nhiều trường hợp cần có nguồn đối chiếu đáng tin cậy.

Không phải mọi dimension đều cần áp dụng cho tất cả các trường dữ liệu. Chúng ta sẽ lựa chọn những dimension thực sự liên quan đến mục đích sử dụng và mức độ quan trọng của dữ liệu.

### 2.3. Data Quality Measurement and Rules

Các dimensions giúp chúng ta xác định những khía cạnh cần quan tâm, nhưng chưa cho biết dữ liệu thực tế đang đạt chất lượng ở mức nào. Để có thể đánh giá, chúng ta cần chuyển những khía cạnh đó thành các phép đo và điều kiện kiểm tra cụ thể.

Phần này giới thiệu Data Quality Measures, Metrics, Rules, Targets và Thresholds. Measures biểu diễn những giá trị quan sát hoặc đo được; Metrics là các chỉ số dùng để đánh giá chất lượng; Rules xác định điều kiện dữ liệu cần đáp ứng; còn Targets và Thresholds xác định mức chất lượng mong muốn và giới hạn chấp nhận. Các khái niệm này liên kết với nhau và có thể được xây dựng, điều chỉnh qua nhiều lần đánh giá, không nhất thiết theo một thứ tự cứng nhắc.

Chúng ta sẽ sử dụng một ví dụ xuyên suốt để minh họa cách chuyển yêu cầu nghiệp vụ thành quy tắc và chỉ số có thể đo lường. Chẳng hạn, nếu 3 trong 5 đơn hàng có `customer_id` khác NULL, Completeness Rate là 3/5 × 100% = 60%. Nếu mức chấp nhận được giả định là từ 99% trở lên, tập dữ liệu không đạt yêu cầu. Với chỉ 5 bản ghi, mỗi bản ghi tương ứng 20 điểm phần trăm, nên ngưỡng 99% thực tế đòi hỏi cả 5 bản ghi đều đạt. Ngược lại, với 1.000 bản ghi được đánh giá theo cùng phương pháp, ngưỡng 99% cho phép tối đa 10 bản ghi không đạt. Đây chỉ là ví dụ minh họa phép tính, không phải ngưỡng được lựa chọn cho bài toán thực tế. Điều kiện kiểm tra từng bản ghi và ngưỡng đánh giá toàn bộ tập dữ liệu cần được phân biệt rõ ràng. Khi thiết lập ngưỡng, chúng ta cần xem xét mục đích sử dụng, mức độ quan trọng, tác động của lỗi và phạm vi dữ liệu được đánh giá.

Từ những kiến thức trên, chúng ta xây dựng Data Quality Specification dưới dạng một bảng đặc tả thống nhất. Mỗi quy tắc có mã định danh ổn định (Rule ID), dữ liệu và phạm vi áp dụng, dimension, điều kiện kiểm tra, phương pháp đo lường và ngưỡng chấp nhận. Có thể bổ sung mức độ quan trọng hoặc người chịu trách nhiệm khi bài toán cần. Chưa cần viết code hay thiết kế cơ chế quản lý phiên bản riêng cho từng quy tắc.

Specification là nội dung mô tả yêu cầu và quy tắc; Rule Repository là nơi tập hợp các định nghĩa quy tắc để có thể sử dụng lại. Sang chương 3, chúng ta biểu diễn các định nghĩa cần thực thi dưới một dạng thống nhất, giữ nguyên Rule ID và ý nghĩa của quy tắc. Từ đó, quá trình đánh giá và kiểm tra trong pipeline cùng sử dụng các định nghĩa này, tránh duy trì hai bộ quy tắc thực thi độc lập. Việc quản lý phiên bản riêng cho từng quy tắc hoặc tự động tạo tài liệu từ cấu hình là nội dung mở rộng, không phải yêu cầu của project nhập môn.

Ngoài ra, Data Quality Score được giới thiệu như một phương pháp tổng hợp kết quả khi phù hợp. Cần giữ lại kết quả của từng quy tắc, vì một điểm tổng hợp cao có thể che khuất lỗi nghiêm trọng ở một tiêu chí quan trọng. Các phương pháp tính điểm có trọng số hoặc tổng hợp nâng cao không phải nội dung bắt buộc của phiên bản đầu tiên.

**Kết quả đạt được:** Hoàn thành Data Quality Specification với các quy tắc có Rule ID, phương pháp đo và ngưỡng chấp nhận rõ ràng. Người học đã thực hành xác định tiêu chí và tính toán trên dữ liệu mẫu, nhưng chưa cần triển khai code.

## 3. Data Quality Assessment and Improvement

Sau khi xác định được dữ liệu cần đáp ứng những tiêu chí nào, chúng ta bắt đầu khảo sát và đánh giá chất lượng thực tế. Đây là chương đầu tiên triển khai code cho hệ thống. Những phép đo và quy tắc ở chương trước sẽ được chuyển thành các chức năng có thể thực thi, từ đó giúp chúng ta phát hiện, phân tích và khắc phục vấn đề.

### 3.1. Data Profiling

Trước khi có thể đánh giá hoặc cải thiện dữ liệu, chúng ta cần hiểu rõ những đặc điểm của dữ liệu đang có. Data Profiling giúp khám phá cấu trúc, nội dung và các mối quan hệ trong dữ liệu (Structure Discovery, Content Discovery và Relationship Discovery).

Chúng ta sẽ triển khai các phép khảo sát cần thiết trên dataset, chẳng hạn kiểm tra schema, số lượng bản ghi, kiểu dữ liệu, số giá trị thiếu, số giá trị phân biệt, số bản ghi trùng lặp và các thống kê cơ bản. Phân tích phân phối, mẫu giá trị hoặc mối quan hệ giữa các bảng được bổ sung nếu có ý nghĩa với bài toán. Những hàm tính toán phù hợp có thể được tái sử dụng trong assessment. Không cần xây dựng một Data Profiling Framework tổng quát hoặc cơ chế tự động đề xuất quy tắc.

Kết quả profiling cung cấp metadata về đặc điểm dữ liệu, giúp phát hiện những vấn đề tiềm ẩn và kiểm chứng các giả định đã đưa ra ở chương 2. Khi phát hiện một đặc điểm chưa được tính đến, chúng ta có thể quay lại bổ sung hoặc điều chỉnh đặc tả chất lượng.

### 3.2. Data Quality Assessment

Nếu Data Profiling giúp chúng ta hiểu dữ liệu đang có những đặc điểm gì, thì Data Quality Assessment tập trung vào câu hỏi những đặc điểm đó có đáp ứng yêu cầu sử dụng hay không. Đây là cách phân chia nội dung phục vụ việc học; trong thực tế, profiling và assessment có thể giao thoa và chia sẻ cùng các phép tính.

Chúng ta chuyển các quy tắc trong bản đặc tả ở chương 2 thành những định nghĩa có thể thực thi, chẳng hạn một cấu hình đơn giản hoặc một tập hợp hàm kiểm tra có tham số. Đây là nơi tập hợp quy tắc dùng chung (Rule Repository) ở mức tối thiểu, không phải một hệ thống quản lý rule riêng. Khi chuyển đổi, đối chiếu Rule ID, điều kiện kiểm tra, phương pháp đo, ngưỡng và phạm vi áp dụng với bản đặc tả. Chương 3 và chương 4 sẽ dùng chung các định nghĩa thực thi này.

Kết quả profiling và assessment có thể cho thấy một số quy tắc cần được hiệu chỉnh. Khi đó, chúng ta xem xét lý do, thống nhất với người chịu trách nhiệm khi cần, cập nhật định nghĩa dùng chung và ghi nhận tiêu chí thực tế đã sử dụng trong mỗi lần kiểm tra. Bản đặc tả chỉ cần được cập nhật khi yêu cầu thay đổi; không cần xây cơ chế đồng bộ tài liệu hoặc quản lý lịch sử phiên bản riêng cho từng rule.

Từ các định nghĩa dùng chung, chúng ta xây dựng logic tính metrics và đánh giá quy tắc (Rule Evaluation) để so sánh kết quả thực tế với tiêu chí chấp nhận. Những kết quả profiling phù hợp sẽ được tái sử dụng; đối với quy tắc cần thêm dữ liệu, truy vấn liên bảng hoặc nguồn đối chiếu, chúng ta thực hiện phép kiểm tra bổ sung khi cần. Các hàm kiểm tra được tổ chức đủ rõ ràng để có thể gọi lại khi đánh giá sau remediation và khi chạy pipeline.

Kết quả đánh giá ban đầu được lưu thành Data Quality Baseline để làm cơ sở so sánh sau khi khắc phục. Chúng ta bắt đầu với một cấu trúc kết quả đơn giản: dataset và phạm vi dữ liệu được đánh giá, mã lần đánh giá, thời điểm, Rule ID, metric thực tế, ngưỡng hoặc điều kiện đã sử dụng và trạng thái kết quả. Logic kiểm tra đã dùng cần được ghi lại hoặc tham chiếu đến một bản định nghĩa có thể truy xuất lại; chỉ lưu Rule ID trỏ đến cấu hình hiện tại là chưa đủ nếu quy tắc thay đổi. Một file kết quả hoặc bảng dữ liệu đơn giản là đủ để lưu baseline và tái sử dụng ở chương 4; không cần cơ chế audit hay quản lý phiên bản dataset chuyên biệt.

Thông qua việc đánh giá, chúng ta xác định khoảng cách giữa chất lượng hiện tại và chất lượng mong muốn (Quality Gap). Nếu một quy tắc hoặc ngưỡng không phù hợp với mục đích sử dụng, cần xem xét và cập nhật có căn cứ, thay vì hạ tiêu chuẩn chỉ để dữ liệu vượt qua kiểm tra.

### 3.3. Data Quality Issues and Root Cause Analysis

Khi phát hiện dữ liệu không đáp ứng yêu cầu chất lượng, việc biết bản ghi hoặc quy tắc nào bị lỗi mới chỉ là bước đầu tiên. Chúng ta cần hiểu những vấn đề đó ảnh hưởng đến hệ thống như thế nào và tại sao chúng lại xuất hiện.

Phần này giới thiệu các vấn đề chất lượng thường gặp, cách đánh giá tác động nghiệp vụ, mức độ nghiêm trọng và xác định mức độ ưu tiên xử lý. Root Cause Analysis giúp phân biệt biểu hiện của lỗi với nguyên nhân thực sự tạo ra lỗi. Ví dụ, các bản ghi đơn hàng trùng lặp có thể bắt nguồn từ quá trình nhập liệu, cơ chế ghi lại dữ liệu hoặc logic xử lý trong pipeline.

Để tìm nguyên nhân, chúng ta sẽ giới thiệu Data Lineage ở mức cơ bản, sử dụng thông tin về nguồn dữ liệu, các bước biến đổi và những bảng liên quan để truy vết vấn đề. Kết quả phân tích được ghi nhận cùng với bằng chứng, phạm vi ảnh hưởng và phương án xử lý đề xuất. Việc triển khai lineage chi tiết hoặc một nền tảng quản lý metadata hoàn chỉnh không thuộc phạm vi bắt buộc.

### 3.4. Data Cleansing and Remediation

Sau khi xác định được vấn đề và nguyên nhân, chúng ta sẽ tìm hiểu các phương pháp cải thiện chất lượng dữ liệu, chẳng hạn như xử lý giá trị thiếu, loại bỏ dữ liệu trùng lặp, chuẩn hóa định dạng và xử lý các giá trị không hợp lệ hoặc bất thường.

Tuy nhiên, làm sạch dữ liệu (Data Cleansing) chỉ là một phần của quá trình khắc phục (Remediation). Trong nhiều trường hợp, cần điều chỉnh cả hệ thống nguồn, logic xử lý hoặc quy trình nghiệp vụ nhằm ngăn vấn đề tái diễn. Không phải mọi dữ liệu lỗi đều có thể hoặc nên được tự động sửa chữa; chúng ta có thể đối chiếu với nguồn đáng tin cậy, giữ lại dữ liệu kèm cảnh báo hoặc cách ly để xử lý sau. Không điền giá trị giả chỉ để cải thiện một chỉ số chất lượng.

Chúng ta triển khai những biện pháp khắc phục phù hợp với bài toán, sau đó tái sử dụng các phép kiểm tra ở mục 3.2 để đánh giá lại (Reassessment). Kết quả trước và sau được lưu theo cùng cấu trúc, sử dụng tiêu chí và phương pháp đo tương thích. Nếu phạm vi dữ liệu hoặc tiêu chí thay đổi, cần ghi nhận sự khác biệt để không diễn giải sai mức độ cải thiện.

**Kết quả đạt được:** Có các phép profiling cần thiết, định nghĩa quy tắc dùng chung, logic tính metric và đánh giá rule, baseline đã lưu, kết quả phân tích nguyên nhân và dữ liệu sau remediation cùng kết quả đánh giá lại. Đây là nền tảng kỹ thuật để tự động hóa ở chương 4.

## 4. Data Quality Assurance in Data Pipelines

Việc cải thiện chất lượng của một tập dữ liệu tại một thời điểm chưa đảm bảo rằng những vấn đề tương tự sẽ không xuất hiện trong tương lai. Khi dữ liệu mới liên tục được đưa vào hệ thống, chúng ta cần xây dựng các cơ chế kiểm tra và kiểm soát chất lượng có thể thực thi tự động.

Phần mở đầu giới thiệu Data Quality Assurance và Data Quality Control. Assurance hướng đến việc xây dựng các quy trình và cơ chế nhằm đảm bảo chất lượng một cách có hệ thống, còn Control tập trung vào việc kiểm tra dữ liệu thực tế và phản hồi khi phát hiện dữ liệu không đáp ứng yêu cầu. Hai hoạt động bổ trợ cho nhau trong quá trình phòng ngừa, phát hiện và kiểm soát lỗi.

Thay vì xây dựng một bộ kiểm tra mới, chương này sẽ mở rộng logic thực thi đã có ở chương 3, đưa nó vào Data Pipeline và hoàn thiện các thành phần phục vụ vận hành tự động.

### 4.1. Data Validation and Testing

Để những phép kiểm tra đã xây dựng có thể chạy ổn định và được tái sử dụng trong nhiều lần xử lý dữ liệu, chúng ta cần tổ chức chúng thành một cơ chế thực thi nhất quán.

Phần này giới thiệu Data Validation, Data Quality Testing và các kỹ thuật kiểm tra phổ biến như schema, kiểu dữ liệu, giá trị thiếu, tính duy nhất, phạm vi giá trị, tính toàn vẹn tham chiếu và logic nghiệp vụ. Đồng thời, chúng ta phân biệt Data Quality Testing, tức kiểm tra chất lượng của dữ liệu thực tế, với việc kiểm thử logic biến đổi và các thành phần của Data Pipeline (Transformation Testing và Pipeline Testing).

Dựa trên các hàm tính metric và Rule Evaluation ở chương 3, chúng ta tổ chức chúng thành một cơ chế kiểm tra thống nhất (Data Quality Engine): nhận dữ liệu và định nghĩa quy tắc, thực thi phép kiểm tra và trả về kết quả. Engine có thể chỉ là một module nhỏ hoặc sử dụng chức năng của công cụ phù hợp; không cần xây dựng framework tổng quát, parser hay hệ thống plugin. Chúng ta kiểm thử các phép kiểm tra quan trọng bằng dữ liệu hợp lệ, dữ liệu lỗi và trường hợp biên để xác nhận logic hoạt động đúng. Công nghệ cụ thể sẽ được chọn theo bài toán.

Quality Results Store là nơi lưu kết quả đã được sử dụng từ chương 3, nay được tích hợp để ghi nhận tự động qua nhiều lần chạy. Chúng ta giữ cùng cấu trúc kết quả và chỉ bổ sung metadata thực thi thực sự cần thiết. Kết quả phải cho biết quy tắc và tiêu chí thực tế đã áp dụng, giá trị đo được, thời điểm và lần chạy liên quan. Cần phân biệt dữ liệu đạt (PASS), không đạt (FAIL), phép kiểm tra bị lỗi thực thi (ERROR) và trường hợp không thể đánh giá khi có phát sinh. Một phép kiểm tra không chạy thành công không được xem là bằng chứng dữ liệu đạt chất lượng. Không cần xây một cơ sở dữ liệu chuyên biệt chỉ để lưu kết quả.

Ở mức mở rộng, chúng ta có thể minh họa cách chuyển những yêu cầu về schema và chất lượng trong Data Contract thành các phép kiểm tra tự động.

### 4.2. Data Quality Pipeline Integration

Dữ liệu có thể gặp vấn đề tại bất kỳ giai đoạn nào trong quá trình thu thập, truyền tải, biến đổi, lưu trữ và cung cấp cho người dùng. Vì vậy, việc chỉ kiểm tra chất lượng ở đầu ra cuối cùng có thể khiến các vấn đề được phát hiện quá muộn.

Phần này tập trung vào cách xác định vị trí, phạm vi và loại kiểm tra phù hợp tại từng giai đoạn của Data Pipeline, từ Source, Ingestion, Transformation, Storage cho đến Serving. Chúng ta sẽ tìm hiểu sự khác biệt giữa kiểm tra dữ liệu đầu vào, kiểm tra dữ liệu sau biến đổi và kiểm tra trước khi dữ liệu được cung cấp cho downstream.

Chúng ta xây dựng một luồng xử lý dữ liệu đơn giản, tái sử dụng những chức năng remediation phù hợp và gọi cùng các phép kiểm tra tại những vị trí có ý nghĩa. Mỗi lần chạy pipeline tự động thực hiện kiểm tra và lưu kết quả. Có thể bắt đầu với một script hoặc workflow đơn giản; lập lịch, orchestration chuyên sâu, CDC, streaming hoặc hạ tầng phân tán chỉ được bổ sung nếu bài toán yêu cầu.

Shift-left Data Quality được giới thiệu như cách phát hiện và phòng ngừa vấn đề sớm hơn trong vòng đời dữ liệu. Với MVP, ưu tiên kiểm tra đầu vào nếu cần và một điểm kiểm soát trước khi công bố dữ liệu. Không nhất thiết kiểm tra tại mọi giai đoạn hoặc áp dụng một kiến trúc lưu trữ phức tạp.

### 4.3. Quality Gates and Failure Handling

Việc phát hiện dữ liệu không đạt chất lượng mới chỉ giải quyết được một phần vấn đề. Hệ thống còn cần quyết định dữ liệu có được tiếp tục xử lý hoặc cung cấp cho người dùng hay không.

Phần này giới thiệu Quality Gates, tức cơ chế ra quyết định dựa trên kết quả kiểm tra và chính sách chất lượng. Chúng ta sẽ xác định những quy tắc nào cần chặn luồng xử lý khi thất bại, những quy tắc nào chỉ cần cảnh báo và trường hợp nào cần được xử lý riêng. Mức độ quan trọng và tác động nghiệp vụ của quy tắc là cơ sở để lựa chọn hành động phù hợp.

Các phương án phản hồi có thể bao gồm Warning, Rejection, Quarantine, dừng pipeline và Reprocessing. Trong phiên bản đầu tiên, chúng ta chỉ cần triển khai quyết định cho phép tiếp tục hoặc chặn dữ liệu không đạt tiêu chí bắt buộc; cảnh báo và cách ly được bổ sung nếu phù hợp với bài toán. Việc xử lý lại tự động là nội dung mở rộng. Nếu phép kiểm tra bắt buộc bị lỗi thực thi hoặc không thể đánh giá, không cho công bố dữ liệu chưa được xác minh; cần ghi nhận nguyên nhân riêng với lỗi chất lượng dữ liệu.

Quality Gate sử dụng kết quả từ Data Quality Engine để quyết định hành động; bản thân engine không cần chứa toàn bộ logic điều khiển pipeline. Kết quả kiểm tra và hành động xử lý được ghi nhận để phục vụ việc theo dõi ở chương sau.

Write-Audit-Publish (WAP) được giới thiệu như một mẫu thiết kế mở rộng, trong đó dữ liệu được ghi vào một vùng ứng viên, kiểm tra trước khi công bố. WAP là một cách tổ chức quá trình công bố dữ liệu, không phải bước bắt buộc của mọi Quality Gate.

**Kết quả đạt được:** Một pipeline đơn giản sử dụng lại các phép kiểm tra ở chương 3, tự động lưu kết quả và có Quality Gate để kiểm soát việc công bố dữ liệu. Không cần xây một Data Quality Platform tổng quát.

## 5. Data Quality Monitoring and Governance

Khi Data Pipeline đã được tích hợp các cơ chế kiểm soát chất lượng, chúng ta vẫn cần theo dõi dữ liệu trong quá trình vận hành. Dữ liệu, hệ thống nguồn và nhu cầu nghiệp vụ đều có thể thay đổi theo thời gian, khiến những tiêu chí từng phù hợp trở nên không còn đầy đủ.

Vì vậy, chất lượng dữ liệu cần được quản lý như một quá trình liên tục. Chương này sử dụng những kết quả đã được lưu ở các chương trước để theo dõi chất lượng, cung cấp thông tin cho người dùng, tổ chức xử lý sự cố và cải tiến hệ thống. Những yêu cầu về quản trị đã được xác định từ đầu sẽ được hệ thống hóa tại đây.

### 5.1. Data Quality Monitoring, Reporting and Alerting

Một lần kiểm tra chỉ cung cấp thông tin về chất lượng dữ liệu tại một thời điểm. Để biết chất lượng đang được duy trì hay suy giảm, chúng ta cần theo dõi kết quả qua nhiều lần chạy và biến những kết quả đó thành thông tin có thể sử dụng.

Quá trình này bao gồm ba nhóm hoạt động liên kết với nhau:

- **Monitoring:** Sử dụng lịch sử trong Quality Results Store để theo dõi các metrics và trạng thái kiểm tra qua nhiều lần chạy. Nếu cần đo thêm, tái sử dụng các phép kiểm tra hiện có. Khi so sánh, cần chú ý phạm vi dữ liệu, phương pháp đo và tiêu chí thực tế đã áp dụng. Ví dụ, tỷ lệ đạt không đổi nhưng trạng thái chuyển từ đạt sang không đạt do ngưỡng tăng từ 99% lên 100% không đồng nghĩa với chất lượng dữ liệu suy giảm.
- **Reporting:** Giới thiệu Reports, Scorecards và Dashboards như các cách trình bày thông tin chất lượng. Trong project, một dashboard hoặc báo cáo trực quan đơn giản thể hiện kết quả hiện tại, xu hướng và những quy tắc không đạt là đủ; không cần xây nhiều công cụ báo cáo độc lập.
- **Alerting:** Minh họa cảnh báo khi một tiêu chí không đạt hoặc phép kiểm tra bắt buộc gặp lỗi. Có thể ghi thông báo vào log hoặc sử dụng một kênh thông báo đơn giản. Cảnh báo cần chỉ rõ dataset, quy tắc và kết quả liên quan; không cần xây notification service hay hệ thống phân cấp cảnh báo.

Chúng ta sử dụng thông tin về nguồn dữ liệu, tiêu chí kiểm tra, lần chạy pipeline và các bước xử lý liên quan đã được ghi nhận ở các chương trước để hỗ trợ truy vết vấn đề. Data Observability được giới thiệu ở mức tổng quan, không cần triển khai một nền tảng quan sát dữ liệu riêng.

Anomaly Detection có thể được minh họa bằng những thay đổi bất thường về volume, freshness hoặc phân phối dữ liệu. Các phương pháp thống kê, Machine Learning và triển khai observability chuyên sâu là nội dung mở rộng, không bắt buộc đối với hệ thống ban đầu.

### 5.2. Data Quality Governance and Issue Management

Việc phát hiện một vấn đề chất lượng không đảm bảo rằng vấn đề đó sẽ được giải quyết. Hệ thống còn cần xác định ai chịu trách nhiệm, xử lý như thế nào và khi nào có thể xác nhận rằng vấn đề đã được khắc phục.

Phần này hệ thống hóa những nội dung quản trị đã được giới thiệu từ chương 2, bao gồm Data Quality Policies, Standards, Ownership, Stewardship và Accountability. Chúng ta làm rõ vai trò của Data Owner, Data Steward, Data Producer, Data Engineer và Data Consumer, cũng như trách nhiệm duy trì và quản lý thay đổi các kỳ vọng đã thống nhất trong Data Contract.

Dựa trên những vấn đề và cảnh báo từ hệ thống, chúng ta minh họa quy trình Data Quality Issue Management: ghi nhận vấn đề, đánh giá tác động, xác định người chịu trách nhiệm, đề xuất hành động và xác nhận kết quả khắc phục. Quy trình này tái sử dụng Root Cause Analysis và Remediation đã học ở chương 3.

Một bảng theo dõi đơn giản gồm vấn đề, người phụ trách, hành động và trạng thái là đủ để thực hành. Không cần xây dựng một ứng dụng quản lý sự cố hoặc quản trị dữ liệu độc lập.

### 5.3. Continuous Data Quality Improvement

Khi hệ thống và nhu cầu sử dụng thay đổi, chúng ta cần thường xuyên xem xét lại hiệu quả của các tiêu chí và cơ chế kiểm soát đang được áp dụng. Mục tiêu không chỉ là khắc phục những lỗi đã phát hiện mà còn giảm khả năng chúng tái diễn.

Phần này giới thiệu Data Quality Action Plan và cách cải tiến dựa trên kết quả thực tế. Chúng ta minh họa một vòng lặp hoàn chỉnh: phát hiện một vấn đề lặp lại qua lịch sử kiểm tra, phân tích nguyên nhân, sửa logic xử lý hoặc điều chỉnh quy tắc khi có căn cứ, chạy lại pipeline và theo dõi hiệu quả. Ví dụ, nếu lỗi trùng lặp liên tục xuất hiện, thay vì chỉ loại bỏ bản ghi trùng ở downstream, chúng ta tìm và sửa nguyên nhân ở bước ingestion. Nếu tiêu chí thay đổi, ghi nhận lý do và định nghĩa đã sử dụng; không ghi đè kết quả cũ. Quản lý phiên bản từng rule, đồng bộ tài liệu tự động và tự động điều chỉnh ngưỡng không phải yêu cầu của MVP.

Qua đó, toàn bộ kiến trúc hình thành một vòng lặp cải tiến: xác định yêu cầu, đánh giá, khắc phục, kiểm tra tự động, theo dõi và điều chỉnh. Data Quality Maturity được giới thiệu như một chủ đề mở rộng để đánh giá mức độ trưởng thành của hoạt động quản lý chất lượng dữ liệu trong tổ chức.

**Kết quả đạt được:** Có lịch sử kết quả qua nhiều lần chạy, một dashboard hoặc báo cáo đơn giản, cảnh báo cơ bản, bảng theo dõi vấn đề và một ví dụ cải tiến chất lượng từ phát hiện đến đánh giá lại.

---

## Mục lục tổng hợp

1. Introduction
2. Data Quality Requirements and Specification
   - 2.1. Data Quality Requirements and Standards
   - 2.2. Data Quality Dimensions
   - 2.3. Data Quality Measurement and Rules
3. Data Quality Assessment and Improvement
   - 3.1. Data Profiling
   - 3.2. Data Quality Assessment
   - 3.3. Data Quality Issues and Root Cause Analysis
   - 3.4. Data Cleansing and Remediation
4. Data Quality Assurance in Data Pipelines
   - 4.1. Data Validation and Testing
   - 4.2. Data Quality Pipeline Integration
   - 4.3. Quality Gates and Failure Handling
5. Data Quality Monitoring and Governance
   - 5.1. Data Quality Monitoring, Reporting and Alerting
   - 5.2. Data Quality Governance and Issue Management
   - 5.3. Continuous Data Quality Improvement

## Định hướng triển khai tutorial

Tutorial gồm 5 chương và 13 mục con, trong đó mỗi chương có một mục tiêu rõ ràng và tạo ra đầu ra có thể sử dụng ở các chương tiếp theo.

| Chapter | Architecture Components / Deliverables | Expected Outcome |
| --- | --- | --- |
| 01. Introduction | Problem Statement, Sample Dataset, Overview Architecture | Hiểu bài toán, dữ liệu và hệ thống cần xây dựng. |
| 02. Requirements and Specification | Data Quality Specification | Xác định yêu cầu, quy tắc, phương pháp đo và ngưỡng chất lượng; quản lý bản đặc tả ban đầu, chưa cần code. |
| 03. Assessment & Improvement | Basic Profiling, Shared Rules and Checks, Baseline, Remediation | Thực hiện đánh giá, lưu kết quả ban đầu, khắc phục và đo lại bằng cùng logic kiểm tra. |
| 04. Assurance in Pipelines | Shared Quality Checks / Engine, Results Storage, Pipeline Integration, Quality Gate | Tự động hóa các phép kiểm tra đã có, lưu kết quả và cho phép hoặc chặn công bố dữ liệu. |
| 05. Monitoring & Governance | Results History, Basic Dashboard / Report, Alerts, Issue Log, Improvement Example | Theo dõi qua nhiều lần chạy, minh họa trách nhiệm xử lý và thực hiện một vòng cải tiến. |

### Tính kế thừa giữa các chương

Để giữ đúng định hướng vừa học vừa xây dựng một hệ thống, các thành phần cần phát triển dần thay vì tạo thành những bài thực hành độc lập.

| Thành phần | Quá trình phát triển |
| --- | --- |
| Data Quality Specification & Rule Repository | Chương 2 lập đặc tả với Rule ID; chương 3 chuyển thành định nghĩa thực thi dùng chung; chương 4 tái sử dụng cùng quy tắc; chương 5 cập nhật khi có căn cứ. Không cần hệ thống quản lý rule hoặc đồng bộ tài liệu riêng. |
| Data Quality Engine | Chương 3 xây dựng các phép đo và logic đánh giá có thể tái sử dụng; chương 4 tổ chức thành một cơ chế thực thi đơn giản và tích hợp vào pipeline; chương 5 dùng kết quả để theo dõi. |
| Quality Results Store | Chương 3 lưu baseline và kết quả trước, sau remediation với Rule ID, tiêu chí thực tế và thông tin lần đánh giá; chương 4 tự động lưu cùng định dạng; chương 5 dùng lịch sử để theo dõi, báo cáo và cảnh báo. |
| Metadata & Lineage | Chương 2 xác định tiêu chuẩn, ngữ cảnh, schema, nguồn và ownership; chương 3 thu thập đặc điểm và truy vết dữ liệu; chương 4 bổ sung metadata thực thi; chương 5 sử dụng để chẩn đoán và quản lý sự cố. |
| Governance & Improvement | Chương 2 xác định kỳ vọng và trách nhiệm; chương 3 phân tích và khắc phục vấn đề; chương 4 thực thi chính sách kiểm soát; chương 5 hệ thống hóa trách nhiệm, issue management và cải tiến. |

### Cách tổ chức nội dung

Khi triển khai nội dung chi tiết, mỗi mục sẽ được dẫn dắt theo một mạch thống nhất:

1. **Motivation:** Đặt ra vấn đề mà hệ thống đang gặp phải.
2. **Concept:** Giới thiệu kiến thức cần thiết để giải quyết vấn đề.
3. **Architecture:** Liên hệ kiến thức với các thành phần trong kiến trúc tổng thể.
4. **Implementation:** Áp dụng kiến thức để thiết kế hoặc xây dựng thành phần tương ứng khi cần thiết.
5. **Result:** Giải thích kết quả, xác định đầu ra và kết nối với những nội dung tiếp theo.

Đây là nguyên tắc tổ chức nội dung, không phải các tiêu đề bắt buộc trong từng mục. Những kiến thức mang tính tổng quan không nhất thiết phải có code hoặc một thành phần kỹ thuật riêng. Chương 2 sử dụng ví dụ, phép tính và bản đặc tả; code bắt đầu từ chương 3. Phần thực hành được lồng ghép trực tiếp vào quá trình học, không tạo thêm các mục Hands-on riêng.

Bốn nguyên tắc xuyên suốt tutorial là **Learn by Building** (học thông qua xây dựng hệ thống), **Build Once, Reuse and Extend** (xây dựng một lần, tái sử dụng và mở rộng), **Progressive Complexity** (bắt đầu đơn giản, chỉ bổ sung độ phức tạp khi cần thiết) và **Teach the Concept, Implement the Minimum, Extend When Necessary** (giải thích đầy đủ khái niệm, triển khai tối thiểu và mở rộng khi bài toán yêu cầu).

### Phạm vi triển khai phiên bản đầu tiên (MVP)

Tutorial tập trung vào Data Quality Engineering, không phải xây dựng một Enterprise Data Quality Platform. Overview Architecture mô tả các nhóm chức năng logic; nhiều chức năng có thể dùng chung một module, một file hoặc một bảng dữ liệu. Không nhất thiết mỗi khái niệm phải tương ứng với một service.

| Phạm vi | Nội dung |
| --- | --- |
| Core Implementation | Bản đặc tả, các phép profiling cần thiết, phép đo và kiểm tra dùng chung, baseline, remediation, pipeline tự động kiểm tra, Quality Gate, lưu lịch sử và theo dõi cơ bản. |
| Supporting Concepts | Framework, Standards, Metadata, Lineage, Data Contracts, Ownership, Governance, Issue Management và Continuous Improvement. Giải thích thông qua bài toán và minh họa bằng tài liệu, bảng theo dõi hoặc quy trình đơn giản, không cần hệ thống riêng. |
| Advanced Extensions | Các kỹ thuật, công cụ và cơ chế quản lý nâng cao được giới thiệu đúng ngữ cảnh; chỉ triển khai thêm khi cần. |

| Chapter | Giới hạn triển khai |
| --- | --- |
| 01 | Giới thiệu bài toán, dataset và kiến trúc; không xây hạ tầng phức tạp. |
| 02 | Ví dụ, phép tính và bản đặc tả; chưa cần code. |
| 03 | Khảo sát và đánh giá dataset cụ thể; lưu baseline và đánh giá lại bằng cùng phép kiểm tra. |
| 04 | Pipeline đơn giản, kiểm tra tự động, lưu kết quả, cho phép hoặc chặn công bố. |
| 05 | Một báo cáo hoặc dashboard, cảnh báo cơ bản, bảng theo dõi vấn đề và ví dụ cải tiến. |

### Phạm vi kiến thức mở rộng

Những chủ đề sau được giữ trong outline ở vị trí phù hợp, nhưng không bắt buộc triển khai chuyên sâu trong phiên bản đầu tiên của project.

| Chủ đề | Vị trí |
| --- | --- |
| Rule Versioning, Documentation Generation | 2.3, 3.2 và 5.3 |
| Advanced Profiling, Automated Rule Discovery | 3.1. Data Profiling |
| Advanced Data Quality Scoring | 2.3. Data Quality Measurement and Rules |
| Detailed / Column-level Data Lineage | 3.3 và 5.1 |
| Data Contract Implementation | 4.1. Data Validation and Testing |
| Advanced Shift-left Data Quality | 4.2. Data Quality Pipeline Integration |
| Advanced Orchestration, Streaming / CDC Integration | 4.2. Data Quality Pipeline Integration (nếu bài toán yêu cầu) |
| Automated Reprocessing, Advanced Quarantine | 4.3. Quality Gates and Failure Handling |
| Write-Audit-Publish (WAP) | 4.3. Quality Gates and Failure Handling |
| Statistical / ML-based Anomaly Detection và Data Observability | 5.1. Data Quality Monitoring, Reporting and Alerting |
| Data Quality Maturity | 5.3. Continuous Data Quality Improvement |

**Lưu ý về phạm vi:** Kiến trúc hiện tại là Logical Architecture đề xuất, chưa cố định dataset, công nghệ, nền tảng triển khai hoặc cơ chế orchestration. Các thành phần là những nhóm chức năng, không nhất thiết là các service độc lập. Việc lựa chọn định dạng cấu hình và lưu trữ kết quả cụ thể sẽ được thực hiện khi thiết kế project. Thứ tự trình bày phục vụ mục đích học tập, trong khi các hoạt động Data Quality thực tế có thể diễn ra đồng thời và lặp lại.

Khi hoàn thành tutorial, người học hướng đến việc xây dựng được một hệ thống Data Quality Engineering có khả năng thực thi các quy tắc trên dữ liệu mẫu, đánh giá và cải thiện chất lượng, kiểm soát dữ liệu trong pipeline, lưu kết quả qua nhiều lần chạy và hỗ trợ quá trình vận hành, cải tiến liên tục.
