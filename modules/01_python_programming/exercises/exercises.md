# Bài tập Module 01 · Tự làm trước khi xem lời giải

Đọc input, ràng buộc, kết quả mong đợi và gợi ý; thử code trước khi mở
`../solutions/solutions.md`.

## Bài học 1 · Python nền tảng

### Cơ bản

**01-B1 · Kiểu dữ liệu và chuyển kiểu**

- Bối cảnh: Cảm biến gửi số đo dưới dạng text.
- Đầu vào: Chuỗi `"18.5"` và `"bad"`.
- Yêu cầu: Chuyển chuỗi thứ nhất sang float; giải thích lỗi của chuỗi thứ hai.
- Tiêu chí: Giữ đơn vị, không lặng lẽ đổi giá trị sai thành 0.
- Gợi ý: Dùng `float()` trong try block hẹp.

**01-B2 · Collections**

- Bối cảnh: Phân tích đăng ký khóa học.
- Đầu vào: Tên `['An','Binh','An']`, điểm `{'An':8,'Binh':5}`.
- Yêu cầu: Xóa tên lặp nhưng giữ thứ tự đầu tiên; tra hai điểm; giải thích cấu
  trúc phù hợp cho từng thao tác.
- Tiêu chí: Danh sách unique là `['An','Binh']`, mapping tên-điểm không đổi.
- Gợi ý: Set kiểm tra membership; list giữ thứ tự; dict ánh xạ key-value.

**01-B3 · Rẽ nhánh và vòng lặp**

- Bối cảnh: Một batch có phút học mỗi ngày.
- Đầu vào: `[20, 0, -2, 35]`.
- Yêu cầu: Dùng loop/conditional cộng giá trị không âm và đếm giá trị âm sai lệch.
- Tiêu chí: Tổng hợp lệ 55 phút, số giá trị lỗi là 1.
- Gợi ý: Kiểm tra trước khi cộng vào tổng.

### Trung cấp

**01-I1 · Hàm, file và exception**

- Bối cảnh: Đọc một integer mỗi dòng từ text file.
- Đầu vào: Các dòng `12`, `bad`, `7`.
- Yêu cầu: Viết hàm trả integer hợp lệ và số dòng bị loại; mở UTF-8 bằng context
  manager.
- Tiêu chí: Kết quả `[12,7]`, số lỗi 1; file đóng kể cả khi lỗi.
- Gợi ý: Catch `ValueError` theo dòng, không bọc toàn bộ vòng đọc.

**01-I2 · Thiết kế hướng đối tượng**

- Bối cảnh: Chương trình monitoring nhận streaming readings.
- Đầu vào: Base `Sensor` có identifier và `TemperatureSensor` đổi Celsius sang
  Fahrenheit.
- Yêu cầu: Viết init, private storage/property, inheritance và một validation.
- Tiêu chí: 0°C thành 32°F; giá trị không phải số báo exception rõ.
- Gợi ý: Identity nằm ở base; conversion nằm ở subclass chuyên biệt.

### Nâng cao

**01-A1 · Tóm tắt CSV an toàn**

- Bối cảnh: Tổng hợp file cục bộ có `topic` và `minutes`.
- Đầu vào: Hàng hợp lệ, topic thiếu, minutes không phải số hoặc thời lượng âm.
- Yêu cầu: Viết hàm có type hints validate hàng, tính mean theo topic, ghi lý do
  loại và xử lý file không tồn tại.
- Tiêu chí: Không sửa raw file; kết quả deterministic; có test input hợp lệ/sai.
- Gợi ý: Tách parsing, validation, aggregation và CLI/file handling.
