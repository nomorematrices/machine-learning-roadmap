# Lời giải có giải thích · Module 00

Hãy tự làm bài tương ứng trước; câu trả lời khác vẫn hợp lệ nếu reasoning tuân
thời điểm dự đoán và training signal.

## 00-B1

Hệ A là conventional programming: developer tự viết blocked-word rule. Hệ B là
machine learning vì ước lượng decision rule từ ví dụ đã gắn nhãn. Hệ chạy thật
vẫn có thể ghép score đã học với policy viết tay.

## 00-B2

(a) Supervised regression vì giá là target. (b) Unsupervised vì không có target
được cung cấp. (c) Semi-supervised vì ít ảnh có nhãn bổ sung nhiều ảnh chưa nhãn.
(d) Reinforcement learning vì action dẫn tới reward/penalty. Learning setting
được định nghĩa bởi tín hiệu phản hồi, không phải lĩnh vực ứng dụng.

## 00-B3

ML Engineer thường làm chất lượng dataset, huấn luyện, đánh giá và inference đáng
tin cậy. AI Engineer có thể tích hợp endpoint vào sản phẩm, thiết kế retrieval /
tool flow và đánh giá tương tác người dùng. Hai vai trò chồng lấp; cả hai cần
framing bài toán, evaluation và giao tiếp.

## 00-I1

Sample là một forecast origin/ngày phát dự báo; target là nhu cầu từng ngày tuần
tới. Features hợp lệ gồm các lag nhu cầu đã quan sát, weekday/holiday và dự báo
thời tiết đã được phát hành tại thời điểm đó. Baseline có thể lặp lại tuần trước
hoặc dự đoán training mean. Thời tiết tương lai thực tế hoặc số nhu cầu đã được
hiệu chỉnh sau đó là leakage.

## 00-I2

Dùng patient-grouped holdout và tốt hơn nữa giữ giai đoạn tương lai riêng nếu mục
tiêu là triển khai sau này. Xác định target/thời điểm trước, audit features,
split, fit preprocessing/model trên train, chọn bằng validation, đánh giá test
một lần, triển khai có human review; theo dõi recall/calibration/missing và lỗi
theo nhóm. Random row split có thể làm model nhớ thông tin đặc thù bệnh nhân.

## 00-A1

Đo precision/recall từng lớp, confusion matrix và calibration trên holdout đại
diện. Chuyển case confidence thấp sang người review và đặt vùng abstention.
Theo dõi class mix, confidence, nhãn lỗi đến trễ và tải review. Rollback nếu
recall giảm liên tục hoặc lỗi/khối lượng review tăng mạnh. Đồng thuận threshold
với người chịu ảnh hưởng; aggregate score cao không chứng minh mọi category an
toàn như nhau.
