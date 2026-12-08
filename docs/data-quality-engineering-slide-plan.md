# Kế hoạch slide duyệt tutorial Data Quality Engineering

## Mục đích

Buổi trình bày dài 30 phút nhằm xin góp ý cho **nội dung sẽ viết trong tutorial**, trước khi bắt đầu viết chi tiết. Người nghe đã có nền tảng Data Engineering. Slide cần cho thấy người học sẽ hiểu và xây dựng được gì qua năm chương, các đầu ra kế thừa nhau ra sao, và những quyết định nào cần mentor góp ý.

Tutorial hướng tới một pipeline Data Quality chạy từ đầu đến cuối trên dữ liệu Air Quality. Stack GX Core, PostgreSQL, DuckDB, dbt và Elementary đã được chọn; chi tiết orchestration được quyết định khi triển khai.

## Tài liệu nguồn

- `docs/data-quality-engineering-outline.md`: nguồn chính cho cấu trúc năm chương, kiến thức, đầu ra và phạm vi MVP.
- `docs/data.md`: giới thiệu dataset thực hành. Chỉ dùng những điều tài liệu này xác nhận.
- `docs/data-quality-architecture.md`: kiến trúc triển khai và vai trò của stack đã chọn.
- `docs/overview.png`: hình logical architecture hiện có.

Nội dung hiển thị trên slide viết hoàn toàn bằng tiếng Anh. File kế hoạch này viết bằng tiếng Việt để thuận tiện rà soát.

## Ranh giới nội dung

Chương 1 giới thiệu dataset ở mức nguồn, cấu trúc và những thông tin còn cần làm rõ. Không kết luận dữ liệu đạt hay không đạt chất lượng tại đây. Những số liệu quan sát được từ dữ liệu nguồn, nếu dùng, phải được gọi đúng là mô tả dữ liệu hoặc kết quả xử lý hiện có; chúng không tự tạo ra rule, threshold hay chính sách khắc phục.

Chương 2 dạy khái niệm và cách thiết kế yêu cầu ở mức tổng quát. Ví dụ tính toán phải được ghi là minh họa, không gán thành tiêu chí đã chốt cho dataset thực hành. Chương này tạo Data Quality Specification; code bắt đầu từ Chương 3.

Chương 3 áp dụng specification để profiling, assessment bằng GX, tìm nguyên nhân, khắc phục và đánh giá lại. Chương 4 dùng lại check GX ở đầu vào, bổ sung test dbt cho model sau biến đổi, lưu kết quả và thực hiện Quality Gate. Chương 5 dùng vài lần chạy có dữ liệu thay đổi để xem lịch sử kết quả và minh họa cảnh báo cơ bản; anomaly detection là phần mở rộng.

Logical architecture mô tả chức năng, không mặc định mỗi khối là một service riêng. Architecture triển khai đã chọn GX Core, PostgreSQL, DuckDB, dbt và Elementary; mentor góp ý về nội dung và phạm vi tutorial.

## Storyboard cho 30 phút

| # | Slide | Ý cần trình bày | Thời lượng |
| --- | --- | --- | ---: |
| 1 | Tutorial proposal | Mục đích của buổi duyệt và lời hứa của tutorial | 0,5′ |
| 2 | Pipeline success and data quality | Job chạy thành công chưa đủ chứng minh dữ liệu dùng được | 1,5′ |
| 3 | Sample dataset | Giới thiệu nguồn, nhóm trường và thông tin còn thiếu để định nghĩa chất lượng | 1,5′ |
| 4 | Logical architecture | Vai trò các nhóm chức năng trong `overview.png` và stack đã chọn | 2′ |
| 5 | Fitness for Purpose | Mục đích sử dụng quyết định yêu cầu chất lượng | 1,5′ |
| 6 | Data Quality Management | People, standards, process và technology hỗ trợ toàn vòng đời | 1,5′ |
| 7 | Data Quality Dimensions | Sáu dimension và cách chọn theo rủi ro, field, use case | 2′ |
| 8 | Data Quality Specification | Từ yêu cầu đến measure, metric, rule, target và threshold | 2′ |
| 9 | Profiling and Assessment | Khám phá dữ liệu rồi đánh giá theo tiêu chí đã định | 2′ |
| 10 | Root cause and Remediation | Từ issue đến nguyên nhân, sửa chữa và đánh giá lại | 2′ |
| 11 | Validation and Testing | Phân biệt schema checks, record rules và tiêu chí toàn dataset | 1,5′ |
| 12 | Shared checks | Assessment và đầu vào pipeline dùng lại check GX; test dbt đối chiếu với specification | 1,5′ |
| 13 | Pipeline and Quality Gate | Tự động kiểm tra, lưu kết quả và quyết định publish | 1,5′ |
| 14 | Monitoring | Xem vài lần chạy có dữ liệu thay đổi và một cảnh báo cơ bản | 1,5′ |
| 15 | Governance and Issue Management | Từ alert đến issue, người phụ trách và xác nhận xử lý | 1,5′ |
| 16 | Continuous Improvement | Dùng lịch sử để phát hiện lỗi lặp lại và đánh giá hiệu quả khắc phục | 1,5′ |
| 17 | Runnable outcome and MVP | Pipeline chạy được; supporting concepts được minh họa vừa đủ | 0,5′ |
| 18 | Mentor discussion | Xin góp ý về mạch chương, kết quả đầu ra và phạm vi MVP | 3,5′ |

Tổng thời lượng: **29,5 phút**. Dành khoảng 0,5 phút để chuyển slide hoặc xử lý câu hỏi ngắn giữa buổi.

## Nguyên tắc thiết kế

- Giữ sân khấu cố định 1920 × 1080, tỷ lệ 16:9. Mỗi slide có một luận điểm chính và không có vùng nội dung chồng lên nhau.
- Dùng trắng làm nền chủ đạo, xanh lá cho cấu trúc và hồng cho điểm cần chú ý; màu trạng thái phải đi kèm chữ hoặc hình dạng, không chỉ dựa vào màu.
- Ưu tiên HTML/CSS cho bảng, so sánh, trạng thái, số liệu và các bước đơn giản. Dùng SVG khi cần đường nối hoặc quan hệ khó diễn đạt bằng bố cục HTML. Giữ `overview.png` cho slide kiến trúc trên nền trong suốt.
- Hình phải giải thích một cơ chế hoặc khác biệt cụ thể. Không thêm hình trang trí chỉ để lấp chỗ trống. Mỗi hình có một câu caption nêu kết luận.
- Icon dùng bộ Lucide lấy qua Better Icons, nhúng trực tiếp vào HTML. Chỉ dùng icon để phân biệt vai trò hoặc bước xử lý; không thêm icon vào ảnh kiến trúc, bảng hay slide thảo luận chỉ để trang trí.
- Viết câu ngắn, trực tiếp và đúng mức độ chắc chắn. Phân biệt rõ nội dung tutorial dự kiến, dữ liệu đã biết, ví dụ minh họa và quyết định còn mở.
- Nội dung đủ để mentor duyệt cấu trúc và phạm vi; tránh biến slide thành bài giảng chi tiết hoặc tài liệu hướng dẫn công cụ.

## Kiểm tra trước khi trình bày

1. Đối chiếu từng slide với `docs/data-quality-engineering-outline.md`; đảm bảo đủ năm chương và đầu ra kế thừa nhau.
2. Rà mọi ví dụ dataset: không trình bày rule, threshold hoặc kết luận chất lượng như đã chốt khi chưa có căn cứ. Giữ đúng stack đã chọn.
3. Kiểm tra chính tả và tính nhất quán của thuật ngữ tiếng Anh, nhất là *measure*, *metric*, *rule*, *target*, *threshold*, *assessment* và *Quality Gate*.
4. Khi được phép chạy deck, kiểm tra toàn bộ slide ở kích thước trình chiếu và một viewport nhỏ hơn; sửa mọi chữ tràn, panel chồng, ảnh bị cắt hoặc caption quá thấp.
5. Tập nói theo thời lượng trên; rút ngắn phần giải thích nếu không còn đủ thời gian cho mentor góp ý.

## Trạng thái

Storyboard đã được đưa vào `docs/slides/data-quality-engineering-review-v4.html`. Deck có 18 slide. Nội dung vừa được cập nhật theo dataset, stack và phạm vi monitoring đã chốt; bố cục sau lần sửa này chưa được kiểm tra lại. Chưa tập nói theo thời lượng.
