# Báo cáo chất lượng dữ liệu

## Monthly Completeness trong Elementary

Elementary dùng lịch sử tỷ lệ quan sát có AQI theo tháng để xác lập mức trung bình và độ biến động làm cơ sở phát hiện bất thường. Ngưỡng cảnh báo 80% áp dụng riêng cho từng trạm theo tháng. Với dữ liệu từ tháng 1 đến tháng 11/2021, `days_back` bao phủ 334 ngày và `backfill_days` bao phủ 30 ngày của tháng 11. Cả hai được tính theo lịch từ tháng đầu và tháng cuối có quan sát. Nếu tháng cuối chưa đủ dữ liệu, kết quả chỉ phản ánh các quan sát hiện có.

Sau khi dbt chạy, `pipeline.monitor_monthly` chỉ chuẩn hóa metadata của lần chạy tương ứng theo `invocation_id`. Các lần biên dịch lỗi vẫn giữ trạng thái `error` trong lịch sử của `not_null_percent`. Result Query đọc các điểm dữ liệu của từng lần chạy từ `observability.elementary.test_result_rows` qua kết nối DuckDB có alias `observability`.

Chạy `uv run python -m pipeline.monitor_monthly` để thực thi native column_anomalies trên fact_aqi.aqi_index với metric not_null_percent theo tháng. Bước này cũng được gọi sau Publish trong pipeline.run. Sau đó sinh lại báo cáo Elementary bằng lệnh edr report bên dưới và mở artifacts/reports/elementary-report.html. Chọn Test Results, fact_aqi, column_anomalies và zoom-out để xem chuỗi dữ liệu.

Đây là phân tích lại dữ liệu lịch sử. Lệnh xác định đầu tháng tiếp theo từ ngày quan sát lớn nhất và dùng làm mốc đánh giá qua custom_run_started_at của Elementary. Biến này được mã nguồn upstream ghi dành cho kiểm thử, được dùng riêng trong lệnh phân tích lịch sử, không thay đổi ngày quan sát hoặc thời gian thực thi pipeline. Không còn dùng detection_delay nhiều năm. Không nên áp dụng cấu hình này như một cơ chế monitoring thời gian thực.

Anomaly test chỉ được bật khi enable_monthly_monitoring=true và mang tag quality_monitoring. Macro lưu Quality Gate loại tag này khỏi cả danh sách kết quả và danh sách tests bắt buộc. Bộ 22 quality tests được giữ nguyên. Metrics của 11 tháng đã khớp dữ liệu PostgreSQL trong thực nghiệm, báo cáo anomaly bỏ điểm đầu chưa có dữ liệu huấn luyện nên chuỗi biểu đồ có thể bắt đầu từ tháng 2. Giá trị Passed phản ánh phép phát hiện bất thường, không có nghĩa Completeness đạt 100% hoặc vượt ngưỡng cảnh báo theo trạm.

## Cảnh báo Completeness theo trạm và tháng

Chạy `uv run python -m pipeline.alerts` để đánh giá dữ liệu tại Gold Published. Luồng `pipeline.run` cũng gọi bước này sau khi Publish thành công. Kết quả được in ra terminal và lưu tại `artifacts/reports/station-completeness-alerts.json`, ghi đè bản báo cáo trước. Đây là cảnh báo nội bộ, chưa gửi thông báo đến người nhận và chưa lưu lịch sử cảnh báo.

Chính sách minh họa phát CRITICAL khi mọi quan sát của một trạm trong tháng đều thiếu AQI, WARNING khi tỷ lệ có AQI thấp hơn 80% và vẫn có ít nhất một giá trị AQI. Có thể đổi ngưỡng bằng `--warning-below 90`. Ngưỡng 80% là lựa chọn phục vụ tutorial, cần thống nhất với chủ sở hữu dữ liệu khi áp dụng thực tế. Severity của cảnh báo này thể hiện mức ưu tiên điều tra và không thay đổi chính sách non-blocking của DQ-003 hoặc Publication Quality Gate.

Mẫu số là các quan sát đã ghi nhận, không phải số quan sát dự kiến theo lịch thu thập. Nhóm trạm-tháng không có bản ghi sẽ không xuất hiện trong báo cáo. Các cảnh báo phản ánh dữ liệu lịch sử năm 2021 tại thời điểm đánh giá. Thời gian đánh giá trong JSON không phải thời điểm phát sinh vấn đề.

Kiểm chứng dataset hiện tại đánh giá 218 nhóm trạm-tháng và tạo 62 cảnh báo. Dùng đầu ra terminal hoặc JSON làm ví dụ minh họa điều kiện, mức độ, phạm vi ảnh hưởng và hành động kiểm tra dữ liệu nguồn cùng người phụ trách. Không cần thêm hình giao diện cho phần này.

Chạy toàn bộ luồng ingestion, dbt run, dbt test, publication và cập nhật báo cáo bằng `uv run python -m pipeline.run` từ thư mục gốc. PostgreSQL và các bảng metadata Elementary cần được khởi tạo trước. Báo cáo Elementary vẫn được sinh lại khi một lệnh xử lý thất bại, vì vậy cần xem cả mã thoát và thời gian thực thi trong báo cáo. Nếu chưa chạy được tests mới, báo cáo có thể hiển thị kết quả trước đó.

Đối chiếu dữ liệu hiện tại xác nhận metadata Elementary có 22 tests, gồm 21 pass và một warn. Dashboard đếm 19 do ba singular tests tham chiếu nhiều models có model_unique_id rỗng. TestsAPI của Elementary chỉ đưa các kết quả có model_unique_id vào nhóm kết quả theo model. Ba tests đó là assert_daily_aqi, assert_fact_matches_staging và assert_station_completeness. Chúng vẫn được lưu trong metadata, run_results.json và Quality Results Store. Không sửa HTML hoặc thay số đếm dashboard.

Chạy các lệnh PowerShell dưới đây từ thư mục gốc repository.

## GX Data Docs

```powershell
uv run python -m pipeline.report_gx
Start-Process ./artifacts/reports/gx/uncommitted/data_docs/local_site/index.html
```

Lệnh sử dụng lại bước chuẩn bị, remediation và tám Expectation hiện có trên dataset nguồn. Đây là lần kiểm tra phục vụ báo cáo, không gắn với một pipeline_run_id đã công bố. Kết quả native được lưu trong File Data Context, các lần chạy tiếp theo được giữ trong lịch sử. Lệnh không cập nhật Bronze hoặc Gold Published.

Chụp trang Validation Results mới nhất, gồm tổng quan tám Expectation và chi tiết cột AQI index. Dataset hiện tại có 2.116 quan sát, trong đó 482 thiếu AQI, tương ứng 22,78%. GX hiển thị phép kiểm tra này thất bại, chính sách pipeline vẫn xử lý DQ-003 theo hướng non-blocking.

Tên ảnh dự kiến `gx-validation-results.png` và `gx-aqi-completeness.png`.

## Elementary OSS

Metadata Elementary được lưu tại `artifacts/reports/elementary.duckdb`. Dữ liệu nghiệp vụ và Quality Results Store tiếp tục ở PostgreSQL. Đặt biến môi trường `DQ_REPORT_DB` thành đường dẫn tuyệt đối để dbt và Elementary sử dụng cùng một tệp.

```powershell
uv sync
New-Item -ItemType Directory -Force -Path artifacts/reports | Out-Null
$env:DBT_LOG_PATH = Join-Path $PWD.Path 'artifacts/logs'
$env:DQ_REPORT_DB = Join-Path $PWD.Path "artifacts/reports/elementary.duckdb"
uv run python -m dotenv -f .env run -- dbt deps --project-dir dbt --profiles-dir dbt
uv run python -m dotenv -f .env run -- dbt run --select elementary --target pipeline --project-dir dbt --profiles-dir dbt
uv run python -m dotenv -f .env run -- dbt test --target pipeline --project-dir dbt --profiles-dir dbt
$edrTarget = Join-Path $PWD.Path 'artifacts/edr_target'
Push-Location dbt
uv run edr report --target-path $edrTarget --profiles-dir . --profile-target pipeline --project-dir . --file-path ../artifacts/reports/elementary-report.html --open-browser false
Pop-Location
Start-Process ./artifacts/reports/elementary-report.html
```

Chạy dbt từ thư mục `dbt` khi dùng các lệnh khác của tutorial. Các lệnh trên không chạy lại models nghiệp vụ. Nếu cần thống kê thời gian chạy models nghiệp vụ mới trong Elementary, chạy lại quy trình run, test và publish của mục 4.2.

Chụp Test Results và chi tiết warning AQI, tên ảnh `elementary-test-results.png`. Kiểm tra Test Runs để xem lịch sử, tên ảnh `elementary-test-history.png`. Lịch sử chỉ bao gồm các lần chạy sau tích hợp, việc chạy lại cùng dataset không chứng minh xu hướng chất lượng thay đổi. Chụp model lineage nếu giao diện báo cáo cung cấp, tên ảnh `elementary-model-lineage.png`. Cần kiểm tra bố cục trực tiếp trong trình duyệt trước khi chọn hình.

## Đối chiếu mục 5.1

| Nội dung | Bằng chứng có thể sử dụng | Phần còn cần bổ sung |
| --- | --- | --- |
| Quality Metrics and Trends | GX hiển thị số lượng và tỷ lệ vi phạm, Elementary lưu lịch sử test | Lịch sử có thay đổi dữ liệu để phân tích xu hướng |
| Quality Reporting | GX Validation Results và Elementary Test Results | Diễn giải FAIL của GX và WARN theo chính sách DQ-003 |
| Data Observability | Metadata models, quan hệ phụ thuộc và kết quả test trong Elementary | Thời gian chạy models nghiệp vụ sau tích hợp, source freshness nếu cần |
| Alert Configuration | Trạng thái WARN đã có trong kết quả test | Chọn kênh và cấu hình nhận cảnh báo thực tế |

Quality Results Store giữ vai trò đối chiếu GX và dbt theo pipeline_run_id, execution_id, stage và decision. Báo cáo native không tự đọc lịch sử JSONB của kho này. Không chuyển đổi các bản ghi cũ thành lịch sử native giả lập. Khi cần báo cáo xuyên tầng, truy vấn kho hiện có và phân biệt lần chạy pipeline với lần chạy phục vụ báo cáo.
