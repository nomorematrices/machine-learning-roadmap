# Bài tập Module 04 · Tự làm trước khi mở lời giải

Mọi bài đều dùng fixture cục bộ, không cần gọi dịch vụ Internet. Ghi rõ giả định,
đầu vào, kết quả mong đợi và lý do làm sạch dữ liệu. Lời giải theo mã bài nằm
riêng tại `../solutions/solutions.md`.

## Bài học 1 · Nguồn dữ liệu và định dạng

### Cơ bản

**04-B1 · Kiểm tra bảng CSV**

- Bối cảnh: Bạn đọc file xuất từ thiết bị để phân tích.
- Đầu vào: Cột bắt buộc `device_id`, `timestamp`, `value`; có một ID lặp, một
  timestamp lỗi và một ô value trống.
- Yêu cầu: Đề xuất validation và phân loại từng hàng thành hợp lệ, lỗi, hoặc cần
  chính sách xử lý missing.
- Tiêu chí: Giữ chỉ số hàng gốc; phân biệt lỗi schema với missing được cho phép.
- Gợi ý: Validation là hợp đồng dữ liệu đã công bố, không phải cleanup tùy ý.

**04-B2 · Đọc JSON có kiểm tra**

- Bối cảnh: Response kiểu API chứa danh sách event.
- Đầu vào: Một event có `id` và `value`; event còn lại thiếu `id`.
- Yêu cầu: Parse danh sách, kiểm tra key/type của từng event, trả lại bản ghi
  được nhận và lỗi theo từng hàng.
- Tiêu chí: Một hàng được nhận, hàng thiếu ID bị từ chối với lý do rõ.
- Gợi ý: Xác thực cấu trúc trước khi truy cập field lồng nhau.

**04-B3 · Chọn định dạng file**

- Bối cảnh: Nhóm lưu báo cáo phẳng, event lồng nhau và bảng analytics lớn.
- Đầu vào: Có CSV, JSON, Excel, Parquet.
- Yêu cầu: Chọn một định dạng cho mỗi trường hợp, giải thích khả năng đọc,
  schema, kích thước và hệ sinh thái hỗ trợ.
- Tiêu chí: Nêu Excel/Parquet cần engine tùy chọn trong môi trường học.
- Gợi ý: Phân biệt dữ liệu bảng với dữ liệu lồng nhau và cân nhắc quét cột.

### Trung cấp

**04-I1 · Truy vấn SQLite an toàn**

- Bối cảnh: Lọc sensor readings theo ngưỡng do người dùng nhập.
- Đầu vào: Bảng in-memory `readings(device_id, timestamp, value)` và ngưỡng tách
  riêng khỏi câu SQL.
- Yêu cầu: Tạo dữ liệu; truy vấn `value >= threshold`; tính count và mean.
- Tiêu chí: Ngưỡng `0.5` truyền bằng SQL parameter, không ghép chuỗi.
- Gợi ý: Dùng placeholder `?` và tuple tham số.

**04-I2 · Thiết kế HTTP client chịu lỗi**

- Bối cảnh: Endpoint miễn phí có thể tạm lỗi hoặc đổi response.
- Đầu vào: URL là tham số; response hợp lệ phải có field `items` dạng danh sách.
- Yêu cầu: Viết code hoặc pseudocode có timeout, kiểm tra status, JSON/schema và
  chính sách lỗi giới hạn.
- Tiêu chí: Không cần gửi request thật hay credential; mô tả cách test bằng mock.
- Gợi ý: Tách timeout, lỗi HTTP, JSON sai và schema sai thành loại lỗi riêng.

### Nâng cao

**04-A1 · Pipeline ingest có thể chạy lại**

- Bối cảnh: Feed CSV/JSON hằng ngày cần nhập vào SQLite.
- Đầu vào: `event_id` ổn định, timestamp, value tùy chọn; file có thể lặp hoặc có
  dòng sai định dạng.
- Yêu cầu: Thiết kế và cài đặt extract, validation, xử lý duplicate, transaction,
  báo cáo chất lượng và hành vi rerun.
- Tiêu chí: Chạy lại fixture không tăng bản ghi; dòng lỗi vào error report; file
  nguồn không bị sửa.
- Gợi ý: Dùng unique key, parameterized insert trong transaction.
