# 1. Introduction

Trong Data Engineering, một Data Pipeline có thể thực thi thành công nhưng dữ liệu đầu ra vẫn bị thiếu, trùng lặp, sai lệch hoặc không được cập nhật kịp thời. Những vấn đề này có thể ảnh hưởng đến kết quả phân tích và các quyết định dựa trên dữ liệu, song mức độ ảnh hưởng còn tùy thuộc vào yêu cầu của từng bài toán. Khi đánh giá **Data Quality** (chất lượng dữ liệu), điều quan trọng là mức độ phù hợp của dữ liệu với mục đích sử dụng (*Fitness for Purpose*).

Để đáp ứng các yêu cầu về chất lượng, chúng ta cần đưa việc đánh giá, kiểm soát và cải thiện dữ liệu vào quá trình thiết kế và vận hành hệ thống. Đây là cách tiếp cận của **Data Quality Engineering**, bắt đầu từ việc cụ thể hóa các yêu cầu chất lượng thành những tiêu chí có thể đo lường và kiểm tra. Các phép kiểm tra phù hợp được tích hợp tại những điểm kiểm soát trong Data Pipeline, với kết quả được lưu lại để theo dõi chất lượng qua các lần chạy.

*[Overview Diagram]*

Thông qua kết quả kiểm tra, chúng ta có thể xác định những vấn đề cần được khắc phục và tìm hiểu nguyên nhân khiến dữ liệu không đáp ứng yêu cầu. Thay vì chỉ sửa những sai sót hiện có, việc cải thiện chất lượng còn hướng đến ngăn ngừa các vấn đề tương tự tái diễn, đồng thời đánh giá lại dữ liệu để xác nhận những biện pháp đã áp dụng mang lại kết quả mong muốn.