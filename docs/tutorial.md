# 1. Introduction

Trong Data Engineering, một Data Pipeline có thể thực thi thành công nhưng dữ liệu đầu ra vẫn bị thiếu, trùng lặp, sai lệch hoặc không được cập nhật kịp thời. Những vấn đề này có thể ảnh hưởng đến kết quả phân tích và các quyết định dựa trên dữ liệu, song mức độ ảnh hưởng còn tùy thuộc vào yêu cầu của từng bài toán. Khi đánh giá **Data Quality** (chất lượng dữ liệu), điều quan trọng là mức độ phù hợp của dữ liệu với mục đích sử dụng (*Fitness for Purpose*).

Để đáp ứng các yêu cầu về chất lượng, chúng ta cần đưa việc đánh giá, kiểm soát và cải thiện dữ liệu vào quá trình thiết kế và vận hành hệ thống. Đây là cách tiếp cận của **Data Quality Engineering**, bắt đầu từ việc cụ thể hóa các yêu cầu chất lượng thành những tiêu chí có thể đo lường và kiểm tra. Các phép kiểm tra phù hợp được tích hợp tại những điểm kiểm soát trong Data Pipeline, với kết quả được lưu lại để theo dõi chất lượng qua các lần chạy.

![Overview Diagram](images/overview.png)

Thông qua kết quả kiểm tra, chúng ta có thể xác định những vấn đề cần được khắc phục và tìm hiểu nguyên nhân khiến dữ liệu không đáp ứng yêu cầu. Thay vì chỉ sửa những sai sót hiện có, việc cải thiện chất lượng còn hướng đến ngăn ngừa các vấn đề tương tự tái diễn, đồng thời đánh giá lại dữ liệu để xác nhận những biện pháp đã áp dụng mang lại kết quả mong muốn.

### Yêu cầu chuẩn bị

Trước khi thực hành, bạn cần chuẩn bị môi trường để kiểm tra và theo dõi chất lượng dữ liệu. Bạn có thể tham khảo hướng dẫn cài đặt trong tài liệu chính thức của từng công cụ.

- **uv** để quản lý Python 3.14 trở lên và cài đặt các thư viện của dự án.
- **Great Expectations (GX), dbt với DuckDB và Elementary** để kiểm tra và giám sát chất lượng dữ liệu.
- **Docker và Docker Compose** để chạy PostgreSQL, nơi lưu các bảng dữ liệu và kết quả kiểm tra chất lượng.
- **Mã nguồn của tutorial:** Tải mã nguồn ở phần [Phụ lục](#phụ-lục) về máy. Mặc định, chúng ta chạy các lệnh từ thư mục gốc của repository.

## 2. Data Quality Requirements and Specification

Để đánh giá chất lượng dữ liệu, trước hết chúng ta cần biết dữ liệu được dùng vào việc gì. Từ mục đích sử dụng, chúng ta xác định các yêu cầu về chất lượng dữ liệu, cách đo lường và tiêu chí đánh giá.

### 2.1. Data Quality Requirements and Standards

#### Data Quality Requirements

Cùng sử dụng dữ liệu quan trắc, nhóm giám sát theo thời gian thực cần nhận kết quả đo sớm hơn nhóm lập báo cáo định kỳ. Sự khác biệt về nhu cầu nghiệp vụ (Business Requirements) này ảnh hưởng đến độ trễ mà mỗi nhóm có thể chấp nhận.

**Data Quality Requirements**

> Là tập hợp các yêu cầu về đặc tính và mức chất lượng mà dữ liệu cần đáp ứng để phù hợp với mục đích sử dụng.

[Defining Data Quality Requirements (PDF)](images/defining-data-quality-requirements.pdf)

Thông tin về nguồn gốc, cấu trúc và ý nghĩa của dữ liệu (Metadata) giúp chúng ta hiểu mỗi bản ghi đại diện cho điều gì (**Data Grain**). Từ đó, chúng ta xác định những trường nào cần ưu tiên kiểm tra vì chúng ảnh hưởng trực tiếp đến hoạt động nghiệp vụ hoặc kết quả phân tích. Những trường này được gọi là **Critical Data Elements (CDEs)**.

#### Data Standards

Khi tích hợp dữ liệu từ nhiều hệ thống, cùng một thông tin có thể được biểu diễn theo những cách khác nhau. Chẳng hạn, thời điểm ghi nhận một sự kiện có thể được lưu theo giờ địa phương hoặc UTC, khiến việc đối chiếu trở nên khó khăn nếu không có quy ước chung.

**Data Standards**

> Là tập hợp các quy ước và yêu cầu được thống nhất về cách định nghĩa, cấu trúc, biểu diễn và sử dụng dữ liệu.

Các tiêu chuẩn dữ liệu có thể xuất phát từ quy ước nội bộ, tiêu chuẩn ngành hoặc các quy định liên quan. Khi trao đổi dữ liệu, bên cung cấp (Data Producer) và bên sử dụng (Data Consumer) có thể thống nhất các yêu cầu và tiêu chuẩn trong **Data Contract**. Thỏa thuận này cũng quy định trách nhiệm của mỗi bên khi dữ liệu không đạt yêu cầu hoặc khi cấu trúc dữ liệu thay đổi.

[Data Quality Requirements, Standards and Contract (PDF)](images/data-quality-requirements-standards-contract.pdf)

#### Applying to the Air Quality Dataset

Trong tutorial này, chúng ta sử dụng Air Quality Dataset để phân tích sự thay đổi của chỉ số chất lượng không khí (Air Quality Index, viết tắt là AQI) theo thời gian tại từng trạm quan trắc ở Việt Nam. Mỗi bản ghi sau khi chuẩn hóa cần đại diện cho một quan sát tại một trạm vào một thời điểm cụ thể. Vì vậy, chúng ta chọn `Station ID`, `Observation Time` và `AQI index` làm các CDEs và dùng tổ hợp mã trạm và thời điểm quan trắc để phân biệt các quan sát.

| Data Element | Quality Requirement | Data Standard |
|---|---|---|
| Station ID | Xác định được trạm quan trắc | Kiểu số nguyên |
| Observation Time | Xác định được thời điểm quan sát | Timestamp có thông tin múi giờ, được chuẩn hóa từ `Data Time S` và `Data Time Tz` |
| AQI index | Có giá trị phục vụ phân tích | Kiểu dữ liệu số |
| Observation Record | Mỗi quan sát chỉ xuất hiện một lần | Định danh theo tổ hợp Station ID và Observation Time |

### 2.2. Data Quality Dimensions

Một bản ghi có thể có đủ mã trạm, thời điểm quan trắc và AQI nhưng vẫn trùng với một bản ghi khác. Nếu chỉ kiểm tra các trường có bị thiếu hay không, chúng ta sẽ bỏ sót những quan sát được ghi nhận nhiều lần.

**Data Quality Dimensions**

> Là những khía cạnh có thể được đo lường để đánh giá chất lượng dữ liệu.

[Six Data Quality Dimensions (PDF)](images/data-quality-dimensions.pdf)

Cùng một trường dữ liệu có thể được đánh giá theo nhiều khía cạnh. Chẳng hạn, `Station ID` cần có giá trị để xác định trạm quan trắc (Completeness) và giá trị đó phải chuyển được sang số nguyên theo tiêu chuẩn ở mục 2.1 (Validity).

| Dimension | Description | Example |
|---|---|---|
| **Accuracy** | Mức độ dữ liệu phản ánh đúng thực tế | Đối chiếu giá trị AQI với kết quả quan sát từ nguồn đáng tin cậy. |
| **Completeness** | Mức độ đầy đủ của các bản ghi và giá trị cần thiết | Kiểm tra các giá trị thiếu trong Station ID, Observation Time và AQI index. |
| **Consistency** | Mức độ nhất quán giữa các thông tin có liên quan | Kiểm tra sự thống nhất của UTC offset trong `Data Time S` và `Data Time Tz` khi cả hai trường cùng chứa thông tin này. |
| **Validity** | Mức độ tuân thủ các tiêu chuẩn và ràng buộc đã xác định | Kiểm tra khả năng chuyển đổi Station ID thành số nguyên, AQI index thành số và Observation Time thành timestamp hợp lệ có thông tin múi giờ. |
| **Uniqueness** | Tính duy nhất của dữ liệu theo Data Grain đã xác định | Kiểm tra tính duy nhất của tổ hợp Station ID và Observation Time trong dữ liệu phân tích. |
| **Timeliness** | Mức độ kịp thời của dữ liệu so với nhu cầu sử dụng | Kiểm tra dữ liệu có được cung cấp kịp thời theo nhu cầu phân tích hay không. |

Một giá trị AQI có thể chuyển được sang kiểu số và đạt yêu cầu về Validity. Để đánh giá Accuracy, chúng ta còn cần đối chiếu giá trị đó với kết quả quan trắc từ một nguồn đáng tin cậy. Tương tự, để đánh giá Timeliness, chúng ta cần biết thời điểm cung cấp dữ liệu và độ trễ mà người dùng chấp nhận. Với thông tin hiện có trong Air Quality Dataset, chúng ta tập trung đo lường bốn khía cạnh gồm Completeness, Validity, Consistency và Uniqueness.

### 2.3. Data Quality Measurement and Rules

Khi phát hiện một số bản ghi thiếu `Station ID`, chúng ta cần biết có bao nhiêu bản ghi bị ảnh hưởng. Để so sánh các batch có số lượng bản ghi khác nhau, chúng ta dùng tỷ lệ bản ghi có mã trạm.

**Data Quality Measurement**

> Là quá trình sử dụng các phép đo và chỉ số để định lượng chất lượng dữ liệu.

[Data Quality Measurement (PDF)](images/data-quality-measurement.pdf)

Tổng số bản ghi và số bản ghi có mã trạm là hai ví dụ về **Data Quality Measures**. Từ những số đếm này, chúng ta có thể tính các chỉ số chất lượng (**Data Quality Metrics**), chẳng hạn như tỷ lệ bản ghi có mã trạm (Completeness Rate) trong mẫu năm bản ghi dưới đây.

| Record | Station ID |
|---|---|
| 1 | 8767 |
| 2 | 8688 |
| 3 | NULL |
| 4 | 13012 |
| 5 | NULL |

Trong năm bản ghi, ba bản ghi có `Station ID`. Khi tính Completeness Rate, chúng ta tính cả hai bản ghi thiếu mã trạm vào mẫu số.

**Completeness Rate = (3 / 5) × 100% = 60%**

Khi kiểm tra mã trạm có chuyển được sang số nguyên hay không, chúng ta chỉ xét ba bản ghi có `Station ID`. Cả ba mã đều chuyển được nên Validity Rate đạt 100% (3/3). Hai bản ghi thiếu mã trạm đã được tính vào phép đo Completeness.

| Metric | Calculation |
|---|---|
| Completeness Rate | Số bản ghi có đủ giá trị cần thiết / Tổng số bản ghi × 100% |
| Validity Rate | Số bản ghi có giá trị hợp lệ / Số bản ghi có giá trị không thiếu thuộc phạm vi kiểm tra × 100% |
| Consistency Rate | Số bản ghi có thông tin nhất quán / Số bản ghi đủ điều kiện đối chiếu × 100% |
| Uniqueness Rate | Số tổ hợp khóa phân biệt / Số bản ghi có khóa hợp lệ × 100% |

Nếu cả năm bản ghi đều thiếu `Station ID`, Completeness Rate sẽ bằng 0%, còn Validity Rate sẽ không xác định vì không có mã trạm nào để kiểm tra. Với mẫu ban đầu, Completeness Rate đạt 60%. Để biết tỷ lệ này có đáp ứng nhu cầu sử dụng hay không, chúng ta cần xác định tỷ lệ tối thiểu các bản ghi phải có mã trạm.

**Data Quality Rules**

> Là những điều kiện được xác định dựa trên các yêu cầu và tiêu chuẩn chất lượng mà dữ liệu cần đáp ứng.

Ở cấp độ bản ghi, chúng ta có thể yêu cầu `Station ID` không được để trống. Ở cấp độ tập dữ liệu, chúng ta so sánh Completeness Rate với ngưỡng chấp nhận (Threshold). Chẳng hạn, nếu ngưỡng này là 100% thì mẫu trên không đạt yêu cầu. Tùy theo nhu cầu sử dụng, ngưỡng chấp nhận có thể bằng hoặc thấp hơn tỷ lệ mà chúng ta muốn đạt được (Target).

[Data Quality Rule Evaluation (PDF)](images/data-quality-rule-evaluation.pdf)

Nếu một công cụ đếm cả chuỗi rỗng khi thống kê số bản ghi có mã trạm, còn công cụ khác coi chuỗi rỗng là giá trị thiếu, hai công cụ có thể trả về hai tỷ lệ Completeness khác nhau trên cùng một tập dữ liệu. Để kết quả nhất quán, chúng ta cần thống nhất cách nhận diện giá trị thiếu, phạm vi tính tỷ lệ và ngưỡng chấp nhận.

**Data Quality Specification**

> Là bản đặc tả ghi nhận các yêu cầu chất lượng, phạm vi áp dụng, điều kiện kiểm tra, phương pháp đo lường và tiêu chí chấp nhận đối với dữ liệu.

Với Air Quality Dataset, chúng ta áp dụng tám quy tắc cho dữ liệu đầu vào (Input) sau bước chuẩn bị dữ liệu, trước khi xử lý vi phạm hoặc loại bỏ bản ghi. Cả tám quy tắc đều có ngưỡng chấp nhận ban đầu là 100%. Mỗi quy tắc có một mã định danh (Rule ID) để chúng ta theo dõi kết quả qua các lần kiểm tra.

| Rule ID | Data Element | Dimension | Rule | Metric |
|---|---|---|---|---|
| DQ-001 | Station ID | Completeness | Không thiếu mã trạm | Completeness Rate |
| DQ-002 | Observation Time | Completeness | Có đủ thông tin về thời gian và UTC offset | Completeness Rate |
| DQ-003 | AQI index | Completeness | Không thiếu giá trị AQI | Completeness Rate |
| DQ-004 | Station ID | Validity | Có thể chuyển đổi thành số nguyên | Validity Rate |
| DQ-005 | Observation Time | Validity | Có thể chuẩn hóa thành timestamp hợp lệ có thông tin múi giờ | Validity Rate |
| DQ-006 | AQI index | Validity | Có thể chuyển đổi thành giá trị số | Validity Rate |
| DQ-007 | Observation Time | Consistency | UTC offset trong hai trường thời gian thống nhất khi cả hai cùng chứa offset | Consistency Rate |
| DQ-008 | Observation Record | Uniqueness | Không trùng tổ hợp Station ID và Observation Time sau khi chuẩn hóa khóa | Uniqueness Rate |

## 3. Data Quality Assessment and Improvement

Sau khi xác định các yêu cầu và tiêu chí chất lượng trong Data Quality Specification, chúng ta cần tìm hiểu dữ liệu thực tế đang đáp ứng những yêu cầu đó ở mức độ nào. Quá trình này bắt đầu bằng việc khảo sát đặc điểm dữ liệu, tiếp theo là đánh giá chất lượng dựa trên các quy tắc đã xác định để phát hiện những vấn đề cần xử lý. Từ kết quả đánh giá, chúng ta có thể phân tích nguyên nhân, áp dụng các biện pháp khắc phục và đánh giá lại để xác nhận mức độ cải thiện.

### 3.1. Data Profiling

Với Air Quality Dataset, chúng ta đã xác định `Station ID`, `Observation Time` và `AQI index` là những thành phần quan trọng. Tuy nhiên, trước khi áp dụng các quy tắc chất lượng, chúng ta cần khảo sát cách dữ liệu được biểu diễn, mức độ xuất hiện của các giá trị thiếu và khả năng tồn tại những quan sát trùng lặp.

**Data Profiling**

> Là quá trình khảo sát và phân tích dữ liệu nhằm tìm hiểu cấu trúc, nội dung, các mối quan hệ và những đặc điểm thống kê của dữ liệu, qua đó nhận diện các vấn đề chất lượng tiềm ẩn.

Data Profiling thường được tiếp cận thông qua ba nhóm kỹ thuật chính:

| Approach | Description | Example |
|---|---|---|
| **Structure Discovery** | Khảo sát cấu trúc, kiểu dữ liệu và định dạng | Kiểm tra schema và định dạng các trường thời gian. |
| **Content Discovery** | Phân tích giá trị, phân phối và các đặc điểm thống kê | Thống kê giá trị thiếu, giá trị phân biệt và các chỉ số thống kê của AQI. |
| **Relationship Discovery** | Khám phá các mối quan hệ, phụ thuộc và khóa tiềm năng | Khảo sát tổ hợp mã trạm và thời điểm quan sát để phát hiện trùng lặp. |

Các kỹ thuật này có thể được áp dụng ở cấp độ cột, nhiều cột hoặc giữa các bảng dữ liệu, tùy thuộc vào cấu trúc và mục đích khảo sát.

#### Applying Data Profiling to the Air Quality Dataset

Trong chương này, chúng ta chạy lần lượt các cell trong notebook của từng mục vì các đoạn mã có dấu `...` chỉ trích một phần nội dung. Đầu tiên, chúng ta mở `notebooks/air_quality_profiling.ipynb` và đọc CSV dưới dạng chuỗi để xem dữ liệu gốc biểu diễn các giá trị thiếu như thế nào.

```python
df = pd.read_csv(
    csv_path,
    dtype="string",
    keep_default_na=False
)

df.columns = df.columns.str.strip()

profile = df.apply(
    lambda col: col.str.strip().replace(
        ["", "-", "#NAME?"], pd.NA
    )
)
# ... Xem mã nguồn đầy đủ ở Phụ lục.
```

File CSV gồm **3.415 bản ghi và 21 trường dữ liệu** về trạm quan trắc, thời gian đo, chỉ số AQI và nồng độ các chất ô nhiễm. Trong những bản ghi đầu tiên, chúng ta thấy một số giá trị số có dấu phân cách hàng nghìn, còn dữ liệu thiếu được biểu diễn bằng chuỗi rỗng, dấu `-` hoặc `#NAME?`. Để đếm số giá trị thiếu và số giá trị phân biệt ở từng cột, chúng ta quy đổi các ký hiệu này thành `NA` trong `profile` và giữ nguyên giá trị gốc trong `df` để đối chiếu khi cần.

```python
columns = pd.DataFrame({
    "missing_count": profile.isna().sum(),
    "distinct_count": profile.nunique(dropna=True)
})

columns["missing_rate_pct"] = (
    columns["missing_count"] / len(df) * 100
)
```

Một số kết quả đáng chú ý:

| Data Element | Missing Count | Missing Rate |
|---|---:|---:|
| Station ID | 793 | 23,22% |
| Data Time S | 793 | 23,22% |
| AQI index | 1.314 | 38,48% |
| PM2.5 | 1.231 | 36,05% |
| PM10 | 1.527 | 44,71% |

Cột `Station ID` có 23 mã trạm khác nhau. Giá trị thiếu xuất hiện ở cả các trường dùng để xác định từng quan sát và các trường chứa kết quả đo. Với `AQI index`, `PM2.5` và `PM10`, chúng ta còn cần đếm số giá trị không chuyển được sang kiểu số trước khi tính giá trị nhỏ nhất, lớn nhất và trung bình.

```python
numeric_text = profile[
    ["AQI index", "PM2.5", "PM10"]
].apply(
    lambda col: col.str.replace(
        ",", "", regex=False
    )
)

numeric = numeric_text.apply(
    pd.to_numeric,
    errors="coerce"
)

numeric_stats = numeric.agg([
    "count", "min", "max", "mean"
]).T

numeric_stats["unparseable_count"] = (
    numeric_text.notna() & numeric.isna()
).sum()
```

Kết quả profiling:

| Data Element | Count | Min | Max | Mean | Unparseable |
|---|---:|---:|---:|---:|---:|
| AQI index | 2.101 | 1 | 340 | 66,64 | 0 |
| PM2.5 | 2.184 | 0,5 | 315 | 63,24 | 0 |
| PM10 | 1.888 | 0,5 | 340 | 45,40 | 0 |

Trong ba trường được khảo sát, tất cả giá trị không thiếu đều có thể chuyển thành số sau khi xử lý dấu phân cách hàng nghìn. Tuy nhiên, khả năng chuyển đổi không chứng minh rằng các giá trị đó chính xác hoặc phù hợp với mọi ràng buộc nghiệp vụ.

Các thống kê `count`, `min`, `max` và `mean` giúp chúng ta hiểu sơ bộ phạm vi và đặc điểm giá trị của từng trường. Việc xác định giá trị bất thường có thực sự là lỗi hay không cần thêm tiêu chí hoặc nguồn đối chiếu phù hợp.

#### Profiling Observation Keys and Relationships

Ở mục 2.1, chúng ta đã xác định grain mong muốn là một quan sát tại một trạm vào một thời điểm cụ thể. Do đó, cần khảo sát tổ hợp `Station ID` và `Observation Time` thay vì kiểm tra tính duy nhất của từng trường riêng lẻ.

Để so sánh thời điểm quan trắc giữa các bản ghi, chúng ta chuyển thời gian về UTC. Hàm `parse_time()` ưu tiên UTC offset trong `Data Time S` và dùng `Data Time Tz` nếu thời điểm chưa kèm offset. Khi cả hai trường đều có offset, chúng ta sẽ kiểm tra xem chúng có khớp nhau hay không ở mục 3.2.

```python
# ... Xem mã nguồn đầy đủ ở Phụ lục.

station = pd.to_numeric(
    profile["Station ID"],
    errors="coerce"
)

station = station.where(
    station.mod(1).eq(0)
).astype("Int64")

times = pd.to_datetime(
    [
        parse_time(t, z)
        for t, z in zip(
            profile["Data Time S"],
            profile["Data Time Tz"]
        )
    ],
    utc=True,
    errors="coerce"
)

keys = pd.DataFrame({
    "station_id": station,
    "observation_time": times
})

usable = keys.notna().all(axis=1)

duplicates = int(
    keys.loc[usable].duplicated().sum()
)
# ... Xem mã nguồn đầy đủ ở Phụ lục.
```

Kết quả khảo sát tổ hợp khóa:

| Chỉ số | Kết quả |
|---|---:|
| Bản ghi nguồn | 3.415 |
| Không tạo được khóa trạm – thời điểm | 793 (23,22%) |
| Bản ghi có khóa sử dụng được | 2.622 |
| Bản ghi dư theo khóa trạm – thời điểm | 505 (19,26% của 2.622) |
| Khóa trạm – thời điểm duy nhất | 2.117 |

Có 793 bản ghi thiếu mã trạm hoặc thời điểm quan trắc, hoặc có giá trị ở một trong hai trường mà chúng ta chưa chuẩn hóa được. Trong 2.622 bản ghi có khóa hợp lệ, 505 bản ghi trùng khóa với một bản ghi trước đó. Chúng ta lưu cả mã trạm và thời điểm đã chuẩn hóa cùng dữ liệu trong `profile` để kiểm tra từng trường hợp ở các bước sau.

```python
prepared = profile.assign(
    _station_id=station,
    _observation_time=times
)

prepared_path = (
    csv_path.parent / "processed/air_quality_profile.csv"
)

prepared_path.parent.mkdir(parents=True, exist_ok=True)
prepared.to_csv(prepared_path, index=False)
```

### 3.2. Data Quality Assessment

Ở bước Data Profiling, chúng ta đã phát hiện các giá trị thiếu và những quan sát trùng mã trạm, thời điểm. Để biết dữ liệu có đạt yêu cầu hay không, chúng ta dùng Great Expectations để kiểm tra từng quy tắc và so sánh kết quả với ngưỡng đã đặt ở mục 2.3.

**Data Quality Assessment**

> Là quá trình đo lường và đánh giá chất lượng dữ liệu dựa trên các yêu cầu, quy tắc và tiêu chí chấp nhận đã được xác định, nhằm xác định mức độ đáp ứng và những vấn đề chất lượng cần được xem xét.

Trong quá trình Assessment, các Metrics được tính theo phạm vi của từng Rule và đối chiếu với Threshold tương ứng. Chênh lệch giữa chất lượng thực tế và mức chất lượng mong muốn được gọi là **Quality Gap**, giúp định lượng mức độ chưa đáp ứng các yêu cầu chất lượng.

#### Data Quality Assessment with Great Expectations

Chúng ta dùng Great Expectations (GX Core) để kiểm tra dữ liệu trong Pandas DataFrame. Trong GX, mỗi điều kiện cần kiểm tra được gọi là một Expectation. Để áp dụng cùng một tập điều kiện cho các lần đánh giá, chúng ta cần xác định dữ liệu đầu vào và cách tổ chức các phép kiểm tra.

| Component | Description |
|---|---|
| **Data Context** | Quản lý các thành phần và cấu hình của GX Core |
| **Data Source và Data Asset** | Data Source xác định nguồn dữ liệu. Data Asset là tập dữ liệu cần kiểm tra tại nguồn đó. |
| **Batch Definition và Batch** | Batch Definition quy định cách lấy dữ liệu từ Data Asset. Batch là phần dữ liệu lấy ra cho một lần kiểm tra. |
| **Expectation** | Mô tả điều kiện dữ liệu cần đáp ứng. |
| **Expectation Suite** | Tập hợp những Expectations có liên quan |
| **Validation Definition** | Liên kết Batch Definition với Expectation Suite. |
| **Validation Result** | Ghi nhận kết quả của từng Expectation. |

Trong `notebooks/air_quality_assessment.ipynb`, chúng ta chạy lần lượt các cell để kiểm tra toàn bộ DataFrame trong một batch. Notebook dùng các hàm trong `air_quality_checks.py` để áp dụng cùng tám quy tắc trước và sau Remediation.

#### Implementing Data Quality Rules

DQ-001 kiểm tra xem mỗi bản ghi có mã trạm hay không. Với DQ-004, chúng ta chỉ kiểm tra khả năng chuyển sang số nguyên của những mã trạm đã có giá trị. Vì hai quy tắc cùng áp dụng cho `Station ID` nhưng có mẫu số khác nhau, hàm `build_rules()` lưu hai điều kiện cho mỗi quy tắc. Điều kiện đầu xác định bản ghi thuộc phạm vi kiểm tra (`eligible`), điều kiện sau cho biết bản ghi có đạt yêu cầu hay không (`passed`).

```python
def build_rules(prepared):
    # ... Xem mã nguồn đầy đủ ở Phụ lục.
    return {
        'DQ-001': (all_rows, profile['Station ID'].notna()),
        'DQ-002': (all_rows, complete),
        'DQ-003': (all_rows, profile['AQI index'].notna()),
        'DQ-004': (profile['Station ID'].notna(), station.notna()),
        'DQ-005': (complete, times.notna()),
        'DQ-006': (profile['AQI index'].notna(), numeric_aqi.notna()),
        'DQ-007': (both, same),
        'DQ-008': (usable, first),
    }
```

Với thời điểm quan trắc, `complete` cho biết bản ghi có đủ thông tin thời gian và UTC offset (DQ-002). Chẳng hạn, offset `+99:99` có đủ thành phần nhưng không hợp lệ nên bản ghi có thể đạt DQ-002 và vi phạm DQ-005. DQ-007 chỉ so sánh hai offset (`same`) khi cả hai trường cùng chứa thông tin này (`both`). Với DQ-008, chúng ta chỉ xét các khóa hợp lệ (`usable`) và tính lần xuất hiện đầu tiên của mỗi khóa (`first`) là đạt.

#### Executing Data Validation

Trong `validate_rules()`, GX kiểm tra trực tiếp hai cột `Station ID` và `AQI index` bằng `ExpectColumnValuesToNotBeNull` cho DQ-001 và DQ-003. Với sáu quy tắc còn lại, chúng ta tạo một cột chỉ báo cho mỗi quy tắc. Các bản ghi ngoài phạm vi kiểm tra giữ giá trị `NaN`, còn những bản ghi thuộc phạm vi kiểm tra nhận `1` nếu đạt và `0` nếu vi phạm.

```python
indicator = pd.Series(float("nan"), index=profile.index)
indicator.loc[eligible] = passed.loc[eligible].astype(float)
data[column] = indicator

expectation = gx.expectations.ExpectColumnValuesToBeInSet(
    column=column, value_set=[1.0], mostly=1.0,
    meta={"rule_id": rule_id}
)
```

Với `mostly=1.0`, tất cả giá trị được kiểm tra trong cột chỉ báo phải bằng `1`. Sau khi thêm tám Expectation vào cùng một Suite, chúng ta chạy Validation trên batch đã chọn và dùng `rule_id` trong `meta` để ghép từng kết quả với quy tắc tương ứng.

#### Evaluating Validation Results

Với mỗi quy tắc, chúng ta đếm số bản ghi thuộc phạm vi kiểm tra (`total`) và số bản ghi đạt yêu cầu trong phạm vi đó (`good`). Nếu không có bản ghi nào để đánh giá, kết quả là `N/A`. Trong các trường hợp còn lại, quy tắc chỉ đạt khi GX trả về thành công và tỷ lệ đạt ngưỡng 100% đã đặt ở mục 2.3.

```python
for rule_id, (eligible, passed) in rules.items():
    total = int(eligible.sum())
    good = int((eligible & passed).sum())
    metric = good / total * 100 if total else None

    if not total:
        status = "N/A"
    elif outcomes[rule_id] and metric >= 100:
        status = "PASS"
    else:
        status = "FAIL"
```

Khi gọi `assess(prepared)` trong notebook, chúng ta nhận được kết quả của cả tám quy tắc. Hai cột Eligible và Passed lần lượt tương ứng với `total` và `good`. Cột Quality Gap cho biết tỷ lệ đạt còn cách ngưỡng 100% bao nhiêu điểm phần trăm.

| Rule ID | Eligible | Passed | Metric | Quality Gap | Status |
|---|---:|---:|---:|---:|---|
| DQ-001 | 3.415 | 2.622 | 76,78% | 23,22 | FAIL |
| DQ-002 | 3.415 | 2.622 | 76,78% | 23,22 | FAIL |
| DQ-003 | 3.415 | 2.101 | 61,52% | 38,48 | FAIL |
| DQ-004 | 2.622 | 2.622 | 100% | 0 | PASS |
| DQ-005 | 2.622 | 2.622 | 100% | 0 | PASS |
| DQ-006 | 2.101 | 2.101 | 100% | 0 | PASS |
| DQ-007 | 1 | 1 | 100% | 0 | PASS |
| DQ-008 | 2.622 | 2.117 | 80,74% | 19,26 | FAIL |

Bốn trong tám quy tắc chưa đạt yêu cầu. DQ-003 có Quality Gap lớn nhất, 38,48 điểm phần trăm. DQ-007 đạt 100% nhưng chỉ có một bản ghi chứa UTC offset ở cả hai trường để so sánh. Khi đọc tỷ lệ đạt, chúng ta cần xem cả số bản ghi mà phép kiểm tra bao quát.

Để biết chất lượng dữ liệu thay đổi ra sao sau khi xử lý, notebook lưu kết quả ban đầu với `scope="Input"`, bao gồm cả phạm vi đo lường và ngưỡng chấp nhận của từng quy tắc.

**Data Quality Baseline**

> Là kết quả đánh giá chất lượng dữ liệu ban đầu được sử dụng làm mốc tham chiếu cho những lần đánh giá tiếp theo.

### 3.3. Data Quality Issues and Root Cause Analysis

Một bản ghi thiếu cả mã trạm và AQI sẽ xuất hiện trong kết quả của hai quy tắc. Để biết có bao nhiêu quan sát bị ảnh hưởng, chúng ta cần xác định từng bản ghi gặp vấn đề gì.

**Data Quality Issue**

> Là vấn đề được xác định khi dữ liệu không đáp ứng yêu cầu chất lượng đã thiết lập, có khả năng ảnh hưởng đến mục đích sử dụng dữ liệu.

#### Identifying Data Quality Issues

Trong `notebooks/air_quality_issues.ipynb`, chúng ta dùng lại `build_rules()` để tìm các bản ghi vi phạm bốn quy tắc chưa đạt ở mục 3.2. Mỗi dòng của `issues` ứng với một bản ghi. Một ô có giá trị `True` khi bản ghi thuộc phạm vi kiểm tra nhưng không đạt yêu cầu (`eligible & ~passed`).

```python
rules = build_rules(prepared)
issues = pd.DataFrame({
    rule_id: eligible & ~passed
    for rule_id, (eligible, passed) in rules.items()
})
issues = issues.loc[:, ["DQ-001", "DQ-002", "DQ-003", "DQ-008"]]
issue_count = issues.sum(axis=1)
```

Cộng theo từng dòng, chúng ta đếm được 1.780 bản ghi vi phạm ít nhất một quy tắc (52,12% dữ liệu đầu vào), trong đó 832 bản ghi vi phạm nhiều quy tắc. Để biết các vi phạm nào xuất hiện cùng nhau, chúng ta chuyển `True` và `False` thành `1` và `0` rồi nhân ma trận chuyển vị với ma trận ban đầu.

```python
violations = issues.astype(int)
overlap = violations.T @ violations
```

Chẳng hạn, khi nhân hai cột DQ-001 và DQ-003 theo từng dòng rồi cộng lại, chỉ những bản ghi vừa thiếu mã trạm vừa thiếu AQI mới đóng góp vào tổng. Vì vậy, mỗi ô ngoài đường chéo đếm số bản ghi vi phạm cả hai quy tắc tương ứng, còn mỗi ô trên đường chéo đếm số bản ghi vi phạm một quy tắc, kể cả khi chúng còn vi phạm quy tắc khác.

| Rule ID | DQ-001 | DQ-002 | DQ-003 | DQ-008 |
|---|---:|---:|---:|---:|
| DQ-001 | 793 | 793 | 793 | 0 |
| DQ-002 | 793 | 793 | 793 | 0 |
| DQ-003 | 793 | 793 | 1.314 | 39 |
| DQ-008 | 0 | 0 | 39 | 505 |

Cả 793 bản ghi thiếu mã trạm đều thiếu thông tin thời gian và AQI. 39 bản ghi còn lại trong nhóm vi phạm nhiều quy tắc vừa thiếu AQI vừa là lần xuất hiện dư của một khóa hợp lệ (DQ-008).

#### Impact Assessment and Prioritization

Khi thiếu mã trạm, chúng ta không thể gán quan sát cho một trạm cụ thể. Nếu chỉ thiếu AQI, chúng ta vẫn có thể dùng mã trạm và thời điểm để thống kê mức độ thiếu dữ liệu tại trạm đó. Hai trường hợp cùng vi phạm yêu cầu về Completeness nhưng ảnh hưởng khác nhau đến việc phân tích.

**Impact Assessment**

> Là quá trình đánh giá ảnh hưởng của vấn đề chất lượng đối với mục đích sử dụng dữ liệu.

##### Missing AQI Values

Để đánh giá mức độ nghiêm trọng (*Severity*) của việc thiếu AQI, chúng ta cần biết các giá trị thiếu có tập trung ở một số trạm hay không. Nếu một trạm thiếu AQI trong mọi lần quan trắc, chúng ta không thể so sánh AQI của trạm đó với các trạm khác.

```python
station_aqi = pd.DataFrame({
    "station_id": station,
    "missing_aqi": issues["DQ-003"]
})

missing_by_station = (
    station_aqi
    .dropna(subset=["station_id"])
    .groupby("station_id")
    .agg(
        records=("missing_aqi", "size"),
        missing_aqi=("missing_aqi", "sum")
    )
)

missing_by_station["missing_rate_pct"] = (
    missing_by_station["missing_aqi"]
    / missing_by_station["records"] * 100
).round(2)
# ... Xem mã nguồn đầy đủ ở Phụ lục.
```

Trong 1.314 bản ghi thiếu AQI, có 793 bản ghi thiếu mã trạm. Khi tính tỷ lệ thiếu tại từng trạm, chúng ta chỉ phân bổ được 521 bản ghi còn lại vào các trạm tương ứng. Mẫu số là tổng số bản ghi của từng trạm, kể cả những bản ghi thiếu AQI.

| Station ID | Records | Missing AQI | Missing Rate |
|---|---:|---:|---:|
| 1585 | 114 | 114 | 100,00% |
| 12488 | 114 | 88 | 77,19% |
| 5507 | 114 | 85 | 74,56% |
| 13250 | 114 | 56 | 49,12% |
| 12957 | 114 | 49 | 42,98% |
| 1584 | 114 | 44 | 38,60% |
| 8767 | 114 | 0 | 0,00% |

Trạm `1585` và `8767` đều có 114 bản ghi. Trong khi trạm `8767` có đủ 114 giá trị AQI, trạm `1585` thiếu cả 114 giá trị. Tỷ lệ Completeness chung của cả tập dữ liệu che khuất sự khác biệt này.

##### Duplicate Observations

Đối với các quan sát trùng khóa, ngoài số lần xuất hiện, chúng ta cần xem xét sự thống nhất giữa các giá trị AQI trong cùng một nhóm. Những đặc điểm cần khảo sát gồm:

- **Matching AQI Values:** Có ít nhất hai giá trị AQI hiện hữu và tất cả các giá trị hiện hữu đều giống nhau.
- **Conflicting AQI Values:** Có nhiều giá trị AQI khác nhau cho cùng một trạm và thời điểm.
- **Missing AQI Values:** Một phần hoặc toàn bộ bản ghi trong nhóm không có giá trị AQI.

Ở DQ-008, `duplicated()` chỉ đánh dấu những lần xuất hiện sau lần đầu của mỗi khóa. Để so sánh AQI giữa các bản ghi cùng khóa, chúng ta dùng `duplicated(keep=False)` để lấy cả bản ghi đầu tiên. Một nhóm có thể vừa thiếu AQI ở một số bản ghi vừa có các giá trị AQI mâu thuẫn ở những bản ghi khác.

```python
duplicate_members = (
    usable
    & keys.duplicated(keep=False)
)

duplicate_data = keys.loc[
    duplicate_members
].copy()

duplicate_data["aqi_value"] = (
    numeric_aqi.loc[duplicate_members]
)

duplicate_groups = (
    duplicate_data
    .groupby(["station_id", "observation_time"])
    .agg(
        records=("aqi_value", "size"),
        available_aqi=("aqi_value", "count"),
        distinct_aqi=("aqi_value", "nunique")
    )
    .reset_index()
)

duplicate_groups["missing_aqi"] = (
    duplicate_groups["records"]
    - duplicate_groups["available_aqi"]
)

duplicate_groups["matching_aqi"] = (
    duplicate_groups["available_aqi"].ge(2)
    & duplicate_groups["distinct_aqi"].eq(1)
)

duplicate_groups["conflicting_aqi"] = (
    duplicate_groups["distinct_aqi"].gt(1)
)

duplicate_groups["partial_missing_aqi"] = (
    duplicate_groups["available_aqi"].gt(0)
    & duplicate_groups["missing_aqi"].gt(0)
)
# ... Xem mã nguồn đầy đủ ở Phụ lục.
```

Có 555 bản ghi thuộc 50 nhóm khóa trùng, tương ứng với 505 lần xuất hiện dư. Riêng trạm `13015` có 72 bản ghi cùng thời điểm `2021-04-27 08:00:00 UTC` và cùng giá trị AQI. Nếu tính trung bình trực tiếp, quan sát này sẽ được tính 72 lần.

Trong 50 nhóm, một nhóm có các giá trị AQI mâu thuẫn và một nhóm chỉ thiếu AQI ở một phần bản ghi. Để xem có thể giữ lại một bản ghi đại diện cho mỗi nhóm hay không, chúng ta đối chiếu các giá trị AQI tại cùng trạm và thời điểm.

| Station ID | Observation Time (UTC) | Records | AQI Values | Issue |
|---|---|---:|---|---|
| 12957 | 2021-05-13 10:00:00 | 2 | 30, 51 | Conflicting AQI |
| 13250 | 2021-05-13 11:00:00 | 2 | 1, NA | Partially Missing AQI |

Hai nhóm trên cho thấy những bản ghi cùng khóa không nhất thiết mang thông tin tương đương. Tại trạm 12957, việc giữ lại tùy ý một trong hai bản ghi sẽ làm thay đổi giá trị AQI đại diện cho quan sát. Trong khi đó, tại trạm 13250, một bản ghi cung cấp giá trị AQI mà bản ghi còn lại không có.

Mức độ ưu tiên (*Priority*) cho biết vấn đề nào cần điều tra trước. Dù DQ-003 có Quality Gap lớn nhất, chúng ta cần xác định trạm và thời điểm của từng quan sát trước khi kiểm tra trùng khóa và tính tỷ lệ thiếu AQI theo trạm.

| Priority | Rules | Rationale |
|---:|---|---|
| 1 | DQ-001, DQ-002 | Thiếu thông tin định danh khiến 793 bản ghi không thể được xác định theo grain trạm – thời điểm. |
| 2 | DQ-008 | Các quan sát trùng khóa có thể làm sai lệch kết quả tổng hợp hoặc gây mâu thuẫn về giá trị đo. |
| 3 | DQ-003 | Tình trạng thiếu AQI làm giảm độ bao phủ dữ liệu và ảnh hưởng đến khả năng phân tích tại từng trạm. |

#### Root Cause Analysis and Data Lineage

Một giá trị AQI có thể đã thiếu trong CSV hoặc bị mất khi chuyển kiểu dữ liệu. Để kiểm tra hai giả thuyết này, chúng ta cần tìm bước đầu tiên mà giá trị đó bị thiếu.

**Root Cause Analysis (RCA)**

> Là quá trình điều tra nhằm xác định nguyên nhân dẫn đến một vấn đề dựa trên những bằng chứng có thể kiểm chứng.

Từ kết quả DQ-003, chúng ta lần ngược qua bước chuẩn bị dữ liệu về CSV. Muốn so sánh đúng bản ghi, chúng ta cần biết dữ liệu đã đi qua những bước nào và mỗi bước đã thay đổi cột `AQI index` ra sao.

**Data Lineage**

> Là thông tin mô tả nguồn gốc và các bước di chuyển, biến đổi mà dữ liệu đã trải qua.

Trong notebook, bước chuẩn bị dữ liệu giữ nguyên thứ tự và chỉ mục các dòng nên chúng ta có thể dùng `issues["DQ-003"]` để chọn các dòng tương ứng trong CSV. Khi đọc lại CSV, chúng ta giữ cả chuỗi rỗng để đếm riêng từng cách biểu diễn giá trị thiếu.

```python
raw_aqi_values = (
    raw.loc[issues["DQ-003"], "AQI index"]
    .str.strip()
    .value_counts(dropna=False)
)
```

Sau khi bỏ khoảng trắng ở hai đầu, có 797 chuỗi rỗng và 517 dấu `-`. Cả 1.314 giá trị AQI đã thiếu từ đầu vào. Với các quan sát trùng khóa, chúng ta cũng kiểm tra mã trạm và thời điểm trong CSV để xem liệu việc chuẩn hóa thời gian về UTC có khiến các bản ghi khác nhau mang cùng một khóa hay không.

| Record Index | Station ID | Data Time S | Data Time Tz |
|---:|---:|---|---|
| 591 | 1584 | 2021-03-03 09:00:00 | +07:00 |
| 614 | 1584 | 2021-03-03 09:00:00 | +07:00 |
| 637 | 1584 | 2021-03-03 09:00:00 | +07:00 |

Các bản ghi trên đã có cùng mã trạm và thời điểm quan sát ngay trong CSV. Kết quả truy vết xác định rằng tình trạng trùng khóa của nhóm này đã tồn tại trong dữ liệu nguồn trước khi thời gian quan sát được chuẩn hóa về UTC.

### 3.4. Data Cleansing and Remediation

Khi các bản ghi cùng khóa có cùng giá trị AQI, chúng ta có thể giữ một bản ghi đại diện. Nếu các giá trị mâu thuẫn, việc chọn tùy ý một bản ghi có thể làm sai lệch kết quả phân tích.

**Data Cleansing**

> Là quá trình xử lý các giá trị thiếu, không hợp lệ, không nhất quán hoặc trùng lặp nhằm cải thiện chất lượng dữ liệu.

Loại bỏ bản ghi dư giúp mỗi quan sát chỉ được tính một lần. Nếu hệ thống nguồn tiếp tục gửi cùng một quan sát nhiều lần, chúng ta còn cần tìm nguyên nhân và điều chỉnh quy trình thu thập để tránh lặp lại vấn đề ở batch sau.

**Data Quality Remediation**

> Là quá trình khắc phục các vấn đề chất lượng dữ liệu, bao gồm xử lý những sai sót hiện có và giải quyết nguyên nhân nhằm ngăn vấn đề tái diễn.

#### Data Quality Remediation Strategies

Tùy thuộc vào đặc điểm của vấn đề và yêu cầu sử dụng dữ liệu, chúng ta có thể áp dụng những phương pháp xử lý khác nhau:

- **Standardization:** Chuẩn hóa kiểu dữ liệu, định dạng và cách biểu diễn theo các Data Standards đã xác định.
- **Missing Value Treatment:** Bổ sung giá trị từ nguồn đáng tin cậy, ước tính khi phù hợp, giữ nguyên giá trị thiếu hoặc loại bỏ bản ghi.
- **Deduplication:** Xác định và xử lý các bản ghi đại diện cho cùng một thực thể hoặc quan sát.
- **Data Correction:** Điều chỉnh những giá trị sai hoặc không hợp lệ dựa trên thông tin có thể kiểm chứng.
- **Data Quarantine:** Cách ly các bản ghi có vấn đề cần được điều tra hoặc xử lý thêm.

Một biện pháp khắc phục có thể cải thiện khía cạnh chất lượng này nhưng ảnh hưởng đến khía cạnh khác. Chẳng hạn, loại bỏ các bản ghi thiếu giá trị có thể làm tăng Completeness Rate của dữ liệu còn lại nhưng làm giảm độ bao phủ dữ liệu, trong khi việc ước tính giá trị thiếu có thể ảnh hưởng đến Accuracy.

Với Air Quality Dataset, nếu loại bỏ mọi quan sát thiếu AQI, chúng ta sẽ mất cả thông tin về những lần trạm có ghi nhận dữ liệu nhưng thiếu chỉ số này. Vì vậy, quyết định giữ hay loại một bản ghi còn phụ thuộc vào khóa quan sát và các bản ghi khác cùng khóa.

| Issue | Remediation Strategy | Rationale |
|---|---|---|
| Không xác định được mã trạm hoặc thời điểm quan sát | Cách ly bản ghi | Không thể xác định quan sát theo grain mong muốn. |
| Trùng khóa với các giá trị AQI giống nhau | Giữ một bản ghi đại diện | Tránh tính cùng một quan sát nhiều lần. |
| Trùng khóa với AQI thiếu một phần, không có mâu thuẫn | Ưu tiên bản ghi có AQI | Tận dụng giá trị hiện có trong dữ liệu nguồn. |
| Trùng khóa với các giá trị AQI mâu thuẫn | Cách ly toàn bộ nhóm | Chưa có căn cứ để xác định giá trị đại diện. |
| Quan sát có khóa hợp lệ nhưng thiếu AQI | Giữ nguyên giá trị thiếu | Bảo toàn thông tin định danh của quan sát. |

#### Implementing Data Quality Remediation

Trong `notebooks/air_quality_remediation.ipynb`, chúng ta dùng mã trạm và thời điểm đã chuẩn hóa làm khóa quan sát. Những bản ghi không có khóa hợp lệ và những nhóm cùng khóa có nhiều giá trị AQI khác nhau được đưa vào `quarantine` kèm lý do cách ly.

```python
key_columns = ["_station_id", "_observation_time"]
usable = prepared[key_columns].notna().all(axis=1)

invalid_keys = prepared.loc[~usable].copy()

candidates = prepared.loc[usable].copy()

candidates["_aqi_numeric"] = pd.to_numeric(
    candidates["AQI index"].str.replace(",", "", regex=False),
    errors="coerce"
)

conflicting = (
    candidates
    .groupby(key_columns)["_aqi_numeric"]
    .transform("nunique")
    .gt(1)
)

conflicting_records = (
    candidates.loc[conflicting]
    .drop(columns="_aqi_numeric")
)

quarantine = pd.concat([
    invalid_keys.assign(
        reason="Unusable observation key"
    ),
    conflicting_records.assign(
        reason="Conflicting AQI values"
    )
]).sort_index()
```

Ở trạm `13250`, chúng ta muốn giữ bản ghi có AQI bằng 1 trong hai bản ghi cùng khóa. Vì vậy, trước khi loại trùng, chúng ta xếp những bản ghi có AQI lên trước. Với `kind="stable"`, các bản ghi có cùng giá trị `_has_aqi` giữ nguyên thứ tự ban đầu. Nếu cả nhóm cùng thiếu AQI hoặc có cùng giá trị AQI, chúng ta giữ bản ghi đầu tiên cùng các thuộc tính của nó.

[Data Quality Remediation Example (PDF)](images/data-quality-remediation-example.pdf)

```python
non_conflicting = candidates.loc[~conflicting].copy()

non_conflicting["_has_aqi"] = (
    non_conflicting["_aqi_numeric"].notna()
)

cleaned = (
    non_conflicting
    .sort_values(
        "_has_aqi",
        ascending=False,
        kind="stable"
    )
    .drop_duplicates(subset=key_columns)
    .sort_index()
    .drop(columns=["_aqi_numeric", "_has_aqi"])
)

redundant = non_conflicting.loc[
    ~non_conflicting.index.isin(cleaned.index)
]
```

Sau khi xử lý, mỗi bản ghi đầu vào thuộc một trong ba nhóm gồm bản ghi được giữ lại, bản ghi dư bị loại bỏ và bản ghi được cách ly. Với nhóm cách ly, chúng ta thống kê riêng từng lý do để biết những trường hợp nào cần kiểm tra thêm.

| Record Disposition | Records |
|---|---:|
| Input records | 3.415 |
| Quarantined (unusable key) | 793 |
| Quarantined (conflicting AQI) | 2 |
| Removed redundant records | 504 |
| **Remediated records** | **2.116** |

Ở mục 3.3, chúng ta đếm được 505 lần xuất hiện dư nhưng chỉ loại bỏ 504 bản ghi trùng. Tại trạm `12957`, hai bản ghi cùng thời điểm `2021-05-13 10:00:00 UTC` có AQI lần lượt là 30 và 51. Cả hai được cách ly nên bản ghi thứ hai không được tính vào nhóm loại bỏ. Để kiểm tra tổng số bản ghi sau khi phân nhóm, chúng ta cộng số bản ghi của cả ba nhóm và so sánh với đầu vào.

```python
assert len(prepared) == (
    len(quarantine)
    + len(redundant)
    + len(cleaned)
)
```

Tổng số bản ghi khớp với 3.415 bản ghi đầu vào. Notebook lưu 2.116 quan sát được giữ lại vào `air_quality_remediated.csv` và 795 bản ghi cần kiểm tra thêm vào `air_quality_quarantine.csv`.

#### Data Quality Reassessment

Sau khi loại trùng, chúng ta cần kiểm tra xem mỗi khóa trạm và thời điểm đã xuất hiện đúng một lần hay chưa. Vì chúng ta vẫn giữ các quan sát có khóa hợp lệ nhưng thiếu AQI, tỷ lệ Completeness cũng cần được tính lại trên 2.116 quan sát còn lại.

**Data Quality Reassessment**

> Là quá trình đánh giá lại chất lượng dữ liệu sau khi áp dụng các biện pháp khắc phục.

Để so sánh trên cùng một batch, notebook tính lại Baseline từ `prepared` rồi áp dụng cùng tám quy tắc và ngưỡng đánh giá cho `cleaned`. Chúng ta ghép hai kết quả theo `rule_id` và lấy tỷ lệ sau xử lý trừ tỷ lệ ban đầu.

```python
after_rows = assess(cleaned)

after = pd.DataFrame(after_rows)
baseline = pd.DataFrame(assess(prepared))
comparison = baseline.merge(
    after,
    on="rule_id",
    suffixes=("_before", "_after")
)

comparison["improvement_pp"] = (
    comparison["metric_pct_after"]
    - comparison["metric_pct_before"]
).round(2)
```

Cột Change cho biết mức thay đổi theo điểm phần trăm, còn Status là kết quả sau xử lý. Khi so sánh, chúng ta cần lưu ý số bản ghi thuộc phạm vi kiểm tra có thể thay đổi.

| Rule ID | Before | After | Change (pp) | Status |
|---|---:|---:|---:|---|
| DQ-001 | 76,78% | 100% | +23,22 | PASS |
| DQ-002 | 76,78% | 100% | +23,22 | PASS |
| DQ-003 | 61,52% | 77,22% | +15,70 | FAIL |
| DQ-004 | 100% | 100% | 0 | PASS |
| DQ-005 | 100% | 100% | 0 | PASS |
| DQ-006 | 100% | 100% | 0 | PASS |
| DQ-007 | 100% | 100% | 0 | PASS |
| DQ-008 | 80,74% | 100% | +19,26 | PASS |

Sau xử lý, bảy trong tám quy tắc đạt yêu cầu. DQ-001, DQ-002 và DQ-008 chuyển từ `FAIL` sang `PASS` sau khi chúng ta cách ly các bản ghi không có khóa hợp lệ và xử lý các nhóm trùng khóa.

Với DQ-003, tỷ lệ quan sát có AQI tăng từ 61,52% (2.101/3.415) lên 77,22% (1.634/2.116) dù chúng ta không điền thêm giá trị AQI nào. Mức tăng 15,70 điểm phần trăm đến từ sự thay đổi thành phần của tập dữ liệu. Chúng ta vẫn giữ 482 quan sát thiếu AQI để theo dõi tình trạng thiếu dữ liệu theo trạm và thời gian. Khi tính AQI trung bình, chỉ những quan sát có giá trị AQI mới tham gia vào phép tính.

## 4. Data Quality Assurance in Data Pipelines

Ở chương trước, chúng ta đã đánh giá và khắc phục các vấn đề chất lượng trên Air Quality Dataset. Tuy nhiên, kết quả đó chỉ phản ánh chất lượng dữ liệu tại thời điểm đánh giá. Khi dữ liệu tiếp tục được tiếp nhận và biến đổi, những vấn đề tương tự hoặc các sai sót mới vẫn có thể phát sinh. Vì vậy, việc kiểm soát chất lượng cần trở thành một phần của Data Pipeline, thay vì chỉ được thực hiện thông qua các hoạt động đánh giá và khắc phục riêng lẻ.

Việc thiết lập các quy trình để dữ liệu được kiểm tra ở những bước phù hợp, dựa trên các tiêu chí đã xác định và có cách xử lý khi không đáp ứng yêu cầu được gọi là **Data Quality Assurance (DQA)**. Trong các quy trình đó, việc trực tiếp kiểm tra dữ liệu, phát hiện những trường hợp không đạt yêu cầu và áp dụng các biện pháp phù hợp là các hoạt động kiểm soát chất lượng dữ liệu được gọi là **Data Quality Control (DQC)**. Chúng ta sẽ sử dụng lại các quy tắc và phép kiểm tra từ chương 3, đưa chúng vào Data Pipeline theo kiến trúc dưới đây.

[Data Quality Assurance in Data Pipelines Architecture (PDF)](images/data-quality-assurance-architecture.pdf)

### 4.1. Data Validation and Testing

Ở chương 2, chúng ta đã xác định các Data Quality Rules cho Air Quality Dataset, trong đó mỗi quan sát phải có mã trạm, thời điểm quan sát và không trùng tổ hợp hai trường này. Khi dữ liệu được tiếp nhận hoặc biến đổi, chúng ta cần thực hiện Data Validation để kiểm tra các điều kiện đó trên dữ liệu thực tế.

**Data Validation**

> Là quá trình xác minh dữ liệu có đáp ứng các điều kiện đã xác định hay không.

Một Rule có thể cần được kiểm tra nhiều lần khi dữ liệu mới xuất hiện hoặc sau khi dữ liệu được xử lý. Để duy trì Data Validation qua những lần chạy này, chúng ta cần tổ chức Data Quality Testing dựa trên các phép kiểm tra có thể tái sử dụng. Ở mục 3.2, chúng ta đã triển khai các Rules thành Expectations của Great Expectations (GX) và sử dụng lại chúng trong Reassessment ở mục 3.4.

**Data Quality Testing**

> Là hoạt động thiết kế và thực thi các phép thử nhằm đánh giá mức độ đáp ứng các yêu cầu chất lượng dữ liệu.

Tùy theo điều kiện cần đánh giá, chúng ta có thể sử dụng những kỹ thuật kiểm tra sau:

| Technique | Description | Example |
|---|---|---|
| **Schema & Data Type** | Kiểm tra cấu trúc và kiểu dữ liệu | `station_id` có kiểu số nguyên. |
| **Completeness** | Phát hiện giá trị thiếu | `observation_time` không được NULL. |
| **Uniqueness** | Phát hiện giá trị hoặc tổ hợp khóa trùng lặp | Không trùng tổ hợp `station_id` và `observation_time`. |
| **Range & Accepted Values** | Kiểm tra giá trị thuộc phạm vi hoặc tập giá trị được phép | Vĩ độ của trạm nằm trong khoảng -90 đến 90 độ. |
| **Referential Integrity** | Kiểm tra tính toàn vẹn của các mối quan hệ giữa các bảng | Nếu có bảng thông tin trạm, mã trạm trong bảng quan sát phải tồn tại trong bảng này. |
| **Business Rules** | Kiểm tra các điều kiện liên quan đến nghiệp vụ | UTC offset trong hai trường thời gian phải thống nhất nếu cả hai cùng chứa thông tin này. |

Kiểm tra `observation_time` không bị NULL chưa cho biết thời điểm đã được chuyển đúng từ giờ địa phương sang UTC hay chưa. Ngay cả khi logic chuyển đổi chính xác, các bước trong Data Pipeline vẫn có thể thực thi sai trình tự. Với cùng một tình huống chuẩn hóa thời gian, chúng ta cần phân biệt ba đối tượng kiểm thử:

- **Data Quality Testing:** Kiểm tra dữ liệu sau biến đổi, xác nhận `observation_time` không bị NULL và có kiểu dữ liệu phù hợp.
- **Transformation Testing:** Kiểm thử logic chuyển đổi, xác nhận `2021-05-13 17:00:00+07:00` được chuyển thành `2021-05-13 10:00:00 UTC`.
- **Pipeline Testing:** Kiểm thử hoạt động của quy trình, xác nhận bước kiểm tra chất lượng sử dụng kết quả của bước biến đổi vừa hoàn thành.

[Three Levels of Testing (PDF)](images/three-levels-of-testing.pdf)

#### Implementing Data Quality Tests

Chúng ta sử dụng **dbt (data build tool)** để tổ chức các phép biến đổi dữ liệu bằng SQL. Trong dbt, mỗi **SQL model** là một truy vấn xác định cách tạo ra bảng hoặc view từ dữ liệu đã có. Bên cạnh các models, dbt còn hỗ trợ định nghĩa các phép kiểm tra chất lượng dữ liệu thông qua **dbt Data Tests**.

Cả Great Expectations (GX) và dbt Data Tests đều có thể thực hiện nhiều phép kiểm tra tương tự nhau, nhưng cách triển khai phụ thuộc vào nơi dữ liệu đang được xử lý. Với Pandas DataFrame như ở chương 3, GX có thể kiểm tra trực tiếp bằng Python, trong khi dbt cần dữ liệu có thể truy vấn bằng SQL. Đối với các models trong database, GX cũng có thể thực hiện Validation thông qua SQL Data Source nhưng cần cấu hình kết nối và thực thi riêng, còn dbt Data Tests được khai báo bằng YAML hoặc SQL ngay trong dbt project và có thể chạy cùng quá trình tạo model thông qua `dbt build`.

[GX and dbt Validation Workflows (PDF)](images/gx-dbt-validation-workflows.pdf)

dbt hỗ trợ hai loại Data Tests:

- **Generic Data Tests:** Các phép kiểm tra có thể sử dụng lại cho nhiều model hoặc cột. Cùng một test `not_null` có thể áp dụng cho `station_id`, `observation_time` hoặc những cột khác cần kiểm tra giá trị NULL. dbt cung cấp sẵn bốn Generic Tests là `not_null`, `unique`, `accepted_values` và `relationships`.
- **Singular Data Tests:** Các truy vấn SQL kiểm tra một điều kiện cụ thể, như tính duy nhất của tổ hợp mã trạm và thời điểm quan sát.

Cả hai loại đều sử dụng truy vấn SQL để tìm những dòng vi phạm điều kiện kiểm tra. Theo cấu hình mặc định, phép kiểm tra đạt khi truy vấn không trả về dòng nào.

**Preparing the dbt Model**

Để thực hiện các truy vấn SQL mà dbt tạo ra từ các models và tests, chúng ta cần một Query Engine. Trong bài thực hành này, chúng ta lựa chọn DuckDB vì công cụ này được tối ưu cho các tác vụ phân tích (OLAP) và có thể chạy trực tiếp trên máy mà không cần thiết lập database server.

Chúng ta chuyển vào thư mục `air_quality_dq` để chạy các lệnh dbt. Tại đây, dbt sử dụng adapter `dbt-duckdb` để kết nối với DuckDB theo cấu hình được khai báo trong `profiles.yml`.

```yaml
air_quality_dq:
  target: dev
  outputs:
    dev:
      type: duckdb
      path: air_quality_41.duckdb
      schema: main
      threads: 1
```

Sau khi xác nhận tên profile `air_quality_dq` khớp với thuộc tính `profile` trong `dbt_project.yml`, chúng ta nạp dữ liệu từ `air_quality_remediated.csv` vào DuckDB để chạy các phép kiểm tra bằng dbt.

```bash
python load_input.py
```

DuckDB đọc 2.116 bản ghi sau Remediation với `all_varchar = true` để giữ các giá trị ở dạng chuỗi cho đến khi dbt chuyển đổi kiểu dữ liệu.

Từ bảng `input.air_quality_remediated`, chúng ta tạo model `stg_air_quality` với ba trường:

| Column | Input Column | Transformation |
|---|---|---|
| `station_id` | `_station_id` | Chuyển thành số nguyên |
| `observation_time` | `_observation_time` | Chuyển sang kiểu TIMESTAMPTZ |
| `aqi_index` | `AQI index` | Chuyển thành số, giữ NULL khi thiếu |

Trong `models/sources.yml`, chúng ta khai báo bảng đầu vào dưới dạng **Source** để dbt có thể truy vết dữ liệu từ bảng này đến `stg_air_quality`.

```yaml
version: 2

sources:
  - name: air_quality_input
    schema: input
    tables:
      - name: air_quality_remediated
```

Trong `models/stg_air_quality.sql`, chúng ta chuyển mã trạm sang số nguyên, thời điểm quan trắc sang kiểu `TIMESTAMPTZ` và AQI sang số thực.

```sql
SELECT
    TRY_CAST("_station_id" AS BIGINT)
        AS station_id,

    TRY_CAST("_observation_time" AS TIMESTAMPTZ)
        AS observation_time,

    TRY_CAST(
        NULLIF(
            REPLACE(TRIM("AQI index"), ',', ''),
            ''
        ) AS DOUBLE
    ) AS aqi_index

FROM {{ source(
    'air_quality_input',
    'air_quality_remediated'
) }}
```

Hàm `source()` cho dbt biết `stg_air_quality` lấy dữ liệu từ bảng `input.air_quality_remediated` đã khai báo trong `sources.yml`. Khi gặp giá trị không chuyển đổi được, `CAST` có thể khiến truy vấn gặp lỗi, còn `TRY_CAST` trả về `NULL`. Vì vậy, ngay cả khi một trường đã có giá trị trong CSV, chúng ta vẫn cần kiểm tra Completeness sau khi chuyển kiểu dữ liệu.

**Defining dbt Data Tests**

Trong `models/schema.yml`, chúng ta dùng Generic Test `not_null` để kiểm tra Completeness của ba cột `station_id`, `observation_time` và `aqi_index` trong `stg_air_quality`.

```yaml
version: 2

models:
  - name: stg_air_quality
    columns:
      - name: station_id
        data_tests:
          - not_null

      - name: observation_time
        data_tests:
          - not_null

      - name: aqi_index
        data_tests:
          - not_null
```

Khi chạy, dbt tạo truy vấn SQL để tìm các bản ghi có giá trị NULL tại từng cột. Với `aqi_index`, điều kiện kiểm tra tương ứng là:

```sql
SELECT *
FROM stg_air_quality
WHERE aqi_index IS NULL
```

Để kiểm tra Uniqueness của tổ hợp `station_id` và `observation_time`, chúng ta sử dụng Singular Test trong file `tests/assert_unique_station_time.sql`:

```sql
SELECT
    station_id,
    observation_time,
    COUNT(*) AS duplicate_count

FROM {{ ref('stg_air_quality') }}

GROUP BY
    station_id,
    observation_time

HAVING COUNT(*) > 1
```

Hàm `ref()` tham chiếu đến model `stg_air_quality` và giúp dbt xác định quan hệ phụ thuộc giữa model và test. Mỗi dòng do truy vấn trả về đại diện cho một nhóm khóa trùng. Nếu một tổ hợp xuất hiện ba lần, test ghi nhận một nhóm vi phạm thay vì hai bản ghi dư.

Bốn Data Tests trên áp dụng các yêu cầu về Completeness và Uniqueness từ Data Quality Specification nhưng kiểm tra dữ liệu sau biến đổi. Với `observation_time`, test `not_null` xác nhận cột thời gian trong model không bị thiếu, còn Rule DQ-002 kiểm tra dữ liệu đầu vào có đủ thông tin thời gian và UTC offset hay không.

**Verifying Data Quality Check Logic**

Các phép kiểm tra chất lượng cũng có thể chứa lỗi logic. Nếu chỉ kiểm tra tính duy nhất của `station_id`, chúng ta sẽ đánh dấu nhầm những quan sát hợp lệ tại cùng một trạm nhưng khác thời điểm. Để kiểm chứng điều kiện phát hiện khóa trùng, chúng ta tạo một truy vấn mẫu sử dụng cùng logic `GROUP BY` và `HAVING` như Singular Test, sau đó chạy trên các trường hợp dữ liệu hợp lệ và vi phạm:

| Case | Input | Expected Status |
|---|---|---|
| A | Hai quan sát cùng trạm, khác thời điểm | PASS |
| B | Hai quan sát khác trạm, cùng thời điểm | PASS |
| C | Hai quan sát cùng trạm, cùng thời điểm | FAIL |

Trong DuckDB, chúng ta dùng `case_id` để kiểm tra riêng từng trường hợp. Nếu bỏ `case_id` khỏi `GROUP BY`, các quan sát ở hai trường hợp khác nhau có thể bị tính là trùng.

```sql
WITH sample(
    case_id, station_id, observation_time
) AS (
    VALUES
        ('A', 1, '2021-01-01 00:00:00'),
        ('A', 1, '2021-01-01 01:00:00'),
        ('B', 1, '2021-01-01 00:00:00'),
        ('B', 2, '2021-01-01 00:00:00'),
        ('C', 1, '2021-01-01 00:00:00'),
        ('C', 1, '2021-01-01 00:00:00')
)

SELECT
    case_id,
    station_id,
    observation_time,
    COUNT(*) AS duplicate_count
FROM sample
GROUP BY
    case_id,
    station_id,
    observation_time
HAVING COUNT(*) > 1
```

Kết quả mong đợi:

| case_id | station_id | observation_time | duplicate_count |
|---|---:|---|---:|
| C | 1 | 2021-01-01 00:00:00 | 2 |

Truy vấn chỉ trả về trường hợp C, đúng với kết quả mong đợi từ ba tình huống đã xác định.

Với những phép kiểm tra theo khoảng giá trị, dữ liệu thử còn cần bao gồm các trường hợp biên (Boundary Cases). Nếu vĩ độ hợp lệ từ -90 đến 90 độ, phép kiểm tra phải chấp nhận giá trị 90 nhưng từ chối giá trị 90,1.

**Executing and Interpreting Test Results**

Chúng ta tạo bảng `stg_air_quality` rồi kiểm tra Completeness và Uniqueness trên bảng vừa tạo.

```bash
dbt run --select stg_air_quality --profiles-dir .
dbt test --select stg_air_quality --profiles-dir .
```

Kết quả dự kiến dựa trên Reassessment ở mục 3.4:

| Test | Expected Status | Expected Failures |
|---|---|---:|
| `not_null` – `station_id` | PASS | 0 |
| `not_null` – `observation_time` | PASS | 0 |
| `not_null` – `aqi_index` | FAIL | 482 bản ghi |
| `assert_unique_station_time` | PASS | 0 nhóm khóa |

Ở mục 3.4, chúng ta giữ lại 482 quan sát thiếu AQI vì chưa có căn cứ để bổ sung giá trị. Việc Remediation tuân theo phương án đã lựa chọn không đồng nghĩa mọi yêu cầu chất lượng đều được đáp ứng, nên test `not_null` trên `aqi_index` dự kiến FAIL. Nếu số vi phạm thực tế lớn hơn 482, cần xem xét những giá trị không thiếu trước biến đổi nhưng trở thành NULL do `TRY_CAST`.

Khi đọc kết quả dbt Data Tests, cần phân biệt các trạng thái:

| Status | Description |
|---|---|
| **PASS** | Dữ liệu đáp ứng tiêu chí kiểm tra. |
| **FAIL** | Phép kiểm tra thực thi thành công nhưng dữ liệu không đáp ứng tiêu chí chấp nhận. |
| **ERROR** | Phép kiểm tra gặp lỗi thực thi, như lỗi SQL hoặc kết nối. |
| **WARN** | Kết quả thỏa mãn điều kiện cảnh báo theo cấu hình. |
| **SKIPPED** | Phép kiểm tra không được thực thi. |

Theo cấu hình mặc định, khi có test FAIL, `dbt test` trả về mã thoát (Exit Code) khác 0 để chương trình gọi lệnh nhận biết có phép kiểm tra không đạt. Các kết quả đã thực thi vẫn được ghi lại để phục vụ việc xem xét.

**Saving Data Quality Test Results**

Khi cùng một phép kiểm tra được thực thi qua nhiều lần xử lý, kết quả có thể thay đổi theo dữ liệu và logic biến đổi. Chúng ta cần một Quality Results Store để lưu lịch sử kiểm tra, từ đó xác định những vấn đề đã được khắc phục hoặc mới phát sinh mà không phụ thuộc vào kết quả của lần chạy gần nhất.

**Quality Results Store**

> Là nơi lưu trữ kết quả kiểm tra chất lượng dữ liệu cùng các thông tin về quy tắc, phạm vi, tiêu chí và lần thực thi tương ứng.

Ở chương 3, chúng ta đã lưu kết quả Assessment và Reassessment dưới dạng JSON trong thư mục `results/`. Thư mục này tiếp tục lưu kết quả từ dbt, được trích xuất từ hai **dbt Artifacts** trong thư mục `target/`:

- **`run_results.json`:** Chứa trạng thái, số vi phạm và thông tin thực thi của các tests.
- **`manifest.json`:** Chứa định nghĩa các models, tests, cấu hình và quan hệ phụ thuộc trong dbt project.

Mỗi lần chạy dbt có một `invocation_id`. Vì dbt có thể ghi đè các file trong `target/`, `save_dbt_results.py` kiểm tra xem `run_results.json` và `manifest.json` có cùng `invocation_id` trước khi lưu kết quả.

```python
# ... Xem mã nguồn đầy đủ ở Phụ lục.
run_id = run["metadata"]["invocation_id"]

if manifest["metadata"]["invocation_id"] != run_id:
    raise ValueError("Artifacts belong to different runs")
```

Mỗi file JSON lưu kết quả của một lần chạy cùng các thông tin giúp chúng ta so sánh giữa các lần kiểm tra.

- **`test_id`:** Định danh phép kiểm tra trong dbt, có thể đối chiếu với Manifest của cùng lần chạy.
- **`failure_unit`:** Đơn vị đo số vi phạm, như số bản ghi chứa NULL hoặc số nhóm khóa trùng.
- **`criteria`:** Cấu hình tính số vi phạm và xác định trạng thái kiểm tra.
- **`generated_at`:** Thời điểm tạo artifact.
- **`rule_definition_version`:** Nhãn phiên bản quy tắc được gán thủ công, cần cập nhật khi định nghĩa test thay đổi.

Sau `dbt test` hoặc `dbt build`, chúng ta lưu kết quả trước khi chạy lệnh dbt tiếp theo, kể cả khi có test `FAIL`.

```bash
python save_dbt_results.py
```
![dbt Staging Test Results](images/dbt-staging-test-results.png)

*Figure: Data Quality Test Results for stg_air_quality.*

Kết quả thực thi cho thấy 3/4 tests trên model `stg_air_quality` đạt yêu cầu. Test `not_null` trên cột `aqi_index` phát hiện 482 bản ghi thiếu giá trị AQI, phù hợp với kết quả Reassessment ở mục 3.4.


### 4.2. Data Quality Pipeline Integration

Ở mục 4.1, phép kiểm tra `not_null` trên cột `aqi_index` phát hiện 482 quan sát thiếu AQI. Nếu loại bỏ những quan sát này, chúng ta sẽ mất thông tin về thời điểm và trạm ghi nhận tình trạng thiếu AQI. Khi tích hợp các phép kiểm tra vào Data Pipeline, chúng ta cần xác định những vi phạm nào cho phép tiếp tục xử lý và những vi phạm nào buộc pipeline phải dừng trước khi tiếp nhận hoặc công bố dữ liệu.

#### Data Quality Checks in Data Pipelines

Các vấn đề chất lượng có thể xuất phát từ Source System (hệ thống nguồn) hoặc phát sinh trong quá trình nạp, biến đổi và lưu trữ dữ liệu. Giả sử chúng ta bổ sung một bảng thông tin trạm vào Air Quality Dataset. Nếu bảng này chứa nhiều bản ghi cho cùng một `station_id`, phép Join với bảng quan sát có thể khiến một quan sát xuất hiện nhiều lần trong kết quả, làm vi phạm Data Grain đã xác định.

Tùy thuộc vào đặc điểm và yêu cầu chất lượng của dữ liệu tại từng giai đoạn, chúng ta có thể bố trí các phép kiểm tra như sau:

| Stage | Purpose | Example Checks |
|---|---|---|
| Pre-ingestion | Phát hiện các vấn đề chất lượng trước khi nạp dữ liệu vào hệ thống. | Schema, Data Type, Completeness, Uniqueness. |
| Post-transformation | Kiểm tra dữ liệu sau biến đổi có đáp ứng các yêu cầu chất lượng của model hay không. | Uniqueness, Referential Integrity, Business Rules. |
| Pre-publication | Kiểm tra dữ liệu có đáp ứng các tiêu chí chấp nhận trước khi đưa vào sử dụng hay không. | Completeness, Consistency, Data Reconciliation. |

Việc lựa chọn vị trí kiểm tra cần dựa trên nơi vấn đề có thể phát sinh và thời điểm có đủ thông tin để đánh giá. Một yêu cầu như Uniqueness có thể cần được kiểm tra cả ở đầu vào và sau phép Join, trong khi tính nhất quán giữa dữ liệu tổng hợp và dữ liệu chi tiết chỉ có thể được đánh giá sau khi kết quả tổng hợp đã hình thành.

#### Data Quality Design Strategies

Từ việc xác định các giai đoạn cần kiểm tra, chúng ta có thể tổ chức các hoạt động kiểm soát chất lượng trong Data Pipeline nhằm phát hiện vấn đề sớm nhất có thể, đồng thời kiểm soát việc đưa dữ liệu vào sử dụng. Hai chiến lược bổ trợ cho nhau trong thiết kế này là Shift-left Data Quality và Write-Audit-Publish (WAP).

[Shift-left Data Quality and Write-Audit-Publish (WAP) (PDF)](images/shift-left-data-quality-wap.pdf)

**Shift-left Data Quality**

> Là cách tiếp cận đưa các hoạt động kiểm tra và kiểm soát chất lượng về những giai đoạn sớm hơn trong vòng đời dữ liệu.

Phát hiện và xử lý các vấn đề chất lượng gần nơi chúng phát sinh giúp hạn chế ảnh hưởng đến các bước downstream và giảm phạm vi dữ liệu cần xử lý lại. Shift-left không chỉ giới hạn ở việc kiểm tra dữ liệu đầu vào. Chẳng hạn, nếu đã có đủ thông tin để đánh giá một Business Rule sau bước chuẩn hóa dữ liệu, chúng ta có thể thực hiện phép kiểm tra ngay tại đó thay vì chờ đến khi xây dựng các model tổng hợp.

Tuy nhiên, ngay cả khi dữ liệu đáp ứng yêu cầu chất lượng tại một giai đoạn, sai sót vẫn có thể phát sinh trong các bước xử lý tiếp theo. Nếu kết quả cuối cùng được ghi trực tiếp vào các bảng mà Data Consumers sử dụng, họ có thể truy cập dữ liệu trước khi quá trình kiểm tra hoàn tất. Để kiểm soát thời điểm dữ liệu mới được đưa vào sử dụng, chúng ta có thể áp dụng Write-Audit-Publish.

**Write-Audit-Publish (WAP)**

> Là một Design Pattern (mẫu thiết kế) trong đó dữ liệu mới được ghi và kiểm tra tách biệt với dữ liệu đang được sử dụng, sau đó chỉ được Publish (đưa dữ liệu vào sử dụng) khi đáp ứng các tiêu chí chấp nhận.

Trong kiến trúc đã giới thiệu ở đầu Chương 4, chúng ta áp dụng Shift-left thông qua các phép kiểm tra bằng Great Expectations trước Ingestion và WAP đối với dữ liệu phục vụ phân tích tại tầng Gold. Theo thiết kế này, kết quả biến đổi được ghi vào Gold Candidate (Write) và kiểm tra bằng dbt Tests (Audit). Nếu đáp ứng các tiêu chí chấp nhận, dữ liệu mới được đưa vào sử dụng thông qua Gold Published (Publish). Ngược lại, dữ liệu hiện có tại Gold Published được giữ nguyên.

Trong quá trình Audit, một số yêu cầu chất lượng có thể đã được đáp ứng trong khi những yêu cầu khác vẫn còn vi phạm. Khi đó, chúng ta cần xác định những vi phạm nào có thể được chấp nhận trước khi công bố dữ liệu.

**Quality Gate**

> Là điểm kiểm soát trong Data Pipeline, nơi kết quả kiểm tra và chính sách chất lượng quyết định dữ liệu có được chuyển sang bước tiếp theo hay không.

Trong bài thực hành này, chúng ta đặt hai Quality Gate trên đường đi của dữ liệu. Ingestion Quality Gate dựa vào kết quả đánh giá lại sau Remediation để quyết định có nạp dữ liệu vào Bronze hay không. Ở cuối pipeline, Publication Quality Gate xét kết quả kiểm tra tại Silver và Gold Candidate trước khi cho phép cập nhật Gold Published.

Một phép kiểm tra bắt buộc (*blocking*) phải có kết quả `PASS` thì dữ liệu mới được chuyển sang bước tiếp theo. Nếu phép kiểm tra gặp lỗi hoặc bị bỏ qua, pipeline chưa có đủ căn cứ để xác nhận yêu cầu đó đã được đáp ứng. Với phép kiểm tra *non-blocking*, pipeline vẫn ghi nhận vi phạm nhưng cho phép tiếp tục xử lý.

[Quality Gate Decision and Failure Handling (PDF)](images/quality-gate-decision.pdf)

#### Implementing Data Quality Pipeline

Ở mục 4.1, DuckDB đảm nhiệm cả việc lưu trữ và truy vấn dữ liệu. Trong môi trường thực tế, việc sử dụng chung một file DuckDB sẽ gặp hạn chế khi nhiều ứng dụng cần đọc và ghi dữ liệu đồng thời. Để giải quyết vấn đề này mà vẫn tận dụng được khả năng xử lý phân tích của DuckDB, chúng ta tách riêng hai vai trò sau.

- **Storage – PostgreSQL:** Thay vì truy cập trực tiếp vào cùng một file dữ liệu, các ứng dụng kết nối đến PostgreSQL thông qua kiến trúc Client–Server. Khả năng truy cập đồng thời (*Concurrent Access*) giúp các ứng dụng phân tích khai thác dữ liệu tại Gold Published mà không phải chờ pipeline hoàn tất quá trình xử lý tại Silver và Gold Candidate.
- **Query Engine – DuckDB:** Phần lớn truy vấn trong pipeline thuộc nhóm phân tích (OLAP), thường yêu cầu đọc và tổng hợp nhiều bản ghi trên một số ít cột. Trong khi PostgreSQL được thiết kế chủ yếu cho các tác vụ giao dịch (OLTP), DuckDB được tối ưu cho OLAP nhờ khả năng xử lý song song và thực hiện các phép toán theo vector. Vì vậy, chúng ta tiếp tục sử dụng DuckDB làm Query Engine.

Khi chọn target `pipeline` trong dbt project `air_quality_dq`, DuckDB sử dụng extension `postgres` để đọc và ghi dữ liệu trực tiếp trên PostgreSQL.

Đầu vào của pipeline là file `historical_air_quality_2021_en.csv` đã sử dụng ở Chương 3. Tại thư mục gốc của repository, chúng ta khai báo `POSTGRES_PORT` và `POSTGRES_PASSWORD` trong file `.env` theo mẫu `.env.example`, sau đó khởi động PostgreSQL bằng lệnh `docker compose up -d --wait`.

##### Data Validation, Remediation and Ingestion

Chúng ta sử dụng Great Expectations để đánh giá dữ liệu đầu vào theo tám quy tắc ở mục 3.2, sau đó áp dụng các biện pháp Remediation ở mục 3.4. Với tập dữ liệu sau xử lý (`cleaned`), hàm `assess()` thực hiện lại tám phép kiểm tra để Ingestion Quality Gate quyết định có tiếp nhận dữ liệu hay không. Để thống kê tỷ lệ thiếu AQI theo trạm và thời gian, chúng ta áp dụng chính sách *non-blocking* cho DQ-003 và đưa bảy quy tắc còn lại vào tập `MANDATORY`.

```python
MANDATORY = {
    "DQ-001", "DQ-002", "DQ-004", "DQ-005",
    "DQ-006", "DQ-007", "DQ-008"
}

results = assess(cleaned)
passed = {
    row["rule_id"] for row in results
    if row["status"] == "PASS"
}
decision = "ACCEPTED" if MANDATORY <= passed else "BLOCKED"
```

Biểu thức `MANDATORY <= passed` kiểm tra xem cả bảy quy tắc bắt buộc có đạt yêu cầu hay không. Nếu thiếu kết quả hoặc có quy tắc bắt buộc không đạt, pipeline trả về `BLOCKED` và dừng trước khi nạp dữ liệu vào Bronze. Chúng ta chạy bước kiểm tra và nạp dữ liệu từ thư mục gốc của repository.

```bash
uv run python -m pipeline.ingest
```

![Data Validation, Remediation and Ingestion Results](images/gx-bronze-ingestion-results.png)

Trong số 3.415 bản ghi đầu vào, pipeline loại khỏi tập dữ liệu tiếp nhận 793 bản ghi không có khóa quan trắc hợp lệ, 2 bản ghi có giá trị AQI xung đột và 504 bản ghi dư thừa. Sau Remediation, Completeness Rate của AQI tăng từ 61,52% lên 77,22% do thành phần dữ liệu thay đổi. Mặc dù DQ-003 vẫn có trạng thái `FAIL` với 482 bản ghi thiếu AQI, cả bảy quy tắc bắt buộc đều đạt yêu cầu. Do đó, Ingestion Quality Gate trả về quyết định `ACCEPTED` và pipeline nạp 2.116 bản ghi còn lại vào bảng `bronze.air_quality_remediated`.

##### Data Transformation

Chúng ta chuyển vào thư mục `air_quality_dq` để dbt tạo các bảng chi tiết tại Silver và các bảng tổng hợp tại Gold Candidate từ dữ liệu ở Bronze.

```bash
uv run --env-file ../.env dbt run --target pipeline
```

![dbt Pipeline Run Results](images/dbt-pipeline-run-results.png)

dbt xây dựng các bảng tại Silver và ba bảng tại Gold Candidate. Ở Silver, model `stg_air_quality` đọc dữ liệu từ `bronze.air_quality_remediated` và chuẩn hóa kiểu dữ liệu của mã trạm, thời điểm quan trắc và các thông số đo. Từ dữ liệu đã chuẩn hóa, chúng ta tổ chức một bảng Fact và ba bảng Dimension theo Star Schema.

[Silver Star Schema (PDF)](images/air-quality-star-schema.pdf)

Mỗi dòng trong `fact_aqi` tương ứng với một quan sát tại một trạm vào một thời điểm xác định (`station_id`, `observation_time`). Khóa `station_id` liên kết quan sát với thông tin trạm và địa phương trong `dim_station`. Để xác định `date_key` và `hour_key` theo giờ địa phương, chúng ta chuyển thời điểm quan trắc sang múi giờ `Asia/Ho_Chi_Minh`. Từ các bảng tại Silver, chúng ta xây dựng ba Analytical Models tại Gold Candidate.

| Model | Data Grain | Description |
|---|---|---|
| `aqi_daily_summary` | Một địa phương trong một ngày | Thống kê số quan sát, số quan sát có AQI và các giá trị AQI trung bình, thấp nhất, cao nhất trong ngày. |
| `station_summary` | Một trạm trong một tháng | Thống kê số quan sát thiếu AQI, tỷ lệ quan sát có AQI và AQI trung bình của trạm. |
| `aqi_city_ranking` | Một địa phương trong một tháng | Xếp hạng các địa phương theo AQI trung bình tháng, từ cao xuống thấp. |

Trong `station_summary`, chúng ta cần biết mỗi trạm có bao nhiêu quan sát thiếu AQI trong tháng và giá trị AQI trung bình của các quan sát có số liệu. Model nhóm dữ liệu theo trạm và tháng, sau đó tính các chỉ số bằng những biểu thức sau trong mệnh đề `SELECT`, với `f` là bí danh của `fact_aqi`.

```sql
COUNT(*) AS observation_count,
COUNT(f.aqi_index) AS aqi_count,
COUNT(*) - COUNT(f.aqi_index) AS missing_aqi_count,
ROUND(100.0 * COUNT(f.aqi_index) / COUNT(*), 2) AS completeness_pct,
AVG(f.aqi_index) AS avg_aqi
```

Trong `station_summary`, `COUNT(*)` đếm tất cả quan sát của trạm trong tháng, còn `COUNT(f.aqi_index)` chỉ đếm những quan sát có AQI. Vì vậy, các bản ghi thiếu AQI vẫn được tính vào mẫu số của `completeness_pct`, trong khi hàm `AVG()` bỏ qua các giá trị `NULL` khi tính `avg_aqi`. Khi xếp hạng các địa phương theo tháng, `aqi_city_ranking` tính trung bình từ các giá trị `avg_aqi` khác `NULL` trong `aqi_daily_summary`. Mỗi ngày có trọng số như nhau, dù số lượng quan sát giữa các ngày có thể khác nhau. Nếu một địa phương không có giá trị AQI nào trong tháng, địa phương đó không được xếp hạng.

##### Data Quality Testing

Ở mục 4.1, phép kiểm tra `not_null` trên cột `aqi_index` của `stg_air_quality` trả về `FAIL` khi phát hiện giá trị thiếu. Để duy trì chính sách *non-blocking* của DQ-003 trong pipeline, chúng ta cấu hình mức độ nghiêm trọng (`severity`) của phép kiểm tra này theo target của dbt.

```yaml
- name: aqi_index
  data_tests:
    - not_null:
        config:
          severity: "{{ 'warn' if target.name == 'pipeline' else 'error' }}"
          meta:
            rule_id: DQ-003
```

Với target `pipeline`, dbt trả về `WARN` khi phát hiện giá trị `NULL` ở cột này. Thuộc tính `meta.rule_id` cho phép chúng ta đối chiếu kết quả với quy tắc DQ-003 đã áp dụng tại Ingestion. Từ thư mục `air_quality_dq`, chúng ta chạy lại các phép kiểm tra trên `stg_air_quality` ở mục 4.1 cùng với các phép kiểm tra bổ sung cho Fact, Dimension và Analytical Models.

```bash
uv run --env-file ../.env dbt test --target pipeline
```

Các Data Tests kiểm tra chất lượng tại Silver và Gold Candidate. Trong đó, `assert_station_city_consistent` xác nhận mỗi trạm gắn với một địa phương trong dữ liệu đầu vào. dbt cũng thực thi một hook để lưu kết quả kiểm tra, vì vậy phần tổng kết có tính thêm hook ngoài các Data Tests.

| Layer | Quality Checks | PASS | WARN |
|---|---|---:|---:|
| Silver | Completeness | 9 | 1 |
| Silver | Uniqueness | 4 | 0 |
| Silver | Referential Integrity | 3 | 0 |
| Silver | Data Reconciliation | 1 | 0 |
| Silver | Station and City Consistency | 1 | 0 |
| Gold Candidate | Data Reconciliation & Business Rules | 3 | 0 |
| **Total** | | **21** | **1** |

Ở Silver, phép kiểm tra `not_null` phát hiện 482 bản ghi thiếu AQI, đúng với kết quả đánh giá sau Remediation. Tuy nhiên, hai bảng có cùng số bản ghi thiếu AQI vẫn có thể khác nhau về trạm hoặc thời điểm quan trắc. Vì vậy, `assert_fact_matches_staging` đối chiếu dữ liệu theo cả hai chiều giữa `stg_air_quality` và `fact_aqi` dựa trên mã lần chạy, mã trạm, thời điểm quan trắc và giá trị AQI.

Tại Gold Candidate, phép kiểm tra `assert_station_completeness` tính lại số quan sát, số quan sát thiếu AQI và tỷ lệ quan sát có AQI của từng trạm theo tháng từ `fact_aqi`, sau đó đối chiếu với `station_summary`. Một trạm có thể có Completeness Rate dưới 100% và vẫn đạt phép kiểm tra này nếu model thống kê đúng tình trạng thiếu AQI của trạm.

##### Data Publication

Giả sử chúng ta chạy lại `dbt test` cho riêng một model tại Silver. Dù tất cả các phép kiểm tra vừa chạy đều đạt, kết quả này chưa đủ để công bố ba bảng tại Gold Candidate. Publication Quality Gate lấy kết quả của lần chạy `dbt test` gần nhất đã lưu và yêu cầu cả Silver lẫn Gold Candidate có cùng `pipeline_run_id` và `execution_id`.

Trong đoạn Python rút gọn dưới đây, `expected` là tập mã của các phép kiểm tra đã khai báo cho hai tầng, còn `tests` chứa kết quả thực tế của lần chạy đó. Chúng ta đối chiếu cả số lượng và mã của từng phép kiểm tra để phát hiện kết quả thiếu hoặc trùng lặp.

```python
test_ids = {t["test_id"] for t in tests}
if len(tests) != len(expected) or test_ids != expected:
    raise ValueError("Missing or duplicated dbt tests")

for t in tests:
    aqi_warning = (
        t["rule_id"] == "DQ-003"
        and t["status"] == "FAIL"
        and t["dbt_status"] == "WARN"
    )
    if t["status"] != "PASS" and not aqi_warning:
        raise ValueError("A mandatory dbt test did not pass")
```

Trước khi ghi dữ liệu, pipeline xác nhận các quan sát trong `fact_aqi` thuộc đúng lô đã được chấp nhận tại Ingestion và đối chiếu mã định danh vật lý của ba bảng Gold Candidate với giá trị lưu khi kết thúc `dbt test`. Nếu dbt đã tạo lại một trong ba bảng, pipeline sẽ chặn bước công bố.

Sau khi chạy `dbt test`, chúng ta trở về thư mục gốc của repository để công bố dữ liệu. Nếu đã chỉnh sửa dữ liệu tại Gold Candidate sau lần kiểm tra, chúng ta cần chạy lại toàn bộ các phép kiểm tra trước khi công bố.

```bash
uv run python -m pipeline.publish
```

Khi công bố thành công, pipeline trả về trạng thái `PUBLISHED` cùng mã định danh của lần xử lý dữ liệu và lần thực thi kiểm tra:

```text
PUBLISHED pipeline_run_id=<pipeline_run_id>
          execution_id=<execution_id>
```

Khi các phép kiểm tra bắt buộc đạt yêu cầu và cảnh báo duy nhất thuộc về DQ-003, Publication Quality Gate cho phép công bố cả ba Analytical Models từ Gold Candidate sang Gold Published theo chính sách *non-blocking*. Các bảng được cập nhật trong cùng một transaction PostgreSQL để rollback toàn bộ thay đổi nếu xảy ra lỗi. Sau khi công bố, chúng ta đối chiếu số bản ghi của từng model giữa hai tầng dữ liệu.

![Gold Candidate and Published Row Counts](images/gold-candidate-published-row-counts.png)

Số bản ghi tại Gold Published khớp với Gold Candidate ở cả ba Analytical Models. `aqi_daily_summary` tổng hợp theo địa phương và ngày, `station_summary` theo trạm và tháng, còn `aqi_city_ranking` theo địa phương và tháng. Để kiểm tra xem các bảng đã công bố có giữ nguyên số bản ghi khi một phép kiểm tra bắt buộc trả về `FAIL` hay không, chúng ta chạy bài kiểm thử sau.

```bash
uv run python -m tests.test_publish
```

Bài kiểm thử tạm thời đặt trạng thái của một phép kiểm tra bắt buộc tại Gold Candidate thành `FAIL` và xác nhận pipeline từ chối công bố. Sau khi hoàn tác thay đổi dùng để kiểm thử, chương trình xác nhận số bản ghi của từng bảng tại Gold Published vẫn khớp với số liệu ban đầu.

##### Quality Results Store

Ở mục 4.1, chúng ta lưu kết quả của từng lần chạy dbt vào một file JSON riêng. Trong pipeline, Great Expectations và dbt cùng ghi kết quả vào bảng `quality_results.validation_runs` trên PostgreSQL. Nhờ đó, chúng ta có thể đối chiếu cảnh báo thiếu AQI tại Silver với kết quả đánh giá trước và sau Remediation của cùng một batch.

Mỗi lần chạy pipeline có một `pipeline_run_id` chung cho cả bốn giai đoạn. Nếu chạy `dbt test` nhiều lần trên cùng batch, chúng ta dùng thêm `execution_id` để chọn đúng lần kiểm tra đã dẫn đến quyết định công bố. Khi thực thi truy vấn sau trên PostgreSQL, chúng ta thay hai mã trong mệnh đề `WHERE` bằng các giá trị tương ứng trong kết quả `PUBLISHED`.

```sql
SELECT
    r.stage,
    r.tool,
    COUNT(*) FILTER (WHERE item ->> 'status' = 'PASS') AS pass,
    COUNT(*) FILTER (WHERE item ->> 'status' = 'FAIL') AS fail,
    COUNT(*) AS total
FROM quality_results.validation_runs AS r
CROSS JOIN LATERAL jsonb_array_elements(
    CASE WHEN r.tool = 'GX' THEN r.results
         ELSE r.results -> 'tests' END
) AS t(item)
WHERE r.pipeline_run_id = 'f2eaf4b7-9bf2-4aad-9fd9-db35974f4628'
  AND (r.tool = 'GX' OR (
      r.tool = 'dbt'
      AND r.execution_id = 'c432019f-4575-4bff-917c-02748f12d4b5'
  ))
GROUP BY r.stage, r.tool
ORDER BY CASE r.stage
    WHEN 'initial_validation' THEN 1
    WHEN 'pre_ingestion' THEN 2
    WHEN 'silver' THEN 3
    WHEN 'gold_candidate' THEN 4
END;
```

Great Expectations lưu danh sách kết quả trực tiếp trong cột `results`, còn dbt lưu danh sách này trong trường `tests` của cùng cột. Hàm `jsonb_array_elements()` tách mỗi phần tử thành một dòng để chúng ta đếm số phép kiểm tra theo `status` tại từng giai đoạn.

| Stage | Tool | PASS | FAIL | Total |
|---|---|---:|---:|---:|
| `initial_validation` | GX | 4 | 4 | 8 |
| `pre_ingestion` | GX | 7 | 1 | 8 |
| `silver` | dbt | 18 | 1 | 19 |
| `gold_candidate` | dbt | 3 | 0 | 3 |

Từ lần đánh giá đầu vào (`initial_validation`) đến lần đánh giá sau Remediation (`pre_ingestion`), số quy tắc không đạt giảm từ bốn xuống còn một. DQ-003 vẫn chưa đạt ngưỡng 100% do còn 482 quan sát thiếu AQI. Tại Silver, kết quả này được lưu dưới dạng `status = FAIL` theo ngưỡng chất lượng của DQ-003 và `dbt_status = WARN` theo chính sách *non-blocking* của pipeline. Trong khi đó, cả ba phép kiểm tra tại Gold Candidate đều đạt yêu cầu, cho thấy các model đáp ứng những quy tắc đối chiếu và tính toán đã được thiết lập, kể cả khi dữ liệu vẫn còn thiếu AQI.

## 5. Data Quality Monitoring and Governance

### 5.1. Monitoring and Alerting

Sau Remediation, 77,22% số quan sát có giá trị AQI. Tuy nhiên, tỷ lệ này được tính trên toàn bộ dữ liệu từ tháng 1 đến tháng 11/2021 nên chưa cho biết tình trạng thiếu AQI tập trung vào những tháng nào hay những trạm nào thường xuyên thiếu dữ liệu. Để trả lời những câu hỏi này, chúng ta cần theo dõi các chỉ số chất lượng trong suốt quá trình vận hành pipeline.

**Data Quality Monitoring**

> Là quá trình theo dõi các chỉ số và kết quả kiểm tra theo thời gian để nhận diện những thay đổi về chất lượng dữ liệu.

Ở mục 4.2, chúng ta dùng Great Expectations (GX) để kiểm tra dữ liệu đầu vào trước và sau Remediation, còn dbt kiểm tra các bảng tại Silver và Gold Candidate. Để xem chi tiết từng Expectation và theo dõi lịch sử kiểm tra của các model, chúng ta sử dụng công cụ báo cáo tương ứng với từng framework.

- **GX Data Docs** là tính năng báo cáo có sẵn trong Great Expectations, cho phép xem kết quả Validation của từng batch, các Expectation chưa đạt yêu cầu và tỷ lệ quan sát vi phạm.
- **Elementary** là công cụ Data Observability tích hợp với dbt, giúp chúng ta theo dõi lịch sử kiểm tra, phân tích biến động của các chỉ số chất lượng và xem quan hệ phụ thuộc giữa các model.

#### Quality Metrics and Trends

Để theo dõi xu hướng thay đổi của Completeness, chúng ta chia số quan sát có AQI cho tổng số quan sát của tất cả các trạm trong từng tháng. Do chỉ số này có thể dao động giữa các tháng, chúng ta áp dụng phương pháp phát hiện bất thường (*Anomaly Detection*) để đánh giá mức tăng hoặc giảm có nằm trong khoảng biến động thường thấy của dữ liệu lịch sử hay không.

Trong Elementary, chúng ta sử dụng phép kiểm tra `elementary.column_anomalies` trên cột `aqi_index` của `fact_aqi`, trong đó `not_null_percent` tương ứng với Completeness và `time_bucket` quy định khoảng thời gian tổng hợp dữ liệu.

```yaml
- elementary.column_anomalies:
    arguments:
      column_anomalies: [not_null_percent]
      timestamp_column: date_key
      time_bucket: {period: month, count: 1}
      exclude_detection_period_from_training: true
```

Trong bài thực hành này, chúng ta chọn tháng 11 làm giai đoạn kiểm tra (*Detection Period*) và sử dụng dữ liệu từ tháng 1 đến hết tháng 10 làm giai đoạn tham chiếu (*Training Period*). Tham số `exclude_detection_period_from_training` được đặt thành `true` để giá trị của tháng đang kiểm tra không tham gia vào việc xác định khoảng biến động kỳ vọng. Chúng ta chạy pipeline để cập nhật kết quả kiểm tra và báo cáo.

```bash
uv run python -m pipeline.run
```

Cuối mỗi lần chạy, pipeline gọi lệnh `edr report` của Elementary CLI để tạo báo cáo HTML. Chúng ta mở `reports/elementary-report.html` trên trình duyệt, chọn `fact_aqi` trong mục Test Results và mở phép kiểm tra `column_anomalies` để xem biểu đồ.

![Monthly AQI Completeness in Elementary](images/elementary-aqi-completeness-trend.png)

Quan sát Hình 18, chúng ta thấy Completeness tăng nhẹ từ 64,86% vào tháng 10 lên 67,35% vào tháng 11. Elementary trả về `Passed` vì Z-score của tháng 11 bằng −1,36, nằm trong ngưỡng từ −3 đến 3. Như vậy, dù gần một phần ba số quan sát trong tháng 11 vẫn thiếu AQI, tỷ lệ này chưa đến mức bất thường so với 10 tháng trước.

#### Quality Reporting

Để xem những quan sát thiếu AQI chiếm bao nhiêu phần trăm trong cả batch, chúng ta mở GX Data Docs tại `reports/gx/uncommitted/data_docs/local_site/index.html` và chọn lần kiểm tra sau Remediation. Tỷ lệ 87,5% trong mục Statistics cho biết 7 trong 8 Expectation đạt yêu cầu. Riêng phần AQI index ghi nhận 482 trong số 2.116 quan sát thiếu AQI (22,78%), tương ứng với mức Completeness 77,22%.

![GX Validation Results](images/gx-validation-results.png)

Trong mục Test Performance của Elementary, chúng ta chọn phép kiểm tra `not_null` trên cột `aqi_index` của `stg_air_quality` để xem lịch sử kiểm tra. Mỗi cột trên biểu đồ ứng với một lần chạy dbt. Cả hai lần chạy trên cùng bộ dữ liệu đều ghi nhận 482 quan sát thiếu AQI và trả về `Warning`.

![Elementary Test History](images/elementary-test-history.png)

Trong mục 4.2, dbt còn đối chiếu dữ liệu giữa Staging và Fact, kiểm tra AQI trung bình ngày và Completeness theo trạm dựa trên dữ liệu chi tiết. Ba phép kiểm tra này liên quan đến nhiều bảng và không gắn với một model cụ thể nên không xuất hiện trong danh sách kết quả theo model của Elementary. Chúng ta có thể tra cứu cả ba kết quả trong Quality Results Store khi đối chiếu kết quả của GX và dbt trên cùng một batch.

#### Data Observability

Phép kiểm tra tại `stg_air_quality` ghi nhận 482 quan sát thiếu AQI. Để biết những bảng nào ở Gold có thể chịu ảnh hưởng, chúng ta cần xác định các model lấy dữ liệu từ `stg_air_quality` và cách chúng sử dụng `aqi_index` trong từng phép tính tổng hợp.

**Data Observability**

> Là khả năng đánh giá trạng thái dữ liệu trong pipeline dựa trên các chỉ số chất lượng, kết quả kiểm tra và quan hệ phụ thuộc giữa các bảng.

Trong Elementary, chúng ta mở mục Lineage và lần theo các đường nối từ `stg_air_quality` qua `fact_aqi` đến các bảng ở Gold Candidate. Sơ đồ cho biết những model nào phụ thuộc vào nhau, còn cách xử lý giá trị `NULL` trong từng model cho biết việc thiếu AQI ảnh hưởng thế nào đến kết quả.

![Elementary Model Lineage](images/elementary-model-lineage.png)

Tùy vào nơi phát hiện vấn đề, chúng ta có thể truy vết xuôi dòng để đánh giá phạm vi ảnh hưởng hoặc ngược dòng để tìm nguyên nhân.

- Để đánh giá phạm vi ảnh hưởng (*Impact Analysis*), chúng ta đối chiếu cách tính của ba Analytical Models. Các quan sát thiếu AQI vẫn được tính vào mẫu số khi tính Completeness trong `station_summary`, còn `aqi_daily_summary` chỉ lấy trung bình các giá trị AQI hiện có trong ngày. `aqi_city_ranking` cũng có thể chịu ảnh hưởng vì bảng này sử dụng các giá trị trung bình ngày để xếp hạng địa phương theo tháng.
- Nếu thứ hạng AQI của một địa phương có dấu hiệu bất thường, chúng ta có thể bắt đầu **Root Cause Analysis** bằng cách truy ngược từ `aqi_city_ranking` qua `aqi_daily_summary` về `fact_aqi`. Tại đây, chúng ta đối chiếu số quan sát có AQI với tổng số quan sát từng ngày để xác định ngày nào thiếu dữ liệu và mỗi giá trị trung bình dùng để xếp hạng được tính từ bao nhiêu quan sát.

Trên sơ đồ Data Lineage, `fact_aqi` và `dim_time` không có đường nối trực tiếp do `fact_aqi` lấy giờ quan trắc từ `stg_air_quality`, còn `dim_time` được tạo riêng từ dãy giờ. dbt vẫn đối chiếu `hour_key` giữa hai bảng thông qua phép kiểm tra `relationships`.

#### Alert Configuration

Tháng 11/2021, cả 8 quan sát của trạm `12488` đều thiếu AQI. Trong cùng tháng, Completeness tính trên tất cả các trạm vẫn nằm trong khoảng kỳ vọng nên Elementary trả về `Passed`. Để phát hiện những trường hợp như trạm `12488`, chúng ta cấu hình cảnh báo (*Data Quality Alerting*) theo Completeness của từng trạm trong từng tháng.

Sau khi công bố dữ liệu, pipeline đọc `station_summary` tại Gold Published để kiểm tra Completeness của từng trạm theo tháng. Trạm thiếu AQI ở tất cả các lần quan trắc trong tháng sẽ nhận cảnh báo `CRITICAL`, còn trạm có ít nhất một giá trị AQI nhưng Completeness dưới ngưỡng mặc định 80% sẽ nhận cảnh báo `WARNING`. Chúng ta có thể điều chỉnh ngưỡng này bằng tham số `--warning-below` hoặc chạy riêng bước cảnh báo với cấu hình mặc định bằng lệnh dưới đây.

```bash
uv run python -m pipeline.alerts
```

Trong 218 nhóm quan sát theo trạm và tháng, có 62 nhóm phát sinh cảnh báo. Pipeline hiển thị kết quả trên terminal và lưu vào `reports/station-completeness-alerts.json`.

```text
[CRITICAL] station_id=12488 month=2021-09-01 completeness=0.00% missing=9/9
[WARNING] station_id=13250 month=2021-09-01 completeness=22.22% missing=7/9
```

Cả hai trạm đều có 9 lần quan trắc trong tháng 9/2021. Trạm `12488` thiếu AQI ở cả 9 lần nên nhận cảnh báo `CRITICAL`, còn trạm `13250` ghi nhận được 2 giá trị AQI, tương ứng với Completeness 22,22% nên nhận cảnh báo `WARNING`.

### 5.2. Issue Management and Governance

#### Data Quality Issue Management

Trong 62 cảnh báo ở mục 5.1, mỗi cảnh báo ứng với một trạm trong một tháng. Để xác định thời gian thiếu AQI và số quan sát bị ảnh hưởng, pipeline nhóm các tháng liên tiếp có cảnh báo `CRITICAL` theo từng trạm. Chuỗi bị gián đoạn khi một tháng có ít nhất một giá trị AQI hoặc không có bản ghi quan trắc. Với mỗi trạm, pipeline lưu đợt gần nhất vào Issue Log theo mã quy tắc `DQ-003` và mã trạm.

Chúng ta có thể truy vấn Issue Log sau khi chạy bước cảnh báo ở mục 5.1 hoặc cập nhật lại từ `station_summary` tại Gold Published bằng lệnh sau.

```bash
uv run python -m pipeline.alerts
```

Trong cơ sở dữ liệu `air_quality_dq`, chúng ta sắp xếp các trạm theo số tháng liên tiếp thiếu AQI. Cột `missing_aqi` cho biết số quan sát thiếu AQI trong từng đợt.

```sql
SELECT station_id, start_month, end_month, consecutive_months,
       missing_aqi, observations, status
FROM quality_results.station_issues
ORDER BY consecutive_months DESC;
```

![Data Quality Issue Log](images/data-quality-issue-log.png)

Trong tám trạm được ghi nhận tại Issue Log, trạm `1585` có số quan sát thiếu AQI nhiều nhất với 113 quan sát trong 11 tháng liên tiếp. Nếu chỉ xét số lượng và thời gian thiếu dữ liệu, chúng ta sẽ ưu tiên xử lý trạm này trước trạm `12488` với 80 quan sát thiếu AQI trong tám tháng. Tuy nhiên, nếu báo cáo xếp hạng AQI hằng tháng cần bao phủ đầy đủ các địa phương, trạm `12488` lại là trường hợp đáng chú ý. Trong giai đoạn này, đây là trạm duy nhất cung cấp dữ liệu cho Thừa Thiên Huế, khiến địa phương không thể tham gia xếp hạng suốt tám tháng. Vì vậy, khi xác định mức độ ưu tiên (*Priority*), chúng ta cần xem xét việc thiếu dữ liệu ảnh hưởng thế nào đến báo cáo và liệu có nguồn dữ liệu khác để thay thế hay không.

#### Data Quality Governance

Sau khi xác định mức độ ưu tiên, chúng ta cần phân công trách nhiệm xử lý vấn đề và xác định ai có quyền quyết định những thay đổi đối với yêu cầu chất lượng dữ liệu.

**Data Quality Governance**

> Là việc xác định quyền ra quyết định và trách nhiệm của các bên đối với chất lượng dữ liệu.

Đối với trạm `12488`, việc đối chiếu với CSV đầu vào cho thấy AQI đã thiếu từ nguồn. Do đó, nhóm phụ trách pipeline cần phối hợp với bên cung cấp dữ liệu để xác minh nguyên nhân, đồng thời trao đổi với bên sử dụng để đánh giá ảnh hưởng đến báo cáo xếp hạng AQI.

[Vai trò và trách nhiệm của các bên trong xử lý vấn đề chất lượng dữ liệu (PDF)](images/collaborative-issue-resolution.pdf)

Trong Issue Log, vấn đề tại trạm `12488` vẫn ở trạng thái `Open`. Khi tiếp nhận xử lý, người phụ trách có thể chuyển sang `In Progress` và ghi lại kết quả xác minh. Nếu bên cung cấp bổ sung dữ liệu hợp lệ, chúng ta chạy lại pipeline để kiểm tra Completeness của trạm và đối chiếu thứ hạng của Thừa Thiên Huế trước khi chuyển sang `Resolved`.

Trong bài thực hành này, chúng ta đã từng bước cải tiến cách theo dõi chất lượng dữ liệu (*Continuous Improvement*). Từ kết quả ghi nhận 482 quan sát thiếu AQI sau Remediation, chúng ta đã bổ sung cảnh báo theo từng trạm và từng tháng, sau đó nhóm các cảnh báo `CRITICAL` liên tiếp vào Issue Log để theo dõi thời gian kéo dài và số quan sát bị ảnh hưởng trong từng đợt.

## Phụ lục

1. **Mã nguồn:** Các file code cài đặt hoàn chỉnh của tutorial có thể được tải tại [đây](https://github.com/T-Sunm/data-quality-engineering).
