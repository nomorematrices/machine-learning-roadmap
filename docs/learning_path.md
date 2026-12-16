# Learning path

Lộ trình khuyến nghị đi từ biểu diễn dữ liệu đến quyết định mô hình. Có thể
điều chỉnh tốc độ, nhưng nên giữ thứ tự các prerequisite.

| Chặng | Modules | Kết quả đầu ra |
|---|---|---|
| 1. Định hướng và code | 00–01 | Viết script Python, hàm, đọc file, xử lý lỗi |
| 2. Ngôn ngữ toán | 02–03 | Đọc shape, đạo hàm, xác suất và bất định |
| 3. Dữ liệu | 04–05 | Đọc CSV/JSON/Parquet, truy vấn SQL, phân tích bảng/array |
| 4. Quy trình ML | 06 | Chia dữ liệu, pipeline, tránh leakage và tái lập |
| 5. Mô hình cổ điển | 07–09 | Huấn luyện, chọn metric, kiểm tra lỗi và tổng quát hóa |
| 6. Mô hình biểu diễn | 10–11 | Giải thích NN, CNN, sequence, transformer, NLP, XAI |
| 7. Tích hợp | Projects 01–07 | Tạo deliverables có thể tái chạy và đánh giá |

Một chu kỳ học cho mỗi bài: (1) tự diễn giải trực giác, (2) viết lại công thức
bằng lời, (3) dự đoán kết quả trước khi chạy code, (4) thay đổi một yếu tố,
(5) giải thích thay đổi bằng metric hoặc hình vẽ. Chỉ chuyển tiếp khi có thể
giải thích lỗi và giới hạn của ví dụ, không chỉ chạy được notebook.

Các prereq là liên kết đến lesson cụ thể; chưa đạt rubric ở một prerequisite thì
hãy quay lại bài đó dù đã hoàn tất module. Xem [prerequisite graph](prerequisite_graph.md)
và [mastery rubric](../modules/00_introduction/assessments/mastery.md) để theo dõi.

## Phụ thuộc quan trọng

- Python → NumPy/Pandas → biểu diễn toán học trong code.
- Đại số tuyến tính + giải tích + xác suất → tối ưu và mô hình.
- Thống kê + data workflow → thiết kế đánh giá đáng tin.
- ML fundamentals → supervised / unsupervised → evaluation.
- Vectorization, gradient và evaluation → deep learning.
- Deep learning fundamentals → attention, transformer và advanced NLP.

Reinforcement learning được giới thiệu ở module 06, sau đó Q-learning,
Deep-Q Networks, policy gradients và actor-critic được mở rộng ở module 11.

