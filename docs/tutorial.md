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

Trong tutorial này, chúng ta sử dụng Python và Pandas để khảo sát Air Quality Dataset trước khi thực hiện đánh giá chất lượng bằng Great Expectations.

Trước hết, import các thư viện cần thiết:

```python
from pathlib import Path
import re
import pandas as pd
```

Dữ liệu được đọc từ CSV và giữ nguyên các giá trị dưới dạng chuỗi nhằm khảo sát cách biểu diễn ban đầu, tránh việc chuyển đổi kiểu dữ liệu quá sớm che khuất những giá trị không hợp lệ.

```python
csv_path = Path("../data/historical_air_quality_2021_en.csv")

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

print("Rows:", len(df))
print("Columns:", len(df.columns))
print(df.columns.tolist())
display(df.head())
```

Kết quả cho thấy CSV chứa **3.415 bản ghi và 21 trường dữ liệu**, bao gồm thông tin trạm quan trắc, chỉ số AQI, các phép đo chất ô nhiễm và thông tin thời gian. Khi xem các bản ghi đầu tiên, chúng ta cũng nhận thấy những cách biểu diễn cần chú ý như dấu `-`, chuỗi rỗng, `#NAME?` và các giá trị số có dấu phân cách hàng nghìn.

Những ký hiệu thiếu dữ liệu được quy đổi thành `NA` trong biến `profile` để phục vụ thống kê, trong khi `df` vẫn giữ nguyên giá trị đã đọc từ CSV.

Tiếp theo, chúng ta khảo sát số lượng giá trị thiếu và giá trị phân biệt trong từng cột:

```python
columns = pd.DataFrame({
    "missing_count": profile.isna().sum(),
    "distinct_count": profile.nunique(dropna=True)
})

columns["missing_rate_pct"] = (
    columns["missing_count"] / len(df) * 100
)

display(columns)
```

Một số kết quả đáng chú ý:

| Data Element | Missing Count | Missing Rate |
|---|---:|---:|
| Station ID | 793 | 23,22% |
| Data Time S | 793 | 23,22% |
| AQI index | 1.314 | 38,48% |
| PM2.5 | 1.231 | 36,05% |
| PM10 | 1.527 | 44,71% |

Bên cạnh đó, `Station ID` có **23 giá trị phân biệt**, cho thấy dữ liệu chứa thông tin của 23 mã trạm quan trắc.

Các thống kê cho thấy giá trị thiếu xuất hiện ở cả những trường dùng để xác định quan sát và các trường chứa kết quả đo. Đây là những đặc điểm cần được xem xét khi đánh giá Completeness, đặc biệt đối với các CDEs đã xác định ở mục 2.1.

Với các trường dữ liệu dạng số như `AQI index`, `PM2.5` và `PM10`, chúng ta tiếp tục khảo sát số lượng giá trị có thể chuyển đổi, giá trị nhỏ nhất, lớn nhất, trung bình và số trường hợp không chuyển đổi được:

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

display(numeric_stats)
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

Trong CSV, thời gian được biểu diễn qua `Data Time S` và `Data Time Tz`. Vì một số giá trị đã chứa UTC offset ngay trong `Data Time S`, chúng ta cần chuẩn hóa thời điểm trước khi khảo sát các tổ hợp khóa trùng lặp.

```python
def parse_time(value, offset):
    if pd.isna(value):
        return pd.NaT

    if re.search(r"(Z|[+-]\d{2}:\d{2})$", value):
        text = value

    elif pd.notna(offset) and re.fullmatch(
        r"[+-]\d{2}:\d{2}", offset
    ):
        text = value + offset

    else:
        return pd.NaT

    return pd.to_datetime(
        text,
        utc=True,
        errors="coerce"
    )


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

print("Source records:", len(df))
print("Records without usable key:", int((~usable).sum()))
print("Records with usable key:", int(usable.sum()))
print("Excess records by station-time key:", duplicates)
print("Unique station-time keys:", int(usable.sum()) - duplicates)
```

Kết quả khảo sát tổ hợp khóa:

| Chỉ số | Kết quả |
|---|---:|
| Bản ghi nguồn | 3.415 |
| Không tạo được khóa trạm – thời điểm | 793 (23,22%) |
| Bản ghi có khóa sử dụng được | 2.622 |
| Bản ghi dư theo khóa trạm – thời điểm | 505 (19,26% của 2.622) |
| Khóa trạm – thời điểm duy nhất | 2.117 |

Kết quả cho thấy **793 bản ghi không tạo được khóa quan sát sử dụng được**, trong khi 505 bản ghi là những lần xuất hiện dư của các tổ hợp khóa đã có. Con số 793 bao gồm những trường hợp thiếu hoặc không thể chuẩn hóa thành phần khóa; phép khảo sát hiện tại chưa phân loại riêng từng nguyên nhân.

Hàm `parse_time()` ưu tiên UTC offset trong `Data Time S` khi trường này đã chứa offset. Hàm chưa kiểm tra sự mâu thuẫn với `Data Time Tz` nếu cả hai cùng cung cấp thông tin múi giờ. Điều kiện nhất quán này sẽ được kiểm tra riêng trong Data Quality Assessment.

Chúng ta lưu dữ liệu đã chuẩn bị cùng mã trạm và thời điểm quan sát đã chuẩn hóa để sử dụng trong các mục tiếp theo.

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

Như vậy, profiling đã giúp chúng ta nhận diện các đặc điểm cần quan tâm về giá trị thiếu, khả năng chuyển đổi và tính duy nhất của dữ liệu. Tuy nhiên, để xác định những đặc điểm đó có đáp ứng các yêu cầu chất lượng hay không, chúng ta cần đối chiếu kết quả với các quy tắc và ngưỡng chấp nhận.

Ở mục tiếp theo, **Data Quality Assessment**, chúng ta sẽ sử dụng Great Expectations để thực thi các quy tắc trong Data Quality Specification và thiết lập kết quả đánh giá ban đầu (Data Quality Baseline).

### 3.2. Data Quality Assessment

Kết quả Data Profiling đã cho thấy Air Quality Dataset tồn tại các giá trị thiếu và những tổ hợp khóa trạm – thời điểm trùng lặp. Để xác định dữ liệu có đáp ứng yêu cầu sử dụng hay không, chúng ta cần đánh giá những đặc điểm này dựa trên các quy tắc và ngưỡng chấp nhận đã xác định.

**Data Quality Assessment**

> Là quá trình đo lường và đánh giá chất lượng dữ liệu dựa trên các yêu cầu, quy tắc và tiêu chí chấp nhận đã được xác định, nhằm xác định mức độ đáp ứng và những vấn đề chất lượng cần được xem xét.

Trong quá trình Assessment, các Metrics được tính theo phạm vi của từng Rule và đối chiếu với Threshold tương ứng. Chênh lệch giữa chất lượng thực tế và mức chất lượng mong muốn được gọi là **Quality Gap**, giúp định lượng mức độ chưa đáp ứng các yêu cầu chất lượng.

#### Data Quality Assessment with Great Expectations

Để triển khai các phép kiểm tra, chúng ta sử dụng **Great Expectations (GX Core)**, một thư viện Python mã nguồn mở hỗ trợ định nghĩa và thực thi các điều kiện kiểm tra chất lượng dữ liệu. Các thành phần chính được sử dụng trong bài gồm:

| Component | Description |
|---|---|
| **Data Context** | Quản lý các thành phần và cấu hình của GX Core |
| **Data Source / Data Asset / Batch** | Xác định nguồn và phạm vi dữ liệu cần kiểm tra |
| **Expectation** | Định nghĩa một điều kiện dữ liệu cần đáp ứng |
| **Expectation Suite** | Tập hợp những Expectations có liên quan |
| **Validation Result** | Ghi nhận kết quả thực thi các Expectations |

GX Core hỗ trợ làm việc trực tiếp với Pandas DataFrame, phù hợp với cách xử lý dữ liệu đã sử dụng ở mục 3.1. Để tái sử dụng các phép kiểm tra trong những mục tiếp theo, chúng ta tạo file `air_quality_checks.py` cùng thư mục với các notebook. Sau khi cài đặt thư viện, chúng ta import các thành phần cần thiết vào file này.

```python
import json
from pathlib import Path
from uuid import uuid4

import great_expectations as gx
import pandas as pd
```

#### Implementing Data Quality Rules

Ở mục 2.3, chúng ta đã xác định tám Data Quality Rules với Rule ID, Metric và Threshold tương ứng. Một số điều kiện có thể sử dụng trực tiếp Expectations của GX, chẳng hạn `ExpectColumnValuesToNotBeNull` cho Completeness, trong khi những quy tắc liên quan đến chuyển đổi kiểu dữ liệu, thời gian hoặc tổ hợp khóa cần thêm các phép xử lý phù hợp.

Trong file `air_quality_checks.py`, chúng ta xây dựng hàm `build_rules()`, bắt đầu với các điều kiện liên quan đến thông tin thời gian và UTC offset. Vì `Data Time S` có thể chứa offset ngay trong timestamp, cần xem xét thông tin ở cả hai trường khi kiểm tra Completeness và Consistency.

Các điều kiện kiểm tra tiếp tục được tổng hợp thành cấu trúc `rules`, trong đó mỗi Rule gồm **Eligible Records** (bản ghi thuộc phạm vi đo lường) và **Passed Records** (bản ghi đáp ứng điều kiện). Việc tách hai thành phần này giúp tính đúng mẫu số của các Metrics, đặc biệt với Validity, Consistency và Uniqueness.

```python
def build_rules(prepared):
    station = prepared["_station_id"]
    times = prepared["_observation_time"]

    numeric_aqi = pd.to_numeric(
        prepared["AQI index"].str.replace(",", "", regex=False),
        errors="coerce"
    )

    inline_offset = prepared["Data Time S"].str.extract(
        r"(Z|[+-]\d{2}:\d{2})$", expand=False
    ).replace("Z", "+00:00")

    offset = prepared["Data Time Tz"]

    time_complete = (
        prepared["Data Time S"].notna()
        & (inline_offset.notna() | offset.notna())
    )

    both_offsets = inline_offset.notna() & offset.notna()

    same_offset = (
        offset.str.fullmatch(r"[+-]\d{2}:\d{2}", na=False)
        & inline_offset.eq(offset)
    ).fillna(False)

    keys = prepared[["_station_id", "_observation_time"]]
    usable = keys.notna().all(axis=1)

    first = pd.Series(False, index=prepared.index)
    first.loc[usable] = ~keys.loc[usable].duplicated()

    all_rows = pd.Series(True, index=prepared.index)

    return {
        "DQ-001": (all_rows, prepared["Station ID"].notna()),
        "DQ-002": (all_rows, time_complete),
        "DQ-003": (all_rows, prepared["AQI index"].notna()),
        "DQ-004": (prepared["Station ID"].notna(), station.notna()),
        "DQ-005": (time_complete, times.notna()),
        "DQ-006": (prepared["AQI index"].notna(), numeric_aqi.notna()),
        "DQ-007": (both_offsets, same_offset),
        "DQ-008": (usable, first)
    }
```

`time_complete` kiểm tra sự hiện diện của thông tin thời gian và UTC offset theo **DQ-002 (Completeness)**, còn **DQ-005 (Validity)** đánh giá khả năng chuẩn hóa thành timestamp hợp lệ. Chẳng hạn, một bản ghi có thời gian quan sát và UTC offset `+99:99` vẫn đủ thông tin theo DQ-002, nhưng không đáp ứng DQ-005. Đối với **DQ-007 (Consistency)**, phép kiểm tra chỉ áp dụng cho những bản ghi có offset trong cả hai trường và xác định liệu các giá trị đó có thống nhất hay không.

#### Executing and Evaluating Validation Results

Trong hàm `validate_rules()`, chúng ta khởi tạo Data Context và khai báo Pandas Data Source, Data Asset cùng Batch Definition. Các thành phần này cho phép GX xác định DataFrame sẽ được đánh giá và tổ chức các phép kiểm tra trên cùng một phạm vi dữ liệu đầu vào.

Từ các điều kiện trên, chúng ta xây dựng một **Expectation Suite** cho tám Rules. Hai trường Completeness được kiểm tra trực tiếp, còn những quy tắc khác sử dụng cột chỉ báo với `1` là đáp ứng, `0` là không đáp ứng và giá trị thiếu là ngoài phạm vi đo lường. Mỗi Expectation được gắn Rule ID thông qua `meta`, với `mostly=1.0` thể hiện ngưỡng chấp nhận 100% đã lựa chọn.

Để thực thi Expectation Suite, chúng ta tạo **Validation Definition** liên kết Batch Definition với các Expectations và chạy kiểm tra trên DataFrame. GX trả về Validation Results, từ đó chúng ta thu thập trạng thái đáp ứng của từng Rule.

```python
def validate_rules(prepared, rules):
    context = gx.get_context(mode="ephemeral")
    run_id = uuid4().hex

    source = context.data_sources.add_pandas(
        name=f"air_quality_pandas_{run_id}"
    )
    asset = source.add_dataframe_asset(name="air_quality")
    batch = asset.add_batch_definition_whole_dataframe(
        name="whole_dataset"
    )

    gx_data = prepared[["Station ID", "AQI index"]].copy()
    suite = gx.ExpectationSuite(name=f"air_quality_suite_{run_id}")

    for rule_id, (eligible, passed) in rules.items():
        if rule_id in {"DQ-001", "DQ-003"}:
            column = "Station ID" if rule_id == "DQ-001" else "AQI index"
            expectation = gx.expectations.ExpectColumnValuesToNotBeNull(
                column=column,
                meta={"rule_id": rule_id}
            )
        else:
            column = rule_id.lower().replace("-", "_")
            indicator = pd.Series(float("nan"), index=prepared.index)
            indicator.loc[eligible] = passed.loc[eligible].astype(float)
            gx_data[column] = indicator

            expectation = gx.expectations.ExpectColumnValuesToBeInSet(
                column=column,
                value_set=[1.0],
                mostly=1.0,
                meta={"rule_id": rule_id}
            )

        suite.add_expectation(expectation)

    suite = context.suites.add(suite)

    definition = context.validation_definitions.add(
        gx.ValidationDefinition(
            name=f"air_quality_validation_{run_id}",
            data=batch,
            suite=suite
        )
    )

    validation = definition.run(
        batch_parameters={"dataframe": gx_data}
    )

    return {
        result.expectation_config.meta["rule_id"]: bool(result.success)
        for result in validation.results
    }
```

Bên cạnh trạng thái từ GX, hàm `evaluate_results()` tính Metric thực tế theo công thức trong Data Quality Specification và xác định Quality Gap so với Threshold. Những Rules không có bản ghi thuộc phạm vi đo lường được ghi nhận là `N/A` thay vì gán PASS hoặc FAIL.

```python
def evaluate_results(rules, outcomes):
    threshold = 100.0
    rows = []

    for rule_id, (eligible, passed) in rules.items():
        total = int(eligible.sum())
        good = int((eligible & passed).sum())
        metric = good / total * 100 if total else None

        if total == 0:
            status = "N/A"
        elif outcomes[rule_id] and metric >= threshold:
            status = "PASS"
        else:
            status = "FAIL"

        rows.append({
            "rule_id": rule_id,
            "eligible_count": total,
            "passed_count": good,
            "metric_pct": round(metric, 2) if metric is not None else None,
            "threshold_pct": threshold,
            "quality_gap_pct": round(threshold - metric, 2)
                if metric is not None else None,
            "gx_success": outcomes[rule_id],
            "status": status
        })

    return rows
```

Chúng ta kết hợp các bước trên trong hàm `assess()` để thực hiện Assessment trên DataFrame được truyền vào.

```python
def assess(prepared):
    rules = build_rules(prepared)
    outcomes = validate_rules(prepared, rules)
    return evaluate_results(rules, outcomes)
```

Sau khi định nghĩa các hàm trên trong file `air_quality_checks.py`, chúng ta chuyển sang notebook để thực hiện Assessment trên dữ liệu đã được chuẩn bị từ bước Data Profiling. Mã trạm và thời điểm quan sát đã chuẩn hóa được chuyển về kiểu dữ liệu tương ứng trước khi gọi `assess()`.

```python
from pathlib import Path

import pandas as pd

from air_quality_checks import assess
```

```python
project_root = Path.cwd()

if not (project_root / "data").is_dir():
    project_root = project_root.parent

prepared_path = (
    project_root / "data/processed/air_quality_profile.csv"
)

prepared = pd.read_csv(
    prepared_path,
    dtype="string",
    keep_default_na=False
).replace("", pd.NA)

prepared["_station_id"] = pd.to_numeric(
    prepared["_station_id"],
    errors="coerce"
).astype("Int64")

prepared["_observation_time"] = pd.to_datetime(
    prepared["_observation_time"],
    utc=True,
    errors="coerce"
)

rows = assess(prepared)
assessment = pd.DataFrame(rows)

display(assessment)
```

Kết quả thực thi trên Air Quality Dataset được tổng hợp trong bảng dưới đây. Threshold của tất cả Rules là 100%, còn Quality Gap được tính theo điểm phần trăm.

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

Kết quả cho thấy **bốn trong tám Rules không đáp ứng ngưỡng chấp nhận**. Những phát hiện đáng chú ý theo từng Data Quality Dimension gồm:

- **Completeness:** DQ-003 có Quality Gap lớn nhất với 38,48 điểm phần trăm, phản ánh tỷ lệ thiếu đáng kể của `AQI index`. DQ-001 và DQ-002 cùng đạt 76,78%.
- **Validity:** Cả ba Rules đều đạt 100% trên phạm vi các bản ghi đủ điều kiện đánh giá.
- **Consistency:** DQ-007 đạt 100%, nhưng chỉ có một bản ghi thuộc phạm vi đối chiếu UTC offset giữa hai trường thời gian.
- **Uniqueness:** DQ-008 đạt 80,74%, cho thấy tồn tại những tổ hợp khóa trạm – thời điểm trùng lặp.

Các trạng thái FAIL cho biết dữ liệu chưa đáp ứng **ngưỡng 100% được lựa chọn ban đầu** trong Data Quality Specification, không đồng nghĩa toàn bộ dataset đều không phù hợp với mọi mục đích phân tích. Việc diễn giải kết quả cần xem xét yêu cầu sử dụng và tác động của từng vấn đề chất lượng, đồng thời chú ý đến số lượng bản ghi thực sự thuộc phạm vi đo lường.

#### Data Quality Baseline

Khi áp dụng một biện pháp khắc phục, việc chỉ xem kết quả đánh giá sau xử lý chưa cho biết chất lượng dữ liệu đã thay đổi như thế nào so với ban đầu.

**Data Quality Baseline**

> Là kết quả đánh giá chất lượng dữ liệu ban đầu được sử dụng làm mốc tham chiếu cho những lần đánh giá tiếp theo.

Để lưu lại các Metrics, Thresholds và trạng thái của tám Rules vừa thực thi theo cùng một cấu trúc, chúng ta bổ sung hàm `save_assessment()` vào file `air_quality_checks.py`.

```python
def save_assessment(rows, output_dir, scope):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    run_id = uuid4().hex

    result = {
        "run_id": run_id,
        "executed_at": pd.Timestamp.now(tz="UTC").isoformat(),
        "dataset": "historical_air_quality_2021_en.csv",
        "scope": scope,
        "rule_definition_version": "air_quality_input_v1",
        "results": rows
    }

    path = output_dir / f"air_quality_assessment_{run_id}.json"
    with path.open("x", encoding="utf-8") as file:
        json.dump(result, file, ensure_ascii=False, indent=2, allow_nan=False)

    return path
```

Quay lại notebook, chúng ta lưu kết quả Assessment vừa thực thi với `scope="Input"`.

```python
from air_quality_checks import save_assessment

baseline_path = save_assessment(
    rows,
    project_root / "results",
    scope="Input"
)

print(baseline_path)
```

Đường dẫn file JSON được in ra để sử dụng khi đối chiếu kết quả ở mục 3.4.

### 3.3. Data Quality Issues and Root Cause Analysis

Kết quả Data Quality Assessment đã xác định những quy tắc không đáp ứng ngưỡng chấp nhận, nhưng chưa cho biết các vấn đề ảnh hưởng như thế nào đến việc sử dụng dữ liệu hoặc bắt nguồn từ đâu. Để hiểu rõ những vấn đề này, chúng ta cần xem xét dữ liệu ở cấp độ bản ghi và tìm kiếm các bằng chứng liên quan.

**Data Quality Issue**

> Là vấn đề được xác định khi dữ liệu không đáp ứng yêu cầu chất lượng đã thiết lập, có khả năng ảnh hưởng đến mục đích sử dụng dữ liệu.

#### Identifying Data Quality Issues

Kết quả đánh giá ở mục 3.2 cho thấy Air Quality Dataset tồn tại các vấn đề về Completeness (DQ-001, DQ-002, DQ-003) và Uniqueness (DQ-008). Do một bản ghi có thể đồng thời không đáp ứng nhiều quy tắc, chúng ta cần xác định mức độ giao nhau giữa các nhóm bản ghi không đạt để đánh giá phạm vi ảnh hưởng.

```python
from pathlib import Path

import pandas as pd

from air_quality_checks import build_rules
```

```python
project_root = Path.cwd()

if not (project_root / "data").is_dir():
    project_root = project_root.parent

prepared_path = (
    project_root / "data/processed/air_quality_profile.csv"
)

prepared = pd.read_csv(
    prepared_path,
    dtype="string",
    keep_default_na=False
).replace("", pd.NA)

prepared["_station_id"] = pd.to_numeric(
    prepared["_station_id"],
    errors="coerce"
).astype("Int64")

prepared["_observation_time"] = pd.to_datetime(
    prepared["_observation_time"],
    utc=True,
    errors="coerce"
)

station = prepared["_station_id"]
times = prepared["_observation_time"]
profile = prepared.drop(
    columns=["_station_id", "_observation_time"]
)

numeric_aqi = pd.to_numeric(
    profile["AQI index"].str.replace(
        ",", "", regex=False
    ),
    errors="coerce"
)

keys = pd.DataFrame({
    "station_id": station,
    "observation_time": times
})

usable = keys.notna().all(axis=1)

```

Chúng ta tái sử dụng `build_rules()` ở mục 3.2 để xác định các bản ghi thuộc phạm vi đo lường nhưng không đáp ứng những Rules đã được đánh giá là FAIL.

```python
rules = build_rules(prepared)

failed_rules = [
    "DQ-001",
    "DQ-002",
    "DQ-003",
    "DQ-008"
]

issues = pd.DataFrame({
    rule_id: eligible & ~passed
    for rule_id, (eligible, passed) in rules.items()
    if rule_id in failed_rules
})
```

```python
issue_count = issues.sum(axis=1)

overlap = (
    issues.astype(int).T
    @ issues.astype(int)
)

display(overlap)

print(
    "Records with at least one issue:",
    int(issue_count.gt(0).sum())
)

print(
    "Records with multiple issues:",
    int(issue_count.ge(2).sum())
)
```

Ma trận `overlap` thể hiện số bản ghi không đạt từng Rule trên đường chéo và số bản ghi đồng thời không đạt hai Rules tại các vị trí còn lại. Riêng DQ-008, phép thống kê chỉ tính những lần xuất hiện dư của mỗi tổ hợp khóa hợp lệ theo định nghĩa Uniqueness Rate ở mục 2.3, thay vì toàn bộ bản ghi thuộc các nhóm khóa trùng.

| Rule ID | DQ-001 | DQ-002 | DQ-003 | DQ-008 |
|---|---:|---:|---:|---:|
| DQ-001 | 793 | 793 | 793 | 0 |
| DQ-002 | 793 | 793 | 793 | 0 |
| DQ-003 | 793 | 793 | 1.314 | 39 |
| DQ-008 | 0 | 0 | 39 | 505 |

```text
Records with at least one issue: 1780
Records with multiple issues: 832
```

Có 1.780 bản ghi không đáp ứng ít nhất một Rule, chiếm 52,12% tổng số bản ghi đầu vào. Trong đó, 832 bản ghi đồng thời không đáp ứng nhiều Rules:

- **793 bản ghi** đồng thời thiếu mã trạm, thông tin thời gian và AQI.
- **39 bản ghi** vừa thiếu AQI vừa là những lần xuất hiện dư của các tổ hợp khóa hợp lệ.

#### Impact Assessment and Prioritization

Các thống kê trên cho biết phạm vi của từng vấn đề chất lượng. Tuy nhiên, hai vấn đề ảnh hưởng đến cùng số lượng bản ghi vẫn có thể gây ra những hậu quả khác nhau đối với kết quả phân tích.

**Impact Assessment**

> Là quá trình đánh giá ảnh hưởng của vấn đề chất lượng đối với mục đích sử dụng dữ liệu.

Mức độ nghiêm trọng (*Severity*) phản ánh hậu quả mà vấn đề có thể gây ra, trong khi mức độ ưu tiên (*Priority*) xác định thứ tự điều tra và xử lý dựa trên tác động, phạm vi ảnh hưởng và sự phụ thuộc giữa các vấn đề.

Với mục tiêu phân tích sự thay đổi AQI theo trạm và thời gian, tình trạng thiếu AQI có thể ảnh hưởng đến khả năng so sánh giữa các trạm nếu các giá trị thiếu phân bố không đồng đều. Để khảo sát vấn đề này, chúng ta thống kê số lượng và tỷ lệ thiếu AQI theo từng trạm có thể xác định được.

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

display(
    missing_by_station.sort_values(
        "missing_rate_pct",
        ascending=False
    )
)

print(
    "Missing AQI with unidentified station:",
    int(
        (
            issues["DQ-003"]
            & station.isna()
        ).sum()
    )
)
```

Một số trạm trong kết quả thống kê:

| Station ID | Records | Missing AQI | Missing Rate |
|---|---:|---:|---:|
| 1585 | 114 | 114 | 100,00% |
| 12488 | 114 | 88 | 77,19% |
| 5507 | 114 | 85 | 74,56% |
| 13250 | 114 | 56 | 49,12% |
| 12957 | 114 | 49 | 42,98% |
| 1584 | 114 | 44 | 38,60% |
| 8767 | 114 | 0 | 0,00% |

Trong số 1.314 bản ghi thiếu AQI, có 793 bản ghi không xác định được trạm và 521 bản ghi thuộc các trạm đã xác định. Sự khác biệt giữa trạm 1585 và trạm 8767 cho thấy Completeness Rate trên toàn bộ dataset không phản ánh đầy đủ khả năng sử dụng dữ liệu của từng trạm. Chẳng hạn, dữ liệu hiện có không cung cấp giá trị AQI nào để phân tích diễn biến chất lượng không khí tại trạm 1585.

Đối với các quan sát trùng khóa, ngoài số lần xuất hiện, chúng ta cần xem xét sự thống nhất giữa các giá trị AQI trong cùng một nhóm. Những đặc điểm cần khảo sát gồm:

- **Matching AQI Values:** Có ít nhất hai giá trị AQI hiện hữu và tất cả các giá trị hiện hữu đều giống nhau.
- **Conflicting AQI Values:** Có nhiều giá trị AQI khác nhau cho cùng một trạm và thời điểm.
- **Missing AQI Values:** Một phần hoặc toàn bộ bản ghi trong nhóm không có giá trị AQI.

Tình trạng thiếu AQI có thể xuất hiện đồng thời với sự thống nhất hoặc mâu thuẫn giữa các giá trị hiện hữu trong một nhóm.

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

display(
    duplicate_groups.nlargest(1, "records")
)

print(
    "Duplicate key groups:",
    len(duplicate_groups)
)

print(
    "Groups with conflicting AQI values:",
    int(duplicate_groups["conflicting_aqi"].sum())
)

print(
    "Groups with partially missing AQI:",
    int(duplicate_groups["partial_missing_aqi"].sum())
)
```

```text
Duplicate key groups: 50
Groups with conflicting AQI values: 1
Groups with partially missing AQI: 1
```

Có tổng cộng 555 bản ghi thuộc 50 nhóm khóa trùng, tương ứng với 505 lần xuất hiện dư. Trong đó, nhóm có số bản ghi lớn nhất thuộc trạm 13015 tại thời điểm `2021-04-27 08:00:00 UTC`, với 72 bản ghi cùng ghi nhận một giá trị AQI. Nếu được sử dụng trực tiếp, những bản ghi này có thể khiến một số quan sát đóng góp nhiều hơn các quan sát khác trong kết quả tổng hợp.

Để khảo sát cụ thể các trường hợp có giá trị AQI mâu thuẫn hoặc thiếu một phần, chúng ta truy xuất các bản ghi thuộc những nhóm tương ứng:

```python
interesting_groups = duplicate_groups.loc[
    duplicate_groups["conflicting_aqi"]
    | duplicate_groups["partial_missing_aqi"]
]

display(interesting_groups)

group_keys = [
    "station_id",
    "observation_time"
]

interesting_records = (
    duplicate_data
    .merge(
        interesting_groups[group_keys],
        on=group_keys
    )
    .sort_values(group_keys)
)

display(interesting_records)
```

| Station ID | Observation Time (UTC) | Records | AQI Values | Issue |
|---|---|---:|---|---|
| 12957 | 2021-05-13 10:00:00 | 2 | 30, 51 | Conflicting AQI |
| 13250 | 2021-05-13 11:00:00 | 2 | 1, NA | Partially Missing AQI |

Hai nhóm trên cho thấy những bản ghi cùng khóa không nhất thiết mang thông tin tương đương. Tại trạm 12957, việc giữ lại tùy ý một trong hai bản ghi sẽ làm thay đổi giá trị AQI đại diện cho quan sát. Trong khi đó, tại trạm 13250, một bản ghi cung cấp giá trị AQI mà bản ghi còn lại không có.

Dựa trên các phát hiện và mục tiêu phân tích, chúng ta xác định thứ tự ưu tiên điều tra ban đầu như sau:

| Priority | Rules | Rationale |
|---:|---|---|
| 1 | DQ-001, DQ-002 | Thiếu thông tin định danh khiến 793 bản ghi không thể được xác định theo grain trạm – thời điểm. |
| 2 | DQ-008 | Các quan sát trùng khóa có thể làm sai lệch kết quả tổng hợp hoặc gây mâu thuẫn về giá trị đo. |
| 3 | DQ-003 | Tình trạng thiếu AQI làm giảm độ bao phủ dữ liệu và ảnh hưởng đến khả năng phân tích tại từng trạm. |

Thứ tự ưu tiên phản ánh sự phụ thuộc giữa các vấn đề: xác định được các quan sát, phân biệt chúng theo grain đã lựa chọn và đánh giá khả năng sử dụng các giá trị AQI tương ứng. Vì vậy, mức độ ưu tiên không nhất thiết tỷ lệ thuận với Quality Gap mà phụ thuộc vào mục đích sử dụng dữ liệu.

#### Root Cause Analysis and Data Lineage

Thứ tự ưu tiên giúp chúng ta xác định những vấn đề cần được điều tra trước. Tuy nhiên, mức độ ảnh hưởng của một vấn đề không cho biết nguyên nhân khiến vấn đề đó phát sinh.

**Root Cause Analysis (RCA)**

> Là quá trình điều tra nhằm xác định nguyên nhân dẫn đến một vấn đề dựa trên những bằng chứng có thể kiểm chứng.

Trong quá trình điều tra, cần phân biệt giữa triệu chứng quan sát được, giả thuyết giải thích và nguyên nhân đã được xác nhận. Khi dữ liệu đi qua nhiều hệ thống và bước xử lý khác nhau, chúng ta có thể sử dụng Data Lineage để thu hẹp phạm vi điều tra.

**Data Lineage**

> Là thông tin mô tả nguồn gốc và các bước di chuyển, biến đổi mà dữ liệu đã trải qua.

Với Air Quality Dataset, chúng ta đối chiếu các bản ghi không đạt trong Assessment với các bản ghi tương ứng trong CSV nguồn để xác định vấn đề đã tồn tại trước hay phát sinh trong quá trình chuẩn bị dữ liệu.

```python
raw = pd.read_csv(
    project_root / "data/historical_air_quality_2021_en.csv",
    dtype="string",
    keep_default_na=False
)

raw.columns = raw.columns.str.strip()

assert len(raw) == len(profile)

evidence_columns = [
    "Station ID",
    "AQI index",
    "Data Time S",
    "Data Time Tz"
]

evidence = raw.loc[
    issue_count.gt(0),
    evidence_columns
].join(issues)

display(evidence.head(10))
```

```python
raw_aqi_values = (
    raw.loc[
        issues["DQ-003"],
        "AQI index"
    ]
    .str.strip()
    .value_counts(dropna=False)
)

display(
    raw_aqi_values
    .rename_axis("raw_value")
    .reset_index(name="records")
)
```

| Raw Value | Records |
|---|---:|
| Empty string | 797 |
| `-` | 517 |
| **Total** | **1.314** |

Kết quả cho thấy toàn bộ các giá trị AQI được ghi nhận là thiếu trong Assessment đã được biểu diễn bằng chuỗi rỗng hoặc dấu `-` trong CSV nguồn. Như vậy, Data Preparation đã nhận diện và chuẩn hóa những giá trị thiếu hiện có, thay vì làm mất các giá trị AQI trong quá trình biến đổi.

```python
duplicate_evidence = (
    raw.loc[
        duplicate_members,
        evidence_columns
    ]
    .join(keys)
    .sort_values(
        ["station_id", "observation_time"]
    )
)

display(duplicate_evidence.head(10))
```

Một nhóm bản ghi trùng khóa trong kết quả đối chiếu:

| Record Index | Station ID | AQI index | Data Time S | Data Time Tz |
|---:|---:|---|---|---|
| 591 | 1584 | `-` | 2021-03-03 09:00:00 | +07:00 |
| 614 | 1584 | `-` | 2021-03-03 09:00:00 | +07:00 |
| 637 | 1584 | `-` | 2021-03-03 09:00:00 | +07:00 |

Các bản ghi trên đã có cùng mã trạm và thời điểm quan sát ngay trong CSV. Kết quả truy vết xác định rằng tình trạng trùng khóa của nhóm này đã tồn tại trong dữ liệu nguồn trước khi thời gian quan sát được chuẩn hóa về UTC.

### 3.4. Data Cleansing and Remediation

Sau khi xác định các vấn đề chất lượng, chúng ta cần lựa chọn các biện pháp khắc phục dựa trên đặc điểm của dữ liệu, nguyên nhân của vấn đề và yêu cầu sử dụng. Một trong những phương pháp phổ biến là Data Cleansing.

**Data Cleansing**

> Là quá trình xử lý các giá trị thiếu, không hợp lệ, không nhất quán hoặc trùng lặp nhằm cải thiện chất lượng dữ liệu.

Tuy nhiên, làm sạch dữ liệu chủ yếu giải quyết những vấn đề đã xuất hiện trong dữ liệu. Nếu nguyên nhân bắt nguồn từ hệ thống nguồn, logic xử lý hoặc quy trình nghiệp vụ, chúng ta có thể cần thực hiện các biện pháp khắc phục ở phạm vi rộng hơn.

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

Dựa trên kết quả phân tích ở mục 3.3 và mục tiêu phân tích AQI theo trạm và thời gian, chúng ta lựa chọn các phương án xử lý sau:

| Issue | Remediation Strategy | Rationale |
|---|---|---|
| Không xác định được mã trạm hoặc thời điểm quan sát | Cách ly bản ghi | Không thể xác định quan sát theo grain mong muốn. |
| Trùng khóa với các giá trị AQI giống nhau | Giữ một bản ghi đại diện | Tránh tính cùng một quan sát nhiều lần. |
| Trùng khóa với AQI thiếu một phần, không có mâu thuẫn | Ưu tiên bản ghi có AQI | Tận dụng giá trị hiện có trong dữ liệu nguồn. |
| Trùng khóa với các giá trị AQI mâu thuẫn | Cách ly toàn bộ nhóm | Chưa có căn cứ để xác định giá trị đại diện. |
| Quan sát có khóa hợp lệ nhưng thiếu AQI | Giữ nguyên giá trị thiếu | Bảo toàn thông tin định danh của quan sát. |

#### Implementing Data Quality Remediation

Chúng ta sử dụng dữ liệu đã được chuẩn bị ở mục 3.1 và import hai hàm `assess()` và `save_assessment()` từ file `air_quality_checks.py` đã xây dựng ở mục 3.2 để đánh giá lại dữ liệu.

```python
import json
from pathlib import Path

import pandas as pd

from air_quality_checks import assess, save_assessment
```

```python
project_root = Path.cwd()

if not (project_root / "data").is_dir():
    project_root = project_root.parent

prepared_path = (
    project_root / "data/processed/air_quality_profile.csv"
)

prepared = pd.read_csv(
    prepared_path,
    dtype="string",
    keep_default_na=False
).replace("", pd.NA)

prepared["_station_id"] = pd.to_numeric(
    prepared["_station_id"],
    errors="coerce"
).astype("Int64")

prepared["_observation_time"] = pd.to_datetime(
    prepared["_observation_time"],
    utc=True,
    errors="coerce"
)

key_columns = [
    "_station_id",
    "_observation_time"
]
```

Trước hết, chúng ta xác định các bản ghi không có khóa hợp lệ và những nhóm khóa chứa nhiều giá trị AQI phân biệt. Các bản ghi này được đưa vào tập dữ liệu cách ly (`quarantine`) cùng với lý do tương ứng.

```python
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

Đối với các nhóm khóa còn lại, chúng ta sắp xếp các bản ghi theo sự hiện diện của AQI trước khi loại bỏ những lần xuất hiện dư. Nếu các bản ghi có cùng giá trị AQI hoặc đều thiếu AQI, bản ghi xuất hiện đầu tiên được giữ lại. Các thuộc tính khác được lấy từ chính bản ghi đại diện.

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

Sau khi áp dụng các biện pháp trên, chúng ta thống kê số lượng bản ghi được cách ly, loại bỏ do trùng lặp và giữ lại.

```python
summary = pd.Series({
    "Input records": len(prepared),
    "Unusable observation key": len(invalid_keys),
    "Conflicting AQI records": len(conflicting_records),
    "Redundant records": len(redundant),
    "Remediated records": len(cleaned)
})

display(summary)

assert len(prepared) == (
    len(quarantine)
    + len(redundant)
    + len(cleaned)
)
```

| Record Disposition | Records |
|---|---:|
| Input records | 3.415 |
| Quarantined (unusable key) | 793 |
| Quarantined (conflicting AQI) | 2 |
| Removed redundant records | 504 |
| **Remediated records** | **2.116** |

Trong số 2.117 tổ hợp khóa phân biệt được xác định ở mục 3.2, có 2.116 tổ hợp được giữ lại. Tổ hợp còn lại thuộc trạm 12957 tại thời điểm `2021-05-13 10:00:00 UTC`, với hai giá trị AQI mâu thuẫn là 30 và 51.

```python
cleaned.to_csv(
    prepared_path.with_name("air_quality_remediated.csv"),
    index=False
)

quarantine.to_csv(
    prepared_path.with_name("air_quality_quarantine.csv"),
    index=False
)
```

#### Data Quality Reassessment

Các biện pháp vừa áp dụng đã làm thay đổi số lượng và thành phần bản ghi. Tuy nhiên, số lượng bản ghi được giữ lại chưa cho biết những yêu cầu chất lượng nào đã được đáp ứng.

**Data Quality Reassessment**

> Là quá trình đánh giá lại chất lượng dữ liệu sau khi áp dụng các biện pháp khắc phục.

Để đối chiếu kết quả với Data Quality Baseline, chúng ta sử dụng lại tám Rules ở mục 3.2 với cùng điều kiện kiểm tra, phương pháp tính Metric và Threshold.

```python
after_rows = assess(cleaned)

after = pd.DataFrame(after_rows)

# Thay tên file bằng tên baseline đã lưu ở mục 3.2 nếu chạy lại Assessment.
baseline_path = (
    project_root / "results"
    / "air_quality_assessment_ae66220495a04650be185e3d73a6996f.json"
)

baseline = pd.DataFrame(
    json.loads(
        baseline_path.read_text(encoding="utf-8")
    )["results"]
)

comparison = baseline.merge(
    after,
    on="rule_id",
    suffixes=("_before", "_after")
)

comparison["improvement_pp"] = (
    comparison["metric_pct_after"]
    - comparison["metric_pct_before"]
).round(2)

display(comparison[[
    "rule_id",
    "eligible_count_before",
    "eligible_count_after",
    "metric_pct_before",
    "metric_pct_after",
    "improvement_pp",
    "status_before",
    "status_after"
]])
```

```python
save_assessment(
    after_rows,
    project_root / "results",
    scope="After Remediation"
)
```

Trong bảng kết quả, Improvement được tính bằng chênh lệch giữa Metric sau và trước Remediation, biểu diễn theo điểm phần trăm.

| Rule ID | Eligible Before | Eligible After | Metric Before | Metric After | Improvement (pp) | Status Before | Status After |
|---|---:|---:|---:|---:|---:|---|---|
| DQ-001 | 3.415 | 2.116 | 76,78% | 100% | +23,22 | FAIL | PASS |
| DQ-002 | 3.415 | 2.116 | 76,78% | 100% | +23,22 | FAIL | PASS |
| DQ-003 | 3.415 | 2.116 | 61,52% | 77,22% | +15,70 | FAIL | FAIL |
| DQ-004 | 2.622 | 2.116 | 100% | 100% | 0 | PASS | PASS |
| DQ-005 | 2.622 | 2.116 | 100% | 100% | 0 | PASS | PASS |
| DQ-006 | 2.101 | 1.634 | 100% | 100% | 0 | PASS | PASS |
| DQ-007 | 1 | 1 | 100% | 100% | 0 | PASS | PASS |
| DQ-008 | 2.622 | 2.116 | 80,74% | 100% | +19,26 | FAIL | PASS |

Sau Remediation, số Rules đáp ứng ngưỡng chấp nhận tăng từ 4 lên 7. Những thay đổi đáng chú ý gồm:

- **DQ-001, DQ-002 và DQ-008:** Các Rules này đã chuyển từ FAIL sang PASS sau khi cách ly những bản ghi không có khóa hợp lệ và xử lý các quan sát trùng khóa. Sự cải thiện đến từ việc thay đổi thành phần dữ liệu, không phải khôi phục những thông tin bị thiếu.
- **DQ-003:** Completeness Rate tăng từ 61,52% lên 77,22% nhưng vẫn chưa đáp ứng ngưỡng chấp nhận, với 482 quan sát còn thiếu AQI.

Qua trường hợp này, chúng ta có thể thấy rằng việc cải thiện chất lượng dữ liệu không nhất thiết đòi hỏi phải sửa chữa mọi bản ghi có vấn đề. Tùy thuộc vào thông tin hiện có và mục đích sử dụng, chúng ta có thể lựa chọn cách ly, loại bỏ hoặc giữ lại dữ liệu, đồng thời sử dụng kết quả Reassessment để xác định những yêu cầu chất lượng đã được đáp ứng và những vấn đề còn tồn tại.

