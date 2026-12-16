# Lesson 1 · Một bài toán ML trông như thế nào?

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** Không có — bắt đầu từ bài này.
- **Khái niệm toán học liên quan (Related mathematical concepts):** sample/feature/target notation; baseline and loss.
- **Khái niệm lập trình liên quan (Related programming concepts):** read a small table; name variables and data types.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_01_python](../../01_python_programming/theory/lesson_01_python.md), [lesson_01_workflow](../../06_machine_learning_fundamentals/theory/lesson_01_workflow.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Sau bài này, bạn có thể mô tả sample, feature và target; phân biệt regression,
classification, clustering và reinforcement learning; viết các bước chính của
một thí nghiệm ML; nêu được một rủi ro dữ liệu cần kiểm tra.

## B. Kiến thức tiên quyết

Chỉ cần hiểu bảng có hàng và cột. Đại số tuyến tính và xác suất sẽ được giới
thiệu sau, trước khi chúng được dùng trong công thức.

## C. Trực giác

Hãy tưởng tượng bạn viết luật để dự đoán thời gian giao hàng. Một luật cố định
phải liệt kê mọi tình huống. Với ML, ta đưa nhiều ví dụ đã biết thời gian giao
hàng vào thuật toán; thuật toán điều chỉnh các tham số để giảm sai số trên ví
dụ. Ví dụ là **samples**, thông tin đầu vào là **features**, kết quả cần học là
**target**. ML không tự tạo ra sự thật: nhãn sai, dữ liệu lệch hoặc thông tin
tương lai rò vào feature đều có thể tạo model tự tin nhưng vô dụng.

ML Engineer thường kết nối product question, dữ liệu, model, deployment và theo
dõi chất lượng sau khi phát hành. AI Engineer có thể làm thêm system integration,
agents, generative AI hoặc product-facing AI; ranh giới thay đổi theo công ty.
Hãy chọn role theo công việc thực tế thay vì coi tên chức danh là chuẩn thống nhất.

## D. Nền tảng toán học

Với `n` ví dụ và `p` đặc trưng, viết ma trận đầu vào là `X ∈ R^(n×p)` và target
là `y ∈ R^n`. Hàng `i` của `X` mô tả ví dụ thứ `i`; cột `j` là feature thứ `j`.
Model `f_θ` nhận một hàng và tạo dự đoán `ŷ_i = f_θ(x_i)`. Training chọn tham
số `θ` để giảm objective trung bình `J(θ) = (1/n) Σ_i ℓ(f_θ(x_i), y_i)`.
`ℓ` là loss cho một ví dụ. Regression thường đo sai số số thực; classification
đo chất lượng xác suất/lớp. Tập dữ liệu huấn luyện không đủ để ước lượng hiệu
năng trên ví dụ mới, nên phải giữ dữ liệu đánh giá chưa tham gia fit.

**Ví dụ số:** dự đoán giá từ diện tích bằng `ŷ = 2x + 10`. Khi diện tích `x=5`,
dự đoán là `20`. Nếu giá thật là `23`, sai số bình phương là `(20−23)^2 = 9`.
Đây chỉ là minh họa loss, không phải mô hình giá nhà đáng tin.

## E. Triển khai bằng Python

```python
import numpy as np

area = np.array([1.0, 2.0, 3.0])
price = np.array([12.0, 15.0, 17.0])
prediction = 2.0 * area + 10.0
mean_squared_error = np.mean((prediction - price) ** 2)
print(prediction)  # [12. 14. 16.]
print(mean_squared_error)  # 1.6666666666666667
```

Ở đây ta áp dụng một quy tắc đã biết, chưa học hệ số từ dữ liệu. Học hệ số sẽ
xuất hiện ở module 07.

## F. Tự cài đặt và dùng thư viện

Một bảng tính tay giúp thấy loss thay đổi ra sao. Thư viện như scikit-learn
quản lý split, fit, predict và validation nhất quán; nó không thay thế việc
kiểm tra target, split và metric.

## G. Ví dụ thực tế

Notebook tạo dữ liệu regression nhỏ, chia train/test và so sánh baseline dự đoán
trung bình với linear model. Baseline trả lời: “model có học được gì hơn quy tắc
đơn giản không?”

## H. Lỗi thường gặp

- Dùng feature có sẵn sau thời điểm dự đoán (target leakage).
- Gọi clustering là classification: clustering không có nhãn cần dự đoán.
- Báo cáo train score như thể đó là hiệu năng trên dữ liệu mới.
- Coi tương quan trên ví dụ nhỏ là quan hệ nhân quả.

## I. Bài tập

Làm theo ba mức trong `exercises/exercises.md`; đừng xem lời giải trước.

## J. Lời giải

Lời giải và lý do nằm trong `solutions/solutions.md`.

## K. Kiểm tra kiến thức

1. Trong dự đoán thời gian giao hàng, đâu có thể là target?
2. Vì sao giữ lại test set?
3. Clustering cần target đã gán nhãn không?

## L. Đọc thêm

- [scikit-learn: supervised learning](https://scikit-learn.org/stable/supervised_learning.html)
- [Google ML: framing](https://developers.google.com/machine-learning/problem-framing)

