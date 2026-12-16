# Lesson 1 · Thu thập dữ liệu có kiểm soát

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_01_python](../../01_python_programming/theory/lesson_01_python.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** sets, keys, timestamps and intervals.
- **Khái niệm lập trình liên quan (Related programming concepts):** CSV/JSON/file handling, SQLite, schema validation, API timeouts.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_01_numpy_pandas](../../05_data_science_libraries/theory/lesson_01_numpy_pandas.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Chọn CSV/Excel/JSON/Parquet phù hợp; đọc nguồn SQL và hiểu trade-off NoSQL; gọi
API có timeout và kiểm tra schema; ghi nguồn, thời gian và điều kiện truy cập.

## B. Kiến thức tiên quyết

Python collection và file handling từ module 01. Không cần server hay API key.

## C. Trực giác

Data collection là một phần của phép đo. Một file CSV có thể bị đổi delimiter;
API có thể trả lỗi hoặc field thiếu; database có thể có record lặp. Trước khi
model hóa, cần biết record được tạo ở đâu, lúc nào, theo đơn vị nào và có được
phép sử dụng không. Internet, mobile apps và IoT là nguồn có thể tạo event stream,
nhưng khối lượng, quyền riêng tư và sampling bias khác nhau.

## D. Nền tảng khái niệm

- CSV: bảng dạng text dễ trao đổi; schema yếu, kiểu cột có thể bị đoán sai.
- Excel: workbook nhiều sheets/formulas; phù hợp trao đổi thủ công nhưng khó diff.
- JSON: object/list lồng nhau; thường dùng trong API và event logs.
- Parquet: columnar, typed, nén tốt cho analytics; cần engine như `pyarrow`.
- SQL relational database: schema và joins rõ; SQLite chạy local không cần server.
- NoSQL: document/key-value/wide-column/graph phục vụ truy vấn và schema khác;
  không đồng nghĩa “không có schema”.
- API: hợp đồng request/response. Dùng timeout, kiểm tra status, schema, pagination,
  retry có giới hạn; không lưu token bí mật trong notebook.

Collection và target cần có cùng định nghĩa thời gian. Với prediction tại thời
điểm `t`, chỉ dùng thông tin đã tồn tại tại `t`. Ghi `source`, `retrieved_at`,
unit, license và transformation để tạo data provenance.

## E. Triển khai bằng Python

```python
import sqlite3

with sqlite3.connect(":memory:") as connection:
    connection.execute("CREATE TABLE trips (trip_id INTEGER, minutes REAL)")
    connection.executemany(
        "INSERT INTO trips VALUES (?, ?)", [(1, 12.0), (2, 18.0)]
    )
    rows = connection.execute(
        "SELECT COUNT(*), AVG(minutes) FROM trips WHERE minutes > ?", (0,)
    ).fetchone()
print(rows)  # (2, 15.0)
```

SQL parameter `?` tách data khỏi query, tránh ghép string thành SQL. Với API:
đặt timeout, xác nhận status rồi validate schema trước khi dùng response:

```python
import json
from urllib.request import urlopen


def decode_json(payload: bytes) -> dict[str, object]:
    """Decode one local/API JSON object and validate its top-level type."""
    value = json.loads(payload)
    if not isinstance(value, dict):
        raise ValueError("expected a JSON object")
    return value


# For a learner-selected endpoint, urlopen(url, timeout=10) returns a response;
# always use the context manager and validate status/schema before processing.
fixture = decode_json(b'{"event_id": "e-1", "kind": "view"}')
print(fixture["kind"])
```

Với API live, `urllib.request.urlopen(url, timeout=10)` phải nằm trong
`with` block; xử lý HTTP errors, pagination và usage policy. Notebook không gọi
endpoint để tiếp tục chạy được offline.

Ví dụ Pandas loaders (Excel/Parquet engines là optional extra):

```python
import pandas as pd

csv_table = pd.read_csv("events.csv")
# workbook = pd.read_excel("events.xlsx", sheet_name="events")
# columnar = pd.read_parquet("events.parquet")
```

Không bật comment khi chưa cài format engine; Excel thường cần `openpyxl`, Parquet
cần `pyarrow`, được cài bằng `python -m pip install -e '.[data-formats]'`.

## F. Tự cài đặt và dùng thư viện

CSV parsing thủ công hữu ích để thấy delimiter/quote pitfalls; `csv`/Pandas xử lý
edge cases chuẩn. SQLite local tốt cho học join/grouping; production database có
quyền truy cập, backup và concurrency concerns.

## G. Ví dụ thực tế

Notebook dựng SQLite in-memory, insert hai trip, query mean; sau đó parse JSON
fixture tương tự response API nhưng chạy hoàn toàn offline.

## H. Lỗi thường gặp

- Gọi endpoint không timeout hoặc bỏ qua HTTP error.
- Chỉ đọc trang đầu của API có pagination.
- Dùng string interpolation cho SQL values.
- Đọc số có dấu phẩy thập phân hoặc timezone mà không kiểm tra locale.
- Coi JSON lồng nhau là bảng phẳng trước khi quyết định nested field nào cần giữ.
- Bỏ metadata về license, source, thời điểm và đơn vị đo.

## I. Bài tập

Xem các mức beginner/intermediate/advanced trong `exercises/exercises.md`.

## J. Lời giải

Đáp án có SQL và parse reasoning trong `solutions/solutions.md`.

## K. Kiểm tra kiến thức

1. Tại sao API request nên có timeout?
2. Khi nào Parquet thường có lợi hơn CSV?
3. Làm sao đưa giá trị user vào SQL an toàn?

## L. Đọc thêm

- [Python sqlite3](https://docs.python.org/3/library/sqlite3.html)
- [Apache Parquet](https://parquet.apache.org/docs/)

