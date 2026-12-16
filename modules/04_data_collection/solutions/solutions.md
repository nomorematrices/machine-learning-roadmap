# Lời giải có giải thích · Module 04

Mã lời giải khớp với bài tập; hãy thử giải trước khi đọc. Có thể dùng cách khác
nếu giữ nguyên an toàn dữ liệu, tính lặp lại và tiêu chí của bài.

## 04-B1

Đầu tiên kiểm tra header có đủ `device_id`, `timestamp`, `value`. Giữ số hàng
nguồn. ID lặp vi phạm khóa và cần loại/trộn theo chính sách phiên bản đã nêu;
timestamp sai định dạng cần quarantine vì không thể tin thứ tự thời gian; value
trống chỉ là missing hợp lệ nếu data contract cho phép. Báo số hàng hợp lệ, lỗi,
missing và ghi lý do theo từng hàng thay vì âm thầm bỏ dữ liệu.

## 04-B2

Parse thành object, kiểm tra `items` là list rồi validate từng item riêng. Nhận
item nếu `id` là chuỗi không rỗng và `value` là số hoặc null theo schema. Trả
item thiếu ID vào error report, ví dụ `row=2, reason="missing required field id"`;
tiếp tục xử lý các item khác. Không để một bản ghi sai làm mất toàn response.

## 04-B3

CSV hợp bảng phẳng dễ mở và diff; JSON giữ cấu trúc event lồng nhau; Excel hữu
ích cho trao đổi thủ công nhiều sheet nhưng cần engine đọc và kém phù hợp làm
schema liên thông ổn định; Parquet có kiểu dữ liệu, nén và đọc theo cột hiệu quả
cho analytics nhưng cần engine. Chọn theo consumer, độ lớn và độ ổn định schema,
không chỉ theo kích thước file.

## 04-I1

Tạo connection `sqlite3.connect(":memory:")`, tạo bảng và thêm fixture bằng
`executemany`. Truy vấn an toàn là
`connection.execute("SELECT COUNT(*), AVG(value) FROM readings WHERE value >= ?", (threshold,))`.
Placeholder tách value khỏi cú pháp SQL, tránh lỗi quote và SQL injection. Với
ngưỡng 0.5, chỉ hàng có value số từ 0.5 trở lên được tính.

## 04-I2

Dùng `urlopen(url, timeout=10)` trong context manager, kiểm tra HTTP status rồi
đọc bytes, parse JSON, kiểm tra object có `items` list và validate schema item.
Xử lý `TimeoutError`, `HTTPError`/`URLError`, `JSONDecodeError`, `ValueError`
riêng. Chỉ retry lỗi transient với số lần giới hạn; không retry schema sai vô
hạn. Test bằng response giả hoặc opener injection để không cần Internet.

## 04-A1

Đọc raw file không chỉnh sửa, chuẩn hóa record, validate ID/timestamp/value và
ghi source file + số dòng cho mọi lỗi. Mở transaction, insert hợp lệ qua query
parameter và unique constraint `event_id`; có thể dùng `ON CONFLICT DO NOTHING`
cho chính sách bỏ qua bản lặp. Commit khi cả lô thành công, rollback khi database
lỗi. Error report deterministic chứa dòng, giá trị lỗi và lý do. Lần chạy lại
giữ nguyên row count; đếm duplicate riêng để người học nhìn thấy dữ liệu lặp.
Lưu hash nguồn/run metadata nếu cần truy vết.
