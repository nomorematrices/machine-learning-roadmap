# Bài tập Module 00 · Tự làm trước khi mở lời giải

Mỗi bài cho bối cảnh, đầu vào, yêu cầu và tiêu chí tự kiểm tra. Lời giải có lập
luận nằm riêng tại `../solutions/solutions.md`.

## Bài học 1 · ML là gì và framing bài toán

### Cơ bản

**00-B1 · Đây có phải ML?**

- Bối cảnh: Bộ lọc thư phải gắn nhãn spam/không spam.
- Đầu vào: Hệ A dùng danh sách từ cấm do người viết; hệ B fit classifier từ
  email cũ có nhãn.
- Yêu cầu: Phân loại hai hệ và nói rõ phần nào được học.
- Tiêu chí: Giải thích vai trò của ví dụ và nhãn.
- Gợi ý: Ai cung cấp quy tắc quyết định?

**00-B2 · Chọn learning setting**

- Bối cảnh: Nhóm có bốn loại dữ liệu/feedback.
- Đầu vào: (a) giá nhà có nhãn, (b) hồ sơ khách chưa gắn nhãn, (c) ảnh chỉ có ít
  nhãn, (d) agent nhận reward khi đạt mục tiêu.
- Yêu cầu: Ghép với supervised, unsupervised, semi-supervised, reinforcement.
- Tiêu chí: Nêu training signal trong từng trường hợp.
- Gợi ý: Tìm target, không có target, ít nhãn hoặc reward sau action.

**00-B3 · Vai trò nghề nghiệp**

- Bối cảnh: Công ty làm trợ lý xử lý support ticket.
- Đầu vào: Thu thập dữ liệu, chọn model, tích hợp API, giám sát và trải nghiệm
  người dùng.
- Yêu cầu: Gán hai trách nhiệm cho ML Engineer, hai cho AI Engineer và nêu một
  kỹ năng chung.
- Tiêu chí: Giải thích vì sao chức danh có thể chồng lấp giữa tổ chức.
- Gợi ý: Tách lifecycle dữ liệu/model với tích hợp sản phẩm, nhưng nhớ hợp tác.

### Trung cấp

**00-I1 · Định nghĩa bài toán dự đoán**

- Bối cảnh: Điện lực dự báo nhu cầu từng ngày trong tuần tới.
- Đầu vào: Nhu cầu lịch sử, calendar, dự báo thời tiết có sẵn lúc phát dự báo.
- Yêu cầu: Xác định sample, target, prediction time, ba feature hợp lệ và naive
  baseline.
- Tiêu chí: Loại feature chỉ xuất hiện sau ngày dự báo.
- Gợi ý: Ghi thời điểm chính xác prediction được tạo.

**00-I2 · Workflow và cách chia dữ liệu**

- Bối cảnh: Bệnh viện dự đoán tái nhập viện từ encounter nhiều năm.
- Đầu vào: Nhiều encounter cùng bệnh nhân, timestamp và outcome nhị phân.
- Yêu cầu: Đề xuất split và workflow từ framing tới monitoring.
- Tiêu chí: Giải thích vì sao chia random theo hàng có thể đưa cùng bệnh nhân vào
  cả train lẫn test.
- Gợi ý: Cân nhắc group bệnh nhân và thời gian.

### Nâng cao

**00-A1 · Tiêu chí thành công an toàn**

- Bối cảnh: Ticket-routing model chuyển case tự động khi confidence cao.
- Đầu vào: Gán nhầm tốn kém, người có thể review case không chắc, loại ticket đổi
  theo thời gian.
- Yêu cầu: Định nghĩa offline metric, human fallback, monitor triển khai và một
  rollback signal.
- Tiêu chí: Giải thích cách giảm rủi ro class imbalance và distribution shift.
- Gợi ý: Accuracy không thể hiện chi phí từng loại lỗi.
